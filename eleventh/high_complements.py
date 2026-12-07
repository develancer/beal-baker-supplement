#!/usr/bin/env python3
"""Replay the eight small-radical complement rows for the literal (5,11,3) search."""

import argparse
from bisect import bisect_right
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, islice, product
import json
from math import gcd, isfinite, prod
import os
from pathlib import Path
from runpy import run_path
import shlex
import subprocess
import sys
import tempfile
from time import monotonic

from reference import primes_through, supports


HERE = Path(__file__).resolve().parent
SOURCES = HERE / "high_complements"
M2 = HERE / "legacy/artifacts/m2"
NORMALIZED = M2 / "t1104-mixed-radicals/thirtytwo/forward/forward.cpp"
DIRECT = M2 / "t1106-repeated-base-primes/independent/check.cpp"
RECOVERY = NORMALIZED.with_name("recovery.py")
LOGS = NORMALIZED.parent.parent / "cutoffs.py"
BOUNDS = M2 / "t1120-squarefree-radical-24/literal-baker-closure/replay.py"
STRATEGY = M2 / "strategy-after-t1102/verify_bounds.py"
EXPONENTS = (5, 11, 3)


@dataclass(frozen=True)
class Case:
    loss: int
    k: int
    ratio: Fraction | None
    b_cap: int
    selection: str
    supports: int
    pairs: int
    direct_cutoff: int
    shard_size: int = 2048
    count_digest: str | None = None

    def command_args(self):
        return [self.loss, self.k, self.b_cap, self.selection]


F = Fraction
CASES = {
    (3, 25): Case(3, 25, F(4), 1048575, "all", 16383, 211260040, 719),
    (3, 26): Case(3, 26, F(2), 1048575, "all", 625, 9036521, 719),
    (2, 27): Case(2, 27, F(7438, 1000), 1189412, "nonunit", 414836, 4912864294, 719,
                  shard_size=16384,
                  count_digest="fd4ae529febe65bc0b7ce07e48fcb1628b04bd924718a53d27dacf5fd740aeb7"),
    (2, 28): Case(2, 28, F(3441, 1000), 2097151, "nonunit", 16343, 284383749, 719,
                  count_digest="2adae39ae7f0db592b9663d8a11a4a4fa97c34f036bc8e1d9c78d4b36f467410"),
    (2, 29): Case(2, 29, F(1564, 1000), 3697661, "nonunit", 114, 2902338, 719,
                  count_digest="8c2c785640525d317b3ae7bf9ab1e19ab43aae59ac3e94e31511e93323cdc8d8"),
    (1, 31): Case(1, 31, F(81, 10), 16777215, "all", 1317585, 119737393605, 1028,
                  shard_size=32768),
    (1, 32): Case(1, 32, F(61, 20), 29581293, "all", 14837, 1982761400, 397),
    (1, 33): Case(1, 33, None, 59162587, "all", 5, 1038492, 397),
}

# The prime-product branches in Table 1 of the manuscript determine coverage.
REQUIRED_SELECTIONS = {
    **{(3, k): "all" for k in (25, 26)},
    **{(1, k): "all" for k in (31, 32, 33)},
    **{(2, k): "nonunit" for k in (27, 28, 29)},
}
REQUIRED_VISITS = 127_141_640_439


def check_case_roster():
    if CASES.keys() != REQUIRED_SELECTIONS.keys():
        missing = sorted(REQUIRED_SELECTIONS.keys() - CASES.keys())
        extra = sorted(CASES.keys() - REQUIRED_SELECTIONS.keys())
        raise ValueError(f"required prime-product rows differ (missing {missing}, extra {extra})")
    for (d, k), case in CASES.items():
        if (case.loss, case.k, case.selection) != (d, k, REQUIRED_SELECTIONS[d, k]):
            raise ValueError(f"row {(d, k)} differs from the required prime-product selection")


