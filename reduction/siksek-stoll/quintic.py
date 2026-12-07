#!/usr/bin/env python3
"""Recompute the thirteen partial-descent emptiness results in §6.1."""

import argparse
from math import lcm

from sage.all import AA, Infinity, NumberField, PolynomialRing, QQ, ZZ, prime_range, proof

from forms import application_triple


FIELD_ROWS = {
    (15, 16, 23, 24): (-6, -15, -10, 0, 0, 1),
    (27, 28, 37, 38, 43, 44): (60, 30, 20, 0, 0, 1),
    (29,): (18, 45, 30, 0, 0, 1),
    (40,): (6, 30, 20, 0, 0, 1),
    (41,): (12, 45, 60, 30, 0, 1),
}
FIELDS = {i: defining for family, defining in FIELD_ROWS.items() for i in family}
QX = PolynomialRing(QQ, "x")
x = QX.gen()
# The final exclusions for cases 24 and 40 use leading-coefficient primes
# above 97. All thirteen cases are resolved by the following cutoff.
MAX_PRIME = 827


def require(condition, description):
    if not condition:
        raise ValueError(description)


def scaled_integral(factor):
    scale = lcm(*(int(coefficient.denominator()) for coefficient in factor.list()))
    integral = scale * factor
    require(all(coefficient.is_integral() for coefficient in integral.list()),
            "a factor is not integral in the chosen scaling")
    return scale, integral


def polynomial_norm(polynomial, defining):
    ring = PolynomialRing(QX, "a")
    theta = ring.gen()
    value = sum(ring(coefficient.polynomial().list()) * x**i
                for i, coefficient in enumerate(polynomial.list()))
    return QX(ring(defining).resultant(value))


def prepare(index):
    first, _, _ = application_triple(index)
    f = QX(first(x, 1))
    require(f.degree() == 30 and f.is_irreducible(), (index, "irreducible degree 30"))
    defining = FIELDS[index]
    field = NumberField(QX(defining), "theta")
    field_ring = PolynomialRing(field, "x")
    fact = sorted(field_ring(f).factor(), key=lambda pair: pair[0].degree())
    require([(factor.degree(), power) for factor, power in fact] == [(6, 1), (24, 1)],
            (index, "factorization pattern"))
    scale, short = scaled_integral(fact[0][0].monic())
    other_scale, long = scaled_integral(fact[1][0].monic())
    multiplier = QQ(scale * other_scale) / f.leading_coefficient()
    require(short * long == multiplier * field_ring(f), (index, "scaled product"))
    norm_scalar = QQ(scale)**5 / f.leading_coefficient()
    require(polynomial_norm(short, defining) == norm_scalar * f, (index, "sextic norm"))
    support = ZZ(abs(f.discriminant() * f.leading_coefficient() * scale * other_scale)).prime_divisors()
    places = [place for p in support for place in field.primes_above(p)]
    generators = list(field.selmer_generators(places, 2, proof=True))
    classes = [field.one()]
    for generator in generators:
        classes += [a * generator for a in classes]
    classes = [a for a in classes if (a.norm() / norm_scalar).is_square()]
    print("GLOBAL", index, "S", list(support), "generators", len(generators),
          "after norm", len(classes), flush=True)
    return f, short, field, classes


def signs(value, embeddings):
    return tuple(embed(value) > 0 for embed in embeddings)


def between(lower, upper):
    if lower is None:
        return QQ(upper.floor() - 1)
    if upper is None:
        return QQ(lower.ceil() + 1)
    denominator = ZZ(1)
    while True:
        candidate = QQ((lower * denominator).floor() + 1) / denominator
        if candidate < upper:
            return candidate
        denominator *= 2


def real_filter(f, factor, field, candidates):
    roots = f.roots(AA, multiplicities=False)
    embeddings = field.embeddings(AA)
    classes = set()
    for lower, upper in zip([None, *roots], [*roots, None]):
        if lower is None and upper is None:
            point = QQ(0)
        else:
            point = between(lower, upper)
        if f(point) > 0:
            classes.add(signs(factor(point), embeddings))
    if f.leading_coefficient() > 0:
        classes.add(signs(factor.leading_coefficient(), embeddings))
    return [a for a in candidates if signs(a, embeddings) in classes]


