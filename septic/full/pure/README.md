# The six pure septic fields

[Extract the linked proof index](#proof-and-exact-arithmetic) · [Short version for the manuscript](manuscript.tex) · [Ordered-root cover](../fano-bridge.md) · [Original verification record](validation.json)

The proof excludes the pure fields \(\mathbb Q(\sqrt[7]{3\cdot5^b})\)
for \(1\le b\le6\) at every rational original parameter \(t\ne 0,1\).
It uses explicit Fano quartics, a rank bound from a full \(2\)-descent,
and a \(29\)-adic calculation over both embeddings of \(\mathbb Q(\sqrt{-7})\).
The proof explains the geometry, the exact source theorems used in the
descent, and the computations required to account for every paired disc.

## Proof and exact arithmetic

`archive.tar.zst` and `archive-extra.tar.zst` contain the exact equations and maps, the mathematical
dependency files for the descent and the \(29\)-adic calculation, the
producer and checker source programs, and their data. They preserve the relative layout
expected by the pinned arithmetic engines. `assemble.py` records how
they were constructed. A separate replay directory holds newly generated
certificates and logs.

The banks omit historical copies of publications, old toolchain files,
and retrieval metadata. [The provenance manifest](provenance.json)
records the exact omitted paths, their original byte counts and hashes,
and the historical readers that used them solely as file fingerprints.
`portable-reader.py` checks the source hash and exact guard text before
making these fingerprints optional for the named absent files. A supplied
copy still has to pass the original byte comparison. All arithmetic
inputs retain their original bytes and checks. The archives have pinned
SHA-256 digests. The member inventory records the size and SHA-256 of
each of the 5,596 supplied file paths, including archived hardlinks, and
the three aliases installed at extraction. These two files describe the
distributed archives. The original verification record linked above gives
the earlier runs and their archive versions. [Archive readback](archive-readback.json) · [Member inventory](bank-members.json.gz)

The fake-descent checker uses the verbatim degree-eight table from GAP
TransGrp 3.6.5, attributed to Conway, Hulpke and McKay. The data are
covered by the Artistic License 2.0. [Upstream source](https://github.com/hulpke/transgrp) · [Upstream licensing notice](licenses/gap-transgrp-LICENSE.txt) · [Artistic License 2.0](licenses/Artistic-2.0.txt)

Run the examples from this directory. They put the extracted banks and
generated results in the supplement's ignored `.replay/` directory. To
browse the proof without running the arithmetic, open
the `bank/proof.md` path printed by the command. The links to the
ordered-root cover and archived derivations resolve from that root.

```sh
python3 replay.py --extract-only --work ../../../.replay/pure-inputs
```

Use a Python 3.12 environment with SageMath and `gmpy2==2.3.0`, a normal
Python 3.12 interpreter, PARI/GP with `bnfcertify(B,1)`, and `zstd`.
The lab runs used SageMath 10.9 and GP 2.19.0. The script finds the tools
on `PATH`. Use `--sage-python /path/to/sage-python` and `--gp /path/to/gp`
to select a particular installation.

```sh
python3 replay.py --bank ../../../.replay/pure-inputs/bank --work ../../../.replay/pure-full --complete
```

You can also omit `--bank`. On first use the driver checks both archive
digests and extracts the files to `WORK/bank`. In either mode it checks
the full extracted inventory before proceeding, including when
`--extract-only` reuses `WORK/bank`. A valid prepared bank can be
reused without the compressed files present. On explicit reuse with
`--bank`, the driver compares the extracted reader pages with the
current supplement and prints a refresh command if they differ. The
replay can proceed after the arithmetic inventory passes. Run the
printed `--extract-only` command to update the pages. If the bank has
been renamed, the command specifies it with `--bank`. Keep the replay
work directory outside the bank.

Use `--upstream` with a task number from [the replay plan](upstream-plan.json)
to run a specified earlier exact checker. The driver checks the plan's
command arguments and output bindings against a fixed digest and compares
its list of 61 stages in 52 packages with the original verification record.
It checks each fresh output against the recorded certificate digest or the
required arithmetic fields in [the terminal results](upstream-results.json).
For each of the four checkers that queries a ledger, the driver
loads that checker's SHA-256-bound `accepted-inputs.json` into a temporary
read-only SQLite table. The paired-disc table has 149 rows. The original
full-record comparisons run against these tables, which are removed when
the checker exits. Each stage reads its frozen prerequisites from the bank
and writes fresh results under `WORK`.

The rank calculations use exact certificate data and the independent
ordinary class-group calculation. `--complete` checks that all required
earlier stages and all nine main calculations have completed. The main
calculations have the following roles.

| Stage | Calculation |
| --- | --- |
| `resolvent` | Both Fano orbits and all resolvent coefficients using formal Newton iteration at infinity. |
| `model` | The exact quartic smoothness tests and both directions of the original-parameter isomorphisms. |
| `class-group` | The unconditional degree-16 class-group certificate used in the descent. |
| `rank-at-5`, `rank-at-7`, `rank-at-2` | The local image restrictions giving the Selmer dimension bound of four. See **Global rank and the logarithm matrix** in the proof index and its links to the descent and three local arguments. |
| `class-arithmetic`, `logarithms` | The translated charts, divisor logarithms, Smith and kernel computations, and two-log uniqueness test. See **Whole paired discs and rational original parameters** and the linked proof of integral forms and logarithm tails. |
| `paired-discs` | Both 1,849-disc censuses and whole-output independent comparisons. Each orientation has five labelled known-point pairs and zero unresolved pairs. The proof index links the final point identifications and whole-disc argument. |

Use one or more `--stage` options to run selected computations. Each
stage writes logs under `WORK/logs`. To repeat an interrupted stage or
check an individual stage again, reuse the verified bank with a new work
directory. The four paired-disc subprocesses start from the beginning
of the selected stage. The top-level `make` commands keep one bank at
`WORK/pure/bank` and allocate a fresh `WORK/pure/run-*/` directory for
each full pure replay.

```sh
python3 replay.py --bank ../../../.replay/pure-inputs/bank --work ../../../.replay/pure-discs --stage paired-discs
python3 replay.py --bank ../../../.replay/pure-inputs/bank --work ../../../.replay/pure-discs-retry --stage paired-discs
```

A retry can extract successfully after an interrupted extraction. A hard
kill can leave a `bank-partial-*` directory in `WORK`, which can be removed
after the killed process has stopped to reclaim space. Fresh results are compared on their
uncompressed certificate bytes so gzip implementation differences are
permitted. The two archives together occupy 1.79 GiB. The checked
extraction took 3.7 seconds and occupied 2.10 GiB on the validation
machine. Checking a reused bank took 3.0 seconds.

With the distributed archives, SageMath 10.9 and Python 3.12.3, the
second review's `--bank ... --stage paired-discs` run took 15 minutes
37 seconds, including the bank check, and used 1.17 GiB of peak
resident memory. The first review's `--stage paired-discs` run took
11 minutes 42 seconds including extraction.
The prototype command
`python3 -B .work/review-septic-v1/compact-runner.py paired-discs class_group`
took 16 minutes 3 seconds. It ran the paired-disc chain and PARI
class-group certificate concurrently on an already extracted test
bank. In recorded individual runs, `--stage resolvent` took 5 seconds,
`--stage model` about 25 minutes, and `--stage class-group`
6 minutes 23 seconds. The second review measured the 61 upstream
checks in 28 minutes 17 seconds. `--complete` runs those checks and
all the main stages in the table.

The paired-disc certificates, checkpoints and logs added 396 MiB. Both
fresh full certificates matched the archived uncompressed SHA-256
`57112efc4fbd024a5051184dd1558df4d317a8589f41fea64c48729f9da1702f`.
The independent check writes the final counts to
`WORK/paired-discs/full-checker/output/verification.json`.

The quartic computation and the class-group certificate use GMP and
PARI/GP respectively. The paired-disc and local-image stages have
independent checker implementations. Checking the terminal tabulation
alone would leave the global rank, the global meaning of the computed
logarithms, and the passage from finite precision to whole discs open.
