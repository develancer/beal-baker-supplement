"""Reconstruct every exact solution for the modular survivors at a fixed N,b."""
import collections
import json
import sys
from pathlib import Path
from math import gcd


def root_monotone(f, lo, hi, increasing):
    """The input bounds are inclusive and f is strictly monotone there."""
    while lo<=hi:
        mid=(lo+hi)//2
        value=f(mid)
        if value==0:
            return mid
        if (value<0)==increasing:
            lo=mid+1
        else:
            hi=mid-1
    return None


def floor_fifth(n):
    lo, hi=0,1<<(1+(n.bit_length()+4)//5)
    while hi-lo>1:
        m=(lo+hi)//2
        if m**5<=n:
            lo=m
        else:
            hi=m
    return lo


def recover(n,b,signs):
    assert b>0 and n%b==0 and 1<=signs<=3
    k=n//b
    target=k**3
    p=b**11
    hit=[]
    def record(total,a):
        if a is None or k%a:
            return
        c=k//a
        powers=[a**5,p,c**3]
        assert a*b*c==n and sum(powers)==2*powers[total]
        hit.append((total,a,b,c))

    if signs&1:
        record(2,root_monotone(lambda a:a**8+p*a**3-target,1,k,True))
        # The fifth-total polynomial is negative below a^5=p and strictly
        # increasing beyond it, so its sign crosses at most once.
        record(0,root_monotone(lambda a:a**8-p*a**3-target,floor_fifth(p)+1,k,True))
    if signs&2:
        f=lambda a:a**8-p*a**3+target
        turn=floor_fifth(3*p//8)
        record(1,root_monotone(f,1,min(turn,k),False))
        record(1,root_monotone(f,max(1,turn+1),k,True))
    return sorted(hit)


def pilot():
    for n in range(1,201):
        for b in range(1,n+1):
            if n%b:
                continue
            direct=[]
            for a in range(1,n//b+1):
                if (n//b)%a:
                    continue
                c=n//(a*b)
                p=[a**5,b**11,c**3]
                direct.extend((j,a,b,c) for j in range(3) if 2*p[j]==sum(p))
            assert recover(n,b,3)==sorted(direct)
    for total,(a,b,c) in enumerate(((2**20,2**9,2**33),(2**24,2**11,2**40),(2**22,2**10,2**37))):
        signs=(1,2,1)[total]
        expected=(total,a,b,c)
        assert expected in recover(a*b*c,b,signs)
        assert expected not in recover(a*b*c,b,3^signs)
    print("PASS exact positive and negative sign handling, all three placements; literal comparison 1 <= N <= 200")


def aggregate(supports,batches,target):
    numbers={}
    with open(supports) as f:
        for line in f:
            i,n,*fac=map(int,line.split())
            numbers[i]=n
    all_rows={}
    modular=collections.defaultdict(list)
    for filename in batches:
        with open(filename) as f:
            last=None
            for line in f:
                last=line.strip().split()
                if last[0]=="R":
                    i,n,count,bmax,plus,minus=map(int,last[1:])
                    assert i not in all_rows and numbers[i]==n
                    all_rows[i]=(n,count,bmax,plus,minus)
                elif last[0]=="C":
                    i,b,signs=map(int,last[1:])
                    assert n_checked_b(numbers[i],b)
                    modular[i].append((b,signs))
                else:
                    assert last[0]=="PASS"
            assert last and last[0]=="PASS"
    assert all_rows.keys()==numbers.keys()
    exact=[]
    for i,cases in modular.items():
        assert len({b for b,_ in cases})==len(cases)
        for b,signs in cases:
            for total,a,b,c in recover(numbers[i],b,signs):
                assert gcd(a,b)==gcd(a,c)==gcd(b,c)==1
                exact.append((numbers[i],total,a,b,c))
    for i,(n,count,bmax,plus,minus) in all_rows.items():
        cases=modular[i]
        assert 1<=bmax and n_checked_b(n,bmax)
        assert plus==sum(bool(s&1) for _,s in cases)
        assert minus==sum(bool(s&2) for _,s in cases)
    rows=sorted(all_rows.items(),key=lambda item:item[1][0])
    with open(target/'census.tsv','x') as out:
        print('id','N','divisors','max_b','positive_B_survivors','negative_B_survivors',sep='\t',file=out)
        for i,row in rows:
            print(i,*row,sep='\t',file=out)
    result={'support_count':len(rows),'divisors':sum(r[1] for _,r in rows),
            'min_divisors':min(r[1] for _,r in rows),'max_divisors':max(r[1] for _,r in rows),
            'N_min':min(numbers.values()),'N_max':max(numbers.values()),'largest_b':max(r[2] for _,r in rows),
            'positive_B_survivors':sum(r[3] for _,r in rows),'negative_B_survivors':sum(r[4] for _,r in rows),
            'solutions':exact}
    (target/'result.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))
    print("PASS")


def n_checked_b(n,b):
    return b>0 and n%b==0 and b**11 < 1<<273


if __name__=='__main__':
    if sys.argv[1]=='pilot':
        pilot()
    elif sys.argv[1]=='aggregate':
        dest=Path(sys.argv[2])
        aggregate(dest/'supports.tsv',sorted(dest.glob('batch-*.stdout')),dest)
    else:
        raise ValueError("pass pilot or aggregate")
