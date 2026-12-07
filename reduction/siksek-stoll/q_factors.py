#!/usr/bin/env python3
"""Independent square-class bounds for the rational-factor cases of Siksek–Stoll §6."""

import argparse
from collections import deque
from functools import reduce
from itertools import combinations, product
from math import comb, prod
from operator import xor
import json
from pathlib import Path

from sympy import Poly, QQ, Rational, Symbol, ZZ, factorint, primerange, resultant


FORMS = Path(__file__).with_name('edwards-vectors.txt')
X = Symbol('x')
TYPES = {
    2: (10, 20), 36: (10, 20),
    3: (6, 12, 12), 17: (6, 12, 12), 47: (6, 12, 12),
    **dict.fromkeys((5, 6, 31, 32, 49), (1, 1, 4, 4, 4, 8, 8)),
}
TWO_ADIC_UNITS = {1: 0, 7: 1, 5: 2, 3: 3}
EXPECTED_CLASSES = {
    2: ((1, 1),),
    3: ((1, 1, 1),),
    5: ((1, -30, 3, -1, 1, 5, 1), (1, 6, 15, 5, 5, 5, 1)),
    6: ((1, -6, 15, 5, 5, 5, 1), (1, 30, 3, -1, 1, 5, 1)),
    17: ((1, 1, 1),),
    31: ((1, -6, 15, -5, 5, 1, 5), (1, 30, 3, 1, 1, 1, 5)),
    32: ((1, -30, 3, 1, 1, 1, 5), (1, 6, 15, -5, 5, 1, 5)),
    36: ((1, 1),),
    47: ((2, -1, 2),),
    49: ((1, -15, 1, 3, 1, 5, 1), (1, 3, -5, 15, 5, 5, 1)),
}



def edwards_forms():
    """Use covariance to dehomogenize the Hessian and transvectant first."""
    table = [line.split(',') for line in FORMS.read_text().splitlines()]
    assert len(table) == 27 and all(len(row) == 13 for row in table)
    result = {}
    for i, vector in enumerate(table, 1):
        h = Poly(sum(comb(12, j) * Rational(entry) * X**j
                     for j, entry in enumerate(vector)), X, domain=QQ)
        hp = h.diff()
        g = (132 * h * hp.diff() - 121 * hp**2).mul_ground(Rational(1, 132**2))
        f = (5 * hp * g - 3 * h * g.diff()).mul_ground(Rational(1, 60))
        assert (f**2 + g**3 + h**5).is_zero
        result[i] = tuple(form.set_domain(ZZ) for form in (f, g, h))
    for start, stop, delta in ((28, 29, 27), (30, 41, 25), (42, 49, 23)):
        for i in range(start, stop + 1):
            f, g, h = result[i - delta]
            result[i] = (-f, g, h)
    return result


def application_forms():
    """The case numbers in §§5–6 group each sign pair next to its form."""
    appended = edwards_forms()
    second = {i - delta: i for start, stop, delta in ((28, 29, 27), (30, 41, 25), (42, 49, 23))
              for i in range(start, stop + 1)}
    labels = [j for i in range(1, 28) for j in ([i, second[i]] if i in second else [i])]
    return {i: appended[j] for i, j in enumerate(labels, 1)}


def reverse(poly, degree):
    """Return the other chart, retaining the homogeneous degree."""
    return Poly.from_list([poly.nth(j) for j in range(degree + 1)], X, domain=ZZ)


def factors_of(f, i):
    c, affine = f.factor_list()
    factors = [(int(g.degree()), g) for g, multiple in affine if multiple == 1]
    assert len(factors) == len(affine) and 29 <= f.degree() <= 30, (i, f.degree())
    if f.degree() < 30:
        factors.insert(0, (1, Poly(1, X, domain=ZZ)))
    factors.sort(key=lambda pair: (pair[0], tuple(pair[1].all_coeffs())))
    assert tuple(degree for degree, _ in factors) == TYPES[i]
    assert prod(poly for _, poly in factors).mul_ground(c) == f
    return int(c), factors


def supports(c, factors):
    first = [poly for _, poly in factors]
    other = [reverse(poly, degree) for degree, poly in factors]
    supported = [set(factorint(abs(c))) for _ in factors]
    for a, b in combinations(range(len(factors)), 2):
        r = resultant(first[a], first[b], X)
        s = resultant(other[a], other[b], X)
        assert r and s
        primes = factorint(abs(int(r * s)))
        supported[a].update(primes)
        supported[b].update(primes)
    return supported


