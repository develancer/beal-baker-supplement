"""Check the exact geometry and witnesses of the unrestricted literal searches."""
import argparse
import json
from itertools import permutations
from math import gcd
from pathlib import Path
from runpy import run_path


def root(n, k):
    lo, hi = 0, 1
    while hi**k <= n:
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        middle = (lo+hi)//2
        if middle**k <= n:
            lo = middle
        else:
            hi = middle
    return lo


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def verify(table, q, h):
    cap = 2**h
    rows = table[str(q)]
    last = root(cap, 5)
    bmax = root(cap, q)
    totals = [0,0,0]
    for b in range(2, bmax+1):
        pivot = b**q
        counts = (max(0,root(cap-pivot,5)-1), max(0,last-root(pivot,5)),
                  max(0,root(pivot-1,5)-1))
        totals = [x+y for x,y in zip(totals,counts)]
    require(rows["inclusive_height_bits"] == h and rows["pivot_count"] == bmax-1 and
            rows["signed_pairs"] == totals, "inclusive chart bounds")
    triples = set()
    for entry in rows["records"]:
        i,j,k = entry["values"]
        require(0 < i <= j < k <= cap and i+j==k and gcd(i,j)>1, "value triple")
        found = []
        for x,y,z in set(permutations((i,j,k))):
            a,b,c = root(x,5),root(y,q),root(z,3)
            if (a**5,b**q,c**3) != (x,y,z):
                continue
            sign = (x+y,x-y,y-x).index(z)
            found.append([a,b,c,sign,gcd(a,b,c)])
        require(found and sorted(found)==sorted(entry["presentations"]), "literal presentations")
        triples.add((i,j,k))
    require(len(triples) == len(rows["records"]) == {13:10,14:2}[q], "distinct triple count")
    return triples


def compare_replay(work, replay, q, h, expected, signed_pairs, binary):
    upper = root(2**h,q)
    next_b = 2
    found = set()
    observed_pairs = [0,0,0]
    observed_brackets = [0,0,0]
    for name,args in replay["jobs"](False,"literal"):
        if args[:2] != [q,h]:
            continue
        first,last = args[-2:]
        require(first==next_b and first<last<=upper+1, "overlap or gap in replay intervals")
        path = replay["record_path"](work,name,args)
        data,binary = replay["completed_result"](path,name,args,binary)
        found.update(replay["classify"](name,args,data))
        observed_pairs = [a+b for a,b in zip(observed_pairs,data["signed_counts"],strict=True)]
        observed_brackets = [a+b for a,b in zip(observed_brackets,data["root_brackets"],strict=True)]
        next_b = last
    require(next_b==upper+1 and found==expected and observed_pairs==signed_pairs,
            "missing job, different complete literal list or different signed-pair count")
    print(f"q={q}: exact root brackets by placement {observed_brackets}")
    return binary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work",type=Path,help="also compare every pivot and hit to a completed powers.py literal replay")
    opts = parser.parse_args()
    here = Path(__file__).resolve().parent
    table = json.loads((here/"literal-census.json").read_bytes())
    replay = run_path(str(here/"powers.py")) if opts.work else None
    binary = None
    for q,h in ((13,178),(14,147)):
        triples = verify(table,q,h)
        if opts.work:
            binary = compare_replay(opts.work,replay,q,h,triples,table[str(q)]["signed_pairs"],binary)
        print(f"q={q}: {sum(table[str(q)]['signed_pairs']):,} signed pairs, {len(triples)} nonprimitive triples")
