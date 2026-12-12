#!/usr/bin/env bash
# Check the single proof source against an already prepared, pinned mathlib environment.
set -euo pipefail

proof_dir=$(cd -- "$(dirname -- "$0")" && pwd)
workspace=$(cd -- "${MATHLIB_WORKSPACE:-$proof_dir}" && pwd)

if ! lake_bin=$(command -v -- "${LAKE:-lake}"); then
    echo "Install lake on PATH or set LAKE to its executable path." >&2
    exit 2
fi
lake_bin="$(cd -- "$(dirname -- "$lake_bin")" && pwd)/$(basename -- "$lake_bin")"
if [[ ! -f "$workspace/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib/Tactic.olean" ]]; then
    echo "Prepare the pinned mathlib cache in $workspace or set MATHLIB_WORKSPACE to a prepared project." >&2
    exit 2
fi
python3 - "$proof_dir/lake-manifest.json" "$workspace/lake-manifest.json" <<'PY'
import json
import sys
from pathlib import Path

def revisions(path):
    packages = json.loads(Path(path).read_text())["packages"]
    return {p["name"]: p.get("rev") for p in packages}

required, available = map(revisions, sys.argv[1:])
for name, revision in required.items():
    if available.get(name) != revision:
        raise SystemExit(f"Expected {name} revision {revision} in the prepared workspace.")
PY

cd -- "$workspace"
version=$("$lake_bin" env lean --short-version)
expected=$(sed 's|^leanprover/lean4:v||' "$proof_dir/lean-toolchain")
if [[ "$version" != "$expected" ]]; then
    echo "Expected Lean $expected, found $version." >&2
    exit 2
fi
# Prevent a stale BakerBeal.olean from satisfying the check.
exec "$lake_bin" env lean -j 1 --trust=0 -DwarningAsError=true -DElab.async=false "$proof_dir/BakerBeal.lean"
