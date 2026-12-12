"""Verify the strict height caps in the eight remaining literal Baker rows."""

import json
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
LITERAL = run_path(str(HERE / "check_literal.py"))
CAPS = {1: {25: (210, 209, 210), 26: (219, 218, 219), 27: (228, 227, 228),
            28: (237, 236, 237), 29: (246, 245, 246), 30: (255, 254, 255)},
        2: {25: (204, 202, 204), 26: (213, 211, 213)}}

if __name__ == "__main__":
    assert __debug__
    for loss, rows in CAPS.items():
        for k, caps in rows.items():
            for placement, cap in zip(LITERAL["PLACEMENTS"], caps, strict=True):
                LITERAL["reject_height"](k, loss, 2, cap, placement)
    print(json.dumps({"strict_binary_caps": CAPS, "placements": list(LITERAL["PLACEMENTS"])}, sort_keys=True))
