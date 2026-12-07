#!/usr/bin/env python3
"""Combine the four freshly checked maximal orders without old process receipts."""

import argparse
import json
from pathlib import Path
import runpy
import sys


PACKAGE = Path('artifacts/m2/t265-four-prime-local-orders-v1')
RUN = PACKAGE/'runs/v1'
PRIMES = (2, 3, 5, 7)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fresh', type=Path, required=True)
    args = p.parse_args()
    sys.set_int_max_str_digits(0)
    mod = runpy.run_path(str(PACKAGE/'check.py'), run_name='_archived_orders')
    context = mod['load_inputs'](PACKAGE/'input.json')
    rows = []
    for prime in PRIMES:
        data = (args.fresh/RUN/f'p{prime}-checker/certificate.json').read_bytes()
        rows.append({'result': json.loads(data)})
    result = mod['aggregate_arithmetic'](context, rows)
    expected = json.loads((RUN/'aggregate-checker/aggregate.json').read_bytes())
    for key in ('discriminant_factorization', 'field_discriminant',
                'power_order_discriminant', 'full_power_order_index'):
        if result[key] != expected[key]:
            raise ValueError(f'global order aggregate changed: {key}')
    print(json.dumps({key: result[key] for key in ('discriminant_factorization', 'field_discriminant')}, sort_keys=True))


if __name__ == '__main__':
    main()
