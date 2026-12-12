"""local_test.py -- direct tests, on actual K_v-points, of the local statements used in Proposition 6.4 (Step 1), and sanity
checks of the class map used in local5.py.

(1) Step 1 test: for local points Q_v over j = j(P0) + tau (region I.a) or j = 1728 - 25 eps (r0 + tau)^2 (region II)
    in the residue disc (branch) of P0,v, compute S_v = Q_v - P0,v by division-free projective addition and check
    v(t(S_v)) = N and t(S_v) = lambda_v tau mod 5^(N+1)  (log S_v - t(S_v) has valuation >= 3N >= N+1).
(2) delta_v is a homomorphism for the f_T normalisation: class(P0,v + T) = class(P0,v) + class(1/11).
(3) Galois equivariance: the classes of the Frobenius conjugates of P0,v are the Frobenius images of its class.
"""
import sys
from fractions import Fraction
import flint
import local5 as L
from local5 import CM, PM, M, D

F_POLYS = None


def Fcoeffs(jval):
    """integer coefficients (mod 5^M, low to high) of F(x, j) for a 5-adic integer j (given mod 5^M)."""
    import re
    cube = flint.fmpz_poly([9789217, 4971236, 1333262, -52820, 1]) ** 3
    lin = flint.fmpz_poly(list(reversed([1486, 43119747, 38323813979, 5072626276355, 164063633585170, 1134855511654843,
                                         -4074814667347831, -29669709666741936, 6839041777752481, 159480622275659333,
                                         199736619430410535, -104748564078368391])))
    quad = flint.fmpz_poly([-16, 1]) ** 11
    c = [0] * 13
    for i, t in enumerate(cube.coeffs()):
        c[i] += int(t)
    for i, t in enumerate(lin.coeffs()):
        c[i] += int(t) * jval
    for i, t in enumerate(quad.coeffs()):
        c[i] -= int(t) * jval * jval
    return [t % PM for t in c]


A_POLY = list(reversed([743, 21559874, 19162005343, 2536749758583, 82165362766027, 576036867160006, -1895608370650736,
                        -14545268641576841, 420015065507429, 74593328129816300, 108160113602504237, -39176677684144739]))
B_POLY = [int(t) for t in (flint.fmpz_poly([-707351591, 271927184, 65058492, 1304157, 4518, 1])
                           * flint.fmpz_poly([-37315543, -37789861, -3406817, 3626752, 192189, 1])).coeffs()]


