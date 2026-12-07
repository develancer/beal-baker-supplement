"""Check every squarefree radical envelope and the full 30-prime band plan."""

import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import factorial, isqrt, prod
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parents[5]
RATIONAL = ROOT / "artifacts/m2/t1104-mixed-radicals/thirtytwo/cutoffs.py"
DYADIC = ROOT / "artifacts/m2/t1111-double-radical-25/fixed-base/reference/check.py"
REFERENCE = run_path(str(RATIONAL))
logs, m165, radical_envelope = (REFERENCE[key] for key in ("logs", "m165", "radical_envelope"))
baker_interval = run_path(str(DYADIC))["baker_interval"]

SIGMA = Q(103, 165)
HEIGHT_FLOOR = 2**184
PLACEMENTS = {"fifth": (3, 11), "eleventh": (3, 5), "cube": (5, 11)}
SUMMAND_POWERS = {"fifth": (3, 5), "cube": (5, 3)}
PRIMES = tuple(p for p in range(2, 114) if all(p % d for d in range(2, isqrt(p)+1)))
PRECISIONS = (256, 384, 512, 768, 1024)


def height_envelope(k, coefficient, log_height):
    tlo, thi = log_height
    mlo, mhi = (bound/165 for bound in logs(coefficient))
    ylo, yhi = SIGMA*tlo + mlo, SIGMA*thi + mhi
    assert 0 < ylo <= yhi
    glo, ghi = logs(Q(6, 5*factorial(k)))
    lower = glo + mlo - (1-SIGMA)*thi + k*logs(ylo)[0]
    upper = ghi + mhi - (1-SIGMA)*tlo + k*logs(yhi)[1]
    return (lower, upper), (1-SIGMA)*ylo-k*SIGMA


def check_pair(left, right, quantity):
    assert left[0] <= left[1] and right[0] <= right[1]
    assert left[0] > 0 and right[1] < 0, quantity
    return min(left[0], -right[1])


def verify_envelopes(table):
    assert table["D"] == 1 and table["k_inclusive"] == [23, 30] and len(PRIMES) == 30
    records = {}
    for row in table["rows"]:
        key = row["k"], row["placement"]
        assert key not in records, key
        records[key] = row
    expected = {(k, label) for k in range(23, 31) for label in PLACEMENTS}
    assert records.keys() == expected, "missing or extra envelope row"
    margins = []
    slope_margins = []
    caps = {}
    log_2 = logs(2)
    for k in range(23, 31):
        P = prod(PRIMES[:k])
        radical_gap = 62*logs(P)[0]-103*k
        assert radical_gap > 0, (k, "radical slope")
        slope_margins.append(radical_gap)
        for label, marks in PLACEMENTS.items():
            row = records[k, label]
            u, h, cap, prime_cap = (row[key] for key in ("radical_thousandths", "height_exponent", "b_cap", "max_prime"))
            scope = (k, label)
            assert tuple(row["summand_exponents"]) == marks and row["primorial"] == P, scope
            assert all(type(x) is int for x in (u, h, cap, prime_cap)) and u > 1000 and h > 1 and cap > 1, scope
            coefficient = m165(*marks)
            radical_scores = [radical_envelope(k, Q(P*edge, 1000), 1, coefficient) for edge in (u-1, u)]
            margins.append(check_pair(*radical_scores, (*scope, "radical endpoint")))
            low_height, _ = height_envelope(k, coefficient, tuple((h-1)*x for x in log_2))
            high_height, height_gap = height_envelope(k, coefficient, tuple(h*x for x in log_2))
            margins.append(check_pair(low_height, high_height, (*scope, "height endpoint")))
            low_b, _ = height_envelope(k, coefficient, tuple(11*x for x in logs(cap)))
            high_b, b_gap = height_envelope(k, coefficient, tuple(11*x for x in logs(cap+1)))
            margins.append(check_pair(low_b, high_b, (*scope, "base endpoint")))
            assert min(height_gap, b_gap) > 0, (*scope, "height and base slopes")
            slope_margins.extend((height_gap, b_gap))

            upper = (u*P-1)//1000
            assert prime_cap == (u*PRIMES[k-1]-1)//1000 == upper*PRIMES[k-1]//P, scope
            caps[k, label] = upper, 2**h, cap

    return caps, {"rows_checked": len(records), "endpoint_signs": 2*len(margins),
                  "slope_signs": len(slope_margins), "min_directed_sign_margin": str(min(margins)),
                  "min_directed_slope_margin": str(min(slope_margins))}


