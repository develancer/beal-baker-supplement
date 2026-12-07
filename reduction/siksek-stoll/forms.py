"""The Edwards forms in Table 1 of Siksek–Stoll, with their §4 covariants."""

from functools import cache
from math import comb
from pathlib import Path

from sage.all import PolynomialRing, QQ


if not __debug__:
    raise RuntimeError("Run this reproduction with Python assertions enabled.")

VECTORS = Path(__file__).with_name("edwards-vectors.txt").read_text().splitlines()
assert len(VECTORS) == 27

R = PolynomialRing(QQ, ("u", "v"))
u, v = R.gens()


@cache
def triple(index):
    assert 1 <= index <= 49
    if index > 27:
        shift = 27 if index <= 29 else 25 if index <= 41 else 23
        f, g, h = triple(index - shift)
        return -f, g, h
    coeffs = list(map(QQ, VECTORS[index - 1].split(",")))
    assert len(coeffs) == 13
    h = sum(comb(12, j) * coefficient * u**j * v**(12 - j)
            for j, coefficient in enumerate(coeffs))
    g = (h.derivative(u, 2) * h.derivative(v, 2) - h.derivative(u, v)**2) / 132**2
    f = (h.derivative(u) * g.derivative(v) - h.derivative(v) * g.derivative(u)) / 240
    assert all(c.denominator() == 1 for form in (f, g, h) for c in form.coefficients())
    assert f**2 + g**3 + h**5 == 0
    return f, g, h


_NEGATIVE = {i: i + 27 for i in (1, 2)} | {i: i + 25 for i in range(5, 17)} | {
    i: i + 23 for i in range(19, 27)}
APPLICATION_ORDER = tuple(index for i in range(1, 28)
                          for index in ((i, _NEGATIVE[i]) if i in _NEGATIVE else (i,)))
assert sorted(APPLICATION_ORDER) == list(range(1, 50))


def application_triple(index):
    assert 1 <= index <= 49
    return triple(APPLICATION_ORDER[index - 1])


if __name__ == "__main__":
    for i in range(1, 50):
        f, g, h = triple(i)
        assert [f.degree(), g.degree(), h.degree()] == [30, 20, 12]
    print("All 49 exact covariant identities and integral coefficients verified.")
