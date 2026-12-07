#!/usr/bin/env python3
"""Run the exact degree-56 checker with Sage polynomial products and remainders."""

import hashlib
from pathlib import Path
import runpy
import sys

from sage.all import NumberField, PolynomialRing, QQ, ZZ


CHECKER_SHA256 = '91512edabfa4a143cd028bda8b9a132acd7e8d2f6afa4c902136e04fef535ace'


def main():
    checker = Path(sys.argv[1]).resolve()
    if hashlib.sha256(checker.read_bytes()).hexdigest() != CHECKER_SHA256:
        raise ValueError('unexpected degree-56 checker source')
    sys.argv = sys.argv[1:]
    module = runpy.run_path(str(checker), run_name='_archived_field_checker')
    namespace = module['main'].__globals__

    integers = PolynomialRing(ZZ, 'x')
    y = PolynomialRing(QQ, 'D').gen()
    field = NumberField(y*y+7, 'delta')
    delta = field.gen()
    polynomials = PolynomialRing(field, 'x')

    def pair(coefficient):
        c = list(coefficient) + [QQ(0), QQ(0)]
        a, b = c[:2]
        if a.denominator() != 1 or b.denominator() != 1:
            raise ValueError('a monic integral reduction left the coefficient ring')
        return int(a), int(b)

    def convolution(a, b, quadratic):
        if not a or not b:
            return []
        if not quadratic:
            return [int(n) for n in (integers(a)*integers(b)).list()]
        ar, ai = (integers([c[j] for c in a]) for j in (0,1))
        br, bi = (integers([c[j] for c in b]) for j in (0,1))
        real, imag = ar*br-7*ai*bi, ar*bi+ai*br
        return [(int(real[n]), int(imag[n])) for n in range(max(real.degree(), imag.degree())+1)]

    quotient = namespace['Quotient']
    initialize = quotient.__init__

    def init(self, modulus):
        initialize(self, modulus)
        self.f = polynomials([a+b*delta for a,b in self.F]) if self.k else integers(self.F)

    def reduce(self, coefficients):
        if self.k:
            remainder = polynomials([a+b*delta for a,b in coefficients]) % self.f
            return [pair(c) for c in remainder.list()]
        return [int(c) for c in (integers(coefficients) % self.f).list()]

    quotient.__init__ = init
    quotient.reduce_numerator = reduce
    namespace['convolution'] = convolution
    return namespace['main']()


if __name__ == '__main__':
    raise SystemExit(main())
