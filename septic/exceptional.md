# The exceptional septic field

From this directory, run the full exceptional-field arithmetic with Python 3, PARI/GP and SageMath available on the command path.

```sh
python3 -B check.py
```

With a Sage Python installation in a separate environment and a standalone GP, their executable paths may be set explicitly.

```sh
python3 -B check.py --sage-python /path/to/sage-environment/bin/python3 --gp /path/to/gp
```

The reference run used Python 3.12.3, SageMath 10.9 and PARI/GP 2.19.0. It certified that the class group is a quotient of a group of order two, obtained a global system of rank 13 with 125 classes, and found 15 classes surviving at 11, nine at 19 and zero at both. The checker also compares the equations and character tables with [the Lean source](../formal/BakerBeal.lean).

| Program | Calculation |
| --- | --- |
| `class-quotient.gp` | Constructs the field in PARI, verifies generator identities and certifies the class-group quotient with `bnfcertify(K,1)`. |
| `field.py` | Constructs the degree-fourteen field in Sage from a different primitive element, checks the isomorphism with Putz's septic model, labels the ten primes above 3, 5 and 7, proves integrality of each proposed generator and evaluates its norm and valuations. Constructs and solves all norm and valuation rows over the field of five elements. |
| `check_characteristic.py` | Checks each degree-fourteen characteristic polynomial at 15 integer arguments, using quadratic norms and fraction-free integer determinants. |
| `global-rows.json`, `check_linear.py` | The 26 global equations, right-hand sides and a nonsingular minor with 13 rows and columns. Integer-only verification of the lower rank bound, three kernel vectors and a constant solution. |
| `independence.py` | Finds sixteen simple degree-one residue characters and their invertible minor with integer arithmetic. The function can also be run alone to print the complete witness. |
| `verify.py` | Contains the sixteen pairs of integer coefficient vectors for the generators, with common denominator 506030. Computes the local factors, Frobenius orbits, residue-symbol matrices and compatible classes directly. |

For the full matrices and local patterns, run the individual scripts. Each prints a machine-readable record or, in GP, one record per line.

```sh
../sage-python.sh -B field.py
python3 -B independence.py
python3 -B check_linear.py
python3 -B verify.py
gp -fq -s 256M class-quotient.gp
```

## Lean proof for the local arithmetic

The same Lean source contains the local septic proof and the paper's other formal statements. From this directory, with the mathlib environment described in the [formal supplement](../formal/README.md) prepared, run

```sh
../formal/check.sh
```

The file constructs the fixed septic field over the rationals, proves the order and residue identifications at 11 and 19, and transports the original specialization root to an integral element with the required minimal polynomial. The theorem `fixed_field_local_patterns` constructs the local row constraints from the specialization isomorphism. The theorem `fixed_field_affine_exclusion` rules out those constraints when the character vectors come from a common affine class. At a zero residue it permits an arbitrary angular digit, so the Lean contradiction also covers the values obtained by the norm argument in the article. These statements and the angular-component lemma lie in the namespace `BealLab.Jaswal357`. The checker prints the axiom dependencies of the two main theorems, `BakerBeal.pointwise_bound` and `BakerBeal.common_prime`.

The coefficient vectors come from Jaswal's Table 5. Their integrality, support, independence, norm relations and residue characters are checked by the included scripts. The proposition applies to the specified exceptional field. Its proofs use the actual specialization isomorphism as a hypothesis. [Jaswal, September 2026](https://doi.org/10.5281/zenodo.22949749) · [Data](https://doi.org/10.5281/zenodo.22949370)

The [historical path list](provenance/exceptional-source-paths.txt) identifies the original research files. The [Section 3 guide](README.md) links the other parts of the septic proof.
