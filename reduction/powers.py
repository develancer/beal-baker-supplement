"""Replay the bounded power searches with exact GMP arithmetic.

The full literal replay also visits overlaps and all nonunit pivots. A progress
record is saved per completed job if --work is set. Restart the same command
to resume. The pilot has an independent unfiltered integer triple oracle.
"""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import cache
from hashlib import sha256
from itertools import combinations, permutations
import json
from math import gcd, isqrt, prod
import os
from pathlib import Path
from runpy import run_path
import shlex
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
BASE = HERE / "evidence/artifacts/m2"
INPUT = {
    "odd": BASE/"t1070-three-prime-gap/independent/roots.cpp",
    "fourth": BASE/"t1072-fourth-and-two-primes/independent/fourth.cpp",
    "repeated": BASE/"t1073-repeated-primes-factor-lines/independent/invert.cpp",
    "cube": BASE/"t1074-distinct-single-cube/independent/periodic.cpp",
    "cube-reference": BASE/"t1074-distinct-single-cube/progressions.cpp",
    "low-reference": HERE/"low_reference.cpp",
    "literal": HERE/"literal.cpp",
    "literal-reference": HERE/"literal_reference.cpp",
}
SEGMENTED = BASE/"t1086-fifth-residual-height-184/independent/segmented.cpp"
LITERAL_COMPARISON = HERE/"literal-counts.json"
LITERAL_CENSUS = HERE/"literal-census.json"
LITERAL_COUNTERS = ("signed_counts", "head", "tail", "roots", "root_brackets", "root_equalities")
CUBE_COMPARISON = HERE/"cube-counts.json"
CUBE_HEAD = (9, 7, 13, 19, 31, 37)
CUBE_TAIL = (43, 61, 67, 73, 79, 97, 103, 109, 127, 64)
LOW_FAMILIES = ("odd", "fourth", "repeated", "cube")
LOW_CENSUS = {"odd": 10, "fourth": 46, "cube": 149}
LOW_REFERENCE = HERE/"low_reference.py"
LOW_REFERENCE_FAMILIES = ("odd", "fourth")
LOW_CHECK = run_path(str(LOW_REFERENCE))
REPEATED_COMPARISON = INPUT["repeated"].parents[1] / "comparison.json"
REPEATED_COUNTERS = ("exact_equalities", "zero_rejections", "imprimitive_rejections")


def require(condition, msg):
    if not condition:
        raise ArithmeticError(str(msg))


