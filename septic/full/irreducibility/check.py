"""Replay the three proper factor partitions of the Fermat septic."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
ARCHIVE_SHA256 = "0ee2e7f1d15d7a2693829297afea12cdbe7c9fc506dea0b1a2ae0f83774e3ca4"
READER_COUNT = 106
VERSION_KEYS = {
    "argv", "python", "python_version", "python_executable", "python_implementation",
    "implementation", "sympy", "pari_build_string", "pari_runtime", "cypari2",
    "pari_version", "sage_version", "utc",
}


def mathematical_data(value):
    """Remove interpreter version records, never model coefficients or decisions."""
    if isinstance(value, dict):
        return {key: mathematical_data(entry) for key, entry in value.items()
                if key not in VERSION_KEYS and key != "execution"}
    if isinstance(value, list):
        return [mathematical_data(entry) for entry in value]
    return value


def json_digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()
    return hashlib.sha256(encoded).hexdigest()


def value_digest(value):
    return json_digest(mathematical_data(value))


def read_stdout(raw):
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return [json.loads(line) for line in raw.splitlines() if line.strip()]


def extract(target):
    archive_path = HERE / "certificates.tar.xz"
    with archive_path.open("rb") as source:
        if hashlib.file_digest(source, "sha256").hexdigest() != ARCHIVE_SHA256:
            raise RuntimeError("The arithmetic archive differs from the distributed certificates.tar.xz")
    with tarfile.open(archive_path, "r:xz") as archive:
        for member in archive:
            path = Path(member.name)
            if path.is_absolute() or ".." in path.parts or not member.isfile():
                raise RuntimeError(f"Unexpected archive entry {path}")
            dest = target / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            with archive.extractfile(member) as source, dest.open("xb") as out:
                shutil.copyfileobj(source, out)


def required_readers():
    entries = [line.split() for line in (HERE / "required-readers.sha256").read_text().splitlines()]
    required = {name: digest for digest, name in entries}
    if len(entries) != READER_COUNT or len(required) != READER_COUNT:
        raise RuntimeError("Incomplete or duplicate required arithmetic reader bindings")
    return required


def checked_stages(path, required):
    stages = json.loads(path.read_bytes())
    names = {stage["name"] for stage in stages}
    if names != required.keys() or len(stages) != len(required):
        raise RuntimeError("The stage roster differs from the required arithmetic readers")
    for stage in stages:
        name = stage["name"]
        if json_digest(stage) != required[name]:
            raise RuntimeError(f"{name} has a different command or arithmetic result binding")
    return stages


def validate(stage, root, work, sage_python):
    name = stage["name"]
    dest = work / name
    dest.mkdir()
    args = []
    for arg in stage["args"]:
        if arg == "PYTHON":
            args.append(sys.executable)
        elif arg == "SAGE":
            args.append(sage_python)
        elif arg == "ROOT":
            args.append(str(root))
        elif arg.startswith("OUTPUT/"):
            args.append(str(dest / Path(arg).name))
        else:
            args.append(arg)
    result = subprocess.run(args, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise RuntimeError(f"{name} exited with {result.returncode}\n"
                           + result.stderr.decode(errors="replace")[-2400:]
                           + result.stdout.decode(errors="replace")[-1200:])
    for entry in stage["outputs"]:
        data = json.loads((dest / entry["file"]).read_bytes())
        if value_digest(data) != entry["value_sha256"]:
            raise RuntimeError(f"{name} has a different arithmetic result in {entry['file']}")
    if "stdout_sha256" in stage and value_digest(read_stdout(result.stdout)) != stage["stdout_sha256"]:
        raise RuntimeError(f"{name} has a different arithmetic result in its standard output")
    print(f"PASS {name}", flush=True)
    return name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sage-python", default=str(HERE.parents[2] / "sage-python.sh"),
                        help="Python interpreter with cypari2 (default: discover installed SageMath)")
    parser.add_argument("--jobs", type=int, default=3, help="number of independent readers in parallel")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    sage_python = shutil.which(args.sage_python)
    if sage_python is None:
        parser.error("could not find the supplied PARI Python executable")
    sage_python = str(Path(sage_python).absolute())
    required = required_readers()
    with tempfile.TemporaryDirectory(prefix="fermat-septic-") as directory:
        root = Path(directory) / "data"
        work = Path(directory) / "output"
        work.mkdir()
        extract(root)
        stages = checked_stages(root / "stages.json", required)
        # Four original readers discover the data root by testing for this filename.
        (root / "AGENTS.md").write_text("Extracted arithmetic data root.\n")
        subprocess.run([sage_python, "-I", "-B", str(HERE / "field_data.py"), str(root)], check=True)
        with ThreadPoolExecutor(args.jobs) as executor:
            completed = set(executor.map(lambda s: validate(s, root, work, sage_python), stages))
        if completed != required.keys():
            raise RuntimeError("Incomplete arithmetic reader replay")
    print("All 106 arithmetic readers passed, with two additional unconditional sextic field certificates.")


if __name__ == "__main__":
    main()
