"""Recover both degree-12 presentations from FNS (7.4), labels, and modular-polynomial roots."""
import json
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Run this checker with Python assertions enabled.")

from sage.all import EllipticCurve, QQ, PolynomialRing, matrix, pari

R = PolynomialRing(QQ, "x")
x = R.gen()


HERE=Path(__file__).resolve().parent
MODELS={'54a1': [1, -1, 0, 12, 8], '96a1': [0, 1, 0, -2, 0], '864a1': [0, 0, 0, -3, 6], '864b1': [0, 0, 0, -24, 48], '864c1': [0, 0, 0, 24, -16]}


def main():
    F0 = x ** 4 - 52820*x**3 + 1333262*x**2 + 4971236*x + 9789217
    F1 = R([-104748564078368391, 199736619430410535, 159480622275659333,
            6839041777752481, -29669709666741936, -4074814667347831, 1134855511654843,
            164063633585170, 5072626276355, 38323813979, 43119747, 1486])
    raw = {}
    for l in (HERE / "jaswal/output/fields11_data.gp").read_text().splitlines():
        name, body = l.removesuffix(";").split(" = ")
        assert re.fullmatch("[GK][0-9]+[a-z][0-9]+", name) and re.fullmatch(r"[x0-9 *+^\-]+", body)
        raw[name] = R(body)
    for row in (HERE / "classgroups/source/coeffs.txt").read_text().splitlines():
        e, c = row.split(" ", 1)
        F = R(json.loads(c))
        E = EllipticCurve(MODELS[e])
        J = E.j_invariant()
        G = F0**3 + F1*J - (x - 16)**11 * J**2
        assert G * raw["G"+e].leading_coefficient() == raw["G"+e]
        assert raw["K"+e] == F and G.is_irreducible() and G.degree() == 12
        root = R(pari.nfisincl(pari(G), pari(F), 1))
        assert G(root) % F == 0
        # The specialisation of the classical modular polynomial gives a second
        # coordinate on the cyclic-subgroup fibre, computed independently in classes.gp.
        phi = R(pari.polmodular(11).subst("y", pari(J)))
        assert phi.is_irreducible() and phi.degree() == 12
        phi_root = R(pari.nfisincl(pari(phi), pari(F), 1))
        assert phi(phi_root) % F == 0
        nf=pari.nfinit(pari(F))
        assert list(nf.nf_get_sign()) == [2,5]
        claimed_basis=[]
        for row in (HERE/"classgroups/source/zk.txt").read_text().splitlines():
            label,den,nums=row.split(" ",2)
            if label==e:
                b=R(json.loads(nums))/int(den)
                claimed_basis.append([QQ(k) for k in nf.nfalgtobasis(pari(b))])
        integral_matrix=matrix(QQ,claimed_basis)
        assert integral_matrix.nrows()==integral_matrix.ncols()==12
        assert all(z.denominator()==1 for z in integral_matrix.list())
        assert abs(integral_matrix.det())==1
        v5=sorted((int(P.pr_get_e()),int(P.pr_get_f())) for P in nf.idealprimedec(5))
        v11=sorted((int(P.pr_get_e()),int(P.pr_get_f())) for P in nf.idealprimedec(11))
        assert v5 == {"54a1":[(1,1),(1,11)],"864a1":[(1,1),(1,1),(1,5),(1,5)]}.get(e,[(1,6),(1,6)])
        assert v11 == ([(1,1),(1,1),(10,1)] if e=="54a1" else [(1,1),(11,1)])
        print(json.dumps({"field": e, "curve_a_invariants": [int(a) for a in E.a_invariants()],
                          "conductor": int(E.conductor()), "j": str(J), "trace_of_E_at_5": int(E.ap(5)),
                          "literal_fibre_root_in_reduced_power_basis": [str(q) for q in root.list()]},
                         sort_keys=True))


if __name__ == "__main__":
    main()
