"""loclib.py -- separately written 5-adic arithmetic in unramified extensions (python-flint), independent of PARI.

Model: for each degree n, R_n = (Z/5^N)[s]/(C_n(s)), where C_n is the (monic, 0..4-coefficient) lift of the
modulus that FLINT chooses for GF(5^n).  R_n is the ring of integers of the unramified extension of Q_5 of degree n,
modulo 5^N; valuations are min of coefficient valuations; units are the elements with non-zero reduction.

Fifth-power classes of units (unramified, p = 5):  u |-> ((u^(q-1) - 1)/5 mod 5) in F_q = F_5^n.  This is an F_5-linear
isomorphism O^x / O^x5 -> F_q (log map; 1 + 5O -> F_q with (1+5O)^5 = 1 + 25O).
"""
import flint
from flint import fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, fmpz, nmod_mat
from fractions import Fraction

P = 5


def v5int(a):
    a = int(a)
    if a == 0:
        return 10**9
    k = 0
    while a % 5 == 0:
        a //= 5
        k += 1
    return k


def parse_vec(s):
    """parse a PARI vector string like [1, -2/3, 5] into a list of Fractions"""
    s = s.strip()
    assert s[0] == '[' and s[-1] in ']~'
    s = s.rstrip('~').strip()
    body = s[1:-1].strip()
    if not body:
        return []
    return [Fraction(t.strip()) for t in body.split(',')]


class Local:
    def __init__(self, n, N=40):
        self.n, self.N = n, N
        self.M = 5 ** N
        self.q = 5 ** n
        self.Fq = fq_default_ctx(5, n, 's') if n > 1 else fq_default_ctx(5, 1, 's')
        cm = [int(c) for c in self.Fq.modulus().coeffs()]
        assert cm[-1] == 1 and len(cm) == n + 1
        self.cm = cm
        self.PR = fmpz_mod_poly_ctx(self.M)
        self.C = self.PR(cm)
        self.PR25 = fmpz_mod_poly_ctx(25)
        self.C25 = self.PR25(cm)
        self.FqP = fq_default_poly_ctx(self.Fq)
        self._frob_s = None

    # --- conversions
    def from_ints(self, coeffs):
        return self.PR([int(c) % self.M for c in coeffs]) % self.C

    def const(self, c):
        return self.from_ints([self.rat(c)])

    def rat(self, fr):
        fr = Fraction(fr)
        num, den = fr.numerator, fr.denominator
        assert den % 5 != 0, "denominator divisible by 5"
        return (num * pow(den, -1, self.M)) % self.M

    def coeffs(self, a):
        c = [int(x) for x in a.coeffs()]
        return c + [0] * (self.n - len(c))

    def res(self, a):
        """reduction to F_q"""
        return self.Fq([c % 5 for c in self.coeffs(a)])

    def lift_res(self, fe):
        """lift an F_q element to R"""
        lst = [int(c) for c in fe.to_list()]
        return self.from_ints(lst)

    def val(self, a):
        return min(v5int(c) for c in self.coeffs(a)) if any(self.coeffs(a)) else 10**9

    def mul(self, a, b):
        return (a * b) % self.C

    def powr(self, a, e):
        return a.pow_mod(e, self.C) if e > 0 else self.from_ints([1])

    def inv_unit(self, u):
        r = self.res(u)
        assert not r.is_zero(), "inv_unit: not a unit"
        v = self.lift_res(r.inverse())
        two = self.from_ints([2])
        for _ in range(8):  # 2^8 > N
            v = self.mul(v, two - self.mul(u, v))
        assert self.coeffs(self.mul(u, v) - self.from_ints([1])) == [0] * self.n
        return v

    def eval_poly(self, pol, a):
        """pol: list of ints/Fractions low->high"""
        r = self.from_ints([0])
        for c in reversed(pol):
            r = self.mul(r, a) + self.const(c)
        return r

    def eval_rpoly(self, cvec, a):
        """element of K given by its coefficient vector (low->high, Fractions) evaluated at a"""
        return self.eval_poly(cvec, a)

    def div5k(self, a, k):
        c = self.coeffs(a)
        assert all(x % 5 ** k == 0 for x in c)
        return self.from_ints([x // 5 ** k for x in c])  # precision drops to N - k (upper digits garbage-free: zero-filled)

    # --- the class map
    def unit_class(self, u):
        """u a unit known mod 5^N (N >= 2); returns list of n values in F_5"""
        c = [x % 25 for x in self.coeffs(u)]
        u25 = self.PR25(c) % self.C25
        w = u25.pow_mod(self.q - 1, self.C25)
        wc = [int(x) for x in w.coeffs()]
        wc = wc + [0] * (self.n - len(wc))
        wc[0] -= 1
        assert all(x % 5 == 0 for x in wc), "u^(q-1) != 1 mod 5"
        return [(x // 5) % 5 for x in wc]

    def elt_class(self, a):
        """(valuation, unit class) of a nonzero element"""
        k = self.val(a)
        assert k < self.N - 3, "precision"
        u = self.div5k(a, k)
        return k, self.unit_class(u)

    # --- Frobenius
    def frob_s(self):
        if self._frob_s is None:
            s = self.from_ints([0, 1]) if self.n > 1 else self.from_ints([0])
            if self.n == 1:
                self._frob_s = s
                return s
            t = self.powr(s, 5)
            Cpol = self.cm
            dC = [i * Cpol[i] for i in range(1, len(Cpol))]
            for _ in range(12):
                num = self.eval_poly(Cpol, t)
                den = self.eval_poly(dC, t)
                t = t - self.mul(num, self.inv_unit(den))
            assert self.coeffs(self.eval_poly(Cpol, t)) == [0] * self.n
            self._frob_s = t
        return self._frob_s

    def frob(self, a):
        if self.n == 1:
            return a
        return self.eval_poly(self.coeffs(a), self.frob_s())

    def orbit(self, a, digits=25):
        """Frobenius orbit of a, comparing to 5^digits (the elements carry a few garbage low-precision digits)"""
        orb = [a]
        b = self.frob(a)
        while self.key(b, digits) != self.key(a, digits):
            orb.append(b)
            b = self.frob(b)
            assert len(orb) <= self.n
        return orb

    def key(self, a, digits=20):
        m = 5 ** digits
        return tuple(x % m for x in self.coeffs(a))

    # --- roots
    def res_roots(self, pol_int):
        """roots in F_q of pol (list of ints low->high) mod 5, with multiplicities"""
        f = self.FqP([self.Fq(int(c) % 5) for c in pol_int])
        return f.roots()

    def newton(self, pol, dpol, x0, iters=12):
        x = x0
        for _ in range(iters):
            fx = self.eval_poly(pol, x)
            dfx = self.eval_poly(dpol, x)
            k = self.val(dfx)
            if self.val(fx) >= self.N:
                break
            # x <- x - f/f' with f' = 5^k * unit
            assert self.val(fx) > k
            x = x - self.mul(self.div5k(fx, k), self.inv_unit(self.div5k(dfx, k)))
        return x

    def hensel_ok(self, pol, dpol, x):
        a = self.val(self.eval_poly(pol, x))
        b = self.val(self.eval_poly(dpol, x))
        return a > 2 * b and a - b >= self.N - 2 * b - 2, a, b


def polderiv(pol):
    return [i * pol[i] for i in range(1, len(pol))]
