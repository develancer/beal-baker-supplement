"""Recompute the nonterminal Frey-curve reductions, using the published local tables."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

PROOF = Path(__file__).resolve().parent / "evidence/artifacts/m2/t1120-squarefree-radical-24"
CARTAN = PROOF / "fourth-cube-cartans"
EVEN = PROOF / "large-even-exponents"
SUPPORT = PROOF / "three-base-frobenius-support"
INTERVAL = PROOF / "low-mark-signed-intervals"


def require(condition, msg):
    if not condition:
        raise ArithmeticError(msg)


def run(code, *arguments):
    data = subprocess.check_output([sys.executable, "-I", "-B", str(code), *map(str, arguments)])
    return json.loads(data)


def read(path):
    return json.loads(path.read_bytes())


def high():
    folder = CARTAN / "run-v1"
    result = run(CARTAN / "audit.py", folder / "full-bank.json", folder / "full-lists.tsv")
    require(result == read(folder / "full-audit.stdout"), "prime family comparison")
    require(result["checked_signed_rows"] == 272 and result["survivor_count"] == 0,
            "nonempty prime-power interval")
    require(result["admitted_at_17"] == [[17,"27a1",-2,4],[17,"27a1",6,4]], "Cartan rows at 17")
    print("p=17 has two CM rows; 272 bounded rows for 19 <= p <= 151 have no signed base", flush=True)


def even():
    folder = EVEN / "run-v1"
    result = run(EVEN / "verify.py", folder / "full-survey.stdout")
    coverage = result.pop("coverage")
    require(result == read(folder / "full-verify.stdout"), "even exponent comparison")
    require(coverage == {
        "through": 1009,
        "intervals": {"22": {"lower": 2, "upper": 912838, "rows": 66},
                      "26": {"lower": 2, "upper": 18089, "rows": 32}},
        "row_base_combinations": 60826058,
    }, "even exponent coverage")
    require(len(result["lists"]) == 98 and not any(result["lists"].values()), "even exponent survivors")
    print("n=22,26: all 98 signed lists empty over 60,826,058 row/base combinations", flush=True)


def thirteen():
    with tempfile.TemporaryDirectory() as work:
        mask = Path(work) / "masks.json"
        caps = Path(work) / "caps.json"
        result = run(SUPPORT / "check.py", SUPPORT / "run-v1/full-survey.stdout")
        mask.write_text(json.dumps(result))
        result = run(SUPPORT / "rational.py", mask)
        require(result == read(SUPPORT / "run-v1/rational.stdout"), "support height bounds")
        caps.write_text(json.dumps(result))
        result = run(INTERVAL / "verify.py", caps)
        require(result == read(INTERVAL / "run-v1/full-survey.stdout"), "signed prime-13 bounds")
        rows = [r for key,r in result["rows"].items() if key.startswith("13:")]
        require(len(rows) == 4 and sum(2*(r["cap"]-1) for r in rows) == 9671501932
                and all(not r["witnesses"] for r in rows), "prime-13 intervals")
        print("p=13: four recomputed support bounds, 9,671,501,932 signed labels, no survivors", flush=True)


STAGES = (("high",high),("even",even),("thirteen",thirteen))


def run_stages(part):
    required = {"high","even","thirteen"} if part == "all" else {part}
    scheduled = [(name,action) for name,action in STAGES if name in required]
    require(len(scheduled) == len(required) and {name for name,_ in scheduled} == required,
            "incomplete or duplicate modular stage roster")
    completed = set()
    for name,action in scheduled:
        require(action.__name__ == name, f"incorrect modular action for {name}")
        action()
        completed.add(name)
    require(completed == required, "incomplete modular replay")
    if part == "all":
        print("Verified all three modular stages.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", choices=("all","high","even","thirteen"), default="all", nargs="?")
    run_stages(parser.parse_args().part)
