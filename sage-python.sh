#!/usr/bin/env bash
# Run Python arguments with the installed SageMath interpreter.
set -euo pipefail

sage_launcher=sage
if [[ ${1:-} == --sage ]]; then
    sage_launcher=${2:?Supply the SageMath executable after --sage.}
    shift 2
elif [[ -n ${SAGE_PYTHON:-} ]]; then
    exec "$SAGE_PYTHON" "$@"
fi

if command -v -- "$sage_launcher" >/dev/null; then
    if "$sage_launcher" -python -I -B -c 'pass' >/dev/null 2>&1; then
        exec "$sage_launcher" -python "$@"
    fi
    # Some Sage launchers expose -c without a -python option.
    if interpreter=$("$sage_launcher" -c 'import sys; print(sys.executable)' 2>/dev/null) &&
       [[ "$interpreter" = /* && -x "$interpreter" ]]; then
        exec "$interpreter" "$@"
    fi
fi

if [[ "$sage_launcher" != sage ]]; then
    printf 'Could not find the Python interpreter for %s.\n' "$sage_launcher" >&2
    exit 2
fi

exec python3 "$@"
