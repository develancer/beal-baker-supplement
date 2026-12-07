#!/usr/bin/env python3
"""Supply frozen claim rows to the four checkers that query a ledger."""

from contextlib import closing
import hashlib
import json
from pathlib import Path
import runpy
import sqlite3
import sys
import tempfile
from unittest.mock import patch


CHECKERS = {
    't298-two4-boundary-cross-orthogonality-v1/check.py':
        'd8390c85ab32363efdc05ad6422a9da5bcdc3fce718ce4ec6381f0cdaadd7ae1',
    't299-single8-simultaneous-lifts-v1/check.py':
        'bab40625e724e334c8fd1f53d428d81eaeee4d5d31ac7fdf110c9f533fa017a4',
    't301-two4-local-witness-v2/check.py':
        'fe6d54715f25043efe3d7e8ad4c3b4fc58fd04e8b98e77ad665cb7f90caf2b3b',
    't327-rational-t-paired-cover-v1/checker.py':
        'ecb93e25e5311c6e5dcce2fa2b57d58d636b9d7780a1f93e00eac3708c046a38',
}
COLS = ('id', 'task_id', 'statement', 'scope', 'evidence_level', 'status',
        'artifact_path', 'created_at', 'updated_at')


def main():
    root = Path.cwd()
    check = Path(sys.argv[1]).resolve()
    digest = CHECKERS.get(check.relative_to(root/'artifacts/m2').as_posix())
    if digest is None:
        raise ValueError('only the four named ledger readers use this wrapper')
    raw = check.with_name('accepted-inputs.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('frozen claim rows have changed')
    ledger = json.loads(raw)
    sys.argv = sys.argv[1:]
    out = Path(sys.argv[sys.argv.index('--out-dir')+1]).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    original_connect = sqlite3.connect
    expected = root/'state/beal.sqlite'
    allowed_uris = {expected.as_uri()+'?mode=ro', f'file:{expected}?mode=ro'}
    with tempfile.TemporaryDirectory(prefix='claim-ledger-', dir=out.parent) as tmp:
        snapshot = Path(tmp)/'claims.sqlite'
        with closing(original_connect(snapshot)) as db, db:
            schema = 'id INTEGER PRIMARY KEY,task_id INTEGER,'+','.join(c+' TEXT' for c in COLS[2:])
            db.execute(f'CREATE TABLE claims ({schema})')
            db.executemany('INSERT INTO claims VALUES ('+','.join(['?']*len(COLS))+')',
                           ([row[c] for c in COLS] for row in ledger))

        def connect(database, *, uri=False):
            if not uri or database not in allowed_uris:
                raise ValueError('unexpected database access by a frozen claim reader')
            return original_connect(snapshot.as_uri()+'?mode=ro', uri=True)

        # Limit the redirect to this child process and leave checker SQL and
        # every statement, scope, certificate and arithmetic comparison intact.
        with patch.object(sqlite3, 'connect', connect):
            module = runpy.run_path(str(check), run_name='_archived_certificate')
            return module['main']()


if __name__ == '__main__':
    raise SystemExit(main())
