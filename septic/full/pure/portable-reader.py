"""Replay frozen checkers using the distribution manifest for reference-only files."""
import argparse
import hashlib
from importlib.machinery import SourceFileLoader
import json
from pathlib import Path
import runpy
import sys
import textwrap
import types
from unittest.mock import patch

HERE = Path(__file__).resolve().parent


def optional_reference(bank, omitted, path, digest, size):
    """Report a declared absent provenance file only at its original binding."""
    path = Path(path).resolve()
    if not path.is_relative_to(bank):
        return False
    rel = path.relative_to(bank).as_posix()
    row = omitted.get(rel)
    if row is None or path.exists():
        return False
    if row['sha256'] != digest or (size is not None and row['bytes'] != size):
        raise ValueError(f'optional reference pin differs for {rel}')
    return True


def adapt_script(source, record):
    if hashlib.sha256(source).hexdigest() != record['sha256']:
        raise ValueError('original revision of adapted script differs from the distributed source')
    lines = source.decode('utf-8').splitlines(keepends=True)
    for block in sorted(record['blocks'], key=lambda row: row['line'], reverse=True):
        index = block['line'] - 1
        guard = block['block'].splitlines()
        original = ''.join(lines[index:index + len(guard)])
        if textwrap.dedent(original).splitlines() != guard:
            raise ValueError('named provenance guards differ from the original code')
        indent = ' ' * (len(lines[index]) - len(lines[index].lstrip()))
        argument = f"{block['path_expr']}, {block['sha_expr']}, {block['bytes_expr']}"
        replacement = [f'{indent}if not _optional_reference({argument}):\n', textwrap.indent(original, '    ')]
        if block['skip_locals']:
            replacement.append(indent + 'else:\n')
            for name in block['skip_locals']:
                replacement.append(indent + f'    {name} = None\n')
        lines[index:index + len(guard)] = replacement
    return ''.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ledger', type=Path)
    parser.add_argument('script', type=Path)
    parser.add_argument('arguments', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    bank = Path.cwd()
    manifest = json.loads((HERE / 'provenance.json').read_bytes())
    omitted, scripts = manifest['omitted'], manifest['sources']
    original_run = runpy.run_path
    original_load = SourceFileLoader.exec_module

    def source_for(p):
        p = Path(p).resolve()
        if p.is_relative_to(bank):
            record = scripts.get(p.relative_to(bank).as_posix())
            if record:
                return adapt_script(p.read_bytes(), record)
        return None

    def optional(path, digest, size):
        return optional_reference(bank, omitted, path, digest, size)

    def run_checked(path_name, init_globals=None, run_name=None):
        patched = source_for(path_name)
        if patched is None:
            return original_run(path_name, init_globals=init_globals, run_name=run_name)
        run_name = '<run_path>' if run_name is None else run_name
        module = types.ModuleType(run_name)
        if init_globals is not None:
            module.__dict__.update(init_globals)
        module.__name__ = run_name
        module.__file__ = str(Path(path_name).resolve())
        module.__package__ = run_name.rpartition('.')[0]
        module.__cached__ = module.__loader__ = module.__spec__ = None
        module._optional_reference = optional
        sentinel = object()
        previous_module = sys.modules.get(run_name, sentinel)
        previous_arg = sys.argv[0]
        sys.modules[run_name] = module
        sys.argv[0] = str(path_name)
        try:
            exec(compile(patched, module.__file__, 'exec'), module.__dict__)
        finally:
            sys.argv[0] = previous_arg
            if previous_module is sentinel:
                del sys.modules[run_name]
            else:
                sys.modules[run_name] = previous_module
        return module.__dict__

    def load_checked(loader, module):
        patched = source_for(loader.path)
        if patched is None:
            return original_load(loader, module)
        module._optional_reference = optional
        exec(compile(patched, loader.path, 'exec'), module.__dict__)
        return None

    sys.argv = [str(args.script), *args.arguments]
    with patch.object(SourceFileLoader, 'exec_module', load_checked), patch.object(runpy, 'run_path', run_checked):
        if args.ledger:
            ledger = original_run(str(args.ledger))
            sys.argv.insert(0, str(args.ledger))
            return ledger['main']()
        run_checked(args.script, run_name='__main__')
    return None


if __name__ == '__main__':
    raise SystemExit(main())
