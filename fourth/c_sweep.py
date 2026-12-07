"""Signed CRT search for the conductor-864c1 row above 2^42."""
import argparse
from bisect import bisect_left, bisect_right
from collections import defaultdict
from fractions import Fraction
import json
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
TABLES=run_path(str(HERE/"prime_tables.py"))
LOG=run_path(str(HERE/"log_interval.py"))["logs"]
LOWER_C_BITS = 42
UPPER_HEIGHT_BITS = 537
LOSS_CAP = 7
K_RANGE = (40, 46)
SUPPORT_SIZES = (5, 6)


def trace_primes():
    composites = {q for p in range(2, 16) for q in range(p*p, 230, p)}
    return set(range(5, 230)) - composites


def trace_mask(q, name="864c1", d=2):
    """Enumerate all (u^2,v) over F_q. General j has two quadratic twists."""
    field=TABLES["Field"](q)
    target=field.target(name)
    trin={}
    for j in range(q):
        if j==0 or (1728-j)%q==0:
            continue
        m=j*pow(1728-j,-1,q)%q
        trin[j]=field.trace(3*m,2*m)
    if q!=11:
        node_ok=((field.y_solutions[-3*d%q]-1)*(q+1)-target)%11==0
    else:
        # The split Tate quotient has trace 1 on the unramified line.
        node_ok=((field.y_solutions[-3*d%q]-1)*target-1)%11==0
    good=set()
    axes={}
    for a in [0,*field.squares]:
        for v in range(q):
            W=(a*a+v**3)%q
            if W==0:
                continue
            A,B=3*d*d*v%q,-2*d**3*a%q
            if A*B==0:
                if (A,B) not in axes:
                    axes[A,B]=field.trace(A,B)
                t=axes[A,B]
            else:
                j=1728*(v**3)*pow(W,-1,q)%q
                # For A0=3m,B0=2m, the twist sign is chi((B/A)/(B0/A0)).
                twist_ratio=3*B*pow(2*A,-1,q)%q
                t=trin[j]*(field.y_solutions[twist_ratio]-1)
            if (t-target)%11==0:
                good.add(W)
    mask={c for c in range(1,q) if pow(c,11,q) in good}
    return mask|({0} if node_ok else set())


def check_height_handoff(report):
    row = report["11:864c1:2"]
    placements = row["placements"]
    first_excluded = row["first_excluded_k"]
    assert first_excluded == 58
    assert [entry["summands"] for entry in placements] == [[3, 4], [3, 11], [4, 11]]
    for entry in placements:
        assert entry["height_floor_exponent"] == 11 * LOWER_C_BITS
        assert entry["strict_height_cap_exponent"] <= UPPER_HEIGHT_BITS
        assert entry["checked_counts"] == sum(range(1, first_excluded - 2))
        counts = [[k, 5 if k <= 42 else 6] for k in range(40, 47)]
        if entry["summands"] == [4, 11]:
            counts.insert(3, [43, 5])
        assert entry["surviving_counts"] == counts, "Incomplete 864c1 height and support handoff."
        assert entry["strict_loss_cap"] == LOSS_CAP
        log_loss_upper = Fraction(entry["maximum_log_loss_upper_ceiling_millionths"], 10**6)
        assert log_loss_upper < LOG(LOSS_CAP)[0], "864c1 loss exceeds the certified bound"


