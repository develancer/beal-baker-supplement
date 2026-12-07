"""Generate exact prime quotas by increasing products and greedy selection."""

from collections import Counter
import hashlib
from itertools import islice
from math import gcd, isqrt, prod

from inputs import CUTOFFS, LOWER


def root(n, exponent):
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + exponent - 1) // exponent)
    while True:
        y = ((exponent - 1) * x + n // x**(exponent - 1)) // exponent
        if y >= x:
            return x
        x = y


def primes_through(limit):
    possible = bytearray(b"\1") * (limit + 1)
    possible[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if possible[p]:
            possible[p*p::p] = b"\0" * ((limit-p*p)//p + 1)
    return [p for p, status in enumerate(possible) if status]


def possible_pivots(loss, limit, primes):
    # The nonempty 2,3,5 subset determines gcd(b,30)>1. Inside that
    # subset the even D=2 case contributes the whole weight 4.
    def extend(b, omega, start):
        yield b, omega
        maximum = limit // b
        for i in range(start, len(primes)):
            p = primes[i]
            if p > maximum:
                break
            yield from extend(b*p, omega+1, i+1)

    weights = (2 * loss, 3, 5)
    for mask in range(1, 8):
        start = prod(weight for i, weight in enumerate(weights) if mask & (1 << i))
        if start <= limit:
            yield from extend(start, mask.bit_count(), 3)


def forbidden_residues():
    fifth = {pow(a, 5, 31) for a in range(31)}
    cube = {pow(c, 3, 31) for c in range(31)}
    sums = {(a + c) % 31 for a in fifth for c in cube}
    # Both terms are signed freely. Each power-image set equals its negative.
    return sorted(b for b in range(31) if pow(b, 11, 31) not in sums)


def pivot_cap(b, U, C, A, global_product):
    b11 = b**11
    rem = U - b11
    summand = b * max(A * root(rem, 3), C * root(rem, 5))
    total = b * root(3**3 * 5**5 * b11**8 // 8**8, 15)
    return min(global_product, max(summand, total))


def quota(b, needed, q_squared, upper, scale, pool, cutoffs):
    available = [p for p in pool if b % p]
    assert len(available) >= needed > 0
    if scale * prod(available[:needed]) > upper:
        return None
    tame_min, quota_size = 1, 0
    for p in available:
        if p >= 7:
            tame_min *= p
            quota_size += 1
            if tame_min > q_squared:
                break
    assert 0 < quota_size <= needed and tame_min > q_squared
    for bound in cutoffs:
        limited, minimum, chosen = 0, scale, 0
        for p in available:
            if 7 <= p <= bound:
                if limited == quota_size - 1:
                    continue
                limited += 1
            minimum *= p
            chosen += 1
            if chosen == needed:
                break
        assert chosen == needed
        if minimum > upper:
            return quota_size, bound, minimum // scale
    raise ValueError(f"{b=} has no sufficient cutoff through {cutoffs[-1]}")


def carriers(q, bound):
    pool = primes_through(bound)[3:]
    rows = []

    def extend(value, factors, start):
        if value > q:
            if value // factors[0] <= q:
                rows.append((value, *factors))
            return
        for index in range(start, len(pool)):
            p = pool[index]
            extend(value * p, (*factors, p), index + 1)

    extend(1, (), 0)
    return sorted(rows)


def domain(param, cutoffs=CUTOFFS):
    U = 2 ** param.height_bits
    q = root(U, 15)
    bmax = min(root(U, 11), param.b_cap)
    all_small_primes = primes_through(1000)
    global_product = min(param.loss * param.radical_cap, root(2**(103*param.height_bits-30), 165))
    pmax = param.radical_cap // prod(all_small_primes[:param.support-1])
    assert pmax >= all_small_primes[param.support-1]
    prime_values = primes_through(pmax)
    cube_root, fifth_root = root(U, 3), root(U, 5)
    omitted = forbidden_residues()
    pivots, quota_rows, counts = [], {}, Counter()
    for b, omega in possible_pivots(param.loss, bmax, prime_values):
        counts["support_and_multiplicity_eligible"] += 1
        if b % 31 in omitted:
            counts["omitted_modulo_31"] += 1
            continue
        needed = param.support - omega
        scale = b * (param.loss if b % 2 else 1)
        if scale * prod(islice((p for p in all_small_primes if b % p), needed)) > global_product:
            counts["omitted_by_product"] += 1
            continue
        cap = pivot_cap(b, U, cube_root, fifth_root, global_product)
        row = quota(b, needed, q*q, cap, scale, all_small_primes, cutoffs)
        if row is None:
            counts["omitted_by_product"] += 1
            continue
        pivots.append(b)
        quota_rows[b] = row
    pivots.sort()
    width = max(row[1] for row in quota_rows.values())
    divisors = carriers(q, width)
    cert = hashlib.sha256()
    for b in pivots:
        j, v, least = quota_rows[b]
        cert.update(f"{b}\t{j}\t{v}\t{least}\n".encode())
    return q, bmax, pmax, global_product, omitted, pivots, divisors, {
        **counts,
        "quota_frequency": dict(Counter(quota_rows[b][0] for b in pivots)),
        "cutoff_frequency": dict(Counter(quota_rows[b][1] for b in pivots)),
        "quota_sha256": cert.hexdigest(),
    }
