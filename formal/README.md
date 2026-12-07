# Formal supplement

[BakerBeal.lean](BakerBeal.lean) contains the proof terms in one source file. It imports mathlib. The project pins Lean 4.32.2 and mathlib revision `905b95818eb32af7874a58b427f50c1711a5e96c`. [The dependency manifest](lake-manifest.json) pins the transitive packages.

## Verification

With the mathlib cache prepared in this directory, run the following command. It uses `lake` on `PATH` and compiles the source with Lean's kernel trust level zero and warnings treated as errors.

```sh
./check.sh
```

To reuse a prepared copy of these dependencies elsewhere, set `MATHLIB_WORKSPACE`. To select a specific Lake executable, set `LAKE`. The two settings can be used independently.

```sh
MATHLIB_WORKSPACE=/path/to/pinned/project LAKE=/path/to/lake ./check.sh
```

For an independent checkout, install the toolchain named in `lean-toolchain` and prepare this directory as a standard Lake project. The first command obtains the compiled mathlib cache for the pinned manifest. The second runs offline once the dependencies are present.

```sh
lake exe cache get
./check.sh
```

With the pinned Lake environment active, the checker invokes the ordinary Lean command

```sh
lake env lean --trust=0 -DwarningAsError=true BakerBeal.lean
```

The checker prints the types of the principal implications and the axiom sets of the main proof terms. Lean's core axioms may occur as `propext`, `Quot.sound` and `Classical.choice`. The finite arithmetic lemmas use kernel-checked reduction or proof-producing tactics.

## The statement checked in Lean

The principal declarations are `BakerBeal.pointwise_bound_of_signed_septic` for the paper's lower bound on the height of any admissible primitive equality, and `BakerBeal.common_prime_of_signed_septic` for the Beal implication. The bases are positive natural numbers and the exponents are natural numbers at least three. Primitivity means `Nat.gcd (Nat.gcd A B) C = 1`.

Both declarations take the following propositions proved in the written and computational parts as inputs. The common-prime implication also takes `PublishedExplicitBaker`, which asserts the strict exact Baker inequality for every positive coprime sum `a + b = c` with `radical (a * b * c) > 2`.

| Lean input | Where the paper supplies it |
| --- | --- |
| `SmallHeightExhaustion` | A positive primitive tuple of height `H < 2^120` fails the strict Baker bound. Section 2's signed results and finite census give the stronger exclusion through the inclusive endpoint. |
| `OnOriginalSignatures (fun r s t => ¬ Signatures.MarkedExclusion r s t)` | Section 2 excludes the required marked divisor configurations. A mark denotes a divisor of an exponent at a specified position. |
| `OnOriginalSignatures (fun r s t => ¬ Five r s t)` | Section 2 excludes the five auxiliary original signatures, including the two sharper rational logarithm bounds. |
| `ExcludedSignature 3 4 11` | Section 4 and its appendix use the published modular reduction, exact signed searches, and a descent over one field. |
| `SignedSepticExclusion` | Section 3 and its supplement exclude every signed nonzero pairwise coprime solution to `X^5 + Y^3 = Z^7`. |
| `ExcludedSignature 3 5 11` | Section 5 establishes the exhaustive height and radical domains and supplies signed integer searches. |

Every `ExcludedSignature` covers the three placements of the sum, positive bases, primitive gcd and the strict Baker inequality at the maximum powered term. The main theorem statements admit a base equal to one. The transfer `baker_on_primitive_powered_terms` proves that the powered summands are coprime and their radical exceeds two.

`residualReduction_of_signature_inputs` takes the strict reciprocal bound `(3 : ℚ)/5 < 1/r + 1/s + 1/t` and the negations of `Signatures.MarkedExclusion r s t` and `Five r s t`, each under `OnOriginalSignatures`. The proof uses `height_input_of_small_exhaustion` to obtain the height-and-radical input from `SmallHeightExhaustion` and `Dyadic.radical_ratio_from_120`. It then uses `reciprocal_input_of_height` to obtain the reciprocal premise.

