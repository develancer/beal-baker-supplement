"""sieve.py -- separately written implementation of the Selmer sieve of Proposition 6.3 (python-flint), independent of the main program.

sigma = the element of K(S,5) whose localisation at 5 is the class vector of the extra tuple (unique: localisation
injective), written on the separately written S-unit generators.  At a prime l (not 2,3,5,11; l not dividing disc(fpol))
and each place w | l (factor h_w of fpol mod l, residue field k_w = GF(l^f) with a fixed root of h_w):
   symbol_w(z) = z^((N(w)-1)/5) in mu_5(k_w)            (only places with 5 | N(w) - 1 carry information)
For jbar in F_l: the fibre of j over jbar in A~(k_w) = {(x, y): G_jbar(x) = 0, y^2 + y = g3(x), a(x) + b(x) y =
jbar (x-16)^11} with the point 2T~ = (16,-61) when G_jbar(16) = 0 and the cusp (16,60) excluded; the class of a point
is symbol_w(f_T(P)), or symbol_w(1/11) at T~ = (5,5).  jbar is allowed iff every informative place w has a fibre
point with the class of sigma; if G_jbar mod l is squarefree the point must have x of degree exactly f_w and distinct
places must use distinct irreducible factors (system of distinct representatives).  jbar = oo is allowed iff
a_l(E) = +-(l+1) mod 11 (a_l(E) by point counting here).
Method B (cross-check, l = 1 mod 5 only, squarefree jbar): per irreducible factor g of G_jbar, the symbol of f_T at a
root of g computed in F_l[x]/(g) (Galois-invariant since mu_5 is in F_l), then bipartite matching.
"""
import sys, itertools, time
from fractions import Fraction
from flint import nmod_poly, fq_default_ctx, fq_default_poly_ctx, fmpz_mod_poly_ctx
sys.path.insert(0, 'second-compute')
from disctest import Twist, Gj, AX, BX, G3, F0, F1, F2, region_of
from loclib import parse_vec

WEQ = {'54a1': [1, -1, 0, 12, 8], '96a1': [0, 1, 0, -2, 0], '864a1': [0, 0, 0, -3, 6], '864b1': [0, 0, 0, -24, 48], '864c1': [0, 0, 0, 24, -16]}


