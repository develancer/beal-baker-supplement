"""Match all local product presentations with the branch formulas, including multiplicities."""
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    m=json.loads((HERE/'models.json').read_text()); found={p:set() for p in (2,3,5,7)}
    def key(q,r):return (tuple(q),tuple(tuple(v) for v in r))
    def f(*c):return key([0,1],[[x] for x in c])
    def pure(e,c):return f(-c,*([0]*(e-1)),1)
    def wild(e,a):return f(e,e*a,*([0]*(e-2)),1)
    def unram(q):return key(q,[[0]*len(q[:-1]),[1]+[0]*(len(q)-2)])
    Q=f(0,1)
    defs={c['id']:(c['p'],key(c['base_polynomial'],c['relative_polynomial'])) for c in m['components']}
    for a in m['algebras']:
        assert all(defs[name][0]==a['p'] for name in a['components']);found[a['p']].add(tuple(sorted(defs[name][1] for name in a['components'])))
    def product(*v):return tuple(sorted(v))
    assert found[2]=={product(Q,unram([1,1,1]),unram([1,1,0,0,1])),product(Q,unram([1,1,0,1]),unram([1,1,0,1]))}
    c1=key([1,0,1],[[3,0],[0,-3],[0,0],[1,0]]);c2=key([2,2,1],[[3,12],[30,18],[12,0],[1,0]])
    assert found[3]=={product(Q,c1),product(Q,c2),*(product(Q,f(-3*d,-6*d,-3*d,0,0,0,1)) for d in (-1,1)),product(pure(7,3)),product(Q,Q,pure(5,3)),product(Q,Q,pure(2,3),wild(3,1)),product(Q,Q,Q,pure(2,3),pure(2,-3))}
    sq=pure(2,10); assert found[5]=={product(Q,sq,pure(4,5)),product(Q,sq,pure(4,-5)),product(sq,wild(5,1)),product(sq,wild(5,4)),product(sq,sq,pure(3,5)),product(pure(7,5))}
    assert found[7]=={*(product(Q,pure(6,-7*a)) for a in (1,2,4)),*(product(wild(7,a)) for a in (1,2,4)),*(product(pure(4,7),pure(3,7*a)) for a in (1,2,4)),product(pure(5,7),pure(2,7))}
    for a,(c,k,d) in enumerate([(15,1,1),(45,1,1),(135,1,1),(75,4,5),(675,4,15),(6075,4,45)],1):assert c**k==d**7*3**a*5
    print('All 26 local presentations match the analytic branch proof, with multiplicities.')
if __name__=='__main__':main()
