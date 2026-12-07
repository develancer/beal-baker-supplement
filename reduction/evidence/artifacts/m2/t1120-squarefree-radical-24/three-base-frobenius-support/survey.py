"""Compute exact prime support assignments for the 11 and 13 Frey rows."""

import argparse
import json
from math import gcd
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
BANK = run_path(str(HERE.parent/'fourth-cube-cartans/bank.py'))
FNS = run_path(str(BANK['TABLES']))
LABELS, MODELS = FNS['LABELS'], FNS['MODELS']
CM = {'27a1','288a1'}


def characters(q):
    out = [-1]*q
    out[0] = 0
    for z in range(1,(q+1)//2):
        out[z*z%q] = 1
    return out


def short_trace(q, chi, a, b):
    return -sum(chi[(x*x*x + a*x + b)%q] for x in range(q))


def curve_trace(q, chi, model):
    a1,a2,a3,a4,a6 = model
    return -sum(chi[((a1*x+a3)**2+4*(x*x*x+a2*x*x+a4*x+a6))%q] for x in range(q))


def class_representatives(q, weights, coefficients):
    power = (q-1)//gcd(q-1,weights)
    return {pow(v,power,q):v for v in coefficients}.values()


def rows_at_small_primes():
    bank = {q:BANK['orbit_spectrum'](q,MODELS) for q in range(5,98) if BANK['prime'](q)}
    output = set()
    for p,label,twist,_ in BANK['input_rows'](FNS,(11,13)):
        if label in CM:
            continue
        for q,(chi,project,spectrum,targets) in bank.items():
            if q==p:
                continue
            target = targets[LABELS.index(label)]
            if (chi[(-3*twist)%q]*(q+1)-target)%p==0:
                continue
            image = {project[pow(b,p,q)] for b in range(1,q)}
            if not any((chi[twist%q]*t-target)%p==0 for c in image for t in spectrum.get(c,())):
                break
        else:
            output.add((p,label,twist))
    return sorted(output)


def survey(through):
    rows = rows_at_small_primes()
    result = {f'{p}:{label}:{twist}':[] for p,label,twist in rows}
    incompatible_full_sextic = []
    for q in range(2,through+1):
        if not BANK['prime'](q):
            continue
        if q>=5:
            chi = characters(q)
            fourth = class_representatives(q,4,(3*v%q for v in range(1,q)))
            cube_squared = class_representatives(q,6,(-2*u*u%q for u in range(1,q)))
            cube_full = class_representatives(q,6,range(1,q))
            u_axis = {short_trace(q,chi,a,0) for a in fourth}
            v_axis = {short_trace(q,chi,0,b) for b in cube_squared}
            v_full = {short_trace(q,chi,0,b) for b in cube_full}
            node = chi[-3%q]*(q+1)
            targets = {label:curve_trace(q,chi,model) for label,model in zip(LABELS,MODELS,strict=True)}
        for p,label,twist in rows:
            key = f'{p}:{label}:{twist}'
            if q in (2,3,p):
                bits = 7
            else:
                target = targets[label]
                turn = chi[twist%q]
                def matches(traces):
                    return any((turn*trace-target)%p==0 for trace in traces)

                bits = matches(u_axis) + 2*matches(v_axis) + 4*matches({node})
                if not bits&2 and matches(v_full):
                    incompatible_full_sextic.append([p,label,twist,q,bits,target,sorted(v_axis),sorted(v_full)])
            result[key].append([q,bits])
    return {'through':through,'rows':result}, incompatible_full_sextic


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pilot',action='store_true')
    parser.add_argument('--controls',type=Path)
    args = parser.parse_args()
    assert __debug__
    table, controls = survey(97 if args.pilot else 2003)
    if args.controls:
        with args.controls.open('x') as out:
            json.dump(controls,out,sort_keys=True,separators=(',',':'))
            out.write('\n')
    print(json.dumps(table,sort_keys=True,separators=(',',':')))


if __name__ == '__main__':
    main()
