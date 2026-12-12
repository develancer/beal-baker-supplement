#!/usr/bin/env python3
"""Check the manuscript's numerical and formal supplements offline."""
import argparse
import json
from math import isqrt
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
QUINTIC_345 = (15, 16, 23, 24, 27, 28, 29, 37, 38, 40, 41, 43, 44)
RATIONAL_345 = {2: 1, 3: 1, 5: 2, 6: 2, 17: 1, 31: 2, 32: 2, 36: 1, 47: 1, 49: 2}
REGRESSIONS = (
    'test_workflow_coverage.py', 'test_septic_coverage.py',
    'reduction/test_low_coverage.py', 'reduction/test_repeated_primes.py',
    'reduction/test_cube_coverage.py', 'reduction/test_literal_coverage.py',
    'reduction/test_even_exponents.py', 'fourth/test_replay_coverage.py',
    'eleventh/test_envelopes.py', 'eleventh/test_height_bands.py',
    'eleventh/test_high_coprime.py', 'eleventh/test_high_searches.py',
    'septic/full/hunter/test_checkpoints.py',
)


def run(*words, env, validate=None):
    command = [str(word) for word in words]
    print("\n" + shlex.join(command), flush=True)
    if validate is None:
        subprocess.run(command, cwd=ROOT, env=env, check=True)
        return
    result = subprocess.run(command, cwd=ROOT, env=env, text=True, stdout=subprocess.PIPE)
    print(result.stdout, end="", flush=True)
    result.check_returncode()
    validate(result.stdout)


def check_local_345(output):
    # Application labels from §§5–6 of Siksek–Stoll.
    empty_at_2 = (1, 4, 9, 10, 11, 13, 14, 18, 25, 26, 33, 35, 39, 45, 46, 48)
    even = (7, 8, 12, 19, 21, 22, 30, 34)
    survivors = sorted((*RATIONAL_345, *QUINTIC_345))
    expected = {*(('empty', '2', str(i)) for i in empty_at_2), ('empty', '3', '20'),
                ('empty', '3', '42'), *(('even', str(i)) for i in even),
                ('survivors', str(len(survivors)), *map(str, survivors))}
    label_fields = {'empty': 3, 'even': 2}
    rows = [line.split() for line in output.splitlines()]
    keys = [tuple(row[:label_fields.get(row[0], len(row))]) for row in rows]
    if len(keys) != len(expected) or set(keys) != expected:
        raise ValueError('The (3,4,5) local exclusion and survivor lists are incomplete.')


def check_rational_345(output):
    rows = [json.loads(line) for line in output.splitlines()]
    if [row['index'] for row in rows] != list(RATIONAL_345):
        raise ValueError('The (3,4,5) rational-factor case list is incomplete.')
    primes = {str(n) for n in range(2, 100) if all(n % d for d in range(2, isqrt(n) + 1))}
    for row in rows:
        i = row['index']
        places = primes | ({'181'} if i == 49 else set())
        witnesses = row['witnesses']
        classes = row['remaining']
        if (row['local'].keys() != places or len(classes) != RATIONAL_345[i]
                or len({tuple(alpha) for alpha in classes}) != len(classes)
                or [w['alpha'] for w in witnesses] != row['remaining']
                or any(w['finite_charts'].keys() != places or not w['real_x'] for w in witnesses)):
            raise ValueError(f'Incomplete rational-factor local calculation in case {i}.')


def check_quintic_345(output):
    completed = []
    active = remaining = None
    last_prime = 1
    for line in output.splitlines():
        stage, index, *data = line.split()
        index = int(index)
        if stage == 'GLOBAL' and active is None:
            active = index
        elif stage == 'REAL' and index == active and remaining is None:
            remaining, = map(int, data)
        elif stage == 'LOCAL' and index == active and remaining is not None:
            prime, left, visits, unresolved = map(int, data[::2])
            if (data[1::2] != ['remaining', 'visited', 'unresolved'] or prime <= last_prime
                    or not 0 <= left <= remaining or visits <= 0 or not 0 <= unresolved <= visits):
                raise ValueError(f'Invalid quintic local computation in case {index}.')
            remaining, last_prime = left, prime
        elif stage == 'EMPTY' and index == active and remaining == 0 and not data:
            completed.append(index)
            active = remaining = None
            last_prime = 1
        else:
            raise ValueError(f'Incomplete quintic local calculation in case {index}.')
    if tuple(completed) != QUINTIC_345 or active is not None:
        raise ValueError('The (3,4,5) quintic case list is incomplete.')


