"""Audit the archived native streams for the two upper bands and their exact geometry."""
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import tarfile

HERE = Path(__file__).resolve().parent
TRANSCRIPTS = HERE / "transcripts"
UPPER_BANDS = TRANSCRIPTS / "upper-bands"
SUMMARY = UPPER_BANDS / "full-summary-v1"
tools = run_path(str(UPPER_BANDS / "verify.py"))
require = tools["require"]


def main():
    tools["reference_controls"]()
    abstract, omitted = tools["roster"]()
    require(len(abstract) == 436 and len(omitted) == 720, "batch roster")
    counts, equality, segments = [], [], 0
    with tarfile.open(TRANSCRIPTS / "literal-streams.tar.gz",mode="r|gz") as archive:
        def entry(route):
            obj = archive.next()
            name = f"batch-{index:04}/{route}.stdout"
            require(obj is not None and obj.name == name and obj.isfile(), ("expected stream",name))
            return archive.extractfile(obj).read()
        for index,(q,bases) in enumerate(abstract):
            fields = {b:tools["spans"](q,b) for b in bases}
            forward = [json.loads(l) for l in entry("forward").splitlines()]
            independent = json.loads(entry("independent"))
            expected, hits = [], []
            for b,row in zip(bases,forward,strict=True):
                sizes,w = tools["audit_forward"](row,q,b,fields[b])
                tools["endpoint_controls"](q,b,fields[b],set(map(tuple,w)))
                expected.append([q,b,*sizes])
                hits.extend(w)
            other, totals, num = tools["audit_independent"](independent,q,bases,fields,index)
            require(sorted(hits) == other and [sum(r[i] for r in expected) for i in (2,3,4)] == totals,
                    ("independent auditors differ",index))
            equality.extend(hits)
            counts.extend(expected)
            segments += num
        require(archive.next() is None, "additional archived stream")
    counts_bytes = "".join(" ".join(map(str,row))+"\n" for row in counts).encode("ascii")
    totals = [sum(row[i] for row in counts) for i in (2,3,4)]
    result = json.loads((SUMMARY / "result.json").read_bytes())
    require(counts_bytes == (SUMMARY / "counts.tsv").read_bytes() and
            sha256(counts_bytes).hexdigest() == result["ordered_counts_sha256"], "all ordered counts")
    require(result["complete"] is True and result["counts"] == totals and
            len(counts) == result["retained_labels"] == 10434 and segments == 325866, "search geometry")
    require(equality == result["equalities"] == [[14,2**28,2**10,2**47,0,2**10]], "signed power equalities")
    require(sum(totals)==913459726179393,"signed pair count")
    print(f"{len(abstract)} pairs of streams, {len(counts)} retained pivots, {segments} segments; "
          f"{sum(totals):,} signed pairs, one equality with gcd 1024")


if __name__ == "__main__":
    main()
