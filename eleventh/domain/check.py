"""Check the high carrier domain by a dense divisor sieve and count allocations."""

from array import array
from collections import Counter
import hashlib
from itertools import combinations
from math import gcd, isqrt, prod

from inputs import CUTOFFS


def int_root(x, power):
    left, right = 0, 1 << ((x.bit_length() + power - 1) // power)
    while left + 1 < right:
        middle = (left+right)//2
        if middle**power > x:
            right = middle
        else:
            left = middle
    assert left**power <= x < (left+1)**power
    return left


def prime_list(limit):
    return [p for p in range(2, limit+1) if all(p % q for q in range(2, isqrt(p)+1))]


def rejected_b():
    viable = {n for a in range(31) for c in range(31) for n in range(31)
              if ((a**5 + c**3 - n**11) * (a**5 - c**3 - n**11) * (c**3 - a**5 - n**11)) % 31 == 0}
    return sorted(set(range(31)) - viable)


def support_map(limit, primes):
    rad = array("I", [1]) * (limit+1)
    assert limit < 1 << (8 * rad.itemsize)
    support = bytearray(limit+1)
    for p in primes:
        for i in range(p, limit+1, p):
            rad[i] *= p
            support[i] += 1
    return rad, support


def powers_fit(ac, remains, cube, fifth, midpoint_power):
    within_fifth_total = ((ac + fifth - 1)//fifth)**3 <= remains
    within_cubic_total = ((ac + cube - 1)//cube)**5 <= remains
    within_eleventh_total = 8**8 * ac**15 <= midpoint_power
    return within_fifth_total or within_cubic_total or within_eleventh_total


def minimum_by_count(primes, required, tame_cap, cutoff):
    inside = [p for p in primes if 7 <= p <= cutoff]
    outside = [p for p in primes if p < 7 or p > cutoff]
    start = max(0, required-len(outside))
    stop = min(tame_cap, required, len(inside))
    assert start <= stop
    straight = prod(outside[:required-start]) * prod(inside[:start])
    test = straight
    for j in range(start+1, stop+1):
        test = (test // outside[required-j]) * inside[j-1]
        straight = min(straight, test)
    return straight


def divisor_bank(q, bound):
    primes = [p for p in prime_list(bound) if p >= 7]
    bank = []
    for support_size in range(1, len(primes)+1):
        if prod(primes[:support_size-1]) > q:
            break
        for factors in combinations(primes, support_size):
            d = prod(factors)
            if d > q >= max(d//p for p in factors):
                bank.append((d, *factors))
    return sorted(bank)


def domain(param, cutoffs=CUTOFFS):
    U = 1 << param.height_bits
    maxb = min(param.b_cap, int_root(U, 11))
    q = int_root(U, 15)
    max_product = min(param.radical_cap * param.loss, int_root(1 << (103*param.height_bits - 30), 165))
    prime_pool = prime_list(1000)
    pmax = param.radical_cap // prod(prime_pool[:param.support-1])
    assert pmax >= prime_pool[param.support-1]
    cube, fifth = int_root(U, 3), int_root(U, 5)
    radix, supports = support_map(maxb, prime_list(pmax))
    bad = rejected_b()
    pivots, counts, quota_sizes, bounds = [], Counter(), Counter(), Counter()
    receipt = hashlib.sha256()
    for b in range(2, maxb+1):
        weight = param.loss if b % 2 == 0 else 1
        if radix[b] * weight != b or gcd(b,30) == 1:
            continue
        counts["support_and_multiplicity_eligible"] += 1
        if b % 31 in bad:
            counts["omitted_modulo_31"] += 1
            continue
        n = param.support - supports[b]
        assert n > 0
        available = [p for p in prime_pool if b % p]
        remaining_weight = param.loss // weight
        smallest = prod(available[:n]) * remaining_weight
        b11 = b**11
        remains = U - b11
        midpoint_power = 3**3 * 5**5 * b11**8
        if smallest*b > max_product or not powers_fit(smallest,remains,cube,fifth,midpoint_power):
            counts["omitted_by_product"] += 1
            continue
        tame = [p for p in available if p >= 7]
        size = 1
        while prod(tame[:size]) <= q*q:
            size += 1
            assert size <= n
        for v in cutoffs:
            least = minimum_by_count(available, n, size-1, v)
            W = remaining_weight * least
            if W*b > max_product or not powers_fit(W,remains,cube,fifth,midpoint_power):
                pivots.append(b)
                quota_sizes[size] += 1
                bounds[v] += 1
                receipt.update(f"{b}\t{size}\t{v}\t{least}\n".encode())
                break
        else:
            raise ValueError(f"{b=} has no sufficient cutoff through {cutoffs[-1]}")
    return q, maxb, pmax, max_product, bad, pivots, divisor_bank(q, max(bounds)), {
        **counts, "quota_frequency": dict(quota_sizes), "cutoff_frequency": dict(bounds),
        "quota_sha256": receipt.hexdigest(),
    }
