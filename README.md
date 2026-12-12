# Verification supplement for the conditional Baker–Beal proof

Revision `r10` accompanies [version 3 of *A proof of the Beal conjecture under Baker’s explicit abc inequality*](https://hexagonmath.org/2612.00637v3) by Piotr T. Różański.

## Check the Lean proof

The single proof file is [formal/BakerBeal.lean](formal/BakerBeal.lean). Start with `BakerBeal.ProofInputs`, `BakerBeal.pointwise_bound` and `BakerBeal.common_prime`. `ProofInputs` specifies the cited results and arithmetic obligations. `common_prime` takes the strict Baker inequality as a separate argument.

| Manuscript statement | Lean declaration |
| --- | --- |
| Theorem 1.1 | `BakerBeal.pointwise_bound` |
| Corollary 1.2 | `BakerBeal.common_prime` |

Install Lean via elan, then prepare the pinned mathlib project.

```sh
cd formal
lake exe cache get
./check.sh
```

From the repository root, `make formal` runs the same check. It uses `--trust=0`, treats warnings as errors, and fails if either principal theorem depends on an axiom beyond the three standard Lean axioms. The [Lean guide](formal/README.md) maps each input to its source, written argument and replay.

## Replay the arithmetic

For a proof-reading or Lean-only checkout, clone with `GIT_LFS_SKIP_SMUDGE=1`. The [written septic proof](septic/README.md) also works in that checkout. To replay all the arithmetic, obtain the pure-field bank and run the complete workflow from the repository root.

```sh
git lfs pull --include="septic/full/pure/bank.tar.zst"
make verify JOBS=8 WORK=.replay/full
```

This checks Lean first, then runs the four arithmetic sections below. Each section can run on its own with the same options. The guides give the individual scripts, input formats and expected results.

| Command | Arithmetic reproduced | Guide |
| --- | --- | --- |
| `make reduction` | §2. Exact height and exponent comparisons, the five low-height marked rows, the complete literal exponent-13 and exponent-14 searches, and the modular comparisons, including the Frey newform enumeration. Also replays the finite local and partial Selmer calculations for the cited \((3,4,5)\) classification. | [Reduction](reduction/README.md) |
| `make septic` | §3, \((3,5,7)\). The irreducibility descents, Hunter census, pure-field rank and paired-disc calculations, and exceptional-field class and unit arithmetic. | [Septic case](septic/README.md) |
| `make fourth` | §4 and Appendix A, \((3,4,11)\). All nine stages, including the fixed modular rows, two characteristic-five twists, the class and unit calculation and both outer signed searches. | [Fourth-power case](fourth/README.md) |
| `make eleventh` | §5, \((3,5,11)\). Exact domain bounds, all bands through \(2^{201}\), the nineteen higher carrier searches and the eight prime-product searches. | [Eleventh-power case](eleventh/README.md) |

Use the same `WORK` to resume validated reduction jobs, Hunter blocks, height chunks, and high carrier tiles and shards. Use a fresh directory to recompute them. The pure-field stage verifies its extracted bank before each replay and writes new stage logs. `make reproduce JOBS=8 WORK=.replay/independent` also runs the independent Hunter traversal.

`make audit` checks rational bounds, finite controls, the archived Section 2 upper-band streams, the exponent-26 residue inputs, and the agreement of the Lean rows with the eleventh-power search scopes and reference streams. See the [prime cutoff guide](reduction/inputs/bounds/README.md) for a worked example from the formula to the code. `make regressions` exercises the coverage checks. `make transcripts` audits the archived Section 2 upper-band searches. `make eleventh-bands` covers the search through \(2^{201}\). `make source-345` runs the companion arithmetic for Siksek and Stoll’s §§5–6.

### Tooling and inputs

The reference arithmetic environment is x86-64 Linux, Python 3.12.3 with SymPy 1.12, SageMath 10.9 with gmpy2 and cypari2, PARI/GP 2.19.0, GCC 13.3 and FLINT 3.3.1. The native searches need GMP with C++ headers, FLINT, OpenSSL development files, zstd, and a 64-bit C++ compiler with C++20, OpenMP and 128-bit integer support. The Python checkers require assertions enabled.

- Use `SAGE_PYTHON` for the Python executable in a SageMath installation and `GP` for PARI/GP. `SEPTIC_GP` and `FOURTH_GP` select per-section executables.
- Use `ARITH_PREFIX` for a custom GMP and FLINT installation. The driver adds its include, library and loader paths and uses its `bin/python` or `bin/gp` when available. `CXX` selects the compiler.
- Use `MATHLIB_WORKSPACE` to reuse a prepared copy of the pinned project and `LAKE` to select its Lake executable. [Lean setup](formal/README.md)

### Archives

| Archive | Contents and use |
| --- | --- |
| [bank.tar.zst](septic/full/pure/README.md) | The Section 3 pure-field programs, arithmetic certificates and GAP TransGrp data. `make septic` restores the 5,599 inventoried files from this 1.30 GiB Git LFS object. |
| [certificates.tar.xz](septic/full/irreducibility/proof.md#6-reproducing-the-arithmetic) | The command list and inputs for the 106 readers in the Section 3 irreducibility replay. |
| [literal-streams.tar.gz](reduction/README.md#historical-upper-band-transcripts) | The paired native outputs for the upper-band searches in Section 2. `make transcripts` checks the stored runs. `make reduction` recomputes the literal searches. |
| [Class-group ZIP files](fourth/provenance/README.md) | The integral bases and ideal witnesses for optional Section 4 diagnostics. The current proof replay computes and certifies its class-group input with PARI/GP. |

## Earlier revision

Versions [1](https://hexagonmath.org/2612.00637v1) and [2](https://hexagonmath.org/2612.00637v2) of the manuscript refer to revision `baker-beal-2026-12-06-r9`, available under Git tag `r9`.
