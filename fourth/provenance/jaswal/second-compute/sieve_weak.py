"""sieve_weak.py -- robustness check of Proposition 6.3: the sieve with the weakest criterion (no degree condition, no distinct-
factor condition: a place only needs SOME point of the fibre over jbar in A~(k_w) with the class of sigma)."""
import sys
sys.path.insert(0, 'second-compute')
from sieve import SievePrime, extra_sigma, ap, WEQ
from disctest import Twist, Gj
for lab, ls in [('864a1', [31, 71]), ('96a1', [191, 311])]:
    T = Twist(lab)
    ex, kps = extra_sigma(T, lab)
    j1, vec, a = ex[0]
    for l in ls:
        SP = SievePrime(T, l)
        info = [pl for pl in SP.places if SP.informative(pl)]
        ssym = [SP.sigma_sym(pl, a) for pl in info]
        allowed = []
        fails_at = {}
        for jb in range(l):
            ok = True
            for k, (pl, ss) in enumerate(zip(info, ssym)):
                if not any(s == ss for (X, Y, s, d) in SP.fibre(pl, jb)):
                    ok = False
                    fails_at[jb] = k
                    break
            if ok:
                allowed.append(jb)
        al = ap(WEQ[lab], l)
        oo = (al - (l + 1)) % 11 == 0 or (al + (l + 1)) % 11 == 0
        print(f"{lab} l = {l}: weakest criterion (any fibre point, any degree, no distinctness): allowed jbar = {allowed}; oo allowed: {oo}")
