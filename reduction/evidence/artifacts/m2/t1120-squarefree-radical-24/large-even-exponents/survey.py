"""Directly enumerate the original exponent triples and two even-exponent base intervals."""

import argparse
from itertools import combinations_with_replacement, permutations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "fourth-cube-cartans"
bank = run_path(str(PRIOR/"bank.py"))


def has_marks(exponents, marks):
    return any(all(n%d==0 for n,d in zip(order,marks,strict=True))
               for order in permutations(exponents))


def original_exponents():
    elementary = ((3,4,5),(3,4,7),(3,5,5),(4,5,5),(3,7,7))
    high_primes = [p for p in range(17,152) if bank["prime"](p)]
    result = []
    for a,b,c in combinations_with_replacement(range(3,152),3):
        if 18*(a*b+a*c+b*c)<=11*a*b*c:
            continue
        es = (a,b,c)
        if sum(e%3==0 for e in es)>=2 or sum(e%4==0 for e in es)>=2:
            continue
        if any(has_marks(es,marks) for marks in elementary):
            continue
        if any(has_marks(es,(3,4,p)) for p in high_primes):
            continue
        result.append(list(es))
    return result


def field_classes(field, original_exponent, label, d, sign, labels, q):
    chi, class_of, trace_sets, targets = field
    p = original_exponent//2
    ap = targets[labels.index(label)]
    allowed = {w for w, traces in trace_sets.items() if any((chi[d%q]*t-ap)%p==0 for t in traces)}
    if (chi[(-3*d)%q]*(q+1)-ap)%p==0:
        allowed.add(0)
    return {w for w in range(q) if class_of[(sign*pow(w,original_exponent,q))%q] in allowed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through",type=int,default=1009)
    parser.add_argument("--cap",type=int)
    args = parser.parse_args()
    assert 17<=args.through<=1009
    source = run_path(str(bank["TABLES"]))
    labels = source["LABELS"]
    roster = bank["input_rows"](source,(11,13))
    caps = {2*p:bank["bounded_root"](2**198-1,2*p-12) for p in (11,13)}
    qs = [q for q in range(5,args.through+1) if bank["prime"](q)]
    fields = {q:bank["orbit_spectrum"](q,source["MODELS"]) for q in qs}
    rule_count = 0
    lists = {}
    stages = {}
    for (p,label,d,i2),values in sorted(roster.items()):
        n = 2*p
        bound = min(args.cap,caps[n]) if args.cap is not None else caps[n]
        for sign in (-1,1):
            key = f"{n}:{label}:{d}:{i2}:{sign}"
            r72 = {r for r in range(72) if (sign*pow(r,n,72))%72 in values}
            candidates = [b for b in range(2,bound+1) if b%72 in r72]
            counts = [[72,len(candidates)]]
            for q in qs:
                if q==p:
                    continue
                valid = field_classes(fields[q],n,label,d,sign,labels,q)
                candidates = [w for w in candidates if w%q in valid]
                counts.append([q,len(candidates)])
                rule_count += 1
            stages[key] = counts
            lists[key] = candidates
    result = {"exponents":original_exponents(),"base_caps":caps,"through":args.through,"pilot_cap":args.cap,
              "field_checks":rule_count,"lists":lists,"field_stages":stages}
    print(json.dumps(result,sort_keys=True))


if __name__=="__main__":
    main()
