"""local5.py -- separately written 5-adic computations for Proposition 6.4 (x^2 + y^3 = z^11, p11).

Method (independent of the main programs' PARI code): each completion K_v (unramified over Q_5) is modelled as
O_v = (Z/5^M)[y]/(m(y)) with m the integer lift of the irreducible factor of f_K mod 5 belonging to v; the embeddings
K -> K_v are the Hensel lifts of the roots of f_K mod 5 in F_5[y]/(m) (python-flint).  Classes in K_v^x/K_v^x5 are
computed as  alpha = 5^k u  |->  (k mod 5, (u^(q-1) - 1)/5 mod 5 in F_5^{n_v}),  an isomorphism
K_v^x/K_v^x5 -> Z/5 x k_v since mu_5 is not in K_v and e = 1.
The K_v-points over j(P0) are the images of the K-point P0 under all embeddings K -> K_v (the fibre over j(P0) is
Spec K because G_{j(P0)} is irreducible with a root in K).
"""
import sys
from fractions import Fraction
import flint

exec(open(sys.argv[1] if len(sys.argv) > 1 else 'kdata.py').read())

p = 5
M = 40
PM = p ** M
CM = flint.fmpz_mod_poly_ctx(PM)
C5 = flint.fmpz_mod_poly_ctx(5)
C25 = flint.fmpz_mod_poly_ctx(25)
A_COEF = dict(a1=0, a2=-1, a3=1, a4=-10, a6=-20)


def v5int(n):
    n = int(n)
    if n == 0:
        return 10 ** 9
    k = 0
    while n % 5 == 0:
        n //= 5
        k += 1
    return k


def frac(s):
    return Fraction(s)


