# The six pure septic fields

The [written proof](proof.md) excludes the six fields \(\mathbb Q(\sqrt[7]{3\cdot5^b})\), \(1\le b\le6\), at every rational original parameter \(t\ne0,1\). Its [derivations](proof/README.md) cover the quotient models, rank bound, and whole-disc argument and can be read directly in Git. The [ordered-root cover](../fano-bridge.md) explains the specialization step, and the [manuscript summary](manuscript.tex) gives a shorter account.

## Prepare the arithmetic bank

From the supplement root, fetch the Git LFS archive when you want to run the arithmetic.

```sh
git lfs pull --include="septic/full/pure/bank.tar.zst"
```

Run the remaining examples from this directory. The first command checks and extracts the bank and prints the path to its proof index. It needs Python 3 and zstd.

```sh
python3 -B replay.py --extract-only --work ../../../.replay/pure-inputs
```

`bank.tar.zst` occupies 1,394,389,172 bytes (1.30 GiB). The replayer checks its SHA-256, extracts into a temporary directory, reconstructs the gzip files with shared payloads, and compares all 5,599 files with the original [path and SHA-256 inventory](bank-members.json.gz). Only then does it install the bank. Preparing a bank once lets later replays verify and reuse it.

The `r9` tag preserves the original two archives, which occupy 1,921,125,121 bytes (1.79 GiB). To use them with the current replayer, place both LFS file contents in the same directory and pass `--archive /path/to/archive.tar.zst`. The [original archive readback](provenance/archive-readback.json) and the [supplementary path list](provenance/archive-extra-paths.txt) describe that distribution. [Omitted historical source fingerprints](provenance.json) are bound to their exact paths and the source guards that used them.

The fake-descent checker uses the verbatim degree-eight table from GAP TransGrp 3.6.5, attributed to Conway, Hulpke and McKay. [Upstream source](https://github.com/hulpke/transgrp) · [Copyright notice](licenses/gap-transgrp-LICENSE.txt) · [Artistic License 2.0](licenses/Artistic-2.0.txt)

## Replay the arithmetic

Use SageMath with `gmpy2==2.3.0` and PARI/GP with `bnfcertify(B,1)`. The reference runs used Python 3.12.3, SageMath 10.9 and GP 2.19.0. Use `--sage-python /path/to/sage-python` and `--gp /path/to/gp` to select executables.

```sh
python3 -B replay.py --bank ../../../.replay/pure-inputs/bank --work ../../../.replay/pure-full --complete
```

`--complete` runs all 61 upstream checks and the nine calculations below. Each stage reads its frozen inputs from the bank and writes certificates and logs in the separate work directory. [Replay plan](upstream-plan.json) · [Expected arithmetic outputs](upstream-results.json) · [Original verification record](validation.json)

| Stage | Calculation |
| --- | --- |
| `resolvent` | Both Fano orbits and the full resolvent coefficients. |
| `model` | Smoothness of the quartics and both compositions of the isomorphisms preserving the original parameter. |
| `class-group` | Unconditional degree-16 class-group certificate. |
| `rank-at-5`, `rank-at-7`, `rank-at-2` | Local image restrictions for the global Selmer dimension bound of four. |
| `class-arithmetic`, `logarithms` | Translated charts, divisor logs, and the two-log uniqueness test. |
| `paired-discs` | Both 1,849-disc censuses and independent whole-output comparisons. Each orientation has five labelled known-point pairs and zero unresolved pairs. |

Use `--stage NAME` for a single calculation or `--upstream NUMBER` for one upstream package. Repeat either option to select several calculations. Reuse the bank and give a fresh `--work` directory for a new run.

```sh
python3 -B replay.py --bank ../../../.replay/pure-inputs/bank --work ../../../.replay/pure-discs --stage paired-discs
```

The paired-disc output is in `WORK/paired-discs/full-checker/output/verification.json`. The verification compares each uncompressed certificate, allowing different gzip implementation details in newly generated outputs. The proof explains how the finite precision bounds imply statements on whole discs.

## Paired discs in Lean

`FanoDiscs.model` describes the two orders of the places above 29.
Lean enumerates the projective residue points of both quartics and
checks the 43 centres at each place. The ordered pairs number 1,849
in each order. The kernel reconstructs the normalized equations from
the finite jets and the kernel rows, then checks the raw and affine
exclusions and all 78 terminal systems. An invertible two-by-two
linear term gives uniqueness for the two selected equations at the
computed precision. The third equation excludes 68 pairs. The
remaining five pairs in each order are the named point discs.

`RationalFanoDiscTransfer` supplies the chart assignment for an actual
specialized point, the correspondence between its maps and logarithms
and the finite equations, and the known-disc identification for the
original parameter. Lean checks the left kernels of the recorded
logarithm matrices modulo the seventh power of 29. The written proof derives these inputs from the
rank bound and the whole-disc uniqueness calculation. The native
`paired-discs` stage derives the arithmetic from its verified bank
and independently reproduces the two ordered lists. [Written proof and local calculation](proof.md)

To rebuild the compact archive from a verified bank, use the command below. The distributed byte digest in `replay.py` corresponds to zstd 1.5.5. The original archive builder and size record document the earlier distribution.

```sh
python3 -B compact-bank.py --bank ../../../.replay/pure-inputs/bank --output ../../../.replay/bank.tar.zst
```
