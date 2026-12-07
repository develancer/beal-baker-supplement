"""Verify outward root witnesses and all six upper bounds using exact rational inequalities."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
from pathlib import Path
import subprocess
import sys
import gmpy2 as gmp
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from census import check_contexts


def check_context(arg):
    c,binary=arg;num,den=c['Q'];q=gmp.mpq(num,den);request=''.join(f'{num} {den} {n}\n' for n in range(1,c['Nmax']+1))
    p=subprocess.run([binary,'--witness'],text=True,input=request,stdout=subprocess.PIPE,check=True);rows=p.stdout.splitlines();assert len(rows)==len(c['bounds'])
    comparisons = 0
    for N,(raw,B) in enumerate(zip(rows,c['bounds'],strict=True),1):
        n,*witness=map(int,raw.split());assert n==N and len(witness)==12
        for m,(b,j) in enumerate(zip(witness[::2],witness[1::2]),1):
            assert 0<=b<=192 and 0<j<=1<<b
            L=q*j/(7<<b);V=(q-m*L)/(7-m);assert 0<L<=V and L**m*V**(7-m)<=N*N
            for k,upper in zip((-2,-1,3,4,5,6),B,strict=True):
                scale=N**(-k) if k<0 else 1;target=upper+1
                if k%2==0:
                    assert scale*(m*L**(k//2)+(7-m)*V**(k//2))<target
                else:
                    a=scale*m*L**((k-1)//2);b1=scale*(7-m)*V**((k-1)//2);u=a*a*L;v=b1*b1*V;rest=target*target-u-v
                    assert target>0 and rest>0 and rest*rest>4*u*v
                comparisons += 1
    print('Independent rational inequalities',c['id'],len(rows),flush=True)
    return comparisons


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('work',type=Path);parser.add_argument('--jobs',type=int,default=3);args=parser.parse_args();assert __debug__ and args.jobs>0
    with gzip.open(HERE.parent/'parameters.json.gz', 'rt') as stream:
        data = json.load(stream)
    check_contexts(data)
    binary = args.work.resolve() / 'moments'
    assert binary.is_file()
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        counts = list(pool.map(check_context, [(c, str(binary)) for c in data['contexts']]))
    assert counts == [36 * context['Nmax'] for context in data['contexts']]
    total = sum(counts)
    assert total == 6_234_300
    print(f'All {total} scaled envelope comparisons hold.')
if __name__=='__main__':main()
