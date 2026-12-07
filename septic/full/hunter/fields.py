"""Check every roster occurrence against its field discriminant and all local models."""
import argparse
import collections
import gzip
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import checker_local as local
from census import REFERENCE_ROSTERS


def load_roster(path):
    grouped = collections.defaultdict(set)
    digest = sha256()
    with (gzip.open(path, 'rb') if path.suffix == '.gz' else path.open('rb')) as stream:
        for line in stream:
            digest.update(line)
            job,*coef=map(int,line.split()); a,b,c=map(int,str(job)); assert a in (2,4,6) and b in (4,6) and c in (5,7) and len(coef)==7
            grouped[tuple([1]+coef)].add(-3**a*5**b*7**c)
    if digest.hexdigest() != REFERENCE_ROSTERS['full']:
        raise ValueError('incomplete or changed full Hunter coefficient roster')
    return grouped


def poly(c): return 'Pol('+str(list(c))+')'


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--roster',type=Path,default=HERE/'reference-roster.txt.gz'); parser.add_argument('--gp',default='gp'); args=parser.parse_args(); assert __debug__
    with gzip.open(HERE/'local-tests.json.gz','rt') as s: records=json.load(s)
    models=json.loads((HERE/'models.json').read_text()); fields={m['id']:local.LocalField(m) for m in models['components']}
    reps=[];good=[]
    for i,r in enumerate(records):
        local.verify_local_record(r,r['id'],r['coefficients_desc'],models,fields); reps.append(poly(r['coefficients_desc']))
        if not r['obstructions']: good.append(i+1)
    assert len(records)==19 and len(good)==7
    print('Local root trees and determinant tests: 19 classes, 7 locally admissible.',flush=True)
    targets=['x^7-'+str(5*3**a) for a in range(1,7)]+['x^7-483*x^2+3955*x-3945']
    grouped=load_roster(args.roster)
    # nfdisc computes the maximal-order discriminant unconditionally.  An explicit
    # embedding certifies every positive equivalence decision between degree-seven fields.
    source=['default(parisizemax,1024*1024*1024);default(factor_proven,1);',
        'must(c,msg)=if(!c,error(msg));',
        'embed(f,g)={my(h=nfisincl(f,g,1)); if(!h,return(0));must(subst(f,x,Mod(h,g))==0,"embedding identity");return(1);}',
        'R=['+','.join(reps)+'];T=['+','.join(targets)+'];G='+str(good)+';',
        'for(i=1,#R,must(polisirreducible(R[i]),"class reducible"));for(i=1,#T,must(polisirreducible(T[i]),"target reducible"));',
        'for(i=1,#R,must(polsturm(R[i])==1,"class signature"));for(i=1,#T,must(polsturm(T[i])==1,"target signature"));',
        'print("SIGNATURES ",#R," ",#T);',
        'for(i=1,#G,must(sum(j=1,#T,embed(R[G[i]],T[j]))>=1,"missing target"));',
        'fielddisc(f)={my(delta=abs(poldisc(f)),fa=factor(delta),ps=Vec(fa[,1]));must(prod(k=1,#ps,ps[k]^fa[k,2])==delta,"entire index support");for(k=1,#ps,must(isprime(ps[k]),"unproved prime"));return(nfdisc([f,ps]));}',
        'D=apply(fielddisc,R);nn=0;ii=0;qq=0;',
        'test(f,ds)={my(d);nn++;if(!polisirreducible(f),return());ii++;d=fielddisc(f);if(!setsearch(ds,d),return());qq++;for(j=1,#R,if(D[j]==d&&embed(R[j],f),return()));error("class omitted ",f);}',
    ]
    source += ['test('+poly(f)+','+str(sorted(ds))+');' for f,ds in grouped.items()]
    source += ['print("COUNTS ",nn," ",ii," ",qq);','quit(0)']
    p=subprocess.run([args.gp,'-q','-f'],input='\n'.join(source)+'\n',text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
    errors=[line for line in p.stderr.splitlines() if 'new maximum stack size' not in line]
    if errors: raise RuntimeError('\n'.join(errors[:20]))
    assert p.stdout.splitlines()==['SIGNATURES 19 7', 'COUNTS 42059 41360 293']
    print(p.stdout.strip())
    print('Every locally admissible field embeds into one of the seven displayed representatives.')

if __name__=='__main__': main()
