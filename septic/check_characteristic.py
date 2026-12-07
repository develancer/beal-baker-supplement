"""Verify proposed degree-14 multiplication polynomials at 15 integer arguments."""
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
data = runpy.run_path(str(HERE / "verify.py"))
determinant = runpy.run_path(str(HERE / "independence.py"))["determinant"]


def product(a, b):
    coefficients = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            coefficients[i+j] += x*y
    return coefficients


def reduce_septic(coefficients):
    h = data["H"]
    a = list(coefficients)
    while len(a) > 7:
        lead = a.pop()
        offset = len(a) - 7
        for j in range(7):
            a[offset+j] -= lead*h[j]
    return a + [0]*(7-len(a))


def norm_value(a, b, d, n):
    # Norm down the quadratic extension first. In the monic integral quotient,
    # the determinant of multiplication gives the remaining degree-seven norm.
    minus_a = [-v for v in a]
    minus_a[0] += d*n
    squared = product(minus_a, minus_a)
    companion = product(b, b)
    quadratic_norm = [x + 35*y for x, y in zip(squared, companion, strict=True)]
    columns = [reduce_septic([0]*j + quadratic_norm) for j in range(7)]
    return determinant(columns)  # Determinant is invariant under transpose.


def main():
    polynomials = json.load(sys.stdin)
    d = data["DEN"]
    checks = 0
    for polynomial, (a, b) in zip(polynomials, data["GENERATORS"], strict=True):
        if len(polynomial) != 15 or polynomial[-1] != 1 or any(type(v) is not int for v in polynomial):
            raise ValueError("Expected a monic degree-14 integer polynomial.")
        for n in range(15):
            value = sum(c*n**i for i, c in enumerate(polynomial))
            if norm_value(a, b, d, n) != d**14 * value:
                raise ValueError("Norm polynomial mismatch.")
            checks += 1
    if checks != 240:
        raise ValueError("Incomplete polynomial comparison.")
    print(checks)


if __name__ == "__main__":
    main()
