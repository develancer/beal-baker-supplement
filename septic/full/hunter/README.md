# Seven-field classification for the septic cover

`local-types.md` proves the local classification at 3, 5 and 7 for arbitrary primitive signed solutions. `census-proof.md` gives the Hunter generator bound, the finite search, and the certified global and local tests. The article supplies the dyadic type, degree, signature and absence of other ramification. The output is containment in six pure septic fields and one exceptional field.

From this directory, in a fresh writable work directory outside the supplement, run

```sh
python3 -IB verify.py --full --work /absolute/path/to/work --jobs 6
```

The census uses the requested worker count. Each of the two native
sieve-bank generators uses at most six workers.

The full calculation uses Python 3 with SymPy, SageMath with its Python executable, PARI/GP, a C++17 compiler supporting OpenMP and 128-bit integers, GMP with C++ bindings, and FLINT. The verifier finds the tools on `PATH`. Use `--prefix` for a custom GMP and FLINT installation. The verifier also uses `bin/python` and `bin/gp` from that prefix when present. `--sage-python` and `--gp` select particular executables. `CXX` selects the compiler. To run both complete implementations add `--independent` (C++20 compiler). `--pilot --independent` replaces the coefficient enumeration by both signs of norm one in each of the 30 contexts. It still rebuilds all coefficient bounds and local tables and checks the final field filter on the supplied full reference roster.

The independent enumerator reverses the order of the final two coefficients, uses a separately derived polynomial for the modular discriminant, and takes exact determinants of trace matrices. It also checks the 6,234,300 outward envelope inequalities with GMP rational arithmetic in Sage’s Python, then independently checks all finite-field character tables via Frobenius determinants and reconstructs every mask. The full primary run generates all five banks before loading any reference roster. The two comparison data files `parameters.json.gz` and `reference-roster.txt.gz` contain respectively the bounds, local images and search cases, and the expected list of complete coefficient vectors. `bounds.py` reconstructs every stored bound and `local_images.py` regenerates each local image. `family.py` checks that all 26 presented algebras match the cases in the proof. `fields.py` checks every lifted root and determinant supplied by `local-tests.json.gz` and proves the embedding identities with PARI. `local_identities.py` checks the cover's symbolic identities, residue labels and unbounded Newton inequalities. All these inputs and programs are included here.

Each enumerator checks that the scheduled blocks, and then the completed
blocks, cover every norm from 1 through its context's bound exactly once.
The pilot covers norm one in each context. The 96-norm full blocks have
a comparison digest from the two independently run kernels. If you choose
smaller blocks with `census.py --block-size`, their counts are combined on
the same grid before comparison.
Both implementations write the context, norm endpoints, candidate count
and square-discriminant count for every block. With `--independent`, the
verifier compares these rows as well as the entire coefficient roster.

Each checkpoint header identifies the producing algorithm, executable,
generated configuration, parameter data, five sieve masks, norm interval
and native output digest. The launcher checks the header and native
records before reuse. An empty work directory computes 1,817 full blocks
per implementation. Restart the same command with the same work path to
reuse checkpoints. The launchers can also revalidate older bound block
files at the original work path when the underlying inputs match.

The build cache records the compiler arguments, optional prefix, and
the C++ sources and headers. Changing any of these selects a different
executable. A changed sieve generator selects fresh mask and character
banks, which are checked against the independently reconstructed bytes.
Checkpoint subdirectories are selected by their executable, bank and
configuration identities. Use another work directory if you intend to run
two commands concurrently. From this directory `python3 -B test_checkpoints.py`
exercises the coverage, checkpoint and compiler cache checks.

The primary full roster is `WORK/full-roster.txt` and the independent
roster is `WORK/audit-full-roster.txt`. Their counts by block are in
`WORK/full-block-counts.txt` and `WORK/audit-full-block-counts.txt`.
The field test verifies the complete roster before passing grouped
occurrences to PARI. The enumerators require approximately 0.4 GB of local
disk per distinct sieve build and 0.7 GB of memory per worker in the
tested environment. The two full enumerators can also be run separately
after the common input checks.

```sh
python3 -IB census.py full /absolute/path/to/work --jobs 6 --prefix /absolute/path/to/sage-prefix
python3 -IB independent/audit.py full /absolute/path/to/work --jobs 6 --prefix /absolute/path/to/sage-prefix
```

The primary expected terminal count is

```text
context/norm/sign units 346350 candidate pairs 630020061913 square discriminants 52966
```

The field test reports

```text
SIGNATURES 19 7
COUNTS 42059 41360 293
Every locally admissible field embeds into one of the seven displayed representatives.
```

The three numbers on the `COUNTS` line count distinct polynomials, irreducibles, and irreducibles with the correct maximal-order discriminant for some job in which they occur. Exact Sturm counts give one real root for each of the 19 intermediate and seven final representatives. `PASS complete seven-field containment` indicates success of the requested whole run. The pure and exceptional field arguments then exclude the seven fields.

For revision r4 both enumerators ran from empty norm-block directories on
x86-64 Linux, with eight workers each. Their counts and coefficient vectors
agreed on all 1,817 blocks. Each independently wrote 1,511,780 bytes for
the sorted full roster with SHA-256
`e149d83a71531b3369f6cb62dbdac0681dc54369c62887a613877f623631e6df`.
The partly concurrent runs took 21 min 10 s for the primary workflow
and 13 min 47 s for the reverse-order enumeration including its bound
checks. The final field test also passed on the reverse-order roster.
Both same-directory restarts revalidated all 1,817 blocks with zero
recomputed blocks. [Tool versions](../../../README.md)

Piet Hein Casper Putz's 2024 doctoral thesis developed this generalized-Fermat Hunter search, including the seven fields. The seven-field computation is Putz’s Theorem 3.50. The local models are those studied by Sander R. Dahmen and Samir Siksek in Propositions 3.5–3.7 of their July 2024 manuscript. The distributed local tables originated with Putz’s public software. [Dahmen and Siksek](https://few.vu.nl/~sdn249/GFE357.pdf) · [Putz’s original programs and data](https://github.com/CPutz/hunter_search) All coefficient reductions, local models, field arithmetic and completeness arguments used here are provided as the supplement's own proof and re-executable calculations. The source of the dimension-six Hermite constant and the thesis are linked in `census-proof.md`. General local-field facts used in `local-types.md` are also available in Jean-Pierre Serre, *Local Fields*, Chapters II–III, Springer GTM 67 (1979). [Publisher](https://doi.org/10.1007/978-1-4757-5673-9)