def div(pl, a, b):
    """a/b in O_v when v(a) >= v(b) (valuation-aware)."""
    va, vb = pl.val(a), pl.val(b)
    if va is None:
        return CM([0])
    assert va >= vb, (va, vb)
    ub = CM([int(t) // 5 ** vb for t in pl.coeffs(b)])
    ua = CM([int(t) // 5 ** vb for t in pl.coeffs(a)])
    return pl.mul(ua, pl.inv_unit(ub))


def point_over(pl, jval, x0):
    """the K_v-point over j nearest to x = x0 (Newton from x0), with y from the j-formula."""
    Fc = Fcoeffs(jval)
    dF = [i * Fc[i] % PM for i in range(1, 13)]
    X = x0
    for _ in range(60):
        fv = pl.eval_int_poly(Fc, X)
        if pl.val(fv) is None:
            break
        X = pl.red(X - div(pl, fv, pl.eval_int_poly(dF, X)))
    assert pl.val(pl.eval_int_poly(Fc, X)) is None or pl.val(pl.eval_int_poly(Fc, X)) >= M - 8
    xm16 = pl.red(X - CM([16]))
    p11 = CM([1])
    for _ in range(11):
        p11 = pl.mul(p11, xm16)
    num = pl.red(CM([jval]) * p11 - pl.eval_int_poly([t % PM for t in A_POLY], X))
    Y = div(pl, num, pl.eval_int_poly([t % PM for t in B_POLY], X))
    chk = pl.red(pl.mul(Y, Y) + Y - (pl.mul(pl.mul(X, X), X) - pl.mul(X, X) - CM([10]) * X - CM([20])))
    assert pl.val(chk) is None or pl.val(chk) >= M - 12, pl.val(chk)
    return X, Y


def t_of_difference(pl, Q, P):
    """t(Q - P) = -X3/Y3 for S = Q + (-P), division-free projective chord formula (a1 = 0, a2 = -1, a3 = 1)."""
    x1, y1 = P[0], pl.red(CM([-1]) - P[1])     # -P
    x2, y2 = Q
    u = pl.red(y2 - y1)
    w = pl.red(x2 - x1)
    w2 = pl.mul(w, w)
    A3 = pl.red(pl.mul(u, u) + pl.mul(pl.red(CM([1]) - x1 - x2), w2))
    D3 = pl.red(pl.mul(u, A3) + pl.mul(pl.red(pl.mul(y1, w) - pl.mul(u, x1)), w2) + pl.mul(w2, w))
    return div(pl, pl.mul(w, A3), D3)


def main():
    ok_all = True
    for lab in ['54a1', '96a1', '864a1', '864b1', '864c1']:
        d = D[lab]
        P = [int(Fraction(c)) for c in d['P']]
        fac = flint.nmod_poly([c % 5 for c in P], 5).factor()[1]
        places = [L.Place([int(c) for c in g.coeffs()]) for g, _ in fac]
        print('\n==', lab)
        for pt in d['pts']:
            j0 = Fraction(pt['j0'])
            j0m = L.fracmod(j0)
            region = 'II' if j0m % 5 == 3 else 'I.a'
            if region == 'II':
                wv = L.fracmod((Fraction(1728) - j0) / 25)
                eps = 1 if pow(wv % 5, 2, 5) == 1 else 2
                r0 = L.sqrt5(wv * pow(eps, -1, PM))
                if r0 % 5 not in (1, 2):
                    r0 = (-r0) % PM
                dsig = (-50 * eps * r0) % PM
                taus = [5, 10, 15, 20, 5 * 7, 25, 50, 125, 5 * 123456789]
            else:
                dsig = 1
                taus = [25, 50, 75, 100, 25 * 7, 125, 625, 25 * 987654321]
            for k, pl in enumerate(places):
                rts = pl.roots_of(P)
                z = pl.Fq.gen()
                rv = [rho for rho, r in rts if r == z][0]
                X0 = pl.eval_frac_poly(pt['xi'], rv)[1]
                Y0 = pl.eval_frac_poly(pt['eta'], rv)[1]
                lam = pl.eval_frac_poly(pt['lamj'], rv)
                lamv = pl.red(lam[1] * CM([dsig]))
                s = lam[0]
                res = []
                for tau in taus:
                    n = L.v5int(tau)
                    N = n if region == 'I.a' else n + 1
                    jv = (j0m + tau) % PM if region == 'I.a' else (1728 - 25 * eps * (r0 + tau) ** 2) % PM
                    Q = point_over(pl, jv, X0)
                    assert pl.val(pl.red(Q[0] - X0)) >= 1
                    tS = t_of_difference(pl, Q, (X0, Y0))
                    vt = pl.val(tS)
                    # lambda_v * tau = 5^-s lamv * tau
                    lt = pl.red(lamv * CM([tau % PM]))
                    lt = CM([int(t) // 5 ** s for t in pl.coeffs(lt)]) if s else lt
                    diff = pl.red(tS - lt)
                    vd = pl.val(diff)
                    good = (vt == N) and (vd is None or vd >= N + 1)
                    res.append((tau if tau < 10 ** 6 else 'big', n, N, vt, vd, good))
                    ok_all &= good
                print('  j0 = %s (%s), place %d (f = %d): [tau, n, N, v(t(S)), v(t(S) - lambda tau), ok]:' % (pt['j0'], region, k + 1, pl.n))
                print('     ', res)
                # (2) homomorphism check with T = (5, 5)
                T = (CM([5]), CM([5]))
                if pl.val(pl.red(X0 - T[0])) == 0:
                    tP = (X0, Y0)
                    # P0 + T by the affine chord formula
                    lamc = div(pl, pl.red(Y0 - T[1]), pl.red(X0 - T[0]))
                    x3 = pl.red(pl.mul(lamc, lamc) + CM([1]) - X0 - T[0])
                    y3 = pl.red(CM([-1]) * pl.mul(lamc, x3) - pl.red(Y0 - pl.mul(lamc, X0)) - CM([1]))
                    c_sum = pl.cls((0, L.fT(pl, x3, y3)))
                    c_p = pl.cls((0, L.fT(pl, X0, Y0)))
                    c_t = pl.cls(pl.eval_frac_poly(['1/11'], rv))
                    hom = [(a + b) % 5 for a, b in zip(c_p[1], c_t[1])] == c_sum[1] and c_sum[0] == 0
                    print('      delta(P0 + T) = delta(P0) + delta(T):', hom)
                    ok_all &= hom
                # (3) Galois equivariance of the classes: conjugate roots rho = z^(5^i) lifted
                c_p = pl.cls((0, L.fT(pl, X0, Y0)))
                cp_fq = pl.Fq(c_p[1])
                eq = True
                zi = z
                for i in range(1, pl.n):
                    zi = zi ** 5
                    rho_i = [rho for rho, r in rts if r == zi][0]
                    Xi = pl.eval_frac_poly(pt['xi'], rho_i)[1]
                    Yi = pl.eval_frac_poly(pt['eta'], rho_i)[1]
                    ci = pl.cls((0, L.fT(pl, Xi, Yi)))
                    eq &= (pl.Fq(ci[1]) == cp_fq ** (5 ** i))
                print('      classes of the Frobenius conjugates = Frobenius images of the class:', eq)
                ok_all &= eq
    print('\nall local tests passed:', ok_all)


if __name__ == '__main__':
    main()
