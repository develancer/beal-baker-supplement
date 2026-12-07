"""Verify the strict height caps in the eight remaining literal Baker rows."""

import json
from pathlib import Path
from runpy import run_path

PARENT = Path(__file__).resolve().parents[2]
OLD = run_path(str(PARENT / "t1120-squarefree-radical-24/literal-baker-closure/replay.py"))
CAPS = {1: {25: (210, 209, 210), 26: (219, 218, 219), 27: (228, 227, 228),
            28: (237, 236, 237), 29: (246, 245, 246), 30: (255, 254, 255)},
        2: {25: (204, 202, 204), 26: (213, 211, 213)}}

if __name__ == "__main__":
    assert __debug__
    for loss, rows in CAPS.items():
        for k, caps in rows.items():
            for placement, cap in zip(OLD["PLACEMENTS"], caps, strict=True):
                OLD["reject_height"](k, loss, 2, cap, placement)
    print(json.dumps({"strict_binary_caps": CAPS, "placements": list(OLD["PLACEMENTS"])}, sort_keys=True))
