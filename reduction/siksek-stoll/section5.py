#!/usr/bin/env python3
"""Check every local exclusion in Siksek–Stoll, Lemma 5.1."""

from math import comb

from sympy import Poly, ZZ

from q_factors import X, application_forms, evaluate, reverse, squareclass


NO_2_POINTS = (1, 4, 9, 10, 11, 13, 14, 18, 25, 26, 33, 35, 39, 45, 46, 48)
NO_3_POINTS = (20, 42)
EVEN_ONLY = (7, 8, 12, 19, 21, 22, 30, 34)
SURVIVORS = (2, 3, 5, 6, 15, 16, 17, 23, 24, 27, 28, 29, 31, 32, 36, 37, 38, 40, 41, 43, 44, 47, 49)


def chart_coefficients(forms, degrees):
    first = tuple(tuple(map(int, poly.all_coeffs())) for poly in forms)
    second = tuple(tuple(map(int, reverse(poly, degree).all_coeffs()))
                   for poly, degree in zip(forms, degrees))
    return first, second


def rescale(polynomial, offset, scale):
    """Ascending coefficients for P(offset+scale*t), by the binomial theorem."""
    return tuple(scale**j * sum(a * comb(k, j) * offset**(k-j)
                                for k, a in enumerate(polynomial) if k >= j and a)
                 for j in range(len(polynomial)))


def class_on_ball(polynomial, p):
    constant = polynomial[0]
    if constant == 0:
        return None
    mod = p
    while constant % mod == 0:
        mod *= p
    if p == 2:
        mod *= 4
    if all(value % mod == 0 for value in polynomial[1:]):
        return squareclass(constant, p)
    return None


def no_local_square_charts(form, degree, p):
    """Exhaust all residue balls in (u:v)=(x:1) and (1:px)."""
    first = tuple(int(form.nth(i)) for i in range(degree + 1))
    second = rescale(first[::-1], 0, p)
    pending = [(0, first, 0, 1, 0), (1, second, 0, 1, 0)]
    coverage = [0, 0]
    depth = [0, 0]
    while pending:
        idx, poly, x, modulus, n = pending.pop()
        coverage[idx] += 1
        depth[idx] = max(depth[idx], n)
        signature = class_on_ball(poly, p)
        if signature == 0:
            return False, (idx, x, modulus)
        if signature is None:
            assert n < 24, (p, idx, x, modulus, n)
            pending.extend((idx, rescale(poly, a, p), x + modulus * a, modulus * p, n + 1)
                           for a in range(p))
    return True, (coverage, depth)


def projective_test(forms):
    """Whole-domain parity exclusion modulo 2^8."""
    modulus = 2**8
    squares = {x*x % modulus for x in range(modulus)}
    first, second = chart_coefficients(forms, (30, 20, 12))
    charts = [(first, range(modulus)), (second, range(0, modulus, 2))]
    visits = [0, 0]
    square_counts = [0, 0]
    survivors = []
    for i, (polys, xs) in enumerate(charts):
        for x in xs:
            visits[i] += 1
            vals = tuple(evaluate(poly, x, modulus) for poly in polys)
            if vals[0] in squares:
                square_counts[i] += 1
                if any(value % 2 for value in vals):
                    survivors.append((i, x, vals))
    return survivors, (visits, square_counts)


def main():
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    forms = application_forms()
    control = Poly(X**4 + X + 2, X, domain=ZZ)
    assert not no_local_square_charts(control, 4, 3)[0]
    assert control.eval(1) == 4 and all(control.eval(3*a) % 3 == 2 for a in range(3))
    for p, cases in ((2, NO_2_POINTS), (3, NO_3_POINTS)):
        for i in cases:
            excludes, stats = no_local_square_charts(forms[i][0], 30, p)
            assert excludes, (p, i, stats)
            print('empty', p, i, stats)
    for i in EVEN_ONLY:
        witnesses, stats = projective_test(forms[i])
        assert not witnesses, (i, witnesses)
        print('even', i, stats)
    assert set(forms) - set(NO_2_POINTS) - set(NO_3_POINTS) - set(EVEN_ONLY) == set(SURVIVORS)
    print('survivors', len(SURVIVORS), *SURVIVORS)


if __name__ == '__main__':
    main()