def complete_coverage(results, pilot):
    covered = set()
    pairs = 0
    for result in results:
        key = tuple(result["row"])
        if key in covered or key not in REQUIRED_SELECTIONS:
            raise ValueError(f"unexpected or duplicate completed prime-product row {key}")
        if result["selection"] != REQUIRED_SELECTIONS[key] or result["pilot"] is not pilot:
            raise ValueError(f"row {key} completed with a different selection or replay mode")
        covered.add(key)
        pairs += result["pairs"]
    if covered != REQUIRED_SELECTIONS.keys():
        raise ValueError(f"missing completed prime-product rows {sorted(REQUIRED_SELECTIONS.keys() - covered)}")
    if not pilot and pairs != REQUIRED_VISITS:
        raise ValueError(f"prime-product coverage has {pairs:,} visits, expected {REQUIRED_VISITS:,}")
    return {"complete": not pilot, "rows": len(covered), "pairs": pairs, "pilot": pilot}


def verify_bounds(case):
    """Run the exact, written-envelope cutoff checks for the selected row."""
    proof = run_path(str(BOUNDS))
    k, loss = case.k, case.loss
    primorial = proof["P"][k]
    if k == 33:
        strategy = run_path(str(STRATEGY))
        strategy["verify_log_two"]()
        strategy["height_cutoff"](strategy["SIGMA"], 284, 33)
        assert case.b_cap**11 < 2**284 <= (case.b_cap + 1)**11
        rows = strategy["verify_supports"]()
        assert len(rows) == case.supports
        return tuple(sorted((tuple(factors), radical) for radical, factors in rows))

    for name in proof["PLACEMENTS"]:
        proof["reject_radical"](k, loss, case.ratio * primorial, name)
        if loss == 2:
            if k == 29 and name == "eleventh":
                proof["reject_radical"](k, loss, primorial, name)
            else:
                proof["reject_height"](k, loss, case.b_cap + 1, 11, name)
        else:
            height = {25: 210, 26: 219, 31: 264, 32: 273}[k]
            proof["reject_height"](k, 1, 2, height, name)
            assert (case.b_cap + 1)**11 >= 2**height
    return None


