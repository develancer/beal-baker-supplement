"""Reproduce the two published computations for exponent 11 in a fresh directory."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import shutil


def run_job(job):
    label, cwd, command, output, limit = job
    log = output / label
    log.mkdir()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    start = datetime.now(timezone.utc)
    with (log / "stdout").open("wb") as out, (log / "stderr").open("wb") as err:
        with subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err) as proc:
            (log / "pid").write_text(f"{proc.pid}\n")
            try:
                code = proc.wait(timeout=limit)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                code = 124
    record = {"argv": command, "cwd": str(cwd), "exit_code": code, "start": start.isoformat(),
              "finish": datetime.now(timezone.utc).isoformat(), "timeout_seconds": limit}
    (log / "process.json").write_text(json.dumps(record, indent=2) + "\n")
    if code or (log / "stderr").read_bytes().strip():
        raise RuntimeError(f"Inspect {log} for the outcome of {label}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("workdir", "output", "gp", "python"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    work = args.workdir.absolute()
    output = args.output.absolute()
    shutil.copytree(Path(__file__).resolve().parent / "jaswal", work)
    output.mkdir(parents=True)
    gp = [str(args.gp.absolute()), "-q", "-f", "-s", "256M", "-D", "nbthreads=1"]
    py = [str(args.python.absolute()), "-B"]
    known = work / "second-known-points"
    prepare = [
        ("global", work, gp + ["second-compute/global.gp"], output, 300),
        ("known-data", known, gp + ["export.gp"], output, 300),
    ]
    labels = ("54a1", "96a1", "864a1b", "864b1", "864c1b")
    tests = [(f"disc-gp-{lab}", work, gp + [f"scripts/twist_{lab}.gp"], output, 420) for lab in labels]
    for label, script in (("points-gp", "lemma_mu"), ("sieve-gp-96a1", "sieve96"),
                          ("sieve-gp-864a1", "sieve864a1")):
        tests.append((label, work, gp + [f"scripts/{script}.gp"], output, 600))
    tests.append(("disc-python", work, py + ["second-compute/disctest.py"], output, 300))
    tests.append(("points-python", known, py + ["local5.py", "kdata.py"], output, 300))
    for lab in ("864a1", "96a1"):
        tests.append((f"sieve-python-{lab}", work, py + ["second-compute/sieve.py", lab], output, 300))
    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(run_job, prepare))
        list(pool.map(run_job, tests))


if __name__ == "__main__":
    main()
