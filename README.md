# Verification supplement for the conditional Baker–Beal proof

This directory contains the proof source, written supplementary arguments, arithmetic programs and inputs for *A proof of the Beal conjecture under Baker’s explicit abc inequality* by Piotr T. Różański.

Companion submission attachment `baker-beal-2026-12-06-r9`.

| Path | Contents |
| --- | --- |
| [formal/](formal/README.md) | The single Lean source, its pinned toolchain and the precise interfaces to the written and computational proof. |
| [reduction/](reduction/README.md) | Exponent reduction, modular tests and exact power searches. |
| [fourth/](fourth/README.md) | The modular and isogeny argument for \((3,4,11)\). |
| [eleventh/](eleventh/README.md) | Radical and height bounds, domain generation and exact searches for \((3,5,11)\). |
| [septic/](septic/full/README.md) | The signed \((3,5,7)\) proof, including irreducibility, field enumeration and all seven field exclusions. |

## Run the checks

Run the commands from this directory. Reference wall times are from
component runs on x86-64 Linux with an Intel Core Ultra 7 265F.
Disk figures for arithmetic are additional workspace unless specified.

| Command | Proof section and work performed | Expected result | Measured time and disk |
|---|---|---|---|
| `make audit` | §2 and §5 bounds, finite controls and saved count streams, including both transcripts for each of the eight final carrier domains. §3 finite Fano and exceptional-field checks. | `Completed the quick verification.` | About 8 s, no persistent output. |
| `make regressions` | Coverage controls for the replay workflow, reduction, fourth-power, septic and eleventh-power checkers. | The tests accept the complete controls and reject the specified shortened inputs. | About 80 s, temporary workspace. |
| `make formal` | Theorem 1.1 and Corollary 1.2. Check the Lean source against the pinned mathlib cache. | Both principal types and their standard axiom lists. | 6 min 52 s after setup, 12.4 GiB peak memory in this run and 6.0 GiB for the prepared mathlib tree. |
| `make source-345` | Proposition 2.1, the local calculations in Siksek and Stoll’s proof for $(3,4,5)$. | 23 cases after the first local tests, followed by 13 empty quintic partial Selmer sets and the 10 rational-factor sets. | No persistent output. [Proof and commands](reduction/siksek-stoll/README.md) |
| `python3 -B verify.py --arithmetic --jobs 3 --work .replay/arithmetic` | Includes all nine stages for Proposition 4.1 and Appendix A, the fixed-field and modular checks, and compiled controls. The quick audit runs first. | `Completed the arithmetic verification.` | 4 min 56 s with three workers, 84 KiB of retained output. |
| `python3 -B reduction/powers.py all --jobs 8 --work .replay/powers` | Proposition 2.1. Run the native exact reduction searches. | 2,345 completed jobs and zero primitive repeated-prime hits. | With eight workers, 1 min 6 s for the lower searches and 4 min 38 s for the literal searches. About 88 MiB of checkpoints in total. |
| `make eleventh-bands JOBS=8 WORK=.replay/bands` | Proposition 5.1 through height $2^{201}$. Regenerate bounds and the carrier domains, then run the native height searches. | Empty primitive lists and `Completed the eleventh-bands verification.` | See the [height-band timings and checkpoint costs](eleventh/README.md). |
| `python3 -B septic/full/pure/replay.py --extract-only --work .replay/pure-inputs` | Lemma 3.2, pure-field inputs. Verify and extract both archives, or recheck every file in an existing bank. | Prints the path to the checked proof index. | 3.7 s to extract, 3.0 s to check the cache, 2.10 GiB unpacked. |
| `python3 -B septic/full/pure/replay.py --bank .replay/pure-inputs/bank --stage paired-discs --work .replay/discs` | Lemma 3.2, pure-field discs. Use the checked bank to recompute the full paired-disc certificates and compare both outputs. | 3,698 disc pairs, with five known and zero unresolved in each orientation. | 15 min 37 s with an existing checked bank and about 396 MiB of outputs beyond the bank. |
| `make septic JOBS=8 WORK=.replay/septic` | Proposition 3.1. Check irreducibility, regenerate the primary Hunter census, and run the pure and exceptional calculations. | Seven fields and their exclusions, then `Completed the septic verification.` | Fresh primary Hunter check 17 min 23 s with eight workers and 368 MiB of workspace. The 61 pure upstream checks took 28 min 17 s. See the [septic guide](septic/full/README.md) for separate stages. |

