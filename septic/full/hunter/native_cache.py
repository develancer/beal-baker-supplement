"""Bind cached Hunter native inputs to their sources and build settings."""

from hashlib import sha256
import json
import os
from pathlib import Path
import shlex
from shutil import which
import subprocess
from tempfile import TemporaryDirectory


def file_sha256(path):
    digest = sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def data_digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def write_atomic(path, payload):
    with TemporaryDirectory(prefix=".write-", dir=path.parent) as scratch:
        temporary = Path(scratch) / path.name
        temporary.write_bytes(payload)
        temporary.replace(path)


def cache_stage(work, name, inputs, outputs, produce):
    parent = work / ".native" / name
    parent.mkdir(parents=True, exist_ok=True)
    final = parent / data_digest([inputs, outputs])
    if not final.exists():
        with TemporaryDirectory(prefix=".build-", dir=parent) as scratch:
            stage = Path(scratch)
            produce(stage)
            record = {"inputs": inputs, "files": {name: file_sha256(stage / name) for name in outputs}}
            (stage / "binding.json").write_text(json.dumps(record, sort_keys=True) + "\n")
            try:
                stage.rename(final)
            except OSError:
                if not final.is_dir():
                    raise
    try:
        record = json.loads((final / "binding.json").read_bytes())
        matches = {"inputs": inputs, "files": {name: file_sha256(final / name) for name in outputs}}
        if record != matches:
            raise ValueError(f"different contents for cached {name}")
    except (OSError, ValueError) as error:
        raise ValueError(f"cannot verify cached {name} in {final}. Use a fresh work directory.") from error
    return final


def compile_executable(work, name, sources, prefix, flags, libraries=()):
    compiler = shlex.split(os.environ.get("CXX", "c++"))
    executable = which(compiler[0]) if compiler else None
    if executable is None:
        raise ValueError("CXX must begin with an available C++ compiler")
    compiler[0] = str(Path(executable).absolute())
    if prefix:
        prefix = prefix.resolve()
        flags = [*flags, "-I" + str(prefix / "include"), "-L" + str(prefix / "lib"),
                 "-Wl,-rpath," + str(prefix / "lib")]
    command = [*compiler, *flags, str(sources[0])]
    inputs = {
        "arguments": [*command, "-o", name, *libraries],
        "source_sha256": {str(path): file_sha256(path) for path in sources},
        "compiler_sha256": file_sha256(Path(compiler[0])),
        "cwd": str(Path.cwd()),
        "environment": {key: os.environ[key] for key in ("PATH", "CPATH", "CPLUS_INCLUDE_PATH",
                           "LIBRARY_PATH", "COMPILER_PATH", "GCC_EXEC_PREFIX") if key in os.environ},
    }

    def build(directory):
        subprocess.run([*command, "-o", str(directory / name), *libraries], check=True)

    return cache_stage(work, name, inputs, [name], build) / name
