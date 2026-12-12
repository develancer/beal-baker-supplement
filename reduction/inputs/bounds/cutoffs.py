"""Recompute the relaxed prime cutoffs of §5 and provide shared logarithm bounds.

See the adjacent README for the score, the two adjacent primes in each row,
and the radical bounds used by the search engines.
"""

import json
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt, prod


S = Q(103, 165)
PRECISION = 10**17


def rounded(lower, upper):
    return (Q((lower * PRECISION).__floor__(), PRECISION),
            Q((upper * PRECISION).__ceil__(), PRECISION))


def series(y):
    t = (y-1)/(y+1)
    assert 0 <= t <= Q(1, 3)
    total = sum(2*t**(2*j+1)/(2*j+1) for j in range(22))
    return rounded(total, total + 2*t**45/(45*(1-t*t)))


L2, U2 = series(Q(2))


@lru_cache(maxsize=None)
def logs(n):
    n = Q(n)
    if n < 1:
        assert n > 0
        low, high = logs(1/n)
        return -high, -low
    e = n.numerator.bit_length() - n.denominator.bit_length()
    if n < (1 << e):
        e -= 1
    lo, hi = series(n / (1 << e))
    return rounded(e*L2 + lo, e*U2 + hi)


def m165(i, j):
    return Q(j, i+j)**(165//i) * Q(i, i+j)**(165//j)


COEFFICIENT = max(m165(i, j) for i, j in [(3, 5), (3, 11), (5, 11)])
assert COEFFICIENT == m165(5, 11) and COEFFICIENT**4 < Q(1, 2**165)


def radical_envelope(k, radical, loss=1, coefficient=COEFFICIENT):
    """Enclose 103 times the logarithm of Baker's upper ratio at the given radical."""
    lo, hi = logs(radical)
    clo, chi = logs(coefficient / loss**165)
    low, high = logs(Q(6, 5*factorial(k)))
    return (103*low + 103*k*logs(lo)[0] + clo - 62*hi,
            103*high + 103*k*logs(hi)[1] + chi - 62*lo)


def height_envelope(h, k, loss=1):
    """Upper bound for all larger heights and all smaller positive support sizes."""
    width = S*h - Q(1, 4)
    log_lo = width*L2 - logs(loss)[1]
    log_hi = width*U2 - logs(loss)[0]
    assert log_lo > k and k*S < (1-S)*log_lo
    ratio_hi = (logs(Q(6, 5*factorial(k)*loss))[1]
                - ((1-S)*h + Q(1, 4))*L2 + k*logs(log_hi)[1])
    assert ratio_hi < 0
    return ratio_hi


def prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))


def ceiling_millionths(value):
    return (value*10**6).__ceil__()


def prime_cutoff(k, primorial, kth_prime):
    """Find the score crossing on P_(k-1) times an integer, then the adjacent primes."""
    base = primorial // kth_prime
    lo, hi = kth_prime, 2**19
    assert 62*logs(primorial)[0] > 103*k
    assert radical_envelope(k, base*lo)[0] > 0 > radical_envelope(k, base*hi)[1]
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lower, upper = radical_envelope(k, base*mid)
        if lower > 0:
            lo = mid
        elif upper < 0:
            hi = mid
        else:
            raise ArithmeticError(f"Increase the logarithm precision for k={k}, multiplier={mid}")
    last = next(q for q in range(lo, kth_prime-1, -1) if prime(q))
    following = next(q for q in range(last+1, 2*last) if prime(q))
    upper_score = radical_envelope(k, base*following)[1]
    assert radical_envelope(k, base*last)[0] > 0 > upper_score
    return last, following, upper_score


def cutoff_rows():
    """Exact score and multiplicity checks for support sizes 23 through 32."""
    small_primes = [n for n in range(2, 150) if prime(n)]
    losses = [2, 4, 3, 3, 2, 2, 2, 1, 1, 1]
    out = []
    for k, allowed_loss in zip(range(23, 33), losses, strict=True):
        primorial = prod(small_primes[:k])
        last, next_prime, prime_upper = prime_cutoff(k, primorial, small_primes[k-1])
        loss_upper = (height_envelope(184, k, 3) if k == 23
                      else radical_envelope(k, primorial, allowed_loss+1)[1])
        assert max(prime_upper, loss_upper) < 0
        out.append(dict(k=k, max_prime=last, next_prime=next_prime, max_loss=allowed_loss,
                        prime_log103_upper_millionths=ceiling_millionths(prime_upper),
                        loss_upper_millionths=ceiling_millionths(loss_upper),
                        loss_log_multiplier=1 if k == 23 else 103))
    return out


def main():
    small_primes = [n for n in range(2, 150) if prime(n)]
    upper32 = radical_envelope(32, Q(61*prod(small_primes[:32]), 20))[1]
    upper31 = radical_envelope(31, Q(81*prod(small_primes[:31]), 10))[1]
    assert max(upper32, upper31) < 0
    heights = {str(k): ceiling_millionths(height_envelope(h, k)) for k, h in [(31, 264), (32, 273)]}
    print(json.dumps(dict(rows=cutoff_rows(), height_log_upper_millionths=heights,
                          ratio32_limit="61/20", ratio32_log103_upper_millionths=ceiling_millionths(upper32),
                          ratio31_limit="81/10", ratio31_log103_upper_millionths=ceiling_millionths(upper31)),
                     indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with arithmetic assertions enabled")
    main()
