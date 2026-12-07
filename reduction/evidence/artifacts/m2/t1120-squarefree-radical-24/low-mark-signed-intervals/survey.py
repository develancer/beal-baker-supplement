"""Prepare complete signed field masks and collect independently checkable native lists."""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import subprocess
from time import monotonic


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BANK = run_path(str(HERE.parent/'fourth-cube-cartans/bank.py'))
FNS = run_path(str(BANK['TABLES']))
LABELS, MODELS = FNS['LABELS'], FNS['MODELS']


def prepare(through, caps):
    fields = {q:BANK['orbit_spectrum'](q,MODELS) for q in range(5,through+1) if BANK['prime'](q)}
    numbered = sorted(BANK['input_rows'](FNS,(11,13)).items())
    model_rows, result = set(), {}
    for (p,label,twist,i2),values in numbered:
        if label in {'27a1','288a1'}:
            continue
        rules = {72:[c for c in range(72) if pow(c,p,72) in values]}
        for q,(chi,project,spectrum,targets) in fields.items():
            if q==p:
                continue
            trace = targets[LABELS.index(label)]
            sign = chi[twist%q]
            cosets = {klass for klass,ap in spectrum.items() if any((sign*t-trace)%p==0 for t in ap)}
            if (chi[(-3*twist)%q]*(q+1)-trace)%p==0:
                cosets.add(0)
            rules[q] = [c for c in range(q) if project[pow(c,p,q)] in cosets]
        if any(not values for q,values in rules.items() if 5<=q<=97 and q!=72):
            continue
        key = f'{p}:{label}:{twist}'
        model_rows.add(key)
        result[f'{key}:{i2}'] = (caps[key],rules)
    assert model_rows==caps.keys()
    return result


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def capture(work, name, argv, budget, input_stream=None):
    start = datetime.now(timezone.utc).isoformat()
    clock = monotonic()
    stdout, stderr = work/f'{name}.stdout', work/f'{name}.stderr'
    with stdout.open('xb') as out, stderr.open('xb') as err:
        process = subprocess.run(list(map(str,argv)), cwd=ROOT, stdin=input_stream, stdout=out,
                                 stderr=err, timeout=budget, check=False)
    result = {'argv':list(map(str,argv)), 'cwd':str(ROOT), 'exit_code':process.returncode,
              'started_utc':start,'finished_utc':datetime.now(timezone.utc).isoformat(),
              'seconds':monotonic()-clock,'budget_seconds':budget,
              'stdout_sha256':digest(stdout),'stderr_sha256':digest(stderr)}
    (work/f'{name}.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    assert process.returncode==0 and not stderr.stat().st_size, result
    return stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('caps',type=Path)
    parser.add_argument('work',type=Path)
    parser.add_argument('--pilot',action='store_true')
    args = parser.parse_args()
    assert __debug__
    inputs = json.loads(args.caps.read_bytes())['rows']
    caps = {k:4096 if args.pilot else (2**35 if k.startswith('11:') else max(x[3] for x in v['charts']))
            for k,v in inputs.items()}
    through, phase = (97,'pilot') if args.pilot else (1009,'full')
    work = args.work.resolve()
    work.mkdir(parents=True)
    compiler = '/usr/bin/g++'
    nice = ['/usr/bin/nice','-n','8']
    binary = work/'interval'
    capture(work,'compiler',[compiler,'--version'],10)
    capture(work,'build',[*nice,compiler,'-std=c++20','-O3','-march=native','-Wall','-Wextra','-Werror',
                           HERE/'interval.cpp','-o',binary],50)
    rows = prepare(through,caps)
    input_path = work/'input.txt'
    with input_path.open('x') as out:
        for key,(cap,rules) in rows.items():
            print(key,cap,len(rules),file=out)
            for q,values in sorted(rules.items()):
                print(q,len(values),*values,file=out)
    with input_path.open('rb') as source:
        output = capture(work,'native',[*nice,binary],120 if args.pilot else 860,source)
    result = {}
    for line in output.read_text().splitlines():
        key,count,*values = line.split()
        cap,rules = rows[key]
        values = list(map(int,values))
        assert key not in result and int(count)==len(values) and values==sorted(set(values))
        assert all(2<=abs(n)<=cap and all(n%q in keep for q,keep in rules.items()) for n in values)
        if args.pilot:
            sets = {q:set(r) for q,r in rules.items()}
            assert values==[n for n in range(-cap,cap+1) if abs(n)>=2 and all(n%q in r for q,r in sets.items())]
        result[key] = {'cap':cap,'witnesses':values}
    assert result.keys()==rows.keys()
    print(json.dumps({'phase':phase,'through':through,'rows':result,
                      'checked_labels':sum(2*(info['cap']-1) for info in result.values())},
                     sort_keys=True,separators=(',',':')))


if __name__ == '__main__':
    main()
