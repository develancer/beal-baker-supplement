"""Independently verify exponent markings, finite-field masks and all signed-base lists."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
audit = run_path(str(HERE.parent/"cartan/audit.py"))


def exact_raw_roster():
    atoms = sorted([4,*audit["primes_through"](151)[1:]])
    excluded = {(3,4,5),(3,4,7),(3,5,5),(4,5,5),(3,7,7)}
    marks = []
    for a,b,c in combinations_with_replacement(atoms,3):
        if (a,b)==(3,3) or sum(e==4 for e in (a,b,c))>=2:
            continue
        if (a,b,c) in excluded or a==3 and b==4 and c>=17:
            continue
        if Q(1,a)+Q(1,b)+Q(1,c)>Q(11,18):
            marks.append((a,b,c))
    assert marks == [(3,4,11),(3,4,13),(3,5,7),(3,5,11)]
    ans = set()
    for a,b,c in marks:
        for raw in product(range(a,152,a),range(b,152,b),range(c,152,c)):
            if sum(Q(1,n) for n in raw)<=Q(11,18) or sum(n%3==0 for n in raw)>1:
                continue
            if sum(n%4==0 for n in raw)>1:
                continue
            ans.add(tuple(sorted(raw)))
    return [list(es) for es in sorted(ans)]


def allowed_total_classes(field, n, label, d, q):
    character, _, good, traces, node = field
    p = n//2
    target = traces[label]
    twist = character[d%q]
    # In a good fiber the trace comparison can be untwisted on the target.
    accepted = {i for i in range(1,len(good)) if any((t-twist*target)%p==0 for t in good[i])}
    if (node*(q+1)-twist*target)%p==0:
        accepted.add(0)
    return accepted


def allowed_residues(field, n, label, d, sign, q):
    classes = field[1]
    accepted = allowed_total_classes(field, n, label, d, q)
    return {w for w in range(q) if classes[pow(w,n,q)*sign%q] in accepted}


def positive_bases(bases, rules):
    survivors = [w for w in audit["merge_and_search"](bases.stop - 1, rules) if w > 0]
    assert all(w in bases for w in survivors), "survivor outside the checked interval"
    return survivors


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    options = ArgumentParser(description=__doc__)
    options.add_argument("input",type=Path)
    options.add_argument("--pilot", action="store_true", help="allow capped or shorter surveys")
    args = options.parse_args()
    cooked = json.loads(args.input.read_bytes())
    pilot_cap = cooked["pilot_cap"]
    through = cooked["through"]
    if pilot_cap is not None and (type(pilot_cap) is not int or pilot_cap < 1):
        options.error("pilot_cap must be null or a positive integer")
    if type(through) is not int or not 17 <= through <= 1009:
        options.error("the auxiliary-prime cutoff must be an integer from 17 through 1009")
    if not args.pilot and (pilot_cap is not None or through != 1009):
        options.error("full verification requires pilot_cap: null and auxiliary-prime cutoff 1009")

    exponents = exact_raw_roster()
    assert cooked["exponents"] == exponents, "original exponents"
    caps = {n:audit["root_floor"](2**198-1,n-12) for n in (22,26)}
    assert cooked["base_caps"] == {str(n):b for n,b in caps.items()}, "exact base caps"
    domains = {n: range(2, (cap if pilot_cap is None else min(cap, pilot_cap)) + 1)
               for n, cap in caps.items()}
    qs = [q for q in audit["primes_through"](through) if q>=5]
    audit["crt_controls"]()
    fields = {q:audit["trace_bank"](q) for q in qs}
    listed, rule_count = {}, 0
    row_counts = dict.fromkeys(domains, 0)
    for (p,label,d,i2),at72 in sorted(audit["fns_rows"]((11,13)).items()):
        n = 2*p
        bases = domains[n]
        row_primes = [q for q in qs if q != p]
        for sign in (-1,1):
            r72 = {w for w in range(72) if sign*pow(w,n,72)%72 in at72}
            rules = {72:r72}
            key = f"{n}:{label}:{d}:{i2}:{sign}"
            stages = cooked["field_stages"][key]
            assert [stage[0] for stage in stages] == [72, *row_primes], ("stage coverage", key)
            assert stages[0] == [72, len(positive_bases(bases, rules))], ("initial count", key)
            for step,q in enumerate(row_primes,1):
                rules[q] = allowed_residues(fields[q],n,label,d,sign,q)
                rule_count += 1
                if step <= 3:
                    assert stages[step][1] == len(positive_bases(bases, rules)), ("early count", key, q)
            listed[key] = positive_bases(bases, rules)
            assert stages[-1] == [row_primes[-1], len(listed[key])], ("final count", key)
            row_counts[n] += 1
    assert cooked["field_stages"].keys() == listed.keys(), "signed stage rows"
    assert cooked["lists"] == listed and cooked["field_checks"] == rule_count

    intervals = {n: {"lower": bases.start, "upper": bases.stop - 1, "rows": row_counts[n]}
                 for n, bases in domains.items()}
    combinations = sum(len(bases) * row_counts[n] for n, bases in domains.items())
    if not args.pilot:
        assert intervals == {22: {"lower": 2, "upper": 912838, "rows": 66},
                             26: {"lower": 2, "upper": 18089, "rows": 32}}, "full signed intervals"
        assert combinations == 60826058, "full row/base combination count"
    coverage = {"through": through, "intervals": intervals, "row_base_combinations": combinations}
    print(json.dumps({"exponents": exponents, "base_caps": {n: row["upper"] for n, row in intervals.items()},
                      "field_checks": rule_count, "lists": listed, "coverage": coverage,
                      "nonempty": sum(bool(v) for v in listed.values())}, sort_keys=True))


if __name__=="__main__":
    main()