def last_true(limit, predicate):
    low, high = 0, limit+1
    while high-low > 1:
        middle = (low+high)//2
        if predicate(middle):
            low = middle
        else:
            high = middle
    return low


def exact_band_test(label, L, W):
    if label == "eleventh":
        threshold = 8**8 * L**15

        def permits(b):
            return HEIGHT_FLOOR < b**11 < W and threshold < 5**5*3**3*b**103

        return permits

    p, r = SUMMAND_POWERS[label]
    target, multiplier = L**165, W**(11*p)

    def permits(b):
        B = b**11
        return B+1 < W and target < (W-B)**(11*r)*B**15*multiplier

    return permits


def check_window(label, L, W, cap, interval):
    permits = exact_band_test(label, L, W)
    if interval is not None:
        assert isinstance(interval, list) and len(interval) == 2, interval
        low, high = interval
        assert type(low) is int and type(high) is int and 1 <= low <= high <= cap, interval
        assert permits(low) and permits(high), "included endpoint fails exact comparison"
        assert low == 1 or not permits(low-1), "omitted lower neighbor"
        assert high == cap or not permits(high+1), "omitted upper neighbor"
        return

    if label == "eleventh":
        last = last_true(cap, lambda b: b**11 < W)
        assert last == 0 or not permits(last), "empty eleventh window omits its largest possible b"
        return

    last = last_true(cap, lambda b: b**11+1 < W)
    if last:
        _, r = SUMMAND_POWERS[label]
        left = last_true(last, lambda b: (15+11*r)*b**11 <= 15*W)
        assert all(not permits(b) for b in {max(1, left), min(last, left+1)}), "empty summand window omits its maximum"


def check_baker_ceiling(R, W):
    for bits in PRECISIONS:
        _, _, lower, upper = baker_interval(R, 30, bits)
        target = W << bits
        if upper <= target:
            return bits
        assert lower <= target, "claimed integer ceiling lies below the Baker height bound"
    raise ArithmeticError(f"unresolved Baker height ceiling at R={R}")


def verify_bands(plan, caps):
    P = prod(PRIMES)
    assert plan["k"] == 30 and plan["primorial"] == P and plan["placement_order"] == list(PLACEMENTS)
    chart_ends = {caps[30, label][0] for label in PLACEMENTS}
    max_end = max(chart_ends)
    previous = P-1
    coverage = {label: Counter() for label in PLACEMENTS}
    directed = Counter()
    for index, row in enumerate(plan["bands"]):
        L, U, prime_cap = (row[name] for name in ("low_R", "high_R", "max_prime"))
        assert row["band"] == index, (index, "band index")
        assert all(type(value) is int for value in (L, U, prime_cap))
        assert L == previous+1 and L <= U <= max_end, (index, "gap or overlap")
        assert not any(L <= end < U for end in chart_ends), (index, "band straddles a chart cap")
        assert prime_cap == U*PRIMES[-1]//P, (index, "prime cap")
        if "upper_thousandths" in row:
            assert type(row["upper_thousandths"]) is int and U == (row["upper_thousandths"]*P-1)//1000
        previous = U
        for label, interval, W in zip(PLACEMENTS, row["bounds"], row["height_ceilings"], strict=True):
            end, height, cap = caps[30, label]
            stats = coverage[label]
            if L > end:
                assert interval is None and W is None, (index, label, "inactive chart")
                stats["inactive_bands"] += 1
                continue
            assert type(W) is int and 0 < W <= height, (index, label, "height ceiling")
            if W < height:
                bits = check_baker_ceiling(U, W)
                directed[bits] += 1
            stats["global_height_bands" if W == height else "baker_height_bands"] += 1
            try:
                check_window(label, L, W, cap, interval)
            except AssertionError as error:
                raise ValueError(f"invalid window in band {index}, {label}: {error}") from error
            stats["active_bands"] += 1
            stats["empty_active_windows" if interval is None else "nonempty_windows"] += 1
            stats["radical_integers_covered"] += U-L+1
    assert previous == max_end, "final radical range omitted"
    for label, stats in coverage.items():
        assert stats["radical_integers_covered"] == caps[30, label][0]-P+1
    pilots = plan["pilot_bands"]
    assert all(type(index) is int for index in pilots) and len(pilots) >= 3
    assert sorted(set(pilots)) == pilots and pilots[0] == 0 and pilots[-1] == len(plan["bands"])-1
    return {"band_count": len(plan["bands"]), "pilot_bands": pilots,
            "baker_precisions": dict(directed), "placements": {label: dict(stats) for label, stats in coverage.items()}}


