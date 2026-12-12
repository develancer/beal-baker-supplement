"""Verify fixed-summand radical brackets and count matching supports by replacements."""

import argparse
from bisect import bisect_right
from functools import lru_cache
from hashlib import sha256
import json
from math import factorial, gcd, isqrt, prod
from pathlib import Path


K = 25
B_CAP = 370952
PLACEMENTS = {"fifth": ((3, 11, 5), 25856), "cube": ((5, 11, 3), 31651)}
TARGETS = (
    1, 7, 10000, 50000, 100000, 150000, 175000, 200000, 225000,
    250000, 275000, 300000, 320000, 335000, 345000, 350000, 360000, 370952,
)
EXTRA_PIVOTS = (101, 7 * 101 * 103, 13 * 101 * 251, 7 * 101 * 401, 5003)


def upward(numerator, denominator):
    return -(-numerator // denominator)


@lru_cache(maxsize=1024)
def unit_log(num, den, bits):
    """Return lower and upper integers for 2**bits times log(num/den)."""
    assert 0 < den <= num <= 2 * den
    scale = 1 << bits
    tlo = (num - den) * scale // (num + den)
    thi = upward((num - den) * scale, num + den)
    sqlo = tlo * tlo // scale
    sqhi = upward(thi * thi, scale)
    power_lo, power_hi = tlo, thi
    lower = upper = 0
    terms = (bits + 24) // 3
    for j in range(terms):
        divisor = 2 * j + 1
        lower += 2 * power_lo // divisor
        upper += upward(2 * power_hi, divisor)
        power_lo = power_lo * sqlo // scale
        power_hi = upward(power_hi * sqhi, scale)
    tail = upward(9 * power_hi, 4 * (2 * terms + 1))
    return lower, upper + tail


@lru_cache(maxsize=1024)
def baker_interval(radical, k, bits):
    """Dyadic enclosures for log(radical) and the unrounded Baker height bound."""
    shift = radical.bit_length() - 1
    alo, ahi = unit_log(radical, 1 << shift, bits)
    blo, bhi = unit_log(2, 1, bits)
    slo, shi = alo + shift * blo, ahi + shift * bhi
    factor = 5 * factorial(k) * (1 << (bits * (k - 1)))
    wlo = 6 * radical * slo**k // factor
    whi = upward(6 * radical * shi**k, factor)
    return slo, shi, wlo, whi


def directed(radical, k, decide):
    for bits in (256, 384, 512, 768):
        answer = decide(1 << bits, *baker_interval(radical, k, bits))
        if answer is not None:
            return answer, bits
    raise ArithmeticError(f"unresolved directed sign at R={radical}, k={k}")


def height_ok(radical, k, B):
    def decide(scale, _slo, _shi, wlo, whi):
        target = (B + 1) * scale
        if wlo > target:
            return True
        if whi <= target:
            return False
        return None

    return directed(radical, k, decide)


def slope_nonnegative(radical, k, exponents, B):
    p, q, r = exponents
    pq, qr, L = p * q, q * r, p * q * r

    def decide(scale, slo, shi, wlo, whi):
        fixed = B * scale
        if slo <= 0 or wlo <= fixed:
            return None

        def cross(s, w):
            return (s + k * scale) * (pq * (w - fixed) + qr * w) - L * s * (w - fixed)

        # The derivative decreases as either log(R) or W increases, with B fixed.
        if cross(shi, whi) >= 0:
            return True
        if cross(slo, wlo) < 0:
            return False
        return None

    return directed(radical, k, decide)


def product_ok(radical, k, exponents, B):
    p, q, r = exponents
    pq, qr, pr, L = p * q, q * r, p * r, p * q * r
    n_power = (2 * radical)**L
    b_power = B**pr

    def decide(scale, _slo, _shi, wlo, whi):
        if whi <= B * scale:
            return False

        def right(w):
            return max(w - B * scale, 0)**qr * w**pq * b_power

        target = n_power * scale**(pq + qr)
        if right(wlo) > target:
            return True
        if right(whi) <= target:
            return False
        return None

    return directed(radical, k, decide)


def primes_through(upper):
    sieve = bytearray(b"\1") * (upper + 1)
    sieve[:2] = b"\0" * min(2, upper + 1)
    for p in range(2, isqrt(upper) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\0" * ((upper - p * p) // p + 1)
    return tuple(i for i, flag in enumerate(sieve) if flag)


def squarefree_factors(b):
    result = []
    for p in primes_through(isqrt(b)):
        if b % p == 0:
            b //= p
            if b % p == 0:
                return None
            result.append(p)
    if b > 1:
        result.append(b)
    return tuple(result)


def insertion_products(pool, size, maximum):
    """Enumerate products of a fixed number of optional new primes below a ceiling."""
    prefix = [1]
    for p in pool:
        prefix.append(prefix[-1] * p)

    def visit(start, slots, current):
        if slots == 0:
            yield current
            return
        for i in range(start, len(pool) - slots + 1):
            if current * prefix[i + slots] > maximum * prefix[i]:
                break
            yield from visit(i + 1, slots - 1, current * pool[i])

    return sorted(visit(0, size, 1))


def omission_products(pool, size, minimum):
    """Enumerate deleted prime products above the least needed for any insertion."""
    descending = pool[::-1]
    prefix = [1]
    for p in descending:
        prefix.append(prefix[-1] * p)

    def visit(start, slots, current):
        if slots == 0:
            yield current
            return
        for i in range(start, len(pool) - slots + 1):
            if current * prefix[i + slots] < minimum * prefix[i]:
                break
            yield from visit(i + 1, slots - 1, current * descending[i])

    return visit(0, size, 1)


@lru_cache(maxsize=256)
def replacement_count(base, b, low, high):
    """Count even squarefree supports with |base| primes, containing b."""
    P = prod(base)
    if low > high or high < P or b <= 0 or gcd(b, 30) != 1:
        return 0
    b_factors = squarefree_factors(b)
    if b_factors is None:
        return 0
    mandatory = {2, *b_factors}
    largest_prime = high * base[-1] // P
    if max(mandatory) > largest_prime or len(mandatory) > len(base):
        return 0
    forced = sorted(mandatory.difference(base))
    forced_product = prod(forced)
    optional = tuple(
        p for p in primes_through(largest_prime) if p > base[-1] and p not in mandatory
    )
    available = tuple(p for p in base if p not in mandatory)
    den = P * forced_product
    count = 0
    for omitted in range(len(forced), min(len(available), len(forced) + len(optional)) + 1):
        added = omitted - len(forced)
        max_drop = prod(available[len(available) - omitted:])
        min_insert = prod(optional[:added])
        if den * min_insert > high * max_drop:
            # Growing the count of replacements increases the minimum ratio.
            break
        additions = insertion_products(optional, added, high * max_drop // den)
        min_drop = upward(den * min_insert, high)
        for deleted in omission_products(available, omitted, min_drop):
            before_low = (low - 1) * deleted // den
            through_high = high * deleted // den
            count += bisect_right(additions, through_high) - bisect_right(additions, before_low)
    return count


def expected_pivots(base):
    divisors = [1]
    for p in base:
        if p > 5:
            divisors += [value * p for value in divisors if value * p <= B_CAP]
    divisors.sort()
    return sorted({*(divisors[bisect_right(divisors, target) - 1] for target in TARGETS),
                   *EXTRA_PIVOTS})


def interval_from(record, key):
    value = record[key]
    if value is None or value == []:
        return None
    first, last = value
    assert type(first) is int and type(last) is int and first <= last, (key, value)
    return first, last


def verify_row(base, row):
    b, label = row["b"], row["placement"]
    exponents, threshold = PLACEMENTS[label]
    assert row["exponents"] == list(exponents)
    assert 1 <= b <= B_CAP and gcd(b, 30) == 1 and squarefree_factors(b) is not None
    P = prod(base)
    search_low, search_high = P // 32, P * threshold // 1000
    assert interval_from(row, "search_R") == (search_low, search_high)
    domain = interval_from(row, "domain_R")
    accepted = interval_from(row, "accepted_R")
    B = b**11
    check_nodes = {}

    def checked(fn, radical):
        key = (fn.__name__, radical)
        if key not in check_nodes:
            args = (radical, K, B) if fn == height_ok else (radical, K, exponents, B)
            check_nodes[key] = fn(*args)
        return check_nodes[key][0]

    if domain is None:
        assert not checked(height_ok, search_high)
        assert accepted is None
        assert row["peak_left"] is None
    else:
        lo, hi = domain
        assert search_low <= lo <= hi == search_high
        assert checked(height_ok, lo)
        assert lo == search_low or not checked(height_ok, lo - 1)
        peak_left = row["peak_left"]
        assert type(peak_left) is int and lo - 1 <= peak_left <= hi
        assert peak_left == lo - 1 or checked(slope_nonnegative, peak_left)
        assert peak_left == hi or not checked(slope_nonnegative, peak_left + 1)
        if accepted is None:
            assert all(not checked(product_ok, radical)
                       for radical in {max(lo, peak_left), min(hi, peak_left + 1)})
        else:
            first, last = accepted
            assert lo <= first <= last <= hi
            assert checked(product_ok, first) and checked(product_ok, last)
            assert first == lo or not checked(product_ok, first - 1)
            assert last == hi or not checked(product_ok, last + 1)
        probes = {lo + j * (hi - lo) // 8 for j in range(9)}
        for radical in sorted(probes):
            expected = accepted is not None and accepted[0] <= radical <= accepted[1]
            assert checked(product_ok, radical) == expected

    declared_probes = row.get("probes", [])
    if declared_probes:
        nodes = [item[0] for item in declared_probes]
        assert search_low == nodes[0] and nodes[-1] == search_high
        assert nodes == sorted(set(nodes))
        observed_feasible = []
        for radical, declared_domain, declared_slope, declared_passes in declared_probes:
            is_domain = checked(height_ok, radical)
            assert is_domain == declared_domain
            actual_slope = None
            passes = False
            if is_domain:
                actual_slope = 1 if checked(slope_nonnegative, radical) else -1
                passes = checked(product_ok, radical)
            assert (actual_slope, passes) == (declared_slope, declared_passes)
            if passes:
                observed_feasible.append(radical)
        assert observed_feasible == row["feasible_probe_R"]
    full_count = replacement_count(base, b, P, search_high)
    retained = 0 if accepted is None else replacement_count(base, b, max(P, accepted[0]), accepted[1])
    assert full_count == row["full_count"], (label, b, full_count, row["full_count"])
    assert retained == row["retained_count"], (label, b, retained, row["retained_count"])
    ledger = [
        [key, radical, ok, bits] for (key, radical), (ok, bits) in sorted(check_nodes.items())
    ]
    return {
        "placement": label, "b": b, "domain_R": domain, "accepted_R": accepted,
        "peak_left": row["peak_left"], "full_count": full_count, "retained_count": retained,
        "directed_checks": len(ledger), "primary_probes_checked": len(declared_probes),
        "max_dyadic_precision": max(test[3] for test in ledger),
        "directed_ledger_sha256": sha256(
            json.dumps(ledger, separators=(",", ":")).encode("ascii")
        ).hexdigest(),
    }


def pilot():
    from itertools import combinations

    base = (2, 3, 5, 7)
    P = prod(base)
    high = 30450
    primes = primes_through(high * base[-1] // P)
    literal = [
        2 * prod(odd) for odd in combinations(primes[1:], 3)
        if P <= 2 * prod(odd) <= high
    ]
    assert len(literal) == len(set(literal))
    checks = 0
    for b in (1, 5, 7, 11, 13 * 17, 7 * 7, 11 * 13 * 17, 89, 1019):
        for lo, hi in ((P-1, P-1), (P, P), (P, 1800), (1801, 1900), (1901, high),
                       (P, high), (high, high), (high, high-1), (high+1, 2*high)):
            # Keep each literal reference over the same cap as its production count.
            if hi > high:
                pool = primes_through(hi * base[-1] // P)
                expected = sum(1 for odd in combinations(pool[1:], 3)
                               if lo <= 2 * prod(odd) <= hi and (2 * prod(odd)) % b == 0)
            else:
                expected = sum(lo <= n <= hi and n % b == 0 for n in literal)
            if gcd(b, 30) != 1:
                expected = 0
            assert replacement_count(base, b, lo, hi) == expected, (b, lo, hi, expected)
            checks += 1
    scale = 1 << 256
    lo, hi = unit_log(2, 1, 256)
    assert 693147 * scale < 10**6 * lo <= 10**6 * hi < 693148 * scale
    assert unit_log(1, 1, 256) == (0, 0)
    exponents = (3, 11, 5)
    assert height_ok(3, 1, 1)[0] and not height_ok(2, 1, 1)[0]
    assert slope_nonnegative(3, 1, exponents, 1)[0]
    assert not slope_nonnegative(2**20, 1, exponents, 1)[0]
    assert not product_ok(3, 1, exponents, 1)[0]
    return {"literal_small_supports": len(literal), "closed_count_checks": checks,
            "directed_arithmetic_checks": 7}


def check(primary):
    base = primes_through(100)
    assert len(base) == K and primary["k"] == K and primary["b_cap"] == B_CAP
    assert primary["primorial"] == prod(base)
    assert primary["multiplier"] == 2 and primary["gcd_b_with"] == 30
    rows = primary["rows"]
    keys = [(row["placement"], row["b"]) for row in rows]
    assert sorted(keys) == sorted((label, b) for label in PLACEMENTS for b in expected_pivots(base))
    summary = [verify_row(base, row) for row in rows]
    return {
        "k": K, "b_cap": B_CAP, "primorial": prod(base), "rows": summary,
        "placements": {
            label: {
                "rows": sum(row["placement"] == label for row in summary),
                "full_count": sum(row["full_count"] for row in summary if row["placement"] == label),
                "retained_count": sum(row["retained_count"] for row in summary if row["placement"] == label),
            } for label in PLACEMENTS
        },
        "directed_checks": sum(row["directed_checks"] for row in summary),
        "primary_probes_checked": sum(row["primary_probes_checked"] for row in summary),
        "max_dyadic_precision": max(row["max_dyadic_precision"] for row in summary),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primary", type=Path, nargs="?")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without Python optimization so proof checks remain enabled.")
    small_controls = pilot()
    result = {} if args.primary is None else check(json.loads(args.primary.read_bytes()))
    print(json.dumps({**result, "pilot": small_controls}, sort_keys=True))


if __name__ == "__main__":
    main()
