#!/usr/bin/env python3
"""Reproduce the high carrier searches for the eleven rows with gcd(b,30)=1."""

import argparse
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from hashlib import sha256
import json
from math import gcd, prod
from pathlib import Path
import subprocess
import sys
import tempfile
from time import monotonic


HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "domain")]
import check as dense
import forward as sparse
from inputs import LOWER, SOURCE_INPUTS, Parameters, squarefree_rows
from verify import COLUMNS, METHODS, build_engines, control


ROWS = tuple((d, k) for d, end in ((1, 30), (2, 29)) for k in range(25, end+1))
PLACEMENTS = ("fifth", "eleventh", "cube")
COMPARISON = HERE / "transcripts/carriers/coprime.json"
TOTAL_LABELS = 3_965_315_718
CUTOFF = 89
PIVOT_TILE = 60000
DIVISOR_TILE = 256


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encode(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def read(path):
    return json.loads(path.read_bytes())


def digest(data):
    return sha256(data).hexdigest()


def certified_bounds(d, k):
    if d == 1:
        rows = [r for r in squarefree_rows() if r["k"] == k]
        require(tuple(r["placement"] for r in rows) == PLACEMENTS, ("squarefree placements", k))
        return tuple(Parameters(d, k, r["height_exponent"], r["b_cap"],
                                (r["radical_thousandths"] * r["primorial"] - 1) // 1000)
                     for r in rows)
    height, double = map(read, SOURCE_INPUTS[:2])
    require(tuple(height["placements"]) == PLACEMENTS, ("double-radical placements", k))
    primorial = prod(sparse.primes_through(113)[:k])
    b_cap = double["D2_b_inclusive"][str(k)]
    # The D=2 endpoint certificate rejects height (b_cap+1)^11 in all
    # placements except the k=29 eleventh total, rejected at R=P_29.
    if k <= 26:
        height_bits = height["strict_binary_caps"]["2"][str(k)]
    else:
        height_bits = [((b_cap+1)**11-1).bit_length()] * len(PLACEMENTS)
    radical_thousandths = double["D2_radical_thousandths"][str(k)]
    require(len(height_bits) == len(radical_thousandths) == len(PLACEMENTS),
            ("double-radical placement caps", k))
    return tuple(Parameters(d, k, h, b_cap, (u * primorial - 1) // 1000)
                 for h, u in zip(height_bits, radical_thousandths))


def parameters(d, k):
    bounds = certified_bounds(d, k)
    return Parameters(d, k, max(r.height_bits for r in bounds), max(r.b_cap for r in bounds),
                      max(r.radical_cap for r in bounds))


def check_applied_bounds(row):
    for name, bound in zip(PLACEMENTS, certified_bounds(row.loss, row.support), strict=True):
        require(row.height_bits >= bound.height_bits,
                f"{row.loss}-{row.support} {name} height cap omits part of the certified domain")
        require(row.b_cap >= bound.b_cap,
                f"{row.loss}-{row.support} {name} base cap {row.b_cap} is below {bound.b_cap}")
        require(row.radical_cap >= bound.radical_cap,
                f"{row.loss}-{row.support} {name} radical cap omits part of the certified domain")


def comparison():
    rows = read(COMPARISON)
    require(rows.keys() == {f"{d}-{k}" for d, k in ROWS}, "expected all eleven high coprime rows")
    require(sum(record["domain"]["carrier_labels"] for record in rows.values()) == TOTAL_LABELS,
            "incorrect total for the eleven high coprime domains")
    return rows


def sparse_pivots(limit, prime_pool, value=1, omega=0, start=0):
    if omega:
        yield value, omega
    for i in range(start, len(prime_pool)):
        p = prime_pool[i]
        if value*p > limit:
            break
        yield from sparse_pivots(limit, prime_pool, value*p, omega+1, i+1)


def sparse_domain(row):
    height = 1 << row.height_bits
    q = sparse.root(height, 15)
    b_cap = min(row.b_cap, sparse.root(height, 11))
    pool = sparse.primes_through(1000)
    p_cap = row.radical_cap // prod(pool[:row.support-1])
    b_primes = sparse.primes_through(min(p_cap, b_cap))[3:]
    product_cap = min(row.loss*row.radical_cap, sparse.root(1 << (103*row.height_bits-30), 165))
    omitted = sparse.forbidden_residues()
    cube, fifth = (sparse.root(height, e) for e in (3, 5))
    records = []
    for b, omega in sparse_pivots(b_cap, b_primes):
        if b % 31 in omitted:
            continue
        cap = sparse.pivot_cap(b, height, cube, fifth, product_cap) // b
        quota = sparse.quota(b, row.support-omega, q*q, cap, row.loss, pool, (CUTOFF,))
        if quota is not None:
            size, _, minimum = quota
            records.append((b, size, minimum))
    return sorted(records), sparse.carriers(q, CUTOFF)


def dense_domain(row):
    height = 1 << row.height_bits
    q = dense.int_root(height, 15)
    b_cap = min(row.b_cap, dense.int_root(height, 11))
    pool = dense.prime_list(1000)
    p_cap = row.radical_cap // prod(pool[:row.support-1])
    b_primes = dense.prime_list(min(p_cap, b_cap))[3:]
    radicals, supports = dense.support_map(b_cap, b_primes)
    product_cap = min(row.loss*row.radical_cap, dense.int_root(1 << (103*row.height_bits-30), 165))
    omitted = dense.rejected_b()
    cube, fifth = (dense.int_root(height, e) for e in (3, 5))
    records = []
    for b in range(2, b_cap+1):
        if gcd(b, 30) != 1 or radicals[b] != b or b % 31 in omitted:
            continue
        required = row.support - supports[b]
        available = [p for p in pool if b % p]
        assert len(available) >= required > 0
        least = row.loss * prod(available[:required])
        b11 = b**11
        midpoint = 3**3 * 5**5 * b11**8
        if least*b > product_cap or not dense.powers_fit(least, height-b11, cube, fifth, midpoint):
            continue
        tame = [p for p in available if p >= 7]
        size = 1
        while prod(tame[:size]) <= q*q:
            size += 1
            assert size <= required
        minimum = dense.minimum_by_count(available, required, size-1, CUTOFF)
        least = row.loss * minimum
        require(least*b > product_cap or not dense.powers_fit(least, height-b11, cube, fifth, midpoint),
                ("insufficient prime quota", row, b))
        records.append((b, size, minimum))
    return records, dense.divisor_bank(q, CUTOFF)


def table(rows):
    return "".join("\t".join(map(str, row)) + "\n" for row in rows).encode("ascii")


def atomic_write(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        pending = Path(out.name)
        try:
            out.write(data)
            out.close()
            pending.replace(path)
        finally:
            pending.unlink(missing_ok=True)


def save_input(path, data):
    if path.exists():
        require(path.read_bytes() == data, ("different input in work directory", path))
    else:
        atomic_write(path, data)


def audit_output(stdout, ds, pivots):
    counts = [0]*len(COLUMNS)
    labels = [(d, e) for d, *_ in ds for e in (3, 5)]
    for line, label in zip(stdout.splitlines(), labels, strict=True):
        fields = line.split()
        require(len(fields) == 10 and fields[0] == "C", ("native witness or bad line", line))
        d, degree, tested, coprime, roots, plus, minus, witnessed = map(int, fields[1:-1])
        require((d, degree) == label and tested == pivots and 0 <= coprime <= tested
                and 0 <= plus <= roots and 0 <= minus <= roots and witnessed == 0
                and len(bytes.fromhex(fields[-1])) == 32, ("native counters", line))
        for i, count in enumerate((tested, coprime, roots, plus, minus, witnessed)):
            counts[i] += count
    return counts


def replay_tile(job):
    programs, program_ids, path, ds, bs, upper, source_id = job
    path.mkdir(parents=True, exist_ok=True)
    divisor_data, pivot_data = table(ds), table((b,) for b in bs)
    dpath, bpath = path / "divisors.tsv", path / "pivots.tsv"
    save_input(dpath, divisor_data)
    save_input(bpath, pivot_data)
    identity = {"divisors_sha256": digest(divisor_data), "pivots_sha256": digest(pivot_data),
                "source_sha256": source_id, "programs": program_ids, "lower": LOWER, "upper": upper}
    terminal = path / "result.json"
    if terminal.is_file():
        record = read(terminal)
        require(record["identity"] == identity, ("replay checkpoint differs", terminal))
    else:
        started = monotonic()
        outputs = {}
        for method in METHODS:
            command = [programs / method, dpath, bpath, "11", str(LOWER), str(upper)]
            run = subprocess.run(command, capture_output=True)
            if run.returncode or run.stderr:
                atomic_write(path / (method + ".stderr"), run.stderr)
                raise RuntimeError(f"{path.name} {method} failed with status {run.returncode}")
            outputs[method] = run.stdout.decode("ascii")
            audit_output(outputs[method], ds, len(bs))
        record = {"identity": identity, "outputs": outputs, "seconds": monotonic()-started}
    out = record["outputs"]
    require(out[METHODS[0]] == out[METHODS[1]], ("mismatched carrier engines", path))
    counts = audit_output(out[METHODS[0]], ds, len(bs))
    if not terminal.exists():
        atomic_write(terminal, encode(record))
        print(path.parent.name, path.name, counts[0], "carrier labels", flush=True)
    return counts, digest(out[METHODS[0]].encode("ascii"))


def row_replay(row, work, programs, program_ids, opts, source_id, expected):
    label = f"{row.loss}-{row.support}"
    with ProcessPoolExecutor(max_workers=min(opts.jobs, 2)) as executor:
        first = executor.submit(sparse_domain, row)
        second = executor.submit(dense_domain, row)
        records, ds = first.result()
        require((records, ds) == second.result(), ("independent domains disagree", label))
    bs = [b for b, _, _ in records]
    require(bs and ds, ("empty or invalid domain", label))
    upper = 1 << row.height_bits
    stats = {"D": row.loss, "k": row.support, "gcd_b_30": 1, "height_exponent": row.height_bits,
             "radical_cap_inclusive": row.radical_cap, "b_cap_inclusive": row.b_cap,
             "divisor_prime_cap": CUTOFF, "pivots": len(bs), "divisors": len(ds),
             "carrier_labels": 2*len(bs)*len(ds), "quota_sha256": digest(table(records)),
             "divisor_sha256": digest(table(ds))}
    for key, value in stats.items():
        require(value == expected["domain"][key],
                f"{label} {key} {value} differs from the recorded {expected['domain'][key]}")
    save_input(work / "domain.json", encode(stats))
    print(label, json.dumps(stats, sort_keys=True), flush=True)
    if opts.domain_only:
        return stats["carrier_labels"]
    if opts.pilot:
        bs, ds = bs[:1000], ds[:16]
    jobs = [(programs, program_ids, work / f"tile-{i//DIVISOR_TILE:03d}-{j//PIVOT_TILE:03d}",
             ds[i:i+DIVISOR_TILE], bs[j:j+PIVOT_TILE], upper, source_id)
            for i in range(0, len(ds), DIVISOR_TILE) for j in range(0, len(bs), PIVOT_TILE)]
    with ThreadPoolExecutor(max_workers=opts.jobs) as executor:
        outputs = list(executor.map(replay_tile, jobs))
    totals = [sum(counts[i] for counts, _ in outputs) for i in range(len(COLUMNS))]
    require(totals[0] == 2*len(bs)*len(ds) and totals[-1] == 0, ("incomplete search", label))
    summary = {"complete": not opts.pilot, "row": label, "aggregate": dict(zip(COLUMNS, totals)),
               "placements": list(PLACEMENTS), "primitive_solutions": [],
               "tiles_sha256": digest(encode([checksum for _, checksum in outputs]))}
    if not opts.pilot:
        require(summary == expected["result"], f"{label} full native output differs from the recorded result")
    save_input(work / "result.json", encode(summary))
    print(json.dumps(summary, sort_keys=True), flush=True)
    return stats["carrier_labels"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", nargs=2, action="append", type=int, metavar=("D", "K"),
                        help="select a row, repeatable (default: all eleven rows)")
    parser.add_argument("--work", type=Path, required=True, help="directory for resumable results")
    parser.add_argument("--jobs", type=int, default=4, help="parallel native tiles")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pilot", action="store_true", help="full domain check and a small native slice")
    mode.add_argument("--domain-only", action="store_true", help="regenerate and compare exact domains")
    opts = parser.parse_args()
    rows = [tuple(row) for row in opts.row] if opts.row else list(ROWS)
    if not __debug__ or opts.jobs < 1 or len(rows) != len(set(rows)) or not set(rows) <= set(ROWS):
        parser.error("use assertions, positive workers and distinct supported (D,k) rows")
    expected = comparison()
    subprocess.run([sys.executable, "-B", HERE / "older.py", "--bounds-only"], check=True)
    parameters_by_row = {}
    for d, k in rows:
        row = parameters(d, k)
        check_applied_bounds(row)
        parameters_by_row[f"{d}-{k}"] = row
    work = opts.work.resolve()
    if opts.pilot:
        work /= "pilot"
    work.mkdir(parents=True, exist_ok=True)
    sources = [Path(__file__), HERE / "verify.py", *(HERE / "domain" / (name + ".py")
                 for name in ("inputs", "forward", "check")), *SOURCE_INPUTS, COMPARISON,
               *(HERE / "engines" / (method + ".cpp") for method in METHODS)]
    source_id = digest(encode([digest(path.read_bytes()) for path in sources]))
    checked = {}
    with tempfile.TemporaryDirectory(prefix="baker-carrier-") as name:
        programs = Path(name)
        program_ids = {}
        if not opts.domain_only:
            build_engines(programs)
            control(programs)
            program_ids = {method: digest((programs / method).read_bytes()) for method in METHODS}
        for label, row in parameters_by_row.items():
            out = work / label
            out.mkdir(exist_ok=True)
            checked[label] = row_replay(row, out, programs, program_ids, opts, source_id, expected[label])
    if opts.row is None:
        total = sum(checked.values())
        require(checked.keys() == expected.keys() and total == TOTAL_LABELS,
                "incomplete coverage of the eleven high coprime rows")
        print(json.dumps({"complete": not (opts.pilot or opts.domain_only), "rows": len(checked),
                          "domain_carrier_labels": total}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
