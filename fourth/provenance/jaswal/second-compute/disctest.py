"""disctest.py -- separately written implementation of the 5-adic disc test (Proposition 6.2), independent of the main program's code.

For each twist E: K = K_E (separately written defining polynomial, global_<E>.txt), places v | 5 from fpol mod 5, embeddings
theta -> theta_v in the standard unramified model R_n.  K(S,5) = span of the separately written S-unit generators (saturated
at 5, checked in global.gp).  For each disc representative j1 the roots of G_{j1} = F(x, j1) in each K_v are found:
  region I.a (G mod 5 squarefree): residue roots + Newton, Hensel-certified;
  region II (j1 = 1728 - 25 eps r^2): exact roots rho of H6 in K_v, then the two roots near rho from
      rho +- sqrt(s M(rho))/H6'(rho) (s = 1728 - j1, M = F1 + 2 * 1728 * F2), Newton, Hensel-certified;
      completeness: every root of G_{j1} lies in the residue disc of a root of H6 (G = H6^2 mod 25), which holds
      exactly two roots, both in K_v iff eps*M(rho) is a square in the residue field.
Admissible tuple: one root per place, of Q_5-degree n_v (Frobenius orbit of size n_v), distinct places in distinct
Frobenius orbits (= distinct Q_5-factors).  Class of a point: f_T(x, y) -> (valuation mod 5, unit class in F_5^n).
Membership: the concatenated vector lies in the F_5-span of the generators' classes (valuation 0 required).
Also: the known K-points (positive control) and the matching of surviving tuples with them.
"""
import sys, itertools, json, time
from fractions import Fraction
from flint import nmod_poly, nmod_mat
sys.path.insert(0, 'second-compute')
from loclib import Local, parse_vec, polderiv, v5int

N = 40


def read_polys():
    d = {}
    for line in open('second-compute/polys.txt'):
        k, v = line.split(' ', 1)
        d[k] = [int(c) for c in parse_vec(v)]
    return d


PL = read_polys()
F0, F1, F2, AX, BX, G3, H6 = PL['F0'], PL['F1'], PL['F2'], PL['a'], PL['b'], PL['g3'], PL['H6']


def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pscale(p, c):
    return [c * x for x in p]


def Gj(j):
    j = Fraction(j)
    return padd(padd(F0, pscale(F1, j)), pscale(F2, j * j))


def read_global(lab):
    d = {'gens': [], 'known': []}
    cur = None
    for line in open(f'second-compute/global_{lab}.txt'):
        k, v = line.rstrip('\n').split(' ', 1)
        if k == 'fpol':
            d['fpol'] = [int(c) for c in parse_vec(v)]
        elif k == 'gen':
            d['gens'].append(parse_vec(v))
        elif k == 'known':
            j0, cnt = v.split()
            cur = {'j': Fraction(j0), 'count': int(cnt), 'pts': []}
            d['known'].append(cur)
        elif k == 'kx':
            cur['pts'].append({'x': parse_vec(v)})
        elif k == 'ky':
            cur['pts'][-1]['y'] = parse_vec(v)
        elif k == 'kf':
            cur['pts'][-1]['f'] = parse_vec(v)
    return d


def fT(L, X, Y):
    # f_T = X*Y - 4 X^2 + 30 X - 4 Y - 55
    return L.mul(X, Y) - L.mul(L.const(4), L.mul(X, X)) + L.mul(L.const(30), X) - L.mul(L.const(4), Y) - L.const(55)


def rank5(rows):
    if not rows:
        return 0
    m = nmod_mat(len(rows), len(rows[0]), [x % 5 for r in rows for x in r], 5)
    return m.rank()


