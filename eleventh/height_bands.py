#!/usr/bin/env python3
"""Replay the literal cubic/fifth/eleventh height bands on portable inputs."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from gzip import compress, decompress
from hashlib import sha256
import json
from math import gcd
import os
from pathlib import Path
import shlex
import subprocess
import tempfile

from verify import COLUMNS, HERE, METHODS, build_engines, carrier_count_rows, check_completed, require

M2 = HERE/"legacy/artifacts/m2"
LOW = M2/"t1174-baker-residual-inputs/low/run-v1"
MID = M2/"t1120-squarefree-radical-24/smooth-carrier/adaptive-domain/full"
SEGMENTED = M2/"t1086-fifth-residual-height-184/independent/segmented.cpp"
UPPER_COMPARISON = M2/"t1086-fifth-residual-height-184/comparison.json"
UPPER_COMPARISON_SHA256 = "50e463667c57447c317c059efae155093dc121e4c8b1c2f49915e28d646575cd"
UPPER_BAND = (176, 184)
UPPER_POSITIVE_WITNESS = (8 * 3**20, 4 * 3**9, 160 * 3**33, 2)
LOW_DIVISORS_SHA256 = "61c5b9c4f9abd8fef07cfc265e2bac3bc26faf75c7b76140f5e3f1f5b305b3e0"
LOW_PIVOTS_SHA256 = "e608168d0ec5e1400ca225291e1d382aeb1bbc7b2b6ca75bb56ee04fc38583f1"
LOW_STREAM_SHA256 = "f54aa974d604ae062c06c4544e51a2cd4c18cdca67a2cc89b430eb706cb5f2af"
MID_STREAM_SHA256 = "549f57eb11712508011ec84d3836c90871fd1524f4f1a6f6d4a7610a446a19ce"
MID_DOMAIN_SHA256 = {
    "domain.json": "672aa230d7e9ba18240ca555c954e60b5dbd469c5fcb70998285c508b8ddb75f",
    "groups.tsv.gz": "d06d6c40d82630d455a8f1372eccaedd8a7bae4d13c176b655289d2788d972f2",
    "banks.tsv.gz": "9064015b1c96622899032d68b779656930ea53acfdf46c1cb41f13fa8afc7df7",
}
LOW_CARRIER_COUNTS = (2_984, 221_785_800)
MID_CARRIER_COUNTS = (352_614, 2_852_937_340)
MID_GROUPS = tuple(range(30))
REQUIRED_CARRIER_BANDS = ("lower-complement", *(f"middle-{i:02}" for i in MID_GROUPS))

# Each control uses a single eleventh-power base and the three signed placements.
ROOT_CONTROLS = {
    (152, 159, False): (18001, [1068, 438, 642]),
    (159, 176, False): (40013, [12680, 8465, 4278]),
    (*UPPER_BAND, True): (1001, [4706, 4617, 0]),
}
ALL_GCD_BRACKET_TOTALS = {
    (0, 120): [11_257, 7_880, 3_587],
    (120, 152): [7_097_567, 5_001_797, 2_272_091],
    (152, 159): [22_059_621, 15_540_997, 7_065_333],
    (159, 176): [869_487_798, 612_819_767, 278_559_637],
}

# (fifth-power base, eleventh-power base, cube base, signed chart).
EXPECTED_WITNESSES = {
    (0, 57): ((2187, 27, 354294, 1),),
    (0, 120): (
        (2187, 27, 354294, 1),
        (139968, 216, 181398528, 1),
        (1048576, 512, 8589934592, 1),
        (4194304, 1024, 137438953472, 0),
    ),
    (120, 152): (
        (11337408, 1944, 1190155742208, 0),
        (14348907, 2187, 1694577218886, 2),
        (16777216, 2048, 1099511627776, 2),
    ),
    (152, 159): (),
    (159, 176): (),
}
COUNT_FIELDS = ("signed_counts", "head", "tail", "roots", "root_brackets", "root_equalities")
REPORT_FIELDS = (
    "s", "q", "low_bits", "high_bits", "begin", "end", "primitive_only",
    "upper_minus_one", "complete", "last_a", "raw", "pivots", "witnesses",
    *COUNT_FIELDS,
)
CACHE_VERSION = 1


def bound_bytes(path, expected):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == expected, f"{path}: supplied evidence digest")
    return raw


def mid_groups():
    data = MID / "domain-v1"
    bound = {name: bound_bytes(data / name, digest) for name, digest in MID_DOMAIN_SHA256.items()}
    domain = json.loads(bound["domain.json"])
    rows = decompress(bound["groups.tsv.gz"]).splitlines()
    by_group = defaultdict(list)
    for line in rows:
        group, b, _ = map(int, line.split())
        by_group[group].append(b)
    roster = list(MID_GROUPS)
    require([spec["group"] for spec in domain["groups"]] == roster
            and sorted(by_group) == roster, "middle group coverage")
    bank = decompress(bound["banks.tsv.gz"]).splitlines(keepends=True)
    labelled_pairs = 0
    for spec in domain["groups"]:
        i = spec["group"]
        group_bank = [line for line in bank if int(line.split()[-1]) <= spec["last_cut"]]
        divisors = b"".join(group_bank)
        pivots = b"".join(f"{n}\n".encode() for n in by_group[i])
        require(sha256(divisors).hexdigest() == spec["divisor_sha256"] and
                sha256(pivots).hexdigest() == spec["pivot_sha256"], f"middle group {i}: inputs")
        require((len(by_group[i]), len(group_bank)) == (spec["population"], spec["divisors"]),
                f"middle group {i}: dimensions")
        labelled_pairs += 2 * len(group_bank) * len(by_group[i])
        yield i, divisors, pivots
    require(labelled_pairs == domain["carrier_labeled_pairs"] == MID_CARRIER_COUNTS[1], "middle rectangle")


def check_carrier_stream(output, expected, divisors, pivots, scope):
    require(output == expected, f"{scope}: ordered stream differs from reference")
    rows, totals = carrier_count_rows(output, divisors, pivots, scope)
    return rows, totals[0]


def stored_carrier_bands():
    """Check complete archived arithmetic streams before a quick audit or replay."""
    low_input = LOW / "input"
    low_run = LOW / "full"
    divisors = bound_bytes(low_input / "divisors.tsv", LOW_DIVISORS_SHA256)
    pivots = bound_bytes(low_input / "pivots.tsv", LOW_PIVOTS_SHA256)
    lower = bound_bytes(low_run / "original.stdout", LOW_STREAM_SHA256)
    require(lower == (low_run / "alternate.stdout").read_bytes(), "lower complement archived streams")
    row_count, totals = carrier_count_rows(lower, divisors, pivots, "lower complement archived stream")
    result = json.loads((low_run / "result.json").read_bytes())
    require((row_count, totals[0]) == LOW_CARRIER_COUNTS and
            (result["rows"], result["divisors"], result["pivots"]) == (row_count, 1492, 74325) and
            result["aggregate"] == dict(zip(COLUMNS, totals, strict=True)) and
            result["ordered_stream_sha256"] == LOW_STREAM_SHA256 and
            result["witnesses"] == [], "lower complement archived aggregate")
    bands = [("lower-complement", divisors, pivots, 176, 184, lower)]

    mid_run = MID / "run-v1"
    raw = decompress((mid_run / "counts.tsv.gz").read_bytes())
    require(sha256(raw).hexdigest() == MID_STREAM_SHA256, "middle archived stream digest")
    grouped = defaultdict(list)
    for line in raw.splitlines(keepends=True):
        group, record = line.split(b" ", 1)
        grouped[int(group)].append(record)
    require(list(grouped) == list(MID_GROUPS), "middle archived group coverage")
    result = json.loads((mid_run / "result.json").read_bytes())
    group_counts = []
    mid_rows = 0
    for group, divisors, pivots in mid_groups():
        scope = f"middle-{group:02}"
        expected = b"".join(grouped[group])
        row_count, totals = carrier_count_rows(expected, divisors, pivots, f"{scope} archived stream")
        mid_rows += row_count
        group_counts.append(totals)
        bands.append((scope, divisors, pivots, 184, 201, expected))
    sums = list(map(sum, zip(*group_counts, strict=True)))
    require((mid_rows, sums[0]) == MID_CARRIER_COUNTS and
            result["counts_decoded_sha256"] == MID_STREAM_SHA256 and
            result["group_counts"] == group_counts and result["counts"] == sums and
            result["complete"] is True and result["exact_witnesses"] == [],
            "middle archived aggregate")
    return bands


def mid_replay(work, threads, checkpoint=None):
    bands = stored_carrier_bands()
    build_engines(work)
    engines = {method: sha256((work/method).read_bytes()).hexdigest() for method in METHODS}
    if checkpoint is not None:
        checkpoint = checkpoint/"carrier-bands"
        checkpoint.mkdir(parents=True, exist_ok=True)

    def run(job):
        band, method = job
        name, divisors, pivots, lo, hi, expected = band
        dp, bp = work / f"{name}-divisors.tsv", work / f"{name}-pivots.tsv"
        args = ["11", str(2**lo), str(2**hi)]
        path = None
        if checkpoint is not None:
            binding = [CACHE_VERSION, engines[method], args, sha256(divisors).hexdigest(),
                       sha256(pivots).hexdigest()]
            key = sha256(encoded_json(binding)).hexdigest()
            path = checkpoint/f"{name}-{method}-{key}.stdout.gz"
        cached = path is not None and path.is_file()
        if cached:
            output = decompress(path.read_bytes())
        else:
            output = subprocess.check_output([work/method, dp, bp, *args])
        counts = check_carrier_stream(output, expected, divisors, pivots, f"{name} {method}")
        if path is not None and not cached:
            atomic_write(path, compress(output, compresslevel=3, mtime=0))
        status = "checkpoint verified" if cached else "reproduced"
        print(f"{name} {method} {status}", flush=True)
        return (name, method), counts

    for name, divisors, pivots, *_ in bands:
        (work / f"{name}-divisors.tsv").write_bytes(divisors)
        (work / f"{name}-pivots.tsv").write_bytes(pivots)
    jobs = [(band, method) for band in bands for method in METHODS]
    required = {(name, method) for name in REQUIRED_CARRIER_BANDS for method in ("digit", "newton")}
    check_completed([(band[0], method) for band, method in jobs], required, "scheduled carrier bands")
    with ThreadPoolExecutor(max_workers=threads) as pool:
        completed = list(pool.map(run, jobs))
    check_completed([label for label, _ in completed], required, "completed carrier bands")
    counts = dict(completed)
    for method in METHODS:
        lower = counts["lower-complement", method]
        middle = [counts[f"middle-{i:02}", method] for i in MID_GROUPS]
        middle_total = tuple(map(sum, zip(*middle)))
        require(lower == LOW_CARRIER_COUNTS, f"lower complement {method}: total carrier coverage")
        require(middle_total == MID_CARRIER_COUNTS, f"middle interval {method}: total carrier coverage")
        print(f"{method} lower complement: {lower[0]:,} count rows, {lower[1]:,} labels, no witnesses")
        print(f"{method} middle interval: {middle_total[0]:,} count rows, {middle_total[1]:,} labels, no witnesses")
    print("carrier bands verified: 2 lower-complement streams and 60 middle group streams", flush=True)


def build_segmented(work):
    prefix = os.environ.get("ARITH_PREFIX")
    flags = []
    if prefix:
        include, lib = Path(prefix)/"include", Path(prefix)/"lib"
        flags = ["-I", str(include), "-L", str(lib), f"-Wl,-rpath,{lib}"]
    exe = work/"segmented"
    compiler = shlex.split(os.environ.get("CXX", "g++"))
    subprocess.run([*compiler, "-std=c++20", "-O3", *flags,
                    str(SEGMENTED), "-lgmpxx", "-lgmp", "-o", exe], check=True)
    return exe


def floor_root(n, exponent):
    first, last = 0, 1 << ((n.bit_length() + exponent - 1) // exponent)
    while first < last:
        middle = (first + last + 1) // 2
        if middle**exponent <= n:
            first = middle
        else:
            last = middle - 1
    return first


def signed_intervals(b, low, cap, last_a):
    y = b**11
    return [
        [2 if y > low else max(2, floor_root(low - y, 5) + 1), floor_root(cap - y, 5)],
        [max(2, floor_root(max(low, y), 5) + 1), last_a],
        [2, floor_root(y - 1, 5) if y > low else 1],
    ]


def allowed_charts():
    cubes = {pow(n, 3, 31) for n in range(31)}
    fifth = {pow(n, 5, 31) for n in range(31)}
    masks = {}
    for r in range(31):
        signs = ((a + r, a - r, r - a) for a in fifth)
        possible = {sign for row in signs for sign, value in enumerate(row) if value % 31 in cubes}
        masks[r] = sum(1 << sign for sign in possible)
    return masks


CHART_MASKS = allowed_charts()


def native_segment(exe, lo, hi, first, last, primitive):
    mode = "primitive" if primitive else "all-gcd"
    command = [exe, "3", "11", str(lo), str(hi), str(first), str(last), mode]
    return json.loads(subprocess.check_output(command))


def validate_chunk(out, lo, hi, first, last, primitive):
    scope = f"signed band ({lo},{hi}], pivots [{first},{last})"
    header = {"s": 3, "q": 11, "low_bits": lo, "high_bits": hi,
              "begin": first, "end": last, "primitive_only": primitive,
              "upper_minus_one": False, "complete": True}
    for field, value in header.items():
        require(type(out.get(field)) is type(value) and out[field] == value, f"{scope}: {field}")
    low, cap = 2**lo, 2**hi
    last_a = floor_root(cap, 5)
    stop = floor_root(cap, 11) + 1
    require(2 <= first < last <= stop, f"{scope}: requested pivot bounds")
    require(out["last_a"] == last_a and out["raw"] == (last_a - 1) * (last - first),
            f"{scope}: raw rectangle")

    require(len(out["pivots"]) == last - first, f"{scope}: pivot coverage")
    geometry = [0, 0, 0]
    for b, row in zip(range(first, last), out["pivots"], strict=True):
        intervals = signed_intervals(b, low, cap, last_a)
        source = not primitive or gcd(b, 30) == 1
        chart_mask = CHART_MASKS[pow(b, 11, 31)] if primitive else 7
        chart_mask = chart_mask if source else 0
        require(row["b"] == b and row["intervals"] == intervals and row["source_allowed"] is source
                and row["chart_mask"] == chart_mask, f"{scope}: pivot {b}")
        for sign, (start, end) in enumerate(intervals):
            geometry[sign] += max(0, end - start + 1)

    for field in COUNT_FIELDS:
        numbers = out[field]
        require(len(numbers) == 3 and all(type(n) is int and n >= 0 for n in numbers),
                f"{scope}: invalid {field}")
    require(out["signed_counts"] == geometry, f"{scope}: signed counts")
    witnesses = set()
    equalities = [0, 0, 0]
    for row in out["witnesses"]:
        require(len(row) == 4 and all(type(n) is int for n in row), f"{scope}: malformed witness")
        a, b, c, sign = row
        require(0 <= sign < 3 and 2 <= a <= last_a and first <= b < last and c >= 1,
                f"{scope}: witness bounds {row}")
        x, y, z = a**5, b**11, c**3
        require((x + y, x - y, y - x)[sign] == z and low < max(x, y, z) <= cap,
                f"{scope}: signed witness equation and height {row}")
        require(not primitive and gcd(gcd(a, b), c) > 1, f"{scope}: witness gcd {row}")
        require(tuple(row) not in witnesses, f"{scope}: duplicate witness {row}")
        witnesses.add(tuple(row))
        equalities[sign] += 1

    if (lo, hi) in EXPECTED_WITNESSES or primitive:
        expected = () if primitive else EXPECTED_WITNESSES[(lo, hi)]
        require(witnesses == {row for row in expected if first <= row[1] < last},
                f"{scope}: exact witness list")
    elif (lo, hi) == UPPER_BAND and first <= UPPER_POSITIVE_WITNESS[1] < last:
        require(UPPER_POSITIVE_WITNESS in witnesses, f"{scope}: upper positive control")
    require(out["root_equalities"] == equalities, f"{scope}: root equalities and witnesses")
    for sign in range(3):
        count, head, tail, roots, brackets, equal = (out[k][sign] for k in COUNT_FIELDS)
        require(equal <= brackets == roots <= tail <= head <= count and (primitive or tail == roots),
                f"{scope}: filter counts for sign {sign}")
    control = ROOT_CONTROLS.get((lo, hi, primitive))
    if control:
        pivot, expected = control
        if (first, last) == (pivot, pivot + 1):
            require(out["root_brackets"] == expected,
                    f"{scope}: exact root control expected {expected}, got {out['root_brackets']}")


def upper_primitive_reference():
    raw = UPPER_COMPARISON.read_bytes()
    require(sha256(raw).hexdigest() == UPPER_COMPARISON_SHA256, "upper primitive band: comparison digest")
    comparison = json.loads(raw)
    lo, hi = UPPER_BAND
    require((comparison["lower_exclusive"], comparison["upper_inclusive"]) == (2**lo, 2**hi),
            "upper primitive band: comparison interval")
    rows = [row for row in comparison["rows"] if (row["s"], row["q"]) == (3, 11)]
    require(len(rows) == 1, "upper primitive band: comparison must contain one (3,11) row")
    return rows[0]


def check_upper_primitive_totals(totals, reference):
    check_bracket_totals(totals, reference["independent_brackets"], "upper primitive band")
    for field in ("raw", "raw_pivots", "source_pivots", "signed_counts", "witnesses"):
        require(totals[field] == reference[field], f"upper primitive band: comparison {field}")


def check_bracket_totals(totals, brackets, scope):
    require(totals["root_brackets"] == brackets,
            f"{scope}: exact root bracket totals expected {brackets}, got {totals['root_brackets']}")


def encoded_json(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":")).encode()


def atomic_write(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        handle.write(data)
    Path(handle.name).replace(path)


def save_chunk(path, binding, report):
    payload = {field: report[field] for field in REPORT_FIELDS}
    record = {"binding": binding, "sha256": sha256(encoded_json(payload)).hexdigest(), "report": payload}
    atomic_write(path, encoded_json(record) + b"\n")


def load_chunk(path, binding):
    record = json.loads(path.read_bytes())
    require(record["binding"] == binding, f"{path}: engine or cache version changed")
    report = record["report"]
    require(record["sha256"] == sha256(encoded_json(report)).hexdigest(), f"{path}: damaged checkpoint")
    return report


def pivot_chunks(stop, size):
    return [(first, min(first + size, stop)) for first in range(2, stop, size)]


def check_pivot_partition(results, stop, scope):
    next_pivot, checked = 2, 0
    for chunk in results:
        first, last = chunk["begin"], chunk["end"]
        require(first == next_pivot and first < last <= stop,
                f"{scope}: expected pivot interval starting at {next_pivot}, got [{first},{last})")
        require(chunk["pivots"] == last - first, f"{scope}: pivot count in [{first},{last})")
        next_pivot = last
        checked += chunk["pivots"]
    require(next_pivot == stop,
            f"{scope}: pivot partition ends at {next_pivot}, expected {stop} (exclusive)")
    return checked


def low_replay(work, lo, hi, threads, primitive=False, checkpoint=None):
    exe = build_segmented(work)
    mode = "primitive" if primitive else "all-gcd"
    scope = f"{mode} band ({lo},{hi}]"
    reference = upper_primitive_reference() if primitive and (lo, hi) == UPPER_BAND else None
    bracket_totals = None if primitive else ALL_GCD_BRACKET_TOTALS.get((lo, hi))
    if control := ROOT_CONTROLS.get((lo, hi, primitive)):
        pivot, _ = control
        output = native_segment(exe, lo, hi, pivot, pivot + 1, primitive)
        validate_chunk(output, lo, hi, pivot, pivot + 1, primitive)
        label = "upper primitive" if reference else scope
        print(f"{label} root control at b={pivot}: {output['root_brackets']} exact brackets", flush=True)
    if checkpoint is not None:
        checkpoint = checkpoint/f"low-{lo}-{hi}-{mode}"
        checkpoint.mkdir(parents=True, exist_ok=True)
    binding = {"version": CACHE_VERSION, "source_sha256": sha256(SEGMENTED.read_bytes()).hexdigest(),
               "engine_sha256": sha256(exe.read_bytes()).hexdigest()}
    stop = floor_root(2**hi, 11) + 1
    chunks = pivot_chunks(stop, 384 if hi == 184 else 16)

    def run(bounds):
        first, last = bounds
        path = None if checkpoint is None else checkpoint/f"chunk-{first:06}.json"
        cached = path is not None and path.is_file()
        if cached:
            out = load_chunk(path, binding)
        else:
            out = native_segment(exe, lo, hi, first, last, primitive)
        validate_chunk(out, lo, hi, first, last, primitive)
        if path is not None and not cached:
            save_chunk(path, binding, out)
        summary = {field: out[field] for field in (*COUNT_FIELDS, "begin", "end", "raw", "witnesses")}
        summary.update(pivots=len(out["pivots"]), source_pivots=sum(p["source_allowed"] for p in out["pivots"]),
                       chart_pivots=sum(p["chart_mask"] != 0 for p in out["pivots"]), cached=cached)
        return summary

    with ThreadPoolExecutor(max_workers=threads) as pool:
        results = []
        progress_step = max(32, len(chunks) // 10)
        for result in pool.map(run, chunks):
            results.append(result)
            if len(results) % progress_step == 0:
                print(f"{mode} band ({lo},{hi}], {len(results)}/{len(chunks)} chunks verified", flush=True)
    totals = {field: [sum(chunk[field][sign] for chunk in results) for sign in range(3)]
              for field in COUNT_FIELDS}
    totals.update({field: sum(chunk[field] for chunk in results) for field in ("raw", "source_pivots", "chart_pivots")})
    totals.update(raw_pivots=check_pivot_partition(results, stop, scope),
                  witnesses=sorted(row for chunk in results for row in chunk["witnesses"]))
    if not primitive and (lo, hi) in EXPECTED_WITNESSES:
        expected = sorted(map(list, EXPECTED_WITNESSES[lo, hi]))
        require(totals["witnesses"] == expected, f"{scope}: whole-band witness list")
    if reference is not None:
        check_upper_primitive_totals(totals, reference)
    if bracket_totals is not None:
        check_bracket_totals(totals, bracket_totals, scope)
    coverage = f"{totals['raw_pivots']:,} checked pivot labels"
    if primitive:
        coverage += (f", {totals['source_pivots']:,} coprime to 30 and "
                     f"{totals['chart_pivots']:,} retained by the mod-31 test")
    print(f"{mode} band ({lo},{hi}], {coverage}, "
          f"{len(totals['witnesses'])} hits, {len(results)} verified chunks "
          f"({sum(chunk['cached'] for chunk in results)} reused)", flush=True)
    print(json.dumps(totals, sort_keys=True), flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--middle",action="store_true",help="replay both 176--184 nonunit and 184--201 all-base carrier runs")
    parser.add_argument("--low",type=int,nargs=2,metavar=("LOW_BITS","HIGH_BITS"),
                        help="signed enumeration for this range, e.g. 0 120 or 159 176")
    parser.add_argument("--primitive", action="store_true",
                        help="enumerate the proof-scope primitive pivots coprime to 30 in band 176 184")
    parser.add_argument("--work", type=Path, help="retain validated checkpoints for a restart")
    parser.add_argument("--jobs",type=int,default=1)
    args=parser.parse_args()
    require(__debug__ and args.jobs>0 and (args.low or args.middle),"select a range")
    require(not args.primitive or tuple(args.low or ()) == UPPER_BAND, "--primitive requires --low 176 184")
    with tempfile.TemporaryDirectory() as temp:
        w=Path(temp)
        if args.low:
            require(0<=args.low[0]<args.low[1]<=184 and args.low[1]>=11,"supported finite band")
            low_replay(w, *args.low, args.jobs, primitive=args.primitive, checkpoint=args.work)
        if args.middle:
            mid_replay(w, args.jobs, checkpoint=args.work)
