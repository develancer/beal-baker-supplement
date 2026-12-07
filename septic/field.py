"""Construct the exceptional field, check the generators and solve the norm and valuation equations.

Run through SageMath's Python with assertions enabled.
"""

import json
from sage.all import GF, QQ, ZZ, Matrix, NumberField, PolynomialRing, block_matrix, companion_matrix, identity_matrix, proof, vector

from independence import select_rows
from verify import DEN, GENERATORS, H

def polynomial(variable):
    return variable**7 - 2*variable**6 + 6*variable**5 + 50*variable**4 + 35*variable**3 + 35*variable + 35


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so assertion checks execute.")

    proof.all(True)
    base_ring = PolynomialRing(QQ, "t")
    h = polynomial(base_ring.gen())
    assert tuple(h.list()) == H
    h_companion = companion_matrix(h)
    identity = identity_matrix(QQ, 7)
    field_polynomial = block_matrix([[h_companion, -35*identity], [identity, h_companion]]).charpoly("z")
    assert h.is_irreducible() and field_polynomial.degree() == 14 and field_polynomial.is_irreducible()
    field = NumberField(field_polynomial, "z")
    z = field.gen()
    y = PolynomialRing(field, "y").gen()
    embedding = polynomial(y).gcd((z - y)**2 + 35)
    assert embedding.degree() == 1
    t, w = -embedding[0], z + embedding[0]
    assert polynomial(t) == 0 and w**2 == -35 and t + w == z
    assert field.signature() == (0, 7)
    assert field.discriminant() == -1282754518587235107421875
    a_plus, a_minus = (35 + w) / 2, (35 - w) / 2
    assert a_plus * a_minus == 315

    septic_field = NumberField(h, "t")
    # Putz's model and the model used for the descent are isomorphic.
    # A root of the Putz polynomial in the irreducible septic field suffices.
    r = septic_field.gen()
    putz_root = (-9248-10879*r+29240*r**2+3882*r**3-2693*r**4+890*r**5-57*r**6)/7229
    putz_model = base_ring.gen()**7 - 483*base_ring.gen()**2 + 3955*base_ring.gen() - 3945
    assert putz_model.is_irreducible() and putz_model(putz_root) == 0
    expected = {2: [(1, 1), (1, 2), (1, 4)], 3: [(1, 1), (3, 2)], 5: [(2, 1), (5, 1)], 7: [(3, 1), (4, 1)]}
    for p, pairs in expected.items():
        assert sorted((q.ramification_index(), q.residue_class_degree())
                      for q in septic_field.primes_above(p)) == pairs

    # These are labels (3.10). The tests at 5 and 7 distinguish conjugate primes
    # at a higher ideal power than the residue field itself.
    labels = [(3, 1, 1, w-1, 1), (3, 1, 1, w+1, 1),
              (3, 3, 2, a_minus, 1), (3, 3, 2, a_plus, 1),
              (5, 2, 1, w+t-1, 2), (5, 10, 1, t, 1), (5, 2, 1, w-t+1, 2),
              (7, 4, 1, w-t**2, 3), (7, 4, 1, w+t**2, 3), (7, 6, 1, t-3, 1)]
    by_prime = {p: field.primes_above(p) for p in (3, 5, 7)}

    def valuation(q, v):
        return int(field.ideal(v).valuation(q))

    places = []
    for p, e, f, test, level in labels:
        candidates = [q for q in by_prime[p]
                      if (q.ramification_index(), q.residue_class_degree()) == (e, f)
                      and valuation(q, test) >= level]
        assert len(candidates) == 1
        places.extend(candidates)
    assert len(set(places)) == 10 and set(places) == {q for rows in by_prime.values() for q in rows}

    a_plus_vals = [valuation(q, a_plus) for q in places]
    assert a_plus_vals == [2, 0, 0, 6, 1, 5, 1, 2, 2, 3]
    swaps = [1, 0, 3, 2, 6, 5, 4, 8, 7, 9]
    assert [valuation(q, a_minus) for q in places] == [a_plus_vals[i] for i in swaps]
    generators = [(base_ring(a)(t) + w*base_ring(b)(t)) / DEN for a, b in GENERATORS]
    polys = [g.charpoly() for g in generators]
    assert all(f.degree() == 14 and f.is_monic() and all(c in ZZ for c in f) for f in polys)
    norms = [int(f[0]) for f in polys]
    assert norms == [9]*4 + [15]*3 + [21]*3 + [1]*6
    vals = [[valuation(q, g) for g in generators] for q in places]
    v0 = [0,1,0,3,1,0,1,0,0,0]

    rows = select_rows()
    original, conjugate, rational = [], [], []
    for row in rows:
        p = row["p"]
        residue = GF(p)
        root, w0, zeta = (residue(row[key]) for key in ("t","w","zeta"))
        ring = PolynomialRing(residue, "s")
        h_res = ring(h.list())
        assert h_res(root) == 0 and h_res.derivative()(root) != 0 and w0**2 == -35 and w0 != 0
        assert zeta.multiplicative_order() == 5 and residue(DEN) != 0
        logs = {zeta**i:i for i in range(5)}
        def char(u):
            assert u != 0
            return logs[u**((p-1)//5)]
        pairs = [(ring(a)(root), ring(b)(root)) for a,b in GENERATORS]
        original.append([char((a+w0*b)/residue(DEN)) for a,b in pairs])
        conjugate.append([char((a-w0*b)/residue(DEN)) for a,b in pairs])
        rational.append(char(residue(15)))
        assert original[-1] == row["values"]
    five = GF(5)
    matrix = Matrix(five, original)
    assert Matrix(ZZ,original).det() == -6022748288 and matrix.det() == 2
    equations = (matrix + Matrix(five,conjugate)).stack(Matrix(five, vals))
    target = vector(five, rational + v0)
    constant = vector(five, [1,1,0,3,1,0,1,0,0,0,0,0,4,0,0,1])
    unit = identity_matrix(five,16)
    directions = Matrix(five,[unit[10], unit[11]-unit[12], unit[13]-unit[14]]).transpose()
    assert equations.rank() == 13 and equations*constant == target
    assert directions.rank() == 3 and (equations*directions).is_zero()
    result = {
        "field_degree":int(field.degree()), "discriminant":int(field.discriminant()),
        "septic_places":expected, "a_plus_valuations":a_plus_vals, "v0_mod5":v0,
        "places_ef":[list(row[:3]) for row in labels], "integral_norms":norms,
        "integral_charpolys":[list(map(int, f)) for f in polys],
        "generator_valuations":vals, "minor_integer":int(Matrix(ZZ,original).det()),
        "rows_mod5":[list(map(int, row)) for row in equations], "target_mod5":list(map(int, target)),
        "rank":int(equations.rank()), "affine_dimension":int(directions.rank()),
        "affine_size":125,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