def squareclass(v, p):
    """Return v_p mod 2 in bit 0 and the unit square class above it."""
    assert v != 0
    parity = 0
    while v % p == 0:
        v //= p
        parity ^= 1
    if p == 2:
        return parity | TWO_ADIC_UNITS[v % 8] << 1
    return parity | 2 * (pow(v % p, (p - 1) // 2, p) != 1)


def quotient(classes, odd):
    if not odd:
        return tuple(classes)
    shift = classes[odd[0]]
    return tuple(value ^ shift if j in odd else value for j, value in enumerate(classes))


def evaluate(coefficients, x, modulus):
    y = 0
    for a in coefficients:
        y = (y * x + a) % modulus
    return y


def stable_class(coefficients, x, p, modulus):
    value = evaluate(coefficients, x, modulus)
    if not value:
        return None
    if p == 2:
        val = (value & -value).bit_length() - 1
        if modulus >> val < 8:
            return None
    return squareclass(value, p)


def local_image(c, factors, p, odd):
    """Conservative image of C(Q_p), including all possible p-adic roots."""
    fwd = [tuple(map(int, poly.all_coeffs())) for _, poly in factors]
    rev = [tuple(map(int, reverse(poly, degree).all_coeffs())) for degree, poly in factors]
    constant_class = squareclass(c, p)
    output = set()
    examined = 0
    deepest = 0
    # (x:1), x in Z_p; then (1:x), x in p Z_p.
    todo = [(fwd, a, p, 1) for a in range(p)] + [(rev, 0, p, 1)]
    while todo:
        chart, x, modulus, depth = todo.pop()
        examined += 1
        deepest = max(depth, deepest)
        classes = [stable_class(coefficients, x, p, modulus) for coefficients in chart]
        missing = [j for j, value in enumerate(classes) if value is None]
        remainder = reduce(xor, (value for value in classes if value is not None), constant_class)
        if len(missing) > 1:
            assert depth < 24, (p, x, modulus, depth)
            # Current class is x modulo `modulus`; each child refines it.
            todo.extend((chart, x + a * modulus, p * modulus, depth + 1) for a in range(p))
        elif missing:
            classes[missing[0]] = remainder
            output.add(quotient(classes, odd))
        elif remainder == 0:
            output.add(quotient(classes, odd))
    return output, (examined, deepest)


def real_image(c, f, factors, odd):
    """All signs on the real components, with signs at branch points by limits."""
    precision = 10
    while True:
        intervals = f.intervals(eps=Rational(1, precision))
        assert all(multiple == 1 for _, multiple in intervals)
        intervals = [ends for ends, _ in intervals]
        if all(a[1] < b[0] for a, b in zip(intervals, intervals[1:])):
            break
        precision *= 10
    samples = ([0] if not intervals else
               [intervals[0][0] - 1] + [(a[1] + b[0]) / 2 for a, b in zip(intervals, intervals[1:])]
               + [intervals[-1][1] + 1])
    signs = {}
    for point in samples:
        values = [poly.eval(point) for _, poly in factors]
        assert all(values)
        if c * prod(values) > 0:
            signs[quotient([int(bool(value < 0)) for value in values], odd)] = str(point)
    return signs


def exact_witnesses(c, factors, p, odd, targets):
    """Find integer chart samples for every requested local class."""
    first = [poly for _, poly in factors]
    second = [reverse(poly, degree) for degree, poly in factors]
    charts = [first, second]
    modular = [[tuple(map(int, poly.all_coeffs())) for poly in chart] for chart in charts]
    constant_class = squareclass(c, p)
    pending = deque([(0, a, p, 1) for a in range(p)] + [(1, 0, p, 1)])
    witnessed = {}
    while pending and witnessed.keys() != targets:
        chart, x, modulus, depth = pending.popleft()
        values = [int(poly.eval(x)) for poly in charts[chart]]
        if all(values):
            signatures = tuple(squareclass(value, p) for value in values)
            if reduce(xor, signatures, constant_class) == 0:
                signature = quotient(signatures, odd)
                if signature in targets and signature not in witnessed:
                    witnessed[signature] = [chart, x]
        if depth == 24:
            continue
        classes = [stable_class(coefficients, x, p, modulus) for coefficients in modular[chart]]
        missing = [j for j, value in enumerate(classes) if value is None]
        if not missing:
            # All signatures are already fixed on this entire ball.
            continue
        if len(missing) == 1:
            classes[missing[0]] = reduce(xor, (value for value in classes if value is not None), constant_class)
            if quotient(classes, odd) not in targets - witnessed.keys():
                continue
        pending.extend((chart, x + modulus * digit, p * modulus, depth + 1) for digit in range(p))
    assert witnessed.keys() == targets, (p, targets - witnessed.keys())
    return witnessed


def val_choices(p, c, supported, local, odd):
    allowed = [[0, 1] if p in supp else [0] for supp in supported]
    parity = squareclass(c, p) & 1
    choices = {quotient(bits, odd) for bits in product(*allowed) if sum(bits) % 2 == parity}
    if local is not None:
        choices &= {tuple(value & 1 for value in image) for image in local}
    return choices


def check(i, f):
    c, factors = factors_of(f, i)
    needs = supports(c, factors)
    support = sorted(set.union(*needs))
    odd = tuple(j for j, (degree, _) in enumerate(factors) if degree % 2)
    ps = sorted(set(primerange(2, 100)) | set(factorint(abs(int(f.LC())))))
    signs = real_image(c, f, factors, odd)
    local = {p: local_image(c, factors, int(p), odd) for p in ps}
    choices = [val_choices(p, c, needs, local[p][0] if p in local else None, odd)
               for p in support]
    compatible = []
    for sign, *values in product(signs, *choices):
        alpha = tuple((-1)**s * prod(p for p, mask in zip(support, values) if mask[j])
                      for j, s in enumerate(sign))
        if all(tuple(squareclass(entry, int(p)) for entry in alpha) in image
               for p, (image, _) in local.items()):
            compatible.append(alpha)
    assert tuple(sorted(compatible)) == EXPECTED_CLASSES[i], (i, compatible)
    targets = {p: {tuple(squareclass(entry, int(p)) for entry in alpha) for alpha in compatible}
               for p in ps}
    samples = {p: exact_witnesses(c, factors, int(p), odd, target) for p, target in targets.items()}
    representatives = [{
        'alpha': alpha,
        'real_x': signs[tuple(int(entry < 0) for entry in alpha)],
        'finite_charts': {p: samples[p][tuple(squareclass(entry, int(p)) for entry in alpha)]
                          for p in ps},
    } for alpha in sorted(compatible)]
    return {
        'index': i,
        'scalar': c,
        'factors': [[degree, list(map(int, poly.all_coeffs()))] for degree, poly in factors],
        'supports': [sorted(map(int, vals)) for vals in needs],
        'candidate_count_after_signs_and_valuations': len(signs) * prod(map(len, choices)),
        'local': {p: {'image_size_upper_bound': len(image), 'residue_classes': examined,
                     'max_depth': deepest} for p, (image, (examined, deepest)) in local.items()},
        'remaining': sorted(compatible),
        'witnesses': representatives,
    }


def check_displayed_examples(forms):
    """The printed products for f₂, f₃ and f₅ fix their application labels."""
    known = {
        2: (20736*X**10 + 1) * (429981696*X**20 + 1558683648*X**15
                                - 207484416*X**10 - 75168*X**5 + 1),
        3: (320*X**6 + 1) * (102400*X**12 + 32000*X**9 + 16440*X**6 - 100*X**3 + 1)
           * (102400*X**12 + 896000*X**9 - 140160*X**6 - 2800*X**3 + 1),
        5: 2*X * (45*X**4 - 1) * (405*X**4 + 30*X**2 + 1) * (15*X**4 + 10*X**2 + 3)
           * (405*X**8 - 540*X**6 + 846*X**4 - 60*X**2 + 5)
           * (50625*X**8 - 13500*X**6 + 4230*X**4 - 60*X**2 + 1),
    }
    for i, expression in known.items():
        assert forms[i][0] == Poly(expression, X, domain=ZZ), i


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--index', type=int, choices=sorted(TYPES))
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    forms = application_forms()
    check_displayed_examples(forms)
    rows = (args.index,) if args.index is not None else sorted(TYPES)
    for i in rows:
        print(json.dumps(check(i, forms[i][0]), sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