def data(cap):
    masks,traces,scalars=TABLES["regenerate"]()
    # Relax the scalar support at c=0. The simpler trace pool contains all
    # allowed prime factors; failing the later tests on this larger set suffices.
    pool=[q for q,mask in masks["11:864c1:2"] if q not in (2,3,11) and mask&4]
    assert pool[:4]==[37,67,317,347]
    assert pool[0] >= LOSS_CAP, "the loss bound must force c to be squarefree"
    largest=cap//prod(pool[:min(SUPPORT_SIZES)-1])
    assert largest==1820001
    sieve=bytearray([1])*(largest+1)
    sieve[:2]=bytes(2)
    for p in range(2,isqrt(largest)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((largest-p*p)//p+1)
    pool += [p for p in range(2004,largest+1) if sieve[p]]
    assert len(pool)==136176
    rules={}
    for q in TABLES["primes_through"](229):
        if q>=5:
            rules[q]=trace_mask(q)
    assert rules.pop(13)=={3}
    for (row,q),(can_zero,classes) in scalars.items():
        if row!=3:
            continue
        exp=(q-1)//gcd(q-1,12)
        marks={entry[3] for entry in classes}
        allowed={n for n in range(1,q) if pow(n,exp,q) in marks}
        if can_zero:
            allowed.add(0)
        rules[q]=allowed & rules.get(q,allowed)
    return pool,sorted(rules.items(),key=lambda z:(Fraction(len(z[1]),z[0]),z[0]))


def search(pool, rules, support_size, min_base, max_base):
    modulus = 16 * 13
    combined = next(k for k in range(modulus) if k % 16 == 9 and k % 13 == 3)
    residue_primes = defaultdict(list)
    for prime in pool:
        assert gcd(prime, modulus) == 1
        residue_primes[prime % modulus].append(prime)
    prefixes, magnitudes = 0, 0
    merged_counts = {1: 0, -1: 0}
    tested_counts = [0] * len(rules)
    accepted_counts = [0] * len(rules)
    survivors = []

    def last_prime(prefix, factors, minimum_prime):
        nonlocal prefixes, magnitudes
        first = max(minimum_prime, min_base // prefix + 1)
        last = max_base // prefix
        prefixes += 1
        magnitudes += max(0, bisect_right(pool, last) - bisect_left(pool, first))
        if first > last:
            return
        remaining_residue = combined * pow(prefix, -1, modulus) % modulus
        for sign in (-1, 1):
            candidates = residue_primes[sign * remaining_residue % modulus]
            lo, hi = bisect_left(candidates, first), bisect_right(candidates, last)
            for factor in candidates[lo:hi]:
                merged_counts[sign] += 1
                signed = sign * prefix * factor
                for j, (mod, allowed) in enumerate(rules):
                    tested_counts[j] += 1
                    if signed % mod not in allowed:
                        break
                    accepted_counts[j] += 1
                else:
                    survivors.append((signed, [*factors, factor]))

    def prefixes_of_size(start, remaining, prefix, factors):
        if remaining == 0:
            last_prime(prefix, factors, pool[start])
            return
        for index in range(start, len(pool) - remaining):
            lower = prefix
            for next_factor in pool[index:index + remaining + 1]:
                lower *= next_factor
            if lower > max_base:
                break
            first_factor = pool[index]
            prefixes_of_size(index + 1, remaining - 1, prefix * first_factor, [*factors, first_factor])

    prefixes_of_size(0, support_size - 1, 1, [])
    merged = sum(merged_counts.values())
    assert tested_counts == [merged, *accepted_counts[:-1]], "Incomplete upper 864c1 filter traversal."
    return {'prefixes': prefixes, 'magnitudes': magnitudes, 'merged': merged,
            'merged_by_sign': {'positive': merged_counts[1], 'negative': merged_counts[-1]},
            'tested': tested_counts, 'passes': accepted_counts, 'survivors': sorted(survivors)}



def main():
    if not __debug__:
        raise SystemExit("Run this checker with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--heights", type=Path,
                        help="use the output just obtained from height.py (default: run height.py)")
    args = parser.parse_args()
    report = args.heights.read_bytes() if args.heights else subprocess.check_output(
        [sys.executable, "-I", "-B", str(HERE/"height.py")])
    check_height_handoff(json.loads(report))
    cap=496291755936646
    assert cap**11<2**UPPER_HEIGHT_BITS<=(cap+1)**11
    primes,rules=data(cap)
    filter_primes = [q for q, _ in rules]
    required = trace_primes() - {13} | {577}
    assert len(filter_primes) == len(required) and set(filter_primes) == required, (
        "Incomplete upper 864c1 prime filter roster.")
    results=[search(primes,rules,r,1<<LOWER_C_BITS,cap) for r in SUPPORT_SIZES]
    assert [r["magnitudes"] for r in results]==[505547781,12537]
    sign_counts = [r["merged_by_sign"] for r in results]
    assert sign_counts == [{"positive": 5_266_781, "negative": 5_265_862},
                           {"positive": 131, "negative": 137}], f"Wrong signed CRT counts: {sign_counts}"
    # For q>2003 the pool accepted every prime. Test the actual prime
    # factors of the only surviving signed product against the Frey node.
    survivors=[(value,factors) for result in results for value,factors in result["survivors"]]
    assert survivors==[(490039210732009,[37,67,3067,6761,9533])]
    witnesses=[]
    for value,factors in survivors:
        assert prod(factors)==abs(value)
        for q in factors:
            field=TABLES["Field"](q)
            target=field.target("864c1")
            nodal=(field.y_solutions[-6%q]-1)*(q+1)
            if (nodal-target)%11:
                witnesses.append((value,q,target,nodal))
                break
        else:
            raise AssertionError("all prime factors survived")
    scope = {"height_floor_exponent": 11 * LOWER_C_BITS, "height_cap_exponent": UPPER_HEIGHT_BITS,
             "strict_loss_cap": LOSS_CAP, "k_range": K_RANGE, "support_sizes": SUPPORT_SIZES}
    print(json.dumps({"scope": scope, "filter_primes": filter_primes,
                      "product_search": results, "nodal_rejections": witnesses}))


if __name__=="__main__":
    main()
