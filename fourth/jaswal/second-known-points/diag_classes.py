"""diag_classes.py -- non-vacuity check of the added-fact comparison: recompute the class of P0,v twice (must agree),
and count the distinct classes among all K_v-points over j(P0) at each place."""
from fractions import Fraction
import flint
import local5 as L
from local5 import CM, D
for lab in ['54a1', '96a1', '864a1', '864b1', '864c1']:
    d = D[lab]
    P = [int(Fraction(c)) for c in d['P']]
    fac = flint.nmod_poly([c % 5 for c in P], 5).factor()[1]
    for pt in d['pts']:
        line = []
        for g, _ in fac:
            pl = L.Place([int(c) for c in g.coeffs()])
            rts = pl.roots_of(P)
            z = pl.Fq.gen()
            def cl(rho):
                X = pl.eval_frac_poly(pt['xi'], rho)[1]; Y = pl.eval_frac_poly(pt['eta'], rho)[1]
                c = pl.cls((0, L.fT(pl, X, Y)))
                return (c[0], tuple(c[1]))
            rv = [rho for rho, r in rts if r == z][0]
            allc = [cl(rho) for rho, r in rts]
            line.append('f=%d: %d points, %d distinct classes, P0 class recomputed equal: %s, P0 class occurs %d time(s)'
                        % (pl.n, len(allc), len(set(allc)), cl(rv) == cl(rv), allc.count(cl(rv))))
        print(lab, pt['j0'], '|', ' ; '.join(line))
