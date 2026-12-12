"""Reconstruct the signed height intervals and audit both native count streams."""

import argparse
from bisect import bisect_right
from collections import Counter
from functools import cache
from hashlib import file_digest, sha256
from itertools import accumulate
import json
from math import gcd, prod
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SAGE = ROOT / ".tools/mamba-root/envs/beal-sage"
OLDER = HERE.parents[1] / "t1086-fifth-residual-height-184"
ROUTES = ("forward", "independent")
NICE = ["/usr/bin/nice", "-n", "8"]
LIMITS = {13: (159, 178), 14: (120, 147)}
PILOT = [(13, [2,4806,4808,13236]), (14, [2,380,381,1448])]
HEAD = [9,7,13,19,61]
TAIL = [43,139,67,73,79,97,103,109,127,64]
PERIOD = prod(HEAD)
WIDTH = 64
BLOCK = PERIOD*WIDTH
HEAD_IMAGE = prod(len({pow(value,3,m) for value in range(m)}) for m in HEAD)
FORWARD_HEAD = {13: [*HEAD,31,37,43], 14: [*HEAD,31,37]}
PROGRESS = ("signed_counts", "head", "tail", "roots", "root_brackets", "root_equalities")
INVALID = [(13,13238), (14,1449)]
SOURCES = (
    HERE/"run.py", HERE/"literal_scope.hpp", HERE/"forward.cpp", HERE/"independent.cpp",
    HERE/"preflight.md", HERE.parent/"large-mark-height/run.py",
    OLDER/"forward/cubic.cpp", OLDER/"forward/primitive.hpp", OLDER/"independent/segmented.cpp",
)


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def unique_fields(pairs):
    fields = dict(pairs)
    require(len(fields) == len(pairs), "repeated JSON key")
    return fields


def parse(data):
    return json.loads(data, object_pairs_hook=unique_fields)


def read(path):
    return parse(path.read_bytes())


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def integer_fields(value, size):
    return isinstance(value,list) and len(value) == size and all(type(v) is int for v in value)


