#!/usr/bin/env python3
"""Regenerate the literal high-height exclusions from their exact outer bounds.

For each radical and unitary eleventh-base divisor, find the possible
opposite bases by integer bisection. No archived search domain is read.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import factorial, gcd, isqrt, prod
import json
import subprocess
import sys

from domain.inputs import LITERAL_ENDPOINTS, squarefree_rows
from verify import HERE, require


def primes_through(n):
    sieve=bytearray(b"\x01")*(n+1)
    sieve[:2]=b"\x00\x00"
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\x00"*(((n-p*p)//p)+1)
    return [p for p in range(2,n+1) if sieve[p]]


def supports(k, ceiling, prefix, primes):
    """Primes are sorted. Each recursive list has exactly one continuation path."""
    prefix=tuple(prefix)
    require(prefix==tuple(sorted(set(prefix))) and len(prefix)<=k and set(prefix)<=set(primes),"prime prefix")
    def extend(start, factors, value):
        missing=k-len(factors)
        if not missing:
            if value<=ceiling:
                yield factors
            return
        for i in range(start,len(primes)-missing+1):
            if value*prod(primes[i:i+missing])>ceiling:
                break
            yield from extend(i+1,(*factors,primes[i]),value*primes[i])
    yield from extend(primes.index(prefix[-1])+1 if prefix else 0,prefix,prod(prefix))


def allocations(factors,D,bcap,exponents,lower,upper):
    """Assign each prime power of D*R in full to exactly one of a,b,c."""
    if D not in (1,*factors):
        return
    atoms=[p*(p if p==D else 1) for p in factors]
    ea,eb,ec=exponents
    # Assigning large primes first strengthens the elementary height pruning.
    atoms.reverse()
    def assign(i,a,b,c):
        if b>bcap or a**ea>upper or b**eb>upper or c**ec>upper:
            return
        if i==len(atoms):
            values=(a**ea,b**eb,c**ec)
            height=max(values)
            if min(a,b,c)>1 and sum(values)==2*height and lower<height:
                yield a,b,c,height
            return
        p=atoms[i]
        yield from assign(i+1,p*a,b,c)
        yield from assign(i+1,a,p*b,c)
        yield from assign(i+1,a,b,p*c)
    yield from assign(0,1,1,1)


def first_nonnegative(lo, hi, value):
    """Find the first nonnegative value when its sign changes at most once."""
    end = hi + 1
    while lo < end:
        mid = (lo + end) // 2
        if value(mid) < 0:
            lo = mid + 1
        else:
            end = mid
    return lo


def opposite_roots(cofactor, powered_pivot, ae, ce, lo, hi):
    """Enumerate positive a with (a^ae, b^be, (cofactor/a)^ce) a sum."""
    if lo > hi:
        return set()
    constant = cofactor ** ce
    total_degree = ae + ce

    def central(a):
        return a**total_degree - powered_pivot * a**ce + constant

    # The derivative of the central polynomial changes sign at most once.
    # For integers strictly below the cut the polynomial decreases. From
    # the cut onwards it increases. A nonintegral turning point lies in
    # the gap between the two intervals.
    cut = first_nonnegative(
        lo, hi, lambda a: total_degree * a**ae - ce * powered_pivot
    )
    intervals = (
        (lo, cut - 1, lambda a: -central(a)),
        (cut, hi, central),
        (lo, hi, lambda a: central(a) - 2 * constant),
        (lo, hi, lambda a: a**total_degree + powered_pivot * a**ce - constant),
    )
    roots = set()
    for left, right, score in intervals:
        if left <= right and score(left) <= 0 <= score(right):
            root = first_nonnegative(left, right, score)
            if score(root) == 0:
                roots.add(root)
    return roots


def unitary_pivots(atoms, cap):
    def extend(start, value):
        for i in range(start, len(atoms)):
            pivot = value * atoms[i]
            if pivot > cap:
                break
            yield pivot
            yield from extend(i + 1, pivot)

    return extend(0, 1)


@lru_cache(maxsize=32)
def power_caps(exponents, upper):
    caps = []
    for exponent in exponents:
        limit = 1 << ((upper.bit_length() + exponent - 1) // exponent)
        caps.append(first_nonnegative(1, limit, lambda n: n**exponent - upper - 1) - 1)
    return tuple(caps)


def root_allocations(factors, loss, bcap, exponents, lower, upper, *, on_pivot=None):
    if loss not in (1, *factors):
        return
    atoms = sorted(p * p if p == loss else p for p in factors)
    product = prod(atoms)
    ae, be, ce = exponents
    a_cap, b_cap, c_cap = power_caps(exponents, upper)
    for b in unitary_pivots(atoms, min(bcap, b_cap)):
        if on_pivot is not None:
            on_pivot(b)
        cofactor = product // b
        lo = max(2, (cofactor + c_cap - 1) // c_cap)
        hi = min(a_cap, cofactor // 2)
        for a in sorted(opposite_roots(cofactor, b**be, ae, ce, lo, hi)):
            c, remainder = divmod(cofactor, a)
            if remainder or gcd(a, c) != 1:
                continue
            values = (a**ae, b**be, c**ce)
            height = max(values)
            if lower < height <= upper and sum(values) == 2 * height:
                yield a, b, c, height


def high_rows():
    return [(1, k) for k in range(33, 24, -1)] + [
        (2, k) for k in range(29, 24, -1)
    ] + [(3, 26), (3, 25)]


def parameters(D,k):
    small=primes_through(151)
    P=prod(small[:k])
    require((D, k) in high_rows(), "unknown row")
    if D==1 and k<=30:
        records=[r for r in squarefree_rows() if r["k"]==k]
        require(len(records)==3,"squarefree row")
        return (max(r["radical_thousandths"] for r in records)*P-1)//1000,max(r["b_cap"] for r in records),max(r["height_exponent"] for r in records)
    if D==2:
        table=json.loads(LITERAL_ENDPOINTS.read_bytes())
        return (max(table["D2_radical_thousandths"][str(k)])*P-1)//1000,table["D2_b_inclusive"][str(k)],290
    if D==3:
        return (4 if k==25 else 2)*P,2**20-1,219
    if k==31:
        return 81*P//10,2**24-1,264
    if k==32:
        return 61*P//20,2**25,273
    # The five allowed 33-prime supports fit below the proven first
    # excluded radical at the 32nd primorial times 151.
    return prod(small[:32])*151-1,2**27,290


def baker_possible(height,factors):
    """A positive upper enclosure is retained conservatively, including any tie."""
    import runpy
    if not hasattr(baker_possible,"logs"):
        cutoffs = HERE.parent / "reduction/inputs/bounds/cutoffs.py"
        baker_possible.logs = runpy.run_path(str(cutoffs))["logs"]
    R=prod(factors)
    k=len(factors)
    return height<Fraction(6*R,5*factorial(k))*baker_possible.logs(R)[1]**k


def pilot():
    primes=primes_through(47)
    a=list(supports(3,350,(2,),primes))
    expected=[s for s in combinations(primes,3) if 2 in s and prod(s)<=350]
    require(a==expected,"prime product enumeration")
    rows=list(allocations((2,3,7),1,100,(2,1,1),0,100))
    require((2,3,7,7) in rows and (2,7,3,7) in rows,"known exact powers")
    for factors,loss,solution in (((2,3,5),1,(2,3,5,5)),((2,3,7),2,(4,3,7,7)),
                                  ((2,3,11),3,(9,2,11,11))):
        x=list(allocations(factors,loss,500,(1,1,1),0,500))
        require(solution in x,"known repeated-prime equality")
        require(all(a*b*c==prod(factors)*loss and gcd(a,b)*gcd(a,c)*gcd(b,c)==1
                    for a,b,c,_ in x),"unitary allocation")
    require(opposite_roots(15, 8, 1, 1, 2, 8) == {3, 5}, "two sides of the minimum")
    require(opposite_roots(16, 8, 1, 1, 2, 8) == {4}, "integer minimum is a root")
    for size in (3, 4):
        for factors in combinations(primes[:6], size):
            for loss in (1, *factors):
                for exponents, lower, upper in (
                    ((1, 1, 1), 0, 500), ((1, 1, 1), 5, 23),
                    ((2, 1, 3), 0, 5000), ((5, 11, 3), 1, 10**12),
                ):
                    args = factors, loss, 100, exponents, lower, upper
                    require(sorted(root_allocations(*args)) == sorted(allocations(*args)),
                            ("integer reconstruction versus allocations", args))
    print("Signed root reconstruction, allocations and prime-support enumeration passed",
          flush=True)


def search_row(D, k, prefix):
    radical_cap, bcap, h = parameters(D, k)
    smallest = primes_through(151)
    primes = primes_through(radical_cap // prod(smallest[:k-1]))
    prefix = tuple(prefix)
    require(prefix[0] == 2, "R must be even")
    exponents = (5, 11, 3)
    lower, upper = 2**201, 2**h
    bcap = min(bcap, power_caps(exponents, upper)[1])
    checked = visits = 0

    def tally_visit(_):
        nonlocal visits
        visits += 1

    for factors in supports(k, radical_cap, prefix, primes):
        checked += 1
        for a, b, c, height in root_allocations(
            factors, D, bcap, exponents, lower, upper, on_pivot=tally_visit
        ):
            if baker_possible(height, factors):
                raise ArithmeticError(("candidate in conservative enclosure", a, b, c,
                                       height, D, k))
    whole_row = prefix == (2,)
    if whole_row and (D, k) == (1, 33):
        require((checked, visits) == (5, 1_233_929), "complete (1,33) reference visit count")
    scope = "complete even-radical row" if whole_row else f"restricted to prefix {list(prefix)}"
    print(f"Exhausted {checked:,} radicals and {visits:,} nonunit pivot visits "
          f"through b <= {bcap:,} in row ({D},{k}), {scope}", flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    selection = p.add_mutually_exclusive_group()
    selection.add_argument("--row", nargs=2, type=int, metavar=("D", "K"))
    selection.add_argument("--all", action="store_true", help="regenerate all 16 high rows")
    p.add_argument("--prefix",nargs="+",type=int,default=[2],help="initial increasing prime factors, including 2")
    args=p.parse_args()
    if args.all and args.prefix != [2]:
        p.error("--all requires the complete even-radical domain")
    pilot()
    rows = high_rows() if args.all else [args.row] if args.row else []
    if rows:
        subprocess.run([sys.executable, "-B", HERE/"older.py", "--bounds-only"], check=True)
    for loss, count in rows:
        search_row(loss, count, args.prefix)
