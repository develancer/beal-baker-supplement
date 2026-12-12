"""Immutable row parameters for the high carrier domain."""

from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path


ELEVENTH = Path(__file__).resolve().parents[1]
BOUNDS = ELEVENTH / "inputs/bounds"
SQUAREFREE = BOUNDS / "envelopes.json"
SQUAREFREE_SHA256 = "2802c83d304c70dc8f97856b5bfcc5d95191daaaa596125c8b2d94424323dd75"
CARRIER_HEIGHTS = BOUNDS / "carrier-heights.json"
LITERAL_ENDPOINTS = BOUNDS / "literal-endpoints.json"
CUTOFFS = (109, 127, 149, 173, 199, 251, 313)
ROWS = ("2-25", "2-26", *(f"1-{k}" for k in range(25, 31)))
LOWER = 2**201
SOURCE_INPUTS = (CARRIER_HEIGHTS, LITERAL_ENDPOINTS, SQUAREFREE)


@dataclass(frozen=True)
class Parameters:
    loss: int
    support: int
    height_bits: int
    b_cap: int
    radical_cap: int


def squarefree_rows():
    """Read the exact bytes checked by the independent envelope calculation."""
    data = SQUAREFREE.read_bytes()
    if sha256(data).hexdigest() != SQUAREFREE_SHA256:
        raise ValueError("squarefree envelope table differs from the checked input")
    return json.loads(data)["rows"]


def parameters(label):
    loss, k = map(int, label.split("-"))
    h = max(json.loads(CARRIER_HEIGHTS.read_bytes())["strict_binary_caps"][str(loss)][str(k)])
    if loss == 1:
        records = [row for row in squarefree_rows() if row["k"] == k]
        assert len(records) == 3 and all(row["primorial"] == records[0]["primorial"] for row in records)
        assert h == max(row["height_exponent"] for row in records)
        upper_b = max(row["b_cap"] for row in records)
        upper_r = (max(row["radical_thousandths"] for row in records) * records[0]["primorial"] - 1) // 1000
    else:
        replay = json.loads(LITERAL_ENDPOINTS.read_bytes())
        upper_b = replay["D2_b_inclusive"][str(k)]
        upper_r = (max(replay["D2_radical_thousandths"][str(k)]) * {25: 2305567963945518424753102147331756070,
                      26: 232862364358497360900063316880507363070}[k] - 1) // 1000
    return Parameters(loss, k, h, upper_b, upper_r)
