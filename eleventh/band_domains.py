#!/usr/bin/env python3
"""Check the divisor coverage of (2^176,2^184] and (2^184,2^201].

The two checks start with integer bounds on b and abc and validate the prime
quotas and supplied domains. Only standard Python is needed.
"""
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from gzip import decompress, open as gzip_open
from hashlib import sha256
from itertools import accumulate
import json
from math import gcd, isqrt, prod
from operator import mul
from pathlib import Path

M2 = Path(__file__).resolve().parent / "legacy/artifacts/m2"
LOW = M2 / "t1174-baker-residual-inputs/low"
MID = M2 / "t1120-squarefree-radical-24/smooth-carrier/adaptive-domain"
GROUPS = MID / "full/domain-v1"


def check(ok, description):
    if not ok:
        raise ValueError(f"Failed check: {description}")


def root(n, exponent):
    """Integer Newton iteration from above, with both endpoint tests."""
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + exponent - 1) // exponent)
    while True:
        y = ((exponent - 1)*x + n // x**(exponent - 1)) // exponent
        if y >= x:
            check(x**exponent <= n < (x + 1)**exponent, (n, exponent, x))
            return x
        x = y


def primes_through(limit):
    return [p for p in range(2, limit + 1) if all(p % i for i in range(2, isqrt(p) + 1))]


def residues():
    # Allow zeros and all placements; any modular impossibility excludes a base.
    pairs = [(pow(a, 5, 31), pow(c, 3, 31)) for a in range(31) for c in range(31)]
    allowed = {r % 31 for x, y in pairs for r in (x+y, x-y, y-x)}
    excluded = {b for b in range(31) if pow(b, 11, 31) not in allowed}
    check(excluded == {10, 21}, excluded)
    return excluded


def least_with_quota(b, allowed, prefix, n, j, cut):
    """b times the least n-prime product with at most j-1 from [7,cut].

    Take all available primes below 7 first, then as many as permitted in
    [7,cut], then the smallest available primes above cut. Each substitution
    of a smaller eligible prime can only decrease the product.
    """
    small = bisect_left(allowed, 7)
    end = bisect_right(allowed, cut)
    take = min(n, small + j - 1, end)
    extra = n - take
    check(end + extra <= len(allowed), (b, n, j, cut, "prime table"))
    return b * prefix[take] * (prefix[end + extra] // prefix[end])


def serial(rows, separator=" "):
    return b"".join((separator.join(map(str, row)) + "\n").encode("ascii") for row in rows)


def lower_product_allowed(value, b, spare, a_limit, c_limit, global_limit):
    """Test a lower bound on abc against the three placement-wise caps."""
    a_needed = (value - 1) // (b * c_limit) + 1
    c_needed = (value - 1) // (b * a_limit) + 1
    return value <= global_limit and (
        a_needed**5 <= spare or c_needed**3 <= spare
        or 8**8 * value**15 <= 3**3 * 5**5 * b**103
    )


def lower_constrained_minimum(allowed, n, j, cutoff):
    """Minimize over the exact count selected from [7, cutoff]."""
    inside = list(accumulate((p for p in allowed if 7 <= p <= cutoff), mul, initial=1))
    outside = list(accumulate((p for p in allowed if p < 7 or p > cutoff), mul, initial=1))
    check(len(inside) >= j and len(outside) > n, ("lower prime table coverage", n, j, cutoff))
    return min(inside[i] * outside[n - i] for i in range(j))


def low_check():
    saved = LOW / "run-v1/input"
    result = json.loads((saved / "result.json").read_bytes())
    lower, upper = 2**176, 2**184
    bmax, q, global_limit = root(upper, 11), root(upper, 15), root(upper**103 // 2**30, 165)
    a_limit, c_limit = root(upper, 5), root(upper, 3)
    check((result["height_lower_exclusive"], result["height_upper_inclusive"], result["q"],
           result["b_max"], result["global_product_cap"]) == (lower, upper, q, bmax, global_limit),
          "lower endpoints and integer caps")
    check(result["support_minimum"] == 22 and result["uniform_cutoff"] == 113, "lower support")
    excluded = residues()
    check(set(result["omitted_residues_modulo_31"]) == excluded, "lower signed residues")

    prime_counts = bytearray(bmax + 1)
    for p in range(2, bmax + 1):
        if prime_counts[p] == 0:
            for multiple in range(p, bmax + 1, p):
                prime_counts[multiple] += 1
    primes = primes_through(281)
    pivots, exclusions, quotas = [], Counter(), Counter()
    cutoff_control = None
    with gzip_open(saved / "quota.tsv.gz", "rt") as rows:
        for b in range(1, bmax + 1):
            if gcd(b, 30) == 1:
                exclusions["unit_modulo_30"] += 1
                continue
            if b % 31 in excluded:
                exclusions["omitted_modulo_31"] += 1
                continue
            spare = upper - b**11
            n = 22 - prime_counts[b]
            allowed = [p for p in primes if b % p]
            check(0 < n <= len(allowed), ("lower support count", b, n))
            least = b * prod(allowed[:n])
            if not lower_product_allowed(least, b, spare, a_limit, c_limit, global_limit):
                exclusions["omitted_minimum_support"] += 1
                continue
            recorded = rows.readline()
            check(recorded, ("lower missing quota row", b))
            label, cap, support, quota, minimum = map(int, recorded.split())
            check(label == b, ("lower out-of-order or missing label", b, label))
            check(lower_product_allowed(cap, b, spare, a_limit, c_limit, global_limit) and
                  not lower_product_allowed(cap + 1, b, spare, a_limit, c_limit, global_limit),
                  ("lower placement cap", b, cap))
            tame_prefix = list(accumulate((p for p in allowed if p >= 7), mul, initial=1))
            j = bisect_right(tame_prefix, q*q)
            check(1 <= j <= n and j < len(tame_prefix), ("lower least quota", b, j, n))
            at113 = lower_constrained_minimum(allowed, n, j, 113)
            check((n, j, at113) == (support, quota, minimum) and b*at113 > cap,
                  ("lower quota", b, n, j, at113))
            if b == 74037:
                at109 = b * lower_constrained_minimum(allowed, n, j, 109)
                check(at109 <= cap < b*at113, "strict lower cutoff witness")
                cutoff_control = b, n, j, at109, cap, b*at113
            pivots.append((b,))
            quotas[str(j)] += 1
        check(rows.readline() == "", "unexpected additional lower quota rows")

    check(exclusions == result["excluded_counts"] and quotas == result["quota_frequency"],
          "complete lower partition and quota summary")
    check(serial(pivots) == (saved / "pivots.tsv").read_bytes(), "complete lower native pivot list")
    bank = minimal_bank([p for p in primes if 7 <= p <= 113], q)
    check(serial(bank, "\t") == (saved / "divisors.tsv").read_bytes(), "complete lower native divisor list")
    check((len(pivots), len(bank), 2*len(pivots)*len(bank)) == (
          result["pivots"], result["divisors"], result["carrier_labeled_overcover"]), "lower rectangle")
    check(cutoff_control is not None, "lower diagnostic base")
    b, n, j, at109, cap, at113 = cutoff_control

    print(f"lower ({lower},{upper}] k>=22, gcd(b,30)>1, b<= {result['b_max']}, "
          f"L={result['q']}, prime cutoff 113")
    print("lower checked every base against the three placement inequalities and the prime quotas: "
          f"{result['pivots']} pivots, {result['divisors']} divisors, "
          f"{result['carrier_labeled_overcover']} ordered tests")
    print(f"lower omitted counts {result['excluded_counts']}; quotas {result['quota_frequency']}")
    print(f"lower cutoff witness b={b} n={n} j={j}: at109={at109} <= cap={cap} < at113={at113}",
          flush=True)


def minimal_bank(primes, limit):
    """Enumerate squarefree d by adding the smallest prime last.

    The preceding product is the greatest proper divisor. Thus once d first
    exceeds the limit, every proper divisor is at most the limit.
    """
    rows = []
    def visit(stop, factors, value):
        for i in range(stop):
            p = primes[i]
            larger = value * p
            support = (p, *factors)
            if larger > limit:
                rows.append((larger, *support))
            else:
                visit(i, support, larger)
    visit(len(primes), (), 1)
    return sorted(rows)


def load_groups(bank):
    data = json.loads((GROUPS / "domain.json").read_bytes())
    specs = data["groups"]
    check(data["height_open_closed"] == [2**184, 2**201] and
          (data["q"], data["index_support"]) == (11, 21), "middle interval and exponents")
    check([s["group"] for s in specs] == list(range(30)), "middle group identifiers")
    check(serial(bank) == decompress((GROUPS / "banks.tsv.gz").read_bytes()), "all middle divisors")
    check(len(bank) == data["global_bank_rows"] == 13616, "middle bank size")
    assignment = {}
    groups = [[] for _ in specs]
    with gzip_open(GROUPS / "groups.tsv.gz", "rt") as stream:
        for line in stream:
            index, b, cut = map(int, line.split())
            check(0 <= index < 30 and b not in assignment, ("middle assignment", index, b))
            groups[index].append((b, cut))
            assignment[b] = (index, cut)
    total = 0
    for s, entries in zip(specs, groups):
        i, last = s["group"], s["last_cut"]
        check(entries and entries == sorted(entries), ("middle group order", i))
        check((s["first_cut"], last) == (min(p for _, p in entries), max(p for _, p in entries)),
              ("middle cutoff range", i))
        ds = [row for row in bank if row[-1] <= last]
        check(ds and max(row[-1] for row in ds) == last <= 761, ("greatest searched prime", i))
        check((len(entries), len(ds), len(entries)*len(ds)) ==
              (s["population"], s["divisors"], s["pairs"]), ("middle dimensions", i))
        for rows, key in ((ds, "divisor_sha256"), (((b,) for b, _ in entries), "pivot_sha256")):
            check(sha256(serial(rows)).hexdigest() == s[key], ("middle group input", i, key))
        total += 2*s["pairs"]
    check(len(assignment) == data["retained"] == 296261 and
          total == data["carrier_labeled_pairs"] == 2852937340, "middle totals")
    return specs, assignment


def middle_check():
    upper = 2**201
    limit, bmax = root(upper, 15), root(upper, 11)
    check((limit, bmax) == (10809, 316693), "middle integer roots")
    # For summand exponents i,j, multiply the weighted maximum by U^(103/165).
    # If m=165/i and n=165/j, its 165th power contributes m^m*n^n/(m+n)^(m+n).
    global_caps = []
    for i, j in ((3, 5), (3, 11), (5, 11)):
        m, n = 165 // i, 165 // j
        global_caps.append(root(upper**103 * m**m * n**n // (m+n)**(m+n), 165))
    absolute = max(global_caps)
    au, cu = root(upper, 5), root(upper, 3)
    primes = primes_through(1100)
    tame = [p for p in primes if 7 <= p <= 761]
    bank = minimal_bank(tame, limit)
    specs, assignments = load_groups(bank)
    excluded = residues()
    eligible = {b for b in range(1, bmax+1) if b % 31 not in excluded}
    check(eligible == set(assignments), "middle exact base coverage, including b=1")
    check(assignments[1] == (0, 71), "middle unit pivot")
    sieve = [[] for _ in range(bmax+1)]
    for p in range(2, bmax+1):
        if not sieve[p]:
            for multiple in range(p, bmax+1, p):
                sieve[multiple].append(p)
    # The optional last two columns in the supplied profile count all d and d
    # coprime to this b at its own least cutoff. Index with largest prime first.
    ranked = sorted(bank, key=lambda row: row[-1])
    maxima = [row[-1] for row in ranked]
    masks = defaultdict(int)
    for position, row in enumerate(ranked):
        for p in row[1:]:
            masks[p] |= 1 << position
    cuts = {p: primes[i-1] for i, p in enumerate(primes) if p >= 7}
    quotas = Counter()
    seen = set()
    group_counts = Counter()
    all_strict = 0
    unit_example = None
    maximal_cutoff_witness = None
    with gzip_open(MID / "profile/run-v1/data/thresholds.tsv.gz", "rt") as stream:
        for line in stream:
            data = tuple(map(int, line.split()))
            h, b = data[:2]
            check(b in eligible and b not in seen, ("middle quota base", b))
            seen.add(b)
            group, cut = assignments[b]
            final_cut = specs[group]["last_cut"]
            support = sieve[b]
            check(h == specs[group]["h"] == sum(p >= 7 for p in support), ("cohort", b))
            # Each retained b is tested for all possible positions of the total.
            rest = upper - b**11
            cap = min(absolute, max(b*au*root(rest, 3), b*cu*root(rest, 5),
                                 root(3**3 * 5**5 * b**103 // 8**8, 15)))
            n = 21 - len(support)
            allowed = [p for p in primes if b % p]
            prefix = list(accumulate(allowed, mul, initial=1))
            small = bisect_left(allowed, 7)
            j = 1
            while prefix[small+j] <= limit**2*prefix[small]:
                j += 1
            check(1 <= j <= n and b*prefix[n] <= cap, ("middle necessary support", b))
            check(cut in cuts and cut <= final_cut, ("middle threshold", b))
            below = least_with_quota(b, allowed, prefix, n, j, cuts[cut])
            at = least_with_quota(b, allowed, prefix, n, j, cut)
            used = at if cut == final_cut else least_with_quota(b, allowed, prefix, n, j, final_cut)
            check(below <= cap < at <= used, ("middle fixed-base cutoff and actual searched group", b))
            count = bisect_right(maxima, cut)
            forbidden = 0
            for p in support:
                if 7 <= p <= cut:
                    forbidden |= masks[p]
            coprime_count = count - (forbidden & ((1 << count)-1)).bit_count()
            expected = (h, b, len(support), cap, b*prefix[n], j, cut, below, at, count, coprime_count)
            check(expected == data, ("middle full quota certificate", b, data, expected))
            quotas[j] += 1
            group_counts[group] += 1
            all_strict += cut < final_cut
            if b == 1:
                unit_example = group, cut, final_cut, j, cap, below, at, used
            if cut == 761 and maximal_cutoff_witness is None:
                maximal_cutoff_witness = b, j, cuts[cut], below, cap, cut, at
    check(seen == eligible, "every eligible b has a checked quota at its actual group cutoff")
    print(f"middle ({2**184},{upper}] k>=21, b<= {bmax}, L={limit}, global product cap={absolute}")
    print(f"middle checked {len(seen)} retained bases, {bmax-len(seen)} excluded modulo 31, "
          f"quotas {dict(sorted(quotas.items()))}, {all_strict} group cutoffs exceed individual cutoffs")
    print("middle b=1 (group, individual cutoff, group cutoff, quota, cap, "
          f"previous minimum, individual minimum, group minimum) = {unit_example}")
    check(maximal_cutoff_witness is not None, "strict necessity of largest middle cutoff")
    print("middle maximum cutoff witness (b, quota, previous prime, previous minimum, cap, "
          f"least sufficient prime, sufficient minimum) = {maximal_cutoff_witness}")
    print("group  greatest_prime  bases  divisors  labeled_pairs")
    for s in specs:
        i = s["group"]
        check(group_counts[i] == s["population"], ("group quota rows", i))
        print(f"{i:5} {s['last_cut']:15} {s['population']:6} {s['divisors']:9} {2*s['pairs']:14}")
    print(f"middle all {len(bank)} inclusion-minimal divisors compared, "
          f"max d={max(row[0] for row in bank)}, total ordered tests={sum(2*s['pairs'] for s in specs)}")


if __name__ == "__main__":
    check(__debug__, "run without Python optimization (-O)")
    low_check()
    middle_check()
    print("PASS: both domain constructions match the supplied native inputs", flush=True)