def integer_root(value, degree):
    require(value >= 0 and degree > 1, "invalid root arguments")
    if value < 2:
        return value
    root = 1 << ((value.bit_length()+degree-1)//degree)
    while True:
        candidate = ((degree-1)*root + value//root**(degree-1))//degree
        if candidate >= root:
            require(root**degree <= value < (root+1)**degree, "invalid exact root bracket")
            return root
        root = candidate


def height(q):
    return tuple(1 << exponent for exponent in LIMITS[q])


def spans(q, b):
    lower, upper = height(q)
    pivot = b**q
    require(b >= 2 and pivot <= upper, (q,b,"pivot outside scope"))
    fifth_ranges = ((max(32,lower+1-pivot), upper-pivot),
                    (max(32,lower+1,pivot+1), upper),
                    (32, pivot-1))
    result = [(integer_root(first-1,5)+1, integer_root(last,5))
              for first,last in fifth_ranges]
    if pivot <= lower:
        result[2] = (2,1)
    return result


def counts_of(ranges):
    return [max(0,last-first+1) for first,last in ranges]


def signed_mod31():
    fifth = {pow(a,5,31) for a in range(31)}
    cubes = {pow(c,3,31) for c in range(31)}
    for left,right in ((1,1),(1,-1),(-1,1),(-1,-1)):
        sums = {(left*x+right*y) % 31 for x in fifth for y in cubes}
        require(set(range(31))-sums == {12,19}, "signed power images at 31")
    return {12,19}


def roster():
    forbidden = signed_mod31()
    full, omitted = [], []
    for q in LIMITS:
        cap = integer_root(height(q)[1],q)
        require(cap == {13:13237,14:1448}[q], (q,"base cap"))
        eligible = [b for b in range(2,cap+1) if q == 14 or gcd(b,30)>1]
        dropped = [b for b in eligible if pow(b,q,31) in forbidden]
        checked = [b for b in eligible if pow(b,q,31) not in forbidden]
        require((len(eligible),len(dropped),len(checked)) ==
                {13:(9707,626,9081),14:(1447,94,1353)}[q], (q,"roster cardinality"))
        omitted.extend([q,b] for b in dropped)
        full.extend([q,checked[i:i+24]] for i in range(0,len(checked),24))
    return full, omitted


def witness(q, raw, expected_bases, geometry):
    require(integer_fields(raw,4), (q,raw,"malformed witness"))
    a,b,c,chart = raw
    require(a >= 2 and b in expected_bases and c >= 1 and 0 <= chart < 3,
            (q,raw,"witness outside declared coordinates"))
    first,last = geometry[b][chart]
    require(first <= a <= last, (q,raw,"witness outside signed interval"))
    powers = (a**5,b**q,c**3)
    total = powers[(2,0,1)[chart]]
    lower,upper = height(q)
    require(2*total == sum(powers) and lower < total <= upper, (q,raw,"false equality"))
    return [q,a,b,c,chart,gcd(a,b,c)]


def candidate_root(chart, a, pivot):
    fifth = a**5
    return (fifth+pivot, fifth-pivot, pivot-fifth)[chart]


def endpoint_controls(q, b, ranges, exact_witnesses):
    pivot = b**q
    for chart,(first,last) in enumerate(ranges):
        if first > last:
            continue
        # A cubic unit in a difference chart can only give the nearest fifth.
        candidates = {first,last}
        if chart == 1:
            candidates.add(integer_root(pivot+1,5))
        if chart == 2:
            candidates.add(integer_root(pivot-1,5))
        for a in candidates:
            if first <= a <= last:
                target = candidate_root(chart,a,pivot)
                root = integer_root(target,3)
                if root**3 == target:
                    require((q,a,b,root,chart,gcd(a,b,root)) in exact_witnesses,
                            (q,b,a,chart,"missing exact endpoint witness"))


class Coverage:
    """Count all points below an endpoint in a multiset of intervals."""

    def __init__(self, ranges):
        intervals = [(a,b+1) for a,b in ranges if a <= b]
        self.begins = sorted(a for a,_ in intervals)
        self.ends = sorted(b for _,b in intervals)
        self.begin_sums = list(accumulate(self.begins,initial=0))
        self.end_sums = list(accumulate(self.ends,initial=0))

    def below(self, edge):
        begins = bisect_right(self.begins,edge)
        ends = bisect_right(self.ends,edge)
        return (begins-ends)*edge - self.begin_sums[begins] + self.end_sums[ends]


def reference_controls():
    intervals = [(1,3),(3,3),(3,5),(8,7),(9,9)]
    count = Coverage(intervals)
    for edge in range(12):
        expected = sum(a <= x <= b for a,b in intervals for x in range(edge))
        require(count.below(edge) == expected, ("prefix coverage reference",edge))
    for q,(lo,hi) in LIMITS.items():
        lower,upper = height(q)
        cap = integer_root(upper,q)
        for pivot in {2,integer_root(lower,q),integer_root(lower,q)+1,cap}:
            ranges = spans(q,pivot)
            for chart,(first,last) in enumerate(ranges):
                samples = {first-1,first,first+1,last-1,last,last+1}
                for a in samples:
                    powered = pivot**q
                    z = candidate_root(chart,a,powered)
                    literal = a >= 2 and z > 0 and lower < max(a**5,powered,z) <= upper
                    require(literal == (first <= a <= last), (q,pivot,a,chart,"interval boundary"))
        require(cap**q <= (1 << hi) < (cap+1)**q and lower == 1 << lo,
                (q,"literal height reference"))
    q, a,b,c,chart = 14, 2**28,1024,2**47,0
    known = witness(q,[a,b,c,chart],{b},{b:spans(q,b)})
    require(known == [q,a,b,c,chart,1024], "dyadic witness control")


def triple(value, label):
    require(integer_fields(value,3) and min(value) >= 0, (label,"invalid count triple"))
    return value


def audit_forward(stream, q, b, ranges):
    require(integer_fields([stream["q"],stream["b"]],2) and
            [stream["q"],stream["b"]] == [q,b], (q,b,"forward pivot"))
    head = FORWARD_HEAD[q]
    require(stream["head_moduli"] == head and stream["period"] == prod(head),
            (q,b,"forward CRT profile"))
    witnesses = sorted(witness(q,w,{b},{b:ranges}) for w in stream["witnesses"])
    require(len(witnesses) == len({tuple(row) for row in witnesses}), (q,b,"forward duplicates"))
    counts = stream["counts"]
    require(len(counts) == 3, (q,b,"forward chart count"))
    sizes = counts_of(ranges)
    for chart,row in enumerate(counts):
        require(integer_fields(row,4), (q,b,chart,"forward count fields"))
        size,head_count,roots,equalities = row
        require(size == sizes[chart] and 0 <= equalities <= roots <= head_count <= size
                and equalities == sum(item[4] == chart for item in witnesses),
                (q,b,chart,"forward counters"))
    return sizes,witnesses


def audit_independent(stream, q, bases, geometry, label):
    low,high = LIMITS[q]
    last_a = integer_root(1 << high,5)
    frame = [stream[name] for name in ("s","q","low_bits","high_bits","begin","end","last_a","raw")]
    require(integer_fields(frame,8) and
            frame == [3,q,low,high,bases[0],bases[-1]+1,last_a,(last_a-1)*len(bases)],
            (label,"independent scope"))
    witnesses = sorted(witness(q,w,set(bases),geometry) for w in stream["witnesses"])
    require(len(witnesses) == len({tuple(row) for row in witnesses}), (label,"independent duplicates"))
    require(stream["complete"] is True, (label,"native search terminated",witnesses))
    require(stream["primitive_only"] is False and stream["upper_minus_one"] is False,
            (label,"independent filters or endpoints"))
    require([stream[key] for key in ("period","base_residues","head_image","head_moduli","tail_moduli")]
            == [PERIOD,PERIOD,HEAD_IMAGE,HEAD,TAIL], (label,"independent CRT profile"))
    expected_pivots = [{"b":b,"intervals":[list(item) for item in geometry[b]],
                        "source_allowed":True,"chart_mask":7} for b in bases]
    require(stream["pivots"] == expected_pivots, (label,"ordered pivot spans"))

    hits = Counter((a//BLOCK,chart) for _,a,_,_,chart,_ in witnesses)
    prefixes = [Coverage(geometry[b][chart] for b in bases) for chart in range(3)]
    totals = {name:[0,0,0] for name in PROGRESS}
    segments = stream["segments"]
    require(len(segments) == last_a//BLOCK+1, (label,"native segment count"))
    prev = (0,0,0)
    for index,row in enumerate(segments):
        begin = BLOCK*index
        end = min(begin+BLOCK,last_a+1)
        frame = [row[name] for name in ("quotient_begin","begin","end")]
        require(integer_fields(frame,3) and frame == [WIDTH*index,begin,end],
                (label,index,"native segment endpoints"))
        actual = {name:triple(row[name],(label,index,name)) for name in PROGRESS}
        require(actual["tail"] == actual["roots"] == actual["root_brackets"],
                (label,index,"native root brackets"))
        following = tuple(prefix.below(end) for prefix in prefixes)
        for chart in range(3):
            size = following[chart]-prev[chart]
            head = actual["head"][chart]
            roots = actual["roots"][chart]
            equality = actual["root_equalities"][chart]
            require(actual["signed_counts"][chart] == size and 0 <= equality <= roots <= head <= size
                    and equality == hits[index,chart], (label,index,chart,"segment counters"))
            for name in PROGRESS:
                totals[name][chart] += actual[name][chart]
        prev = following
    for name in PROGRESS:
        require(triple(stream[name],(label,name)) == totals[name], (label,name,"segment sums"))
    return witnesses,totals["signed_counts"],len(segments)


def audit_process(directory, name, argv, receipt):
    require(receipt["argv"] == [str(part) for part in argv] and receipt["cwd"] == str(ROOT)
            and receipt["LC_ALL"] == "C", (directory,name,"process invocation"))
    stdout = (directory/f"{name}.stdout").read_bytes()
    stderr = (directory/f"{name}.stderr").read_bytes()
    require(type(receipt["exit_code"]) is int and receipt["exit_code"] == 0 and stderr == b"",
            (directory,name,"native failure"))
    require(receipt["stdout_sha256"] == sha256(stdout).hexdigest() and
            receipt["stderr_sha256"] == sha256(stderr).hexdigest(), (directory,name,"raw stream digests"))
    return stdout


@cache
def audit_binaries(raw, binary_hashes):
    build = raw/"bin"
    audit_process(build,"compiler",[*NICE,"g++","--version"],read(build/"compiler.json"))
    flags = [*NICE,"g++","-std=c++20","-O3","-march=native","-Wall","-Wextra","-Werror",
             "-I",SAGE/"include"]
    libraries = ["-L",SAGE/"lib",f"-Wl,-rpath,{SAGE/'lib'}","-lgmpxx","-lgmp"]
    for route,checksum in zip(ROUTES,binary_hashes,strict=True):
        executable = build/route
        require(executable.resolve() == executable and digest(executable) == checksum,
                (executable,"binary digest"))
        name = f"build-{route}"
        argv = [*flags,HERE/f"{route}.cpp",*libraries,"-o",executable]
        audit_process(build,name,argv,read(build/f"{name}.json"))


def audit_bounds_controls(raw):
    expected = []
    for q,b in INVALID:
        require(b == integer_root(height(q)[1],q)+1 and b**q > height(q)[1],
                (q,b,"guard control is inside scope"))
        for route in ROUTES:
            argv = [*NICE,str(raw/"bin"/route),str(q),str(b)]
            expected.append({"argv":argv,"exit_code":2,"stdout":"",
                             "stderr":"powered pivot exceeds the inclusive cap\n"})
    observed = read(raw/"invalid-controls.json")
    require(observed == expected, "exclusive invalid pivot controls")


@cache
def raw_plan(raw):
    return read(raw/"plan.json")


def native_origin(raw, index, sources, binaries):
    seen = set()
    origin = raw
    expected = raw_plan(raw)
    batch = f"batch-{index:04}"
    names = ("checkpoint.json", *(f"{r}.{ext}" for r in ROUTES for ext in ("json","stdout","stderr")))
    while True:
        require(origin not in seen, (batch,"cyclic carry lineage"))
        seen.add(origin)
        current = raw_plan(origin)
        require(current["phase"] == expected["phase"] and current["batches"] == expected["batches"]
                and current["omitted"] == expected["omitted"] and current["sources"] == sources
                and current["binaries"] == binaries, (batch,"carry scope or binary binding"))
        old = current["carried"].get(str(index))
        if old is None:
            break
        path = Path(old)
        require(path.resolve() == path and path.is_relative_to(ROOT/".work"), (batch,"carry raw path"))
        for name in names:
            require(digest(origin/batch/name) == digest(path/batch/name), (batch,name,"carried bytes"))
        origin = path
    audit_binaries(origin,tuple(binaries[name] for name in ROUTES))
    return origin


def audit_batch(raw, index, q, bases, sources, binaries):
    directory = raw/f"batch-{index:04}"
    checkpoint = read(directory/"checkpoint.json")
    require(checkpoint["q"] == q and checkpoint["pivots"] == bases, (directory,"checkpoint labels"))
    origin = native_origin(raw,index,sources,binaries)
    require(set(checkpoint["processes"]) == set(ROUTES), (directory,"checkpoint receipt labels"))
    streams = {}
    for route in ROUTES:
        receipt = directory/f"{route}.json"
        require(digest(receipt) == checkpoint["processes"][route], (receipt,"checkpoint receipt digest"))
        argv = [*NICE,origin/"bin"/route,q,*bases]
        streams[route] = audit_process(directory,route,argv,read(receipt))
    forward = [parse(line) for line in streams["forward"].splitlines()]
    independent = parse(streams["independent"])
    require(len(forward) == len(bases), (directory,"forward line inventory"))
    geometry = {b:spans(q,b) for b in bases}

    counts, witnesses = [], []
    for b,item in zip(bases,forward,strict=True):
        signed,rows = audit_forward(item,q,b,geometry[b])
        endpoint_controls(q,b,geometry[b],{tuple(item) for item in rows})
        counts.append([b,*signed])
        witnesses.extend(rows)
    witnesses.sort()
    native,independent_counts,segments = audit_independent(independent,q,bases,geometry,directory)
    require(native == witnesses and [sum(row[i] for row in counts) for i in (1,2,3)] == independent_counts,
            (directory,"paired engine disagreement"))
    require(checkpoint["counts"] == counts and checkpoint["witnesses"] == witnesses,
            (directory,"checkpoint count or witness projection"))
    require(all(row[-1] > 1 for row in witnesses), (directory,"primitive equality",witnesses))
    if q == 14 and 1024 in geometry:
        require([14,2**28,1024,2**47,0,1024] in witnesses, (directory,"dyadic control absent"))
    return counts,witnesses,segments


def audit(raw, summary, attempt):
    reference_controls()
    computed_batches,omitted = roster()
    plan = raw_plan(raw)
    result = read(summary/"result.json")
    manifest_path = summary/"manifest.json"
    manifest = read(manifest_path)
    if attempt is None:
        attempt = plan["attempt"]
    require(plan["attempt"] == result["attempt"] == manifest["attempt"] == attempt,
            "attempt binding")
    require(plan["phase"] in ("pilot","full") and result["phase"] == plan["phase"] and
            result["complete"] is True, "terminal phase")
    batches = [[q,bases] for q,bases in PILOT] if plan["phase"] == "pilot" else computed_batches
    require(plan["batches"] == batches and plan["omitted"] == omitted, "exact ordered pivot roster")
    legal = {(q,b) for q,bases in computed_batches for b in bases}
    require(all((q,b) in legal for q,bases in batches for b in bases), "pilot membership")
    require(manifest["raw_plan_sha256"] == digest(raw/"plan.json") and
            manifest["files"] == {name:digest(summary/name) for name in ("counts.tsv","result.json")},
            "manifest bindings")
    sources = {str(path.relative_to(ROOT)):digest(path) for path in SOURCES}
    require(plan["sources"] == sources and set(plan["binaries"]) == set(ROUTES), "source/binary roster")
    require(plan["carried"].keys() <= {str(i) for i in range(len(batches))}, "carried batch indices")
    require({path.name for path in raw.glob("batch-*") if path.is_dir()} ==
            {f"batch-{i:04}" for i in range(len(batches))}, "raw batch directory coverage")
    audit_binaries(raw,tuple(plan["binaries"][name] for name in ROUTES))
    audit_bounds_controls(raw)

    signed_counts = [0,0,0]
    ordered, equalities = [], []
    total_segments = 0
    for index,(q,bases) in enumerate(batches):
        counts,witnesses,segments = audit_batch(raw,index,q,bases,sources,plan["binaries"])
        for row in counts:
            ordered.append(" ".join(map(str,[q,*row]))+"\n")
            for i in range(3):
                signed_counts[i] += row[i+1]
        equalities.extend(witnesses)
        total_segments += segments
    equalities.sort()
    ascii_counts = "".join(ordered).encode("ascii")
    require((summary/"counts.tsv").read_bytes() == ascii_counts and
            result["ordered_counts_sha256"] == sha256(ascii_counts).hexdigest(),
            "ordered count stream")
    require(triple(result["counts"],"summary") == signed_counts and result["equalities"] == equalities
            and result["retained_labels"] == len(ordered), "terminal aggregate")
    omitted_counts = [0,0,0]
    for q,b in omitted:
        for i,count in enumerate(counts_of(spans(q,b))):
            omitted_counts[i] += count
    return {"attempt":attempt,"phase":plan["phase"],"batches":len(batches),
            "carried_batches":len(plan["carried"]),"native_segments":total_segments,
            "retained_labels":len(ordered),"counts":signed_counts,"equalities":equalities,
            "omitted_labels":len(omitted),"omitted_counts":omitted_counts,
            "ordered_counts_sha256":result["ordered_counts_sha256"],
            "raw_plan_sha256":manifest["raw_plan_sha256"],"manifest_sha256":digest(manifest_path),
            "verifier_sha256":digest(Path(__file__))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw",type=Path)
    parser.add_argument("--summary",type=Path)
    parser.add_argument("--attempt",help="require this exact attempt identifier")
    parser.add_argument("--selftest",action="store_true",help="run only the exact arithmetic controls")
    args = parser.parse_args()
    if args.selftest:
        require(args.raw is None and args.summary is None and args.attempt is None, "selftest arguments")
        reference_controls()
        batches,omitted = roster()
        result = {"selftest":True,"retained_labels":sum(len(bases) for _,bases in batches),
                  "omitted_labels":len(omitted)}
    else:
        require(args.raw is not None and args.summary is not None, "raw and summary paths required")
        result = audit(args.raw.resolve(),args.summary.resolve(),args.attempt)
    print(json.dumps(result,sort_keys=True))


if __name__ == "__main__":
    main()
