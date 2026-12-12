#!/usr/bin/env python3
"""Pack an already verified pure-field bank without repeating gzip payloads."""

import argparse
from collections import defaultdict
import hashlib
from pathlib import Path

from assemble import make_archive
from replay import GZIP_HEADER_SIZE, GZIP_MAGIC, bank_inventory, verify_bank


def packaging_plan(bank, members):
    copies = defaultdict(list)
    for name in sorted(members):
        size, digest = members[name]
        if name.endswith('.gz') and size > 65536:
            copies[(size, digest)].append(name)

    retained = {name: tuple(binding) for name, binding in members.items()}
    payloads = {}
    headers = []
    for names in copies.values():
        name = names[0]
        with (bank/name).open('rb') as stream:
            header = stream.read(GZIP_HEADER_SIZE)
            # A zero flags byte gives every member in this group a ten-byte header.
            if not header.startswith(GZIP_MAGIC):
                continue
            digest = hashlib.file_digest(stream, 'sha256').hexdigest()
        source = payloads.setdefault(digest, name)
        if source != name:
            headers.append([source, header.hex(), names])
            for member in names:
                del retained[member]
    return retained, headers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bank', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    bank = args.bank.resolve()
    if args.output.resolve().is_relative_to(bank):
        parser.error('write the archive outside the input bank')
    verify_bank(bank)
    members = bank_inventory()['members']
    retained, headers = packaging_plan(bank, members)
    make_archive(bank, args.output, retained, gzip_headers=headers)
    print(f'{len(members):,} member paths, {len(headers)} shared gzip payloads, '
          f'{args.output.stat().st_size:,} archive bytes')


if __name__ == '__main__':
    main()
