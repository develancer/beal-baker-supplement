#!/usr/bin/env python3
"""Read the eight complete transcripts or reproduce them from the attached algorithms."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from gzip import decompress
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, prod
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile

from domain.inputs import LOWER, ROWS, parameters

HERE = Path(__file__).resolve().parent
DATA = HERE / "records"
COLUMNS = ("labels", "coprime", "root_classes", "positive", "negative", "witnessed")
METHODS = ("digit", "newton")
TILE_SHAPES = {
    "1-25": (8, 1), "1-26": (4, 1), "1-27": (4, 1), "1-28": (2, 2),
    "1-29": (3, 2), "1-30": (4, 2), "2-25": (6, 1), "2-26": (6, 1),
}
# Each digest covers the decoded divisor and pivot banks followed by all tile
# streams in order. Each member enters the outer SHA-256 by its 32-byte digest.
ARCHIVED_ROWS = {
    "1-25": "356bc4e42426d674e442be5ae7cd605da3badf354cf0be34a3085848e7e12045",
    "1-26": "27d70565d7d566cf5317b0d7563dd0b2520c8a22b8097ac3d3f1523528594074",
    "1-27": "653ca81080d882885c9b0c69129eeac003c0307336bd9e102b8f37223f1fa629",
    "1-28": "8c63b10091c2fa666a5262887466e3492b22db27ab63aa3e8ef56eb5915775d4",
    "1-29": "93bb69c6b1e5900dcf0b421a87b23f18775a670de7dbdcb3fa85c1779e718f44",
    "1-30": "b1cb6e1fab2253a74c6b4f080cdf31d326046fcab088262692fd12ef89ec04a5",
    "2-25": "2d983f36af339938a4388a8ee64c74f7304c4a36516eae602b02ac250579305f",
    "2-26": "bb1d47fe88640d1eb7bf441ac624cf65ac4e21e871f0487357d3c82591821e6e",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


@lru_cache(maxsize=1)
def expected_rows():
    rows = json.loads((DATA / "expected.json").read_bytes())
    require(isinstance(rows, dict), "records/expected.json must contain a row object")
    missing = sorted(set(ROWS) - rows.keys())
    extra = sorted(rows.keys() - set(ROWS))
    require(not missing and not extra,
            f"records/expected.json row keys differ from the required carrier rows "
            f"(missing {missing}, unexpected {extra})")
    require(set(ROWS) == set(TILE_SHAPES) == set(ARCHIVED_ROWS) and len(ROWS) == len(TILE_SHAPES),
            "carrier case roster differs from the eight certified layouts")
    return rows


def digest(content):
    return sha256(content).hexdigest()


def chunks(lines, count):
    size = (len(lines) + count - 1) // count
    return [lines[i:i+size] for i in range(0, len(lines), size)]


def proved_height_interval(row):
    exponent = parameters(row).height_bits
    upper = 2**exponent
    require(LOWER < upper, f"{row} empty proved height interval")
    return LOWER, upper


def required_tiles(row):
    dcount, bcount = TILE_SHAPES[row]
    return [f"tile-{i:03}-{j:03}" for i, j in product(range(dcount), range(bcount))]


def check_completed(completed, required, scope):
    actual = set(completed)
    require(len(completed) == len(actual) and actual == required,
            f"{scope}: incomplete or duplicate completion roster; "
            f"missing {sorted(required - actual)}, unexpected {sorted(actual - required)}")
    return len(actual)


def read_row(row):
    directory = DATA / row
    params = json.loads((directory / "domain.json").read_bytes())
    lower, upper = proved_height_interval(row)
    exponent = upper.bit_length() - 1
    expected = expected_rows()[row]
    saved_exponent = expected.get("height_upper_exponent")
    require(type(saved_exponent) is int and saved_exponent == exponent,
            f"{row} expected.json height exponent must equal the proved value {exponent}")
    height_fields = {"height_exponent": exponent, "height_lower_exclusive": lower,
                     "height_upper_inclusive": upper}
    require(all(type(params.get(key)) is int and params[key] == value for key, value in height_fields.items()),
            f"{row} domain.json height interval must equal the proved interval (2^{lower.bit_length()-1}, 2^{exponent}]")
    divisors, pivots = [decompress((directory / (name+".tsv.gz")).read_bytes()).splitlines(True)
                        for name in ("divisors", "pivots")]
    cells = sorted(directory.glob("tile-*-*"))
    dcount, bcount = TILE_SHAPES[row]
    coords = list(product(range(dcount), range(bcount)))
    require([cell.name for cell in cells] == required_tiles(row), f"{row} incomplete partition")
    ds, bs = chunks(divisors, dcount), chunks(pivots, bcount)
    require(len(ds) == dcount and len(bs) == bcount, f"{row} empty carrier tile")
    labels = [tuple(map(int, line.split())) for line in divisors]
    require(len(labels) == len(set(d for d, *_ in labels)) == expected["divisors"], row)
    primes = {p for p in range(7,110) if all(p % q for q in range(2,isqrt(p)+1))}
    for d, *factors in labels:
        require(factors == sorted(set(factors)) and set(factors) <= primes and prod(factors)==d, row)
        require((d//min(factors))**15 <= upper < d**15 and len(factors)*d**5 < 2**128, row)
    bases = [int(x) for x in pivots]
    require(bases == sorted(set(bases)) and len(bases) == expected["pivots"], row)
    require(all(gcd(b,30)>1 and b%31 not in (10,21) and b**11 <= upper for b in bases), row)
    return params, divisors, pivots, [(cell, ds[i], bs[j]) for cell,(i,j) in zip(cells,coords)]


def carrier_count_rows(output, divisors, pivots, scope):
    divisor_labels = [int(line.split()[0]) for line in divisors.splitlines()]
    pivot_count = len(pivots.split())
    require(divisor_labels and pivot_count, f"{scope}: empty carrier input")
    labels = [(d, degree) for d in divisor_labels for degree in (3, 5)]
    rows = output.splitlines()
    require(len(rows) == len(labels), f"{scope}: carrier count row coverage")
    totals = [0] * len(COLUMNS)
    for row, label in zip(rows, labels, strict=True):
        fields = row.split()
        require(len(fields) == 10 and fields[0] == b"C",
                f"{scope} {label}: witness or malformed carrier count record")
        d, degree, tested, coprime, roots, plus, minus, witnessed = map(int, fields[1:-1])
        require((d, degree) == label, f"{scope} {label}: divisor or degree out of order")
        require(tested == pivot_count, f"{scope} {label}: incorrect pivot count")
        require(witnessed == 0, f"{scope} {label}: nonzero witness count")
        require(0 <= coprime <= tested and 0 <= plus <= roots and 0 <= minus <= roots,
                f"{scope} {label}: invalid carrier counters")
        require(len(fields[-1]) == 64 and len(bytes.fromhex(fields[-1].decode("ascii"))) == 32,
                f"{scope} {label}: invalid carrier digest")
        for i, count in enumerate((tested, coprime, roots, plus, minus, witnessed)):
            totals[i] += count
    return len(rows), totals


def audit_row(row):
    params, divisors, pivots, cells = read_row(row)
    archived = sha256()
    for bank in (divisors, pivots):
        archived.update(sha256(b"".join(bank)).digest())
    totals = [0]*len(COLUMNS)
    for cell, ds, bs in cells:
        divisor_bytes, pivot_bytes = b"".join(ds), b"".join(bs)
        binding = json.loads((cell/"slice.json").read_bytes())
        require(binding == {"d_part_sha256": digest(divisor_bytes), "b_part_sha256": digest(pivot_bytes)}, cell)
        raw = decompress((cell/"original.gz").read_bytes())
        require(raw == decompress((cell/"alternate.gz").read_bytes()), cell)
        archived.update(sha256(raw).digest())
        _, counts = carrier_count_rows(raw, divisor_bytes, pivot_bytes, cell)
        totals = [a + b for a, b in zip(totals, counts, strict=True)]
    require(archived.hexdigest() == ARCHIVED_ROWS[row], f"{row}: stored carrier bank and streams digest")
    result = dict(zip(COLUMNS, totals))
    require(result == expected_rows()[row]["aggregate"] and totals[0] == params["carrier_labeled_overcover"], row)
    return result


def regenerate_domain(job):
    row, method = job
    sys.path.insert(0,str(HERE/"domain"))
    if method=="digit":
        from forward import domain
    else:
        from check import domain
    params = parameters(row)
    q, _, _, _, bad, bases, ds, details = domain(params)
    expected, divisors, pivots, _ = read_row(row)
    require(q==expected["q"] and bad==[10,21] and
            details["quota_sha256"]==expected["quota_sha256"], row)
    require(pivots==[f"{b}\n".encode() for b in bases], f"{row} pivots")
    require(divisors==[("\t".join(map(str,d))+"\n").encode() for d in ds], f"{row} divisors")
    print(f"{row} {method} exact domain regenerated",flush=True)
    return row, method


def build_engines(work):
    compiler = shlex.split(os.environ.get("CXX", "g++"))
    prefix = os.environ.get("ARITH_PREFIX")
    flags = [] if not prefix else ["-I",str(Path(prefix)/"include"),"-L",str(Path(prefix)/"lib"),
                                  "-Wl,-rpath,"+str(Path(prefix)/"lib")]
    for method in METHODS:
        subprocess.run([*compiler,"-std=c++20","-O3",*flags,
                        str(HERE/"engines"/(method+".cpp")),"-lgmpxx","-lgmp","-lcrypto",
                        "-o",str(work/method)],check=True)


def control(work):
    path = HERE/"controls"
    rows=json.loads((path/"result.json").read_bytes())
    high = max(max(a**5,b,c**3) for _,b,_,_,_,a,c in rows["inclusive"]["witnesses"])
    for name, low, top in (("inclusive",0,high),("narrow",high,high+1)):
        for method in METHODS:
            raw=subprocess.check_output([work/method,path/"divisors.tsv",path/"pivots.tsv",
                                         "1",str(low),str(top),"--dump"])
            require(digest(raw)==rows[name]["stdout_sha256"], f"{name} control {method}")
    witnesses=rows["inclusive"]["witnesses"]
    require({w[4] for w in witnesses}=={0,1,2} and {w[2] for w in witnesses}=={3,5},"placements")
    for d,b,e,sign,chart,a,c in witnesses:
        require(max(a**5,b,c**3)*2==a**5+b+c**3 and gcd(a,b)*gcd(b,c)*gcd(c,a)==1,"control equality")
        require((a if e==3 else c)%d==0,"control divisor")


def replay_cell(job):
    work, receipts, row, cell, method, executable_digest = job
    dest=work/(row+"-"+cell.name)
    reference="original.gz" if method=="digit" else "alternate.gz"
    lower, upper = proved_height_interval(row)
    expected = decompress((cell/reference).read_bytes())
    receipt = receipts / row / cell.name / (method+".json")
    binding = {
        "executable_sha256": executable_digest,
        "divisors_sha256": digest((dest/"d.tsv").read_bytes()),
        "pivots_sha256": digest((dest/"b.tsv").read_bytes()),
        "height_interval": [lower, upper],
        "stdout_sha256": digest(expected),
    }
    if receipt.is_file():
        require(json.loads(receipt.read_bytes())==binding, f"changed checkpoint {receipt}")
        print(f"{row} {cell.name} {method} checkpoint validated",flush=True)
        return row, cell.name, method
    raw=subprocess.check_output([work/method,dest/"d.tsv",dest/"b.tsv","11",str(lower),str(upper)])
    require(raw==expected,f"{row} {cell.name} {method}")
    receipt.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=receipt.parent, delete=False) as out:
        temporary=Path(out.name)
        try:
            json.dump(binding, out, sort_keys=True)
            out.write("\n")
            out.close()
            temporary.replace(receipt)
        finally:
            temporary.unlink(missing_ok=True)
    print(f"{row} {cell.name} {method} reproduced",flush=True)
    return row, cell.name, method


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", choices=sorted(ROWS))
    parser.add_argument("--domains",action="store_true",help="regenerate both prime-quota constructions")
    parser.add_argument("--native",action="store_true",help="recompute every selected native cell")
    parser.add_argument("--pilot",action="store_true",help="compile and run known positive controls")
    parser.add_argument("--jobs",type=int,default=1)
    parser.add_argument("--work",type=Path,help="keep validated native tile checkpoints here")
    args=parser.parse_args()
    rows = sorted(ROWS) if args.rows is None else args.rows
    require(__debug__ and args.jobs>=1 and len(set(rows))==len(rows),"normal Python and distinct rows required")
    require(len(METHODS) == 2 and set(METHODS) == {"digit", "newton"}, "both required carrier engines")
    expected_rows()
    if args.rows is None:
        scope = f"all {len(ROWS)} required rows (default)"
    elif len(rows) == len(ROWS):
        scope = f"all {len(ROWS)} required rows (explicit selection)"
    else:
        scope = f"explicit subset of {len(rows)} of {len(ROWS)} required rows"
    print(f"Checking {scope} [{', '.join(rows)}]", flush=True)
    total=0
    for row in rows:
        counts=audit_row(row)
        total+=counts["labels"]
        print(row,counts,flush=True)
    print(f"Paired stored transcripts cover {total} carrier labels for {scope}",flush=True)
    if args.domains:
        from concurrent.futures import ProcessPoolExecutor
        required = set(product(rows, METHODS))
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            completed = list(pool.map(regenerate_domain, product(rows, METHODS)))
        count = check_completed(completed, required, "exact carrier domains")
        print(f"Verified all {count} row and method domain checks for {scope}", flush=True)
    if args.pilot or args.native:
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)
            build_engines(work)
            control(work)
            print("Both native engines recovered the three control placements and strict boundary",flush=True)
            jobs=[]
            if args.native:
                required = {(row, tile, method) for row in rows for tile in required_tiles(row) for method in METHODS}
                receipts=args.work.resolve() if args.work else work/"receipts"
                binary_digests={method:digest((work/method).read_bytes()) for method in METHODS}
                for row in rows:
                    for cell, ds, bs in read_row(row)[3]:
                        dest=work/(row+"-"+cell.name)
                        dest.mkdir()
                        (dest/"d.tsv").write_bytes(b"".join(ds))
                        (dest/"b.tsv").write_bytes(b"".join(bs))
                        jobs.extend((work,receipts,row,cell,m,binary_digests[m]) for m in METHODS)
                with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                    completed = list(pool.map(replay_cell, jobs))
                count = check_completed(completed, required, "native carrier tiles")
                print(f"Verified all {count} tile and method replays for {scope}", flush=True)


if __name__=="__main__":
    main()
