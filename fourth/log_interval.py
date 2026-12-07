from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt, prod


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