class Twist:
    def __init__(self, lab):
        self.lab = lab
        g = read_global(lab)
        self.g = g
        fpol = g['fpol']
        self.fpol = fpol
        fb = nmod_poly([c % 5 for c in fpol], 5)
        fac = fb.factor()[1]
        assert all(e == 1 for (_, e) in fac)
        self.places = []  # list of dicts: n, L, theta
        self.Ls = {}
        for (h, e) in sorted(fac, key=lambda t: t[0].degree()):
            n = h.degree()
            if n not in self.Ls:
                self.Ls[n] = Local(n, N)
            L = self.Ls[n]
            # a root of h in F_q
            hr = L.FqP([L.Fq(int(c)) for c in h.coeffs()]).roots()
            assert len(hr) == n
            th0 = L.lift_res(hr[0][0])
            th = L.newton(fpol, polderiv(fpol), th0)
            assert L.val(L.eval_poly(fpol, th)) >= N
            self.places.append({'n': n, 'L': L, 'theta': th})
        # Selmer matrix: columns = generators, rows = unit-class coordinates at the places
        self.cols = []
        for gv in g['gens']:
            col = []
            for pl in self.places:
                L, th = pl['L'], pl['theta']
                a = L.eval_rpoly(gv, th)
                k, cl = L.elt_class(a)
                assert k == 0, "generator not a unit at 5"
                col += cl
            self.cols.append(col)
        self.r = len(self.cols)
        self.rows_T = [list(r) for r in zip(*self.cols)]  # 12 x r
        self.rk = rank5([list(c) for c in self.cols])

    def in_image(self, vec):
        return rank5([list(c) for c in self.cols] + [vec]) == self.rk

    def solve(self, vec):
        """exponent vector a (mod 5) with sum a_i col_i = vec (unique if rank r)"""
        r = self.r
        best = None
        # brute-force-free: Gaussian elimination via nmod_mat solve on the 12 x r system
        A = nmod_mat(len(vec), r, [self.cols[j][i] % 5 for i in range(len(vec)) for j in range(r)], 5)
        # least-squares-free: pick r independent rows
        rows = []
        idx = []
        for i in range(len(vec)):
            trial = rows + [[self.cols[j][i] % 5 for j in range(r)]]
            if rank5(trial) > len(rows):
                rows = trial
                idx.append(i)
            if len(rows) == r:
                break
        Asq = nmod_mat(r, r, [x for rr in rows for x in rr], 5)
        b = nmod_mat(r, 1, [vec[i] % 5 for i in idx], 5)
        sol = Asq.solve(b)
        a = [int(sol[i, 0]) for i in range(r)]
        # check all rows
        for i in range(len(vec)):
            assert sum(self.cols[j][i] * a[j] for j in range(r)) % 5 == vec[i] % 5
        return a

    # --- points over j at a place
    def ypoint(self, L, xi, j):
        """the y with (xi, y) on A and a(xi) + b(xi) y = j (xi - 16)^11; via the quadratic y^2 + y = g3(xi)"""
        g3v = L.eval_poly(G3, xi)
        # residue roots of Y^2 + Y - g3
        rts = L.FqP([-L.res(g3v), L.Fq(1), L.Fq(1)]).roots()
        cands = []
        for (r0, m) in rts:
            if m != 1:
                raise RuntimeError("2y+1 = 0 mod 5 at a fibre point")
            # Newton on Y^2 + Y - g3v
            y = L.lift_res(r0)
            for _ in range(12):
                fy = L.mul(y, y) + y - g3v
                dy = L.mul(L.const(2), y) + L.const(1)
                y = y - L.mul(fy, L.inv_unit(dy))
            assert L.val(L.mul(y, y) + y - g3v) >= N
            cands.append(y)
        D = L.powr(xi - L.const(16), 11)
        ax, bx = L.eval_poly(AX, xi), L.eval_poly(BX, xi)
        jj = L.const(j)
        resid = [L.val(ax + L.mul(bx, y) - L.mul(jj, D)) for y in cands]
        good = [y for y, rv in zip(cands, resid) if rv >= N - 5]
        assert len(good) == 1, f"y selection ambiguous {resid}"
        return good[0], resid

    def roots_Ia(self, L, G):
        dG = polderiv(G)
        rr = L.res_roots([int(c) for c in G] if all(Fraction(c).denominator == 1 for c in G) else [L.rat(c) % 5 for c in G])
        out = []
        for (r0, m) in rr:
            assert m == 1, "multiple residue root in region I.a"
            xi = L.newton(G, dG, L.lift_res(r0))
            ok, a, b = L.hensel_ok(G, dG, xi)
            assert ok and b == 0, (a, b)
            out.append(xi)
        return out

    def roots_II(self, L, G, j1, eps, r):
        """roots of G_{j1} in R near the roots of H6; s = 1728 - j1 = 25 eps r^2"""
        s = Fraction(1728) - Fraction(j1)
        assert s == 25 * eps * r * r
        dG = polderiv(G)
        Mpol = padd(F1, pscale(F2, 2 * 1728))  # M = F1 + 2*1728*F2 (F2 = -(x-16)^11)
        dH6 = polderiv(H6)
        out = []
        rho_list = []
        for (r0, m) in L.res_roots(H6):
            assert m == 1
            rho = L.newton(H6, dH6, L.lift_res(r0))
            assert L.val(L.eval_poly(H6, rho)) >= N
            rho_list.append(rho)
            Mr = L.eval_poly(Mpol, rho)
            assert L.val(Mr) == 0, "M(rho) not a unit"
            h1 = L.eval_poly(dH6, rho)
            assert L.val(h1) == 0
            t = L.mul(L.const(eps), Mr)
            tb = L.res(t)
            if not tb.is_square():
                continue
            sq = L.lift_res(tb.sqrt())
            for _ in range(12):
                sq = sq - L.mul(L.mul(sq, sq) - t, L.inv_unit(L.mul(L.const(2), sq)))
            assert L.val(L.mul(sq, sq) - t) >= N
            z0 = L.mul(L.mul(L.const(5 * r), sq), L.inv_unit(h1))
            for sgn in (1, -1):
                x0 = rho + L.mul(L.const(sgn), z0)
                xi = L.newton(G, dG, x0, iters=20)
                ok, a, b = L.hensel_ok(G, dG, xi)
                assert ok, (a, b)
                out.append((xi, rho, sgn))
        # distinctness
        keys = set(L.key(xi, 30) for (xi, _, _) in out)
        assert len(keys) == len(out)
        return out, len(rho_list)

    def fibre_points(self, j1, region, eps=None, r=None):
        G = Gj(j1)
        pts = []
        for pl in self.places:
            L = pl['L']
            if region == 'Ia':
                xs = [(xi, None, None) for xi in self.roots_Ia(L, G)]
            else:
                xs, _ = self.roots_II(L, G, j1, eps, r)
            plist = []
            for (xi, rho, sgn) in xs:
                y, resid = self.ypoint(L, xi, j1)
                f = fT(L, xi, y)
                k, cl = L.elt_class(f)
                orb = L.orbit(xi)
                okey = frozenset(L.key(z, 25) for z in orb)
                plist.append({'x': xi, 'y': y, 'val': k, 'cl': cl, 'deg': len(orb), 'okey': okey,
                              'rx': L.key(xi, 1), 'rx2': L.key(xi, 2), 'ry': L.key(y, 1), 'ry2': L.key(y, 2)})
            pts.append(plist)
        return pts

    def disc_test(self, j1, region, eps=None, r=None):
        pts = self.fibre_points(j1, region, eps, r)
        cands = [[p for p in pts[k] if p['deg'] == self.places[k]['n']] for k in range(len(self.places))]
        ntup, hits = 0, []
        for choice in itertools.product(*[range(len(c)) for c in cands]):
            ps = [cands[k][choice[k]] for k in range(len(choice))]
            if len(set(p['okey'] for p in ps)) < len(ps):
                continue
            ntup += 1
            if any(p['val'] % 5 for p in ps):
                continue
            vec = sum((p['cl'] for p in ps), [])
            if self.in_image(vec):
                hits.append((choice, ps, vec))
        return {'npts': [len(p) for p in pts], 'ncand': [len(c) for c in cands], 'ntup': ntup, 'hits': hits, 'pts': pts}

    def known_points(self):
        out = []
        for kn in self.g['known']:
            j0 = kn['j']
            for pt in kn['pts']:
                data = []
                for pl in self.places:
                    L, th = pl['L'], pl['theta']
                    X = L.eval_rpoly(pt['x'], th)
                    Y = L.eval_rpoly(pt['y'], th)
                    Gv = L.eval_poly(Gj(j0), X)
                    assert L.val(Gv) >= N - 5, "known point not a root"
                    f = fT(L, X, Y)
                    f2 = L.eval_rpoly(pt['f'], th)
                    assert L.key(f, 30) == L.key(f2, 30)
                    k, cl = L.elt_class(f)
                    data.append({'x': X, 'y': Y, 'val': k, 'cl': cl, 'rx': L.key(X, 1), 'rx2': L.key(X, 2), 'ry': L.key(Y, 1), 'ry2': L.key(Y, 2)})
                vec = sum((d['cl'] for d in data), [])
                inimg = all(d['val'] % 5 == 0 for d in data) and self.in_image(vec)
                out.append({'j': j0, 'data': data, 'vec': vec, 'inimg': inimg, 'count': kn['count']})
        return out


