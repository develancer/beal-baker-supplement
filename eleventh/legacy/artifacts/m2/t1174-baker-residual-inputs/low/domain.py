"""Generate and independently compare the complete literal low-band inputs."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, islice
from math import factorial, gcd, isqrt, prod

LOWER, UPPER = 2**176, 2**184
CUTOFF = 113
MIN_SUPPORT = 22


def root(value, exponent):
    left, right = 0, 1 << ((value.bit_length() + exponent - 1) // exponent)
    while right - left > 1:
        middle = (left + right) // 2
        if middle**exponent <= value:
            left = middle
        else:
            right = middle
    assert left**exponent <= value < (left + 1)**exponent
    return left


def newton_root(value, exponent):
    if value == 0:
        return 0
    estimate = 1 << ((value.bit_length() + exponent - 1) // exponent)
    while True:
        updated = ((exponent - 1) * estimate + value // estimate**(exponent - 1)) // exponent
        if updated >= estimate:
            assert estimate**exponent <= value < (estimate + 1)**exponent
            return estimate
        estimate = updated


def verify_endpoint():
    assert sum(Fraction(347, 500)**j / factorial(j) for j in range(7)) > 2
    assert Fraction(18098, 165) * Fraction(347, 500) < Fraction(153, 2)
    assert Fraction(18098, 165) * Fraction(2, 3) > 21
    assert Fraction(-62, 165) + 21 * Fraction(103, 18098) * Fraction(3, 2) < 0
    assert (6 * 153**21)**165 < (5 * 2**21 * factorial(21))**165 * 2**(62 * 176 + 30)


def primes_through(limit):
    return [p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def mod31_direct():
    a = {pow(x, 5, 31) for x in range(31)}
    c = {pow(x, 3, 31) for x in range(31)}
    possible = {d % 31 for x in a for y in c for d in (x + y, x - y, y - x)}
    return {b for b in range(31) if pow(b, 11, 31) not in possible}


def smallest_factors(limit):
    factors = [[] for _ in range(limit + 1)]
    for p in range(2, limit + 1):
        if not factors[p]:
            for multiple in range(p, limit + 1, p):
                factors[multiple].append(p)
    return factors


def pivot_cap(b, integer_root, global_cap):
    middle = b**11
    remainder = UPPER - middle
    if remainder == 0:
        return 0
    summand = b * max(integer_root(UPPER, 5) * integer_root(remainder, 3),
                      integer_root(remainder, 5) * integer_root(UPPER, 3))
    total = integer_root(3**3 * 5**5 * b**103 // 8**8, 15)
    return min(global_cap, max(summand, total))


def quota_bank(independent):
    integer_root = newton_root if independent else root
    global_cap = integer_root(2**(103 * 184 - 30), 165)
    b_max = integer_root(UPPER, 11)
    q = integer_root(UPPER, 15)
    pool = primes_through(281)
    if independent:
        factor_bank = smallest_factors(b_max)
        omitted = set(range(31))
        for a in range(31):
            for c in range(31):
                for b in list(omitted):
                    v = b**11 % 31
                    if 0 in ((a**5 + c**3 - v) % 31, (a**5 + v - c**3) % 31,
                             (c**3 + v - a**5) % 31):
                        omitted.remove(b)
    else:
        omitted = mod31_direct()
        trial_primes = primes_through(isqrt(b_max))

    records = []
    summary = Counter()
    for b in range(1, b_max + 1):
        if gcd(b, 30) == 1:
            summary["unit_modulo_30"] += 1
            continue
        if b % 31 in omitted:
            summary["omitted_modulo_31"] += 1
            continue
        if independent:
            omega = len(factor_bank[b])
        else:
            left, omega = b, 0
            for p in trial_primes:
                if p**2 > left:
                    break
                if left % p == 0:
                    omega += 1
                    while left % p == 0:
                        left //= p
            omega += left > 1

        cap = pivot_cap(b, integer_root, global_cap)
        required = MIN_SUPPORT - omega
        allowed = [p for p in pool if b % p != 0]
        if b * prod(allowed[:required]) > cap:
            summary["omitted_minimum_support"] += 1
            continue
        assert len(allowed) >= required > 0
        tame = [p for p in allowed if p >= 7]
        cumulative = 1
        for minimum_tame, p in enumerate(tame, 1):
            cumulative *= p
            if cumulative > q**2:
                break
        assert minimum_tame <= required
        selected = [p for p in allowed if 7 <= p <= CUTOFF]
        other = [p for p in allowed if p < 7 or p > CUTOFF]
        max_selected = minimum_tame - 1
        assert len(other) >= required and len(selected) >= max_selected
        if independent:
            minimum_capped = min(prod(islice(selected, j)) * prod(islice(other, required - j))
                                 for j in range(max_selected + 1))
        else:
            leading = []
            number_selected = 0
            for p in allowed:
                if 7 <= p <= CUTOFF:
                    if number_selected == max_selected:
                        continue
                    number_selected += 1
                leading.append(p)
                if len(leading) == required:
                    break
            assert len(leading) == required
            minimum_capped = prod(leading)
        assert b * minimum_capped > cap, (b, minimum_tame, cap)
        records.append((b, cap, required, minimum_tame, minimum_capped))
    return q, b_max, global_cap, sorted(omitted), dict(summary), records


def divisors(q, independent):
    primes = [p for p in primes_through(CUTOFF) if p >= 7]
    bank = []
    if independent:
        # A minimal row has every proper subproduct at most q.
        size = 1
        while prod(primes[:size - 1]) <= q:
            for factors in combinations(primes, size):
                value = prod(factors)
                if value > q and value // factors[0] <= q:
                    bank.append((value, *factors))
            size += 1
    else:
        def visit(value, factors, start):
            if value > q:
                if value // factors[0] <= q:
                    bank.append((value, *factors))
                return
            for index in range(start, len(primes)):
                p = primes[index]
                visit(value * p, (*factors, p), index + 1)

        visit(1, (), 0)
    return sorted(bank)


def generate(directory):
    verify_endpoint()
    forward = quota_bank(False)
    assert forward == quota_bank(True)
    q, b_max, cap, omitted, counts, records = forward
    first = divisors(q, False)
    assert first == divisors(q, True)
    assert (q, b_max, len(records), len(first), omitted) == (4927, 108495, 74325, 1492, [10, 21])
    (directory / "divisors.tsv").write_text("".join("\t".join(map(str, row)) + "\n" for row in first))
    (directory / "pivots.tsv").write_text("".join(f"{row[0]}\n" for row in records))
    (directory / "quota.tsv").write_text("".join("\t".join(map(str, row)) + "\n" for row in records))
    return {
        "height_lower_exclusive": LOWER, "height_upper_inclusive": UPPER,
        "support_minimum": MIN_SUPPORT, "uniform_cutoff": CUTOFF,
        "q": q, "b_max": b_max, "global_product_cap": cap, "omitted_residues_modulo_31": omitted,
        "pivots": len(records), "divisors": len(first),
        "excluded_counts": counts,
        "quota_frequency": dict(Counter(row[3] for row in records)),
        "carrier_labeled_overcover": 2 * len(records) * len(first),
    }
