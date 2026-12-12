"""Exact mod-25 controls for the 864b1 fourth–cubic–eleventh branch.

The eight generators are checked as S-units by b_class.gp and their
local independence is checked below.
The local computations use two exact polynomial quotient rings of modulus 25.
A simple Newton step computes the unique root lift modulo 25.
A Kummer class of a unit is represented by (u^(5^6-1)-1)/5 mod 5.

The code checks five unramified discs. For the branch j=1728 mod 5, the
fourth-power premise implies that the ramified parameter s lies in 5 Z_5.
Every branch has the mod-25 coordinates of its ramification center there.
The two cubic factors give six centers at each place, in two Frobenius
orbits of size three. The quadratic tangent equation determines the two
possible square-class orbit profiles for the branches. Only degree-six
branch orbits are admissible. There are 18 ordered pairs of centers from
distinct cubic orbits, each contributing four branch pairs.
"""

import argparse
import hashlib
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run this checker with Python assertions enabled.")

from sage.all import GF, QQ, ZZ, Zmod, NumberField, PolynomialRing, matrix, vector
from sage.version import version as sage_version


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    input_bytes = args.input.read_bytes()
    source = json.loads(input_bytes)
    polynomials = source["polynomials"]
    generators = source["generators"]
    j_known = -13824
    rational_discs = (1, 6, 11, 16, 21)
    ramified_center = 1728
    residues = GF(5)
    integral_polynomials = PolynomialRing(ZZ, "X")
    residual_polynomials = PolynomialRing(residues, "X")
    f0, f1, f2, numerator_a, numerator_b, curve, center_poly = [
        integral_polynomials(polynomials[name])
        for name in ("F0", "F1", "F2", "a", "b", "g3", "H6")
    ]

    def fibre(j):
        return f0+j*f1+j*j*f2

    x = integral_polynomials.gen()
    # Coefficients from the published FNS j-map immediately before (7.2).
    assert numerator_a == integral_polynomials([
        -39176677684144739, 108160113602504237, 74593328129816300, 420015065507429,
        -14545268641576841, -1895608370650736, 576036867160006, 82165362766027,
        2536749758583, 19162005343, 21559874, 743,
    ])
    assert numerator_b == (
        x**5+4518*x**4+1304157*x**3+65058492*x*x+271927184*x-707351591
    )*(
        x**5+192189*x**4+3626752*x**3-3406817*x*x-37789861*x-37315543
    )
    possible_j_at_five = set()
    for a in range(5):
        for b in range(5):
            denominator = (4*a**3+27*b*b) % 5
            if denominator:
                affine = sum((y*y-z**3-a*z-b) % 5 == 0 for z in range(5) for y in range(5))
                if 5-affine == 2:
                    possible_j_at_five.add(1728*4*a**3*pow(denominator,-1,5) % 5)
    assert possible_j_at_five == {1, 3}
    cusp_factor = (x - 16)**11
    # Eliminate y from y^2+y=g3(x), B(x)y=j(x-16)^11-A(x).
    assert f0*cusp_factor == -(numerator_a**2 - numerator_b*numerator_a - numerator_b**2*curve)
    assert f1 == 2*numerator_a-numerator_b and f2 == -cusp_factor
    known_fibre = fibre(j_known)
    assert known_fibre == integral_polynomials(source["field_polynomial"])
    assert PolynomialRing(GF(17), "X")(known_fibre).is_irreducible()
    line_field = NumberField(known_fibre, "alpha", check=False)
    alpha = line_field.gen()
    assert alpha != 16 and numerator_b(alpha) != 0
    beta = (j_known*(alpha-16)**11-numerator_a(alpha))/numerator_b(alpha)
    assert beta**2+beta == curve(alpha)
    assert (numerator_a(alpha)+numerator_b(alpha)*beta)/(alpha-16)**11 == j_known
    assert fibre(ramified_center) == center_poly**2
    # These factors of G(X,-13824) modulo 5 order the two coordinate
    # blocks of the separating form in the paper.
    completions = (
        residual_polynomials([4, 1, 2, 2, 1, 1, 1]),
        residual_polynomials([2, 1, 2, 2, 4, 4, 1]),
    )
    assert all(factor.is_irreducible() for factor in completions)
    assert completions[0]*completions[1] == residual_polynomials(known_fibre)
    assert len(generators) == 8

    classes = {j: [] for j in (*rational_discs, ramified_center)}
    orbit_records = {j: [] for j in classes}
    known_class, local_generator_rows, t_columns, tangent = [], [], [], []
    mod25_polynomials = PolynomialRing(Zmod(25), "q")
    for place, irreducible in enumerate(completions):
        field = GF(5**6, "z", modulus=irreducible)
        z = field.gen()
        ring = mod25_polynomials.quotient(mod25_polynomials([int(c) for c in irreducible.list()]), "w")

        def lift(element):
            return ring([int(v) for v in element.polynomial().list()])

        def reduction(element):
            return field([int(v) % 5 for v in element.lift().list()])

        def invert(unit):
            assert reduction(unit) != 0
            return unit**(5*(5**6-1)-1)

        def evaluate(coefficients, at):
            result = ring.zero()
            for item in reversed(coefficients):
                coefficient = QQ(item)
                denominator = int(coefficient.denominator())
                assert denominator % 5 != 0
                result = result*at+int(coefficient.numerator())*pow(denominator, -1, 25)
            return result

        def ev(polynomial, at):
            return evaluate(polynomial.list(), at)

        def hensel(polynomial, residual_root):
            root = lift(residual_root)
            root -= ev(polynomial, root)*invert(ev(polynomial.derivative(), root))
            assert ev(polynomial, root) == 0
            return root

        def digits(coefficients):
            return [int(residues(c)) for c in coefficients]+[0]*(6-len(coefficients))

        def character(unit):
            assert reduction(unit) != 0
            numerators = [int(c) for c in (unit**(5**6-1)-1).lift().list()]
            assert all(c % 5 == 0 for c in numerators)
            return digits([c//5 for c in numerators])

        def point_class(x_coord, j):
            assert reduction(x_coord-16) != 0
            y_coord = (j*(x_coord-16)**11-ev(numerator_a, x_coord))*invert(ev(numerator_b, x_coord))
            assert y_coord*y_coord+y_coord == ev(curve, x_coord) and reduction(2*y_coord+1) != 0
            value = x_coord*y_coord-4*x_coord*x_coord+30*x_coord-4*y_coord-55
            return y_coord, character(value)

        known_root = hensel(known_fibre, z)
        assert reduction(known_root) == z
        y_known, local_known = point_class(known_root, j_known)
        assert y_known == evaluate(beta.list(), known_root)
        known_class += local_known
        slope = -residual_polynomials(f1+2*j_known*f2)(z)/(
            residual_polynomials(known_fibre.derivative())(z)*(2*reduction(y_known)+1))
        assert slope != 0
        # The first coefficient in -t^5 f_T is 4. In these Kummer
        # coordinates, (5^6-1)*4 = 1 mod 5, so the tangent is the slope.
        tangent += digits(slope.polynomial().list())
        local_generator_rows.append([character(evaluate(row, known_root)) for row in generators])
        t_columns.append(character(invert(ring(11))))

        for j in classes:
            polynomial = center_poly if j == ramified_center else fibre(j)
            degree = 3 if j == ramified_center else 6
            factors = list(residual_polynomials(polynomial).factor())
            assert len(factors) == 2 and all(g.degree() == degree and n == 1 for g,n in factors)
            # The first and second factors label the two orbit slots in Lean.
            # The étale slots use the order of the field's two defining factors.
            if j == ramified_center:
                ordered = sorted((g for g, _ in factors), key=lambda g: int(g[0]))
            else:
                assert {g for g, _ in factors} == set(completions)
                ordered = completions
            row, records = [], []
            for factor in ordered:
                roots = factor.change_ring(field).roots(multiplicities=False)
                assert len(roots) == degree
                orbit = []
                for r in roots:
                    if j == ramified_center:
                        discriminant = residual_polynomials(f1+2*j*f2)(r) / (
                            residual_polynomials(center_poly.derivative())(r)**2)
                        assert discriminant != 0 and discriminant**62 == -1 and (2*discriminant)**62 == 1
                    _, local_class = point_class(hensel(polynomial, r), j)
                    orbit.append(local_class)
                row.append(orbit)
                records.append({
                    "factor": list(map(int, factor.list())),
                    "roots": [digits(r.polynomial().list()) for r in roots],
                    "classes": orbit,
                })
            classes[j].append(row)
            orbit_records[j].append(records)
        assert sum(r == local_known for orbit in classes[1][place] for r in orbit) == 1

    global_rows = [a+b for a,b in zip(*local_generator_rows, strict=True)]
    sigma = matrix(residues, global_rows).row_space()
    t1, t2 = t_columns
    theta_rows = [t1+[0]*6, [0]*6+t2]
    theta = matrix(residues, theta_rows).row_space()
    assert sigma.dimension() == 8 and theta.dimension() == 2 and (sigma+theta).dimension() == 9
    assert vector(residues,t1+t2) in sigma and vector(residues,tangent) not in sigma+theta
    tangent_annihilator = [0,1,0,0,1,2,0,3,2,1,1,0]
    annihilator = vector(residues,tangent_annihilator)
    assert all(annihilator*vector(residues,row) == 0 for row in global_rows+theta_rows)
    assert annihilator*vector(residues,tangent) == 2

    disc_results = {}
    for j,(left,right) in classes.items():
        comparisons = [a+b for i in (0,1) for a in left[i] for b in right[1-i]]
        survivors = [candidate for candidate in comparisons if vector(residues,candidate) in sigma]
        assert survivors == ([known_class] if j == 1 else [])
        assert len(comparisons) == (18 if j == ramified_center else 72)
        disc_results[str(j)] = {
            "comparisons": len(comparisons),
            "admissible_pairs": len(comparisons)*(4 if j == ramified_center else 1),
            "survivors": survivors,
        }

    print(json.dumps({
        "sage": sage_version, "input_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "irreducible_reduction_prime": 17,
        "trace_2_j_residues_mod_5": sorted(possible_j_at_five),
        "residue_field_defining_polynomials": [str(g) for g in completions],
        "ramified_w1_frobenius_degrees": [6, 6],
        "ramified_w2_frobenius_degrees": [3, 3, 3, 3],
        "dim_sigma_theta_sum": [8, 2, 9],
        "local_generator_rows": global_rows, "local_torsion_rows": theta_rows,
        "known_point_class": known_class, "tangent": tangent,
        "tangent_annihilator": tangent_annihilator, "tangent_pairing": 2,
        "discs": disc_results,
        "orbit_records": orbit_records,
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