def iroot(x, k):
    lo, hi = 0, 1 << ((x.bit_length()+k-1)//k)
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**k <= x:
            lo = m
        else:
            hi = m
    require(lo**k <= x < (lo+1)**k, ("integer root", x,k))
    return lo


@cache
def prime_marks(floor, height):
    return tuple(p for p in range(floor, height+1)
                 if all(p % d for d in range(2, isqrt(p)+1)))


@cache
def mark_bound(height, exponent):
    return iroot(2**height, exponent)


@cache
def source_digest(name):
    parts = [INPUT[name].read_bytes()]
    if name == "literal":
        parts.extend((SEGMENTED.read_bytes(), LITERAL_COMPARISON.read_bytes(), LITERAL_CENSUS.read_bytes()))
    if name == "cube":
        parts.extend((INPUT["cube-reference"].read_bytes(), CUBE_COMPARISON.read_bytes()))
    if name in LOW_REFERENCE_FAMILIES:
        parts.extend((INPUT["low-reference"].read_bytes(), LOW_REFERENCE.read_bytes()))
    if name == "repeated":
        parts.append(REPEATED_COMPARISON.read_bytes())
    return sha256(b"".join(parts)).hexdigest()


@cache
def driver_digest():
    return sha256(Path(__file__).read_bytes()).hexdigest()


def job_identity(name, args):
    return {"family": name, "arguments": args, "source_sha256": source_digest(name),
            "driver_sha256": driver_digest()}


def record_path(work, name, args):
    key = "-".join([name, source_digest(name)[:16], driver_digest()[:16], *map(str, args)])
    return work / f"{key}.json"


def record_digest(record):
    canonical = json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return sha256(canonical.encode()).hexdigest()


def completed_result(path, name, args, expected_binary=None):
    record = json.loads(path.read_bytes())
    binding = record["completed"]
    require(binding["input"] == job_identity(name, args), (path, "different job or source"))
    digest = binding["binary_sha256"]
    require(isinstance(digest, str) and len(digest) == 64 and
            all(c in "0123456789abcdef" for c in digest), (path, "missing binary identity"))
    require(expected_binary is None or digest == expected_binary, (path, "different executable"))
    require(record["sha256"] == record_digest(binding), (path, "incomplete or changed record"))
    return binding["result"], digest


def save_result(path, name, args, binary, result):
    binding = {"input": job_identity(name, args), "binary_sha256": binary, "result": result}
    record = {"completed": binding, "sha256": record_digest(binding)}
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as out:
        temporary = Path(out.name)
        try:
            json.dump(record, out, sort_keys=True, separators=(",", ":"))
            out.write("\n")
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    temporary.replace(path)


def build(work, selected):
    bins = {}
    for name in sorted(selected):
        source = INPUT[name]
        exe = work / name
        command = [*shlex.split(os.environ.get("CXX","c++")), "-std=c++20", "-O3"]
        command += shlex.split(os.environ.get("CPPFLAGS",""))
        if name == "literal":
            command += ["-I", str(SEGMENTED.parent)]
        command += [str(source), "-o", str(exe)]
        command += shlex.split(os.environ.get("LDFLAGS",""))
        subprocess.run(command+["-lgmpxx","-lgmp"], check=True)
        bins[name] = (exe, sha256(exe.read_bytes()).hexdigest())
    return bins


def chunks(start, stop, width):
    for left in range(start, stop, width):
        yield left, min(left+width,stop)


def selected(part, family):
    return part in (family, "all") or (part == "low" and family in LOW_FAMILIES)


def jobs(pilot, part):
    h = 20 if pilot else 120
    primes = prime_marks(5, h)
    roots = {p:mark_bound(h,p) for p in primes}
    if selected(part,"odd") or selected(part,"fourth"):
        for i,p in enumerate(primes):
            if selected(part,"odd") and i+2 < len(primes):
                yield "odd", ["least",5,0,h,p,primes[i+1]]
            if selected(part,"fourth"):
                pivots = sum(roots[q]-1 for q in primes[i+1:])
                for a,b in chunks(0,pivots,2048):
                    yield "fourth", ["pairs",5,0,h,p,a,b]
    if selected(part,"repeated"):
        for r,q in permutations(primes,2):
            cap,scale,count = 2*roots[r],1,0
            while scale <= cap:
                u = iroot(cap//scale,q)
                count += u-u//r
                scale *= r
            for a,b in chunks(0,count,16):
                yield "repeated",[h,r,q,a,b]
    if selected(part,"cube"):
        for p in [4,*primes]:
            for q in primes:
                if p>=q or (p==4 and q<11):
                    continue
                for a,b in chunks(2,roots[q]+1,256):
                    yield "cube",["pair",h,p,q,a,b]
    if selected(part,"literal"):
        for q, high in ((13,178),(14,147)):
            h = 32 if pilot else high
            for a,b in chunks(2,iroot(2**h,q)+1,32):
                yield "literal",[q,h,a,b]


def check_partition(rows, expected, family):
    intervals = defaultdict(list)
    for row in rows:
        intervals[row[:-2]].append(row[-2:])
    require(intervals.keys() == expected.keys(), ("missing or unexpected labels", family))
    for label, (first, last) in expected.items():
        next_start = first
        for start, stop in sorted(intervals[label]):
            require(start == next_start and start < stop <= last,
                    ("gap, overlap or invalid endpoint",family,label,next_start,start,stop))
            next_start = stop
        require(next_start == last, ("missing final interval",family,label,next_start,last))


def check_job_coverage(plan, pilot, part):
    height = 20 if pilot else 120
    caps = LOW_CHECK["limits"](height)
    # The manuscript requires these families for each aggregate command.
    if part == "all":
        families = {"odd","fourth","repeated","cube","literal"}
    elif part == "low":
        families = {"odd","fourth","repeated","cube"}
    else:
        families = {part}
    by_family = defaultdict(list)
    for family, args in plan:
        by_family[family].append(tuple(args))
    require(by_family.keys() == families, ("missing or unexpected power search families",part))
    for family in LOW_REFERENCE_FAMILIES:
        if family in families:
            required = LOW_CHECK["layout"](height,family)
            seen = by_family[family]
            require(len(seen) == len(required) and set(seen) == required.keys(),
                    ("incomplete or duplicate job roster",family))
    if "repeated" in families:
        repeated_limits = {(height,r,q): (0,len(repeated_labels(height,r,q))) for r,q in permutations(caps,2)}
        check_partition(by_family["repeated"],repeated_limits,"repeated-prime factor lines")
    if "cube" in families:
        pairs = set(combinations(caps,2)) | {(4,q) for q in caps if q >= 11}
        cube_limits = {("pair",height,p,q): (2,caps[q]+1) for p,q in pairs}
        check_partition(by_family["cube"],cube_limits,"single-cube pivots")
    if "literal" in families:
        literal_limits = {(q,h): (2,LOW_CHECK["root"](2**h,q)+1) for q,h in
                          ([(13,32),(14,32)] if pilot else [(13,178),(14,147)])}
        check_partition(by_family["literal"],literal_limits,"literal pivots")


def scope(data, *expected):
    require(all(type(data[key]) is type(value) and data[key] == value for key, value in expected),
            ("different native scope", expected))


def check_triple(row, lower, upper):
    require(len(row) == 3 and all(type(value) is int for value in row), ("bad value triple", row))
    a,b,c = row
    require(1<a<=b<c and a+b==c and lower<c<=upper and gcd(a,b)>1, ("invalid value triple", row))
    return tuple(row)


def is_power(value, exponent):
    root = iroot(value, exponent)
    return root > 1 and root**exponent == value


def check_low_reference(name, args, data, counts, reference):
    expected_counts, expected_hits = reference
    require(all(all(type(n) is int for n in row) for row in counts) and counts == expected_counts,
            ("independent exact root counts",name,args))
    require(sorted(data["hits"]) == expected_hits, ("independent equality list",name,args))


def odd_hits(args, data, reference):
    mode, floor, low, high, least, first_middle = args
    scope(data, ("mode",mode), ("floor",floor), ("low_bits",low),
          ("high_bits",high), ("least",least))
    marks = tuple(p for p in prime_marks(floor,high) if p > least and p >= first_middle)
    counts = [mark_bound(high,p)-1 for p in marks]
    wanted = [(p,n,0,sum(counts[i+1:]),n*sum(counts[i+1:]))
              for i,(p,n) in enumerate(zip(marks,counts)) if i+1 < len(marks)]
    seen = [tuple(row[key] for key in ("middle","middle_count","begin","end","raw_pairs"))
            for row in data["rows"]]
    require(seen == wanted, ("missing prime-mark row or different pivot count", args))
    counts = []
    for row in data["rows"]:
        placements = row["roots_by_mark"]
        require(row["roots"] == sum(sum(entry[1:]) for entry in placements),
                ("odd root totals disagree with placement rows", args, row["middle"]))
        counts.extend([row["middle"], *entry] for entry in placements)
    check_low_reference("odd",args,data,counts,reference)
    triples = [check_triple(row,2**low,2**high) for row in data["hits"]]
    for row in triples:
        require(any(is_power(x,least) and any(is_power(y,q) and
                    any(is_power(z,p) for p in marks[i+1:]) for i,q in enumerate(marks[:-1]))
                    for x,y,z in set(permutations(row))), ("wrong prime-mark powers", args, row))
    return triples


def fourth_hits(args, data, reference):
    mode, floor, low, high, first_mark, begin, end = args
    count = mark_bound(high,first_mark)-1
    scope(data, ("mode",mode), ("floor",floor), ("low_bits",low), ("high_bits",high),
          ("p",first_mark), ("base_count",count), ("begin",begin), ("end",end),
          ("raw_pairs",count*(end-begin)))
    placements = data["roots_by_mark"]
    require(data["roots"] == [sum(row[i] for row in placements) for i in (1,2,3)],
            ("fourth root totals disagree with placement rows",args))
    check_low_reference("fourth",args,data,[[first_mark,*row] for row in placements],reference)
    triples = [check_triple(row,2**low,2**high) for row in data["hits"]]
    pivots, offset = [], 0
    for q in prime_marks(floor,high):
        if q <= first_mark:
            continue
        past = offset + mark_bound(high,q)-1
        if offset < end and begin < past:
            pivots.append((q,max(begin,offset)-offset+2,min(end,past)-offset+2))
        offset = past
    require(0 <= begin < end <= offset, ("wrong fourth-power slice",args))
    for row in triples:
        require(any(is_power(x,4) and is_power(y,first_mark) and any(
                    lo <= (b:=iroot(z,q)) < hi and b**q == z for q,lo,hi in pivots)
                    for x,y,z in set(permutations(row))), ("wrong fourth-power witness", args, row))
    return triples


@cache
def repeated_labels(height,r,q):
    limit = 2 * LOW_CHECK["root"](2**height,r)
    labels = []
    for u in range(1,LOW_CHECK["root"](limit,q)+1):
        if u % r:
            j, total = 0, u**q
            while total <= limit:
                labels.append((j,u,total))
                j, total = j+1, total*r
    return tuple(sorted(labels))


def check_repeated(args, data):
    height, r, q, begin, end = args
    edge = mark_bound(height,r)
    scope(data, ("bits",height), ("r",r), ("q",q), ("edge",edge), ("begin",begin), ("end",end),
          ("complete",True), ("hits",[]))
    labels = repeated_labels(height,r,q)
    scope(data, ("line_count",len(labels)))
    rows = data["lines"]
    require(0 <= begin < end <= len(labels) and len(rows) == end-begin, ("incomplete factor lines",args))
    totals = Counter()
    for index,row in enumerate(rows,begin):
        j,u,total = labels[index]
        stride = u*r**((j+q-1)//q)
        left,right = total-edge,total//2
        minimum = right**r+(total-right)**r
        maximum = left**r+(total-left)**r
        clipped = min(maximum,2**height)
        raw = iroot(clipped,q)//stride
        z_low = iroot(minimum-1,q)+1
        below = min(raw,(z_low-1)//stride)
        scope(row, ("index",index), ("j",j), ("u",u), ("sum",total), ("stride",stride),
              ("x_low",left), ("x_high",right), ("y_low",total-right), ("y_high",total-left),
              ("point_value_low",minimum), ("point_value_high",maximum),
              ("rhs_cap",clipped), ("raw_z",raw), ("below_line_minimum",below),
              ("inverse_targets",raw-below))
        counts = {key:row[key] for key in REPEATED_COUNTERS}
        equalities, zeros, nonprimitive = (counts[key] for key in REPEATED_COUNTERS)
        require(all(type(x) is int and x >= 0 for x in (equalities,zeros,nonprimitive)) and
                equalities == zeros+nonprimitive <= raw-below, ("unclassified repeated-prime equality",args,row))
        totals.update(counts)
        totals["lines"] += 1
        totals["inverse_targets"] += row["inverse_targets"]
    return totals


def repeated_controls(executable):
    controls = json.loads(subprocess.check_output([executable, "controls"]))
    scope(controls, ("signed_hits_q1",3), ("excluded_height_and_nontarget",2),
          ("gcd_and_zero_rejections",2), ("ramified_quotient",1555))
    # The sum-one line contains (0,1,1). The sum-32 line has the
    # diagonal 16^11 + 16^11 = 512^5 as its sole in-height target.
    for args, zero, nonprimitive in (([20,7,5,0,1],1,0), ([45,11,5,1,2],0,1)):
        data = json.loads(subprocess.check_output([executable,*map(str,args)]))
        counts = check_repeated(args,data)
        expected = dict(zip(REPEATED_COUNTERS,(1,zero,nonprimitive)))
        require(all(counts[k] == value for k,value in expected.items()),
                ("missed repeated-prime equality control",args,dict(counts),expected))
    print("Repeated-prime inversion controls and native zero-coordinate and imprimitive equalities passed.",
          flush=True)


def compare_repeated_full(labels, counts):
    reference = json.loads(REPEATED_COMPARISON.read_bytes())["full"]
    scope(reference, ("labels",756), ("inverse_lines",1541), ("primitive_count",0),
          ("primitive_lists",[[*label,[]] for label in sorted(labels)]))
    coverage = {"lines": reference["inverse_lines"], "inverse_targets": reference["inverse_counts"]["inverse_targets"]}
    require(all(counts[k] == value for k,value in coverage.items()),
            ("complete repeated-prime work counts differ",dict(counts),coverage))
    expected = {key:reference["inverse_counts"][key] for key in REPEATED_COUNTERS}
    require(all(counts[k] == value for k,value in expected.items()),
            ("complete repeated-prime equality counts differ from the distributed comparison",dict(counts),expected))


def signed_hit(a,b,c,sign,p,q,begin,end,cap):
    require(all(type(x) is int for x in (a,b,c,sign)) and
            a >= 2 and begin <= b < end and c >= 2 and sign in (0,1,2),
            ("bad signed witness",a,b,c,sign,p,q))
    x,y,z = a**p,b**q,c**3
    require((x+y,x-y,y-x)[sign] == z, ("bad signed equality",a,b,c,sign,p,q))
    require(max(x,y,z) <= cap and gcd(a,b,c) > 1, ("height or primitivity",a,b,c,sign,p,q))
    return tuple(sorted((x,y,z)))


@cache
def cube_comparison():
    table = json.loads(CUBE_COMPARISON.read_bytes())
    scope(table, ("height_bits",120))
    caps = LOW_CHECK["limits"](120)
    labels = set(combinations(caps,2)) | {(4,q) for q in caps if q >= 11}
    next_base = dict.fromkeys(labels,2)
    result = {}
    for row in table["jobs"]:
        require(len(row) == 7 and all(type(n) is int for n in row[:6]), ("cube comparison row",row))
        p,q,begin,end,plus,minus,hits = row
        require((p,q) in labels and next_base[p,q] == begin and
                begin < end <= caps[q]+1 and min(plus,minus) >= 0,
                ("cube comparison coverage",row))
        next_base[p,q] = end
        result[p,q,begin,end] = ([plus,minus], hits)
    require(len(labels) == 404 and all(next_base[p,q] == caps[q]+1 for p,q in labels),
            "incomplete single-cube comparison")
    return result


def cube_head(last):
    preferred = next((depth for cutoff,depth in ((100000000,6),(1000000,5),(10000,4),(128,3),(16,2))
                      if last >= cutoff), 0)
    period = 1
    depth = 0
    while depth < preferred or last//period >= 64:
        period *= CUBE_HEAD[depth]
        depth += 1
    return list(CUBE_HEAD[:depth])


def cube_pilot_counts(p,q,begin,end,cap,last,moduli):
    residues = {m: {pow(x,3,m) for x in range(m)} for m in moduli}
    counts = [0,0]
    for b in range(begin,end):
        y = b**q
        for a in range(2,last+1):
            x = a**p
            for i,target in enumerate((x+y,abs(x-y))):
                if 0 < target <= cap and all(target % m in cubes for m,cubes in residues.items()):
                    counts[i] += 1
    return counts


def cube_hits(args, data):
    mode,height,p,q,begin,end = args
    require(mode == "pair" and height in (20,120), ("unsupported single-cube scope",args))
    last = mark_bound(height,p)
    count = last-1
    factors = cube_head(last)
    period = prod(factors)
    scope(data, ("bits",height), ("p",p), ("q",q), ("begin",begin), ("end",end),
          ("last_base",last), ("pivots",end-begin), ("raw_pairs",count*(end-begin)), ("complete",True),
          ("head_moduli",factors), ("head_modulus",period))
    for head,tail,roots in zip(data["head"],data["tail"],data["roots"],strict=True):
        require(all(type(n) is int for n in (head,tail,roots)) and 0 <= roots <= tail <= head <= data["raw_pairs"],
                ("inconsistent single-cube work counts",args))
    require(len(data["roots"]) == 2, ("missing single-cube streams",args))
    expected, expected_hits = (cube_comparison()[p,q,begin,end] if height == 120 else
                               (cube_pilot_counts(p,q,begin,end,2**height,last,[*factors,*CUBE_TAIL]), None))
    require(data["roots"] == expected, ("single-cube exact root counts",args,data["roots"],expected))
    hits = []
    labelled = []
    for row in data["witnesses"]:
        bases = [row[key] for key in ("a","b","cube_base","sign")]
        hit = signed_hit(*bases,p,q,begin,end,2**height)
        scope(row, ("terms",list(hit)))
        labelled.append(bases)
        hits.append(hit)
    if expected_hits is not None:
        require(sorted(labelled) == expected_hits, ("single-cube marked witness list",args))
    return hits


def run_cube_reference(work, workers):
    reference = cube_comparison()
    with tempfile.TemporaryDirectory(prefix="cube-reference-", dir=work) as build_dir:
        executable,_ = build(Path(build_dir),{"cube-reference"})["cube-reference"]
        controls = json.loads(subprocess.check_output([executable,"controls"]))
        scope(controls, ("cube_controls",15), ("bank_controls",2))

        def verify(job):
            p,q,begin,end = job
            data = json.loads(subprocess.check_output([executable,"matched","pair","120",*map(str,job)]))
            last = mark_bound(120,p)
            scope(data, ("mode","pair"), ("bits",120), ("p",p), ("q",q), ("begin",begin), ("end",end),
                  ("first_last",last), ("pivot_last",mark_bound(120,q)), ("raw",(last-1)*(end-begin)))
            roots, expected_hits = reference[job]
            require(data["roots"] == roots, ("forward single-cube root counts",job,data["roots"],roots))
            hits = []
            for a,b,c,sign in data["hits"]:
                require(sign in (-1,1), ("forward single-cube sign",job,sign))
                placement = 0 if sign == 1 else 1 if a**p > b**q else 2
                signed_hit(a,b,c,placement,p,q,begin,end,2**120)
                hits.append([a,b,c,placement])
            require(sorted(hits) == expected_hits, ("forward single-cube witness list",job))

        with ThreadPoolExecutor(max_workers=workers) as pool:
            for _ in pool.map(verify,reference):
                pass
    print(f"Recomputed all {len(reference)} single-cube root counts and marked witness lists.",flush=True)


def literal_intervals(q, height, begin, end):
    cap, last_a = 2**height, mark_bound(height,5)
    require(2 <= begin < end <= mark_bound(height,q)+1, ("bad literal job interval", q,height,begin,end))
    for b in range(begin,end):
        pivot = b**q
        yield b, [[2,iroot(cap-pivot,5)], [iroot(pivot,5)+1,last_a], [2,iroot(pivot-1,5)]]


def literal_moduli(height):
    if height <= 37:
        return [2], [7,9,13,19]
    return [9,7,13,19,61], [43,139,67,73,79,97,103,109,127,64]


@cache
def literal_comparison():
    table = json.loads(LITERAL_COMPARISON.read_bytes())
    require(table.keys() == {"13", "14"}, "literal comparison exponents")
    result = {}
    for q,h in ((13,178), (14,147)):
        scope(table[str(q)], ("height_bits",h))
        rows = table[str(q)]["rows"]
        for row in rows:
            require(len(row) == 5 and all(type(n) is int and n >= 0 for n in row),
                    ("invalid literal comparison row",q,row))
        check_partition([(q,h,*row[:2]) for row in rows], {(q,h):(2,LOW_CHECK["root"](2**h,q)+1)},
                        "literal comparison")
        for row in rows:
            result[q,h,*row[:2]] = row[2:]
    return result


def literal_pilot_brackets(q, intervals, moduli):
    cubes = {m: {pow(a,3,m) for a in range(m)} for m in moduli}
    counts = [0,0,0]
    for b,interval in intervals:
        y = b**q
        for sign,(start,stop) in enumerate(interval):
            for a in range(start,stop+1):
                x = a**5
                target = (x+y,x-y,y-x)[sign]
                counts[sign] += all(target % m in cubes[m] for m in moduli)
    return counts


def literal_segments(data, period, geometry, equality_counts):
    span = 64*period
    require(len(data["segments"]) == len(geometry), "missing or extra literal segments")
    totals = {field: [0,0,0] for field in LITERAL_COUNTERS}
    for i,(covered,equalities,segment) in enumerate(zip(geometry,equality_counts,data["segments"],strict=True)):
        scope(segment, ("quotient_begin",64*i), ("begin",span*i),
              ("end",min(span*(i+1),data["last_a"]+1)), ("signed_counts",covered),
              ("root_equalities",equalities))
        for field in LITERAL_COUNTERS:
            numbers = segment[field]
            require(len(numbers) == 3 and all(type(n) is int and n >= 0 for n in numbers),
                    ("invalid literal segment counters",i,field))
            totals[field] = [a+b for a,b in zip(totals[field],numbers,strict=True)]
        for sign in range(3):
            interval,head,tail,roots,brackets,equal = (segment[field][sign] for field in LITERAL_COUNTERS)
            require(equal <= brackets == roots == tail <= head <= interval,
                    ("different literal segment sieve and root counts",i,sign))
    scope(data, *totals.items())


def literal_hits(args, data):
    q,height,begin,end = args
    cap = 2**height
    last_a = mark_bound(height,5)
    head,tail = literal_moduli(height)
    period = prod(head)
    scope(data, ("s",3), ("q",q), ("low_bits",0), ("high_bits",height), ("begin",begin),
          ("end",end), ("last_a",last_a), ("raw",(last_a-1)*(end-begin)), ("complete",True),
          ("primitive_only",False), ("upper_minus_one",False), ("period",period),
          ("head_moduli",head), ("tail_moduli",tail))
    intervals_by_pivot = list(literal_intervals(q,height,begin,end))
    expected = (literal_pilot_brackets(q,intervals_by_pivot,head+tail) if height <= 37 else
                literal_comparison()[tuple(args)])
    require(data["root_brackets"] == expected,
            ("literal exact root bracket counts", args, data["root_brackets"], expected))
    span = 64*period
    geometry = [[0,0,0] for _ in range(last_a//span+1)]
    require(len(data["pivots"]) == end-begin, ("missing or extra literal pivots", args))
    for (b,intervals),row in zip(intervals_by_pivot,data["pivots"],strict=True):
        scope(row, ("b",b), ("intervals",intervals), ("source_allowed",True), ("chart_mask",7))
        for sign,(start,stop) in enumerate(intervals):
            if start <= stop:
                for block in range(start//span,stop//span+1):
                    left = max(start,block*span)
                    right = min(stop,(block+1)*span-1)
                    geometry[block][sign] += right-left+1
    rows = data["witnesses"]
    hits = [signed_hit(a,b,c,sign,5,q,begin,end,cap) for a,b,c,sign in rows]
    require(len({tuple(row) for row in rows}) == len(rows), ("duplicate literal witness",args))
    equalities = [[0,0,0] for _ in geometry]
    for a,b,c,sign in rows:
        equalities[a//span][sign] += 1
    literal_segments(data,period,geometry,equalities)
    return hits


def run_literal_reference(work, workers):
    reference = literal_comparison()
    plan = sorted(reference)
    with tempfile.TemporaryDirectory(prefix="literal-reference-", dir=work) as build_dir:
        executable,_ = build(Path(build_dir),{"literal-reference"})["literal-reference"]

        def verify(args):
            row = list(map(int,subprocess.check_output([executable,*map(str,args)]).split()))
            intervals = list(literal_intervals(*args))
            geometry = [sum(max(0,interval[sign][1]-interval[sign][0]+1)
                            for _,interval in intervals) for sign in range(3)]
            wanted = [*args,*geometry,*reference[tuple(args)]]
            require(row == wanted, ("independent literal reference",row,wanted))

        with ThreadPoolExecutor(max_workers=workers) as pool:
            for i,_ in enumerate(pool.map(verify,plan),1):
                if i % 100 == 0:
                    print(f"{i}/{len(plan)} independent literal counts checked",flush=True)
    print(f"Recomputed all {len(plan)} independent literal counts.",flush=True)


CHECK = {"odd": odd_hits, "fourth": fourth_hits, "cube": cube_hits, "literal": literal_hits}


def classify(name, args, data, reference=None):
    checker = CHECK[name]
    return set(checker(args,data,reference) if name in LOW_REFERENCE_FAMILIES else checker(args,data))


def oracle(exponents, h):
    cap = 2**h
    a,b,c = exponents
    A = {x**a for x in range(2,iroot(cap,a)+1)}
    ans = set()
    for x in range(2,iroot(cap,b)+1):
        for y in range(2,iroot(cap,c)+1):
            X,Y = x**b,y**c
            for Z in (X+Y,abs(X-Y)):
                if Z in A:
                    ans.add(tuple(sorted((X,Y,Z))))
    return ans


def main(work, options):
    if options.check_literal_reference:
        run_literal_reference(work,options.jobs)
        return
    if options.check_cube_reference:
        run_cube_reference(work,options.jobs)
        return
    plan = list(jobs(options.pilot,options.part))
    check_job_coverage(plan,options.pilot,options.part)
    groups = {}
    repeated_labels = set()
    repeated_counts = Counter()
    completed = []
    names = {name for name,_ in plan}
    compare = [name for name in LOW_REFERENCE_FAMILIES if name in names]
    with tempfile.TemporaryDirectory(prefix="power-build-", dir=work) as build_dir:
        bins = build(Path(build_dir), names | ({"low-reference"} if compare else set()))
        reference = {}
        for family in compare:
            executable,_ = bins["low-reference"]
            reference[family] = LOW_CHECK["compute"](executable,20 if options.pilot else 120,family,options.jobs)
        if options.pilot and "repeated" in bins:
            repeated_controls(bins["repeated"][0])

        def perform(job):
            name,args = job
            executable,binary = bins[name]
            path = record_path(work,name,args)
            resumed = path.exists()
            if resumed:
                result,_ = completed_result(path,name,args,binary)
            else:
                result = json.loads(subprocess.check_output([str(executable),*map(str,args)]))
            counters = check_repeated(args,result) if name == "repeated" else None
            roots = reference[name][tuple(args)] if name in reference else None
            triples = () if counters is not None else classify(name,args,result,roots)
            if not resumed:
                save_result(path,name,args,binary,result)
            return name,args,triples,counters

        with ThreadPoolExecutor(max_workers=options.jobs) as workers:
            for i,(name,args,triples,counters) in enumerate(workers.map(perform,plan),1):
                tag = f"literal-{args[0]}" if name=="literal" else name
                groups.setdefault(tag,set()).update(triples)
                if counters is not None:
                    repeated_counts.update(counters)
                    repeated_labels.add(tuple(args[:3]))
                completed.append((name,args))
                if i % 200 == 0:
                    print(f"{i}/{len(plan)} jobs completed",flush=True)
    check_job_coverage(completed,options.pilot,options.part)
    for family, rows in reference.items():
        slices = sum(len(counts) for counts,_ in rows.values())
        print(f"Verified independent signed root counts and equality lists in all {len(rows)} {family} jobs ({slices} marked slices).",
              flush=True)
    if options.pilot:
        if selected(options.part,"literal"):
            for q in (13,14):
                require(groups[f"literal-{q}"] == oracle((3,5,q),32), ("pilot",q))
        primes = (5,7,11,13,17,19)
        for tag in LOW_CENSUS:
            if not selected(options.part,tag):
                continue
            roster = (list(combinations(primes,3)) if tag=="odd" else
                      [(4,p,q) for p,q in combinations(primes,2)] if tag=="fourth" else
                      [(3,p,q) for p,q in combinations(primes,2)]+[(3,4,q) for q in primes if q>=11])
            expected = set().union(*(oracle(row,20) for row in roster))
            require(expected == groups[tag], ("pilot",tag))
        if selected(options.part,"repeated"):
            for r,q in permutations(primes,2):
                require(all(gcd(a,b)>1 for a,b,c in oracle((r,r,q),20)), ("pilot repeated",r,q))
    else:
        for family,count in LOW_CENSUS.items():
            if selected(options.part,family):
                require(len(groups[family]) == count, ("complete value census",family))
        if selected(options.part,"repeated"):
            compare_repeated_full(repeated_labels,repeated_counts)
        if selected(options.part,"literal"):
            expected = json.loads(LITERAL_CENSUS.read_bytes())
            for q in (13,14):
                want = {tuple(row["values"]) for row in expected[str(q)]["records"]}
                require(groups[f"literal-{q}"] == want, ("incomplete literal equality list",q))
        if selected(options.part,"cube"):
            cube_jobs = [tuple(args[2:]) for name,args in completed if name == "cube"]
            required = cube_comparison()
            require(len(cube_jobs) == len(required) and set(cube_jobs) == required.keys(),
                    "incomplete single-cube replay partition")
            print(f"Verified both single-cube root counts and the marked witnesses in all {len(cube_jobs)} jobs.",
                  flush=True)
    repeated = groups.pop("repeated", None)
    print("completed",len(plan),"jobs; distinct nonprimitive value triples:",
          {k:len(v) for k,v in sorted(groups.items())},flush=True)
    if repeated is not None:
        print("repeated-prime primitive hits:", len(repeated), flush=True)
        print(f"Repeated-prime coverage: {repeated_counts['lines']:,} factor lines and "
              f"{repeated_counts['inverse_targets']:,} inverse targets.", flush=True)
        print(f"Repeated-prime equality counts over {len(repeated_labels)} ordered prime pairs: "
              f"{repeated_counts['exact_equalities']} exact, {repeated_counts['zero_rejections']} zero-coordinate, "
              f"{repeated_counts['imprimitive_rejections']} imprimitive.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part",choices=("low","literal","all",*LOW_FAMILIES))
    parser.add_argument("--pilot",action="store_true",help="small heights with unfiltered exact cross-check")
    check = parser.add_mutually_exclusive_group()
    check.add_argument("--check-literal-reference", action="store_true",
                       help="recompute the complete literal modular comparison without the root kernel")
    check.add_argument("--check-cube-reference", action="store_true",
                       help="recompute the complete forward single-cube counts and witnesses")
    parser.add_argument("--work",type=Path,help="new or resumable directory for executables and completed rows")
    parser.add_argument("--jobs",type=int,default=1)
    args = parser.parse_args()
    require(args.jobs > 0, "positive worker count required")
    require(not args.check_literal_reference or (args.part == "literal" and not args.pilot),
            "--check-literal-reference requires a full literal scope")
    require(not args.check_cube_reference or (args.part == "cube" and not args.pilot),
            "--check-cube-reference requires a full single-cube scope")
    if args.work:
        args.work.mkdir(parents=True,exist_ok=True)
        main(args.work.resolve(),args)
    else:
        with tempfile.TemporaryDirectory() as work:
            main(Path(work),args)