class Place:
    """O_v = (Z/5^M)[y]/(m) with m lifting gbar (irreducible mod 5 of degree n)."""

    def __init__(self, gbar_list):
        self.n = len(gbar_list) - 1
        self.m = CM([int(c) for c in gbar_list])
        self.m25 = C25([int(c) for c in gbar_list])
        self.Fq = flint.fq_default_ctx(modulus=C5([int(c) for c in gbar_list]), var='z')
        self.Rq = flint.fq_default_poly_ctx(self.Fq)
        self.q = 5 ** self.n

    def red(self, a):
        return a % self.m

    def mul(self, a, b):
        return (a * b) % self.m

    def from_ints(self, lst):
        return CM([int(c) % PM for c in lst]) % self.m

    def coeffs(self, a):
        c = [int(t) for t in a.coeffs()]
        return c + [0] * (self.n - len(c))

    def val(self, a):
        c = self.coeffs(a)
        return min(v5int(t) for t in c) if any(t % PM for t in c) else None

    def to_fq(self, a):
        return self.Fq([int(t) % 5 for t in self.coeffs(a)])

    def inv_unit(self, u):
        ub = self.to_fq(u)
        if ub.is_zero():
            raise ValueError('not a unit')
        w = self.from_ints(ub.inverse().to_list())
        for _ in range(8):  # Newton: precision doubles each step, 2^8 > M
            w = self.mul(w, CM([2]) - self.mul(u, w))
        return w

    def eval_int_poly(self, coeffs_low_to_high, rho):
        acc = CM([0])
        for c in reversed(coeffs_low_to_high):
            acc = self.mul(acc, rho) + CM([int(c) % PM])
        return self.red(acc)

    def roots_of(self, P):
        """all roots in O_v of the monic integer polynomial P (coefficients low to high), by Hensel from F_q."""
        Pq = self.Rq([int(c) % 5 for c in P])
        rts = Pq.roots()
        dP = [i * int(P[i]) for i in range(1, len(P))]
        out = []
        for r, mult in rts:
            assert mult == 1, 'repeated root mod 5'
            rho = self.from_ints(r.to_list())
            for _ in range(8):
                fv = self.eval_int_poly(P, rho)
                dv = self.eval_int_poly(dP, rho)
                rho = self.red(rho - self.mul(fv, self.inv_unit(dv)))
            assert self.val(self.eval_int_poly(P, rho)) is None, 'root not exact to 5^M'
            out.append((rho, r))
        return out

    def eval_frac_poly(self, lst, rho):
        """alpha = sum lst[i] rho^i (rational coefficients): returns (s, e) with alpha = 5^-s e, e in O_v."""
        fr = [frac(c) for c in lst]
        s = max([v5int(c.denominator) for c in fr if c != 0] + [0])
        ints = []
        for c in fr:
            c5 = c * (5 ** s)
            assert c5.denominator % 5 != 0
            ints.append(c5.numerator * pow(c5.denominator, -1, PM) % PM)
        return (s, self.eval_int_poly(ints, rho))

    def unit_class(self, u):
        """(u^(q-1) - 1)/5 mod 5 as a vector in F_5^n, for a unit u (known mod 25)."""
        u25 = self.m25.__class__  # the class of the residue ring mod 25 (python-flint)
        U = C25([int(t) % 25 for t in self.coeffs(u)])
        P = U.pow_mod(self.q - 1, self.m25)
        c = [int(t) for t in P.coeffs()]
        c = c + [0] * (self.n - len(c))
        c[0] -= 1
        assert all(t % 5 == 0 for t in c), 'u^(q-1) not 1 mod 5'
        return [(t // 5) % 5 for t in c]

    def cls(self, se):
        """class of alpha = 5^-s e in Z/5 x F_5^n."""
        s, e = se
        k = self.val(e)
        if k is None:
            raise ValueError('zero to precision')
        assert k <= M - 3, 'precision too low'
        u = CM([int(t) // (5 ** k) for t in self.coeffs(e)])
        return ((k - s) % 5, self.unit_class(u), k - s)


def fT(Pl, X, Y):
    """f_T(x,y) = x y - 4 x^2 + 30 x - 4 y - 55 at points with 5-integral coordinates (s = 0)."""
    return Pl.red(Pl.mul(X, Y) - CM([4]) * Pl.mul(X, X) + CM([30]) * X - CM([4]) * Y - CM([55]))


def tangent_class(Pl, t0):
    """class of the formal-group point with parameter t0 (v(t0) = 1), computed from the point itself:
    w = t^3 W, W = 1 + a1 t W + a2 t^2 W + a3 t^3 W^2 + a4 t^4 W^2 + a6 t^6 W^3 (fixed point),
    -t^5 f_T(t/w, -1/w) = (1 + 4t - 4t^2 W - 30 t^3 W + 55 t^5 W^2) W^-2."""
    a1, a2, a3, a4, a6 = (A_COEF[k] for k in ('a1', 'a2', 'a3', 'a4', 'a6'))
    t = t0
    t2 = Pl.mul(t, t)
    t3 = Pl.mul(t2, t)
    t4 = Pl.mul(t3, t)
    t5 = Pl.mul(t4, t)
    t6 = Pl.mul(t5, t)
    W = CM([1])
    for _ in range(3 * M):
        W2 = Pl.mul(W, W)
        Wn = Pl.red(CM([1]) + CM([a1]) * Pl.mul(t, W) + CM([a2 % PM]) * Pl.mul(t2, W) + CM([a3]) * Pl.mul(t3, W2)
                    + CM([a4 % PM]) * Pl.mul(t4, W2) + CM([a6 % PM]) * Pl.mul(t6, Pl.mul(W2, W)))
        if Wn == W:
            break
        W = Wn
    num = Pl.red(CM([1]) + CM([4]) * t - CM([4]) * Pl.mul(t2, W) - CM([30]) * Pl.mul(t3, W) + CM([55]) * Pl.mul(t5, Pl.mul(W, W)))
    Wi = Pl.inv_unit(W)
    val = Pl.mul(num, Pl.mul(Wi, Wi))
    return Pl.cls((0, val))


def rank5(rows):
    if not rows:
        return 0
    return flint.nmod_mat(rows, 5).rank()


def sqrt5(a):
    """square root in Z/5^M of a 5-adic unit a (an integer mod 5^M), Hensel."""
    a %= PM
    r0 = [r for r in range(5) if (r * r - a) % 5 == 0]
    assert r0, 'non-square'
    r = r0[0]
    for _ in range(8):
        r = (r - (r * r - a) * pow(2 * r, -1, PM)) % PM
    assert (r * r - a) % PM == 0
    return r


def fracmod(fr):
    fr = Fraction(fr)
    assert fr.denominator % 5 != 0
    return fr.numerator * pow(fr.denominator, -1, PM) % PM


def run(lab):
    d = D[lab]
    P = [int(frac(c)) for c in d['P']]
    Pbar = flint.nmod_poly([c % 5 for c in P], 5)
    fac = Pbar.factor()[1]
    assert all(e == 1 for _, e in fac), 'f_K not squarefree mod 5'
    places = []
    for g, _ in fac:
        places.append(Place([int(c) for c in g.coeffs()]))
    print('\n==', lab, ': places above 5, residue degrees', [pl.n for pl in places])
    # embeddings: for each place, the root rho_v lifting the generator z of F_q (this is the place's own embedding),
    # and all roots of f_K in O_v (all embeddings K -> K_v).
    emb = []
    for pl in places:
        rts = pl.roots_of(P)
        z = pl.Fq.gen()
        own = [rho for rho, r in rts if r == z]
        assert len(own) == 1
        emb.append((own[0], [rho for rho, r in rts]))
    # Sigma: localisation of the S-unit basis of K(S,5)
    Sig = []
    for u in d['sunits']:
        row = []
        for pl, (rv, _) in zip(places, emb):
            vtot = 0
            vec = [0] * pl.n
            for (g, e) in u:
                c = pl.cls(pl.eval_frac_poly(g, rv))
                vtot += e * c[2]
                vec = [(a + e * b) % 5 for a, b in zip(vec, c[1])]
            assert vtot == 0, 'S-unit with non-zero valuation at a place above 5'
            row += vec
        Sig.append(row)
    ntot = sum(pl.n for pl in places)
    rS = rank5(Sig)
    print('  K(S,5): %d generators; rank of their localisation at 5: %d (in dimension %d)' % (len(Sig), rS, ntot))
    # Theta: delta_v(T) = class of 1/11
    Th = []
    off = 0
    dT = []
    for k, (pl, (rv, _)) in enumerate(zip(places, emb)):
        c = pl.cls(pl.eval_frac_poly(['1/11'], rv))
        assert c[0] == 0
        row = [0] * ntot
        row[off:off + pl.n] = c[1]
        dT.append(any(c[1]))
        Th.append(row)
        off += pl.n
    rT = rank5(Th)
    rST = rank5(Sig + Th)
    print('  delta_v(T) != 0 at each place:', dT, '; dim Theta =', rT, '; dim(Sigma+Theta) =', rST,
          '; dim(Sigma meet Theta) =', rS + rT - rST)
    # delta(T) itself lies in Sigma (sanity): T is a K-point, 1/11 is an S-unit
    print('  delta(T)|_5 in Sigma:', rank5(Sig + [[sum(r[i] for r in Th) % 5 for i in range(ntot)]]) == rS)
    res = []
    for pt in d['pts']:
        j0 = Fraction(pt['j0'])
        reg = 'I.a' if (j0 - 3) % 5 != 0 or True else None
        jb = fracmod(j0) % 5
        region = 'II' if jb == 3 else 'I.a'
        if region == 'II':
            w = (Fraction(1728) - j0) / 25
            assert v5int(w.numerator) == 0 and v5int(w.denominator) == 0
            wm = fracmod(w)
            eps = 1 if pow(wm % 5, 2, 5) == 1 else 2   # Legendre symbol mod 5
            r0 = sqrt5(wm * pow(eps, -1, PM))
            if r0 % 5 not in (1, 2):
                r0 = (-r0) % PM
            dsig = (-50 * eps * r0) % PM   # dj/dr at r0
            lab2 = 'II (eps = %d, r0 = %d mod 5)' % (eps, r0 % 5)
        else:
            dsig = 1
            lab2 = 'I.a (j0 = %d mod 25)' % (fracmod(j0) % 25)
        print('  known point over j0 =', pt['j0'], ':', lab2)
        allok = True
        gvec = []
        vl = []
        for k, (pl, (rv, allr)) in enumerate(zip(places, emb)):
            # the added fact: classes of all K_v-points over j0
            def ptcls(rho):
                X = pl.eval_frac_poly(pt['xi'], rho)
                Y = pl.eval_frac_poly(pt['eta'], rho)
                assert X[0] == 0 and Y[0] == 0 or (pl.val(X[1]) >= 5 * X[0] and pl.val(Y[1]) >= 5 * Y[0])
                Xi = CM([int(t) // 5 ** X[0] for t in pl.coeffs(X[1])]) if X[0] else X[1]
                Yi = CM([int(t) // 5 ** Y[0] for t in pl.coeffs(Y[1])]) if Y[0] else Y[1]
                return pl.cls((0, fT(pl, Xi, Yi))), [t % 5 for t in pl.coeffs(Xi)], [t % 5 for t in pl.coeffs(Yi)]
            c0, x0b, y0b = ptcls(rv)
            others = [ptcls(rho) for rho in allr if rho != rv]
            same = [o for o in others if (o[0][0], o[0][1]) == (c0[0], c0[1])]
            xred = [tuple(x0b)] + [tuple(o[1]) for o in others]
            ndisc = len(set(xred))
            print('    place %d (f = %d): %d K_v-points over j0 (%d distinct x mod v); class of P0,v = %s; '
                  'other points with the same class: %d' % (k + 1, pl.n, 1 + len(others), ndisc, (c0[0], c0[1]), len(same)))
            if same:
                allok = False
            # lambda_v = (dx/dsigma)/(2y+1) at P0
            lam = pl.eval_frac_poly(pt['lamj'], rv)
            lam = (lam[0], pl.red(lam[1] * CM([dsig])))
            vlam = pl.val(lam[1]) - lam[0]
            vl.append(vlam)
            # t0 = 5^(1 - v(lambda)) lambda_v
            s, e = lam
            shift = 1 - vlam  # t0 = 5^shift * 5^-s e
            tot = shift - s
            if tot >= 0:
                t0 = pl.red(e * CM([5 ** tot]))
            else:
                t0 = CM([int(t) // 5 ** (-tot) for t in pl.coeffs(e)])
            assert pl.val(t0) == 1
            gc = tangent_class(pl, t0)
            # cross-check: class of the formal point with parameter t0 is t0/5 mod 5 (w = 1 + 4t + ..., q-1 = -1)
            lin = [(int(t) // 5) % 5 for t in pl.coeffs(t0)]
            assert gc[0] == 0 and gc[1] == lin, ('tangent class mismatch', gc, lin)
            gvec += gc[1]
            # 2 eta + 1 and F_x-type data: valuation of 2 eta + 1 at P0,v
            e21 = pl.red(CM([2]) * CM([int(t) for t in pl.coeffs(pl.eval_frac_poly(pt['eta'], rv)[1])]) + CM([1]))
            print('      v(lambda_v) = %d, v(2 eta + 1) = %s, tangent class g_v = %s' % (vlam, pl.val(e21), gc[1]))
            # the j-expansion of the logarithm: valuations of C_k
            vC = []
            for Ck in pt['C']:
                cc = pl.eval_frac_poly(Ck, rv)
                vv = pl.val(cc[1])
                vC.append(None if vv is None else vv - cc[0])
            print('      v(C_k), k = 1..%d: %s' % (len(vC), vC))
            if region == 'I.a':
                bad = [k1 + 1 for k1, vv in enumerate(vC) if k1 >= 1 and vv is not None and vv < 3 - 2 * (k1 + 1)]
                print('      I.a requirement v(C_k) >= 3 - 2k (k >= 2): violated at k =', bad)
            else:
                bad = [k1 + 1 for k1, vv in enumerate(vC) if k1 >= 1 and vv is not None and vv < -3 * k1]
                bad2 = [k1 + 1 for k1, vv in enumerate(vC) if vv is not None and vv < 1 - 2 * (k1 + 1)]
                print('      II requirement v(C_k) >= -3(k-1) (k >= 2): violated at k =', bad,
                      '; branch bound v(C_k) >= 1 - 2k violated at k =', bad2)
            if bad:
                allok = False
        rg = rank5(Sig + Th + [gvec])
        gout = rg > rST
        vuni = len(set(vl)) == 1 and vl[0] == (0 if region == 'I.a' else 1)
        print('    v(lambda_v) =', vl, '(as claimed: %s);' % vuni, 'g outside Sigma + Theta:', gout,
              '; added fact holds at every place:', allok)
        res.append((pt['j0'], region, allok, vuni, gout, rS + rT - rST == 1 and all(dT) and rS == len(Sig)))
    return res


if __name__ == '__main__':
    allres = []
    for lab in ['54a1', '96a1', '864a1', '864b1', '864c1']:
        allres += [(lab,) + r for r in run(lab)]
    print('\nsummary [curve, j0, region, added fact, v(lambda) as claimed, g outside Sigma+Theta, Sigma meet Theta = <delta(T)> & injective]:')
    for r in allres:
        print('  ', r)
    print('all ten known points pass every check:', all(all(r[3:]) for r in allres))
