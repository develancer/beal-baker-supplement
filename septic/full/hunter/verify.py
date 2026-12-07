"""Replay the septic local-type and Hunter field classification."""
import argparse
import gzip
from pathlib import Path
import subprocess
import sys
HERE=Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--full', action='store_true', help='Enumerate every norm in every context')
    mode.add_argument('--pilot', action='store_true', help='Enumerate both signs at norm one in each context')
    parser.add_argument('--work', type=Path, required=True)
    parser.add_argument('--prefix', type=Path, help='Optional installation prefix for FLINT, GMP and tools')
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--independent', action='store_true', help='Also run the reversed-coefficient enumeration')
    parser.add_argument('--sage-python', help='Python executable capable of importing sage.all')
    parser.add_argument('--gp', help='PARI/GP executable')
    args = parser.parse_args()
    assert args.jobs > 0
    work=args.work.resolve();work.mkdir(parents=True,exist_ok=True);prefix=args.prefix.resolve() if args.prefix else None
    args_prefix=['--prefix',str(prefix)] if prefix else []
    sage_python, gp = args.sage_python, args.gp
    if prefix:
        if not sage_python and (prefix / 'bin/python').is_file():
            sage_python = str(prefix / 'bin/python')
        if not gp and (prefix / 'bin/gp').is_file():
            gp = str(prefix / 'bin/gp')
    sage = [sage_python or str(HERE.parents[2] / 'sage-python.sh'), '-IB']
    py = [sys.executable, '-IB']
    mode='full' if args.full else 'pilot'
    def run(argv):print('Running '+Path(next((v for v in argv if v.endswith('.py')),argv[0])).name,flush=True);subprocess.run(argv,check=True)
    run(py+[str(HERE/'family.py')]);run(py+[str(HERE/'local_identities.py')]);run(sage+[str(HERE/'local_images.py')]);run(py+[str(HERE/'bounds.py'),str(work),'--jobs',str(args.jobs)]+args_prefix)
    run(py+[str(HERE/'census.py'),mode,str(work),'--jobs',str(args.jobs)]+args_prefix)
    reference=HERE/'reference-roster.txt.gz';roster=work/(mode+'-roster.txt')
    if args.full:
        assert roster.read_bytes()==gzip.decompress(reference.read_bytes()),'complete coefficient roster mismatch'
    else:
        # The pilot has all norm-one occurrences of the complete reference roster.
        expected=[l for l in gzip.decompress(reference.read_bytes()).splitlines(keepends=True) if abs(int(l.split()[-1]))==1]; assert roster.read_bytes()==b''.join(expected)
    run(py+[str(HERE/'fields.py'),'--roster',str(roster if args.full else reference),'--gp',gp or 'gp'])
    if args.independent:
        run(sage+[str(HERE/'independent/bounds.py'),str(work),'--jobs',str(args.jobs)])
        run(py+[str(HERE/'independent/audit.py'),mode,str(work),'--jobs',str(args.jobs)]+args_prefix)
        assert (work/('audit-'+mode+'-roster.txt')).read_bytes()==roster.read_bytes(), 'coefficient rosters differ'
        block_counts = (work / f'{mode}-block-counts.txt').read_bytes()
        assert (work / f'audit-{mode}-block-counts.txt').read_bytes() == block_counts, 'candidate or hit counts by block differ'
    print('PASS '+('complete seven-field containment' if args.full else 'norm-one pilot and independent field-filter replay'))
if __name__=='__main__':main()
