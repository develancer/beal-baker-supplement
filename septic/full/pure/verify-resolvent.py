#!/usr/bin/env python3
"""Reconstruct both Fano resolvents by formal Newton iteration over Q(zeta_7)."""

import argparse
from itertools import permutations
import json
from pathlib import Path

from sage.all import CyclotomicField, PowerSeriesRing, QQ


def need(ok, explanation):
    if not ok:
        raise ValueError(explanation)


def parity(p):
    return sum(a > b for i, a in enumerate(p) for b in p[i + 1:]) % 2


def image(seed, p):
    return tuple(sorted(tuple(sorted(p[a] for a in line)) for line in seed))


def make_orbits():
    seed = tuple(sorted(tuple(sorted((i + a) % 7 for a in (1, 2, 4))) for i in range(7)))
    groups = [set(), set()]
    stabilizer_order = 0
    for p in permutations(range(7)):
        q = image(seed, p)
        sign = parity(p)
        groups[sign].add(q)
        if q == seed:
            need(sign == 0, "an odd permutation stabilizes the Fano plane")
            stabilizer_order += 1
    need(stabilizer_order == 168, "wrong Fano stabilizer order")
    need(all(len(orbit) == 15 for orbit in groups) and not groups[0] & groups[1], "wrong orbit sizes or overlap")
    return [sorted(orbit) for orbit in groups]


def fraction(q):
    return QQ(q[0]) / q[1]


def expand(certificate):
    field = CyclotomicField(7, "zeta")
    zeta = field.gen()
    delta = field(1)
    for i in range(7):
        for j in range(i + 1, 7):
            delta *= zeta**i - zeta**j
    delta /= 343
    need(delta == -1 - 2*zeta - 2*zeta**2 - 2*zeta**4 and delta**2 == -7, "orientation changed")
    need(field([fraction(q) for q in certificate["delta_basis"]]) == delta, "certificate Vandermonde mismatch")
    precision = 46
    series = PowerSeriesRing(field, "u", default_prec=precision)
    u = series.gen()
    z = series(1).add_bigoh(precision)
    for _ in range(6):
        nz = z**7 - QQ(7)/3*u*z**6 + QQ(7)/5*u**2*z**5 - 1
        dz = 7*z**6 - 14*u*z**5 + 7*u**2*z**4
        z -= nz / dz
    need(z[0] == 1 and (z**7 - QQ(7)/3*u*z**6 + QQ(7)/5*u**2*z**5 - 1).valuation() >= precision,
         "formal equation not verified modulo u^46")
    need([z[i] for i in range(precision)] == [field(fraction(c)) for c in certificate["root_coefficients"]],
         "root series coefficients changed")
    roots = [series([z[n]*zeta**((1-n)*j % 7) for n in range(precision)]).add_bigoh(precision) for j in range(7)]
    orbits = make_orbits()
    expected_orbits = [frozenset(tuple(tuple(line) for line in plane) for plane in orbit) for orbit in certificate["fano_classes"]]
    verify_order = [expected_orbits.index(frozenset(orbit)) for orbit in orbits]
    need(sorted(verify_order) == [0, 1], "certificate Fano planes changed")
    for orbit_index, orbit in zip(verify_order, orbits):
        coefficients = [series(1).add_bigoh(precision)]
        for plane in orbit:
            w = sum(roots[i]*roots[j]*roots[k] for i, j, k in plane)
            coefficients = [a-w*b for a, b in zip(coefficients+[series.zero()], [series.zero()]+coefficients)]
        need(len(coefficients)==16, "resolvent degree changed")
        for k, c in enumerate(coefficients):
            row = certificate["model_coefficients"][orbit_index][k]
            need(len(row)==3*k//7+1, "resolvent coefficient row has wrong length")
            required = [field(0)]*precision
            for m, (a, b) in enumerate(row):
                required[3*k-7*m] = 15**m * (fraction(a) + delta*fraction(b))
            need([c[i] for i in range(precision)] == required, "resolvent coefficient or vanishing tail changed")
    return verify_order


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    data = json.loads(args.certificate.read_bytes())
    order = expand(data)
    print(json.dumps({"status": "PASS", "precision": 46, "Fano_orbits": [15, 15],
                      "stabilizer_order": 168, "square_multiplier_seed_orbit": order[0]}, sort_keys=True))


if __name__ == "__main__":
    main()
