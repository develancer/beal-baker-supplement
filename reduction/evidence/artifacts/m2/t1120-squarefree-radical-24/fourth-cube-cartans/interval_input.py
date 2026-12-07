"""Write the selected exact finite rows for the native period scanner."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("--cap", type=int)
    args = parser.parse_args()
    bank = json.loads(args.bank.read_bytes())
    for key, row in bank["rows"].items():
        if "local_classes" not in row:
            continue
        p = key.split(":", 1)[0]
        bound = bank["base_caps"][p]
        if args.cap is not None:
            bound = min(bound, args.cap)
        rules = [(72, row["W_mod72"]), *row["local_classes"]]
        print(key, p, bound, len(rules))
        for q, residues in rules:
            print(q, len(residues), *residues)


if __name__ == "__main__":
    main()
