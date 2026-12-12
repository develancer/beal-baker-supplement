"""Verify the finite comparisons and size estimates in the conductor-31 review."""

from bisect import bisect_right
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import factorial, isqrt, prod


LOG2_LO = Fraction(69314718055994, 10**14)
LOG2_HI = Fraction(69314718055995, 10**14)
BAKER = Fraction(6, 5)
SIGMA = Fraction(103, 165)
SIGMA_13 = Fraction(119, 195)
PRIMES = [n for n in range(2, 152) if all(n % d for d in range(2, isqrt(n) + 1))]
OMITTED = {(127, 149), (131, 149), (137, 139), (137, 149), (139, 149)}


def verify_log_two():
    # log 2 = 2 atanh(1/3). Consecutive terms have ratio less than 1/9.
    n = 18
    partial = sum(Fraction(2, (2*j + 1) * 3**(2*j + 1)) for j in range(n))
    tail = Fraction(9, 8) * Fraction(2, (2*n + 1) * 3**(2*n + 1))
    assert LOG2_LO < partial < partial + tail < LOG2_HI


def log_bounds(n):
    precision = 2048
    index = (n**precision).bit_length() - 1
    return LOG2_LO * index / precision, LOG2_HI * (index + 1) / precision


def primorial_cutoff(s, m):
    """Verify the starting inequalities for the decreasing primorial sequence."""
    primorial = prod(PRIMES[:m])
    log_lo, log_hi = log_bounds(primorial)
    decay = 1/s - 1
    assert decay - m/log_lo > Fraction(1, 3)
    next_prime = PRIMES[m]
    assert next_prime > 27 and log_bounds(next_prime)[1]**3 < next_prime
    numerator = BAKER * log_hi**m / factorial(m)
    assert numerator**decay.denominator < primorial**decay.numerator


def height_cutoff(s, h, k, shift=0):
    """All heights >= 2^h and support sizes <= k fail the indicated envelope."""
    shift = Fraction(shift)
    width = s*h - shift
    assert width * LOG2_LO > k
    assert k*s/width < (1-s) * LOG2_LO
    numerator = BAKER * (width * LOG2_HI)**k / factorial(k)
    exponent = (1-s)*h + shift
    assert numerator**exponent.denominator < (1 << exponent.numerator)


def verify_signatures():
    marks = [4] + [p for p in PRIMES if 3 <= p <= 37]
    allowed = []
    for triple in combinations_with_replacement(sorted(marks), 3):
        sigma = sum(Fraction(1, e) for e in triple)
        if SIGMA_13 < sigma <= SIGMA:
            allowed.append(triple)
    assert allowed == [(3, 4, 29), (3, 4, 31), (3, 4, 37), (3, 5, 11), (3, 7, 7)]
    assert Fraction(2, 3) > SIGMA
    assert Fraction(1, 3) + Fraction(1, 4) + Fraction(1, 41) < SIGMA_13
    assert SIGMA - Fraction(1, 22) < SIGMA_13
    assert min(10**372, 587**37) > 2**284


def placement_bounds(radical, i, j, loss=1):
    """Return rigorous lower and upper bounds on G(R)^103 at k=33."""
    lo, hi = log_bounds(radical)
    max_product_165 = Fraction(j, i+j)**(165//i) * Fraction(i, i+j)**(165//j)
    factor = (BAKER / factorial(33))**103 * max_product_165 / (radical**62 * loss**165)
    return factor * lo**3399, factor * hi**3399


def verify_supports():
    primorial = prod(PRIMES[:33])
    assert (1/SIGMA - 1) * log_bounds(primorial)[0] > 33
    for i, j in [(3, 5), (3, 11)]:
        assert placement_bounds(primorial, i, j)[1] < 1
    assert placement_bounds(primorial, 5, 11)[0] > 1
    assert placement_bounds(primorial, 5, 11, loss=2)[1] < 1
    assert placement_bounds(prod(PRIMES[:32]) * 151, 5, 11)[1] < 1

    primes = tuple(p for p in PRIMES if p <= 149)
    full_product = prod(primes)
    ordered = sorted((full_product // (u*v), (u, v)) for u, v in combinations(primes, 2))
    assert len(ordered) == 595 and {pair for _, pair in ordered[:5]} == OMITTED
    assert placement_bounds(ordered[4][0], 5, 11)[0] > 1
    assert placement_bounds(ordered[5][0], 5, 11)[1] < 1
    return [(radical, [p for p in primes if p not in pair]) for radical, pair in ordered[:5]]


def floor_root(value, degree):
    lo, hi = 0, 1 << ((value.bit_length() + degree - 1) // degree)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**degree <= value:
            lo = mid
        else:
            hi = mid
    return lo


def divisor_count(primes, cap):
    """Count divisors up to cap by splitting the prime set in two."""
    halves = []
    for factors in (primes[:16], primes[16:]):
        divisors = [1]
        for prime in factors:
            divisors += [d*prime for d in divisors if d <= cap//prime]
        halves.append(sorted(divisors))
    left, right = halves
    return sum(bisect_right(right, cap//d) for d in left)


def main():
    if not __debug__:
        raise RuntimeError("Run this checker with assertions enabled.")
    verify_log_two()
    primorial_cutoff(SIGMA, 34)
    height_cutoff(SIGMA, 284, 33)
    primorial_cutoff(SIGMA_13, 24)
    height_cutoff(SIGMA_13, 184, 23)
    height_cutoff(SIGMA, 184, 22, Fraction(2, 11))
    verify_signatures()
    supports = verify_supports()
    cap = floor_root(2**284 - 1, 11)
    assert cap == 59162587
    band = sum(divisor_count(primes, cap) for _, primes in supports)
    all_heights = sum(divisor_count(primes, floor_root(r**3 - 1, 14)) for r, primes in supports)
    assert (band, all_heights) == (1038492, 27636863)
    assert next(e for e in range(1, 31) if pow(2, e, 31) == 1) == 5
    assert next(e for e in range(1, 37) if pow(2, e, 37) == 1) == 36
    assert pow(2, 6, 37) == 27 and pow(2, 12, 37) == 26
    print("Conditional window: original exponents 3, 5, 11; 184 < log2(H) < 284; 23 <= k <= 33")
    print("At k=33: cubic total, squarefree bases, omitted prime pairs", sorted(OMITTED))
    print("Divisor choices including 1: bounded height", band, "and all heights", all_heights)


if __name__ == "__main__":
    main()
