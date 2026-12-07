"""Check every small-field trace and classify the ordered curve/twist pairs."""

import ast
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path
import runpy
import sys


HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent.parent / "support" / "independent"
TABLES = runpy.run_path(str(PREVIOUS / "refine.py"))
MODELS = [(0, 0, 1, 0, -7), (1, -1, 0, 12, 8), (0, 1, 0, -2, 0), (0, 0, 0, 3, 0),
          (0, 0, 0, -3, 6), (0, 0, 0, -24, 48), (0, 0, 0, 24, -16)]
LABELS = ("27a1", "54a1", "96a1", "288a1", "864a1", "864b1", "864c1")
TWISTS = tuple(sorted(TABLES["ALL"]))
RESIDUES = (1, 5, 7, 11, 13, 17, 19, 23)


def isprime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def quadratic(x, p):
    t = pow(x, (p-1)//2, p)
    return -1 if t == p-1 else t


def checked_rows(path):
    lines = path.read_text().splitlines()
    assert lines.pop() == "PASS"
    out = {}
    for line in lines:
        q, recorded, raw_groups = ast.literal_eval(line)
        chars = [quadratic(x, q) for x in range(q)]
        expected = [-sum(chars[((a1*x+a3)**2+4*(x**3+a2*x*x+a4*x+a6)) % q] for x in range(q))
                    for a1, a2, a3, a4, a6 in MODELS]
        assert expected == recorded, q
        groups = {k: d for k, d in raw_groups}
        keys = [1]+[k for k in range(31, q) if isprime(k) and (q-1) % k == 0]
        assert set(keys) == groups.keys()
        powers = {k: {pow(c, k, q) for c in range(1,q)} for k in keys}
        counts = {k: Counter() for k in keys}
        for u, b in product(range(q), repeat=2):
            s = (u**4+b**3) % q
            if s == 0:
                continue
            t = -sum(chars[(x**3+3*b*x-2*u*u) % q] for x in range(q))
            coordinate = 0 if u == 0 else 1 if b == 0 else 2
            for k in keys:
                if s in powers[k]:
                    counts[k][t, coordinate] += 1
        for k in keys:
            check = [[t, *(counts[k][t,j] for j in range(3))]
                     for t in sorted({t for t,j in counts[k]})]
            assert check == groups[k], (q,k)
        assert q not in out
        out[q] = {"traces": recorded, "counts": groups}
    assert sorted(out) == [q for q in range(5,98) if isprime(q)]
    return out


def symplectic_types(label, i2, d, p):
    # A zero status leaves the type free at that place.
    if label == "54a1":
        at2 = quadratic(-2,p)
    elif label == "27a1":
        at2 = 0
    elif quadratic(2,p) == 1:
        at2 = 1
    elif label in ("96a1","864c1"):
        at2 = 1 if i2 == 5 or d % 2 else -1
    else:
        positive_b = i2 == 6 or bool(d % 2)
        at2 = (1 if positive_b else -1) * (-1 if label == "864a1" else 1)
    if label == "288a1":
        at3 = 0
    elif label == "96a1":
        at3 = quadratic(-6,p)
    elif quadratic(3,p) == 1:
        at3 = 1
    else:
        at3 = (1 if d % 3 else -1) * (1 if label in ("864a1","864b1") else -1)
    return at2, at3


def admitted_at_two_and_three(p):
    from_tables, from_types = {s:set() for s in LABELS}, {s:set() for s in LABELS}
    for u,b in product(range(36), range(24)):
        l2, l3 = TABLES["two"](u*u % 4,b % 8), TABLES["three"](u*u % 9,b % 3)
        if not l2 or not l3:
            continue
        i2,d2 = l2
        i3,d3 = l3
        if i2 == 4 and i3 in (3,5):
            s = "27a1"
        else:
            s = TABLES["curve"](i2,i3)
        if s is None or (s == "27a1" and p % 3 == 1) or (s == "288a1" and p % 4 == 1):
            continue
        for d in d2 & d3:
            from_tables[s].add(d)
            at2, at3 = symplectic_types(s,i2,d,p)
            if not at2 or not at3 or at2 == at3:
                from_types[s].add(d)
    return from_tables, from_types


def first_obstruction(rows, p, tail=False):
    obstructions = {s:{} for s in LABELS}
    for i,s in enumerate(LABELS):
        for d in TWISTS:
            for q, data in rows.items():
                if q == p:
                    continue
                target = data["traces"][i]
                if not tail and (target-quadratic(-3*d,q)*(q+1)) % p == 0:
                    continue
                spectra = [row[0] for row in data["counts"][gcd(q-1,p)]]
                desired = quadratic(d,q)*target
                good = desired in spectra if tail else any((t-desired)%p == 0 for t in spectra)
                if not good:
                    obstructions[s][d] = q
                    break
            else:
                obstructions[s][d] = None
    return obstructions


def classify(rows, p, tail=False):
    table, symp = admitted_at_two_and_three(p)
    obstacles = first_obstruction(rows,p,tail)
    def selected(allowed):
        return {s:sorted(d for d in allowed[s] if obstacles[s][d] is None) for s in LABELS}
    return {"p_or_representative":p, "p_mod24":p%24,
            "first_obstruction_for_all_56":obstacles,
            "after_2_3_and_split_CM":{s:sorted(ds) for s,ds in table.items()},
            "after_symplectic":{s:sorted(ds) for s,ds in symp.items()},
            "after_traces_before_types":selected(table), "survivors":selected(symp)}


def cm_density(p, kind):
    # Verify the elementary fractions for one representative of each residue.
    factor = 4 if kind == "gaussian" else 3
    groupsize = 2*(p*p-1)
    if factor == 4:
        acc = Fraction(p+3,groupsize) - Fraction(1,4*groupsize)
        assert acc == Fraction(4*p+11,8*(p*p-1))
    else:
        acc = Fraction(p+2,groupsize)
    return str(acc)


def main():
    source, dest = map(Path, sys.argv[1:])
    rows = checked_rows(source)
    finite = {p:classify(rows,p) for p in range(31,118) if isprime(p)}
    tail = {h:classify(rows,next(p for p in range(127,500) if p%24==h and isprime(p)),True)
            for h in RESIDUES}
    for r in list(finite.values()) + list(tail.values()):
        if r["p_mod24"] in (7,17):
            expected = "288a1" if r["p_mod24"] == 7 else "27a1"
            actual = {s for s,ds in r["survivors"].items() if ds}
            assert actual == {expected}
    selected = {h:tail[h]["survivors"] for h in RESIDUES}
    record = {"labels": LABELS, "all_twists":TWISTS, "fields":rows,
              "finite":finite,"tail_classifications_p_at_least_127":tail,
              "tail_survivors":selected,"gaussian_31":cm_density(31,"gaussian"),
              "eisenstein_41":cm_density(41,"eisenstein")}
    with dest.open("x") as out:
        json.dump(record,out,separators=(",",":"))
        out.write("\n")
    for h in RESIDUES:
        print(h,{s:ds for s,ds in selected[h].items() if ds})
    print("Small primes with any different sets from the infinite tail")
    for p,r in finite.items():
        if r["survivors"] != selected[p%24]:
            print(p,{s:ds for s,ds in r["survivors"].items() if ds})
    print("PASS")


if __name__ == "__main__":
    main()