def reject(run, description):
    try:
        run()
    except (AssertionError, ValueError):
        return
    raise AssertionError(f"accepted false {description}")


def pilot():
    # Compare endpoint checking to literal enumeration on narrow synthetic domains.
    checked = 0
    for label in PLACEMENTS:
        cases = ((112000, 112000**11, 112000), (112000, 112000**11, 120000), (10**35, 112000**11, 120000)) if label == "eleventh" else (
            (1, 7**11, 8), (1, 7**11, 3), (10**9, 7**11, 8), (1, 2, 8), (3000, 7**11, 8),
        )
        for L, W, cap in cases:
            valid = []
            for b in range(1, cap+1):
                B = b**11
                if label == "eleventh":
                    passes = HEIGHT_FLOOR < B < W and 8**8*L**15 < 5**5*3**3*b**103
                else:
                    p, r = SUMMAND_POWERS[label]
                    passes = W > B+1 and L**165 < (W-B)**(11*r)*B**15*W**(11*p)
                if passes:
                    valid.append(b)
            interval = [valid[0], valid[-1]] if valid else None
            assert not valid or valid == list(range(valid[0], valid[-1]+1))
            check_window(label, L, W, cap, interval)
            checked += 1
    check_window("fifth", 1, 1**11+1, 1, None)
    check_window("fifth", 1, 1**11+2, 1, [1, 1])
    reject(lambda: check_window("fifth", 1, 7**11, 4, [2, 4]), "omitted lower b")
    reject(lambda: check_window("fifth", 1, 7**11, 4, [1, 3]), "omitted upper b")
    reject(lambda: check_window("fifth", 1, 7**11, 4, None), "omitted nonempty b window")
    return {"literal_windows": checked, "strict_height_integer_cases": 2, "false_window_mutations": 3}


def audit_mutations(table, plan, caps):
    false_envelopes = deepcopy(table)
    row = next(row for row in false_envelopes["rows"] if row["k"] == 30 and row["placement"] == "fifth")
    row["radical_thousandths"] += 1
    row["max_prime"] = (row["radical_thousandths"]*PRIMES[-1]-1)//1000
    reject(lambda: verify_envelopes(false_envelopes), "radical thousandth endpoint")

    truncated = deepcopy(plan)
    first = truncated["bands"][0]
    first["low_R"] += 1
    reject(lambda: verify_bands(truncated, caps), "omitted first radical")

    omitted = deepcopy(plan)
    del omitted["bands"][1]
    for index, row in enumerate(omitted["bands"]):
        row["band"] = index
    reject(lambda: verify_bands(omitted, caps), "omitted interior band")

    window = deepcopy(plan)
    first = window["bands"][0]
    first["bounds"][0][0] += 1
    reject(lambda: verify_bands(window, caps), "omitted native lower endpoint")
    return 4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path)
    parser.add_argument("--pilot", action="store_true")
    opts = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run with arithmetic assertions enabled")
    if (opts.source is None) == (not opts.pilot):
        parser.error("either provide the primary input directory or select --pilot")
    report = {"pilot": pilot()}
    if opts.source is not None:
        envelope_bytes = (opts.source / "envelopes.json").read_bytes()
        plan_bytes = (opts.source / "bands.json").read_bytes()
        table, bands = json.loads(envelope_bytes), json.loads(plan_bytes)
        caps, report["envelopes"] = verify_envelopes(table)
        report["plan"] = verify_bands(bands, caps)
        report["live_input_mutations_rejected"] = audit_mutations(table, bands, caps)
        report.update(envelopes_sha256=sha256(envelope_bytes).hexdigest(), bands_sha256=sha256(plan_bytes).hexdigest())
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
