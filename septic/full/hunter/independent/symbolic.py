#!/usr/bin/env python3
"""Derive the universal septic discriminant by exact trace-Hankel determinant.

Integer sparse polynomials use base64-packed exponent vectors. All products
have total weighted degree at most42, hence no exponent digit can carry.
The subset determinant recurrence is division free, with explicit permutation
inversion signs. No interpolation, resultant library or producer code is used.
"""
from pathlib import Path
import argparse,hashlib,json,time


def add_product(out,a,b,sign=1):
    for u,c in a.items():
        for v,d in b.items():
            key=u+v;out[key]=out.get(key,0)+sign*c*d


def exponents(k):return [(k>>(6*i))&63 for i in range(7)]


def derive():
    started=time.monotonic();s=[{0:7}]
    for k in range(1,13):
        out={}
        if k<=7:out[1<<(6*(k-1))]=-k
        for i in range(1,min(k-1,7)+1):
            shift=1<<(6*(i-1))
            for u,c in s[k-i].items():out[u+shift]=out.get(u+shift,0)-c
        s.append({u:c for u,c in out.items()if c})
    layer={0:{0:1}};counts=[]
    for row in range(7):
        nxt={}
        for mask,a in layer.items():
            for column in range(7):
                if mask>>column&1:continue
                out=nxt.setdefault(mask|(1<<column),{})
                sign=-1 if (mask>>(column+1)).bit_count()%2 else 1
                add_product(out,a,s[row+column],sign)
        layer={mask:{u:c for u,c in poly.items()if c}for mask,poly in nxt.items()}
        counts.append({'row':row,'states':len(layer),'terms':sum(map(len,layer.values()))})
    result=layer[127];terms=sorted([[exponents(u),c]for u,c in result.items()])
    support={(i,j)for i in range(8)for j in range(8)if 5*i+6*j<=42} - {(7,1)}
    assert len(support)==37
    assert all(sum((i+1)*e for i,e in enumerate(v))==42 for v,c in terms)
    assert {(e[4],e[5])for e,c in terms}<=support
    assert all(-(1<<63)<7*c<(1<<63)for e,c in terms)
    selected=lambda i,j:[(e,c)for e,c in terms if e[4]==i and e[5]==j]
    assert selected(7,0)==[([0,0,0,0,7,0,1],-4*5**5)]
    assert selected(0,7)==[([0,0,0,0,0,7,0],-6**6)]
    assert [(e,c)for e,c in terms if e[4]+e[5]==8]==[([0,0,0,0,6,2,0],5**5)]
    return terms,counts,time.monotonic()-started


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    import re
    terms,_,_=derive(); pattern=r"^ \{(-?\d+), \{([0-9,]+)\}\},$"
    lines=Path(__file__).with_name('check_universal.hpp').read_text().splitlines(); stored=[]
    for line in lines:
        m=re.fullmatch(pattern,line)
        if m: stored.append(([int(x) for x in m.group(2).split(',')],int(m.group(1))))
    assert stored==[(v,c) for v,c in terms] and len(terms)==1103
    print('All 1103 coefficients of the universal discriminant verified by the trace determinant.')
if __name__=='__main__': main()