`make verify JOBS=8 WORK=.replay/full` runs the whole proof workflow,
including the Siksek–Stoll replay, the full reduction searches and all
sixteen high radical rows of Proposition 5.1.
`make reproduce JOBS=8 WORK=.replay/independent`
also runs the second, independent Hunter enumeration. Run
`python3 -B eleventh/reference.py --row 1 33` to reproduce the optional
elementary comparison in §5 with 1,233,929 nonunit visits. The component runs
include both complete Hunter enumerations. The checks for this revision
were performed by component. Use the same `WORK` to resume height
chunks, high-row shards, reduction jobs and compatible Hunter norm blocks.
The Hunter runner validates algorithm and input provenance before reusing
a block. [Hunter checkpoint format and commands](septic/full/hunter/README.md)
The Hunter census uses the requested worker count, with at most six
workers to build its sieve banks. Each invocation verifies
`WORK/pure/bank` and runs the pure stages in a new `WORK/pure/run-*/`
directory. This repeats the pure calculation while leaving the earlier
logs available. To resume just the later searches, run
`make eleventh-bands` with the original `WORK`, or point the individual
reduction and high-support commands to their original subdirectories
`WORK/powers`, `WORK/high-carriers`, `WORK/high-coprime` or
`WORK/high-complements`. Use an empty work directory to measure a fresh
run. The two full targets print `Completed the replay verification.`
on success.
[High-support commands and counts](eleventh/README.md) · [Hunter replay](septic/full/hunter/README.md)

The regression tests exercise omitted intervals and skipped root tests,
incomplete assignment and witness lists, missing Hunter blocks and
changes to Hunter build settings. The full arithmetic runs remain the
replays in the table.

The full calculation uses Python 3.12 with SymPy, SageMath with gmpy2 and
cypari2, PARI/GP with `bnfcertify(B,1)`, GMP with C++ headers, FLINT,
OpenSSL development files, and zstd. Use a 64-bit C++ compiler with C++20
and 128-bit integer support (`__int128_t`), together with the OpenMP
headers and runtime. The reference environment is Python 3.12.3 with
SymPy 1.12, SageMath 10.9 with Python 3.12.13 and gmpy2 2.3.0, PARI/GP
2.19.0, GCC 13.3 and FLINT 3.3.1.

The verification commands use the installed tools on `PATH`. Sage checks use the Python interpreter provided by the installed `sage` command, or `python3` on `PATH` when SageMath is installed as Python modules. Use absolute paths for custom installations.
Run the Python checkers with assertions enabled.

- The top-level driver uses `SAGE_PYTHON` for a Python executable with SageMath and `GP` for a PARI/GP executable. `SEPTIC_GP` and `FOURTH_GP` override `GP` for those parts. For a direct `fourth/verify.py` command with GP off `PATH`, pass `--gp /absolute/path/to/gp`.
- Set `ARITH_PREFIX` to an installation prefix for GMP and FLINT. If it also provides `bin/python` or `bin/gp`, the full verifier uses those executables unless you select another one. `CXX` accepts a compiler command with shell-style quoting and optional arguments, for example `CXX='c++ -pipe'`.
- Set `LAKE` to a particular Lake executable and `MATHLIB_WORKSPACE` to a prepared project with the pinned mathlib cache. The default Lake project is `formal/`. [Lean setup](formal/README.md)

For the direct reduction command in the table, a nonstandard GMP installation
requires explicit compiler and linker flags. Set `ARITH_PREFIX` to that
installation's prefix and run

~~~sh
CPPFLAGS="-I$ARITH_PREFIX/include" \
LDFLAGS="-L$ARITH_PREFIX/lib -Wl,-rpath,$ARITH_PREFIX/lib" \
  python3 -B reduction/powers.py all --jobs 5 --work .replay/powers
~~~

## Large proof inputs

The two input banks in `septic/full/pure/` contain the exact programs and certificate inputs used in the pure-field replay. Together they occupy 1.79 GiB. The compact banks omit the historical publication copies, HTTP response captures and packaged tool binaries. The retained GAP TransGrp table has its attribution and license in the pure-field supplement. The paired-disc checker builds a temporary read-only table from the supplied frozen records. A Beal Lab installation or database is unnecessary. [Pure-field replay and input provenance](septic/full/pure/README.md)

The verifier checks both archive digests before extraction and every
extracted member before reuse. Both files exceed GitHub’s 100 MiB limit
for regular Git files. The repository attributes select Git LFS for
these two paths. In a clone that has Git LFS pointer files, run
`git lfs pull` before verifying the septic case.
[GitHub file size limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)
