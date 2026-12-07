"""Build the signed fourth/cube local bank and exact prime-dependent endpoints."""

import argparse
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
TABLES = HERE.parent.parent / "t940-fourth-cube-eleventh/family/independent/check.py"


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def bounded_root(value, degree):
    lo, hi = 0, 1 << ((value.bit_length() + degree - 1) // degree)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**degree <= value:
            lo = mid
        else:
            hi = mid
    assert lo**degree <= value < (lo + 1)**degree
    return lo


def caps():
    factors = [p for p in range(2, 256) if prime(p)]
    num = 6**4 * 256**len(factors)
    den = 5**4 * prod(factors)
    assert len(factors) == 54 and den * 2**98 < num < den * 2**99
    return factors, {
        p: min(bounded_root(2**198 - 1, p - 12),
               bounded_root(2**1440 - 1, 11*p - 228))
        if 11*p > 228 else bounded_root(2**198 - 1, p - 12)
        for p in range(19, 152) if prime(p)
    }


def input_rows(source, marks):
    tbl = source["TABLES"]
    rows = {}
    for p in marks:
        for u, v in product(range(36), range(24)):
            local2, local3 = tbl["two"](u*u % 4, v % 8), tbl["three"](u*u % 9, v % 3)
            if not local2 or not local3:
                continue
            i2, turns2 = local2
            i3, turns3 = local3
            label = "27a1" if i2 == 4 and i3 in (3, 5) else tbl["curve"](i2, i3)
            if label is None or label == "27a1" and p % 3 == 1 or label == "288a1" and p % 4 == 1:
                continue
            for d in turns2 & turns3:
                at2, at3 = source["symplectic_types"](label, i2, d, p)
                if at2 and at3 and at2 != at3:
                    continue
                rows.setdefault((p, label, d, i2), set()).add((u**4 + v**3) % 72)
    return rows


def orbit_spectrum(q, models):
    square = [a*a % q for a in range(q)]
    cube = [a*z % q for a, z in enumerate(square)]
    chi = [-1] * q
    chi[0] = 0
    for z in square[1:]:
        chi[z] = 1
    degree = (q - 1) // gcd(12, q - 1)
    project = [pow(a, degree, q) for a in range(q)]
    spectrum = {}
    for r in range(1, q):
        # b^3/u^4 for (r,r) is 1/r, so every nonaxis orbit is represented.
        for u, b in ((r,r), (r,0), (0,r)):
            w = (square[u]**2 + cube[b]) % q
            if w:
                ap = -sum(chi[(x + 3*b*i - 2*square[u]) % q] for i, x in enumerate(cube))
                spectrum.setdefault(project[w], set()).add(ap)
    targets = [-sum(chi[((a1*x+a3)**2 + 4*(cube[x]+a2*square[x]+a4*x+a6)) % q]
                    for x in range(q))
               for a1, a2, a3, a4, a6 in models]
    return chi, project, spectrum, targets


def build(limit):
    source = runpy.run_path(str(TABLES))
    labels = source["LABELS"]
    factors, bounds = caps()
    initial = input_rows(source, [17, *bounds])
    fields = [q for q in range(5, limit + 1) if prime(q)]
    field_bank = {q: orbit_spectrum(q, source["MODELS"]) for q in fields}
    out = {}
    for (p, label, d, i2), residues in sorted(initial.items()):
        masks = []
        first_obstruction = None
        for q, (chi, project, spectrum, targets) in field_bank.items():
            if p == q:
                continue
            ap = targets[labels.index(label)]
            sign = chi[d % q]
            cosets = {klass for klass, traces in spectrum.items()
                      if any((sign*t-ap) % p == 0 for t in traces)}
            if (chi[(-3*d) % q]*(q+1) - ap) % p == 0:
                cosets.add(0)
            if not cosets.intersection({project[pow(c,p,q)] for c in range(q)}):
                first_obstruction = q
                break
            masks.append([q, sorted(cosets)])
        key = f"{p}:{label}:{d}:{i2}"
        row = {"W_mod72": sorted(residues), "obstruction": first_obstruction}
        if first_obstruction is None and p != 17:
            row["local_classes"] = masks
        out[key] = row
    return {"limit": limit, "primes": fields, "small_factors": factors,
            "base_caps": bounds, "rows": out}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("max_prime", type=int)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    assert 23 <= args.max_prime <= 1009
    data = build(args.max_prime)
    with args.path.open("x") as stream:
        json.dump(data, stream, sort_keys=True, separators=(",", ":"))
        stream.write("\n")
    output = [k for k, row in data["rows"].items() if row["obstruction"] is None]
    print(json.dumps({"limit": args.max_prime, "rows": len(data["rows"]),
                      "admitted": len(output), "at_17": [k for k in output if k.startswith("17:")]}))


if __name__ == "__main__":
    main()