class LocalPlace:
    def __init__(self, field, prime, ideal):
        self.p = prime
        self.ideal = ideal
        self.e = ideal.ramification_index()
        self.uniformizer = field.uniformizer(ideal)
        self.precision = 2 * self.e + 1 if prime == 2 else 1
        if prime == 2:
            self.modulus = ideal**self.precision
            self.orders = self.modulus.idealstar(2).invariants()
        else:
            self.residue = ideal.residue_field()

    def value(self, element):
        return Infinity if not element else element.valuation(self.ideal)

    def unit_class(self, element, order):
        unit = element / self.uniformizer**order
        if self.p != 2:
            reduction = self.residue(unit)
            require(bool(reduction), "local unit has zero residue")
            return (int(not reduction.is_square()),)
        return tuple(int(k % 2) for k, size in zip(self.modulus.ideallog(unit), self.orders)
                     if size % 2 == 0)

    def square_class(self, element):
        order = self.value(element)
        return int(order % 2), self.unit_class(element, order)

    def ball_pattern(self, element, derivative, depth):
        bound = min(2 * self.e * depth, self.value(derivative) + self.e * depth)
        order = self.value(element)
        if order >= bound:
            return None, None
        if bound - order < self.precision:
            return int(order % 2), None
        return int(order % 2), self.unit_class(element, order)


def rational_square_ball(value, derivative, prime, depth):
    bound = min(2 * depth, derivative.valuation(prime) + depth)
    order = value.valuation(prime)
    if order >= bound:
        return None
    if order % 2:
        return False
    unit = ZZ(value / prime**order)
    if prime != 2:
        return unit.kronecker(prime) == 1
    precision = min(3, bound - order)
    if unit % (2**precision) != 1:
        return False
    return True if precision == 3 else None


def compatible(pattern, exact):
    return all((parity is None or parity == other_parity) and
               (unit is None or unit == other_unit)
               for (parity, unit), (other_parity, other_unit) in zip(pattern, exact))


def upper_image(polynomial, factor, prime, places, sought, limit):
    """Return possible signatures on all of Z_p, using wildcards at the cutoff."""
    remaining = set(sought)
    difference = polynomial.derivative()
    short_difference = factor.derivative()
    balls = [(ZZ(a), 1) for a in range(prime)]
    visited = unresolved = 0
    while balls and remaining:
        center, depth = balls.pop()
        visited += 1
        square = rational_square_ball(polynomial(center), difference(center), prime, depth)
        if square is not False:
            element, derivative = factor(center), short_difference(center)
            pattern = tuple(place.ball_pattern(element, derivative, depth) for place in places)
            matching = {value for value in remaining if compatible(pattern, value)}
            if matching:
                complete = square is True and all(unit is not None for parity, unit in pattern)
                if complete or depth == limit:
                    unresolved += int(not complete)
                    remaining.difference_update(matching)
                else:
                    step = prime**depth
                    balls.extend((center + digit * step, depth + 1) for digit in range(prime))
    return sought - remaining, visited, unresolved


def local_filter(f, factor, field, candidates, prime, limit):
    places = [LocalPlace(field, prime, ideal) for ideal in field.primes_above(prime)]
    signatures = {a: tuple(place.square_class(a) for place in places) for a in candidates}
    sought = set(signatures.values())
    charts = ((f, factor), (f.reverse()(prime*x), factor.reverse()(prime*factor.parent().gen())))
    a, na, ua = upper_image(*charts[0], prime, places, sought, limit)
    if sought == a:
        return list(candidates), na, ua
    b, nb, ub = upper_image(*charts[1], prime, places, sought - a, limit)
    return [c for c in candidates if signatures[c] in (a | b)], na + nb, ua + ub


def verify(index, limit):
    f, factor, field, candidates = prepare(index)
    candidates = real_filter(f, factor, field, candidates)
    print("REAL", index, len(candidates), flush=True)
    leading_primes = ZZ(abs(f.leading_coefficient())).prime_divisors()
    places = sorted(set(prime_range(100)) | {p for p in leading_primes if p <= MAX_PRIME})
    for p in places:
        if not candidates:
            break
        candidates, visited, unresolved = local_filter(f, factor, field, candidates, p, limit)
        print("LOCAL", index, p, "remaining", len(candidates),
              "visited", visited, "unresolved", unresolved, flush=True)
    require(not candidates, (index, "unresolved global classes", len(candidates)))
    print("EMPTY", index, flush=True)


if __name__ == "__main__":
    proof.number_field(True)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", type=int, choices=sorted(FIELDS))
    parser.add_argument("--depth", type=int, default=8)
    args = parser.parse_args()
    require(args.depth >= 1, "positive maximum refinement depth required")
    for index in [args.case] if args.case is not None else sorted(FIELDS):
        verify(index, args.depth)
