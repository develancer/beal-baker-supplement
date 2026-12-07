"""Recompute the two genus-two descent fields and certify the supplied units."""
import json
from pathlib import Path
import sys
from math import gcd

from cypari2 import Pari


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_field(pari, coefficients, disc, units, torsion, primes):
    polynomial = pari.Polrev(coefficients)
    require(int(polynomial.polisirreducible()) == 1, "reducible descent field")
    bnf = pari.bnfinit(polynomial, 1)
    nf = bnf[6]
    require(nf.nf_get_pol() == polynomial, "unexpected generator change")
    require(not list(pari.nfcertify(nf)), "uncertified maximal order")
    require(int(pari.bnfcertify(bnf, 0)) == 1, "incomplete unit/class certification")
    require(int(nf.disc()) == disc, "different maximal field discriminant")
    require([int(i) for i in bnf.bnf_get_cyc()] == [3], "class group differs from C3")
    require([int(i) for i in nf.nf_get_sign()] == [0, 3], "different archimedean rank")
    require(int(bnf.bnf_get_tu()[0]) == 6, "different torsion unit order")

    def exponents(coordinates):
        representative = pari.Mod(pari.Polrev([pari(a)/b for a, b in coordinates]), polynomial)
        powers = list(map(int, pari.bnfisunit(bnf, representative)))
        require(len(powers) == 3, "element outside certified unit group")
        return powers

    (a, b, _), (c, d, _) = map(exponents, units)
    require(abs(a*d-b*c) == 1, "specified free units do not span")
    a, b, e = exponents(torsion)
    require(a == b == 0 and gcd(e, 6) == 1, "specified torsion unit fails to generate")
    for p, count in primes:
        require(len(nf.idealprimedec(p)) == count, "incorrect prime decomposition count")
    return [int(nf.disc()), 3, 6, len(units)]


def main():
    root = Path(sys.argv[1]) / "artifacts" / "m2"
    def packet(prefix):
        path, = list(root.glob(prefix + "-*/runs/canonical-v1/certificate.json"))
        return json.loads(path.read_bytes())
    pari = Pari()
    pari.allocatemem(64 * 1024**2, 512 * 1024**2, silent=True)
    third, first = packet("t139"), packet("t160")
    c1 = third["certification"]
    third_primes = [(p, sum(s["p"] == p for s in third["s_primes"])) for p in (2, 3, 5, 7, 19)]
    c2 = first["class_group"]
    first_primes = [(s["p"], s["count"]) for s in first["prime_ideal_counts"]]
    result = [
        verify_field(pari, c1["same_bnf_nf_polynomial"], c1["certified_field_discriminant"],
                     third["units"]["fundamental"], third["units"]["torsion_generator"], third_primes),
        verify_field(pari, first["field"]["nf_polynomial"], first["field"]["discriminant"],
                     c2["fundamental_units"], c2["torsion_generator"], first_primes),
    ]
    require(result == [[-24111675, 3, 6, 2], [-217005075, 3, 6, 2]], "wrong fields")
    print("Both sextic maximal orders, class groups C3 and full unit groups C6 x Z^2 verified.")


if __name__ == "__main__":
    main()