For Lemma 2.2, `Dyadic.radical_ratio_from_120` proves `H^3 < R^5` under the strict Baker inequality. For `2^120 ≤ H < 2^200` the proof checks 71 dyadic intervals for the exponent `⌊log₂(R⁸)⌋`, indexed by the prime support size. At `H ≥ 2^200` it applies the twelfth moment directly through `radical_ratio_from_200`. The Python calculation at threshold `(120, 3/5)` verifies the same height bound using 33 exact enclosures of logarithmic maxima, one for each support size from 1 through 33. [Rational envelope checker](../reduction/envelope.py)

The signed input uses three explicit integer Bézout coprimality hypotheses. The kernel checks the sign and permutation bridge in `signed_septic_of_positive_placement` and `excluded_357_of_signed_septic`. The two fixed-field inputs `FixedFieldClassification` and `FixedFieldAffineDescent` also give a conditional Lean deduction of the signed input. Section 3 supplies the classification with the pure fields excluded, and the exceptional descent supplies the affine input.

## Individual proof terms

| Namespace | Declarations and scope |
| --- | --- |
| `BakerBeal.Height` | `integer_power_bound_of_explicit_baker`, `twelfth_moment_of_baker`, `fourth_moment_of_baker` prove respectively `H²⁰ < 2¹⁰¹⁰R²⁹`, `H¹² < 2¹²⁰R¹⁹` and `H⁴ < 2⁹⁹R⁶`. `exponent_le_1558_of_explicit_baker` bounds a nonunit base's exponent when the other two exponents are at least three. `exponent_le_151_of_baker` uses complementary floors three and four. |
| `BakerBeal.Dyadic` | `radical_ratio_from_120` proves the height estimate for every positive radical, including the threshold `H = 2^120`. |
| `BakerBeal.Envelope` | `logEnvelope_attains_maximum` proves the two-branch logarithmic maximum, and `explicit_inequality_incompatible` gives the score contradiction. The supplement evaluates the scores for the two higher thresholds used to eliminate auxiliary signatures. |
| `BakerBeal.Quota` | `fixed_base_prime_quota_forced` gives the prime-count implication from a sorted bank, a prefix-product cutoff and the base-product ceiling. |
| `BakerBeal.Signatures` | `eight_of_reciprocal` derives the eight sorted triples from the strict reciprocal inequality and exclusion of the marked divisibilities. It derives `x<5`, `y<8`, `z<60` and checks all triples in the resulting box. |
| `BakerBeal` | `reciprocal_of_radical_power` deduces the original reciprocal inequality by integer powers and clearing denominators. `residualReduction_of_signature_inputs` proves the eight-to-three reduction, including all permutations. `beal_iff_common_prime` identifies the iterated-gcd and common-prime conclusions. |
| `BakerBeal.Carrier` | `covers_all_three_placements` constructs a minimal squarefree carrier and proves the correct sign alternatives and strict opposite-coordinate bound. `proper_divisor_le` proves the pruning rule for every proper divisor. `representative_unique` proves uniqueness in one fixed residue class. `eleventh_residues_mod_31` proves the pivot sieve at 31. `cubic_eleventh_roots` and `fifth_eleventh_roots` prove the unique Bézout parametrizations of the unit roots used in the independent computation. |
| `BakerBeal.Isogeny` | `lift_local_torsion` proves that the common torsion character lifts to a single global correction. `first_depth_character` proves the induction to the first formal depth under the stated local and global conditions. |
| `BealLab.Jaswal357` | `fixed_field_local_patterns` proves the local row constraints from the specialization isomorphism in the fixed septic field. `four_coordinate_obstruction` and `fixed_field_affine_exclusion` prove the respective character contradictions. `dvr_nonunit_symbol` treats the angular component at a zero residue. The associated fixed-field computations and global descent are detailed in the [septic supplement](../septic/README.md). |
