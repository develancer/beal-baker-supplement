"""Bound the strict Baker envelope for each three-base Frobenius support."""

import argparse
from fractions import Fraction as Q
from itertools import accumulate
import json
from math import factorial
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
logs = run_path(str(HERE.parent.parent/'t1104-mixed-radicals/thirtytwo/cutoffs.py'))['logs']
root = run_path(str(HERE.parent/'fourth-cube-cartans/bank.py'))['bounded_root']


def height_caps(p, allowed):
    sigma = Q(1,3)+Q(1,4)+Q(1,p)
    slope = 1/sigma-1
    support = [None,*[logs(v) for v in accumulate(allowed, lambda a,b:a*b)]]
    pairs = ((3,4),(3,p),(4,p))

    def ceiling(i,j):
        left,right = logs(Q(j,i+j)),logs(Q(i,i+j))
        return tuple(a/i+b/j for a,b in zip(left,right,strict=True))

    def bracket(k, shift, h):
        cross = [m + sigma*h*l for m,l in zip(shift,logs(2),strict=True)]
        low,high = [max(pk,tx,k/slope) for pk,tx in zip(support[k],cross,strict=True)]
        gamma = logs(Q(6,5*factorial(k)))
        return (gamma[0]+shift[0]/sigma-slope*high+k*logs(low)[0],
                gamma[1]+shift[1]/sigma-slope*low+k*logs(high)[1])

    maximum = ceiling(4,p)
    cutoff = None
    for k in range(1,len(allowed)):
        lo,hi = bracket(k,maximum,0)
        if lo > 0:
            continue
        assert hi < 0
        a = ((slope-k/support[k][0])*1000).__floor__()
        assert a == ((slope-k/support[k][1])*1000).__floor__()
        q = allowed[k]
        low_logq, high_logq = logs(q)
        comparison = logs(high_logq)[1] < Q(a,1000)*low_logq
        decreasing = Q(a,1000)*low_logq > 1
        if comparison and decreasing:
            cutoff = [k,q,a]
            break
    assert cutoff is not None, p

    charts = []
    for i,j in pairs:
        shift = ceiling(i,j)
        def working(h):
            signs = []
            for k in range(1,cutoff[0]):
                lo,hi = bracket(k,shift,h)
                assert lo > 0 or hi < 0, (i,j,h,k,lo,hi)
                if lo > 0:
                    signs.append(k)
            return signs

        low,high = 0,1024
        assert not working(high) and working(low)
        while high-low>1:
            mid = (low+high)//2
            if working(mid):
                low=mid
            else:
                high=mid
        charts.append([i,j,high,root(2**high-1,p),working(120)])
    return {'tail':cutoff,'charts':charts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table',type=Path)
    args = parser.parse_args()
    assert __debug__
    table = json.loads(args.table.read_bytes())
    assert table['through']==2003
    rows = {key:height_caps(int(key.split(':',1)[0]),[q for q,bits in cells if bits])
            for key,cells in table['rows'].items()}
    print(json.dumps({'rows':rows},sort_keys=True,separators=(',',':')))


if __name__ == '__main__':
    main()
