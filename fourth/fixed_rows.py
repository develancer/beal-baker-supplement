"""Transcribe FNS Tables 1--3 and enumerate the square-input assignments at 11.

The keys in AT_TWO are (u^2 mod 4,v mod 8), those in AT_THREE
are (u^2 mod 9,v mod 3). The third table labels the fixed target
by its two local types. compare_types implements Lemmas 5.2--5.3
and the indicated Legendre symbols. CM targets are removed using
FNS Section 7.1.
"""
from collections import defaultdict
from pathlib import Path
from runpy import run_path
import json

HERE = Path(__file__).resolve().parent
LOCAL = run_path(str(HERE / "prime_tables.py"))
REFERENCE = run_path(str(HERE / "fixed_rows_reference.py"))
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



def main():
    initial = sorted(row for row in fns_rows([11]) if row[1] not in ("27a1", "288a1"))
    assert [list(row) for row in initial] == REFERENCE["required_rows"](), (
        "Incomplete initial non-CM assignments from FNS Tables 1–3.")
    rows = initial
    auxiliary = []
    for q in LOCAL["primes_through"](97):
        if q in (2,3,11):
            continue
        field=LOCAL["Field"](q)
        needed={pow(c,11,q) for c in range(1,q)}
        traces=set()
        for u in range(q):
            for v in range(q):
                W=(u**4+v**3)%q
                if W in needed:
                    traces.add(field.trace(3*v,-2*u*u)%11)
        traces.add(field.tangent()%11)
        def twisted_target_trace(row):
            _,label,d,_=row
            a1,a2,a3,a4,a6=MODELS[label]
            ap=q-sum(field.y_solutions[((a1*x+a3)**2+4*(x**3+a2*x*x+a4*x+a6))%q]
                     for x in range(q))
            return ap * (field.y_solutions[d % q] - 1)

        tested = [twisted_target_trace(row) for row in rows]
        discarded = [row for row, trace in zip(rows, tested, strict=True) if trace % 11 not in traces]
        auxiliary.append({"prime": q, "frey_traces_mod_11": sorted(traces),
                          "target_traces": tested, "discarded": discarded})
        rows = [row for row in rows if row not in discarded]
    assert rows==[(11,"864a1",2,2),(11,"864b1",-6,6),(11,"864b1",2,6),(11,"864c1",2,5)]
    # In characteristic 11, first check both good axes explicitly. A
    # multiplicative node becomes split after twisting the target by -3d.
    eleven = []
    for row in rows:
        _, label, d, _ = row
        f=LOCAL["Field"](11)
        tr=f.target(label)
        node_matches = ((f.y_solutions[-3*d%11] - 1)*tr - 1) % 11 == 0
        assert not node_matches
        possible=[]
        for u in range(11):
            for v in range(11):
                c=(u**4+v**3)%11
                if c and (f.trace(3*d*d*v,-2*d**3*u*u)-tr)%11==0:
                    possible.append((u,v,c))
        assert possible and all(u*v*c%11 for u,v,c in possible)
        eleven.append({"row": row, "target_trace": tr, "node_matches": node_matches,
                       "good_pairs": possible})
    print(json.dumps({"initial_rows": initial, "auxiliary": auxiliary, "survivors": rows,
                      "characteristic_11": eleven}, sort_keys=True))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with Python assertions enabled.")
    main()