def ap(ainv, l):
    a1, a2, a3, a4, a6 = ainv
    cnt = 1
    for X in range(l):
        rhs = (X ** 3 + a2 * X * X + a4 * X + a6) % l
        lin = (a1 * X + a3) % l
        # y^2 + lin*y - rhs = 0: discriminant lin^2 + 4 rhs
        d = (lin * lin + 4 * rhs) % l
        if d == 0:
            cnt += 1
        elif pow(d, (l - 1) // 2, l) == 1:
            cnt += 2
    return l + 1 - cnt


def modl(c, l):
    c = Fraction(c)
    assert c.denominator % l != 0
    return (c.numerator * pow(c.denominator, -1, l)) % l


class SievePrime:
    def __init__(self, T, l):
        self.T, self.l = T, l
        fb = nmod_poly([c % l for c in T.fpol], l)
        assert fb.degree() == 12
        fac = fb.factor()[1]
        assert all(e == 1 for (_, e) in fac), "l divides disc(fpol)"
        self.places = []
        for (h, e) in fac:
            f = h.degree()
            k = fq_default_ctx(l, f, 'w')
            kP = fq_default_poly_ctx(k)
            rts = kP([k(int(c)) for c in h.coeffs()]).roots()
            assert len(rts) == f
            th = rts[0][0]
            N = l ** f
            gvals = [self.evalK(k, gv, th) for gv in T.g['gens']]
            self.places.append({'f': f, 'k': k, 'kP': kP, 'th': th, 'N': N, 'gv': gvals, 'h': h})

    def evalK(self, k, cvec, th):
        r = k(0)
        for c in reversed(cvec):
            r = r * th + k(modl(c, self.l))
        return r

    def sym(self, pl, z):
        assert not z.is_zero()
        return z ** ((pl['N'] - 1) // 5)

    def sigma_sym(self, pl, a):
        z = pl['k'](1)
        for gi, ai in zip(pl['gv'], a):
            z = z * gi ** (ai % 5)
        return self.sym(pl, z)

    def informative(self, pl):
        return (pl['N'] - 1) % 5 == 0

    def fibre(self, pl, jb):
        """fibre points over jbar in A~(k_w): list of (x, y, sym, xdeg)"""
        k, kP, l = pl['k'], pl['kP'], self.l
        G = [modl(c, l) for c in Gj(jb)]
        Gp = kP([k(c) for c in G])
        out = []
        for (xr, m) in Gp.roots():
            pts = []
            if xr == k(16):
                pts = [(xr, k(-61))]
            else:
                g3v = xr ** 3 - xr ** 2 - 10 * xr - 20
                ys = kP([-g3v, k(1), k(1)]).roots()
                D = (xr - 16) ** 11
                av = self.evalK(k, AX, xr)
                bv = self.evalK(k, BX, xr)
                for (yr, _) in ys:
                    if (av + bv * yr - k(jb) * D).is_zero():
                        pts.append((xr, yr))
            for (X, Y) in pts:
                if X == k(16) and Y == k(60):
                    continue
                if X == k(5) and Y == k(5):
                    s = self.sym(pl, k(1) / k(11))
                else:
                    fv = X * Y - 4 * X * X + 30 * X - 4 * Y - 55
                    assert not fv.is_zero(), "f_T vanishes off T~"
                    s = self.sym(pl, fv)
                # degree of x over F_l
                d = 1
                while X ** (l ** d) != X:
                    d += 1
                out.append((X, Y, s, d))
        return out

    def allowed(self, a, E, verbose=False):
        l = self.l
        res = []
        al = ap(WEQ[E], l)
        if (al - (l + 1)) % 11 == 0 or (al + (l + 1)) % 11 == 0:
            res.append('oo')
        info = [pl for pl in self.places if self.informative(pl)]
        ssym = [self.sigma_sym(pl, a) for pl in info]
        for jb in range(l):
            Gb = nmod_poly([modl(c, l) for c in Gj(jb)], l)
            sqf = Gb.gcd(Gb.derivative()).degree() == 0
            facs = [h for (h, e) in Gb.factor()[1]] if sqf else None
            opts = []
            ok = True
            for pl, ss in zip(info, ssym):
                good = set()
                for (X, Y, s, d) in self.fibre(pl, jb):
                    if s != ss:
                        continue
                    if sqf:
                        if d != pl['f']:
                            continue
                        idx = [i for i, h in enumerate(facs) if self.evalK(pl['k'], [int(c) for c in h.coeffs()], X).is_zero()]
                        assert len(idx) == 1
                        good.add(idx[0])
                    else:
                        good.add(-1)
                if not good:
                    ok = False
                    break
                opts.append(good)
            if ok and sqf:
                ok = sdr(opts)
            if ok:
                res.append(jb)
        return res

    def allowed_B(self, a, E):
        """method B: factor-based symbols (l = 1 mod 5); returns the allowed jbar among squarefree ones, and the
        list of non-squarefree jbar (not decided by method B)"""
        l = self.l
        assert (l - 1) % 5 == 0
        info = [pl for pl in self.places if self.informative(pl)]
        ssym = [int(self.sigma_sym(pl, a).to_list()[0]) if self.sigma_sym(pl, a).to_list() else 0 for pl in info]
        res, nonsq = [], []
        for jb in range(l):
            Gb = nmod_poly([modl(c, l) for c in Gj(jb)], l)
            if Gb.gcd(Gb.derivative()).degree() != 0:
                nonsq.append(jb)
                continue
            fsyms = []
            for (g, e) in Gb.factor()[1]:
                d = g.degree()
                kg = fq_default_ctx(modulus=fmpz_mod_poly_ctx(l)([int(c) for c in g.coeffs()]), var='u')
                X = kg.gen() if d > 1 else kg(-int(g.coeffs()[0]))
                if d == 1 and X == kg(16):
                    fv = kg(-1331)  # 2T~ = (16,-61): f_T = -1331
                else:
                    D = (X - 16) ** 11
                    av = sum((kg(modl(c, l)) * X ** i for i, c in enumerate(AX)), kg(0))
                    bv = sum((kg(modl(c, l)) * X ** i for i, c in enumerate(BX)), kg(0))
                    assert not bv.is_zero()
                    Y = (kg(jb) * D - av) / bv
                    assert (Y * Y + Y - (X ** 3 - X ** 2 - 10 * X - 20)).is_zero()
                    if d == 1 and X == kg(5) and Y == kg(5):
                        fv = kg(1) / kg(11)
                    else:
                        fv = X * Y - 4 * X * X + 30 * X - 4 * Y - 55
                s = fv ** ((l ** d - 1) // 5)
                sl = s.to_list()
                sv = int(sl[0]) if sl else 0
                assert all(int(c) == 0 for c in sl[1:])
                fsyms.append((d, sv))
            opts = []
            for pl, ss in zip(info, ssym):
                opts.append(set(i for i, (d, sv) in enumerate(fsyms) if d == pl['f'] and sv == ss))
            if all(opts) and sdr(opts):
                res.append(jb)
        return res, nonsq


def sdr(opts):
    def rec(k, used):
        if k == len(opts):
            return True
        for i in opts[k]:
            if i == -1 or i not in used:
                if rec(k + 1, used | ({i} if i != -1 else set())):
                    return True
        return False
    return rec(0, frozenset())


def extra_sigma(T, lab):
    """the class vector of the extra surviving tuple (the survivor matching no known point) and its sigma"""
    JS = {'864a1': [(14, 'Ia')], '96a1': [(11, 'Ia')]}
    kps = T.known_points()
    out = []
    for (j1, reg) in JS[lab]:
        res = T.disc_test(j1, reg)
        for (choice, ps, vec) in res['hits']:
            match = [kp for kp in kps if region_of(kp['j']) == ('Ia', j1 % 25) and all(
                ps[k]['rx'] == kp['data'][k]['rx'] and ps[k]['ry'] == kp['data'][k]['ry'] for k in range(len(ps)))]
            if not match:
                out.append((j1, vec, T.solve(vec)))
    return out, kps


if __name__ == '__main__':
    args = sys.argv[1:]
    lab = args[0]
    lmax = int(args[1]) if len(args) > 1 else 0
    keyls = {'864a1': [31, 71], '96a1': [191, 311]}[lab]
    T = Twist(lab)
    ex, kps = extra_sigma(T, lab)
    assert len(ex) == 1
    j1, vec, a = ex[0]
    print(f"== {lab}: extra tuple in disc j = {j1} mod 25, class vector {vec}; sigma = exponent vector {a} on the generators of this second computation")
    ctrls = []
    for kp in kps:
        a0 = T.solve(kp['vec'])
        ctrls.append((kp, a0))
        print(f"   control: known point over j = {kp['j']}: exponent vector {a0}")
    ls = keyls + [l for l in range(7, lmax + 1) if all(l % p for p in range(2, int(l ** 0.5) + 1)) and l not in (11,) and l not in keyls]
    for l in ls:
        if l in (2, 3, 5, 11):
            continue
        try:
            SP = SievePrime(T, l)
        except AssertionError:
            print(f"l = {l}: skipped (l | disc(fpol))")
            continue
        info = [pl['f'] for pl in SP.places if SP.informative(pl)]
        if not info:
            continue
        t0 = time.time()
        al = SP.allowed(a, lab)
        line = f"l = {l} (informative places, degrees {info}; all places {[pl['f'] for pl in SP.places]}): allowed for sigma: {len(al)} {al if len(al) <= 8 else ''}"
        if (l - 1) % 5 == 0:
            alB, nonsq = SP.allowed_B(a, lab)
            alA_sq = [j for j in al if j != 'oo' and j not in nonsq]
            line += f" | method B agrees on squarefree jbar: {alB == alA_sq} (non-squarefree jbar: {nonsq})"
        # controls
        for (kp, a0) in ctrls:
            j0 = kp['j']
            if j0.denominator % l == 0:
                line += f"; ctrl {j0}: j = oo mod l"
                continue
            jr = (j0.numerator * pow(j0.denominator, -1, l)) % l
            al0 = SP.allowed(a0, lab)
            # direct check: the symbol of f_T(P0) (global element) equals that of sigma_0 at each informative place
            agree = True
            fvec = [kk for kk in T.g['known'] if kk['j'] == j0][0]['pts'][0]['f']
            for pl in SP.places:
                if not SP.informative(pl):
                    continue
                if any(Fraction(c).denominator % l == 0 for c in fvec):
                    agree = 'n/a'
                    break
                fP = SP.evalK(pl['k'], fvec, pl['th'])
                if fP.is_zero():
                    agree = 'n/a'
                    break
                if SP.sym(pl, fP) != SP.sigma_sym(pl, a0):
                    agree = False
            line += f"; ctrl {j0}: j mod l = {jr} allowed: {jr in al0}, symbols of f_T(P0) = sigma_0: {agree}"
        print(line + f" ({time.time() - t0:.1f} s)", flush=True)
