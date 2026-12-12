"""Recover both refinements of the curve-specific twist sets and count their prime densities."""

from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys


ALL = frozenset((-6, -3, -2, -1, 1, 2, 3, 6))
ODD = frozenset(d for d in ALL if d % 2)
EVEN = ALL - ODD
UNITS24 = (1, 5, 7, 11, 13, 17, 19, 23)


def two(a, b):
    # Table 1 for square a, whose only residues mod 4 are 0 and 1.
    if a == 0 and b % 2:
        return 2, ODD if b in (1, 5) else EVEN
    return {7: (1, {1, -3}), 0: (4, {-2, 6}), 2: (5, EVEN),
            6: (6, EVEN)}.get(b) if a == 1 else None


def three(a, b):
    # Table 2 for square a, whose residues mod 9 are 0, 1, 4, 7.
    if a == 0 and b != 0:
        return 2, ALL
    if b == 2:
        return (1, {-3, 6}) if a == 1 else None
    if b == 0:
        if a in (1, 7):
            return 5, ALL
        return (6, ALL) if a == 4 else None
    if b == 1:
        if a in (1, 4):
            return 7, ALL
        if a == 7:
            return 8, ALL
    return None


def curve(i2, i3):
    # Table 3, directly after excluding 27a1 by Table 4 at p=31.
    if i2 == 1 and i3 in (4, 7):
        return "54a1"
    if i2 in (2, 6):
        if i3 in (2, 6, 8):
            return "288a1"
        if i3 in (3, 5):
            return "864b1"
        if i3 in (4, 7):
            return "864a1"
    if i2 in (3, 5):
        if i3 == 1:
            return "96a1"
        if i3 in (3, 5):
            return "864c1"
    return None


def local_sets(labels):
    tables = {s: set() for s in labels}
    adjusted = {s: set() for s in labels}
    for u, b in product(range(36), range(24)):
        local2, local3 = two(u*u % 4, b % 8), three(u*u % 9, b % 3)
        if not local2 or not local3:
            continue
        i2, d2 = local2
        i3, d3 = local3
        label = curve(i2, i3)
        if label is None:
            continue
        for d in d2 & d3:
            tables[label].add(d)
            # FNS Th. 5.1 and Lemma 5.3 at (2/31)=1, (3/31)=-1.
            if label in ("54a1", "864a1", "864b1") and d % 3 == 0:
                continue
            if label == "864c1" and d % 3 != 0:
                continue
            adjusted[label].add(d)
    return {"eight": {s: ALL for s in labels}, "tables": tables, "symplectic": adjusted}


def character(d, h):
    # Quadratic reciprocity for the three generators -1, 2, 3.
    val = -3*d
    sign = -1 if val < 0 and h % 4 == 3 else 1
    val = abs(val)
    for p, plus_residues, modulus in ((2, (1, 7), 8), (3, (1, 11), 12)):
        while val % p == 0:
            val //= p
            sign *= 1 if h % modulus in plus_residues else -1
    assert val == 1
    return sign


def count_one(data, ds):
    labels = data["labels"]
    admitted = [row["q"] for row in data["support"] if row["q"] != 31
                and any(ds[s].intersection(found) for s, found in zip(labels, row["twists"], strict=True))]
    gl = data["GL2_counts_by_det_total_plus_either"]
    cm = data["normalizer_counts_by_det_total_plus_either"]
    densities_by_h = {}
    for h in UNITS24:
        sign_sets = {s: {character(d, h) for d in candidates} for s, candidates in ds.items()}
        fail_sum = Fraction(0)
        for t in range(1, 31):
            term = Fraction(1)
            for s in labels:
                counts = cm["Cartan" if h % 4 == 1 else "coset"][str(t)] if s == "288a1" else gl[str(t)]
                # A sole -1 has the same count as +1 via M -> -M within this determinant fibre.
                term *= 1 - Fraction(counts[len(sign_sets[s])], counts[0])
            fail_sum += term
        densities_by_h[h] = fail_sum/30
    return {"twists": {s: sorted(ds[s]) for s in labels}, "support_primes": admitted,
            "excluded_by_class_mod_24": {h: str(v) for h, v in densities_by_h.items()},
            "excluded_density": str(sum(densities_by_h.values())/8)}


def main():
    source, output = map(Path, sys.argv[1:])
    data = json.loads(source.read_text())
    labels = data["labels"]
    sets = local_sets(labels)
    assert list(sets["tables"].values()) == [{1,-3}, {6}, ALL, ALL, ALL, EVEN]
    assert list(sets["symplectic"].values()) == [{1}, {6}, ALL, {-2,-1,1,2}, {-2,-1,1,2}, {-6,6}]
    for row in data["support"]:
        q = row["q"]
        for d in ALL:
            assert pow(-3*d, (q-1)//2, q) == character(d, q % 24) % q
    result = {name: count_one(data, ds) for name, ds in sets.items()}
    assert result["eight"]["excluded_density"] == data["densities"]["joint_excluded"]
    with output.open("x") as dest:
        json.dump(result, dest, indent=2)
        dest.write("\n")
    for name, r in result.items():
        print(name, len(r["support_primes"]), r["excluded_density"],
              f"{100*float(Fraction(r['excluded_density'])):.6f}%")


if __name__ == "__main__":
    main()
