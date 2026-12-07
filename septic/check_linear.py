"""Check the rank-13 minor and affine solution set in integer arithmetic."""

import json
from pathlib import Path

from independence import determinant


def main():
    data = json.loads(Path(__file__).with_name("global-rows.json").read_text())
    rows, target = data["rows"], data["target"]
    assert len(rows) == len(target) == 26 and all(len(row) == 16 for row in rows)
    keep, cols = data["minor_rows_zero_based"], data["minor_columns_zero_based"]
    assert len(keep) == len(set(keep)) == len(cols) == len(set(cols)) == 13
    minor = [[rows[i][j] for j in cols] for i in keep]
    det = determinant(minor)
    assert det % 5
    constant = [1,1,0,3,1,0,1,0,0,0,0,0,4,0,0,1]
    for row, rhs in zip(rows,target):
        assert (sum(a*b for a,b in zip(row,constant)) - rhs) % 5 == 0
        # The three directions have different pivot coordinates 11, 12 and 14.
        assert row[10] == 0 and row[11] == row[12] and row[13] == row[14]
    print(f"Rank 13, witnessed by a minor of determinant {det} ({det%5} modulo 5).")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertion checks execute.")
    main()
