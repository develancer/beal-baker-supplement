"""Recompute the trace, norm, signed evaluation and moment bounds exactly."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as Q
import gzip
import json
from math import isqrt
import os
from pathlib import Path
import shlex
import subprocess
HERE=Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('work',type=Path);p.add_argument('--prefix',type=Path);p.add_argument('--jobs',type=int,default=3);args=p.parse_args(); assert __debug__ and args.jobs>0
    work=args.work.resolve();work.mkdir(parents=True,exist_ok=True);binary=work/'moments';prefix=args.prefix
    flags=['-I'+str(prefix/'include'),'-L'+str(prefix/'lib'),'-Wl,-rpath,'+str(prefix/'lib')] if prefix else []
    subprocess.run(shlex.split(os.environ.get('CXX','c++'))+['-std=c++17','-O3']+flags+[str(HERE/'moments.cpp'),'-o',str(binary),'-lgmpxx','-lgmp'],check=True)
    data=json.load(gzip.open(HERE/'parameters.json.gz')); jobs={j['id']:j for j in data['jobs']}; contexts=data['contexts']; expected={(j['id'],t) for j in jobs.values() for t in j['trace_coefficient_values']}; assert expected=={(c['job_id'],c['tau']) for c in contexts} and len(contexts)==len(expected)==30
    def check(c):
        tau=c['tau']; d=-jobs[c['job_id']]['target_discriminant']; q=Q(*c['Q']); grid=1<<64; assert q*grid==(q*grid).__floor__()
        for b,greater in [(q,True),(q-Q(1,grid),False)]:
            v=b-Q(tau*tau,7);assert (v>=0 and 21*v**6>=64*d)==greater
        vals=[((q+2*r*tau+7*r*r)/7)**7 for r in (-1,0,1)]; assert [isqrt(v.numerator//v.denominator) for v in vals]==c['evaluation_bounds']; assert c['Nmax']==c['evaluation_bounds'][1]==len(c['bounds'])
        request=''.join(f'{q.numerator} {q.denominator} {n}\n' for n in range(1,c['Nmax']+1)); result=subprocess.run([str(binary)],input=request,text=True,stdout=subprocess.PIPE,check=True)
        rows=[list(map(int,l.split())) for l in result.stdout.splitlines()]; assert rows==[[n]+v for n,v in enumerate(c['bounds'],1)]
        print(c['id'],len(rows),flush=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:list(pool.map(check,contexts))
    print('All 173175 positive norms and 1039050 multiplicity cases recomputed exactly.')
if __name__=='__main__': main()
