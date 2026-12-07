"""Verify the FNS flat local bank, exact height caps and signed CRT sieve."""

import argparse
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, isqrt, prod
from pathlib import Path


MODELS = {
    "27a1": (0, 0, 1, 0, -7),
    "54a1": (1, -1, 0, 12, 8),
    "96a1": (0, 1, 0, -2, 0),
    "288a1": (0, 0, 0, 3, 0),
    "864a1": (0, 0, 0, -3, 6),
    "864b1": (0, 0, 0, -24, 48),
    "864c1": (0, 0, 0, 24, -16),
}
ODD = (-3, -1, 1, 3)
EVEN = (-6, -2, 2, 6)
TWISTS = ODD + EVEN

# FNS Tables 1 and 2, restricted to squares a and reduced in (a,b).
AT_TWO = {
    (1, 7): (1, (1, -3)),
    (0, 1): (2, ODD), (0, 5): (2, ODD),
    (0, 3): (2, EVEN), (0, 7): (2, EVEN),
    (1, 0): (4, (-2, 6)),
    (1, 2): (5, EVEN),
    (1, 6): (6, EVEN),
}
AT_THREE = {
    (1, 2): (1, (-3, 6)),
    (0, 1): (2, TWISTS), (0, 2): (2, TWISTS),
    (1, 0): (5, TWISTS), (7, 0): (5, TWISTS),
    (4, 0): (6, TWISTS),
    (1, 1): (7, TWISTS), (4, 1): (7, TWISTS),
    (7, 1): (8, TWISTS),
}
BY_LINES = {
    1: {4: "54a1", 7: "54a1"},
    2: {2: "288a1", 6: "288a1", 8: "288a1", 3: "864b1",
        5: "864b1", 4: "864a1", 7: "864a1"},
    4: {3: "27a1", 5: "27a1"},
    5: {1: "96a1", 3: "864c1", 5: "864c1"},
}
BY_LINES[6] = BY_LINES[2]


