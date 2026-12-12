"""Compare the carrier domains defined in Lean with the original replay inputs.

The pivot test uses the smallest possible complementary prime product and
the three placement bounds. A squarefree carrier exceeds the fifteenth-root
threshold and is minimal if removing its smallest prime leaves a product at
most that threshold. The original signed root searches cover these pivot and
divisor pairs.
"""
from gzip import decompress
from itertools import combinations, islice
import json
from math import gcd, prod

import high_coprime
from band_domains import LOW, check, primes_through, residues, root
from domain import inputs


def small_complement(primes, b, factor_count):
    """Least product of the required number of distinct primes outside b."""
    count = max(0, len(primes) - factor_count)
    return prod(islice((p for p in primes if b % p), count))


def product_fits(ac, b, upper, a_limit, c_limit, product_cap):
    """Test the necessary bounds on abc and on ac for all three totals."""
    if b*ac > product_cap:
        return False
    b11 = b**11
    spare = upper-b11
    return (
        ((ac + a_limit - 1) // a_limit)**3 <= spare
        or ((ac + c_limit - 1) // c_limit)**5 <= spare
        or 8**8 * ac**15 <= 3**3 * 5**5 * b11**8
    )


def high_pivots(loss, support, bits, b_cap, radical_cap, coprime):
    upper = 2**bits
    b_cap = min(b_cap, root(upper, 11))
    a_limit, c_limit = root(upper, 5), root(upper, 3)
    product_cap = min(loss*radical_cap, root(upper**103 // 2**30, 165))
    bank = primes_through(200)[:support]
    prime_cap = radical_cap // prod(bank[:-1])
    # Each used prime occurs once in b, with its extra factor at 2 in a
    # double-radical row. Enumerate these distinct atoms in increasing order.
    atoms = sorted(loss*p if p == 2 else p for p in primes_through(min(prime_cap, b_cap))
                   if not coprime or p >= 7)
    excluded = residues()
    pivots = []

    def visit(b, factor_count, start):
        if b > 1 and (gcd(b, 30) == 1) == coprime and b % 31 not in excluded:
            ac = (1 if b % 2 == 0 else loss) * small_complement(bank, b, factor_count)
            if product_fits(ac, b, upper, a_limit, c_limit, product_cap):
                pivots.append(b)
        for i in range(start, len(atoms)):
            value = b * atoms[i]
            if value > b_cap:
                break
            visit(value, factor_count+1, i+1)

    visit(1, 0, 0)
    return sorted(pivots)


def lower_pivots(bits, support):
    upper = 2**bits
    b_cap = root(upper, 11)
    a_limit, c_limit = root(upper, 5), root(upper, 3)
    product_cap = root(upper**103 // 2**30, 165)
    primes = primes_through(b_cap)
    bank = primes[:support]
    counts = bytearray(b_cap + 1)
    for p in primes:
        for multiple in range(p, b_cap + 1, p):
            counts[multiple] += 1
    excluded = residues()
    pivots = []
    for b in range(2, b_cap + 1):
        if gcd(b, 30) == 1 or b % 31 in excluded:
            continue
        ac = small_complement(bank, b, counts[b])
        if product_fits(ac, b, upper, a_limit, c_limit, product_cap):
            pivots.append(b)
    return pivots


def minimal_divisors(bits, cutoff):
    q = root(2**bits, 15)
    primes = [p for p in primes_through(cutoff) if p >= 7]
    divisors = []
    for count in range(1, len(primes) + 1):
        if prod(primes[:count-1]) > q:
            break
        for factors in combinations(primes, count):
            d = prod(factors)
            if d > q >= d // factors[0]:
                divisors.append((d, *factors))
    return sorted(divisors)


def integer_rows(path):
    raw = path.read_bytes()
    if path.suffix == ".gz":
        raw = decompress(raw)
    return [tuple(map(int, line.split())) for line in raw.splitlines()]


def check_carrier_domains(rows, high_cutoff, lower_cutoff, lower_bits, lower_support):
    """Bind the Lean-defined search domains to the inputs of the native searches."""
    lower = json.loads((LOW / "domain.json").read_bytes())
    check((2**lower_bits, lower_support, lower_cutoff, root(2**lower_bits, 15),
           root(2**lower_bits, 11)) == (
        lower["height_upper_inclusive"], lower["support_minimum"], lower["uniform_cutoff"],
        lower["q"], lower["b_max"],
    ), "Lean lower scope")

    saved_coprime = high_coprime.comparison()
    coprime_labels, noncoprime_labels = 0, 0
    for d, k in high_coprime.ROWS:
        if (d, k) in {(2, 28), (2, 29)}:
            continue
        label = f"{d}-{k}"
        bits, b_cap, radical_cap = rows[d, k]
        divisors = minimal_divisors(bits, high_cutoff)
        pivots = high_pivots(d, k, bits, b_cap, radical_cap, coprime=True)
        # The coprime archive records a digest of its generated quota rows.
        original, _ = high_coprime.sparse_domain(high_coprime.parameters(d, k))
        meta = saved_coprime[label]["domain"]
        check(high_coprime.digest(high_coprime.table(original)) == meta["quota_sha256"]
              and len(original) == meta["pivots"], (label, "archived coprime pivots"))
        check(pivots == [b for b, _, _ in original], (label, "Lean coprime pivots"))
        check(high_coprime.digest(high_coprime.table(divisors)) == meta["divisor_sha256"]
              and len(divisors) == meta["divisors"], (label, "Lean coprime divisors"))
        labels = 2 * len(pivots) * len(divisors)
        check(labels == meta["carrier_labels"], (label, "Lean coprime label count"))
        coprime_labels += labels

        if label in inputs.ROWS:
            directory = inputs.ELEVENTH / "inputs/carriers" / label
            pivots = high_pivots(d, k, bits, b_cap, radical_cap, coprime=False)
            check([(b,) for b in pivots] == integer_rows(directory / "pivots.tsv.gz"),
                  (label, "Lean noncoprime pivots"))
            check(set(divisors) <= set(integer_rows(directory / "divisors.tsv.gz")),
                  (label, "Lean divisors are in the noncoprime search"))
            noncoprime_labels += 2 * len(pivots) * len(divisors)

    pivots = lower_pivots(lower_bits, lower_support)
    divisors = minimal_divisors(lower_bits, lower_cutoff)
    check([(b,) for b in pivots] == integer_rows(LOW / "pivots.tsv"), "Lean lower pivots")
    check(divisors == integer_rows(LOW / "divisors.tsv"), "Lean lower divisors")
    lower_labels = 2 * len(pivots) * len(divisors)
    check(lower_labels == lower["carrier_labeled_overcover"], "Lean lower label count")
    print(f"Checked Lean carrier domains against the original searches: "
          f"{coprime_labels:,} high coprime labels, {noncoprime_labels:,} high noncoprime labels, "
          f"and {lower_labels:,} lower labels.", flush=True)