def region_of(j):
    """disc of a rational j (5-integral): ('Ia', j mod 25) or ('II', eps, r mod 5 up to sign) or other"""
    j = Fraction(j)
    assert j.denominator % 5 != 0
    M = 5 ** 30
    jm = (j.numerator * pow(j.denominator, -1, M)) % M
    if jm % 5 != 3:
        return ('Ia', jm % 25)
    s = (1728 - jm) % M
    k = v5int(s)
    if k % 2 == 1 or k < 2:
        return ('bad', k)
    w = s // 5 ** k
    eps = 1 if pow(w % 5, 2, 5) == 1 and w % 5 in (1, 4) else 2
    # r = 5^((k-2)/2) * sqrt(w/eps)
    rr = (k - 2) // 2
    if rr >= 1:
        return ('II', eps, 0)
    # sqrt(w/eps) mod 5
    t = (w * pow(eps, -1, 5)) % 5
    sq = [x for x in range(5) if (x * x) % 5 == t]
    return ('II', eps, min(sq[0], 5 - sq[0]))


if __name__ == '__main__':
    labs = sys.argv[1:] if len(sys.argv) > 1 else ['54a1', '96a1', '864a1', '864b1', '864c1']
    JSETS = {'54a1': [2], '96a1': [1, 3], '864a1': [4], '864b1': [1, 3], '864c1': [1, 3]}
    alt = '--alt' in labs
    labs = [l for l in labs if not l.startswith('--')]
    for lab in labs:
        t0 = time.time()
        T = Twist(lab)
        print(f"== {lab} == places above 5 (degrees): {[p['n'] for p in T.places]}; dim K(S,5) = {T.r}; rank of localisation at 5 = {T.rk}")
        kps = T.known_points()
        for kp in kps:
            print(f"  known point over j = {kp['j']} (#K-points over this j: {kp['count']}; disc {region_of(kp['j'])}): valuations {[d['val'] for d in kp['data']]}, class in image of K(S,5): {kp['inimg']}")
        discs = []
        for jb in JSETS[lab]:
            if jb == 3:
                for eps in (1, 2):
                    for r1 in (1, 2, 5):
                        rr = r1 + (5 * 3 if alt else 0)  # alternative representative r = r1 + 15
                        discs.append(('II', 1728 - 25 * eps * rr * rr, eps, rr, f"II eps={eps} r={r1} mod 5"))
            else:
                for k in range(5):
                    j1 = jb + 5 * k + (25 * 17 if alt else 0)  # alternative representative j1 + 425
                    discs.append(('Ia', j1, None, None, f"Ia j={jb + 5 * k} mod 25"))
        total = 0
        survivors = []
        for (reg, j1, eps, rr, lbl) in discs:
            res = T.disc_test(j1, reg, eps, rr)
            total += res['ntup']
            print(f"  disc {lbl} (rep j1 = {j1}): K_v-points per place {res['npts']}, candidates {res['ncand']}, admissible tuples {res['ntup']}, in image: {len(res['hits'])}")
            for (choice, ps, vec) in res['hits']:
                survivors.append((lbl, reg, j1, eps, rr, ps, vec))
        print(f"  total admissible tuples: {total}; surviving: {len(survivors)}")
        # match survivors with known points
        for (lbl, reg, j1, eps, rr, ps, vec) in survivors:
            m = []
            for kp in kps:
                rg = region_of(kp['j'])
                if reg == 'Ia':
                    if rg[0] != 'Ia' or rg[1] != (j1 % 25):
                        continue
                    same = all(ps[k]['rx'] == kp['data'][k]['rx'] and ps[k]['ry'] == kp['data'][k]['ry'] for k in range(len(ps)))
                else:
                    if rg[0] != 'II' or rg[1] != eps or rg[2] != min(rr % 5, 5 - rr % 5):
                        continue
                    same = all(ps[k]['rx2'] == kp['data'][k]['rx2'] and ps[k]['ry2'] == kp['data'][k]['ry2'] for k in range(len(ps)))
                if same:
                    m.append((kp['j'], kp['vec'] == vec))
            print(f"  survivor in {lbl}: matches known point(s) (j, same class vector): {m}; class vector {vec}")
        print(f"  ({time.time() - t0:.1f} s)")
