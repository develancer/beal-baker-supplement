"""Recompute the three radical cutoffs and the eight original exponent multisets.

Python 3.9+ standard library. All proof comparisons use integers or fractions.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
from math import ceil, factorial, floor, isqrt, prod

GRID = 1 << 144
NTERMS = 56


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def primes_below(limit):
    return [p for p in range(2, limit) if all(p % d for d in range(2, isqrt(p) + 1))]


def round_out(lo, hi):
    return Q(floor(lo * GRID), GRID), Q(ceil(hi * GRID), GRID)


def log_unit(t):
    """Bounds log(t) for 1 <= t <= 2 by summing 2 atanh((t-1)/(t+1))."""
    require(1 <= t <= 2, "log range")
    v = (t - 1) / (t + 1)
    v2, power, total = v*v, v, Q(0)
    for i in range(NTERMS):
        total += power / (2*i + 1)
        power *= v2
    tail = power / ((2*NTERMS + 1) * (1 - v2))
    return round_out(2*total, 2*(total + tail))


LOG2 = log_unit(Q(2))


@lru_cache(maxsize=None)
def logs(t):
    t = Q(t)
    require(t > 0, "positive logarithm argument required")
    if t < 1:
        lo, hi = logs(1/t)
        return -hi, -lo
    b = t.numerator.bit_length() - t.denominator.bit_length()
    if (1 << b) > t:
        b -= 1
    lo, hi = log_unit(t / (1 << b))
    return round_out(lo + b*LOG2[0], hi + b*LOG2[1])


def verify_moments():
    for m, j, count in [(5, 202, 114), (3, 40, 22), (4, 99, 54)]:
        T = m**4
        primes = primes_below(T)
        require(len(primes) == count, "prime product count")
        require(6**4 * T**count < 2**j * 5**4 * prod(primes), "moment bound")
    require((1 << 302643) < prod(primes_below(152)[:34])**1658, "support termination")


def verify_envelopes():
    primes = primes_below(152)
    for h, s, wanted in [(120, Q(3,5), -120140), (178, Q(119,195), -118920),
                           (147, Q(127,210), -5161)]:
        require(s < Q(3057,5000), "common moment cutoff")
        lam = 1/s - 1
        scores = []
        for k in range(1, 34):
            P = prod(primes[:k])
            if P**s.denominator >= 2**(h*s.numerator):
                lo, hi = logs(P)
            else:
                lo, hi = (s*h*l for l in LOG2)
            require(lam > k/lo, "derivative at upper branch")
            upper = logs(Q(6,5*factorial(k)))[1] + k*logs(hi)[1] - lam*lo
            require(upper < 0, "Baker score")
            scores.append(ceil(10**6*upper))
        require(max(scores) == wanted, "rounded worst score")
        print(f"height >= 2^{h}: ratio > {s}, largest upper score in millionths {max(scores)}")


def verify_projection():
    marks = [(3,4,5), (3,4,7), (3,5,5), (4,5,5), (3,7,7)]
    marks += [(3,4,p) for p in primes_below(152) if p >= 17]
    kept = []
    for a,b,c in combinations_with_replacement(range(3,152), 3):
        if 5*(a*b + a*c + b*c) <= 3*a*b*c:
            continue
        if any(sum(n%d == 0 for n in (a,b,c)) >= 2 for d in (3,4)):
            continue
        if any(i%x == j%y == k%z == 0 for i,j,k in permutations((a,b,c))
               for x,y,z in marks):
            continue
        kept.append((a,b,c))
    expected = [(3,4,11),(3,4,13),(3,4,22),(3,4,26),(3,5,7),(3,5,11),(3,5,13),(3,5,14)]
    require(kept == expected, "original exponents")
    print("original exponent multisets:", kept)


if __name__ == "__main__":
    verify_moments()
    verify_envelopes()
    verify_projection()