def check_fns_levels(output):
    lines = output.splitlines()
    levels = (3, 6, 9, 18, 27, 54, 96, 288, 864)
    if ([row.split(',', 1)[0] for row in lines[:-1]] != [f'[{level}' for level in levels]
            or lines[-1:] != ['22 rational forms, 2 quadratic orbits, and 1 surplus 288d1 form.']):
        raise ValueError('The Frey newform enumeration output is incomplete.')


def check_lower_bands(completed):
    boundaries = (0, 120, 152, 159, 176, 184)
    expected = [(lo, hi, lo == 176) for lo, hi in zip(boundaries, boundaries[1:])]
    if completed != expected:
        raise ValueError('The completed lower height bands do not tile the required range through 2^184.')


def replay_pure(work, *arguments, env):
    command = (sys.executable, "-B", "septic/full/pure/replay.py")
    bank = work / "bank"
    if not bank.is_dir() or bank.is_symlink():
        run(*command, "--extract-only", "--work", work, env=env)
    # Stage logs and results are created exclusively. Every invocation gets a
    # new output directory while the replay verifies the same extracted bank.
    output = Path(tempfile.mkdtemp(prefix="run-", dir=work))
    run(*command, "--bank", bank, "--work", output, *arguments, env=env)


def check_supplement(mode, jobs, work, fresh_searches):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    prefix = Path(env["ARITH_PREFIX"]).resolve() if env.get("ARITH_PREFIX") else None
    if prefix:
        env["ARITH_PREFIX"] = str(prefix)
        lib = prefix / "lib"
        for variable, flags in (("CPPFLAGS", [f"-I{prefix / 'include'}"]),
                                ("LDFLAGS", [f"-L{lib}", f"-Wl,-rpath,{lib}"])):
            env[variable] = (env.get(variable, "") + " " + shlex.join(flags)).strip()

    def python(*arguments):
        run(sys.executable, "-B", *arguments, env=env)

    if mode == "regressions":
        for script in REGRESSIONS:
            python(script)
        return

    reduction = Path("reduction")
    sage_python = env.get("SAGE_PYTHON")
    if not sage_python and prefix and (prefix / "bin/python").is_file():
        sage_python = str(prefix / "bin/python")

    def source_345():
        sources = reduction / "siksek-stoll"
        run(sys.executable, "-B", sources / "section5.py", env=env, validate=check_local_345)
        run(sys.executable, "-B", sources / "q_factors.py", env=env, validate=check_rational_345)
        sage_env = dict(env, SAGE_PYTHON=sage_python) if sage_python else env
        run(ROOT / "sage-python.sh", "-B", sources / "quintic.py", env=sage_env, validate=check_quintic_345)

    septic = Path("septic")
    fourth = Path("fourth")
    eleventh = Path("eleventh")
    septic_full = septic / "full"
    sage_options = ["--sage-python", sage_python] if sage_python else []
    prefix_gp = prefix / "bin/gp" if prefix else None
    gp = env.get("GP") or (str(prefix_gp) if prefix_gp and prefix_gp.is_file() else "gp")
    gp_septic = env.get("SEPTIC_GP") or gp

    def septic_finite_checks(*, fixed_field):
        python(septic / "independence.py")
        if fixed_field:
            # The fixed-field checker also runs the linear and character checks.
            python(septic / "check.py", "--gp", gp_septic, *sage_options)
        else:
            python(septic / "check_linear.py")
            python(septic / "verify.py")
        python(septic_full / "fano_branches.py")

    def reduction_audit():
        for item in ("envelope.py", "streams.py", "census.py"):
            python(reduction / item)

    def eleventh_inputs(*, bounds_only):
        python(eleventh / "bounds.py")
        python(eleventh / "older.py", *(["--bounds-only"] if bounds_only else []))
        if not bounds_only:
            python(eleventh / "reference.py")

    def quick():
        reduction_audit()
        python(reduction / "inputs/modular/even/lean_scope.py")
        eleventh_inputs(bounds_only=False)
        python(eleventh / "verify.py")
        septic_finite_checks(fixed_field=False)

    def modular_checks():
        run(gp, "-q", "-f", reduction / "inputs/modular/cartan/levels.gp",
            env=env, validate=check_fns_levels)
        python(reduction / "modular.py", "all")

    def reduction_checks():
        source_345()
        python(reduction / "envelope.py")
        modular_checks()
        python(reduction / "powers.py", "all", "--jobs", jobs, "--work", work / "powers")
        python(reduction / "census.py", "--work", work / "powers")

    def septic_checks():
        septic_finite_checks(fixed_field=True)
        python(septic_full / "irreducibility/check.py", *sage_options, "--jobs", jobs)
        prefix_options = ["--prefix", prefix] if prefix else []
        independent = ["--independent"] if fresh_searches else []
        python(septic_full / "hunter/verify.py", "--full", "--work", work / "hunter",
               "--jobs", jobs, "--gp", gp_septic, *sage_options, *prefix_options, *independent)
        replay_pure(work / "pure", "--complete", "--gp", gp_septic, *sage_options, env=env)

    def fourth_checks():
        fourth_work = Path(tempfile.mkdtemp(prefix="fourth-", dir=work))
        python(fourth / "verify.py", "--gp", env.get("FOURTH_GP") or gp, *sage_options,
               "--output", fourth_work / "logs")

    def eleventh_band_checks(*, bounds_only=True):
        eleventh_inputs(bounds_only=bounds_only)
        python(eleventh / "band_domains.py")
        height_options = ["--jobs", jobs, "--work", work / "height-bands"]
        completed = []
        for lo, hi in [(0, 120), (120, 152), (152, 159), (159, 176)]:
            python(eleventh / "height_bands.py", "--low", lo, hi, *height_options)
            completed.append((lo, hi, False))
        python(eleventh / "height_bands.py", "--low", 176, 184, "--primitive",
               *height_options)
        completed.append((176, 184, True))
        check_lower_bands(completed)
        python(eleventh / "height_bands.py", "--middle", *height_options)

    def eleventh_checks():
        eleventh_band_checks(bounds_only=False)
        python(eleventh / "verify.py", "--domains", "--native", "--jobs", jobs,
               "--work", work / "high-carriers")
        python(eleventh / "high_coprime.py", "--work", work / "high-coprime", "--jobs", jobs)
        python(eleventh / "high_complements.py", "--all", "--work", work / "high-complements",
               "--jobs", jobs)

    def arithmetic():
        reduction_audit()
        eleventh_inputs(bounds_only=False)
        septic_finite_checks(fixed_field=True)
        modular_checks()
        python(reduction / "powers.py", "all", "--pilot", "--jobs", jobs)
        fourth_checks()
        python(eleventh / "verify.py", "--pilot")

    if mode == "replay":
        run(ROOT / "formal/check.sh", env=env)
        python(reduction / "powers.py", "all", "--pilot", "--jobs", jobs)
        for check in (reduction_checks, septic_checks, fourth_checks, eleventh_checks):
            check()
        return
    {
        "quick": quick,
        "arithmetic": arithmetic,
        "source-345": source_345,
        "reduction": reduction_checks,
        "septic": septic_checks,
        "fourth": fourth_checks,
        "eleventh": eleventh_checks,
        "eleventh-bands": eleventh_band_checks,
    }[mode]()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--quick", dest="mode", action="store_const", const="quick",
                       help="rational bounds, finite controls and the saved reduction and eleventh-power streams (default)")
    modes.add_argument("--arithmetic", dest="mode", action="store_const", const="arithmetic",
                       help="also run the modular tests, the two fixed-field descents and compiled controls")
    modes.add_argument("--replay", dest="mode", action="store_const", const="replay",
                       help="check Lean and rerun all four arithmetic sections")
    modes.add_argument("--section", dest="mode", choices=("reduction", "septic", "fourth", "eleventh"),
                       help="rerun the complete arithmetic for one section of the proof")
    modes.add_argument("--septic", dest="mode", action="store_const", const="septic",
                       help="reproduce only the complete septic proof arithmetic")
    modes.add_argument("--eleventh-bands", dest="mode", action="store_const", const="eleventh-bands",
                       help="reproduce the Section 5 proof through height 2^201")
    modes.add_argument("--source-345", dest="mode", action="store_const", const="source-345",
                       help="reproduce the local calculations for the published (3,4,5) classification")
    modes.add_argument("--regressions", dest="mode", action="store_const", const="regressions",
                       help="exercise the coverage checks on complete and deliberately incomplete inputs")
    parser.add_argument("--jobs", type=int, default=4, help="parallel native workers")
    parser.add_argument("--work", type=Path, help="directory for replay logs and resumable searches")
    parser.add_argument("--fresh-searches", action="store_true",
                        help="also run the second, independent Hunter traversal")
    args = parser.parse_args()
    if not __debug__ or args.jobs < 1:
        parser.error("Use positive --jobs with Python assertions enabled.")
    if args.fresh_searches and args.mode != "replay":
        parser.error("--fresh-searches requires --replay.")
    with tempfile.TemporaryDirectory() as temp:
        work = args.work.resolve() if args.work else Path(temp)
        work.mkdir(parents=True, exist_ok=True)
        mode = args.mode or "quick"
        check_supplement(mode, args.jobs, work, args.fresh_searches)
    print(f"Completed the {mode} verification.", flush=True)


if __name__ == "__main__":
    main()
