#!/usr/bin/env python3
"""Export the verified pure-field proofs and exact input bank as a portable tar archive."""

import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import subprocess
import tarfile

ROOT = 'artifacts/m2/'
PAIRED = ROOT+'t327-rational-t-paired-cover-v1'
MODEL = ROOT+'t239-genus3-small-model-v1'
EXCLUSION = ROOT+'t328-affine-septic-exclusion-v2'
STAGES = {
    'rank-at-5': ROOT+'t309-local5-polar-cup-v1',
    'rank-at-7': ROOT+'t310-local7-new-image-v1',
    'rank-at-2': ROOT+'t311-single8-fixed-image-v1',
    'class-arithmetic': ROOT+'t323-prime29-class-arithmetic-v1',
    'logarithms': ROOT+'t324-prime29-logarithms-v2',
    'paired-discs': PAIRED,
}
CORE_SUFFIX = {'.py', '.sage', '.gp', '.md', '.json', '.txt'}
EXCLUDED_FILES = {'observe.json'}


def json_file(path):
    return json.loads(path.read_bytes())


def resolve_inside(repo, path):
    p = PurePosixPath(path)
    if p.is_absolute() or '..' in p.parts or '.git' in p.parts:
        raise ValueError(f'path outside bank: {path}')
    f = repo / p
    if not f.resolve().is_relative_to(repo) or not f.is_file():
        raise FileNotFoundError(f)
    return f


def stage_records(repo, directory):
    p = repo / directory / 'runs'
    if (p/'v1').is_dir():
        p = p/'v1'
    for stage in ('pilot', 'pilot-checker', 'full', 'full-checker'):
        out = p/stage/'output'
        cfg = out/'environment.json'
        yield cfg
        for f in out.glob('certificate.json*'):
            yield f
        for name in ('result.json', 'verification.json', 'checkpoint.json'):
            f = out/name
            if f.is_file():
                yield f


def inventory(repo):
    pin_rows = json_file(repo/PAIRED/'input-pins.json')
    selected = {row['path']: (row['bytes'], row['sha256']) for row in pin_rows}
    if len(selected) != len(pin_rows):
        raise ValueError('duplicate archived path')
    premises = json_file(repo/PAIRED/'accepted-inputs.json')
    packages = {str(PurePosixPath(r['artifact_path']).parent) for r in premises}
    packages.update((PAIRED, EXCLUSION, MODEL, *STAGES.values()))
    def add(f):
        if f.is_file():
            selected.setdefault(f.relative_to(repo).as_posix(), None)
    for d in packages:
        for f in (repo/d).iterdir():
            if f.is_file() and (f.suffix in CORE_SUFFIX or f.name=='SHA256SUMS') and f.name not in EXCLUDED_FILES:
                add(f)
    for p in STAGES.values():
        for f in stage_records(repo, p):
            add(f)
    for item in (MODEL+'/runs/v6/export-result/certificate.json',
                 MODEL+'/runs/v8/checker-result/certificate.json',
                 MODEL+'/runs/v8/checker-run/command.json',
                 'governance/PROCESS_ENTRY_POLICY.md'):
        add(resolve_inside(repo, item))
    return selected


def make_archive(repo, target, inventory, gzip_headers=None):
    if target.exists():
        raise FileExistsError(target)
    temporary = target.with_name(target.name+'.partial')
    previous = {}
    with temporary.open('xb') as output:
        zstd = subprocess.Popen(['zstd', '-q', '-6', '-T2', '-c'], stdin=subprocess.PIPE, stdout=output)
        try:
            with tarfile.open(fileobj=zstd.stdin, mode='w|', format=tarfile.PAX_FORMAT) as pack:
                if gzip_headers is not None:
                    encoded = json.dumps(gzip_headers, separators=(',', ':')).encode()
                    obj = tarfile.TarInfo('gzip-headers.json')
                    obj.mode = 0o644
                    obj.size = len(encoded)
                    pack.addfile(obj, io.BytesIO(encoded))
                for name, binding in sorted(inventory.items()):
                    path = resolve_inside(repo, name)
                    with path.open('rb') as item:
                        digest = hashlib.file_digest(item, 'sha256').hexdigest()
                        count = item.tell()
                        if binding is not None and (count, digest) != binding:
                            raise ValueError(f'bound file changed: {name}')
                        obj = tarfile.TarInfo(name)
                        obj.mode = 0o644
                        key = (count, digest)
                        if key in previous:
                            obj.type = tarfile.LNKTYPE
                            obj.linkname = previous[key]
                            pack.addfile(obj)
                        else:
                            obj.size = count
                            item.seek(0)
                            pack.addfile(obj, item)
                            previous[key] = name
            zstd.stdin.close()
            if zstd.wait() != 0:
                raise RuntimeError('zstd failed')
        except BaseException:
            zstd.kill()
            zstd.wait()
            raise
    temporary.rename(target)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', required=True, type=Path)
    p.add_argument('--output', type=Path, help='empty destination filename; omit for an inventory estimate')
    p.add_argument('--extras-list', type=Path, help='export only the named auxiliary inputs')
    p.add_argument('--provenance', type=Path, default=Path(__file__).with_name('provenance.json'),
                   help='omit only the named historical provenance files')
    args = p.parse_args()
    root = args.repo.resolve()
    selected = ({name: None for name in args.extras_list.read_text().splitlines()}
                if args.extras_list else inventory(root))
    for name in json_file(args.provenance)['omitted']:
        selected.pop(name, None)
    size = sum((root/path).stat().st_size for path in selected)
    print(json.dumps({'paths': len(selected), 'unpacked_file_bytes': size}, sort_keys=True), flush=True)
    if args.output is not None:
        make_archive(root, args.output, selected)
        print(json.dumps({'packed_bytes': args.output.stat().st_size}, sort_keys=True))


if __name__ == '__main__':
    main()