def primes_through(limit):
    alive = bytearray(b"\x01") * (limit + 1)
    alive[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if alive[p]:
            alive[p*p::p] = b"\x00" * ((limit-p*p)//p + 1)
    return [p for p, prime in enumerate(alive) if prime]


def root_floor(value, degree):
    # Newton from a strict upper power of two, followed by both exact brackets.
    root = 1 << ((value.bit_length() + degree - 1) // degree)
    while True:
        step = ((degree - 1)*root + value // root**(degree-1)) // degree
        if step >= root:
            assert root**degree <= value < (root+1)**degree
            return root
        root = step


def exact_caps():
    # Use the general moment: H**d < 2**j * R**(d+d/m+1).
    moments = []
    for m, d, j in ((4, 4, 99), (3, 4, 40)):
        threshold = m**d
        factors = primes_through(threshold-1)
        ratio = Fraction(6,5)**d * threshold**len(factors) / prod(factors)
        assert 2**(j-1) < ratio < 2**j
        moments.append((d, j, d + Fraction(d,m) + 1))

    answer = {}
    for p in primes_through(151):
        if p < 19:
            continue
        sigma = Fraction(1,4) + Fraction(1,3) + Fraction(1,p)
        upper = []
        for d, j, power_of_radical in moments:
            delta = p * (d - power_of_radical * sigma)
            if delta > 0:
                upper.append(root_floor((1 << (j*delta.denominator))-1, delta.numerator))
        answer[p] = min(upper)
    return primes_through(255), answer


def compare_types(label, p, line2, twist):
    symbol2 = 1 if p % 8 in (1, 7) else -1
    symbol3 = 1 if p % 12 in (1, 11) else -1
    neg2 = symbol2 if p % 4 == 1 else -symbol2
    positive_line2 = line2 in (5, 6) or twist in ODD
    if label == "54a1":
        type2 = neg2
    elif label == "27a1":
        type2 = None
    elif symbol2 == 1:
        type2 = 1
    else:
        type2 = 1 if positive_line2 else -1
        if label == "864a1":
            type2 *= -1

    if label == "96a1":
        type3 = neg2 * symbol3
    elif label == "288a1":
        type3 = None
    elif symbol3 == 1:
        type3 = 1
    else:
        type3 = 1 if twist % 3 else -1
        if label in ("27a1", "54a1", "864c1"):
            type3 *= -1
    return type2 is None or type3 is None or type2 == type3


def fns_rows(marks):
    rows = defaultdict(set)
    for a in {u*u % 36 for u in range(36)}:
        for b in range(24):
            if (a%4,b%8) not in AT_TWO or (a%9,b%3) not in AT_THREE:
                continue
            i2, twists2 = AT_TWO[a%4,b%8]
            i3, twists3 = AT_THREE[a%9,b%3]
            label = BY_LINES[i2].get(i3)
            if label is None:
                continue
            for p in marks:
                if label == "27a1" and p%3 != 2 or label == "288a1" and p%4 != 3:
                    continue
                for d in set(twists2).intersection(twists3):
                    if compare_types(label,p,i2,d):
                        rows[p,label,d,i2].add((a*a + b**3) % 72)
    return rows


def trace_bank(q):
    squares = {i*i % q for i in range(1,q)}
    character = [0] + [1 if i in squares else -1 for i in range(1,q)]
    cube = [i**3 % q for i in range(q)]
    classes = [pow(w, (q-1)//gcd(12,q-1), q) for w in range(q)]

    def trace(linear, constant, quadratic=0):
        if quadratic:
            return -sum(character[(v + (quadratic*x + linear)*x + constant) % q]
                        for x,v in enumerate(cube))
        return -sum(character[(v + linear*x + constant) % q] for x,v in enumerate(cube))

    half = pow(2,-1,q)
    target_traces = {}
    for label, (a1, a2, a3, a4, a6) in MODELS.items():
        # Complete the square in the general integral Weierstrass equation.
        target_traces[label] = trace((a4 + a1*a3*half) % q,
                                     (a6 + (a3*half)**2) % q,
                                     (a2 + (a1*half)**2) % q)

    at_a_zero = [trace(3*b,0) for b in range(q)]
    at_b_zero = {a:trace(0,-2*a) for a in squares}
    normalized = [0] * q
    for t in range(1,q-1):
        inv = pow(t,-1,q)
        # Scale the short model by b/u when t=b**3/u**4.
        normalized[t] = trace(3*inv,-2*inv*inv % q)
    good = [set() for _ in range(q)]
    for b in range(1,q):
        good[classes[cube[b]]].add(at_a_zero[b])
    node_signs = set()
    for a in squares:
        square_a = a*a % q
        good[classes[square_a]].add(at_b_zero[a])
        inv = pow(square_a,-1,q)
        for b in range(1,q):
            w = (square_a + cube[b]) % q
            if w:
                ap = normalized[cube[b]*inv % q]
                if q <= 23:
                    assert ap == trace(3*b,-2*a), (q,a,b)
                good[classes[w]].add(ap)
            else:
                # The double root of x**3+3*b*x-2*a is a/b.
                double_root = a * pow(b,-1,q) % q
                assert (double_root**2+b) % q == (double_root**3+a) % q == 0
                node_signs.add(character[3*double_root % q])
    assert node_signs == {character[-3 % q]}, q
    return character, classes, good, target_traces, node_signs.pop()


def compare_bank(bank, fields, rows):
    published = bank["rows"]
    keys = {row: f"{row[0]}:{row[1]}:{row[2]}:{row[3]}" for row in rows}
    assert set(keys.values()) == set(published), "FNS row labels"
    for row, key in keys.items():
        assert sorted(rows[row]) == published[key]["W_mod72"], key

    pending = set(rows)
    masks = {row:{} for row in rows}
    obstructions = {}
    checked_masks = 0
    for q in fields:
        chi, classes, good, traces, node = trace_bank(q)
        powered = {p: [classes[pow(c,p,q)] for c in range(q)]
                   for p in {row[0] for row in pending} if p != q}
        for row in sorted(pending):
            p, label, d, _ = row
            if p == q:
                continue
            target = traces[label]
            twist = chi[d % q]
            permitted = {k for k,aps in enumerate(good) if any(twist*t % p == target % p for t in aps)}
            if (twist*node*(q+1) - target) % p == 0:
                permitted.add(0)
            values = {c for c, coset in enumerate(powered[p]) if coset in permitted}
            checked_masks += 1
            if not values:
                obstructions[row] = q
                pending.remove(row)
            elif p != 17:
                masks[row][q] = (permitted, values)

    for row, key in keys.items():
        expected = {"W_mod72": sorted(rows[row]), "obstruction": obstructions.get(row)}
        if row in pending and row[0] != 17:
            expected["local_classes"] = [[q,sorted(classes)] for q,(classes,_) in masks[row].items()]
        assert expected == published[key], ("independent class bank",key)
    return pending, masks, checked_masks


def merge_and_search(bound, rules):
    options = [(q, residues) for q,residues in rules.items() if len(residues) != q]
    if any(not residues for _,residues in options):
        return []
    options.sort(key=lambda rule: (Fraction(len(rule[1]),rule[0]),rule[0]))
    modulus, classes = 1, [0]
    # Merging by selectivity is an optimization. Remaining moduli are tested individually.
    while options and modulus <= 2*bound:
        q, residues = options[0]
        if len(classes)*len(residues) > 40000:
            break
        options.pop(0)
        inverse = pow(modulus,-1,q)
        classes = [a + modulus*((b-a)*inverse % q) for a in classes for b in residues]
        modulus *= q
    found = []
    for a in classes:
        first = -bound + (a+bound) % modulus
        for n in range(first,bound+1,modulus):
            if abs(n) >= 2 and all(n%q in residues for q,residues in options):
                found.append(n)
    return sorted(found)


def crt_controls():
    symmetric = {5:{1,4}, 7:{3,4}}
    assert merge_and_search(11,symmetric) == [-11,-4,4,11]
    assert merge_and_search(10,symmetric) == [-4,4]
    assert merge_and_search(5,{11:{2,9}, 5:{2}}) == [2]
    assert merge_and_search(11,{5:set()}) == []
    return 4


def native_rows(path):
    rows = {}
    for line in path.read_text().splitlines():
        key, count, *values = line.split()
        witnesses = list(map(int,values))
        assert key not in rows and len(witnesses) == int(count)
        assert witnesses == sorted(set(witnesses)), key
        rows[key] = witnesses
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("native_output", type=Path)
    parser.add_argument("--cap", type=int)
    args = parser.parse_args()
    assert __debug__ and (args.cap is None or args.cap >= 1)
    control_count = crt_controls()
    bank_bytes = args.bank.read_bytes()
    bank = json.loads(bank_bytes)
    assert 23 <= bank["limit"] <= 1009
    fields = [q for q in primes_through(bank["limit"]) if q >= 5]
    factors, bounds = exact_caps()
    assert fields == bank["primes"] and factors == bank["small_factors"]
    assert bounds == {int(p):value for p,value in bank["base_caps"].items()}
    rows = fns_rows((17,*bounds))
    admitted, masks, checked_masks = compare_bank(bank,fields,rows)
    at17 = sorted(row for row in admitted if row[0] == 17)
    assert at17 == [(17,"27a1",-2,4), (17,"27a1",6,4)]

    seen = native_rows(args.native_output)
    actual = {}
    signed_labels, direct_rows = 0, 0
    for row in sorted(admitted):
        p,label,d,i2 = row
        if p == 17:
            continue
        bound = bounds[p] if args.cap is None else min(bounds[p], args.cap)
        rules = {72:{c for c in range(72) if pow(c,p,72) in rows[row]},
                 **{q:values for q,(_,values) in masks[row].items()}}
        key = f"{p}:{label}:{d}:{i2}"
        values = merge_and_search(bound,rules)
        assert values == seen.get(key), ("signed interval",key,values[:30])
        if bound <= 1000:
            direct = [c for c in range(-bound,bound+1) if abs(c) >= 2
                      and all(c%q in residues for q,residues in rules.items())]
            assert values == direct, ("direct control",key)
            direct_rows += 1
        actual[key] = values
        signed_labels += 2*(bound-1)
    assert actual == seen, "complete native row inventory"
    survivor_rows = {key:vals for key,vals in actual.items() if vals}
    survivor_digest = sha256(json.dumps(survivor_rows,sort_keys=True).encode()).hexdigest()
    print(json.dumps({"bank_sha256":sha256(bank_bytes).hexdigest(),
                      "native_sha256":sha256(args.native_output.read_bytes()).hexdigest(),
                      "fields":len(fields), "characteristic_max":fields[-1],
                      "fns_rows":len(rows), "checked_masks":checked_masks,
                      "admitted_at_17":at17, "checked_signed_rows":len(actual),
                      "signed_row_base_labels":signed_labels, "direct_rows":direct_rows,
                      "crt_controls":control_count,
                      "survivor_rows":len(survivor_rows),
                      "survivor_count":sum(map(len,survivor_rows.values())),
                      "survivors_sha256":survivor_digest},
                     sort_keys=True))


if __name__ == "__main__":
    main()