def replacement_count(initial, pool, limit):
    """Count allowed supports by replacing primes of the initial primorial."""
    primorial = prod(initial)
    larger = pool[len(initial):]
    total = int(primorial <= limit)
    least = [prod(larger[:n]) for n in range(len(initial) + 1)]

    def additions(n, stop, cap, current=1):
        if n == 0:
            yield current
            return
        # Generate the largest selected prime first and recurse into its prefix.
        end = bisect_right(larger, cap // least[n - 1], hi=stop)
        for j in range(end - 1, n - 2, -1):
            p = larger[j]
            yield from additions(n - 1, j, cap // p, current * p)

    for n in range(1, min(len(initial), len(larger)) + 1):
        cap = limit * prod(initial[-n:]) // primorial
        if least[n] > cap:
            break
        added = sorted(additions(n, len(larger), cap))
        for omitted in combinations(initial, n):
            total += bisect_right(added, limit * prod(omitted) // primorial)
    return total


def roster(case, special):
    if special is not None:
        for factors, radical in special:
            assert prod(factors) == radical
            yield radical, factors
        return
    k = case.k
    initial = primes_through(151)[:k]
    primorial = prod(initial)
    assert len(initial) == k and case.ratio is not None
    limit = (case.ratio * primorial).__floor__()
    pool = primes_through(limit // prod(initial[:-1]))
    next_prime = primes_through(151)[k]
    # Omitting q from the first k primes costs a factor of at least p_(k+1)/q.
    # Thus evenness, and the presence of the repeated prime for D=2,3, are automatic.
    assert all(limit * q < primorial * next_prime for q in {2, case.loss} if q > 1)
    assert replacement_count(initial, pool, limit) == case.supports
    previous = ()
    for factors in supports(k, limit, (), pool):
        assert previous < factors and factors[0] == 2
        assert case.loss == 1 or case.loss in factors
        previous = factors
        yield prod(factors), factors


def chunks(rows, size):
    iterator = iter(rows)
    while block := list(islice(iterator, size)):
        yield block


def wire(rows):
    return "".join(f"{r} {' '.join(map(str, factors))}\n" for r, factors in rows).encode("ascii")


def execute(argv, raw=b"", timeout=1800):
    argv = list(map(str, argv))
    started = monotonic()
    result = subprocess.run(argv, input=raw, capture_output=True, timeout=timeout,
                            env=os.environ | {"LC_ALL": "C"})
    if result.returncode or result.stderr:
        raise RuntimeError(f"{shlex.join(argv)} returned {result.returncode}\n"
                           + result.stderr.decode(errors="replace"))
    return result.stdout, monotonic() - started


def compile_engines(work):
    compiler = shlex.split(os.environ.get("CXX", "c++"))
    prefix = os.environ.get("ARITH_PREFIX")
    flags = []
    if prefix:
        lib = Path(prefix).expanduser().resolve() / "lib"
        flags = [f"-I{lib.parent / 'include'}", f"-L{lib}", f"-Wl,-rpath,{lib}"]
    binaries = {}
    for name in ("normalized", "direct"):
        binary = work / name
        execute([*compiler, "-std=c++17", "-O3", *flags, SOURCES / f"{name}.cpp",
                 "-lgmpxx", "-lgmp", "-o", binary], timeout=120)
        binaries[name] = binary
    return binaries


def read_native(line, n, cap, selection, mask_cap):
    number, count, *rest = line.split(b"\t")
    assert int(number) == n
    count = int(count)
    assert 0 <= count <= cap
    survivors, hits = {}, []
    for field in rest:
        kind, *data = field.split(b",")
        if kind == b"S":
            b, mask = map(int, data)
            assert b not in survivors and 0 < b <= cap and 0 < mask < mask_cap
            assert selection == "all" or gcd(b, 30) > 1
            survivors[b] = mask
        else:
            assert kind == b"H"
            row = tuple(map(int, data))
            assert len(row) == 4 and 0 <= row[0] < 3 and row[2] <= cap
            hits.append(row)
    assert len(survivors) <= count and len(set(hits)) == len(hits)
    return count, survivors, set(hits)


def exact(witness, n, cap, selection, exponents=EXPONENTS):
    total, a, b, c = witness
    assert a * b * c == n and min(a, b, c) > 0 and b <= cap
    assert gcd(a, b) == gcd(a, c) == gcd(b, c) == 1
    assert selection == "all" or gcd(b, 30) > 1
    powers = [x**e for x, e in zip((a, b, c), exponents, strict=True)]
    assert 0 <= total < 3 and 2 * powers[total] == sum(powers)


def evaluate(case, section, binaries, recover):
    raw = wire(section)
    args = case.command_args()
    first = 401 if case.loss > 1 or case.k >= 32 else 131
    native, t1 = execute([binaries["normalized"], *args, first, 80], raw)
    direct, t2 = execute([binaries["direct"], *args, case.direct_cutoff, *EXPONENTS], raw)
    counts, witnesses = [], []
    survived = [0, 0]
    for (r, _), n_line, d_line in zip(section, native.splitlines(), direct.splitlines(), strict=True):
        n = r * case.loss
        count, n_survivors, n_hits = read_native(n_line, r, case.b_cap, case.selection, 4)
        count2, d_survivors, d_hits = read_native(d_line, r, case.b_cap, case.selection, 8)
        assert count == count2 and not n_hits
        for b in n_survivors.keys() | d_survivors.keys():
            assert n % b == 0 and gcd(b, n // b) == 1
        normalized_hits = {tuple(hit) for b, mask in n_survivors.items()
                           for hit in recover(n, b, mask)
                           if gcd(hit[1], hit[2]) == gcd(hit[1], hit[3]) == gcd(hit[2], hit[3]) == 1}
        assert normalized_hits == d_hits
        for hit in sorted(d_hits):
            exact(hit, n, case.b_cap, case.selection)
            witnesses.append((r, *hit))
        counts.append(count)
        survived[0] += len(n_survivors)
        survived[1] += len(d_survivors)
    assert not witnesses, witnesses
    return {"counts": counts, "modular_survivors": survived, "witnesses": witnesses,
            "stdout_sha256": [sha256(out).hexdigest() for out in (native, direct)],
            "seconds": [round(t1, 3), round(t2, 3)]}


def controls(binaries):
    execute([binaries["normalized"], "controls"], timeout=120)
    execute([sys.executable, "-B", RECOVERY, "pilot"], timeout=120)
    for k in range(1, 5):
        pool = primes_through(31)
        for ratio in (F(1), F(5, 2)):
            initial = pool[:k]
            limit = (ratio * prod(initial)).__floor__()
            literal = [ps for ps in combinations(pool, k) if prod(ps) <= limit]
            assert list(supports(k, limit, (), pool)) == literal
            assert replacement_count(initial, pool, limit) == len(literal)
    for loss, factors in ((1, (2, 3, 5)), (2, (2, 7, 11)), (3, (2, 3, 7, 11))):
        r = prod(factors)
        atoms = tuple(p * p if p == loss else p for p in factors)
        assignments = [tuple(prod(p for p, owner in zip(atoms, owners, strict=True) if owner == side)
                             for side in range(3)) for owners in product(range(3), repeat=len(atoms))]
        for cap in (1, 4, 9, 29, 30, 200):
            for selection in ("all", "nonunit"):
                eligible = sorted({b for _, b, _ in assignments
                                   if b <= cap and (selection == "all" or gcd(b, 30) > 1)})
                args = [loss, len(factors), cap, selection]
                raw = wire([(r, factors)])
                forward, _ = execute([binaries["normalized"], *args, 401, 0], raw)
                count, observed, hits = read_native(forward.strip(), r, cap, selection, 4)
                assert count == len(eligible) and observed == dict.fromkeys(eligible, 3) and not hits
                direct, _ = execute([binaries["direct"], *args, 23, 1, 1, 1], raw)
                d_count, _, d_hits = read_native(direct.strip(), r, cap, selection, 8)
                truth = {(total, a, b, c) for a, b, c in assignments if b in eligible
                         for total, term in enumerate((a, b, c)) if 2 * term == a + b + c}
                assert d_count == count and d_hits == truth
                for hit in d_hits:
                    exact(hit, r * loss, cap, selection, (1, 1, 1))


def encoded_record(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii")


def atomic_record(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        out.write(encoded_record(data) + b"\n")
    Path(out.name).replace(path)


def validate_shard(path, case, section_size, binding, index, input_digest, record):
    assert record["binding"] == binding and record["input_sha256"] == input_digest, path
    assert record["section"] == index and record["witnesses"] == [], path
    counts = record["counts"]
    assert type(counts) is list and len(counts) == section_size, path
    assert all(type(count) is int and 0 < count <= case.b_cap for count in counts), path
    survivors = record["modular_survivors"]
    assert type(survivors) is list and len(survivors) == 2, path
    pair_count = sum(counts)
    assert all(type(count) is int and 0 <= count <= pair_count for count in survivors), path
    seconds = record["seconds"]
    assert type(seconds) is list and len(seconds) == 2, path
    assert all(type(t) in (float, int) and isfinite(t) and t >= 0 for t in seconds), path
    outputs = record["stdout_sha256"]
    assert type(outputs) is list and len(outputs) == 2, path
    assert all(type(h) is str and len(h) == 64 and len(bytes.fromhex(h)) == 32 for h in outputs), path
    return pair_count


def replay(case, work, binaries, binding, jobs, pilot):
    special = verify_bounds(case)
    bank = roster(case, special)
    if pilot:
        bank = islice(bank, 8)
    work.mkdir(parents=True, exist_ok=True)
    recover = run_path(str(RECOVERY))["recover"]
    started = monotonic()
    print(f"D={case.loss}, k={case.k} starting {'pilot' if pilot else 'all supports'}", flush=True)

    def process(task):
        index, section = task
        path = work / f"{index:05d}.json"
        input_digest = sha256(wire(section)).hexdigest()
        if path.is_file():
            record = json.loads(path.read_bytes())
            terminal_digest = record.pop("payload_sha256")
            assert terminal_digest == sha256(encoded_record(record)).hexdigest(), path
            pair_count = validate_shard(path, case, len(section), binding, index, input_digest, record)
        else:
            record = evaluate(case, section, binaries, recover)
            record.update(binding=binding, input_sha256=input_digest, section=index)
            pair_count = validate_shard(path, case, len(section), binding, index, input_digest, record)
            atomic_record(path, record | {"payload_sha256": sha256(encoded_record(record)).hexdigest()})
        print(f"  shard {index}: {len(section)} radicals, {pair_count} pivots", flush=True)
        radical_counts = zip((r for r, _ in section), record["counts"], strict=True)
        census = "".join(f"{r} {count}\n" for r, count in radical_counts).encode("ascii")
        return len(section), pair_count, census, record

    number = pairs = 0
    census_digest = sha256()
    seconds = [0.0, 0.0]
    survived = [0, 0]
    tasks = enumerate(chunks(bank, case.shard_size))
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        pending = deque(pool.submit(process, task) for task in islice(tasks, jobs))
        while pending:
            n, p, census, record = pending.popleft().result()
            if (task := next(tasks, None)) is not None:
                pending.append(pool.submit(process, task))
            number += n
            pairs += p
            census_digest.update(census)
            survived = [x + y for x, y in zip(survived, record["modular_survivors"], strict=True)]
            seconds = [x + y for x, y in zip(seconds, record["seconds"], strict=True)]
    assert number == (min(case.supports, 8) if pilot else case.supports)
    if not pilot:
        assert pairs == case.pairs, (case, pairs)
        if case.count_digest:
            assert census_digest.hexdigest() == case.count_digest, case
    result = {"row": [case.loss, case.k], "selection": case.selection, "pilot": pilot,
              "b_cap": case.b_cap, "supports": number, "pairs": pairs, "placements": 3,
              "census_sha256": census_digest.hexdigest(),
              "modular_survivors": survived, "witnesses": [], "workers": jobs,
              "native_seconds_summed": [round(t, 3) for t in seconds],
              "elapsed_seconds": round(monotonic() - started, 3)}
    atomic_record(work / "result.json", result)
    print(json.dumps(result, sort_keys=True), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true")
    group.add_argument("--row", nargs=2, type=int, metavar=("D", "K"))
    parser.add_argument("--pilot", action="store_true", help="check the first eight supports of each row")
    parser.add_argument("--work", type=Path, required=True, help="directory retaining completed shards")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    if not __debug__ or args.jobs < 1:
        parser.error("positive job count and enabled assertions required")
    try:
        check_case_roster()
    except ValueError as exc:
        parser.error(str(exc))
    keys = list(CASES) if args.all else [tuple(args.row)]
    if any(key not in CASES for key in keys):
        parser.error(f"row must be one of {', '.join(f'{d},{k}' for d, k in CASES)}")
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="native-", dir=work) as directory:
        binaries = compile_engines(Path(directory))
        controls(binaries)
        input_files = (Path(__file__).resolve(), NORMALIZED, DIRECT, RECOVERY, LOGS, BOUNDS, STRATEGY,
                       HERE / "reference.py", *(SOURCES / f"{name}.cpp" for name in binaries))
        sources = {str(path.relative_to(HERE)): sha256(path.read_bytes()).hexdigest() for path in input_files}
        executables = {name: sha256(path.read_bytes()).hexdigest() for name, path in binaries.items()}
        binding = sha256(json.dumps([sources, executables], sort_keys=True).encode()).hexdigest()
        metadata = {"sources": sources, "executables": executables, "binding": binding}
        identity = work / f"engines-{binding}.json"
        atomic_record(identity, metadata)
        results = [replay(CASES[d, k], work / f"{d}-{k}" / ("pilot" if args.pilot else "full"),
                          binaries, binding, args.jobs, args.pilot) for d, k in keys]
        if args.all:
            summary = complete_coverage(results, args.pilot)
            print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
