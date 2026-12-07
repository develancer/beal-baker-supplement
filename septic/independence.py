#!/usr/bin/env python3
"""Find a degree-one residue character minor for the sixteen entries of Jaswal Table 5.

Simple roots t of h and w of U^2+35 lift to Z_p. These give an embedding E -> Q_p
with varpi and sqrt(-35) reducing to t and w. If a product of the g_j is a fifth
power in E, then its image is a fifth power in Q_p. All the displayed g_j are
units under each selected embedding, so its root is a unit. The product thus
reduces to a fifth power in F_p. An invertible minor forces every exponent in
such a product to vanish mod 5 and proves independence in E^times/E^times5.

Run: python3 -B independence.py
"""
import json
from math import isqrt
from pathlib import Path
import runpy


source = runpy.run_path(str(Path(__file__).with_name("verify.py")))
H, DEN, GENERATORS = (source[key] for key in ("H", "DEN", "GENERATORS"))


def residue(poly, t, p):
    return sum(c*pow(t, i, p) for i, c in enumerate(poly)) % p


def add_independent(row, echelon):
    reduced = list(row)
    for i in range(len(row)):
        coeff = reduced[i]
        if not coeff:
            continue
        if i not in echelon:
            inverse = pow(coeff, -1, 5)
            echelon[i] = [c*inverse % 5 for c in reduced]
            return True
        reduced = [(a - coeff*b) % 5 for a, b in zip(reduced, echelon[i])]
    return False


def determinant(matrix):
    """Bareiss elimination with checked integer division and row-swap signs."""
    data = [list(row) for row in matrix]
    sign, previous = 1, 1
    for k in range(len(data)-1):
        pivot_row = next((i for i in range(k, len(data)) if data[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            data[k], data[pivot_row] = data[pivot_row], data[k]
            sign *= -1
        pivot = data[k][k]
        for i in range(k+1, len(data)):
            for j in range(k+1, len(data)):
                numerator = pivot*data[i][j] - data[i][k]*data[k][j]
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0
                data[i][j] = quotient
            data[i][k] = 0
        previous = pivot
    return sign*data[-1][-1]


def select_rows():
    derivative = [i*c for i,c in enumerate(H) if i]
    echelon = {}
    witness = []
    for p in range(11, 1010, 10):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)) or DEN % p == 0:
            continue
        roots_w = [w for w in range(p) if (w*w+35) % p == 0 and 2*w % p]
        if not roots_w:
            continue
        roots_t = [t for t in range(p) if residue(H,t,p) == 0 and residue(derivative,t,p)]
        if not roots_t:
            continue
        power = (p-1)//5
        zeta = next(r for r in (pow(s, power, p) for s in range(2, p)) if r != 1)
        logs = {pow(zeta, j, p):j for j in range(5)}
        assert len(logs) == 5 and pow(zeta, 5, p) == 1
        for t in roots_t:
            for w in roots_w:
                values = []
                for a,b in GENERATORS:
                    u = (residue(a,t,p)+w*residue(b,t,p))*pow(DEN,-1,p) % p
                    assert u != 0
                    values.append(logs[pow(u,power,p)])
                if add_independent(values, echelon):
                    witness.append({"p":p, "t":t, "w":w, "zeta":zeta, "values":values})
                    if len(witness) == len(GENERATORS):
                        return witness
    return witness


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertion checks execute.")
    rows = select_rows()
    assert len(rows) == len(GENERATORS) == 16
    det_mod_5 = determinant([row["values"] for row in rows]) % 5
    assert det_mod_5 != 0
    print(json.dumps({"rows":rows, "det_mod_5":det_mod_5}, indent=2))
