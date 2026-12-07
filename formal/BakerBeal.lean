import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Algebra.QuadraticAlgebra.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.NumberTheory.NumberField.Ideal.KummerDedekind
import Mathlib.LinearAlgebra.Charpoly.BaseChange
import Mathlib.RingTheory.TensorProduct.Quotient
import Mathlib.FieldTheory.Finite.GaloisField
import Mathlib.RingTheory.Norm.Basic
import Mathlib.LinearAlgebra.Charpoly.ToMatrix
import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.Tactic
import Mathlib.RingTheory.DiscreteValuationRing.Basic
import Mathlib.RingTheory.LocalRing.ResidueField.Defs
import Mathlib.FieldTheory.PrimitiveElement
import Mathlib.RingTheory.DedekindDomain.Different
import Mathlib.Algebra.Polynomial.SpecificDegree
import Mathlib.RingTheory.Polynomial.Quotient
import Mathlib.RingTheory.Polynomial.GaussLemma
import Mathlib.Data.List.Forall2
import Mathlib.Algebra.Polynomial.Eval.Coeff
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.Order.BigOperators.Group.List
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.List.NodupEquivFin
import Mathlib.Data.List.Permutation
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Nat.Squarefree
import Mathlib.Data.Finset.Powerset
import Mathlib.Order.Bounds.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Baker's explicit abc inequality and the Beal conjecture

This supplement formalizes arithmetic propositions used in the paper. The final theorem
lists the residual reduction and three fixed-signature exclusions as arguments. The
manuscript and its computational supplement supply those arguments at paper level.

The inequality uses natural logarithms and the strict comparison in equation (3) of
K. C. Chim, T. N. Shorey and S. B. Sinha, “On Baker's explicit abc-conjecture”, Conjecture 1.2, p. 436.
-/

namespace BakerBeal

open Finset
open scoped BigOperators List

/-- All three bases are positive natural numbers. -/
def PositiveBases (A B C : Nat) : Prop :=
  0 < A ∧ 0 < B ∧ 0 < C

/-- All three exponents are strictly greater than two. -/
def LargeExponents (x y z : Nat) : Prop :=
  2 < x ∧ 2 < y ∧ 2 < z

/-- The generalized Fermat equation occurring in the Beal conjecture. -/
def BealEquation (A B C x y z : Nat) : Prop :=
  A ^ x + B ^ y = C ^ z

/-- The bases are primitive exactly when their iterated natural gcd is one. -/
def Primitive (A B C : Nat) : Prop :=
  Nat.gcd (Nat.gcd A B) C = 1

/-- The hypotheses on a tuple in the chosen formulation of the conjecture. -/
def Admissible (A B C x y z : Nat) : Prop :=
  PositiveBases A B C ∧
    LargeExponents x y z ∧
    BealEquation A B C x y z

/-- The assertion that all admissible tuples have a nontrivial common divisor. -/
def BealConjecture : Prop :=
  ∀ A B C x y z : Nat,
    Admissible A B C x y z → ¬ Primitive A B C

theorem primitive_iff_gcd_eq_one (A B C : Nat) :
    Primitive A B C ↔ Nat.gcd (Nat.gcd A B) C = 1 :=
  Iff.rfl

theorem admissible_iff_conditions (A B C x y z : Nat) :
    Admissible A B C x y z ↔
      (0 < A ∧ 0 < B ∧ 0 < C) ∧
      (2 < x ∧ 2 < y ∧ 2 < z) ∧
      A ^ x + B ^ y = C ^ z :=
  Iff.rfl

theorem bealConjecture_iff_expanded :
    BealConjecture ↔
      ∀ A B C x y z : Nat,
        (0 < A ∧ 0 < B ∧ 0 < C) ∧
          (2 < x ∧ 2 < y ∧ 2 < z) ∧
          A ^ x + B ^ y = C ^ z →
        Nat.gcd (Nat.gcd A B) C ≠ 1 :=
  Iff.rfl

namespace Height

theorem amplified_height_lt {H R n : ℕ} (hn : 0 < n)
    (hradical : R ^ (3 * n) ≤ H ^ (2 * n + 3))
    (hheight : H ^ 20 < 2 ^ 1010 * R ^ 29) :
    H ^ (60 * n) < 2 ^ (3030 * n) * H ^ (58 * n + 87) := by
  have hstrict : H ^ (60 * n) < 2 ^ (3030 * n) * R ^ (87 * n) := by
    have hexponent : 3 * n ≠ 0 := (Nat.mul_pos (by decide) hn).ne'
    simpa only [mul_pow, ← pow_mul, show 20 * (3 * n) = 60 * n by omega,
      show 1010 * (3 * n) = 3030 * n by omega, show 29 * (3 * n) = 87 * n by omega]
      using Nat.pow_lt_pow_left hheight hexponent
  have hradical' : R ^ (87 * n) ≤ H ^ (58 * n + 87) := by
    simpa only [← pow_mul, show (3 * n) * 29 = 87 * n by omega,
      show (2 * n + 3) * 29 = 58 * n + 87 by omega]
      using Nat.pow_le_pow_left hradical 29
  exact hstrict.trans_le (Nat.mul_le_mul_left _ hradical')

theorem exponent_le_1558 {H R n : ℕ} (hn : 0 < n) (hlower : 2 ^ n ≤ H)
    (hradical : R ^ (3 * n) ≤ H ^ (2 * n + 3))
    (hheight : H ^ 20 < 2 ^ 1010 * R ^ 29) :
    n ≤ 1558 := by
  have hH : 0 < H := (Nat.pow_pos (by decide : 0 < (2 : ℕ))).trans_le hlower
  have hreplace : (2 : ℕ) ^ (3030 * n) ≤ H ^ 3030 := by
    simpa only [← pow_mul, Nat.mul_comm n 3030] using Nat.pow_le_pow_left hlower 3030
  have hstrict : H ^ (60 * n) < H ^ (58 * n + 3117) := calc
    _ < 2 ^ (3030 * n) * H ^ (58 * n + 87) := amplified_height_lt hn hradical hheight
    _ ≤ H ^ 3030 * H ^ (58 * n + 87) :=
      Nat.mul_le_mul_right _ hreplace
    _ = _ := by rw [← pow_add]; congr 1; omega
  by_contra! hlarge
  exact hstrict.not_ge (Nat.pow_le_pow_right hH (by omega))

theorem radical_power_le_height {A B C H R n y z : ℕ}
    (hBpos : 0 < B) (hCpos : 0 < C) (hy : 3 ≤ y) (hz : 3 ≤ z)
    (hA : A ^ n ≤ H) (hB : B ^ y ≤ H) (hC : C ^ z ≤ H)
    (hR : R ≤ A * B * C) :
    R ^ (3 * n) ≤ H ^ (2 * n + 3) := by
  have ha : A ^ (3 * n) ≤ H ^ 3 := by
    simpa only [← pow_mul, Nat.mul_comm n 3] using Nat.pow_le_pow_left hA 3
  have hb : B ^ (3 * n) ≤ H ^ n := by
    rw [pow_mul]
    exact Nat.pow_le_pow_left ((Nat.pow_le_pow_right hBpos hy).trans hB) n
  have hc : C ^ (3 * n) ≤ H ^ n := by
    rw [pow_mul]
    exact Nat.pow_le_pow_left ((Nat.pow_le_pow_right hCpos hz).trans hC) n
  calc
    _ ≤ (A * B * C) ^ (3 * n) := Nat.pow_le_pow_left hR _
    _ = A ^ (3 * n) * B ^ (3 * n) * C ^ (3 * n) := by simp only [mul_pow]
    _ ≤ H ^ 3 * H ^ n * H ^ n := Nat.mul_le_mul (Nat.mul_le_mul ha hb) hc
    _ = _ := by rw [← pow_add, ← pow_add]; congr 1; omega

private def trialPrimeBelow625 (p : ℕ) : Bool :=
  decide (2 ≤ p) && (List.range 25).all
    (fun d => decide (d < 2 ∨ p < d * d ∨ p % d ≠ 0))

private theorem trialPrimeBelow625_iff {p : ℕ} (hp : p < 625) :
    trialPrimeBelow625 p = true ↔ p.Prime := by
  rw [trialPrimeBelow625, Bool.and_eq_true, List.all_eq_true, Nat.prime_def_le_sqrt]
  simp only [decide_eq_true_eq, List.mem_range]
  constructor
  · rintro ⟨h2, hcheck⟩
    refine ⟨h2, fun d hd hdsqrt hdivides => ?_⟩
    have hsquare := Nat.le_sqrt.mp hdsqrt
    have hsmall : d < 25 := by
      by_contra! hlarge
      have hproduct := Nat.mul_le_mul hlarge hlarge
      omega
    rcases hcheck d hsmall with hlt | hlt | hmod
    · exact hlt.not_ge hd
    · exact hlt.not_ge hsquare
    · exact hmod (Nat.mod_eq_zero_of_dvd hdivides)
  · rintro ⟨h2, hprime⟩
    refine ⟨h2, fun d _ => ?_⟩
    by_cases hlt : d < 2
    · exact Or.inl hlt
    by_cases hlarge : p < d * d
    · exact Or.inr (Or.inl hlarge)
    exact Or.inr (Or.inr (fun hmod =>
      hprime d (le_of_not_gt hlt) (Nat.le_sqrt.mpr (le_of_not_gt hlarge))
        (Nat.dvd_of_mod_eq_zero hmod)))

/-- All primes strictly below 625. -/
def smallPrimeBank : Finset ℕ := (Finset.range 625).filter (trialPrimeBelow625 · = true)

def smallPrimeProduct : ℕ := ∏ p ∈ smallPrimeBank, p

theorem mem_smallPrimeBank {p : ℕ} : p ∈ smallPrimeBank ↔ p < 625 ∧ p.Prime := by
  simp only [smallPrimeBank, Finset.mem_filter, Finset.mem_range]
  exact and_congr_right (fun hp => trialPrimeBelow625_iff hp)

set_option maxRecDepth 20000 in
set_option maxHeartbeats 500000 in
theorem smallPrimeBank_card : smallPrimeBank.card = 114 := by decide

set_option maxRecDepth 20000 in
set_option maxHeartbeats 500000 in
theorem small_prime_constant_bracket :
    (2 : ℕ)^201 * 5^4 * smallPrimeProduct ≤ 6^4 * 625^114 ∧
    6^4 * 625^114 < 2^202 * 5^4 * smallPrimeProduct := by
  decide

private theorem product_in_ambient {s t : Finset ℕ} (h : s ⊆ t) (f : ℕ → ℕ) :
    (∏ p ∈ t, if p ∈ s then f p else 1) = ∏ p ∈ s, f p := by
  rw [← Finset.prod_filter, Finset.filter_mem_eq_inter, Finset.inter_eq_right.mpr h]

theorem cutoff_prime_support_product {small support : Finset ℕ} {cut : ℕ}
    (hsmall : ∀ p ∈ small, p ≤ cut)
    (hlarge : ∀ p ∈ support, p ∉ small → cut ≤ p) :
    cut ^ support.card * (∏ p ∈ small, p) ≤ (∏ p ∈ support, p) * cut ^ small.card := by
  have hproducts :
      (∏ p ∈ support ∪ small, (if p ∈ support then cut else 1) * (if p ∈ small then p else 1)) ≤
      (∏ p ∈ support ∪ small, (if p ∈ support then p else 1) * (if p ∈ small then cut else 1)) := by
    apply Finset.prod_le_prod (fun _ _ => Nat.zero_le _)
    intro p hp
    by_cases hs : p ∈ support <;> by_cases ht : p ∈ small
    · simp [hs, ht, mul_comm]
    · simpa [hs, ht] using hlarge p hs ht
    · simpa [hs, ht] using hsmall p ht
    · simp [hs, ht]
  simpa only [Finset.prod_mul_distrib,
    product_in_ambient (s := support) Finset.subset_union_left,
    product_in_ambient (s := small) Finset.subset_union_right, Finset.prod_const] using hproducts

theorem pow_prime_support_le {R : ℕ} (hR : 0 < R) :
    625 ^ R.primeFactors.card * smallPrimeProduct ≤ R * 625 ^ 114 := by
  have hsmall : ∀ p ∈ smallPrimeBank, p ≤ 625 :=
    fun _ hp => (mem_smallPrimeBank.mp hp).1.le
  have hlarge : ∀ p ∈ R.primeFactors, p ∉ smallPrimeBank → 625 ≤ p := by
    intro p hp hout
    exact le_of_not_gt (fun hp' => hout (mem_smallPrimeBank.mpr ⟨hp', Nat.prime_of_mem_primeFactors hp⟩))
  have h := cutoff_prime_support_product hsmall hlarge
  rw [smallPrimeBank_card] at h
  exact h.trans (Nat.mul_le_mul_right _ (Nat.le_of_dvd hR (Nat.prod_primeFactors_dvd R)))

theorem log_factorial_moment_le_exp {r : ℝ} (hr : 1 ≤ r) (k : ℕ) :
    Real.log r ^ k / (k.factorial : ℝ) ≤ (5 : ℝ) ^ k * Real.exp (Real.log r / 5) := by
  have he := Real.pow_div_factorial_le_exp (Real.log r / 5)
    (div_nonneg (Real.log_nonneg hr) (by norm_num : (0 : ℝ) ≤ 5)) k
  rw [div_pow, div_right_comm] at he
  exact ((div_le_iff₀ (pow_pos (by norm_num : (0 : ℝ) < 5) k)).mp he).trans_eq (mul_comm _ _)

private theorem exp_log_fifth_pow {r : ℝ} (hr : 0 < r) :
    Real.exp (Real.log r / 5) ^ (5 : ℕ) = r := by
  calc
    _ = Real.exp ((5 : ℝ) * (Real.log r / 5)) := by
      simpa using (Real.exp_nat_mul (Real.log r / 5) 5).symm
    _ = r := by rw [mul_comm (5 : ℝ), div_mul_cancel₀ _ (by norm_num), Real.exp_log hr]

theorem support_coefficient_lt {R : ℕ} (hR : 0 < R) :
    ((6 : ℝ) / 5 * (5 : ℝ) ^ R.primeFactors.card) ^ (4 : ℕ) <
      (2 : ℝ) ^ (202 : ℕ) * (R : ℝ) := by
  let k := R.primeFactors.card
  let P : ℝ := smallPrimeProduct
  have hr : 0 < (R : ℝ) := by exact_mod_cast hR
  have hPnat : 0 < smallPrimeProduct := by
    exact Finset.prod_pos (fun _ hp => (mem_smallPrimeBank.mp hp).2.pos)
  have hP : 0 < P := Nat.cast_pos.mpr hPnat
  have ha : (625 : ℝ) ^ k * P ≤ (R : ℝ) * (625 : ℝ) ^ (114 : ℕ) := by
    simpa only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using
      (Nat.cast_le (α := ℝ)).mpr (pow_prime_support_le hR)
  have hb : (6 : ℝ) ^ (4 : ℕ) * (625 : ℝ) ^ (114 : ℕ) <
      (2 : ℝ) ^ (202 : ℕ) * (5 : ℝ) ^ (4 : ℕ) * P := by
    simpa only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using
      (Nat.cast_lt (α := ℝ)).mpr small_prime_constant_bracket.2
  have hc : (6 : ℝ) ^ (4 : ℕ) * (625 : ℝ) ^ k * P <
      ((2 : ℝ) ^ (202 : ℕ) * (R : ℝ) * (5 : ℝ) ^ (4 : ℕ)) * P := calc
    _ = (6 : ℝ) ^ (4 : ℕ) * ((625 : ℝ) ^ k * P) := by ac_rfl
    _ ≤ (6 : ℝ) ^ (4 : ℕ) * ((R : ℝ) * (625 : ℝ) ^ (114 : ℕ)) :=
      mul_le_mul_of_nonneg_left ha (by positivity)
    _ = (R : ℝ) * ((6 : ℝ) ^ (4 : ℕ) * (625 : ℝ) ^ (114 : ℕ)) := by ac_rfl
    _ < (R : ℝ) * ((2 : ℝ) ^ (202 : ℕ) * (5 : ℝ) ^ (4 : ℕ) * P) :=
      mul_lt_mul_of_pos_left hb hr
    _ = _ := by ac_rfl
  have hcancel := lt_of_mul_lt_mul_right hc hP.le
  have hpow5 : ((5 : ℝ) ^ k) ^ (4 : ℕ) = (625 : ℝ) ^ k := by
    rw [← pow_mul, Nat.mul_comm k 4, pow_mul]
    norm_num
  change ((6 : ℝ) / 5 * (5 : ℝ) ^ k) ^ (4 : ℕ) < (2 : ℝ) ^ (202 : ℕ) * (R : ℝ)
  rw [mul_pow, div_pow, hpow5, div_mul_eq_mul_div]
  exact (div_lt_iff₀ (by positivity)).mpr hcancel

def explicitBakerInequality (H R : ℕ) : Prop :=
  (H : ℝ) < (6 : ℝ) / 5 * (R : ℝ) *
    (Real.log (R : ℝ) ^ R.primeFactors.card / (R.primeFactors.card.factorial : ℝ))

theorem integer_power_bound_of_explicit_baker {H R : ℕ}
    (hR : 0 < R) (hBaker : explicitBakerInequality H R) :
    H ^ 20 < 2 ^ 1010 * R ^ 29 := by
  let k := R.primeFactors.card
  let r : ℝ := R
  let f : ℝ := (6 : ℝ) / 5 * (5 : ℝ) ^ k
  let e := Real.exp (Real.log r / 5)
  have hr : 0 < r := Nat.cast_pos.mpr hR
  have hr1 : 1 ≤ r := by
    have h := (Nat.cast_le (α := ℝ)).mpr (Nat.succ_le_of_lt hR)
    simpa only [Nat.cast_one] using h
  have hfront : (H : ℝ) < f * r * e := calc
    _ < (6 : ℝ) / 5 * r * (Real.log r ^ k / (k.factorial : ℝ)) := hBaker
    _ ≤ (6 : ℝ) / 5 * r * ((5 : ℝ) ^ k * e) :=
      mul_le_mul_of_nonneg_left (log_factorial_moment_le_exp hr1 k) (by positivity)
    _ = _ := by dsimp only [f]; ac_rfl
  have h5 : (H : ℝ) ^ (5 : ℕ) < f ^ (5 : ℕ) * r ^ (6 : ℕ) := calc
    _ < (f * r * e) ^ (5 : ℕ) := pow_lt_pow_left₀ hfront (Nat.cast_nonneg H) (by decide)
    _ = _ := by
      have he : e ^ (5 : ℕ) = r := exp_log_fifth_pow hr
      rw [mul_pow, mul_pow, he, pow_succ r 5, mul_assoc]
  have h20 : (H : ℝ) ^ (20 : ℕ) < f ^ (20 : ℕ) * r ^ (24 : ℕ) := by
    simpa only [mul_pow, ← pow_mul] using
      pow_lt_pow_left₀ h5 (pow_nonneg (Nat.cast_nonneg H) 5) (by decide : (4 : ℕ) ≠ 0)
  have hf4 : f ^ (4 : ℕ) < (2 : ℝ) ^ (202 : ℕ) * r := support_coefficient_lt hR
  have hf20 : f ^ (20 : ℕ) < (2 : ℝ) ^ (1010 : ℕ) * r ^ (5 : ℕ) := by
    have hf : 0 ≤ f := by dsimp only [f]; positivity
    simpa only [mul_pow, ← pow_mul] using
      pow_lt_pow_left₀ hf4 (pow_nonneg hf 4) (by decide : (5 : ℕ) ≠ 0)
  have hfinal : (H : ℝ) ^ (20 : ℕ) < (2 : ℝ) ^ (1010 : ℕ) * r ^ (29 : ℕ) := calc
    _ < f ^ (20 : ℕ) * r ^ (24 : ℕ) := h20
    _ < (2 : ℝ) ^ (1010 : ℕ) * r ^ (5 : ℕ) * r ^ (24 : ℕ) :=
      mul_lt_mul_of_pos_right hf20 (pow_pos hr _)
    _ = _ := by rw [mul_assoc, ← pow_add]
  apply (Nat.cast_lt (α := ℝ)).mp
  simpa only [Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat] using hfinal

theorem powered_prime_support_eq {A B C n y z : ℕ}
    (hA : A ≠ 0) (hB : B ≠ 0) (hC : C ≠ 0) (hn : n ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) :
    (A ^ n * B ^ y * C ^ z).primeFactors = (A * B * C).primeFactors := by
  rw [Nat.primeFactors_mul (mul_ne_zero (pow_ne_zero _ hA) (pow_ne_zero _ hB)) (pow_ne_zero _ hC),
    Nat.primeFactors_mul (pow_ne_zero _ hA) (pow_ne_zero _ hB),
    Nat.primeFactors_pow _ hn, Nat.primeFactors_pow _ hy, Nat.primeFactors_pow _ hz,
    Nat.primeFactors_mul (mul_ne_zero hA hB) hC, Nat.primeFactors_mul hA hB]

theorem exponent_le_1558_of_explicit_baker {A B C H n y z : ℕ}
    (hA : 1 < A) (hB : 0 < B) (hC : 0 < C) (hn : 0 < n) (hy : 3 ≤ y) (hz : 3 ≤ z)
    (hAH : A ^ n ≤ H) (hBH : B ^ y ≤ H) (hCH : C ^ z ≤ H)
    (hBaker : explicitBakerInequality H (∏ p ∈ (A ^ n * B ^ y * C ^ z).primeFactors, p)) :
    n ≤ 1558 := by
  have hApos : 0 < A := by omega
  rw [powered_prime_support_eq hApos.ne' hB.ne' hC.ne' hn.ne' (by omega) (by omega)] at hBaker
  let R := ∏ p ∈ (A * B * C).primeFactors, p
  have hRpos : 0 < R := Finset.prod_pos (fun _ hp => (Nat.prime_of_mem_primeFactors hp).pos)
  have hRle : R ≤ A * B * C :=
    Nat.le_of_dvd (Nat.mul_pos (Nat.mul_pos hApos hB) hC) (Nat.prod_primeFactors_dvd _)
  exact exponent_le_1558 hn ((Nat.pow_le_pow_left (by omega : 2 ≤ A) n).trans hAH)
    (radical_power_le_height hB hC hy hz hAH hBH hCH hRle)
    (integer_power_bound_of_explicit_baker hRpos hBaker)

end Height

namespace Height

private def lowerPrimes (m : ℕ) := (Finset.range (m ^ 4)).filter Nat.Prime

private def constantCheck (m j : ℕ) : Prop :=
  6 ^ 4 * (m ^ 4) ^ (lowerPrimes m).card < 2 ^ j * 5 ^ 4 * ∏ p ∈ lowerPrimes m, p

private instance (m j : ℕ) : Decidable (constantCheck m j) := by
  unfold constantCheck
  infer_instance

private theorem scale_coefficient {R m j : ℕ} (hR : 0 < R) (hcheck : constantCheck m j) :
    ((6 : ℝ) / 5 * (m : ℝ) ^ R.primeFactors.card) ^ (4 : ℕ) <
      (2 : ℝ) ^ j * (R : ℝ) := by
  let T := m ^ 4
  let small := lowerPrimes m
  let P := ∏ p ∈ small, p
  let k := R.primeFactors.card
  have smem (p : ℕ) : p ∈ small ↔ p < T ∧ p.Prime := by simp [small, lowerPrimes, T]
  have low : ∀ p ∈ small, p ≤ T := fun p hp => ((smem p).mp hp).1.le
  have high : ∀ p ∈ R.primeFactors, p ∉ small → T ≤ p := by
    intro p hp h
    exact le_of_not_gt (fun hlt => h ((smem p).mpr ⟨hlt, Nat.prime_of_mem_primeFactors hp⟩))
  have raw : T ^ k * P ≤ R * T ^ small.card :=
    (cutoff_prime_support_product low high).trans
      (Nat.mul_le_mul_right _ (Nat.le_of_dvd hR (Nat.prod_primeFactors_dvd R)))
  have scaled : 6 ^ 4 * T ^ k < 2 ^ j * R * 5 ^ 4 := by
    have comp : 6 ^ 4 * T ^ k * P < (2 ^ j * R * 5 ^ 4) * P := calc
      _ = 6 ^ 4 * (T ^ k * P) := by ac_rfl
      _ ≤ 6 ^ 4 * (R * T ^ small.card) := Nat.mul_le_mul_left _ raw
      _ = R * (6 ^ 4 * T ^ small.card) := by ac_rfl
      _ < R * (2 ^ j * 5 ^ 4 * P) := Nat.mul_lt_mul_of_pos_left hcheck hR
      _ = _ := by ac_rfl
    exact Nat.lt_of_mul_lt_mul_right comp
  have poweq : ((m : ℝ) ^ k) ^ (4 : ℕ) = (T : ℝ) ^ k := by
    dsimp only [T]
    rw [← pow_mul, Nat.mul_comm k 4, pow_mul, Nat.cast_pow]
  change ((6 : ℝ) / 5 * (m : ℝ) ^ k) ^ (4 : ℕ) < (2 : ℝ) ^ j * (R : ℝ)
  rw [mul_pow, div_pow, poweq, div_mul_eq_mul_div]
  apply (div_lt_iff₀ (by norm_num : (0 : ℝ) < 5 ^ (4 : ℕ))).mpr
  exact_mod_cast scaled

private theorem scale_moment {H R m : ℕ} (hm : 0 < m) (hR : 0 < R)
    (hb : explicitBakerInequality H R) :
    (H : ℝ) ^ m < ((6 : ℝ) / 5 * (m : ℝ) ^ R.primeFactors.card) ^ m * (R : ℝ) ^ (m+1) := by
  let k := R.primeFactors.card
  let r : ℝ := R
  let f : ℝ := (6 : ℝ) / 5 * (m : ℝ) ^ k
  let e := Real.exp (Real.log r / m)
  have hr : 0 < r := Nat.cast_pos.mpr hR
  have hr1 : 1 ≤ r := by
    change 1 ≤ (R : ℝ)
    exact_mod_cast (show 1 ≤ R from hR)
  have hm' : (0 : ℝ) < m := Nat.cast_pos.mpr hm
  have logpos := div_nonneg (Real.log_nonneg hr1) hm'.le
  have le_exp := Real.pow_div_factorial_le_exp (Real.log r / m) logpos k
  rw [div_pow, div_right_comm] at le_exp
  have hmom : Real.log r ^ k / (k.factorial : ℝ) ≤ (m : ℝ) ^ k * e :=
    ((div_le_iff₀ (pow_pos hm' k)).mp le_exp).trans_eq (mul_comm _ _)
  have hfront : (H : ℝ) < f * r * e := calc
    _ < (6 : ℝ) / 5 * r * (Real.log r ^ k / (k.factorial : ℝ)) := hb
    _ ≤ (6 : ℝ) / 5 * r * ((m : ℝ) ^ k * e) := mul_le_mul_of_nonneg_left hmom (by positivity)
    _ = _ := by dsimp only [f]; ac_rfl
  have he : e ^ m = r := calc
    _ = Real.exp ((m : ℝ) * (Real.log r / m)) := (Real.exp_nat_mul _ _).symm
    _ = r := by rw [mul_comm (m : ℝ), div_mul_cancel₀ _ hm'.ne', Real.exp_log hr]
  calc
    _ < (f * r * e) ^ m := pow_lt_pow_left₀ hfront (Nat.cast_nonneg H) hm.ne'
    _ = _ := by rw [mul_pow, mul_pow, he, pow_succ r, mul_assoc]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 800000 in
/-- Fourth moment used in the reciprocal and original-exponent bounds. -/
theorem fourth_moment_of_baker {H R : ℕ} (hR : 0 < R) (hb : explicitBakerInequality H R) :
    H ^ 4 < 2 ^ 99 * R ^ 6 := by
  let f := (6 : ℝ) / 5 * (4 : ℝ) ^ R.primeFactors.card
  have hc : f ^ 4 < (2 : ℝ) ^ 99 * R :=
    scale_coefficient (m := 4) hR (by decide)
  have hh : (H : ℝ) ^ 4 < f ^ 4 * (R : ℝ) ^ 5 := scale_moment (m := 4) (by decide) hR hb
  have h : (H : ℝ) ^ 4 < (2 : ℝ) ^ (99 : ℕ) * (R : ℝ) ^ 6 := calc
    _ < f ^ 4 * (R : ℝ) ^ 5 := hh
    _ < ((2 : ℝ) ^ 99 * R) * (R : ℝ) ^ 5 := mul_lt_mul_of_pos_right hc (by positivity)
    _ = _ := by ring
  exact_mod_cast h

/-- Twelfth moment used when the complementary exponents are at least three and four. -/
theorem twelfth_moment_of_baker {H R : ℕ} (hR : 0 < R) (hb : explicitBakerInequality H R) :
    H ^ 12 < 2 ^ 120 * R ^ 19 := by
  let f := (6 : ℝ) / 5 * (3 : ℝ) ^ R.primeFactors.card
  have hc : f ^ 4 < (2 : ℝ) ^ 40 * R :=
    scale_coefficient (m := 3) hR (by decide)
  have hh : (H : ℝ) ^ 3 < f ^ 3 * (R : ℝ) ^ 4 := scale_moment (m := 3) (by decide) hR hb
  have h : (H : ℝ) ^ 12 < (2 : ℝ) ^ (120 : ℕ) * (R : ℝ) ^ 19 := calc
    _ = ((H : ℝ) ^ 3) ^ 4 := by ring
    _ < (f ^ 3 * (R : ℝ) ^ 4) ^ 4 := pow_lt_pow_left₀ hh (by positivity) (by decide)
    _ = (f ^ 4) ^ 3 * (R : ℝ) ^ 16 := by ring
    _ < ((2 : ℝ) ^ 40 * R) ^ 3 * (R : ℝ) ^ 16 :=
      mul_lt_mul_of_pos_right (pow_lt_pow_left₀ hc (by positivity) (by decide)) (by positivity)
    _ = _ := by ring
  exact_mod_cast h

set_option maxRecDepth 8192 in
/-- The nonunit base of exponent n obeys the 151 bound once the other two exponent
floors 3 and 4 have been supplied (the signed cubic source ensures these floors). -/
theorem exponent_le_151 {H R n : ℕ} (hn : 0 < n) (hlower : 2 ^ n ≤ H)
    (hradical : R ^ (12 * n) ≤ H ^ (7 * n + 12)) (hR : 0 < R)
    (hb : explicitBakerInequality H R) : n ≤ 151 := by
  have hH : 0 < H := (Nat.pow_pos (by decide : 0 < (2 : ℕ))).trans_le hlower
  have hstrict : H ^ (144*n) < 2 ^ (1440*n) * R ^ (228*n) := by
    have hn' : 12*n ≠ 0 := (Nat.mul_pos (by decide) hn).ne'
    simpa only [mul_pow, ← pow_mul, show 12*(12*n) = 144*n by omega,
      show 120*(12*n) = 1440*n by omega, show 19*(12*n) = 228*n by omega]
      using Nat.pow_lt_pow_left (twelfth_moment_of_baker hR hb) hn'
  have hr : R ^ (228*n) ≤ H ^ (133*n+228) := by
    simpa only [← pow_mul, show (12*n)*19 = 228*n by omega,
      show (7*n+12)*19 = 133*n+228 by omega] using Nat.pow_le_pow_left hradical 19
  have hrep : (2 : ℕ) ^ (1440*n) ≤ H ^ 1440 := by
    simpa only [← pow_mul, Nat.mul_comm n 1440] using Nat.pow_le_pow_left hlower 1440
  have hh : H ^ (144*n) < H ^ (133*n+1668) := calc
    _ < 2 ^ (1440*n) * R ^ (228*n) := hstrict
    _ ≤ H ^ 1440 * H ^ (133*n+228) := Nat.mul_le_mul hrep hr
    _ = _ := by rw [← pow_add]; congr 1; omega
  by_contra! h
  exact hh.not_ge (Nat.pow_le_pow_right hH (by omega))

/-- Individual powered-term bounds with complementary exponents at least three and four
imply the radical premise of the exponent bound. -/
theorem radical_power_mixed {A B C H R n y z : ℕ}
    (hBpos : 0 < B) (hCpos : 0 < C) (hy : 3 ≤ y) (hz : 4 ≤ z)
    (hA : A ^ n ≤ H) (hB : B ^ y ≤ H) (hC : C ^ z ≤ H) (hR : R ≤ A*B*C) :
    R ^ (12*n) ≤ H ^ (7*n+12) := by
  have ha : A ^ (12*n) ≤ H ^ 12 := by
    simpa only [← pow_mul, Nat.mul_comm n 12] using Nat.pow_le_pow_left hA 12
  have hb' : B ^ 3 ≤ H := (Nat.pow_le_pow_right hBpos hy).trans hB
  have hc' : C ^ 4 ≤ H := (Nat.pow_le_pow_right hCpos hz).trans hC
  have hb'' : B ^ (12*n) ≤ H ^ (4*n) := by
    simpa only [← pow_mul, show 3*(4*n) = 12*n by omega] using Nat.pow_le_pow_left hb' (4*n)
  have hc'' : C ^ (12*n) ≤ H ^ (3*n) := by
    simpa only [← pow_mul, show 4*(3*n) = 12*n by omega] using Nat.pow_le_pow_left hc' (3*n)
  calc
    _ ≤ (A*B*C) ^ (12*n) := Nat.pow_le_pow_left hR _
    _ = _ := by simp only [mul_pow]
    _ ≤ H ^ 12 * H ^ (4*n) * H ^ (3*n) := Nat.mul_le_mul (Nat.mul_le_mul ha hb'') hc''
    _ = _ := by rw [← pow_add, ← pow_add]; congr 1; omega

/-- Full 151 bound for a nonunit base with complementary exponent floors three and four. -/
theorem exponent_le_151_of_baker {A B C H n y z : ℕ}
    (hA : 1 < A) (hB : 0 < B) (hC : 0 < C) (hn : 0 < n) (hy : 3 ≤ y) (hz : 4 ≤ z)
    (hAH : A ^ n ≤ H) (hBH : B ^ y ≤ H) (hCH : C ^ z ≤ H)
    (hBaker : explicitBakerInequality H (∏ p ∈ (A*B*C).primeFactors, p)) : n ≤ 151 := by
  have hN := Nat.mul_pos (Nat.mul_pos (by omega : 0 < A) hB) hC
  have hR := Nat.le_of_dvd hN (Nat.prod_primeFactors_dvd _)
  exact exponent_le_151 hn ((Nat.pow_le_pow_left hA n).trans hAH)
    (radical_power_mixed hB hC hy hz hAH hBH hCH hR)
    (Finset.prod_pos fun _ hp => (Nat.prime_of_mem_primeFactors hp).pos) hBaker

end Height

namespace Envelope

noncomputable def logEnvelope (γ k s m τ t : ℝ) : ℝ :=
  Real.log γ + t + k * Real.log t - max τ ((t - m) / s)

noncomputable def peak (k s m τ L : ℝ) : ℝ :=
  max (max L (m + s * τ)) (k / (1 / s - 1))

noncomputable def shiftedLogScore (γ k rate b t : ℝ) : ℝ :=
  Real.log γ + b - rate * t + k * Real.log t

private theorem log_gap {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    Real.log x - Real.log y ≤ (x - y) / y := by
  have h := Real.log_le_sub_one_of_pos (div_pos hx hy)
  rwa [Real.log_div hx.ne' hy.ne', div_sub_one hy.ne'] at h

private theorem log_curve_tangent {k rate x y : ℝ} (hk : 0 ≤ k) (hx : 0 < x) (hy : 0 < y) :
    (k * Real.log x - rate * x) - (k * Real.log y - rate * y) ≤ (k / y - rate) * (x - y) := by
  calc
    _ = k * (Real.log x - Real.log y) - rate * (x - y) := by ring
    _ ≤ k * ((x - y) / y) - rate * (x - y) :=
      sub_le_sub_right (mul_le_mul_of_nonneg_left (log_gap hx hy) hk) _
    _ = _ := by ring

private theorem log_curve_le_at_peak {k rate D t : ℝ} (hk : 0 ≤ k) (hrate : 0 < rate)
    (hD : 0 < D) (ht : D ≤ t) :
    k * Real.log t - rate * t ≤ k * Real.log (max D (k / rate)) - rate * max D (k / rate) := by
  let x := max D (k / rate)
  change _ ≤ k * Real.log x - rate * x
  have hx : 0 < x := hD.trans_le (le_max_left _ _)
  have hcrit : k / rate ≤ x := le_max_right _ _
  have hslope : k / x ≤ rate := (div_le_iff₀ hx).mpr <| by
    simpa only [mul_comm] using (div_le_iff₀ hrate).mp hcrit
  have hnonpos : (k / x - rate) * (t - x) ≤ 0 := by
    rcases le_total (k / rate) D with h | h
    · have hxt : x ≤ t := (max_le le_rfl h).trans ht
      exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hslope) (sub_nonneg.mpr hxt)
    · have heq : x = k / rate := max_eq_right h
      have hmul : x * rate = k := (eq_div_iff hrate.ne').mp heq
      have hzero : k / x - rate = 0 := sub_eq_zero.mpr <|
        (div_eq_iff hx.ne').mpr (by simpa only [mul_comm] using hmul.symm)
      rw [hzero, zero_mul]
  exact sub_nonpos.mp ((log_curve_tangent hk (hD.trans_le ht) hx).trans hnonpos)

theorem left_le_peak (k s m τ L : ℝ) : L ≤ peak k s m τ L :=
  (le_max_left _ _).trans (le_max_left _ _)

private theorem junction_le_peak (k s m τ L : ℝ) : m + s * τ ≤ peak k s m τ L :=
  (le_max_right _ _).trans (le_max_left _ _)

private theorem logEnvelope_right {γ k s m τ t : ℝ} (hs : 0 < s)
    (ht : m + s * τ ≤ t) :
    logEnvelope γ k s m τ t = shiftedLogScore γ k (1 / s - 1) (m / s) t := by
  have hj : τ ≤ (t - m) / s := (le_div_iff₀ hs).mpr <| by
    calc
      τ * s = m + s * τ - m := by ring
      _ ≤ t - m := sub_le_sub_right ht m
  simp only [logEnvelope, shiftedLogScore, max_eq_right hj]
  ring

theorem logEnvelope_peak_score {γ k s m τ L : ℝ} (hs : 0 < s) :
    logEnvelope γ k s m τ (peak k s m τ L) =
      shiftedLogScore γ k (1 / s - 1) (m / s) (peak k s m τ L) :=
  logEnvelope_right hs (junction_le_peak k s m τ L)

theorem logEnvelope_le_at_peak {γ k s m τ L t : ℝ} (hk : 0 ≤ k)
    (hs : 0 < s) (hsone : s < 1) (hL : 0 < L) (ht : L ≤ t) :
    logEnvelope γ k s m τ t ≤ logEnvelope γ k s m τ (peak k s m τ L) := by
  let j := m + s * τ
  have hrate : 0 < 1 / s - 1 := sub_pos.mpr ((lt_div_iff₀ hs).mpr (by simpa using hsone))
  have hright (x : ℝ) (hxL : L ≤ x) (hxj : j ≤ x) :
      logEnvelope γ k s m τ x ≤ logEnvelope γ k s m τ (peak k s m τ L) := by
    rw [logEnvelope_right hs hxj, logEnvelope_peak_score hs]
    have h := log_curve_le_at_peak hk hrate (hL.trans_le (le_max_left L j)) (max_le hxL hxj)
    change _ ≤ k * Real.log (peak k s m τ L) - (1 / s - 1) * peak k s m τ L at h
    unfold shiftedLogScore
    linarith
  by_cases hjt : j ≤ t
  · exact hright t ht hjt
  · have htj : t ≤ j := le_of_lt (lt_of_not_ge hjt)
    have hjτ : (j - m) / s ≤ τ := (div_le_iff₀ hs).mpr (by dsimp only [j]; ring_nf; rfl)
    have htτ : (t - m) / s ≤ τ :=
      (div_le_div_of_nonneg_right (sub_le_sub_right htj _) hs.le).trans hjτ
    have hlogs := (Real.log_le_log_iff (hL.trans_le ht) (hL.trans_le (ht.trans htj))).mpr htj
    have hscaled := mul_le_mul_of_nonneg_left hlogs hk
    have hleft : logEnvelope γ k s m τ t ≤ logEnvelope γ k s m τ j := by
      simp only [logEnvelope, max_eq_left htτ, max_eq_left hjτ]
      linarith
    exact hleft.trans (hright j (ht.trans htj) le_rfl)

theorem logEnvelope_attains_maximum {γ k s m τ L : ℝ} (hk : 0 ≤ k)
    (hs : 0 < s) (hsone : s < 1) (hL : 0 < L) :
    L ≤ peak k s m τ L ∧ ∀ t, L ≤ t →
      logEnvelope γ k s m τ t ≤ logEnvelope γ k s m τ (peak k s m τ L) :=
  ⟨left_le_peak k s m τ L, fun _ ht => logEnvelope_le_at_peak hk hs hsone hL ht⟩

theorem log_premises_incompatible {γ k s m τ L r h : ℝ} (hk : 0 ≤ k)
    (hs : 0 < s) (hsone : s < 1) (hL : 0 < L) (hr : L ≤ r) (hh : τ ≤ h)
    (hproduct : r ≤ m + s * h) (hBaker : h < Real.log γ + r + k * Real.log r)
    (hnegative : shiftedLogScore γ k (1 / s - 1) (m / s) (peak k s m τ L) < 0) : False := by
  have hline : (r - m) / s ≤ h := (div_le_iff₀ hs).mpr <| by
    calc
      r - m ≤ m + s * h - m := sub_le_sub_right hproduct m
      _ = h * s := by ring
  have hpositive : 0 < logEnvelope γ k s m τ r :=
    sub_pos.mpr ((max_le hh hline).trans_lt hBaker)
  have hmax := logEnvelope_le_at_peak (γ := γ) hk hs hsone hL hr (m := m) (τ := τ)
  rw [logEnvelope_peak_score hs] at hmax
  exact (hpositive.trans_le hmax).not_gt hnegative

theorem explicit_inequality_incompatible {γ s m τ L R H : ℝ} {k : ℕ}
    (hγ : 0 < γ) (hR : 1 < R) (hH : 0 < H) (hs : 0 < s) (hsone : s < 1)
    (hL : 0 < L) (hsupport : L ≤ Real.log R) (hfloor : τ ≤ Real.log H)
    (hproduct : Real.log R ≤ m + s * Real.log H)
    (hBaker : H < γ * R * Real.log R ^ k)
    (hnegative : shiftedLogScore γ k (1 / s - 1) (m / s) (peak k s m τ L) < 0) : False := by
  have hRpos : 0 < R := zero_lt_one.trans hR
  have hlog := Real.log_pos hR
  have hB := Real.log_lt_log hH hBaker
  rw [Real.log_mul (mul_ne_zero hγ.ne' hRpos.ne') (pow_ne_zero _ hlog.ne'),
    Real.log_mul hγ.ne' hRpos.ne', Real.log_pow] at hB
  exact log_premises_incompatible (Nat.cast_nonneg k) hs hsone hL hsupport hfloor
    hproduct hB hnegative

theorem primorial_step_score_bound {γ k rate b L y a : ℝ}
    (hγ : 0 < γ) (hk : 0 ≤ k) (hL : 0 < L) (hy : 0 < y)
    (hmean : (L + y) / (k + 1) ≤ y) (hslope : a ≤ rate - k / L) :
    shiftedLogScore (γ / (k + 1)) (k + 1) rate b (L + y) - shiftedLogScore γ k rate b L ≤
      Real.log y - a * y := by
  have hkone : 0 < k + 1 := by linarith
  have hsum : 0 < L + y := add_pos hL hy
  have hlog : Real.log (L + y) - Real.log L ≤ y / L := by
    simpa only [add_sub_cancel_left] using (log_gap hsum hL)
  have hmeanlog : Real.log (L + y) - Real.log (k + 1) ≤ Real.log y := by
    rw [← Real.log_div hsum.ne' hkone.ne']
    exact (Real.log_le_log_iff (div_pos hsum hkone) hy).mpr hmean
  simp only [shiftedLogScore, Real.log_div hγ.ne' hkone.ne']
  calc
    _ = k * (Real.log (L + y) - Real.log L) - rate * y +
        (Real.log (L + y) - Real.log (k + 1)) := by ring
    _ ≤ k * (y / L) - rate * y + Real.log y :=
      add_le_add (sub_le_sub_right (mul_le_mul_of_nonneg_left hlog hk) _) hmeanlog
    _ = Real.log y - (rate - k / L) * y := by ring
    _ ≤ _ := sub_le_sub_left (mul_le_mul_of_nonneg_right hslope hy.le) _

theorem tail_log_bound_nonincreasing {a y z : ℝ} (hy : 0 < y) (hyz : y ≤ z)
    (hslope : 1 / y ≤ a) : Real.log z - a * z ≤ Real.log y - a * y := by
  have h := log_curve_tangent (k := 1) (rate := a) zero_le_one (hy.trans_le hyz) hy
  simp only [one_mul] at h
  exact sub_nonpos.mp (h.trans (mul_nonpos_of_nonpos_of_nonneg
    (sub_nonpos.mpr hslope) (sub_nonneg.mpr hyz)))

theorem primorial_step_score_lt {γ k rate b L y a y₀ : ℝ}
    (hγ : 0 < γ) (hk : 0 ≤ k) (hL : 0 < L) (hy₀ : 0 < y₀) (hy : y₀ ≤ y)
    (hmean : (L + y) / (k + 1) ≤ y) (hslope : a ≤ rate - k / L)
    (hinv : 1 / y₀ ≤ a) (hnegative : Real.log y₀ < a * y₀) :
    shiftedLogScore (γ / (k + 1)) (k + 1) rate b (L + y) < shiftedLogScore γ k rate b L := by
  have h := (primorial_step_score_bound (b := b) hγ hk hL (hy₀.trans_le hy) hmean hslope).trans
    (tail_log_bound_nonincreasing hy₀ hy hinv)
  exact sub_neg.mp (h.trans_lt (sub_neg.mpr hnegative))

end Envelope

namespace Quota

theorem prefix_prod_le_of_sublist {bank chosen : List ℕ}
    (hbank : bank.SortedLE) (hchosen : chosen <+ bank) :
    (bank.take chosen.length).prod ≤ chosen.prod := by
  obtain ⟨index, hindex⟩ :=
    List.sublist_iff_exists_orderEmbedding_getElem?_eq.mp hchosen
  apply List.Forall₂.prod_le_prod'
  apply List.forall₂_of_length_eq_of_get
  · simp [Nat.min_eq_left hchosen.length_le]
  intro i hi hj
  have hibank : i < bank.length := hj.trans_le hchosen.length_le
  have hmatch := hindex i
  rw [List.getElem?_eq_getElem hj] at hmatch
  obtain ⟨hpos, heq⟩ := List.getElem?_eq_some_iff.mp hmatch.symm
  have hrank : i ≤ index i := index.strictMono.le_apply
  have hle : bank[i]'hibank ≤ bank[index i]'hpos :=
    List.sortedLE_iff_getElem_le_getElem_of_le.mp hbank hrank
  simpa only [List.get_eq_getElem, List.getElem_take, heq] using hle

theorem fixed_base_mul_prime_subset_dvd {b complement : ℕ} {chosen : Finset ℕ}
    (hchosen : chosen ⊆ complement.primeFactors) :
    b * (∏ p ∈ chosen, p) ∣ b * complement :=
  mul_dvd_mul_left b
    ((Finset.prod_dvd_prod_of_subset _ _ (fun p => p) hchosen).trans
      (Nat.prod_primeFactors_dvd complement))

theorem fixed_base_mul_prime_sublist_dvd {b complement : ℕ} {chosen : List ℕ}
    (hdistinct : chosen.Nodup) (hchosen : chosen.toFinset ⊆ complement.primeFactors) :
    b * chosen.prod ∣ b * complement := by
  have hprod := List.prod_toFinset (id : ℕ → ℕ) hdistinct
  simp only [List.map_id, id_eq] at hprod
  rw [← hprod]
  exact fixed_base_mul_prime_subset_dvd hchosen

theorem fixed_base_support_subset {b complement target : ℕ}
    (hb : 0 < b) (hcomplement : 0 < complement) (hcoprime : Nat.Coprime b complement)
    (htarget : target ≤ (b * complement).primeFactors.card) :
    ∃ chosen : Finset ℕ, chosen ⊆ complement.primeFactors ∧
      Disjoint chosen b.primeFactors ∧
      chosen.card = target - b.primeFactors.card ∧
      b * (∏ p ∈ chosen, p) ≤ b * complement := by
  have hd := hcoprime.disjoint_primeFactors
  have hcard : (b * complement).primeFactors.card =
      b.primeFactors.card + complement.primeFactors.card := by
    rw [hcoprime.primeFactors_mul, Finset.card_union_of_disjoint hd]
  have hneeded : target - b.primeFactors.card ≤ complement.primeFactors.card := by
    rw [hcard] at htarget
    exact Nat.sub_le_iff_le_add.mpr (by simpa [Nat.add_comm] using htarget)
  obtain ⟨chosen, hchosen, hsize⟩ := Finset.exists_subset_card_eq hneeded
  exact ⟨chosen, hchosen, Disjoint.mono_left hchosen hd.symm, hsize,
    Nat.le_of_dvd (Nat.mul_pos hb hcomplement) (fixed_base_mul_prime_subset_dvd hchosen)⟩

private theorem middle_sorted_of_three_blocks {low middle high : List ℕ}
    (hbank : (low ++ middle ++ high).SortedLE) : middle.SortedLE := by
  simpa using (hbank.pairwise.sublist
    (((List.nil_sublist low).append (List.Sublist.refl middle)).append
      (List.nil_sublist high))).sortedLE

/-- The lower bound for a feasible selection in three ordered blocks. -/
theorem quota_prefix_prod_le {low middle high lowChosen middleChosen highChosen : List ℕ}
    {quota : ℕ} (hbank : (low ++ middle ++ high).SortedLE)
    (hlow : lowChosen <+ low) (hmiddle : middleChosen <+ middle)
    (hhigh : highChosen <+ high) (hquota : middleChosen.length ≤ quota) :
    ((low ++ middle.take quota ++ high).take
        (lowChosen ++ middleChosen ++ highChosen).length).prod ≤
      (lowChosen ++ middleChosen ++ highChosen).prod := by
  have htruncated : (low ++ middle.take quota ++ high) <+ (low ++ middle ++ high) :=
    ((List.Sublist.refl low).append (List.take_sublist quota middle)).append
      (List.Sublist.refl high)
  have hsorted : (low ++ middle.take quota ++ high).SortedLE :=
    (hbank.pairwise.sublist htruncated).sortedLE
  have hcanonical : (lowChosen ++ middle.take middleChosen.length ++ highChosen) <+
      (low ++ middle.take quota ++ high) :=
    (hlow.append (List.take_sublist_take_left hquota)).append hhigh
  have hlength : (lowChosen ++ middle.take middleChosen.length ++ highChosen).length =
      (lowChosen ++ middleChosen ++ highChosen).length := by
    simp [Nat.min_eq_left hmiddle.length_le]
  have hstep := prefix_prod_le_of_sublist hsorted hcanonical
  rw [hlength] at hstep
  refine hstep.trans ?_
  simp only [List.prod_append]
  exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _
    (prefix_prod_le_of_sublist (middle_sorted_of_three_blocks hbank) hmiddle))

/-- A longer high block has the same initial segment if the original bank has enough entries. -/
theorem quota_prefix_prod_le_of_high_extension
    {low middle high extra lowChosen middleChosen highChosen : List ℕ} {quota : ℕ}
    (hbank : (low ++ middle ++ (high ++ extra)).SortedLE)
    (hlow : lowChosen <+ low) (hmiddle : middleChosen <+ middle)
    (hhigh : highChosen <+ high ++ extra) (hquota : middleChosen.length ≤ quota)
    (hcapacity : (lowChosen ++ middleChosen ++ highChosen).length ≤
      (low ++ middle.take quota ++ high).length) :
    ((low ++ middle.take quota ++ high).take
        (lowChosen ++ middleChosen ++ highChosen).length).prod ≤
      (lowChosen ++ middleChosen ++ highChosen).prod := by
  have h := quota_prefix_prod_le hbank hlow hmiddle hhigh hquota
  rw [← List.append_assoc, List.take_append_of_le_length hcapacity] at h
  exact h

theorem quota_prefix_prod_formula (low middle high : List ℕ) (quota target : ℕ) :
    ((low ++ middle.take quota ++ high).take target).prod =
      (low.take target).prod * (middle.take (min (target - low.length) quota)).prod *
        (high.take (target - low.length - (middle.take quota).length)).prod := by
  simp only [List.append_assoc, List.take_append, List.take_take, List.prod_append, mul_assoc]

/-- A strict product contradiction forces more distinct primes in the middle block. -/
theorem fixed_base_prime_quota_forced
    {low middle high extra lowChosen middleChosen highChosen : List ℕ}
    {quota b complement cap : ℕ}
    (hbank : (low ++ middle ++ (high ++ extra)).SortedLE)
    (hlow : lowChosen <+ low) (hmiddle : middleChosen <+ middle)
    (hhigh : highChosen <+ high ++ extra)
    (hcapacity : (lowChosen ++ middleChosen ++ highChosen).length ≤
      (low ++ middle.take quota ++ high).length)
    (hdistinct : (lowChosen ++ middleChosen ++ highChosen).Nodup)
    (hchosen : (lowChosen ++ middleChosen ++ highChosen).toFinset ⊆ complement.primeFactors)
    (hpositive : 0 < b * complement) (hcap : b * complement ≤ cap)
    (hcut : cap < b * ((low ++ middle.take quota ++ high).take
      (lowChosen ++ middleChosen ++ highChosen).length).prod) :
    quota < middleChosen.length := by
  by_contra! hquota
  have hprefix := quota_prefix_prod_le_of_high_extension hbank hlow hmiddle hhigh hquota hcapacity
  have hdiv := fixed_base_mul_prime_sublist_dvd (b := b) hdistinct hchosen
  exact (hcut.not_ge ((Nat.mul_le_mul_left b hprefix).trans
    ((Nat.le_of_dvd hpositive hdiv).trans hcap)))

end Quota

open Height (explicitBakerInequality powered_prime_support_eq)
open scoped BigOperators

def radical (n : ℕ) : ℕ := ∏ p ∈ n.primeFactors, p

/-- The strict explicit abc inequality on positive coprime sums of radical greater than two. -/
def PublishedExplicitBaker : Prop :=
  ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → a + b = c → a.Coprime b →
    2 < radical (a * b * c) → explicitBakerInequality c (radical (a * b * c))

/-- All placements of a fixed signature, with the strict inequality on the same powered terms. -/
def ExcludedSignature (x y z : ℕ) : Prop :=
  ∀ A B C : ℕ, PositiveBases A B C → Primitive A B C →
    (A ^ x + B ^ y = C ^ z ∨ A ^ x + C ^ z = B ^ y ∨ B ^ y + C ^ z = A ^ x) →
    explicitBakerInequality (max (A ^ x) (max (B ^ y) (C ^ z))) (radical (A * B * C)) →
    False

/-- A residual reduction on the original exponents, retaining their multiplicities. -/
def ResidualReduction : Prop :=
  ∀ A B C x y z : ℕ, Admissible A B C x y z → Primitive A B C →
    explicitBakerInequality (C ^ z) (radical (A * B * C)) →
    let signature : Multiset ℕ := ([x, y, z] : List ℕ)
    signature = ([3, 4, 11] : List ℕ) ∨ signature = ([3, 5, 7] : List ℕ) ∨
      signature = ([3, 5, 11] : List ℕ)

theorem powered_terms_pairwise_coprime {A B C x y z : ℕ}
    (h : Admissible A B C x y z) (hPrimitive : Primitive A B C) :
    (A ^ x).Coprime (B ^ y) ∧ (A ^ x).Coprime (C ^ z) ∧ (B ^ y).Coprime (C ^ z) := by
  obtain ⟨_, ⟨hx, hy, _⟩, hEq⟩ := h
  have hBase : A.Coprime B := by
    apply Nat.coprime_of_dvd
    intro p hp hpA hpB
    have hpC : p ∣ C ^ z := hEq ▸ Nat.dvd_add
      (hpA.trans (dvd_pow_self A (by omega : x ≠ 0)))
      (hpB.trans (dvd_pow_self B (by omega : y ≠ 0)))
    exact hp.not_dvd_one (hPrimitive ▸ Nat.dvd_gcd (Nat.dvd_gcd hpA hpB) (hp.dvd_of_dvd_pow hpC))
  have hAB : (A ^ x).Coprime (B ^ y) := hBase.pow x y
  exact ⟨hAB, hEq ▸ Nat.coprime_self_add_right.mpr hAB,
    hEq ▸ Nat.coprime_add_self_right.mpr hAB.symm⟩

/-- A signed solution of the septic equation, with all three Bézout coprimality conditions. -/
structure SignedSepticSolution (X Y Z : ℤ) : Prop where
  x_ne : X ≠ 0
  y_ne : Y ≠ 0
  z_ne : Z ≠ 0
  coprime_xy : IsCoprime X Y
  coprime_xz : IsCoprime X Z
  coprime_yz : IsCoprime Y Z
  equation : X ^ 5 + Y ^ 3 = Z ^ 7

/-- The nonexistence of nonzero, pairwise coprime signed septic solutions. -/
def SignedSepticExclusion : Prop := ∀ X Y Z : ℤ, ¬ SignedSepticSolution X Y Z

private theorem bases_pairwise_coprime {A B C x y z : ℕ}
    (h : Admissible A B C x y z) (hp : Primitive A B C) :
    A.Coprime B ∧ A.Coprime C ∧ B.Coprime C := by
  obtain ⟨hab, hac, hbc⟩ := powered_terms_pairwise_coprime h hp
  obtain ⟨_, ⟨hx, hy, hz⟩, _⟩ := h
  have ha := dvd_pow_self A (by omega : x ≠ 0)
  have hb := dvd_pow_self B (by omega : y ≠ 0)
  have hc := dvd_pow_self C (by omega : z ≠ 0)
  exact ⟨Nat.Coprime.of_dvd ha hb hab, Nat.Coprime.of_dvd ha hc hac,
    Nat.Coprime.of_dvd hb hc hbc⟩

/-- Each position of the positive total gives a signed solution with seventh base C.
The absolute values retain the original fifth and third bases. -/
theorem signed_septic_of_positive_placement {A B C : ℕ}
    (hpos : PositiveBases A B C) (hp : Primitive A B C)
    (heq : A ^ 3 + B ^ 5 = C ^ 7 ∨ A ^ 3 + C ^ 7 = B ^ 5 ∨ B ^ 5 + C ^ 7 = A ^ 3) :
    ∃ X Y : ℤ, X.natAbs = B ∧ Y.natAbs = A ∧ SignedSepticSolution X Y C := by
  obtain ⟨hA, hB, hC⟩ := hpos
  have ha : (A : ℤ) ≠ 0 := by exact_mod_cast hA.ne'
  have hb : (B : ℤ) ≠ 0 := by exact_mod_cast hB.ne'
  have hc : (C : ℤ) ≠ 0 := by exact_mod_cast hC.ne'
  rcases heq with he | he | he
  · obtain ⟨hab, hac, hbc⟩ := bases_pairwise_coprime (x := 3) (y := 5) (z := 7)
      ⟨⟨hA,hB,hC⟩, ⟨by decide,by decide,by decide⟩, he⟩ hp
    refine ⟨B, A, rfl, rfl, hb, ha, hc, hab.symm.isCoprime, hbc.isCoprime, hac.isCoprime, ?_⟩
    exact_mod_cast (Nat.add_comm _ _).trans he
  · have hp' : Primitive A C B := by
      simpa only [Primitive, Nat.gcd_assoc, Nat.gcd_comm, Nat.gcd_left_comm] using hp
    obtain ⟨hac, hab, hcb⟩ := bases_pairwise_coprime (x := 3) (y := 7) (z := 5)
      ⟨⟨hA,hC,hB⟩, ⟨by decide,by decide,by decide⟩, he⟩ hp'
    refine ⟨B, -(A : ℤ), rfl, by simp, hb, neg_ne_zero.mpr ha, hc, ?_, hcb.symm.isCoprime, ?_, ?_⟩
    · simpa only [IsCoprime.neg_right_iff] using hab.symm.isCoprime
    · simpa only [IsCoprime.neg_left_iff] using hac.isCoprime
    · have h : (A : ℤ)^3 + (C : ℤ)^7 = (B : ℤ)^5 := by exact_mod_cast he
      linear_combination -h
  · have hp' : Primitive B C A := by
      simpa only [Primitive, Nat.gcd_assoc, Nat.gcd_comm, Nat.gcd_left_comm] using hp
    obtain ⟨hbc, hba, hca⟩ := bases_pairwise_coprime (x := 5) (y := 7) (z := 3)
      ⟨⟨hB,hC,hA⟩, ⟨by decide,by decide,by decide⟩, he⟩ hp'
    refine ⟨-(B : ℤ), A, by simp, rfl, neg_ne_zero.mpr hb, ha, hc, ?_, ?_, hca.symm.isCoprime, ?_⟩
    · simpa only [IsCoprime.neg_left_iff] using hba.isCoprime
    · simpa only [IsCoprime.neg_left_iff] using hbc.isCoprime
    · have h : (B : ℤ)^5 + (C : ℤ)^7 = (A : ℤ)^3 := by exact_mod_cast he
      linear_combination -h

/-- The signed theorem excludes the three positive placements at any height. -/
theorem excluded_357_of_signed_septic (hs : SignedSepticExclusion) : ExcludedSignature 3 5 7 := by
  intro A B C hpos hp he _
  obtain ⟨X, Y, _, _, h⟩ := signed_septic_of_positive_placement hpos hp he
  exact hs X Y C h

private theorem radical_gt_two_of_large_sum {a b c : ℕ}
    (ha : 0 < a) (hb : 0 < b) (hLarge : 2 < c) (hEq : a + b = c)
    (hac : a.Coprime c) (hbc : b.Coprime c) : 2 < radical (a * b * c) := by
  have hc : 0 < c := by omega
  have hR : 0 < radical (a * b * c) :=
    Finset.prod_pos (fun _ hp => (Nat.prime_of_mem_primeFactors hp).pos)
  have hDiv {p : ℕ} (hp : p.Prime) (hd : p ∣ a * b * c) : p ∣ radical (a * b * c) :=
    Finset.dvd_prod_of_mem id (Nat.mem_primeFactors.mpr
      ⟨hp, hd, (Nat.mul_pos (Nat.mul_pos ha hb) hc).ne'⟩)
  obtain ⟨p, hp, hpC⟩ := Nat.exists_prime_and_dvd (by omega : c ≠ 1)
  have hpDiv := hDiv hp (dvd_mul_of_dvd_right hpC (a * b))
  by_contra h
  have hRtwo : radical (a * b * c) = 2 := by
    have hple := Nat.le_of_dvd hR hpDiv
    have hptwo := hp.two_le
    omega
  have hPrimeTwo {q : ℕ} (hq : q.Prime) (hd : q ∣ a * b * c) : q = 2 :=
    (Nat.dvd_prime_two_le Nat.prime_two hq.two_le).mp (hRtwo ▸ hDiv hq hd)
  have hpTwo : p = 2 := hPrimeTwo hp (dvd_mul_of_dvd_right hpC (a * b))
  rcases (show a ≠ 1 ∨ b ≠ 1 by omega) with hA | hB
  · obtain ⟨q, hq, hqA⟩ := Nat.exists_prime_and_dvd hA
    have hqTwo := hPrimeTwo hq (dvd_mul_of_dvd_left (dvd_mul_of_dvd_left hqA b) c)
    have hpA : p ∣ a := (hpTwo.trans hqTwo.symm).symm ▸ hqA
    exact hp.not_dvd_one (hac.gcd_eq_one ▸ Nat.dvd_gcd hpA hpC)
  · obtain ⟨q, hq, hqB⟩ := Nat.exists_prime_and_dvd hB
    have hqTwo := hPrimeTwo hq (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right hqB a) c)
    have hpB : p ∣ b := (hpTwo.trans hqTwo.symm).symm ▸ hqB
    exact hp.not_dvd_one (hbc.gcd_eq_one ▸ Nat.dvd_gcd hpB hpC)

theorem baker_on_primitive_powered_terms (hBaker : PublishedExplicitBaker) {A B C x y z : ℕ}
    (h : Admissible A B C x y z) (hPrimitive : Primitive A B C) :
    explicitBakerInequality (C ^ z) (radical (A * B * C)) := by
  have ⟨hAB, hAC, hBC⟩ := powered_terms_pairwise_coprime h hPrimitive
  obtain ⟨⟨hA, hB, hC⟩, ⟨hx, hy, hz⟩, hEq⟩ := h
  change A ^ x + B ^ y = C ^ z at hEq
  have ha := Nat.pow_pos (n := x) hA
  have hb := Nat.pow_pos (n := y) hB
  have hc : 2 < C ^ z := by
    have hC2 : 2 ≤ C := by
      by_contra hn
      have hOne : C = 1 := by omega
      rw [hOne, one_pow] at hEq
      omega
    have hlower : (8 : ℕ) ≤ C ^ z := calc
      8 = 2 ^ 3 := by decide
      _ ≤ C ^ 3 := Nat.pow_le_pow_left hC2 3
      _ ≤ C ^ z := Nat.pow_le_pow_right hC (by omega)
    omega
  have hR := radical_gt_two_of_large_sum ha hb hc hEq hAC hBC
  have hold := hBaker (A ^ x) (B ^ y) (C ^ z) ha hb (by omega) hEq hAB hR
  unfold radical at hold ⊢
  rwa [powered_prime_support_eq hA.ne' hB.ne' hC.ne' (by omega : x ≠ 0)
    (by omega : y ≠ 0) (by omega : z ≠ 0)] at hold

private theorem excluded_of_equal_signature {A B C x y z r s t : ℕ}
    (h : Admissible A B C x y z) (hp : Primitive A B C)
    (hb : explicitBakerInequality (C ^ z) (radical (A * B * C)))
    (hs : (([x, y, z] : List ℕ) : Multiset ℕ) = ([r, s, t] : List ℕ))
    (he : ExcludedSignature r s t) : False := by
  have loc := List.mem_permutations'.mpr (Multiset.coe_eq_coe.mp hs)
  change [x, y, z] ∈ [[r, s, t], [s, r, t], [s, t, r], [r, t, s], [t, r, s], [t, s, r]] at loc
  simp only [List.mem_cons, List.not_mem_nil, or_false, List.cons.injEq, and_true] at loc
  obtain ⟨⟨hA, hB, hC⟩, _, hEq⟩ := h
  change A ^ x + B ^ y = C ^ z at hEq
  have hh : max (A ^ x) (max (B ^ y) (C ^ z)) = C ^ z := by
    rw [max_eq_right (by omega : B ^ y ≤ C ^ z)]
    exact max_eq_right (by omega)
  have hhB : explicitBakerInequality (max (A ^ x) (max (B ^ y) (C ^ z))) (radical (A * B * C)) :=
    hh.symm ▸ hb
  rcases loc with h | h | h | h | h | h
  all_goals rcases h with ⟨rfl, rfl, rfl⟩
  · exact he A B C ⟨hA, hB, hC⟩ hp (Or.inl hEq) hhB
  · apply he B A C ⟨hB, hA, hC⟩
    · simpa only [Primitive, Nat.gcd_comm B A] using hp
    · exact Or.inl ((Nat.add_comm _ _).trans hEq)
    · simpa only [mul_assoc, mul_comm, mul_left_comm, max_assoc, max_comm, max_left_comm] using hhB
  · apply he C A B ⟨hC, hA, hB⟩
    · simpa only [Primitive, Nat.gcd_comm, Nat.gcd_left_comm, Nat.gcd_assoc] using hp
    · exact Or.inr (Or.inr hEq)
    · simpa only [mul_assoc, mul_comm, mul_left_comm, max_assoc, max_comm, max_left_comm] using hhB
  · apply he A C B ⟨hA, hC, hB⟩
    · simpa only [Primitive, Nat.gcd_comm, Nat.gcd_left_comm, Nat.gcd_assoc] using hp
    · exact Or.inr (Or.inl hEq)
    · simpa only [mul_assoc, mul_comm, mul_left_comm, max_assoc, max_comm, max_left_comm] using hhB
  · apply he B C A ⟨hB, hC, hA⟩
    · simpa only [Primitive, Nat.gcd_comm, Nat.gcd_left_comm, Nat.gcd_assoc] using hp
    · exact Or.inr (Or.inl ((Nat.add_comm _ _).trans hEq))
    · simpa only [mul_assoc, mul_comm, mul_left_comm, max_assoc, max_comm, max_left_comm] using hhB
  · apply he C B A ⟨hC, hB, hA⟩
    · simpa only [Primitive, Nat.gcd_comm, Nat.gcd_left_comm, Nat.gcd_assoc] using hp
    · exact Or.inr (Or.inr ((Nat.add_comm _ _).trans hEq))
    · simpa only [mul_assoc, mul_comm, mul_left_comm, max_assoc, max_comm, max_left_comm] using hhB

/-- The pointwise logical assembly from the original exponent reduction and three exclusions. -/
theorem pointwise_of_cases (hReduction : ResidualReduction)
    (h3411 : ExcludedSignature 3 4 11) (h357 : ExcludedSignature 3 5 7)
    (h3511 : ExcludedSignature 3 5 11) {A B C x y z : ℕ}
    (h : Admissible A B C x y z) (hp : Primitive A B C) :
    ¬ Height.explicitBakerInequality (C ^ z) (radical (A * B * C)) := by
  intro hb
  rcases hReduction A B C x y z h hp hb with hs | hs | hs
  · exact excluded_of_equal_signature h hp hb hs h3411
  · exact excluded_of_equal_signature h hp hb hs h357
  · exact excluded_of_equal_signature h hp hb hs h3511

/-- The universal Baker assumption contradicts the pointwise theorem at a primitive tuple. -/
theorem baker_implication_of_cases (hBaker : PublishedExplicitBaker)
    (hReduction : ResidualReduction) (h3411 : ExcludedSignature 3 4 11)
    (h357 : ExcludedSignature 3 5 7) (h3511 : ExcludedSignature 3 5 11) :
    BealConjecture := by
  intro A B C x y z hadm hp
  exact pointwise_of_cases hReduction h3411 h357 h3511 hadm hp
    (baker_on_primitive_powered_terms hBaker hadm hp)


namespace Signatures

/-- Two separate positions are divisible by the same mark. -/
def Repeated (m x y z : ℕ) : Prop :=
  (m ∣ x ∧ m ∣ y) ∨ (m ∣ x ∧ m ∣ z) ∨ (m ∣ y ∧ m ∣ z)

instance (m x y z : ℕ) : Decidable (Repeated m x y z) := by
  unfold Repeated
  infer_instance

/-- The three marked divisors occupy distinct positions. -/
def Marked (i j k x y z : ℕ) : Prop :=
  (i ∣ x ∧ j ∣ y ∧ k ∣ z) ∨ (i ∣ x ∧ j ∣ z ∧ k ∣ y) ∨
  (i ∣ y ∧ j ∣ x ∧ k ∣ z) ∨ (i ∣ y ∧ j ∣ z ∧ k ∣ x) ∨
  (i ∣ z ∧ j ∣ x ∧ k ∣ y) ∨ (i ∣ z ∧ j ∣ y ∧ k ∣ x)

instance (i j k x y z : ℕ) : Decidable (Marked i j k x y z) := by
  unfold Marked
  infer_instance

/-- Once z < 60, these are all primes from 17 through z. Only these marks are needed. -/
def largeMarks : Finset ℕ := {17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59}

theorem largeMarks_spec : ∀ p ∈ largeMarks, 17 ≤ p ∧ Nat.Prime p := by decide

/-- Divisibility patterns excluded by signed results used in the paper. -/
def MarkedExclusion (x y z : ℕ) : Prop :=
  Repeated 3 x y z ∨ Repeated 4 x y z ∨
    Marked 3 4 5 x y z ∨ Marked 3 4 7 x y z ∨ Marked 3 5 5 x y z ∨
    Marked 4 5 5 x y z ∨ Marked 3 7 7 x y z ∨
    ∃ p ∈ largeMarks, Marked 3 4 p x y z

instance (x y z : ℕ) : Decidable (MarkedExclusion x y z) := by
  unfold MarkedExclusion
  infer_instance

def Eight (x y z : ℕ) : Prop :=
  x = 3 ∧ ((y = 4 ∧ (z = 11 ∨ z = 13 ∨ z = 22 ∨ z = 26)) ∨
           (y = 5 ∧ (z = 7 ∨ z = 11 ∨ z = 13 ∨ z = 14)))

instance (x y z : ℕ) : Decidable (Eight x y z) := by
  unfold Eight
  infer_instance

set_option maxRecDepth 8192 in
set_option maxHeartbeats 3000000 in
private theorem bounded_exhaustion :
    ∀ x : Fin 5, ∀ y : Fin 8, ∀ z : Fin 60,
      let a := x.val
      let b := y.val
      let c := z.val
      3 ≤ a → a ≤ b → b ≤ c →
      3 * (a * b * c) < 5 * (a * b + a * c + b * c) →
      ¬ MarkedExclusion a b c → Eight a b c := by
  decide

private theorem inv_le {x d : ℕ} (hd : 0 < d) (hx : d ≤ x) : (1 : ℚ) / x ≤ 1 / d :=
  one_div_le_one_div_of_le (by exact_mod_cast hd) (by exact_mod_cast hx)

/-- The reciprocal inequality and the signed marked exclusions alone project the
original sorted exponents to eight triples. No a priori exponent cap is required. -/
theorem eight_of_reciprocal {x y z : ℕ} (hx : 3 ≤ x) (hxy : x ≤ y) (hyz : y ≤ z)
    (hs : (3 : ℚ) / 5 < 1 / x + 1 / y + 1 / z) (hm : ¬ MarkedExclusion x y z) :
    Eight x y z := by
  have hxz := hxy.trans hyz
  have hy : 4 ≤ y := by
    by_contra! h
    have h3 : x = 3 ∧ y = 3 := by omega
    obtain ⟨rfl, rfl⟩ := h3
    exact hm (Or.inl (Or.inl ⟨dvd_rfl, dvd_rfl⟩))
  have hxs : x < 5 := by
    by_contra! h
    have ha := inv_le (by decide : 0 < 5) h
    have hb := inv_le (by decide : 0 < 5) (h.trans hxy)
    have hc := inv_le (by decide : 0 < 5) (h.trans hxz)
    linarith
  have hys : y < 8 := by
    by_contra! h
    have ha := inv_le (by decide : 0 < 3) hx
    have hb := inv_le (by decide : 0 < 8) h
    have hc := inv_le (by decide : 0 < 8) (h.trans hyz)
    linarith
  have hzs : z < 60 := by
    by_contra! h
    have ha := inv_le (by decide : 0 < 3) hx
    have hb := inv_le (by decide : 0 < 4) hy
    have hc := inv_le (by decide : 0 < 60) h
    linarith
  have hxpos : (0 : ℚ) < x := by exact_mod_cast (by omega : 0 < x)
  have hypos : (0 : ℚ) < y := by exact_mod_cast (by omega : 0 < y)
  have hzpos : (0 : ℚ) < z := by exact_mod_cast (by omega : 0 < z)
  have hnat : 3 * (x * y * z) < 5 * (x * y + x * z + y * z) := by
    have hrat : (3 : ℚ) * (x * y * z) < 5 * (x * y + x * z + y * z) := by
      field_simp at hs
      linarith
    exact_mod_cast hrat
  exact bounded_exhaustion ⟨x, hxs⟩ ⟨y, hys⟩ ⟨z, hzs⟩ hx hxy hyz hnat hm

end Signatures

namespace Carrier

open Finset
open scoped BigOperators

/-- An inclusion-minimal set of prime divisors whose product exceeds the threshold. -/
def Minimal (Q : ℕ) (bank chosen : Finset ℕ) : Prop :=
  chosen ⊆ bank ∧ Q < ∏ p ∈ chosen, p ∧
    ∀ t ⊂ chosen, (∏ p ∈ t, p) ≤ Q

private theorem minimal_subset {bank : Finset ℕ} {Q : ℕ} (h : Q < ∏ p ∈ bank, p) :
    ∃ t, Minimal Q bank t := by
  classical
  let large := bank.powerset.filter (fun t => Q < ∏ p ∈ t, p)
  have hbank : bank ∈ large := mem_filter.mpr ⟨mem_powerset.mpr (Subset.rfl), h⟩
  obtain ⟨t, ht, hcard⟩ := large.exists_min_image card ⟨bank, hbank⟩
  obtain ⟨hsub, hlarge⟩ := mem_filter.mp ht
  have hsub' := mem_powerset.mp hsub
  refine ⟨t, hsub', hlarge, ?_⟩
  intro u hu
  by_contra! hgt
  have hsmall := card_lt_card hu
  have hu' : u ∈ large := mem_filter.mpr ⟨mem_powerset.mpr (hu.1.trans hsub'), hgt⟩
  exact hsmall.not_ge (hcard u hu')

private theorem minimal_on_base {Q a : ℕ} {bank pool : Finset ℕ}
    (hpool : pool ⊆ bank) (ha : pool ⊆ a.primeFactors) (hlarge : Q < ∏ p ∈ pool, p) :
    ∃ t, Minimal Q bank t ∧ Squarefree (∏ p ∈ t, p) ∧ (∏ p ∈ t, p) ∣ a := by
  obtain ⟨t, hsub, hgt, hmin⟩ := minimal_subset hlarge
  have ht := hsub.trans ha
  have hprime : ∀ p ∈ t, Nat.Prime p := fun p hp => Nat.prime_of_mem_primeFactors (ht hp)
  refine ⟨t, ⟨hsub.trans hpool, hgt, hmin⟩, ?_, ?_⟩
  · apply Finset.squarefree_prod_of_pairwise_isCoprime (f := fun p : ℕ => p)
    · intro p hp q hq hpq
      exact Nat.coprime_iff_isRelPrime.mp ((Nat.coprime_primes (hprime p hp) (hprime q hq)).mpr hpq)
    · exact fun p hp => (hprime p hp).prime.squarefree
  · exact (prod_dvd_prod_of_subset _ _ (fun p => p) ht).trans (Nat.prod_primeFactors_dvd a)

/-- If selected prime divisors of ac have product above Q², a or c carries a minimal
squarefree divisor above Q. The input bank may be any finite subset of this support. -/
theorem exists_minimal_squarefree_carrier {Q a c : ℕ} {bank : Finset ℕ}
    (hs : bank ⊆ (a * c).primeFactors) (hlarge : Q ^ 2 < ∏ p ∈ bank, p) :
    ∃ t, Minimal Q bank t ∧ Squarefree (∏ p ∈ t, p) ∧
      ((∏ p ∈ t, p) ∣ a ∨ (∏ p ∈ t, p) ∣ c) := by
  classical
  let left := bank.filter (fun p => p ∣ a)
  let right := bank.filter (fun p => ¬p ∣ a)
  have split : (∏ p ∈ left, p) * (∏ p ∈ right, p) = ∏ p ∈ bank, p :=
    prod_filter_mul_prod_filter_not bank (fun p => p ∣ a) (fun p => p)
  by_cases hleft : Q < ∏ p ∈ left, p
  · have hsleft : left ⊆ a.primeFactors := by
      intro p hp
      obtain ⟨hpb, hpdiv⟩ := mem_filter.mp hp
      obtain ⟨hprime, _, hpos⟩ := Nat.mem_primeFactors.mp (hs hpb)
      exact Nat.mem_primeFactors.mpr ⟨hprime, hpdiv, left_ne_zero_of_mul hpos⟩
    obtain ⟨t, ht, hsq, hd⟩ := minimal_on_base (filter_subset _ _) hsleft hleft
    exact ⟨t, ht, hsq, Or.inl hd⟩
  · have hright : Q < ∏ p ∈ right, p := by
      by_contra! hr
      have hh := Nat.mul_le_mul (le_of_not_gt hleft) hr
      rw [split, ← sq] at hh
      exact hlarge.not_ge hh
    have hsright : right ⊆ c.primeFactors := by
      intro p hp
      obtain ⟨hpb, hpndiv⟩ := mem_filter.mp hp
      obtain ⟨hprime, hdiv, hpos⟩ := Nat.mem_primeFactors.mp (hs hpb)
      exact Nat.mem_primeFactors.mpr
        ⟨hprime, (hprime.dvd_mul.mp hdiv).resolve_left hpndiv, right_ne_zero_of_mul hpos⟩
    obtain ⟨t, ht, hsq, hd⟩ := minimal_on_base (filter_subset _ _) hsright hright
    exact ⟨t, ht, hsq, Or.inr hd⟩

/-- The nonnegative representatives of +v and -v modulo M, written without integer subtraction. -/
def SignedPower (M u v : ℕ) : Prop := Nat.ModEq M u v ∨ M ∣ u + v

private theorem signed_of_three_placements {M x y z : ℕ} (hx : M ∣ x)
    (h : x + y = z ∨ x + z = y ∨ y + z = x) : SignedPower M z y := by
  have hx0 := Nat.mod_eq_zero_of_dvd hx
  rcases h with h | h | h
  · left
    change z % M = y % M
    rw [← h, Nat.add_mod, hx0, zero_add, Nat.mod_mod]
  · left
    change z % M = y % M
    rw [← h, Nat.add_mod, hx0, zero_add, Nat.mod_mod]
  · right
    rwa [Nat.add_comm z y, h]

/-- From Q = floor(U^(1/15)) only its strict upper bracket is needed. The opposite
coordinate is a complete residue representative in the indicated signed root search. -/
theorem covers_all_three_placements {Q U a b c : ℕ} {bank : Finset ℕ}
    (hU : U < (Q + 1) ^ 15) (ha : a ^ 5 ≤ U) (hc : c ^ 3 ≤ U)
    (hs : bank ⊆ (a * c).primeFactors) (hlarge : Q ^ 2 < ∏ p ∈ bank, p)
    (he : a ^ 5 + b ^ 11 = c ^ 3 ∨ a ^ 5 + c ^ 3 = b ^ 11 ∨ b ^ 11 + c ^ 3 = a ^ 5) :
    ∃ t, Minimal Q bank t ∧
      let d := ∏ p ∈ t, p
      Squarefree d ∧
        ((d ∣ a ∧ c < d ^ 5 ∧ SignedPower (d ^ 5) (c ^ 3) (b ^ 11)) ∨
         (d ∣ c ∧ a < d ^ 3 ∧ SignedPower (d ^ 3) (a ^ 5) (b ^ 11))) := by
  obtain ⟨t, ht, hsq, hd⟩ := exists_minimal_squarefree_carrier hs hlarge
  let d := ∏ p ∈ t, p
  have hQ : Q + 1 ≤ d := ht.2.1
  have hden : U < d ^ 15 := hU.trans_le (Nat.pow_le_pow_left hQ 15)
  refine ⟨t, ht, hsq, ?_⟩
  rcases hd with hd | hd
  · left
    refine ⟨hd, ?_, signed_of_three_placements (pow_dvd_pow_of_dvd hd 5) he⟩
    by_contra! hle
    have hpow := Nat.pow_le_pow_left hle 3
    rw [← pow_mul] at hpow
    exact hden.not_ge (hpow.trans hc)
  · right
    have he' : c ^ 3 + b ^ 11 = a ^ 5 ∨ c ^ 3 + a ^ 5 = b ^ 11 ∨ b ^ 11 + a ^ 5 = c ^ 3 := by
      rcases he with h | h | h
      · exact Or.inr (Or.inr ((Nat.add_comm _ _).trans h))
      · exact Or.inr (Or.inl ((Nat.add_comm _ _).trans h))
      · exact Or.inl ((Nat.add_comm _ _).trans h)
    refine ⟨hd, ?_, signed_of_three_placements (pow_dvd_pow_of_dvd hd 3) he'⟩
    by_contra! hle
    have hpow := Nat.pow_le_pow_left hle 5
    rw [← pow_mul] at hpow
    exact hden.not_ge (hpow.trans ha)

/-- Two representatives in the search interval of the same residue class coincide. -/
theorem representative_unique {M u v : ℕ} (hu : u < M) (hv : v < M)
    (he : Nat.ModEq M u v) : u = v := by
  change u % M = v % M at he
  rwa [Nat.mod_eq_of_lt hu, Nat.mod_eq_of_lt hv] at he

/-- For a minimal prime set, every proper *arithmetic divisor* lies below the threshold.
This identifies the pruning rule used by the enumerators. -/
theorem proper_divisor_le {Q : ℕ} {bank t : Finset ℕ}
    (hprime : ∀ p ∈ bank, p.Prime) (hm : Minimal Q bank t)
    (hsq : Squarefree (∏ p ∈ t, p)) {u : ℕ}
    (hu : u ∣ ∏ p ∈ t, p) (hne : u ≠ ∏ p ∈ t, p) : u ≤ Q := by
  let d := ∏ p ∈ t, p
  have hd : d.primeFactors = t := Nat.primeFactors_prod (fun p hp => hprime p (hm.1 hp))
  have hs : u.primeFactors ⊆ t := hd ▸ Nat.primeFactors_mono hu hsq.ne_zero
  have hsu := Squarefree.squarefree_of_dvd hu hsq
  have hval := Nat.prod_primeFactors_of_squarefree hsu
  have hn : u.primeFactors ≠ t := fun ht => hne (hval.symm.trans (by rw [ht]))
  rw [← hval]
  exact hm.2.2 _ (Finset.ssubset_iff_subset_ne.mpr ⟨hs, hn⟩)

private def residuePlacements (a b c : ℕ) : Prop :=
  Nat.ModEq 31 (a^5 + b^11) (c^3) ∨ Nat.ModEq 31 (a^5 + c^3) (b^11) ∨
    Nat.ModEq 31 (b^11 + c^3) (a^5)

private instance (a b c : ℕ) : Decidable (residuePlacements a b c) := by
  unfold residuePlacements
  infer_instance

set_option maxRecDepth 8192 in
set_option maxHeartbeats 600000 in
private theorem sieve31 : ∀ a c : Fin 31,
    ¬residuePlacements a.val 10 c.val ∧ ¬residuePlacements a.val 21 c.val := by decide

/-- The two forbidden eleventh-base residues apply in each of the three placements,
including zero residues at the other coordinates. -/
theorem eleventh_residues_mod_31 {a b c : ℕ}
    (he : a ^ 5 + b ^ 11 = c ^ 3 ∨ a ^ 5 + c ^ 3 = b ^ 11 ∨ b ^ 11 + c ^ 3 = a ^ 5) :
    b % 31 ≠ 10 ∧ b % 31 ≠ 21 := by
  have ha := (Nat.mod_modEq a 31).pow 5
  have hb := (Nat.mod_modEq b 31).pow 11
  have hc := (Nat.mod_modEq c 31).pow 3
  have hr : residuePlacements (a%31) (b%31) (c%31) := by
    rcases he with h | h | h
    · exact Or.inl ((ha.add hb).trans (h ▸ hc.symm))
    · exact Or.inr (Or.inl ((ha.add hc).trans (h ▸ hb.symm)))
    · exact Or.inr (Or.inr ((hb.add hc).trans (h ▸ ha.symm)))
  have ht := sieve31 ⟨a%31, Nat.mod_lt _ (by decide)⟩ ⟨c%31, Nat.mod_lt _ (by decide)⟩
  exact ⟨fun h => ht.1 (h ▸ hr), fun h => ht.2 (h ▸ hr)⟩

/-- Bézout reconstruction of the cubic roots of an eleventh power in a commutative
group, applied by the checker to the units modulo a carrier power. -/
theorem cubic_eleventh_roots {G : Type*} [CommGroup G] (b z : G) :
    z ^ 3 = b ^ 11 ↔ ∃! y : G, y ^ 3 = b ∧ y ^ 11 = z := by
  constructor
  · intro h
    let y := b^4 / z
    have hc : y^3 = b := by
      dsimp [y]
      rw [div_pow, ← pow_mul, h, show 4*3=11+1 by decide, pow_succ', mul_div_cancel_right]
    have he : y^11 = z := calc
      _ = (y^3)^4 / y := by rw [← pow_mul, show 3*4=11+1 by decide, pow_succ y 11, mul_div_cancel_right]
      _ = b^4 / (b^4/z) := by rw [hc]
      _ = z := by simp
    refine ⟨y, ⟨hc, he⟩, ?_⟩
    rintro w ⟨hw, hew⟩
    calc
      w = (w^3)^4 / w^11 := by rw [← pow_mul, show 3*4=11+1 by decide, pow_succ', mul_div_cancel_right]
      _ = y := by rw [hw, hew]
  · rintro ⟨y, ⟨hb, hz⟩, _⟩
    rw [← hb, ← hz, ← pow_mul, ← pow_mul]

/-- Bézout reconstruction of fifth roots of an eleventh power. -/
theorem fifth_eleventh_roots {G : Type*} [CommGroup G] (b z : G) :
    z ^ 5 = b ^ 11 ↔ ∃! y : G, y ^ 5 = b ∧ y ^ 11 = z := by
  constructor
  · intro h
    let y := z / b^2
    have hc : y^5 = b := by
      dsimp [y]
      rw [div_pow, h, ← pow_mul, show 11=2*5+1 by decide, pow_succ', mul_div_cancel_right]
    have he : y^11 = z := calc
      _ = y * (y^5)^2 := by rw [← pow_mul, show 11=5*2+1 by decide, pow_succ']
      _ = (z/b^2) * b^2 := by rw [hc]
      _ = z := by simp
    refine ⟨y, ⟨hc, he⟩, ?_⟩
    rintro w ⟨hw, hew⟩
    calc
      w = w^11 / (w^5)^2 := by rw [← pow_mul, show 11=5*2+1 by decide, pow_succ', mul_div_cancel_right]
      _ = y := by rw [hw, hew]
  · rintro ⟨y, ⟨hb, hz⟩, _⟩
    rw [← hb, ← hz, ← pow_mul, ← pow_mul]

end Carrier

/-- Five of the eight original sorted labels have further exclusions in the manuscript. -/
def Five (r s t : ℕ) : Prop :=
  r = 3 ∧ ((s = 4 ∧ (t = 13 ∨ t = 22 ∨ t = 26)) ∨ (s = 5 ∧ (t = 13 ∨ t = 14)))

instance (r s t : ℕ) : Decidable (Five r s t) := by
  unfold Five
  infer_instance

/-- An arithmetic or source statement about the original exponents in increasing order. -/
def OnOriginalSignatures (P : ℕ → ℕ → ℕ → Prop) : Prop :=
  ∀ A B C x y z r s t : ℕ, Admissible A B C x y z → Primitive A B C →
    Height.explicitBakerInequality (C ^ z) (radical (A * B * C)) →
    3 ≤ r → r ≤ s → s ≤ t →
    (([x,y,z] : List ℕ) : Multiset ℕ) = ([r,s,t] : List ℕ) → P r s t

/-- Power-of-integers form of the paper's height cutoff and logarithmic score test. -/
def HeightRadicalInput : Prop :=
  ∀ A B C x y z : ℕ, Admissible A B C x y z → Primitive A B C →
    Height.explicitBakerInequality (C ^ z) (radical (A * B * C)) →
    (C ^ z) ^ 3 < radical (A * B * C) ^ 5

set_option exponentiation.threshold 1024 in
/-- At height 2^200 and above the twelfth moment already forces the radical ratio. -/
theorem radical_ratio_from_200 {H R : ℕ} (hR : 0 < R)
    (hb : Height.explicitBakerInequality H R) (hH : 2 ^ 200 ≤ H) : H ^ 3 < R ^ 5 := by
  by_contra! h
  have hh : H ^ 60 < 2 ^ 600 * R ^ 95 := by
    simpa only [mul_pow, ← pow_mul] using
      Nat.pow_lt_pow_left (Height.twelfth_moment_of_baker hR hb) (by decide : 5 ≠ 0)
  have hr : R ^ 95 ≤ H ^ 57 := by
    simpa only [← pow_mul] using Nat.pow_le_pow_left h 19
  have hp : (2 : ℕ) ^ 600 ≤ H ^ 3 := by
    simpa only [← pow_mul] using Nat.pow_le_pow_left hH 3
  have bad : H ^ 60 < H ^ 3 * H ^ 57 := hh.trans_le (Nat.mul_le_mul hp hr)
  exact (by simpa only [← pow_add] using bad : H ^ 60 < H ^ 60).false

namespace Dyadic

open Finset
open scoped BigOperators

set_option maxRecDepth 8192
set_option exponentiation.threshold 2048

private def cutoffPrimes := (Finset.range 64).filter Nat.Prime

private def cutoffProduct := ∏ p ∈ cutoffPrimes, p

private theorem cutoff_primes_card : cutoffPrimes.card = 18 := by decide

private theorem cutoff_product_lb : 2^613 ≤ cutoffProduct^8 := by decide

/-- Products over the 18 primes below 64 give 64^k P ≤ R · 64^18.
Taking eighth powers and using P^8 ≥ 2^613 gives the stated linear test on j. -/
private theorem dyadic_support {R j : ℕ} (hR : 0 < R) (hj : R^8 < 2^(j+1)) :
    48 * R.primeFactors.card ≤ j + 251 := by
  let k := R.primeFactors.card
  have smem (p : ℕ) : p ∈ cutoffPrimes ↔ p < 64 ∧ p.Prime := by simp [cutoffPrimes]
  have low : ∀ p ∈ cutoffPrimes, p ≤ 64 := fun p hp => ((smem p).mp hp).1.le
  have high : ∀ p ∈ R.primeFactors, p ∉ cutoffPrimes → 64 ≤ p := by
    intro p hp h
    exact le_of_not_gt (fun hlt => h ((smem p).mpr ⟨hlt, Nat.prime_of_mem_primeFactors hp⟩))
  have raw : 64 ^ k * cutoffProduct ≤ R * 64 ^ 18 := by
    rw [← cutoff_primes_card]
    exact (Height.cutoff_prime_support_product low high).trans
      (Nat.mul_le_mul_right _ (Nat.le_of_dvd hR (Nat.prod_primeFactors_dvd R)))
  have rearrange (n : ℕ) : ((64 : ℕ)^n)^8 = 2^(48*n) := by
    rw [show (64 : ℕ) = 2^6 by decide, ← pow_mul, ← pow_mul]
    congr 1
    omega
  have raised := Nat.pow_le_pow_left raw 8
  rw [mul_pow, mul_pow, rearrange, rearrange] at raised
  have comp : (2 : ℕ) ^ (48*k+613) < 2^(j+1+48*18) := calc
    _ = 2^(48*k) * 2^613 := pow_add _ _ _
    _ ≤ 2^(48*k) * cutoffProduct^8 := Nat.mul_le_mul_left _ cutoff_product_lb
    _ ≤ R^8 * 2^(48*18) := raised
    _ < 2^(j+1) * 2^(48*18) := Nat.mul_lt_mul_of_pos_right hj (by positivity)
    _ = _ := (pow_add _ _ _).symm
  have := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp comp
  change 48*k ≤ j+251
  omega

/-- After log R ≤ 25(u+1)/288, Baker gives H · den(k) < R · num(u,k). -/
private def num (j k : ℕ) := 6 * (25*(j+1))^k

private def den (k : ℕ) := 5 * k.factorial * 288^k

/-- Either endpoint comparison excludes the entire band [l,u]. The first comparison
uses H ≥ 2^120, and the second uses the contrary assumption R^5 ≤ H^3. -/
private def safe (k l u : ℕ) : Prop :=
  2^(u+1) * (num u k)^8 ≤ 2^960 * (den k)^8 ∨
    (num u k)^12 ≤ (den k)^12 * 2^l

private instance (k l u : ℕ) : Decidable (safe k l u) := by unfold safe; infer_instance

private def bands (k l : ℕ) : List ℕ → Bool
  | [] => decide (960 ≤ l)
  | u :: us => decide (safe k l u) && bands k (u+1) us

private theorem bands_cover {k l j : ℕ} {us : List ℕ} (hl : l ≤ j) (hj : j < 960)
    (h : bands k l us = true) : ∃ a b, a ≤ j ∧ j ≤ b ∧ safe k a b := by
  induction us generalizing l with
  | nil =>
    have : 960 ≤ l := of_decide_eq_true h
    omega
  | cons u us ih =>
    simp only [bands, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨hc, ht⟩ := h
    by_cases hle : j ≤ u
    · exact ⟨l,u,hl,hle,hc⟩
    · exact ih (by omega) ht

/-- Inclusive upper endpoints of consecutive dyadic bands at a fixed support size.
The first lower endpoint is truncated natural subtraction 48k−251; each next lower
endpoint is one more than the preceding upper endpoint. -/
private def upperEndpoints : ℕ → List ℕ
  | 0 => [956, 959]
  | 1 => [906, 959]
  | 2 => [865, 959]
  | 3 => [829, 959]
  | 4 => [797, 959]
  | 5 => [769, 959]
  | 6 => [744, 959]
  | 7 => [720, 959]
  | 8 => [699, 959]
  | 9 => [680, 959]
  | 10 => [663, 959]
  | 11 => [647, 959]
  | 12 => [632, 959]
  | 13 => [619, 959]
  | 14 => [606, 840, 959]
  | 15 => [595, 724, 959]
  | 16 => [585, 641, 785, 959]
  | 17 => [575, 578, 583, 593, 614, 660, 771, 959]
  | 18 => [614, 618, 626, 643, 679, 762, 959]
  | 19 => [673, 701, 763, 922, 959]
  | 20 => [733, 788, 924, 959]
  | 21 => [794, 881, 959]
  | 22 => [855, 959]
  | 23 => [916, 959]
  | 24 => [959]
  | 25 => [959]
  | _ => []

set_option maxHeartbeats 800000 in
set_option maxRecDepth 8192 in
private theorem checked_bands : ∀ k : Fin 26,
    bands k (48*k.val-251) (upperEndpoints k) = true := by decide

private theorem log_two_upper : Real.log 2 ≤ 25/36 := by
  apply (Real.log_le_iff_le_exp (by norm_num : (0 : ℝ) < 2)).mpr
  apply le_trans _ (Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 25/36) 7)
  norm_num [Finset.sum_range_succ, Nat.factorial]

private theorem upper_log {R b : ℕ} (hR : 0 < R) (hub : R^8 ≤ 2^(b+1)) :
    Real.log (R : ℝ) ≤ (25*((b:ℝ)+1))/288 := by
  have hRr : (0 : ℝ) < R := by exact_mod_cast hR
  have hr : (R:ℝ)^8 ≤ (2:ℝ)^(b+1) := by exact_mod_cast hub
  have h := Real.log_le_log (pow_pos hRr 8) hr
  rw [Real.log_pow, Real.log_pow] at h
  push_cast at h
  have hb : 0 ≤ (b:ℝ)+1 := by positivity
  have ht := mul_le_mul_of_nonneg_left log_two_upper hb
  linarith

private theorem baker_integer_band {H R b : ℕ} (hR : 0 < R)
    (hb : Height.explicitBakerInequality H R) (hub : R^8 ≤ 2^(b+1)) :
    H * den R.primeFactors.card < R * num b R.primeFactors.card := by
  let k := R.primeFactors.card
  have hR1 : (1 : ℝ) ≤ R := by exact_mod_cast hR
  have hlog := pow_le_pow_left₀ (Real.log_nonneg hR1) (upper_log hR hub) k
  have hg : (H : ℝ) < 6/5 * R * (((25*((b:ℝ)+1))/288)^k / (k.factorial : ℝ)) :=
    hb.trans_le (mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right hlog (by positivity))
      (by positivity))
  have hd : (0 : ℝ) < den k := by unfold den; positivity
  have hgt : (H : ℝ) * den k < (R:ℝ) * (num b k : ℕ) := calc
    _ < (6/5 * R * (((25*((b:ℝ)+1))/288)^k / (k.factorial : ℝ))) * den k :=
      mul_lt_mul_of_pos_right hg hd
    _ = _ := by
      unfold den num
      push_cast
      rw [div_pow]
      field_simp
  exact_mod_cast hgt

private theorem band_contradiction {H R j l u : ℕ} (hR : 0 < R)
    (hb : Height.explicitBakerInequality H R) (hH : 2^120 ≤ H) (hbad : R^5 ≤ H^3)
    (hlo : 2^j ≤ R^8) (hhi : R^8 < 2^(j+1)) (hl : l ≤ j) (hu : j ≤ u)
    (hs : safe R.primeFactors.card l u) : False := by
  let n := num u R.primeFactors.card
  let d := den R.primeFactors.card
  have hupper := hhi.le.trans (Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.succ_le_succ hu))
  have hbnd : H*d < R*n := baker_integer_band hR hb hupper
  rcases hs with hs | hs
  · have hh : H^8*d^8 < R^8*n^8 := by
      simpa only [mul_pow] using Nat.pow_lt_pow_left hbnd (by decide : 8 ≠ 0)
    have hh' : (2 : ℕ)^960 ≤ H^8 := by
      simpa only [← pow_mul] using Nat.pow_le_pow_left hH 8
    exact hh.not_ge (((Nat.mul_le_mul_right (n^8) hupper).trans hs).trans
      (Nat.mul_le_mul_right (d^8) hh'))
  · have hh : H^12*d^12 < R^12*n^12 := by
      simpa only [mul_pow] using Nat.pow_lt_pow_left hbnd (by decide : 12 ≠ 0)
    have hr : R^20 ≤ H^12 := by
      simpa only [← pow_mul] using Nat.pow_le_pow_left hbad 4
    have low : (2 : ℕ)^l ≤ R^8 := (Nat.pow_le_pow_right (by decide) hl).trans hlo
    apply hh.not_ge
    calc
      _ ≤ R^12*(d^12*2^l) := Nat.mul_le_mul_left _ hs
      _ ≤ R^12*(d^12*R^8) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ low)
      _ = R^20*d^12 := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ hr

set_option exponentiation.threshold 1024 in
/-- The strict explicit inequality above 2^120 implies the radical ratio.
The only finite data are exact integer inequalities over dyadic intervals. -/
theorem radical_ratio_from_120 {H R : ℕ} (hR : 0 < R)
    (hb : Height.explicitBakerInequality H R) (hH : 2^120 ≤ H) : H^3 < R^5 := by
  by_cases hhigh : 2^200 ≤ H
  · exact radical_ratio_from_200 hR hb hhigh
  by_contra! hbad
  have hr0 : R^5 < (2^120)^5 := by
    apply lt_of_le_of_lt hbad
    simpa only [← pow_mul] using
      Nat.pow_lt_pow_left (lt_of_not_ge hhigh) (by decide : 3 ≠ 0)
  have hr : R < 2^120 := (Nat.pow_lt_pow_iff_left (by decide : 5 ≠ 0)).mp hr0
  let j := (R^8).log2
  have hupper : R^8 < 2^(j+1) := Nat.lt_log2_self
  have hlow : 2^j ≤ R^8 := Nat.log2_self_le (pow_ne_zero _ hR.ne')
  have hj : j < 960 := (Nat.log2_lt (pow_ne_zero _ hR.ne')).mpr <| by
    simpa only [← pow_mul] using Nat.pow_lt_pow_left hr (by decide : 8 ≠ 0)
  have hk := dyadic_support hR hupper
  have hk' : R.primeFactors.card < 26 := by omega
  obtain ⟨a,b,ha,hb',hs⟩ := bands_cover (by omega : 48*R.primeFactors.card-251 ≤ j) hj
    (checked_bands ⟨R.primeFactors.card,hk'⟩)
  exact band_contradiction hR hb hH hbad hlow hupper ha hb' hs

end Dyadic

/-- The remaining low-height searches rule out an admissible primitive tuple satisfying
the same-point Baker bound whenever its height is strictly below 2^120. -/
def SmallHeightExhaustion : Prop :=
  ∀ A B C x y z : ℕ, Admissible A B C x y z → Primitive A B C → C^z < 2^120 →
    ¬ Height.explicitBakerInequality (C^z) (radical (A*B*C))

theorem height_input_of_small_exhaustion (hsmall : SmallHeightExhaustion) : HeightRadicalInput := by
  intro A B C x y z hadm hp hb
  by_cases h : C ^ z < 2 ^ 120
  · exact (hsmall A B C x y z hadm hp h hb).elim
  · exact Dyadic.radical_ratio_from_120
      (Finset.prod_pos fun _ q => (Nat.prime_of_mem_primeFactors q).pos) hb (le_of_not_gt h)

/-- A radical ratio on the original bases bounds the reciprocal sum of the actual
exponents. All comparisons up to the final clearing of denominators are over naturals. -/
theorem reciprocal_of_radical_power {A B C x y z H : ℕ}
    (hA : 0 < A) (hB : 0 < B) (hC : 0 < C) (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (hAH : A ^ x ≤ H) (hBH : B ^ y ≤ H) (hCH : C ^ z ≤ H)
    (hcut : H ^ 3 < radical (A * B * C) ^ 5) : (3 : ℚ)/5 < 1/x + 1/y + 1/z := by
  let R := radical (A * B * C)
  let N := x * y * z
  let S := y*z + x*z + x*y
  have hdiv : R ≤ A*B*C := Nat.le_of_dvd (Nat.mul_pos (Nat.mul_pos hA hB) hC)
    (Nat.prod_primeFactors_dvd _)
  have heA : A ^ N ≤ H ^ (y*z) := by
    simpa only [N, ← pow_mul, Nat.mul_assoc] using Nat.pow_le_pow_left hAH (y*z)
  have heB : B ^ N ≤ H ^ (x*z) := by
    simpa only [N, ← pow_mul, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
      using Nat.pow_le_pow_left hBH (x*z)
  have heC : C ^ N ≤ H ^ (x*y) := by
    simpa only [N, ← pow_mul, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
      using Nat.pow_le_pow_left hCH (x*y)
  have hm : R ^ N ≤ H ^ S := calc
    _ ≤ (A*B*C) ^ N := Nat.pow_le_pow_left hdiv N
    _ = A^N * B^N * C^N := by simp only [mul_pow]
    _ ≤ H^(y*z) * H^(x*z) * H^(x*y) := Nat.mul_le_mul (Nat.mul_le_mul heA heB) heC
    _ = H^S := by simp only [S, pow_add]
  have hN : 0 < N := Nat.mul_pos (Nat.mul_pos hx hy) hz
  have hc : H ^ (3*N) < R ^ (5*N) := by
    simpa only [R, ← pow_mul] using Nat.pow_lt_pow_left hcut hN.ne'
  have hu : R ^ (5*N) ≤ H ^ (5*S) := by
    simpa only [← pow_mul, Nat.mul_comm N 5, Nat.mul_comm S 5] using Nat.pow_le_pow_left hm 5
  have hp := hc.trans_le hu
  have hH : 0 < H := (Nat.pow_pos hA).trans_le hAH
  have hi : 3*N < 5*S := by
    by_contra! h
    exact hp.not_ge (Nat.pow_le_pow_right hH h)
  have hq : (3 : ℚ) * (x * y * z) < 5 * (y*z + x*z + x*y) := by exact_mod_cast hi
  have hxpos : (0 : ℚ) < x := by exact_mod_cast hx
  have hypos : (0 : ℚ) < y := by exact_mod_cast hy
  have hzpos : (0 : ℚ) < z := by exact_mod_cast hz
  field_simp
  linarith

theorem reciprocal_input_of_height (hcut : HeightRadicalInput) :
    OnOriginalSignatures (fun r s t => (3 : ℚ)/5 < 1/r + 1/s + 1/t) := by
  intro A B C x y z r s t hadm hp hb hr hrs hst hperm
  have ⟨⟨hA,hB,hC⟩, ⟨hx,hy,hz⟩, he⟩ := hadm
  change A^x+B^y=C^z at he
  have hs := reciprocal_of_radical_power hA hB hC (by omega : 0 < x) (by omega : 0 < y)
    (by omega : 0 < z) (by omega : A^x ≤ C^z) (by omega : B^y ≤ C^z) le_rfl
    (hcut A B C x y z hadm hp hb)
  have heq := ((Multiset.coe_eq_coe.mp hperm).map (fun n : ℕ => (1 : ℚ) / n)).sum_eq
  simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero] at heq
  linarith

private theorem ordered_original {x y z : ℕ} (h : LargeExponents x y z) :
    ∃ r s t : ℕ, 3 ≤ r ∧ r ≤ s ∧ s ≤ t ∧
      (([x,y,z] : List ℕ) : Multiset ℕ) = ([r,s,t] : List ℕ) := by
  obtain ⟨hx, hy, hz⟩ := h
  have cases : (x ≤ y ∧ y ≤ z) ∨ (x ≤ z ∧ z ≤ y) ∨ (y ≤ x ∧ x ≤ z) ∨
      (y ≤ z ∧ z ≤ x) ∨ (z ≤ x ∧ x ≤ y) ∨ (z ≤ y ∧ y ≤ x) := by omega
  rcases cases with h | h | h | h | h | h
  · exact ⟨x, y, z, hx, h.1, h.2, rfl⟩
  · refine ⟨x, z, y, hx, h.1, h.2, ?_⟩
    simp [Multiset.coe_eq_coe, List.perm_iff_count, List.count_cons, Nat.add_comm]
  · refine ⟨y, x, z, hy, h.1, h.2, ?_⟩
    simp [Multiset.coe_eq_coe, List.perm_iff_count, List.count_cons, Nat.add_comm, Nat.add_left_comm]
  · refine ⟨y, z, x, hy, h.1, h.2, ?_⟩
    simp [Multiset.coe_eq_coe, List.perm_iff_count, List.count_cons, Nat.add_comm, Nat.add_left_comm]
  · refine ⟨z, x, y, hz, h.1, h.2, ?_⟩
    simp [Multiset.coe_eq_coe, List.perm_iff_count, List.count_cons, Nat.add_comm, Nat.add_left_comm]
  · refine ⟨z, y, x, hz, h.1, h.2, ?_⟩
    simp [Multiset.coe_eq_coe, List.perm_iff_count, List.count_cons, Nat.add_comm, Nat.add_left_comm]

/-- Recover the three original exponent multisets from separate analytic,
marked-divisibility and fixed-label inputs. -/
theorem residualReduction_of_signature_inputs
    (hrec : OnOriginalSignatures (fun r s t => (3 : ℚ)/5 < 1/r + 1/s + 1/t))
    (hmarks : OnOriginalSignatures (fun r s t => ¬ Signatures.MarkedExclusion r s t))
    (hfive : OnOriginalSignatures (fun r s t => ¬ Five r s t)) : ResidualReduction := by
  intro A B C x y z h hp hb
  obtain ⟨r, s, t, hr, hrs, hst, perm⟩ := ordered_original h.2.1
  have get {P} (H : OnOriginalSignatures P) := H A B C x y z r s t h hp hb hr hrs hst perm
  obtain ⟨rfl, h | h⟩ := Signatures.eight_of_reciprocal hr hrs hst (get hrec) (get hmarks)
  · obtain ⟨rfl, ht | ht | ht | ht⟩ := h
    · exact Or.inl (ht ▸ perm)
    all_goals subst t; exact ((get hfive) (by decide)).elim
  · obtain ⟨rfl, ht | ht | ht | ht⟩ := h
    · exact Or.inr (Or.inl (ht ▸ perm))
    · exact Or.inr (Or.inr (ht ▸ perm))
    all_goals subst t; exact ((get hfive) (by decide)).elim

/-- The nonprimitive and common-prime formulations agree, including unit bases. -/
theorem beal_iff_common_prime :
    BealConjecture ↔ ∀ A B C x y z : ℕ, Admissible A B C x y z →
      ∃ p : ℕ, p.Prime ∧ p ∣ A ∧ p ∣ B ∧ p ∣ C := by
  constructor
  · intro h A B C x y z hadm
    obtain ⟨p, hp, hd⟩ := Nat.exists_prime_and_dvd (h A B C x y z hadm)
    obtain ⟨hab, hc⟩ := Nat.dvd_gcd_iff.mp hd
    exact ⟨p, hp, (Nat.dvd_gcd_iff.mp hab).1, (Nat.dvd_gcd_iff.mp hab).2, hc⟩
  · intro h A B C x y z hadm hprimitive
    obtain ⟨p, hp, ha, hb, hc⟩ := h A B C x y z hadm
    exact hp.not_dvd_one (hprimitive ▸ Nat.dvd_gcd (Nat.dvd_gcd ha hb) hc)

/-- The pointwise failure of Baker's strict inequality assuming all three exclusions. -/
theorem pointwise_baker_failure
    (hsmall : SmallHeightExhaustion)
    (hmarks : OnOriginalSignatures (fun r s t => ¬ Signatures.MarkedExclusion r s t))
    (hfive : OnOriginalSignatures (fun r s t => ¬ Five r s t))
    (h3411 : ExcludedSignature 3 4 11) (h357 : ExcludedSignature 3 5 7)
    (h3511 : ExcludedSignature 3 5 11)
    {A B C x y z : ℕ} (hadm : Admissible A B C x y z) (hp : Primitive A B C) :
    ¬ Height.explicitBakerInequality (C ^ z) (radical (A * B * C)) :=
  pointwise_of_cases (residualReduction_of_signature_inputs (reciprocal_input_of_height (height_input_of_small_exhaustion hsmall))
    hmarks hfive) h3411 h357 h3511 hadm hp

/-- The pointwise real lower bound assuming all three exclusions. -/
theorem pointwise_baker_bound
    (hsmall : SmallHeightExhaustion)
    (hmarks : OnOriginalSignatures (fun r s t => ¬ Signatures.MarkedExclusion r s t))
    (hfive : OnOriginalSignatures (fun r s t => ¬ Five r s t))
    (h3411 : ExcludedSignature 3 4 11) (h357 : ExcludedSignature 3 5 7)
    (h3511 : ExcludedSignature 3 5 11)
    {A B C x y z : ℕ} (hadm : Admissible A B C x y z) (hp : Primitive A B C) :
    let R := radical (A * B * C)
    let k := R.primeFactors.card
    (6 : ℝ) / 5 * (R : ℝ) * (Real.log R ^ k / (k.factorial : ℝ)) ≤ (C ^ z : ℕ) :=
  le_of_not_gt (pointwise_baker_failure hsmall hmarks hfive h3411 h357 h3511 hadm hp)

/-- The conditional implication, with the full septic exclusion an explicit argument. -/
theorem baker_to_common_prime (hbaker : PublishedExplicitBaker)
    (hsmall : SmallHeightExhaustion)
    (hmarks : OnOriginalSignatures (fun r s t => ¬ Signatures.MarkedExclusion r s t))
    (hfive : OnOriginalSignatures (fun r s t => ¬ Five r s t))
    (h3411 : ExcludedSignature 3 4 11) (h357 : ExcludedSignature 3 5 7)
    (h3511 : ExcludedSignature 3 5 11) :
    ∀ A B C x y z : ℕ, Admissible A B C x y z →
      ∃ p : ℕ, p.Prime ∧ p ∣ A ∧ p ∣ B ∧ p ∣ C := by
  apply beal_iff_common_prime.mp
  intro A B C x y z hadm hp
  exact pointwise_baker_failure hsmall hmarks hfive h3411 h357 h3511 hadm hp
    (baker_on_primitive_powered_terms hbaker hadm hp)

section SignedSepticConsequences

variable (hsmall : SmallHeightExhaustion)
  (hmarks : OnOriginalSignatures (fun r s t => ¬ Signatures.MarkedExclusion r s t))
  (hfive : OnOriginalSignatures (fun r s t => ¬ Five r s t))
  (h3411 : ExcludedSignature 3 4 11) (hseptic : SignedSepticExclusion)
  (h3511 : ExcludedSignature 3 5 11)

include hsmall hmarks hfive h3411 hseptic h3511

/-- The pointwise assertion when the septic input is supplied in signed form. -/
theorem pointwise_bound_of_signed_septic {A B C x y z : ℕ}
    (hadm : Admissible A B C x y z) (hp : Primitive A B C) :
    let R := radical (A * B * C)
    let k := R.primeFactors.card
    (6 : ℝ) / 5 * (R : ℝ) * (Real.log R ^ k / (k.factorial : ℝ)) ≤ (C ^ z : ℕ) :=
  pointwise_baker_bound hsmall hmarks hfive h3411 (excluded_357_of_signed_septic hseptic) h3511 hadm hp

/-- The common-prime implication when the septic input is supplied in signed form. -/
theorem common_prime_of_signed_septic (hbaker : PublishedExplicitBaker) :
    ∀ A B C x y z : ℕ, Admissible A B C x y z → ∃ p : ℕ, p.Prime ∧ p ∣ A ∧ p ∣ B ∧ p ∣ C :=
  baker_to_common_prime hbaker hsmall hmarks hfive h3411 (excluded_357_of_signed_septic hseptic) h3511

end SignedSepticConsequences

/-- The two exclusions available by the fourth- and eleventh-power arguments
leave only the literal septic signature. -/
theorem signature_357_of_baker
    (hsmall : SmallHeightExhaustion)
    (hmarks : OnOriginalSignatures (fun r s t => ¬ Signatures.MarkedExclusion r s t))
    (hfive : OnOriginalSignatures (fun r s t => ¬ Five r s t))
    (h3411 : ExcludedSignature 3 4 11) (h3511 : ExcludedSignature 3 5 11)
    {A B C x y z : ℕ} (hadm : Admissible A B C x y z) (hp : Primitive A B C)
    (hb : Height.explicitBakerInequality (C ^ z) (radical (A * B * C))) :
    (([x,y,z] : List ℕ) : Multiset ℕ) = ([3,5,7] : List ℕ) := by
  have hr := residualReduction_of_signature_inputs
    (reciprocal_input_of_height (height_input_of_small_exhaustion hsmall)) hmarks hfive
  rcases hr A B C x y z hadm hp hb with hs | hs | hs
  · exact (excluded_of_equal_signature hadm hp hb hs h3411).elim
  · exact hs
  · exact (excluded_of_equal_signature hadm hp hb hs h3511).elim


#print axioms Height.integer_power_bound_of_explicit_baker
#print axioms Height.fourth_moment_of_baker
#print axioms Height.twelfth_moment_of_baker
#print axioms Height.exponent_le_1558_of_explicit_baker
#print axioms Height.exponent_le_151_of_baker
#print axioms Envelope.logEnvelope_attains_maximum
#print axioms Quota.fixed_base_prime_quota_forced
#print axioms Signatures.eight_of_reciprocal
#print axioms Carrier.covers_all_three_placements
#print axioms Carrier.proper_divisor_le
#print axioms Carrier.eleventh_residues_mod_31
#print axioms Carrier.cubic_eleventh_roots
#print axioms Carrier.fifth_eleventh_roots
#print axioms reciprocal_input_of_height
#print axioms residualReduction_of_signature_inputs
#print axioms radical_ratio_from_200
#print axioms Dyadic.radical_ratio_from_120
#print axioms height_input_of_small_exhaustion
#print axioms pointwise_baker_failure
#print axioms pointwise_baker_bound
#check @pointwise_baker_bound
#print axioms baker_to_common_prime
#check @baker_to_common_prime
#print axioms signed_septic_of_positive_placement
#print axioms excluded_357_of_signed_septic
#check @excluded_357_of_signed_septic
#print axioms pointwise_bound_of_signed_septic
#check @pointwise_bound_of_signed_septic
#print axioms common_prime_of_signed_septic
#check @common_prime_of_signed_septic
#print axioms signature_357_of_baker
#check @signature_357_of_baker

end BakerBeal

namespace BakerBeal.Isogeny

variable {G L V : Type*} [AddCommGroup G] [AddCommGroup L] [AddCommGroup V]

/-- Local fifth-torsion with a global character can be lifted by a single
global torsion correction when the intersection is generated by that character. -/
theorem lift_local_torsion
    (r : G →+ L) (χ : L →+ V) (globalImage torsionImage : AddSubgroup V) (T : G)
    (hT : (5 : ℕ) • r T = 0)
    (hloc : ∀ w : L, (5 : ℕ) • w = 0 → χ w ∈ torsionImage)
    (hinj : ∀ a b : L, (5 : ℕ) • a = 0 → (5 : ℕ) • b = 0 → χ a = χ b → a = b)
    (hinter : ∀ v ∈ globalImage, v ∈ torsionImage → ∃ k : ℕ, k • χ (r T) = v)
    (w : L) (hw : (5 : ℕ) • w = 0) (hglobal : χ w ∈ globalImage) :
    ∃ Q : G, r Q = w := by
  obtain ⟨k, hk⟩ := hinter (χ w) hglobal (hloc w hw)
  refine ⟨k • T, hinj (r (k • T)) w ?_ hw ?_⟩
  · rw [map_nsmul, ← mul_nsmul, Nat.mul_comm, mul_nsmul, hT, nsmul_zero]
  · rwa [map_nsmul, map_nsmul]

/-- Repeated global division reaches the first local depth up to local torsion.
Consequently its character belongs to the sum of the global and torsion images. -/
theorem first_depth_character
    (r : G →+ L) (χ : L →+ V) (globalImage torsionImage : AddSubgroup V)
    (hglobal : ∀ Q : G, χ (r Q) ∈ globalImage)
    (hdiv : ∀ P : G, χ (r P) = 0 → ∃ Q : G, (5 : ℕ) • Q = P)
    (hzero : ∀ w : L, χ ((5 : ℕ) • w) = 0)
    (hloc : ∀ w : L, (5 : ℕ) • w = 0 → χ w ∈ torsionImage)
    (hlift : ∀ w : L, (5 : ℕ) • w = 0 → χ w ∈ globalImage → ∃ Q : G, r Q = w)
    (y : L) (n : ℕ) (P : G) (h : r P = (5 ^ (n + 1) : ℕ) • y) :
    χ y ∈ globalImage ⊔ torsionImage := by
  have lift_step (P : G) (z : L) (hz : r P = (5 : ℕ) • z) :
      ∃ Q : G, (5 : ℕ) • (r Q - z) = 0 := by
    obtain ⟨Q, hQ⟩ := hdiv P (by rw [hz]; exact hzero z)
    exact ⟨Q, by rw [nsmul_sub, ← map_nsmul, hQ, hz, sub_self]⟩
  have pow_mul (i : ℕ) : (5 ^ (i + 1) : ℕ) • y = (5 : ℕ) • ((5 ^ i : ℕ) • y) := by
    rw [← mul_nsmul, pow_succ, Nat.mul_comm (5 ^ i) 5]
  induction n generalizing P with
  | zero =>
      have h' : r P = (5 : ℕ) • y := by simpa using h
      obtain ⟨Q, hQ⟩ := lift_step P y h'
      have eq : χ y = χ (r Q) + -(χ (r Q - y)) := by rw [map_sub]; abel
      rw [eq]
      exact AddSubgroup.add_mem_sup (hglobal Q) (torsionImage.neg_mem (hloc _ hQ))
  | succ n ih =>
      let z := (5 ^ (n + 1) : ℕ) • y
      have hz : r P = (5 : ℕ) • z := h.trans (pow_mul (n + 1))
      obtain ⟨Q, hQ⟩ := lift_step P z hz
      have hz0 : χ z = 0 := by
        change χ ((5 ^ (n + 1) : ℕ) • y) = 0
        rw [pow_mul]
        exact hzero _
      have hw : χ (r Q - z) ∈ globalImage := by
        simpa only [map_sub, hz0, sub_zero] using hglobal Q
      obtain ⟨Q', hQ'⟩ := hlift (r Q - z) hQ hw
      apply ih (Q - Q')
      rw [map_sub, hQ']
      abel

#print axioms lift_local_torsion
#print axioms first_depth_character

end BakerBeal.Isogeny

/-!
# Local descent for the exceptional septic field

The final two theorems construct the local patterns for a signed specialization
and derive their incompatibility with the explicit global affine classes.
The preceding sections construct the residue maps and check their images.
Ordinary class groups, the affine basis and the geometric field selection
are established in the accompanying paper and its arithmetic scripts.
-/

section Patterns19Chapter

namespace BealLab.Jaswal.Local19

abbrev K := ZMod 19
abbrev Q := QuadraticAlgebra K 3 0
abbrev scalar : K →+* Q := algebraMap K Q

instance nonsquare : Fact (∀ r : K, r^2 ≠ 3 + 0*r) := ⟨by decide⟩

def residues : List K := List.finRange 19

def extensionResidues : List Q := residues.flatMap fun x => residues.map fun y => ⟨x,y⟩

theorem mem_residues (x : K) : x ∈ residues := List.mem_finRange x

theorem mem_extensionResidues (t : Q) : t ∈ extensionResidues := by
  obtain ⟨x,y⟩ := t
  exact List.mem_flatMap.mpr ⟨x, mem_residues x, List.mem_map.mpr ⟨y, mem_residues y, rfl⟩⟩

/-- The nonconstant part of the septic, evaluated in the common quadratic residue field. -/
def septic (z : K) (t : Q) : Q :=
  let t2 := t*t
  t2*t2*t * (t2 - scalar (35*z)*t + scalar (315*z^2))

/-- The scalar residual component fixes the constant term of the septic. -/
def rootList (z l : K) : List Q := extensionResidues.filter fun t => septic z t == septic z (scalar l)

def conjugate (t : Q) : Q := ⟨t.re,-t.im⟩

def quadraticFactor (t x : Q) : Q := (t-x)*(t-conjugate x)

def productAt (l : K) (a b c t : Q) : Q :=
  (t-scalar l) * quadraticFactor t a * quadraticFactor t b * quadraticFactor t c

def checkedProduct (z l : K) (a b c : Q) : Bool :=
  ([0,1,2,3,4,5,6] : List K).all fun k =>
    productAt l a b c (scalar k) == septic z (scalar k) - septic z (scalar l)

/-- Fifth-power character exponent (19²−1)/5. -/
def power72 (v : Q) : Q :=
  let v2 := v*v
  let v4 := v2*v2
  let v8 := v4*v4
  let v16 := v8*v8
  let v32 := v16*v16
  v32*v32*v8

theorem power72_eq (v : Q) : power72 v = v^72 := by unfold power72; ring

/-- 5 denotes a wildcard, 6 would denote a failure to find the required logarithm. -/
def digit (base value : Q) : Nat :=
  if value = 0 then 5 else
    let character := power72 value
    ((List.range 5).find? fun i => base^i == character).getD 6

def aPlus : Q := ⟨8,10⟩

def pattern (z l : K) (a b c : Q) : List Nat :=
  let offset := scalar z * aPlus
  [digit ⟨7,-4⟩ (a-offset), digit ⟨2,-1⟩ (conjugate a-offset),
   digit ⟨7,4⟩ (b-offset), digit ⟨2,1⟩ (c-offset),
   digit ⟨7,4⟩ (scalar l-offset), digit ⟨7,4⟩ (conjugate c-offset),
   digit ⟨7,4⟩ (conjugate b-offset)]

def printed : List (List Nat) := [
  [5,0,2,4,2,2,2], [0,5,2,4,2,2,2], [1,2,1,2,3,1,1],
  [1,2,3,1,0,3,3], [2,4,3,3,0,4,3], [2,4,4,1,0,3,4],
  [3,1,5,4,2,2,0], [3,1,0,4,2,2,5], [3,1,2,5,2,0,2],
  [3,1,2,0,2,5,2], [4,3,1,3,3,4,1], [4,3,4,2,3,1,4]]

def checkAt (z l : K) : Bool :=
  (z == 0 && l == 0) || (
    let roots := rootList z l
    roots.all fun a => roots.all fun b => roots.all fun c =>
      !(checkedProduct z l a b c) || printed.contains (pattern z l a b c))

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem all_checks : residues.all (fun z => residues.all (checkAt z)) = true := by decide

/-- Every global residue tuple with this characteristic polynomial has a printed pattern. -/
theorem cover_of_product (z l : K) (a b c : Q)
    (hnz : z ≠ 0 ∨ l ≠ 0)
    (hprod : ∀ t, productAt l a b c t = septic z t - septic z (scalar l)) :
    pattern z l a b c ∈ printed := by
  have hl := List.all_eq_true.mp (List.all_eq_true.mp all_checks z (mem_residues z)) l (mem_residues l)
  have disabled : (z == 0 && l == 0) = false := by
    rcases hnz with h|h <;> simp [h]
  simp only [checkAt, disabled, Bool.false_or] at hl
  have member (t : Q) (h : productAt l a b c t = 0) : t ∈ rootList z l := by
    apply List.mem_filter.mpr
    exact ⟨mem_extensionResidues t, beq_iff_eq.mpr (sub_eq_zero.mp ((hprod t).symm.trans h))⟩
  have ha := member a (by simp [productAt, quadraticFactor])
  have hb := member b (by simp [productAt, quadraticFactor])
  have hc := member c (by simp [productAt, quadraticFactor])
  have checked : checkedProduct z l a b c = true :=
    List.all_eq_true.mpr (fun k _ => beq_iff_eq.mpr (hprod (scalar k)))
  have cover := List.all_eq_true.mp (List.all_eq_true.mp (List.all_eq_true.mp hl a ha) b hb) c hc
  simpa [checked] using cover

end BealLab.Jaswal.Local19

end Patterns19Chapter

section Patterns11Chapter

namespace BealLab.Jaswal.Local11

abbrev K := ZMod 11

def residues : List K := List.finRange 11

theorem mem_residues (x : K) : x ∈ residues := List.mem_finRange x

/-- Coefficients following the leading 1, in descending order. -/
structure Quartic where
  cubic : K
  quadratic : K
  linear : K
  constant : K
  deriving DecidableEq, Repr

def Quartic.eval (q : Quartic) (t : K) : K :=
  (((t + q.cubic) * t + q.quadratic) * t + q.linear) * t + q.constant

def quadraticEval (b c x : K) := (x + b) * x + c

def constantTerm (z l : K) : K := l^5 * (l^2 - 35*z*l + 315*z^2)

/-- The four highest nontrivial product coefficients uniquely recover the quartic. -/
def quarticQuotient (z l b c : K) : Quartic :=
  let a := b - l
  let d := c - l*b
  let e := -l*c
  let h := -35*z - a
  let i := 315*z^2 - d - a*h
  let j := -e - d*h - a*i
  ⟨h, i, j, -e*h - d*i - a*j⟩

/-- The remaining three coefficients in (T-l)(T²+bT+c)q(T) = C_Z(T). -/
def lowCoefficients (z l b c : K) (q : Quartic) : Bool :=
  let a := b - l
  let d := c - l*b
  let e := -l*c
  (e*q.quadratic + d*q.linear + a*q.constant == 0) &&
  (e*q.linear + d*q.constant == 0) && (e*q.constant == -constantTerm z l)

/-- A field-element characteristic polynomial with a base-field root is a pure power. -/
def quadraticPure (b c : K) := residues.all fun t =>
  (quadraticEval b c t != 0) || ((b == -2*t) && (c == t^2))

def quarticPure (q : Quartic) := residues.all fun t =>
  (q.eval t != 0) || (q == ⟨-4*t, 6*t^2, -4*t^3, t^4⟩)

def testInput (z l b c : K) : Bool :=
  let q := quarticQuotient z l b c
  (z != 0 || l != 0) && lowCoefficients z l b c q && quadraticPure b c && quarticPure q

/-- Digits 0..4 are logarithms. A failed logarithm receives 6, outside the printed lists. -/
def character (base norm : K) : Nat :=
  ((List.range 5).find? fun i => base^i == norm^2).getD 6

def pattern (z l b c : K) (q : Quartic) : List Nat :=
  let minus := 16*z
  let plus := 19*z
  [character 4 (l-minus), character 4 (l-plus),
   character 5 (quadraticEval b c plus), character 5 (quadraticEval b c minus),
   character 3 (q.eval minus), character 3 (q.eval plus)]

def printed : List (List Nat) := [
  [0,0,3,2,4,1], [0,2,0,2,2,0], [0,3,1,2,1,2], [1,1,4,3,0,2],
  [1,3,1,3,3,1], [1,4,2,3,2,3], [2,0,3,4,3,4], [2,2,0,4,1,3],
  [2,4,2,4,4,2], [3,0,3,0,0,3], [3,1,4,0,4,0], [3,3,1,0,2,4],
  [4,1,4,1,1,4], [4,2,0,1,0,1], [4,4,2,1,3,0]]

def checkAt (z : K) : Bool := residues.all fun l => residues.all fun b => residues.all fun c =>
  !(testInput z l b c) || printed.contains (pattern z l b c (quarticQuotient z l b c))

set_option maxRecDepth 20000
set_option maxHeartbeats 0

private theorem all_checks : residues.all checkAt = true := by decide

/-- Complete coefficient-domain consequence. No pattern is assumed. -/
theorem finite_cover (z l b c : K) (h : testInput z l b c = true) :
    pattern z l b c (quarticQuotient z l b c) ∈ printed := by
  have hz := List.all_eq_true.mp all_checks z (mem_residues z)
  have hl := List.all_eq_true.mp hz l (mem_residues l)
  have hb := List.all_eq_true.mp hl b (mem_residues b)
  have hc := List.all_eq_true.mp hb c (mem_residues c)
  simpa [h] using hc

/-- Characteristic polynomial coefficient form for an arbitrary quartic. -/
theorem cover_of_coefficients (z l b c : K) (q : Quartic)
    (hnz : z ≠ 0 ∨ l ≠ 0)
    (h6 : (b-l) + q.cubic = -35*z)
    (h5 : (c-l*b) + (b-l)*q.cubic + q.quadratic = 315*z^2)
    (h4 : -l*c + (c-l*b)*q.cubic + (b-l)*q.quadratic + q.linear = 0)
    (h3 : -l*c*q.cubic + (c-l*b)*q.quadratic + (b-l)*q.linear + q.constant = 0)
    (h2 : -l*c*q.quadratic + (c-l*b)*q.linear + (b-l)*q.constant = 0)
    (h1 : -l*c*q.linear + (c-l*b)*q.constant = 0)
    (h0 : -l*c*q.constant = -constantTerm z l)
    (hquad : ∀ t, quadraticEval b c t = 0 → b = -2*t ∧ c = t^2)
    (hquart : ∀ t, q.eval t = 0 → q = ⟨-4*t, 6*t^2, -4*t^3, t^4⟩) :
    pattern z l b c q ∈ printed := by
  have hd : q.cubic = -35*z-(b-l) := by linear_combination h6
  have he : q.quadratic = 315*z^2-(c-l*b)-(b-l)*q.cubic := by linear_combination h5
  have hf : q.linear = -(-l*c)-(c-l*b)*q.cubic-(b-l)*q.quadratic := by linear_combination h4
  have hg : q.constant = -(-l*c)*q.cubic-(c-l*b)*q.quadratic-(b-l)*q.linear := by linear_combination h3
  have hq : q = quarticQuotient z l b c := by
    cases q with | mk D E F G =>
      dsimp at hd he hf hg
      subst D; subst E; subst F; subst G
      rfl
  have low : lowCoefficients z l b c q = true := by
    simp only [lowCoefficients, Bool.and_eq_true, beq_iff_eq]
    exact ⟨⟨h2, h1⟩, h0⟩
  have bp : quadraticPure b c = true := by
    apply List.all_eq_true.mpr
    intro t ht
    by_cases h : quadraticEval b c t = 0
    · obtain ⟨hb,hc⟩ := hquad t h
      simp [hb,hc]
    · simp [h]
  have qp : quarticPure q = true := by
    apply List.all_eq_true.mpr
    intro t ht
    by_cases h : q.eval t = 0
    · simp [hquart t h]
    · simp [h]
  rw [hq] at low qp ⊢
  apply finite_cover
  simpa [testInput,low,bp,qp] using hnz

end BealLab.Jaswal.Local11

end Patterns11Chapter

section ResidueSpectrumChapter

open scoped TensorProduct Polynomial
open Polynomial NumberField Module

namespace BealLab.Jaswal357

/-- A full-degree integral generator has the same minimal and multiplication polynomials
on the entire ring of integers, including primes dividing the index of the generator. -/
theorem integral_charpoly {L : Type*} [Field L] [NumberField L] (β : 𝓞 L)
    (hdeg : (minpoly ℤ β).natDegree = finrank ℤ (𝓞 L)) :
    (Algebra.lmul ℤ (𝓞 L) β).charpoly = minpoly ℤ β := by
  have hi := Algebra.IsIntegral.isIntegral (R := ℤ) β
  exact eq_of_monic_of_dvd_of_natDegree_le (minpoly.monic hi) (LinearMap.charpoly_monic _)
    (minpoly.isIntegrallyClosed_dvd hi (Algebra.aeval_self_charpoly_lmul β))
    (by rw [LinearMap.charpoly_natDegree, hdeg])

theorem charpoly_equiv {K A B : Type*} [Field K] [CommRing A] [CommRing B]
    [Algebra K A] [Algebra K B] [FiniteDimensional K A] [FiniteDimensional K B]
    (e : A ≃ₐ[K] B) (a : A) :
    (Algebra.lmul K B (e a)).charpoly = (Algebra.lmul K A a).charpoly := by
  rw [← e.toLinearEquiv.charpoly_conj (Algebra.lmul K A a)]
  congr 1
  ext b
  change (e a) * b = e (a * e.symm b)
  simp

/-- Surjective reduction onto an algebra of the original dimension preserves the full
characteristic polynomial. No condition on the order generated by the element occurs. -/
theorem residue_charpoly {S K B : Type*} [CommRing S] [Module.Free ℤ S] [Module.Finite ℤ S]
    [Field K] [CommRing B] [Algebra K B] [FiniteDimensional K B]
    (f : S →+* B) (hs : Function.Surjective f)
    (hd : finrank K B = finrank ℤ S) (β : S) :
    (Algebra.lmul K B (f β)).charpoly =
      (Algebra.lmul ℤ S β).charpoly.map (algebraMap ℤ K) := by
  let φ : K ⊗[ℤ] S →ₐ[K] B :=
    Algebra.TensorProduct.lift (IsScalarTower.toAlgHom K K B) f.toIntAlgHom
      (fun _ _ => Commute.all _ _)
  have hφ (s : S) : φ (1 ⊗ₜ[ℤ] s) = f s := by
    simp [φ, Algebra.TensorProduct.lift_tmul]
  have hsur : Function.Surjective φ := by
    intro b
    obtain ⟨s, rfl⟩ := hs b
    exact ⟨1 ⊗ₜ[ℤ] s, hφ s⟩
  have hinj : Function.Injective φ := by
    apply (LinearMap.injective_iff_surjective_of_finrank_eq_finrank (f := φ.toLinearMap) _).2 hsur
    rw [Module.finrank_baseChange, hd]
  let e := AlgEquiv.ofBijective φ ⟨hinj, hsur⟩
  have hmul : (Algebra.lmul ℤ S β).baseChange K =
      Algebra.lmul K (K ⊗[ℤ] S) (1 ⊗ₜ[ℤ] β) := by
    apply TensorProduct.AlgebraTensorModule.ext
    intro a b
    simp [Algebra.TensorProduct.tmul_mul_tmul]
  calc
    _ = (Algebra.lmul K (K ⊗[ℤ] S) (1 ⊗ₜ[ℤ] β)).charpoly := by
      exact (congrArg (fun b => (Algebra.lmul K B b).charpoly) (hφ β).symm).trans
        (charpoly_equiv e (1 ⊗ₜ[ℤ] β))
    _ = _ := by rw [← hmul, LinearMap.charpoly_baseChange]

theorem residue_minpoly {L K B : Type*} [Field L] [NumberField L] [Field K]
    [CommRing B] [Algebra K B] [FiniteDimensional K B]
    (f : 𝓞 L →+* B) (hs : Function.Surjective f)
    (hd : finrank K B = finrank ℤ (𝓞 L)) (β : 𝓞 L)
    (hdeg : (minpoly ℤ β).natDegree = finrank ℤ (𝓞 L)) :
    (Algebra.lmul K B (f β)).charpoly = (minpoly ℤ β).map (algebraMap ℤ K) := by
  rw [residue_charpoly f hs hd, integral_charpoly β hdeg]

theorem spectrum_prod {K A B : Type*} [Field K] [CommRing A] [CommRing B]
    [Algebra K A] [Algebra K B] [FiniteDimensional K A] [FiniteDimensional K B]
    (a : A) (b : B) : (Algebra.lmul K (A × B) (a,b)).charpoly =
      (Algebra.lmul K A a).charpoly * (Algebra.lmul K B b).charpoly := by
  rw [← LinearMap.charpoly_prodMap]
  congr 1

theorem spectrum_eval {K E : Type*} [Field K] [Field E] [Algebra K E]
    [FiniteDimensional K E] (β : E) (t : K) :
    (Algebra.lmul K E β).charpoly.eval t = Algebra.norm K (algebraMap K E t - β) := by
  rw [LinearMap.eval_charpoly, Algebra.norm_apply]
  congr 1
  ext x
  change t • x - β * x = (algebraMap K E t - β) * x
  rw [sub_mul, Algebra.smul_def]

theorem scalar_of_spectrum_root {K E : Type*} [Field K] [Field E] [Algebra K E]
    [FiniteDimensional K E] {β : E} {t : K} (h : (Algebra.lmul K E β).charpoly.eval t = 0) :
    β = algebraMap K E t := by
  rw [spectrum_eval, Algebra.norm_eq_zero_iff, sub_eq_zero] at h
  exact h.symm

theorem scalar_spectrum {K E : Type*} [Field K] [Field E] [Algebra K E]
    [FiniteDimensional K E] (t : K) :
    (Algebra.lmul K E (algebraMap K E t)).charpoly = (X-C t) ^ finrank K E := by
  classical
  rw [LinearMap.charpoly_def, AlgHom.commutes, LinearMap.toMatrix_algebraMap]
  simp [Matrix.scalar_apply, Matrix.charpoly_diagonal, Module.finrank_eq_card_chooseBasisIndex]

end BealLab.Jaswal357

end ResidueSpectrumChapter

section QuadraticSpectrumChapter

open Polynomial Matrix Module

namespace BealLab.Jaswal357

/-- Characteristic polynomial of multiplication in the basis (1,w) where w²=d. -/
theorem quadratic_spectrum {k : Type*} [Field k] (d : k) (v : QuadraticAlgebra k d 0) :
    (Algebra.lmul k _ v).charpoly =
      X^2 - C (2*v.re) * X + C (v.re^2 - d*v.im^2) := by
  let b := QuadraticAlgebra.basis d 0
  have hb₀ : b 0 = (1 : QuadraticAlgebra k d 0) := by
    apply b.repr.injective
    ext i
    fin_cases i <;> simp [b, QuadraticAlgebra.basis_repr_apply] <;> rfl
  have hb₁ : b 1 = (⟨0,1⟩ : QuadraticAlgebra k d 0) := by
    apply b.repr.injective
    ext i
    fin_cases i <;> simp [b, QuadraticAlgebra.basis_repr_apply]
  rw [← LinearMap.charpoly_toMatrix (Algebra.lmul k _ v) b, Matrix.charpoly_fin_two]
  congr 2
  · rw [Matrix.trace_fin_two]
    simp [LinearMap.toMatrix_apply, hb₀, hb₁, QuadraticAlgebra.basis_repr_apply, b, two_mul]
  · rw [Matrix.det_fin_two]
    simp [LinearMap.toMatrix_apply, hb₀, hb₁, QuadraticAlgebra.basis_repr_apply, b]
    ring

/-- Both conjugates occur, including the double root when v is a scalar. -/
theorem quadratic_spectrum_aeval {k : Type*} [Field k] (d : k) (v t : QuadraticAlgebra k d 0) :
    aeval t (Algebra.lmul k _ v).charpoly =
      (t-v) * (t-(⟨v.re, -v.im⟩ : QuadraticAlgebra k d 0)) := by
  rw [quadratic_spectrum]
  simp only [map_add, map_sub, map_pow, map_mul, aeval_X, aeval_C]
  ext <;> simp [pow_two, QuadraticAlgebra.algebraMap_eq] <;> ring

end BealLab.Jaswal357

end QuadraticSpectrumChapter

section CharactersChapter

namespace BealLab.Jaswal357

local instance : Fact (Nat.Prime 11) := ⟨by decide⟩
local instance : Fact (Nat.Prime 19) := ⟨by decide⟩

/-- The factorization giving Jaswal (3.6), over any characteristic-zero field. -/
theorem descent_norm_identity {K : Type*} [Field K] [CharZero K] (x z β w : K)
    (hβ : β ≠ 0) (hw : w^2 = -35)
    (hC : β^7 - 35*z*β^6 + 315*z^2*β^5 - 15^6*x^5 = 0) :
    (β - z*(35+w)/2) * (β - z*(35-w)/2) = 15*(15*x/β)^5 := by
  field_simp
  linear_combination 4*hC - z^2*β^5*hw

/-- At every degree 1, 2 or 4 place above 11, the norm squared is the fifth-power
residue symbol. These are precisely the three degrees used on the septic field. -/
theorem norm_symbol_eleven {E : Type*} [Field E] [Algebra (ZMod 11) E] [Finite E]
    (hd : Nat.card E = 11 ∨ Nat.card E = 121 ∨ Nat.card E = 14641) (u : E) :
    algebraMap (ZMod 11) E ((Algebra.norm (ZMod 11) u)^2) = u^((Nat.card E - 1)/5) := by
  rw [map_pow, FiniteField.algebraMap_norm_eq_pow (K := ZMod 11) (K' := E), ← pow_mul, Nat.card_zmod]
  rcases hd with h | h | h <;> rw [h]

/-- A character of exponent m detects no elements of order dividing a coprime n. -/
theorem character_trivial_of_coprime {G H : Type*} [Group G] [Group H]
    (χ : G →* H) {m n : Nat} (hc : Nat.Coprime m n) (hexp : ∀ h : H, h^m = 1)
    (u : G) (hu : u^n = 1) : χ u = 1 := by
  apply orderOf_eq_one_iff.mp
  apply Nat.dvd_one.mp
  rw [← hc.gcd_eq_one]
  exact Nat.dvd_gcd (orderOf_dvd_of_pow_eq_one (hexp _))
    (orderOf_dvd_of_pow_eq_one (by rw [← map_pow, hu, map_one]))

/-- In a norm descent, this criterion determines the character at a vanished
residue for any m coprime to n. In the example m=5, n=2(19−1)=36. -/
theorem companion_character_criterion {G U H : Type*} [CommGroup G] [CommGroup U]
    [CommGroup H] (ac : G →* U) (χ : U →* H) {m n : Nat} (hc : Nat.Coprime m n)
    (hexp : ∀ h : H, h^m = 1) (v w a u : G) (hnorm : v*w = a*u^m)
    (hw : (ac w)^n = 1) (ha : (ac a)^n = 1) : χ (ac v) = 1 := by
  have eq := congrArg (fun g : G => χ (ac g)) hnorm
  simpa [map_mul, map_pow, hexp, character_trivial_of_coprime χ hc hexp _ hw,
    character_trivial_of_coprime χ hc hexp _ ha] using eq

/-- A nonzero scalar times a square root of -35 has trivial fifth symbol over 19. -/
theorem companion_symbol {k : Type*} [Field k] [Algebra (ZMod 19) k]
    (z : ZMod 19) (hz : z ≠ 0) (w : k) (hw : w^2 = algebraMap (ZMod 19) k 3) :
    (algebraMap (ZMod 19) k z * w)^72 = 1 := by
  have hscalar (t : ZMod 19) (ht : t ≠ 0) : (algebraMap (ZMod 19) k t)^18 = 1 := by
    rw [← map_pow]
    exact (congrArg (algebraMap (ZMod 19) k) (ZMod.pow_card_sub_one_eq_one ht)).trans (map_one _)
  have hz72 : (algebraMap (ZMod 19) k z)^72 = 1 := by
    rw [show 72 = 18 * 4 by decide, pow_mul, hscalar z hz, one_pow]
  have hw72 : w^72 = 1 := by
    rw [show 72 = (2 * 18) * 2 by decide, pow_mul, pow_mul, hw, hscalar 3 (by decide), one_pow]
  rw [mul_pow, hz72, hw72, one_mul]

/-- The angular-component homomorphism sends an arbitrary valuation to its leading
unit. The norm equation fixes that unit's character even when the ordinary residue
of V vanishes. The variable u is the nonzero quantity 15 X / β. -/
theorem nonunit_symbol {G k : Type*} [CommGroup G] [Field k] [Finite k]
    [Algebra (ZMod 19) k] (hk : Nat.card k = 361) (ac : G →* kˣ)
    (v conjugate c u : G) (z : ZMod 19) (hz : z ≠ 0) (w : k)
    (hw : w^2 = algebraMap (ZMod 19) k 3)
    (hcomp : (ac conjugate : k) = algebraMap (ZMod 19) k z * w)
    (hc : (ac c : k) = algebraMap (ZMod 19) k 15)
    (hn : v * conjugate = c * u^5) : (ac v : k)^72 = 1 := by
  have hunit : (ac u : k)^360 = 1 := by
    letI := Fintype.ofFinite k
    have hu := FiniteField.pow_card_sub_one_eq_one (ac u : k) (ac u).ne_zero
    rwa [Fintype.card_eq_nat_card, hk] at hu
  have hc72 : (ac c : k)^72 = 1 := by
    rw [hc, ← map_pow]
    have h : (15 : ZMod 19)^72 = 1 := by decide
    rw [h, map_one]
  have hen : (ac v : k)^72 * (ac conjugate : k)^72 =
      (ac c : k)^72 * ((ac u : k)^5)^72 := by
    have hr : (ac v : k) * (ac conjugate : k) = (ac c : k) * (ac u : k)^5 := by
      simpa using congrArg (fun g : G => (ac g : k)) hn
    rw [← mul_pow, ← mul_pow, hr]
  rwa [hcomp, companion_symbol z hz w hw, hc72, ← pow_mul, hunit, mul_one, one_mul] at hen

end BealLab.Jaswal357

end CharactersChapter

section AngularComponentChapter

namespace BealLab.Jaswal357

open IsDiscreteValuationRing IsLocalRing

variable {R K : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
  [Field K] [Algebra R K] [IsFractionRing R K] {π : R}

private theorem unit_zpow_decomposition (hπ : Irreducible π) (x : Kˣ) :
    ∃ (m : ℤ) (u : Rˣ), (x : K) = algebraMap R K (u : R) * (algebraMap R K π)^m := by
  obtain ⟨m,u,hu⟩ := exists_units_eq_smul_zpow_of_irreducible hπ x.ne_zero
  exact ⟨m,u,by simpa only [Units.smul_def, Algebra.smul_def] using hu⟩

/-- The unit multiplying an integer power of a fixed uniformizer is unique. -/
theorem dvr_unit_zpow_unique (hπ : Irreducible π) (u v : Rˣ) (m n : ℤ)
    (h : algebraMap R K (u : R) * (algebraMap R K π)^m =
         algebraMap R K (v : R) * (algebraMap R K π)^n) : u = v := by
  let a := (m - min m n).toNat
  let b := (n - min m n).toNat
  have ha : (a : ℤ) = m - min m n := Int.toNat_of_nonneg (sub_nonneg.mpr (min_le_left _ _))
  have hb : (b : ℤ) = n - min m n := Int.toNat_of_nonneg (sub_nonneg.mpr (min_le_right _ _))
  have hp : algebraMap R K π ≠ 0 := by simpa using hπ.ne_zero
  apply unit_mul_pow_congr_unit hπ u v a b
  apply IsFractionRing.injective R K
  simp only [map_mul, map_pow, ← zpow_natCast (algebraMap R K π), ha, hb, zpow_sub₀ hp,
    ← mul_div_assoc]
  exact congrArg (fun t : K => t / (algebraMap R K π)^(min m n)) h

private noncomputable def dvrUnitPart (hπ : Irreducible π) (x : Kˣ) : Rˣ :=
  (unit_zpow_decomposition hπ x).choose_spec.choose

private theorem dvrUnitPart_spec (hπ : Irreducible π) (x : Kˣ) :
    ∃ m : ℤ, (x : K) = algebraMap R K (dvrUnitPart hπ x : R) * (algebraMap R K π)^m :=
  ⟨_, (unit_zpow_decomposition hπ x).choose_spec.choose_spec⟩

private theorem dvrUnitPart_eq (hπ : Irreducible π) (x : Kˣ) (u : Rˣ) (m : ℤ)
    (h : (x : K) = algebraMap R K (u : R) * (algebraMap R K π)^m) : dvrUnitPart hπ x = u := by
  obtain ⟨n,hn⟩ := dvrUnitPart_spec hπ x
  exact dvr_unit_zpow_unique hπ _ _ _ _ (hn.symm.trans h)

/-- Unit part of a fraction with respect to the chosen uniformizer, at every integer valuation. -/
noncomputable def dvrUnitPartHom (hπ : Irreducible π) : Kˣ →* Rˣ where
  toFun := dvrUnitPart hπ
  map_one' := dvrUnitPart_eq hπ 1 1 0 (by simp)
  map_mul' x y := by
    obtain ⟨m,hx⟩ := dvrUnitPart_spec hπ x
    obtain ⟨n,hy⟩ := dvrUnitPart_spec hπ y
    apply dvrUnitPart_eq hπ _ _ (m+n)
    have hp : algebraMap R K π ≠ 0 := by simpa using hπ.ne_zero
    simp only [Units.val_mul, map_mul, zpow_add₀ hp, hx, hy]
    ring

/-- Reduce the leading unit of a nonzero fraction in the residue field of a DVR. -/
noncomputable def dvrAngularComponent (hπ : Irreducible π) : Kˣ →* (ResidueField R)ˣ :=
  (Units.map (residue R).toMonoidHom).comp (dvrUnitPartHom hπ)

theorem dvrAngularComponent_eq (hπ : Irreducible π) (x : Kˣ) (u : Rˣ) (m : ℤ)
    (h : (x : K) = algebraMap R K (u : R) * (algebraMap R K π)^m) :
    dvrAngularComponent hπ x = Units.map (residue R).toMonoidHom u := by
  change Units.map _ (dvrUnitPart hπ x) = _
  rw [dvrUnitPart_eq hπ x u m h]

@[simp] theorem dvrAngularComponent_unit (hπ : Irreducible π) (u : Rˣ) :
    dvrAngularComponent hπ (Units.map (algebraMap R K).toMonoidHom u) =
      Units.map (residue R).toMonoidHom u :=
  dvrAngularComponent_eq hπ _ _ 0 (by simp)

theorem dvrAngularComponent_uniformizer (hπ : Irreducible π) :
    dvrAngularComponent hπ (Units.mk0 (algebraMap R K π) (by simpa using hπ.ne_zero)) = 1 := by
  simpa only [map_one] using dvrAngularComponent_eq hπ
    (Units.mk0 (algebraMap R K π) (by simpa using hπ.ne_zero)) 1 1 (by simp)

/-- Specialization of the nonunit norm-descent symbol to an actual DVR. The companion and
constant are integral units, so its two local hypotheses are ordinary residue equations. -/
theorem dvr_nonunit_symbol (hπ : Irreducible π) [Finite (ResidueField R)]
    [Algebra (ZMod 19) (ResidueField R)] (hk : Nat.card (ResidueField R) = 361)
    (v u : Kˣ) (companion c : Rˣ) (z : ZMod 19) (hz : z ≠ 0) (w : ResidueField R)
    (hw : w^2 = algebraMap (ZMod 19) _ 3)
    (hcomp : residue R (companion : R) = algebraMap (ZMod 19) _ z * w)
    (hc : residue R (c : R) = algebraMap (ZMod 19) _ 15)
    (hn : v * Units.map (algebraMap R K).toMonoidHom companion =
      Units.map (algebraMap R K).toMonoidHom c * u^5) :
    ((dvrAngularComponent hπ v : (ResidueField R)ˣ) : ResidueField R)^72 = 1 := by
  apply nonunit_symbol hk (dvrAngularComponent hπ) v _ _ u z hz w hw _ _ hn
  · rw [dvrAngularComponent_unit]
    exact hcomp
  · rw [dvrAngularComponent_unit]
    exact hc

end BealLab.Jaswal357

end AngularComponentChapter

section SourcePolynomialChapter

open scoped Polynomial
open Polynomial NumberField Module

namespace BealLab.Jaswal357

/-- Integral form of Jaswal (3.2). -/
noncomputable def sourcePolynomial (x z : ℤ) : ℤ[X] :=
  X^5 * (X^2-C (35*z)*X+C (315*z^2)) - C (15^6*x^5)

theorem source_degree (x z : ℤ) : (sourcePolynomial x z).natDegree = 7 := by
  unfold sourcePolynomial
  compute_degree!

/-- Converts a primitive element presentation over Q to the lattice rank over Z. -/
theorem rank_from_generator {L : Type*} [Field L] [NumberField L] (θ : 𝓞 L)
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 L) L θ} = ⊤) :
    finrank ℤ (𝓞 L) = (minpoly ℤ θ).natDegree := by
  have hint : IsIntegral ℤ ((algebraMap (𝓞 L) L) θ) := θ.isIntegral_coe
  have had : IntermediateField.adjoin ℚ {algebraMap (𝓞 L) L θ} = ⊤ := by
    apply IntermediateField.toSubalgebra_injective
    rw [IntermediateField.adjoin_toSubalgebra, hgen]
    rfl
  rw [RingOfIntegers.rank, ← (Field.primitive_element_iff_minpoly_natDegree_eq ℚ _).mp had,
    minpoly.isIntegrallyClosed_eq_field_fractions' ℚ hint, Polynomial.natDegree_map_eq_of_injective
      (IsFractionRing.injective ℤ ℚ) _, minpoly.algebraMap_eq (IsFractionRing.injective (𝓞 L) L)]

theorem source_monic (x z : ℤ) : (sourcePolynomial x z).Monic := by
  apply monic_of_natDegree_le_of_coeff_eq_one 7 (source_degree x z).le
  unfold sourcePolynomial
  compute_degree!

/-- The cover equation produces the full-degree integral generator β = 15 z ϑ.
The equation is written without a denominator, with ϑ generating the septic field. -/
theorem integral_generator_of_cover {F : Type*} [Field F] [NumberField F]
    (x z : ℤ) (hz : z ≠ 0) (v : F) (hvgen : Algebra.adjoin ℚ {v} = ⊤)
    (hdim : finrank ℤ (𝓞 F) = 7)
    (hv : (15*v^7-35*v^6+21*v^5)*(z : F)^7 = (x : F)^5) :
    ∃ β : 𝓞 F, (algebraMap (𝓞 F) F) β = 15*(z : F)*v ∧
      minpoly ℤ β = sourcePolynomial x z := by
  let r : ℚ := 15*(z : ℚ)
  have hr : r ≠ 0 := mul_ne_zero (by norm_num) (by exact_mod_cast hz)
  let a := 15*(z : F)*v
  have ha : a = (algebraMap ℚ F r)*v := by simp [a,r]
  have hroot : aeval a (sourcePolynomial x z) = 0 := by
    simp only [sourcePolynomial, map_sub, map_mul, map_add, map_pow, aeval_X,
      map_ofNat, eq_intCast, map_intCast]
    dsimp [a]
    linear_combination (15^6 : F) * hv
  have hi : IsIntegral ℤ a := ⟨_, source_monic x z, hroot⟩
  let β : 𝓞 F := ⟨a, hi⟩
  have hgen : Algebra.adjoin ℚ {a} = ⊤ := by
    apply top_unique
    rw [← hvgen]
    apply Algebra.adjoin_le
    intro w hw
    obtain rfl : w = v := Set.mem_singleton_iff.mp hw
    have hoa : a ∈ Algebra.adjoin ℚ {a} := Algebra.subset_adjoin (Set.mem_singleton a)
    have hmul := (Algebra.adjoin ℚ {a}).mul_mem ((Algebra.adjoin ℚ {a}).algebraMap_mem r⁻¹) hoa
    have hinv : algebraMap ℚ F r⁻¹ * a = w := by
      rw [ha, map_inv₀, ← mul_assoc, inv_mul_cancel₀ ((_root_.map_ne_zero _).mpr hr), one_mul]
    rwa [hinv] at hmul
  have hmin : (minpoly ℤ β).natDegree = 7 := (rank_from_generator β hgen).symm.trans hdim
  refine ⟨β, rfl, (eq_of_monic_of_dvd_of_natDegree_le
    (minpoly.monic (Algebra.IsIntegral.isIntegral (R := ℤ) β)) (source_monic x z) ?_ ?_).symm⟩
  · apply minpoly.isIntegrallyClosed_dvd (Algebra.IsIntegral.isIntegral (R := ℤ) β)
    apply (IsFractionRing.injective (𝓞 F) F)
    rw [← Polynomial.aeval_algebraMap_apply, map_zero]
    exact hroot
  · rw [hmin, source_degree]

/-- The rational specialization algebra in Jaswal (1.2)–(1.3). -/
noncomputable def coverPolynomial (x z : ℤ) : ℚ[X] :=
  15*X^7 - 35*X^6 + 21*X^5 - C ((x : ℚ)^5 / (z : ℚ)^7)

/-- An isomorphism of specialization algebras gives exactly the generator relation
used above, including the prescribed rational normalization. -/
theorem point_of_specialization {F : Type*} [Field F] [NumberField F] (x z : ℤ) (hz : z ≠ 0)
    (e : AdjoinRoot (coverPolynomial x z) ≃ₐ[ℚ] F) :
    let v := e (AdjoinRoot.root (coverPolynomial x z))
    Algebra.adjoin ℚ {v} = ⊤ ∧ (15*v^7-35*v^6+21*v^5)*(z : F)^7 = (x : F)^5 := by
  let f := coverPolynomial x z
  let v := e (AdjoinRoot.root f)
  change Algebra.adjoin ℚ {v} = ⊤ ∧ _
  constructor
  · have him : ({v} : Set F) = e.toAlgHom '' {AdjoinRoot.root f} := by simp [v]
    rw [him, Algebra.adjoin_image, AdjoinRoot.adjoinRoot_eq_top, Algebra.map_top]
    exact (AlgHom.range_eq_top e.toAlgHom).mpr e.surjective
  · have hv : aeval v f = 0 := by
      rw [show v = e (AdjoinRoot.root f) by rfl, aeval_algHom_apply, AdjoinRoot.aeval_eq,
        AdjoinRoot.mk_self, map_zero]
    have hzF : (z : F) ≠ 0 := by exact_mod_cast hz
    unfold f coverPolynomial at hv
    simp only [map_sub, map_mul, map_add, map_pow, map_ofNat, aeval_X, aeval_C, map_div₀,
      map_intCast] at hv
    exact (eq_div_iff (pow_ne_zero _ hzF)).mp (sub_eq_zero.mp hv)

end BealLab.Jaswal357

end SourcePolynomialChapter

section ExceptionalOrderChapter

/-!
# Reduction of Jaswal's fixed septic order

Let θ be an integral primitive element in a number field with minimal polynomial
as in (2.1) of Jaswal's paper. A Bézout identity for that polynomial and its
derivative places 5487136305 in the conductor of ℤ[θ]. This determines the
reduction of the full ring of integers at every prime missing that integer.
-/

noncomputable section

open NumberField Polynomial Ideal

namespace BealLab.Jaswal357

local instance : Fact (Nat.Prime 11) := ⟨by decide⟩
local instance : Fact (Nat.Prime 19) := ⟨by decide⟩

def septic : ℤ[X] :=
  X^7 - 2*X^6 + 6*X^5 + 50*X^4 + 35*X^3 + 35*X + 35

private def bezoutA : ℤ[X] :=
  36036476*X^5 - 98643758*X^4 + 254368516*X^3 + 780389166*X^2 -
  287492494*X + 334680617

private def bezoutB : ℤ[X] :=
  -(5148068*X^6) + 15562842*X^5 - 46668392*X^4 - 211272250*X^3 +
  40819210*X^2 - 47188123*X - 177905294

private theorem bezout_septic :
    bezoutA * septic + bezoutB * septic.derivative = 5487136305 := by
  have hd : septic.derivative =
      7*X^6 - 12*X^5 + 30*X^4 + 200*X^3 + 105*X^2 + 35 := by
    norm_num [septic, derivative_mul, derivative_pow]
    ring
  rw [hd]
  unfold bezoutA bezoutB septic
  ring

variable {K : Type*} [Field K] [NumberField K] {θ : 𝓞 K}

theorem conductor_contains_denominator
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    (5487136305 : 𝓞 K) ∈ conductor ℤ θ := by
  have hd : aeval θ septic.derivative ∈ conductor ℤ θ := by
    have h := conductor_mul_differentIdeal ℤ ℚ K θ hgen
    rw [hmin] at h
    have hle : conductor ℤ θ * differentIdeal ℤ (𝓞 K) ≤ conductor ℤ θ := Ideal.mul_le_right
    rw [h] at hle
    exact hle (Ideal.mem_span_singleton_self _)
  have hb := congrArg (aeval θ) bezout_septic
  have hz : aeval θ septic = 0 := hmin ▸ minpoly.aeval ℤ θ
  simp [hz] at hb
  have hc : (aeval θ) (5487136305 : ℤ[X]) = (5487136305 : 𝓞 K) :=
    map_natCast (aeval θ) 5487136305
  rw [hc] at hb
  rw [← hb]
  exact (conductor ℤ θ).mul_mem_left (aeval θ bezoutB) hd

theorem integral_coordinates_cleared
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) (β : 𝓞 K) :
    ∃ B : ℤ[X], aeval θ B = 5487136305 * β :=
  Algebra.adjoin_mem_exists_aeval ℤ θ
    ((mem_conductor_iff.mp (conductor_contains_denominator hgen hmin)) β)

theorem unique_integral_coordinates_cleared
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) (β : 𝓞 K) :
    ∃! B : ℤ[X], B.natDegree < 7 ∧ aeval θ B = 5487136305 * β := by
  have hdeg : septic.natDegree = 7 := by unfold septic; compute_degree!
  have hmon : septic.Monic := hmin ▸ minpoly.monic θ.isIntegral
  have hne : septic ≠ 1 := by intro h; simp [h] at hdeg
  obtain ⟨B,hB⟩ := integral_coordinates_cleared hgen hmin β
  have hsmall : (B %ₘ septic).natDegree < 7 :=
    hdeg ▸ natDegree_modByMonic_lt B hmon hne
  have hev : aeval θ (B %ₘ septic) = 5487136305 * β := by
    rwa [aeval_modByMonic_eq_self_of_root (hmin ▸ minpoly.aeval ℤ θ)]
  refine ⟨B %ₘ septic, ⟨hsmall, hev⟩, ?_⟩
  rintro G ⟨hG, hEval⟩
  apply sub_eq_zero.mp
  apply eq_zero_of_dvd_of_natDegree_lt (p := septic)
  · rw [← hmin]
    apply minpoly.isIntegrallyClosed_dvd θ.isIntegral
    rw [hmin, map_sub, hEval, hev, sub_self]
  · exact hdeg.symm ▸ (Polynomial.natDegree_sub_le _ _).trans_lt (max_lt hG hsmall)

theorem exponent_dvd_denominator
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    RingOfIntegers.exponent θ ∣ 5487136305 := by
  have hD : (5487136305 : ℤ) ∈ (conductor ℤ θ).under ℤ := by
    apply Ideal.mem_comap.mpr
    simpa using conductor_contains_denominator hgen hmin
  have hdiv : ((RingOfIntegers.exponent θ : ℕ) : ℤ) ∣ 5487136305 := by
    apply Ideal.mem_span_singleton.mp
    rwa [RingOfIntegers.exponent, Int.ideal_span_absNorm_eq_self]
  exact_mod_cast hdiv

theorem exceptional_not_dvd_exponent
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) {p : ℕ} (hp : p = 11 ∨ p = 19) :
    ¬ p ∣ RingOfIntegers.exponent θ := by
  intro hd
  have h := dvd_trans hd (exponent_dvd_denominator hgen hmin)
  rcases hp with rfl | rfl <;> norm_num at h

def reductionEquiv
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) {p : ℕ} [Fact p.Prime] (hp : ¬ p ∣ 5487136305) :
    ((ZMod p)[X] ⧸ span {septic.map (Int.castRingHom (ZMod p))}) ≃+*
      (𝓞 K ⧸ span {(p : 𝓞 K)}) :=
  (Ideal.quotEquivOfEq (by rw [hmin])).trans
    (RingOfIntegers.ZModXQuotSpanEquivQuotSpan (θ := θ)
      (fun h => hp (dvd_trans h (exponent_dvd_denominator hgen hmin))))

theorem reductionEquiv_mk
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) {p : ℕ} [Fact p.Prime] (hp : ¬ p ∣ 5487136305)
    (Q : ℤ[X]) :
    reductionEquiv hgen hmin hp
      (Ideal.Quotient.mk _ (Q.map (Int.castRingHom (ZMod p)))) =
        Ideal.Quotient.mk (span {(p : 𝓞 K)}) (aeval θ Q) := by
  simpa [reductionEquiv] using RingOfIntegers.ZModXQuotSpanEquivQuotSpan_mk_apply
    (θ := θ) (p := p) (fun h => hp (dvd_trans h (exponent_dvd_denominator hgen hmin))) Q

/-- Quotient of Fp[T] by one displayed factor. -/
abbrev ResidueFactor {p : ℕ} (f : (ZMod p)[X]) := (ZMod p)[X] ⧸ span {f}

def lin11 : (ZMod 11)[X] := X + 3
def quad11 : (ZMod 11)[X] := X^2 + 3*X + 9
def quart11 : (ZMod 11)[X] := X^4 + 3*X^3 + 3*X^2 + 6*X + 7

def lin19 : (ZMod 19)[X] := X - 5
def quad19a : (ZMod 19)[X] := X^2 + 2*X + 2
def quad19b : (ZMod 19)[X] := X^2 + 4*X + 5
def quad19c : (ZMod 19)[X] := X^2 - 3*X + 5

theorem septic_factors11 :
    septic.map (Int.castRingHom (ZMod 11)) = lin11 * (quad11 * quart11) := by
  simp only [septic, Polynomial.map_sub, Polynomial.map_pow, Polynomial.map_X,
    Polynomial.map_mul, Polynomial.map_ofNat, Polynomial.map_add, lin11, quad11, quart11]
  have hz : (11 : (ZMod 11)[X]) = 0 := CharP.cast_eq_zero _ 11
  linear_combination (-X^6 - 3*X^5 - 5*X^4 - 13*X^3 - 21*X^2 - 23*X - 14) * hz

theorem septic_factors19 :
    septic.map (Int.castRingHom (ZMod 19)) = lin19 * (quad19a * (quad19b * quad19c)) := by
  simp only [septic, Polynomial.map_sub, Polynomial.map_pow, Polynomial.map_X,
    Polynomial.map_mul, Polynomial.map_ofNat, Polynomial.map_add,
    lin19, quad19a, quad19b, quad19c]
  have hz : (19 : (ZMod 19)[X]) = 0 := CharP.cast_eq_zero _ 19
  linear_combination (X^5 + 3*X^4 + X^3 + 5*X^2 + 15*X + 15) * hz

private theorem split11_left : IsCoprime lin11 (quad11 * quart11) := by
  refine ⟨-X^5 - 3*X^4 - X^3 + 5*X^2 - X + 5, 1, ?_⟩
  unfold lin11 quad11 quart11
  have hz : (11 : (ZMod 11)[X]) = 0 := CharP.cast_eq_zero _ 11
  linear_combination (X^4 + 4*X^3 + 6*X^2 + 7*X + 7) * hz

private theorem split11_right : IsCoprime quad11 quart11 := by
  refine ⟨-(3*X^3) - 4*X + 5, 3*X, ?_⟩
  unfold quad11 quart11
  have hz : (11 : (ZMod 11)[X]) = 0 := CharP.cast_eq_zero _ 11
  linear_combination (-(2*X^3) + X^2 + 4) * hz

private theorem split19_left : IsCoprime lin19 (quad19a * (quad19b * quad19c)) := by
  refine ⟨-(2*X^5) + 3*X^4 - 8*X^3 - 8*X^2 - 7*X - 3, 2, ?_⟩
  unfold lin19 quad19a quad19b quad19c
  have hz : (19 : (ZMod 19)[X]) = 0 := CharP.cast_eq_zero _ 19
  linear_combination (X^5 - X^4 + 2*X^3 + 5*X^2 + 8*X + 6) * hz

private theorem split19_middle : IsCoprime quad19a (quad19b * quad19c) := by
  refine ⟨-X^3 - 7*X^2 - 9*X + 5, X+8, ?_⟩
  unfold quad19a quad19b quad19c
  have hz : (19 : (ZMod 19)[X]) = 0 := CharP.cast_eq_zero _ 19
  linear_combination (-X^3 - 2*X^2 + 3*X + 11) * hz

private theorem split19_right : IsCoprime quad19b quad19c := by
  refine ⟨-(6*X)-1, 6*X+5, ?_⟩
  unfold quad19b quad19c
  have hz : (19 : (ZMod 19)[X]) = 0 := CharP.cast_eq_zero _ 19
  linear_combination (-(2*X^2) - X + 1) * hz

private def splitProduct {p : ℕ} {a b : (ZMod p)[X]} (hr : IsCoprime a b) :
    ResidueFactor (a*b) ≃+* (ResidueFactor a × ResidueFactor b) :=
  (Ideal.quotEquivOfEq (Ideal.span_singleton_mul_span_singleton a b).symm).trans
    (Ideal.quotientMulEquivQuotientProd _ _ ((Ideal.isCoprime_span_singleton_iff _ _).mpr hr))

private theorem splitProduct_mk {p : ℕ} {a b : (ZMod p)[X]}
    (hr : IsCoprime a b) (P : (ZMod p)[X]) :
    splitProduct hr (Ideal.Quotient.mk _ P) =
      (Ideal.Quotient.mk _ P, Ideal.Quotient.mk _ P) := by
  apply Prod.ext <;> simp [splitProduct]

def crt11 : ResidueFactor (septic.map (Int.castRingHom (ZMod 11))) ≃+*
    (ResidueFactor lin11 × ResidueFactor quad11 × ResidueFactor quart11) :=
  (Ideal.quotEquivOfEq (by rw [septic_factors11])).trans <|
    (splitProduct split11_left).trans
      (RingEquiv.prodCongr (RingEquiv.refl _) (splitProduct split11_right))

def crt19 : ResidueFactor (septic.map (Int.castRingHom (ZMod 19))) ≃+*
    (ResidueFactor lin19 × ResidueFactor quad19a × ResidueFactor quad19b × ResidueFactor quad19c) :=
  (Ideal.quotEquivOfEq (by rw [septic_factors19])).trans <|
    (splitProduct split19_left).trans <| RingEquiv.prodCongr (RingEquiv.refl _) <|
      (splitProduct split19_middle).trans
        (RingEquiv.prodCongr (RingEquiv.refl _) (splitProduct split19_right))

theorem crt11_mk (P : (ZMod 11)[X]) : crt11 (Ideal.Quotient.mk _ P) =
    (Ideal.Quotient.mk _ P, Ideal.Quotient.mk _ P, Ideal.Quotient.mk _ P) := by
  simp [crt11, splitProduct_mk]

theorem crt19_mk (P : (ZMod 19)[X]) : crt19 (Ideal.Quotient.mk _ P) =
    (Ideal.Quotient.mk _ P, Ideal.Quotient.mk _ P, Ideal.Quotient.mk _ P, Ideal.Quotient.mk _ P) := by
  simp [crt19, splitProduct_mk]

/-- Every residue class of every algebraic integer of K is represented by its
three components at 11. -/
def residues11
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    (𝓞 K ⧸ span {(11 : 𝓞 K)}) ≃+*
      (ResidueFactor lin11 × ResidueFactor quad11 × ResidueFactor quart11) :=
  (reductionEquiv (p := 11) hgen hmin (by decide)).symm.trans crt11

/-- The four simultaneous components at 19, in the order linear, quadratic
a, quadratic b, quadratic c. -/
def residues19
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    (𝓞 K ⧸ span {(19 : 𝓞 K)}) ≃+* (ResidueFactor lin19 × ResidueFactor quad19a ×
      ResidueFactor quad19b × ResidueFactor quad19c) :=
  (reductionEquiv (p := 19) hgen hmin (by decide)).symm.trans crt19

theorem irreducible_lin11 : Irreducible lin11 := by
  apply irreducible_of_degree_eq_one
  unfold lin11
  compute_degree!

theorem irreducible_lin19 : Irreducible lin19 := by
  apply irreducible_of_degree_eq_one
  unfold lin19
  compute_degree!

theorem irreducible_quad11 : Irreducible quad11 := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · have hd : quad11.natDegree = 2 := by unfold quad11; compute_degree!
    rw [hd]; decide
  · have h : ∀ t : ZMod 11, t^2 + 3*t + 9 ≠ 0 := by decide
    intro t; simpa [quad11, Polynomial.IsRoot] using h t

theorem irreducible_quad19a : Irreducible quad19a := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · have hd : quad19a.natDegree = 2 := by unfold quad19a; compute_degree!
    rw [hd]; decide
  · have h : ∀ t : ZMod 19, t^2 + 2*t + 2 ≠ 0 := by decide
    intro t; simpa [quad19a, Polynomial.IsRoot] using h t

theorem irreducible_quad19b : Irreducible quad19b := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · have hd : quad19b.natDegree = 2 := by unfold quad19b; compute_degree!
    rw [hd]; decide
  · have h : ∀ t : ZMod 19, t^2 + 4*t + 5 ≠ 0 := by decide
    intro t; simpa [quad19b, Polynomial.IsRoot] using h t

theorem irreducible_quad19c : Irreducible quad19c := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · have hd : quad19c.natDegree = 2 := by unfold quad19c; compute_degree!
    rw [hd]; decide
  · have h : ∀ t : ZMod 19, t^2 - 3*t + 5 ≠ 0 := by decide
    intro t; simpa [quad19c, Polynomial.IsRoot] using h t

private theorem monic_degree_two_form {k : Type*} [Field k] {g : k[X]}
    (hm : g.Monic) (hn : g.natDegree = 2) :
    g = X^2 + C (g.coeff 1)*X + C (g.coeff 0) := by
  have hlead := hm.coeff_natDegree
  rw [hn] at hlead
  calc
    g = ∑ i ∈ Finset.range 3, C (g.coeff i)*X^i := by
      simpa only [hn] using g.as_sum_range_C_mul_X_pow
    _ = _ := by simp [Finset.sum_range_succ, hlead]; ring

private theorem quart11_not_product :
    ∀ a b d : ZMod 11, ¬ (∀ t : ZMod 11,
      (t^2+a*t+b)*(t^2+(3-a)*t+d) = t^4 + 3*t^3 + 3*t^2 + 6*t + 7) := by decide

theorem irreducible_quart11 : Irreducible quart11 := by
  have hm : quart11.Monic := by unfold quart11; monicity!
  have hn : quart11.natDegree = 4 := by unfold quart11; compute_degree!
  refine hm.irreducible_iff_natDegree'.mpr ⟨?_, ?_⟩
  · intro h; simp [h] at hn
  · intro f g hf hg hfg hgd
    rw [hn, Finset.mem_Ioc] at hgd
    have hsum : f.natDegree + g.natDegree = 4 := by rw [← hf.natDegree_mul hg, hfg, hn]
    obtain h1 | h2 : g.natDegree = 1 ∨ g.natDegree = 2 := by omega
    · have hroot : ∀ t : ZMod 11, t^4 + 3*t^3 + 3*t^2 + 6*t + 7 ≠ 0 := by decide
      have he := congrArg (eval (-g.coeff 0)) hfg
      conv_lhs at he => rw [hg.eq_X_add_C h1]
      apply hroot (-g.coeff 0)
      simpa [quart11] using he.symm
    · have hf2 : f.natDegree = 2 := by omega
      have hnext := hf.nextCoeff_mul hg
      rw [hfg] at hnext
      have ht : quart11.coeff 3 = 3 := by
        norm_num [quart11, coeff_X_pow, coeff_X]
      have hsum' : (3 : ZMod 11) = f.coeff 1 + g.coeff 1 := by
        simpa [Polynomial.nextCoeff, hn, hf2, h2, ht] using hnext
      have hc : 3 - f.coeff 1 = g.coeff 1 := by rw [hsum']; ring
      apply quart11_not_product (f.coeff 1) (f.coeff 0) (g.coeff 0)
      intro t
      have he := congrArg (eval t) hfg
      conv_lhs at he => rw [monic_degree_two_form hf hf2, monic_degree_two_form hg h2]
      simpa [quart11, hc] using he

theorem ranks11 :
    Module.finrank (ZMod 11) (ResidueFactor lin11) = 1 ∧
    Module.finrank (ZMod 11) (ResidueFactor quad11) = 2 ∧
    Module.finrank (ZMod 11) (ResidueFactor quart11) = 4 := by
  refine ⟨(finrank_quotient_span_eq_natDegree (f := lin11)).trans ?_,
    (finrank_quotient_span_eq_natDegree (f := quad11)).trans ?_,
    (finrank_quotient_span_eq_natDegree (f := quart11)).trans ?_⟩
  · unfold lin11; compute_degree!
  · unfold quad11; compute_degree!
  · unfold quart11; compute_degree!

def lin11Equiv : ResidueFactor lin11 ≃ₐ[ZMod 11] ZMod 11 :=
  (Ideal.quotientEquivAlgOfEq (ZMod 11) (by
    have h : C (3 : ZMod 11) = (3 : (ZMod 11)[X]) := map_natCast C 3
    simp [lin11, h])).trans
    (Polynomial.quotientSpanXSubCAlgEquiv (-3 : ZMod 11))

def lin19Equiv : ResidueFactor lin19 ≃ₐ[ZMod 19] ZMod 19 :=
  (Ideal.quotientEquivAlgOfEq (ZMod 19) (by
    have h : C (5 : ZMod 19) = (5 : (ZMod 19)[X]) := map_natCast C 5
    simp [lin19, h])).trans
    (Polynomial.quotientSpanXSubCAlgEquiv (5 : ZMod 19))

abbrev quad11Field : Field (ResidueFactor quad11) :=
  letI : Fact (Irreducible quad11) := ⟨irreducible_quad11⟩
  inferInstanceAs (Field (AdjoinRoot quad11))

abbrev quart11Field : Field (ResidueFactor quart11) :=
  letI : Fact (Irreducible quart11) := ⟨irreducible_quart11⟩
  inferInstanceAs (Field (AdjoinRoot quart11))

def orderedResidues11
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    (𝓞 K ⧸ span {(11 : 𝓞 K)}) ≃+*
      (ZMod 11 × ResidueFactor quad11 × ResidueFactor quart11) :=
  (residues11 hgen hmin).trans (RingEquiv.prodCongr lin11Equiv.toRingEquiv (RingEquiv.refl _))

def residueMap11
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    𝓞 K →+* (ZMod 11 × ResidueFactor quad11 × ResidueFactor quart11) :=
  (orderedResidues11 hgen hmin).toRingHom.comp (Ideal.Quotient.mk _)

theorem residueMap11_surjective
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) : Function.Surjective (residueMap11 hgen hmin) :=
  (orderedResidues11 hgen hmin).surjective.comp Ideal.Quotient.mk_surjective

abbrev Q19 := QuadraticAlgebra (ZMod 19) 3 0

private def quadEquiv {f : (ZMod 19)[X]} (hirr : Irreducible f) (x : Q19)
    (hx : f.eval₂ (algebraMap (ZMod 19) Q19) x = 0) (hx' : x.im ≠ 0) :
    ResidueFactor f ≃+* Q19 := by
  letI : Fact (Irreducible f) := ⟨hirr⟩
  let e : AdjoinRoot f →+* Q19 := AdjoinRoot.lift (algebraMap _ _) x hx
  refine RingEquiv.ofBijective e ⟨e.injective, ?_⟩
  intro z
  let v := z.im / x.im
  refine ⟨AdjoinRoot.mk f (C (z.re - v*x.re) + C v * X), ?_⟩
  change AdjoinRoot.lift _ x hx (AdjoinRoot.mk f _) = z
  rw [AdjoinRoot.lift_mk]
  simp only [eval₂_add, eval₂_mul, eval₂_C, eval₂_X]
  ext <;> simp [v]
  field_simp [hx']

private theorem rootA19 : quad19b.eval₂ (algebraMap (ZMod 19) Q19) ⟨17,14⟩ = 0 := by
  simp [quad19b]
  decide

private theorem rootB19 : quad19a.eval₂ (algebraMap (ZMod 19) Q19) ⟨18,5⟩ = 0 := by
  simp [quad19a]
  decide

private theorem rootC19 : quad19c.eval₂ (algebraMap (ZMod 19) Q19) ⟨11,11⟩ = 0 := by
  simp [quad19c]
  decide

def quad19AEquiv : ResidueFactor quad19b ≃+* Q19 :=
  quadEquiv irreducible_quad19b ⟨17,14⟩ rootA19 (by decide)

def quad19BEquiv : ResidueFactor quad19a ≃+* Q19 :=
  quadEquiv irreducible_quad19a ⟨18,5⟩ rootB19 (by decide)

def quad19CEquiv : ResidueFactor quad19c ≃+* Q19 :=
  quadEquiv irreducible_quad19c ⟨11,11⟩ rootC19 (by decide)

private def swapFirstTwo {R S T : Type*} [CommRing R] [CommRing S] [CommRing T] :
    (R × S × T) ≃+* (S × R × T) where
  toFun x := (x.2.1, x.1, x.2.2)
  invFun x := (x.2.1, x.1, x.2.2)
  left_inv _ := rfl
  right_inv _ := rfl
  map_mul' _ _ := rfl
  map_add' _ _ := rfl

def tableFactors19 : (ResidueFactor lin19 × ResidueFactor quad19a ×
    ResidueFactor quad19b × ResidueFactor quad19c) ≃+* (ZMod 19 × Q19 × Q19 × Q19) :=
  RingEquiv.prodCongr lin19Equiv.toRingEquiv <|
    swapFirstTwo.trans (RingEquiv.prodCongr quad19AEquiv
      (RingEquiv.prodCongr quad19BEquiv quad19CEquiv))

/-- Table 2 order: the linear factor, then the quadratics from rows 1, 3 and 4. -/
def orderedResidues19
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    (𝓞 K ⧸ span {(19 : 𝓞 K)}) ≃+* (ZMod 19 × Q19 × Q19 × Q19) :=
  (residues19 hgen hmin).trans tableFactors19

def residueMap19
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) : 𝓞 K →+* (ZMod 19 × Q19 × Q19 × Q19) :=
  (orderedResidues19 hgen hmin).toRingHom.comp (Ideal.Quotient.mk _)

theorem residueMap19_surjective
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) : Function.Surjective (residueMap19 hgen hmin) :=
  (orderedResidues19 hgen hmin).surjective.comp Ideal.Quotient.mk_surjective

theorem row_orientations19 :
    -(4 : Q19)*(⟨17,14⟩ : Q19) - 8 = QuadraticAlgebra.omega ∧
    (4 : Q19)*(⟨18,5⟩ : Q19) + 4 = QuadraticAlgebra.omega ∧
    (7 : Q19)*(⟨11,11⟩ : Q19) - 1 = QuadraticAlgebra.omega := by decide

end BealLab.Jaswal357

end

end ExceptionalOrderChapter

section OrderOrientationsChapter

noncomputable section
open NumberField Polynomial Ideal
namespace BealLab.Jaswal357

local instance : Fact (Nat.Prime 11) := ⟨by decide⟩
local instance : Fact (Nat.Prime 19) := ⟨by decide⟩

variable {K : Type*} [Field K] [NumberField K] {θ : 𝓞 K}

private theorem reduction_symm_theta
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) {p : ℕ} [Fact p.Prime] (hp : ¬ p ∣ 5487136305) :
    (reductionEquiv hgen hmin hp).symm (Ideal.Quotient.mk _ θ) =
      Ideal.Quotient.mk _ (X : (ZMod p)[X]) := by
  apply (reductionEquiv hgen hmin hp).injective
  rw [RingEquiv.apply_symm_apply]
  exact (by simpa only [Polynomial.map_X, Polynomial.aeval_X] using
    (reductionEquiv_mk hgen hmin hp (X : ℤ[X])).symm)

private theorem linear_image11 :
    lin11Equiv (Ideal.Quotient.mk _ (X : (ZMod 11)[X])) = -3 := by
  simp only [lin11Equiv, AlgEquiv.trans_apply, Ideal.quotientEquivAlgOfEq_mk,
    Polynomial.quotientSpanXSubCAlgEquiv_mk, Polynomial.eval_X]

private theorem linear_image19 :
    lin19Equiv (Ideal.Quotient.mk _ (X : (ZMod 19)[X])) = 5 := by
  simp only [lin19Equiv, AlgEquiv.trans_apply, Ideal.quotientEquivAlgOfEq_mk,
    Polynomial.quotientSpanXSubCAlgEquiv_mk, Polynomial.eval_X]

private theorem quadratic_image_A :
    quad19AEquiv (Ideal.Quotient.mk _ (X : (ZMod 19)[X])) = (⟨17,14⟩ : Q19) := by
  apply AdjoinRoot.lift_root (f := quad19b)
  simp [quad19b]
  decide

private theorem quadratic_image_B :
    quad19BEquiv (Ideal.Quotient.mk _ (X : (ZMod 19)[X])) = (⟨18,5⟩ : Q19) := by
  apply AdjoinRoot.lift_root (f := quad19a)
  simp [quad19a]
  decide

private theorem quadratic_image_C :
    quad19CEquiv (Ideal.Quotient.mk _ (X : (ZMod 19)[X])) = (⟨11,11⟩ : Q19) := by
  apply AdjoinRoot.lift_root (f := quad19c)
  simp [quad19c]
  decide

private theorem table_images19 :
    tableFactors19 (Ideal.Quotient.mk _ X, Ideal.Quotient.mk _ X,
      Ideal.Quotient.mk _ X, Ideal.Quotient.mk _ X) =
    (5, ⟨17,14⟩, ⟨18,5⟩, ⟨11,11⟩) := by
  exact Prod.ext linear_image19 (Prod.ext quadratic_image_A
    (Prod.ext quadratic_image_B quadratic_image_C))

theorem residueMap11_theta
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    residueMap11 hgen hmin θ = (-3, AdjoinRoot.root quad11, AdjoinRoot.root quart11) := by
  let e := RingEquiv.prodCongr lin11Equiv.toRingEquiv
    (RingEquiv.refl (ResidueFactor quad11 × ResidueFactor quart11))
  change e (crt11 ((reductionEquiv (p := 11) hgen hmin (by decide)).symm
    (Ideal.Quotient.mk _ θ))) = _
  rw [reduction_symm_theta, crt11_mk]
  exact Prod.ext linear_image11 rfl

theorem residueMap19_theta
    (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 K) K θ} = ⊤)
    (hmin : minpoly ℤ θ = septic) :
    residueMap19 hgen hmin θ = (5, ⟨17,14⟩, ⟨18,5⟩, ⟨11,11⟩) := by
  change tableFactors19 (crt19 ((reductionEquiv (p := 19) hgen hmin (by decide)).symm
    (Ideal.Quotient.mk _ θ))) = _
  rw [reduction_symm_theta, crt19_mk]
  exact table_images19

end BealLab.Jaswal357

end

end OrderOrientationsChapter

section FixedSepticChapter

/-!
# A primitive integral presentation of Jaswal's fixed field

At 5 the two distinct roots of the reduced polynomial have multiplicities 5
and 2. At 7 their multiplicities are 4 and 3. The four integer evaluations
at lifts of these roots are divisible by their prime exactly once.
-/

noncomputable section
open Polynomial NumberField
namespace BealLab.Jaswal357

local instance : Fact (Nat.Prime 5) := ⟨by decide⟩
local instance : Fact (Nat.Prime 7) := ⟨by decide⟩

private theorem degree_alternatives {k : Type*} [Field k] {F G : k[X]}
    (hF : F.Monic) (hG : G.Monic) (dF : 0 < F.natDegree) (dG : 0 < G.natDegree)
    {a b : k} {m n : ℕ} (h : F * G = (X-C a)^m * (X-C b)^n)
    (ha : F.eval a ≠ 0 ∨ G.eval a ≠ 0) (hb : F.eval b ≠ 0 ∨ G.eval b ≠ 0) :
    F.natDegree = m ∨ F.natDegree = n := by
  have cp {P : k[X]} {x : k} (e : P.eval x ≠ 0) (l : ℕ) : IsCoprime P ((X-C x)^l) :=
    (irreducible_X_sub_C x).coprime_pow_of_not_dvd l (fun hd => e (dvd_iff_isRoot.mp hd))
  have da : (X-C a)^m ∣ F*G := by rw [h]; exact dvd_mul_right _ _
  have db : (X-C b)^n ∣ F*G := by rw [h]; exact dvd_mul_left _ _
  have nd (x : k) (l : ℕ) : ((X - C x)^l).natDegree = l := by simp
  have total : F.natDegree + G.natDegree = m + n := by
    rw [← hF.natDegree_mul hG, h, ((monic_X_sub_C a).pow m).natDegree_mul
      ((monic_X_sub_C b).pow n), nd, nd]
  obtain hfa | hga := ha <;> obtain hfb | hgb := hb
  · have c := (cp hfa m).mul_right (cp hfb n)
    rw [← h] at c
    exact False.elim (not_isUnit_of_natDegree_pos F dF (c.isUnit_of_dvd (dvd_mul_right _ _)))
  · have ng := natDegree_le_of_dvd ((cp hfa m).symm.dvd_of_dvd_mul_left da) hG.ne_zero
    have nf := natDegree_le_of_dvd ((cp hgb n).symm.dvd_of_dvd_mul_right db) hF.ne_zero
    rw [nd] at ng nf
    omega
  · have nf := natDegree_le_of_dvd ((cp hga m).symm.dvd_of_dvd_mul_right da) hF.ne_zero
    have ng := natDegree_le_of_dvd ((cp hfb n).symm.dvd_of_dvd_mul_left db) hG.ne_zero
    rw [nd] at ng nf
    omega
  · have c := (cp hga m).mul_right (cp hgb n)
    rw [← h] at c
    exact False.elim (not_isUnit_of_natDegree_pos G dG (c.isUnit_of_dvd (dvd_mul_left _ _)))

private theorem valuations_disjoint {f g : ℤ[X]} (hfg : f*g = septic) (p : ℕ) (t : ℤ)
    (hv : ¬ (p : ℤ)^2 ∣ septic.eval t) :
    (f.map (Int.castRingHom (ZMod p))).eval (t : ZMod p) ≠ 0 ∨
      (g.map (Int.castRingHom (ZMod p))).eval (t : ZMod p) ≠ 0 := by
  by_contra!
  obtain ⟨ha,hb⟩ := this
  have ev (q : ℤ[X]) :
      (q.map (Int.castRingHom (ZMod p))).eval (t : ZMod p) = ((q.eval t : ℤ) : ZMod p) :=
    Polynomial.eval_map_apply (Int.castRingHom (ZMod p)) t
  rw [ev, ZMod.intCast_zmod_eq_zero_iff_dvd] at ha hb
  exact hv (by rw [← hfg, eval_mul, pow_two]; exact mul_dvd_mul ha hb)

private theorem degree_at {f g : ℤ[X]} (hfg : f*g = septic)
    (hf : f.Monic) (hg : g.Monic) (df : 0 < f.natDegree) (dg : 0 < g.natDegree)
    (p : ℕ) [Fact p.Prime] (s t : ℤ) (m n : ℕ)
    (hv₁ : ¬ (p : ℤ)^2 ∣ septic.eval s) (hv₂ : ¬ (p : ℤ)^2 ∣ septic.eval t)
    (hh : septic.map (Int.castRingHom (ZMod p)) =
      (X - C (s : ZMod p))^m * (X - C (t : ZMod p))^n) :
    f.natDegree = m ∨ f.natDegree = n := by
  let φ := Int.castRingHom (ZMod p)
  have hd := degree_alternatives (hf.map φ) (hg.map φ)
    (by simpa only [hf.natDegree_map] using df) (by simpa only [hg.natDegree_map] using dg)
    (by rw [← Polynomial.map_mul, hfg]; exact hh)
    (valuations_disjoint hfg p s hv₁) (valuations_disjoint hfg p t hv₂)
  simpa only [hf.natDegree_map] using hd

theorem septic_monic : septic.Monic := by unfold septic; monicity!

theorem septic_irreducible : Irreducible septic := by
  have d : septic.natDegree = 7 := by unfold septic; compute_degree!
  refine septic_monic.irreducible_iff_natDegree.mpr ⟨?_, ?_⟩
  · intro h; simp [h] at d
  · intro f g hf hg hfg
    by_contra!
    obtain ⟨df,dg⟩ := this
    have h5 := degree_at hfg hf hg (Nat.pos_of_ne_zero df) (Nat.pos_of_ne_zero dg)
      5 0 1 5 2 (by norm_num [septic]) (by norm_num [septic]) (by
        have hz : (5 : (ZMod 5)[X]) = 0 := CharP.cast_eq_zero _ 5
        simp [septic]
        linear_combination (X^5 + 10*X^4 + 7*X^3 + 7*X + 7) * hz)
    have h7 := degree_at hfg hf hg (Nat.pos_of_ne_zero df) (Nat.pos_of_ne_zero dg)
      7 0 3 4 3 (by norm_num [septic]) (by norm_num [septic]) (by
        have hz : (7 : (ZMod 7)[X]) = 0 := CharP.cast_eq_zero _ 7
        have hc : C (3 : ZMod 7) = (3 : (ZMod 7)[X]) := map_natCast C 3
        simp [septic, hc]
        linear_combination (X^6 - 3*X^5 + 11*X^4 + 5*X^3 + 5*X + 5) * hz)
    omega

abbrev septicQ : ℚ[X] := septic.map (algebraMap ℤ ℚ)

theorem septicQ_irreducible : Irreducible septicQ :=
  (septic_monic.irreducible_iff_irreducible_map_fraction_map (K := ℚ)).mp septic_irreducible

instance : Fact (Irreducible septicQ) := ⟨septicQ_irreducible⟩

abbrev FixedField := AdjoinRoot septicQ

private theorem septic_root_zero : aeval (AdjoinRoot.root septicQ) septic = 0 := by
  exact (AdjoinRoot.aeval_eq_of_algebra septicQ septic).trans AdjoinRoot.mk_self

def fixedTheta : 𝓞 FixedField := ⟨AdjoinRoot.root septicQ, septic, septic_monic, septic_root_zero⟩

theorem fixedTheta_primitive :
    Algebra.adjoin ℚ {algebraMap (𝓞 FixedField) FixedField fixedTheta} = ⊤ :=
  (AdjoinRoot.powerBasis septicQ_irreducible.ne_zero).adjoin_gen_eq_top

theorem fixedTheta_minpoly : minpoly ℤ fixedTheta = septic := by
  have he : aeval fixedTheta septic = 0 := by
    apply RingOfIntegers.coe_injective
    rw [map_zero, ← aeval_algebraMap_apply]
    exact septic_root_zero
  have hd := minpoly.isIntegrallyClosed_dvd fixedTheta.isIntegral he
  exact eq_of_monic_of_associated (minpoly.monic fixedTheta.isIntegral) septic_monic
    (associated_of_dvd_dvd hd ((minpoly.irreducible fixedTheta.isIntegral).dvd_symm
      septic_irreducible hd))

theorem fixedField_coordinates (β : 𝓞 FixedField) :
    ∃! B : ℤ[X], B.natDegree < 7 ∧ aeval fixedTheta B = 5487136305 * β :=
  unique_integral_coordinates_cleared fixedTheta_primitive fixedTheta_minpoly β

theorem fixedField_residue_maps_surjective :
    Function.Surjective (residueMap11 fixedTheta_primitive fixedTheta_minpoly) ∧
      Function.Surjective (residueMap19 fixedTheta_primitive fixedTheta_minpoly) :=
  ⟨residueMap11_surjective fixedTheta_primitive fixedTheta_minpoly,
   residueMap19_surjective fixedTheta_primitive fixedTheta_minpoly⟩

end BealLab.Jaswal357

end

end FixedSepticChapter

section PatternCharactersChapter

/-! Unique logarithms and the zero-coordinate conventions in the printed residue patterns. -/

set_option maxRecDepth 20000
set_option maxHeartbeats 0

namespace BealLab.Jaswal.Local11

/-- The two square roots, their shifts a₊, and the three bases in Table 2. -/
theorem table_coordinates : (3 : K)^2 = -35 ∧ (-3 : K)^2 = -35 ∧
    (2 : K)*19 = 35+3 ∧ (2 : K)*16 = 35-3 ∧ (4 : K)^2 = 5 ∧ (4 : K)^4 = 3 := by decide

/-- The three bases and their powers distinguish the five digits in Table 2. -/
theorem character_spec : ∀ (base n : K) (i : Fin 5), (base = 4 ∨ base = 5 ∨ base = 3) →
    (character base n = i.val ↔ base^i.val = n^2) ∧
    (character base n < 5 ↔ n ≠ 0) := by decide


/-- In the order of the six primes in Table 2, the base and the norm of the residue of V. -/
def rows (z l b c : K) (q : Quartic) : List (K × K) :=
  let minus := 16*z
  let plus := 19*z
  [(4,l-minus), (4,l-plus), (5,quadraticEval b c plus), (5,quadraticEval b c minus),
   (3,q.eval minus), (3,q.eval plus)]

def unitLog (entry : K × K) (i : Fin 5) : Prop :=
  entry.2 ≠ 0 → entry.1^i.val = entry.2^2

private theorem logs_equal {rs : List (K × K)} {logs : List (Fin 5)}
    (h : List.Forall₂ unitLog rs logs)
    (hb : ∀ r ∈ rs, r.1 = 4 ∨ r.1 = 5 ∨ r.1 = 3)
    (hs : ∀ r ∈ rs, character r.1 r.2 < 5) :
    logs.map Fin.val = rs.map fun r => character r.1 r.2 := by
  induction h with
  | nil => rfl
  | @cons r i rs logs hr _ ih =>
    have spec := character_spec r.1 r.2 i (hb r (by simp))
    have hnz := spec.2.mp (hs r (by simp))
    exact congrArg₂ List.cons (spec.1.mpr (hr hnz)).symm
      (ih (fun r hr => hb r (List.mem_cons_of_mem _ hr))
          (fun r hr => hs r (List.mem_cons_of_mem _ hr)))

private theorem printed_digits : printed.all (fun p => p.all (fun i => decide (i < 5))) = true := by decide

/-- The coefficient certificate gives the paper's ordinary logarithms at all six primes. -/
theorem cover_unit_logs_of_mem (z l b c : K) (q : Quartic) (h : pattern z l b c q ∈ printed)
    (logs : List (Fin 5)) (hlogs : List.Forall₂ unitLog (rows z l b c q) logs) :
    logs.map Fin.val ∈ printed := by
  suffices heq : logs.map Fin.val = pattern z l b c q by simpa only [heq] using h
  apply logs_equal hlogs
  · intro r hr
    simp only [rows, List.mem_cons, List.not_mem_nil, or_false] at hr
    rcases hr with (rfl|rfl|rfl|rfl|rfl|rfl) <;> dsimp only <;> decide
  · have hs := List.all_eq_true.mp printed_digits _ h
    intro r hr
    exact of_decide_eq_true (List.all_eq_true.mp hs (character r.1 r.2)
      (List.mem_map.mpr ⟨r, hr, rfl⟩ : _ ∈ (rows z l b c q).map fun s => character s.1 s.2))

theorem cover_unit_logs (z l b c : K) (h : testInput z l b c = true)
    (logs : List (Fin 5)) (hlogs : List.Forall₂ unitLog (rows z l b c (quarticQuotient z l b c)) logs) :
    logs.map Fin.val ∈ printed :=
  cover_unit_logs_of_mem _ _ _ _ _ (finite_cover _ _ _ _ h) _ hlogs

end BealLab.Jaswal.Local11

namespace BealLab.Jaswal.Local19

local instance : Fact (Nat.Prime 19) := ⟨by decide⟩

def s : Q := ⟨0,1⟩
def wA : Q := ⟨17,14⟩
def wB : Q := ⟨18,5⟩
def wC : Q := ⟨11,11⟩

/-- Images of the three quadratic generators satisfy both defining ideals of each split pair. -/
theorem table_coordinates :
    s^2 = -35 ∧ 2*aPlus = 35+s ∧
    wA^2 + 4*wA + 5 = 0 ∧ s + 4*wA + 8 = 0 ∧
    (conjugate wA)^2 + 4*conjugate wA + 5 = 0 ∧ s - 4*conjugate wA - 8 = 0 ∧
    wB^2 + 2*wB + 2 = 0 ∧ s - 4*wB - 4 = 0 ∧
    (conjugate wB)^2 + 2*conjugate wB + 2 = 0 ∧ s + 4*conjugate wB + 4 = 0 ∧
    wC^2 - 3*wC + 5 = 0 ∧ s - 7*wC + 1 = 0 ∧
    (conjugate wC)^2 - 3*conjugate wC + 5 = 0 ∧ s + 7*conjugate wC - 1 = 0 := by decide

theorem conjugate_eq_frobenius (v : Q) : conjugate v = v^19 := by
  have hlo : ∀ x y : K, conjugate ⟨x,y⟩ = (⟨x,y⟩ : Q)^19 := by decide
  exact hlo v.re v.im

def conjugateHom : Q →+* Q where
  toFun := conjugate
  map_one' := by decide
  map_zero' := by decide
  map_add' u v := by
    ext <;> simp [conjugate]
    ring
  map_mul' u v := by
    ext <;> simp [conjugate]
    ring

/-- Each residue of an element represented by a polynomial in ϖ transforms with its generator. -/
theorem conjugate_eval (p : Polynomial K) (v : Q) :
    conjugate (p.eval₂ scalar v) = p.eval₂ scalar (conjugate v) := by
  have hf : conjugateHom.comp scalar = scalar := by
    apply RingHom.ext
    intro k
    change conjugate (scalar k) = scalar k
    ext <;> simp [conjugate]
  change conjugateHom (p.eval₂ scalar v) = p.eval₂ scalar (conjugateHom v)
  rw [Polynomial.hom_eval₂, hf]

def tableBases : List Q := [⟨7,-4⟩, ⟨2,-1⟩, ⟨7,4⟩, ⟨2,1⟩]

private def fifthRoots : List Q := 1 :: tableBases

private theorem all_characters :
    extensionResidues.all (fun v => (v == 0) || fifthRoots.contains (power72 v)) = true := by decide

private def lookup (base char : Q) : Nat :=
  ((List.range 5).find? fun i => base^i == char).getD 6

private theorem table_lookups : tableBases.all (fun base => fifthRoots.all (fun root =>
    decide (lookup base root < 5 ∧ ∀ i : Fin 5, lookup base root = i.val ↔ base^i.val = root))) = true := by decide

/-- Every nonzero residue has its unique logarithm and precisely the zero residue is marked 5. -/
theorem digit_spec (base v : Q) (hbase : base ∈ tableBases) :
    (digit base v = 5 ↔ v = 0) ∧ (digit base v < 5 ↔ v ≠ 0) ∧
    (∀ i : Fin 5, digit base v = i.val ↔ base^i.val = v^72) := by
  by_cases hv : v = 0
  · subst v
    have hb : base ≠ 0 := by
      simp only [tableBases, List.mem_cons, List.not_mem_nil, or_false] at hbase
      rcases hbase with (rfl|rfl|rfl|rfl) <;> decide
    refine ⟨by simp [digit], by simp [digit], ?_⟩
    intro i
    have hne : 5 ≠ i.val := (Nat.ne_of_lt i.isLt).symm
    simp [digit, hne, pow_ne_zero _ hb]
  · have hm : power72 v ∈ fifthRoots := by
      simpa [hv] using List.all_eq_true.mp all_characters v (mem_extensionResidues v)
    have ht := of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp table_lookups base hbase) _ hm)
    have hd : digit base v = lookup base (power72 v) := by simp [digit, lookup, hv]
    rw [hd]
    refine ⟨by simp [hv, Nat.ne_of_lt ht.1], by simp [hv, ht.1], ?_⟩
    intro i
    simpa only [power72_eq] using ht.2 i


/-- In the order of the seven primes in Table 2, the base and the residue of V. -/
def rows (z l : K) (a b c : Q) : List (Q × Q) :=
  let d := scalar z * aPlus
  [(⟨7,-4⟩, a-d), (⟨2,-1⟩, conjugate a-d), (⟨7,4⟩, b-d),
   (⟨2,1⟩, c-d), (⟨7,4⟩, scalar l-d), (⟨7,4⟩, conjugate c-d), (⟨7,4⟩, conjugate b-d)]

def unitLog (entry : Q × Q) (i : Fin 5) : Prop :=
  entry.2 ≠ 0 → entry.1^i.val = entry.2^72

def compatibleDigit (p : Nat) (i : Fin 5) : Prop := p = 5 ∨ p = i.val

private theorem logs_match {rs : List (Q × Q)} {logs : List (Fin 5)}
    (h : List.Forall₂ unitLog rs logs) (hb : ∀ r ∈ rs, r.1 ∈ tableBases) :
    List.Forall₂ compatibleDigit (rs.map fun r => digit r.1 r.2) logs := by
  induction h with
  | nil => exact .nil
  | @cons r i rs logs hr _ ih =>
    apply List.Forall₂.cons
    · have hspec := digit_spec r.1 r.2 (hb r (by simp))
      by_cases hzero : r.2 = 0
      · exact Or.inl (hspec.1.mpr hzero)
      · exact Or.inr ((hspec.2.2 i).mpr (hr hzero))
    · exact ih (fun r hr => hb r (List.mem_cons_of_mem _ hr))

/-- Any choices of local logarithms on the zero residues obey (3.23). -/
theorem cover_unit_logs (z l : K) (a b c : Q) (hnz : z ≠ 0 ∨ l ≠ 0)
    (hprod : ∀ t, productAt l a b c t = septic z t - septic z (scalar l))
    (logs : List (Fin 5)) (hlogs : List.Forall₂ unitLog (rows z l a b c) logs) :
    ∃ p ∈ printed, List.Forall₂ compatibleDigit p logs := by
  refine ⟨_, cover_of_product z l a b c hnz hprod, logs_match hlogs ?_⟩
  intro r hr
  simp only [rows, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with (rfl|rfl|rfl|rfl|rfl|rfl|rfl) <;> dsimp only <;> decide

end BealLab.Jaswal.Local19

end PatternCharactersChapter

section SepticProduct19Chapter

open Polynomial NumberField Module
open BealLab.Jaswal BealLab.Jaswal.Local19

namespace BealLab.Jaswal357

local instance : Fact (Nat.Prime 19) := ⟨by decide⟩

abbrev Product19 := K × Q × Q × Q

/-- The nonconstant part of the multiplication polynomial at 19. -/
noncomputable def polynomial19 (z n : K) : Polynomial K :=
  X^5 * (X^2 - C (35*z)*X + C (315*z^2)) - C n

theorem aeval_polynomial19 (t : Q) (z n : K) :
    aeval t (polynomial19 z n) = Local19.septic z t - scalar n := by
  simp [polynomial19, Local19.septic, scalar]
  ring

theorem aeval_product19 (l : K) (a b c t : Q) :
    aeval t (Algebra.lmul K Product19 (l,a,b,c)).charpoly = productAt l a b c t := by
  have hlin : (Algebra.lmul K K l).charpoly = X - C l := by
    simpa using scalar_spectrum (E := K) l
  rw [spectrum_prod, spectrum_prod, spectrum_prod, hlin]
  simp only [map_mul, map_sub, aeval_X, aeval_C, quadratic_spectrum_aeval]
  simp [productAt, quadraticFactor, conjugate, mul_assoc]

/-- Every reduced integral element with the source multiplication polynomial
has the full product used in the two-prime test, with no bound on valuations. -/
theorem evaluation19_of_spectrum (z n l : K) (a b c : Q)
    (h : (Algebra.lmul K Product19 (l,a,b,c)).charpoly = polynomial19 z n) :
    ∀ t : Q, productAt l a b c t = Local19.septic z t - Local19.septic z (scalar l) := by
  have hp (t : Q) : productAt l a b c t = Local19.septic z t - scalar n := by
    rw [← aeval_product19, h, aeval_polynomial19]
  have hr := hp (scalar l)
  have he : Local19.septic z (scalar l) = scalar n := by
    apply sub_eq_zero.mp
    simpa only [productAt, sub_self, zero_mul] using hr.symm
  intro t
  rw [he, hp]

/-- The original variables cannot both vanish modulo 19. The scalar field component
therefore cannot vanish with z, by the constant coefficient. -/
theorem primitive_scalar19 (z x l : K) (a b c : Q) (hprim : z ≠ 0 ∨ x ≠ 0)
    (h : (Algebra.lmul K Product19 (l,a,b,c)).charpoly = polynomial19 z (15^6*x^5)) :
    z ≠ 0 ∨ l ≠ 0 := by
  rcases hprim with hz | hx
  · exact Or.inl hz
  · right
    rintro rfl
    have hh := congrArg (aeval (0 : Q)) h
    rw [aeval_product19, aeval_polynomial19] at hh
    simp [productAt, Local19.septic, scalar, hx, show (15 : K) ≠ 0 by decide] at hh

end BealLab.Jaswal357

end SepticProduct19Chapter

section Connection11Chapter

open Polynomial Module
open scoped Polynomial

namespace BealLab.Jaswal.Local11

open BealLab.Jaswal357

noncomputable section

local instance : Fact (Nat.Prime 11) := ⟨by decide⟩

private def p₂ (b c : K) : K[X] := X^2 + C b * X + C c

private def p₄ (q : Quartic) : K[X] :=
  X^4 + C q.cubic * X^3 + C q.quadratic * X^2 + C q.linear * X + C q.constant

/-- Jaswal's (3.2) fiber polynomial, with the original integer powers. -/
def septic {R : Type*} [CommRing R] (z x : R) : R[X] :=
  X^7 + C (-35*z) * X^6 + C (315*z^2) * X^5 - C (15^6*x^5)

private theorem p₂_eval (b c t : K) : (p₂ b c).eval t = quadraticEval b c t := by
  simp [p₂, quadraticEval]
  ring

private theorem p₄_eval (q : Quartic) (t : K) : (p₄ q).eval t = q.eval t := by
  simp [p₄, Quartic.eval]
  ring

private theorem degree_two_form (p : K[X]) (hm : p.Monic) (hd : p.natDegree = 2) :
    p = p₂ (p.coeff 1) (p.coeff 0) := by
  simpa [p₂, hd, Finset.sum_range_succ, add_assoc, add_comm, add_left_comm] using hm.as_sum

private theorem degree_four_form (p : K[X]) (hm : p.Monic) (hd : p.natDegree = 4) :
    p = p₄ ⟨p.coeff 3, p.coeff 2, p.coeff 1, p.coeff 0⟩ := by
  simpa [p₄, hd, Finset.sum_range_succ, add_assoc, add_comm, add_left_comm] using hm.as_sum

private theorem quad_coefficient_one (b c : K) : (p₂ b c).coeff 1 = b := by
  simp [p₂, coeff_X_pow]

private theorem quad_coefficient_zero (b c : K) : (p₂ b c).coeff 0 = c := by
  simp [p₂, coeff_X_pow]

private theorem pure₂ {E : Type*} [Field E] [Algebra K E] [FiniteDimensional K E]
    (hd : finrank K E = 2) (u : E) (b c : K)
    (h : (Algebra.lmul K E u).charpoly = p₂ b c) (t : K)
    (hr : quadraticEval b c t = 0) : b = -2*t ∧ c = t^2 := by
  have hz : (Algebra.lmul K E u).charpoly.eval t = 0 := by
    rw [h, p₂_eval, hr]
  rw [scalar_of_spectrum_root hz, scalar_spectrum, hd] at h
  have e : (X - C t)^2 = p₂ (-2*t) (t^2) := by
    simp [p₂, C_ofNat]
    ring
  rw [e] at h
  constructor
  · simpa only [quad_coefficient_one] using (congrArg (fun p : K[X] => p.coeff 1) h).symm
  · simpa only [quad_coefficient_zero] using (congrArg (fun p : K[X] => p.coeff 0) h).symm

private theorem pure₄ {E : Type*} [Field E] [Algebra K E] [FiniteDimensional K E]
    (hd : finrank K E = 4) (u : E) (q : Quartic)
    (h : (Algebra.lmul K E u).charpoly = p₄ q) (t : K) (hr : q.eval t = 0) :
    q = ⟨-4*t, 6*t^2, -4*t^3, t^4⟩ := by
  have hz : (Algebra.lmul K E u).charpoly.eval t = 0 := by
    rw [h, p₄_eval, hr]
  rw [scalar_of_spectrum_root hz, scalar_spectrum, hd] at h
  let rhs : Quartic := ⟨-4*t, 6*t^2, -4*t^3, t^4⟩
  have e : (X - C t)^4 = p₄ rhs := by
    simp [p₄, rhs, C_ofNat]
    ring
  rw [e] at h
  have hc : q.cubic = rhs.cubic := by
    simpa [p₄, coeff_X_pow] using (congrArg (fun p : K[X] => p.coeff 3) h).symm
  have hd' : q.quadratic = rhs.quadratic := by
    simpa [p₄, coeff_X_pow] using (congrArg (fun p : K[X] => p.coeff 2) h).symm
  have he : q.linear = rhs.linear := by
    simpa [p₄, coeff_X_pow] using (congrArg (fun p : K[X] => p.coeff 1) h).symm
  have hf : q.constant = rhs.constant := by
    simpa [p₄, coeff_X_pow] using (congrArg (fun p : K[X] => p.coeff 0) h).symm
  cases q with
  | mk a b c d => exact Quartic.mk.injEq .. |>.mpr ⟨hc, hd', he, hf⟩

/-- Expand the product only after assembling the three actual field spectra. -/
private theorem polynomial_cover (z x l b c : K) (q : Quartic)
    (hnz : z ≠ 0 ∨ x ≠ 0)
    (h : (X-C l) * p₂ b c * p₄ q = septic z x)
    (hp : ∀ t, quadraticEval b c t = 0 → b = -2*t ∧ c = t^2)
    (hq : ∀ t, q.eval t = 0 → q = ⟨-4*t, 6*t^2, -4*t^3, t^4⟩) :
    pattern z l b c q ∈ printed := by
  let a := b - l
  let d := c - l*b
  let e := -l*c
  have he : (X - C l) * p₂ b c * p₄ q =
      X^7 + C (a + q.cubic)*X^6 + C (d + a*q.cubic + q.quadratic)*X^5
      + C (e + d*q.cubic + a*q.quadratic + q.linear)*X^4
      + C (e*q.cubic + d*q.quadratic + a*q.linear + q.constant)*X^3
      + C (e*q.quadratic + d*q.linear + a*q.constant)*X^2
      + C (e*q.linear + d*q.constant)*X + C (e*q.constant) := by
    simp [p₂, p₄, a, d, e]
    ring
  have hroot := congrArg (fun p : K[X] => p.eval l) h
  simp [septic] at hroot
  have hk : 15^6*x^5 = constantTerm z l := by
    unfold constantTerm
    linear_combination hroot
  have hn : z ≠ 0 ∨ l ≠ 0 := by
    rcases hnz with hz | hx
    · exact Or.inl hz
    · right
      intro hl
      have hf : (15:K)^6*x^5 = 0 := by simpa [hl, constantTerm] using hk
      have hpow : x^5 = 0 := (mul_eq_zero.mp hf).resolve_left (by decide)
      exact hx (by simpa using hpow)
  rw [he] at h
  have hc (i : ℕ) := congrArg (fun p : K[X] => p.coeff i) h
  have h6 := hc 6
  have h5 := hc 5
  have h4 := hc 4
  have h3 := hc 3
  have h2 := hc 2
  have h1 := hc 1
  have h0 := hc 0
  simp only [septic, coeff_add, coeff_sub, coeff_C_mul_X_pow, coeff_C_mul_X,
    coeff_X_pow, coeff_C] at h6 h5 h4 h3 h2 h1 h0
  rw [hk] at h0
  simp only [a, d, e] at h6 h5 h4 h3 h2 h1 h0
  norm_num only at h6 h5 h4 h3 h2 h1 h0
  exact cover_of_coefficients z l b c q hn (by simpa using h6) (by simpa using h5)
    (by simpa using h4) (by simpa using h3) (by simpa using h2)
    (by simpa using h1) (by simpa using h0) hp hq

/-- The actual fifth-residue digit in an arbitrary extension field. The sentinel 6
is outside every displayed row and covers zero and failed logarithms. -/
def residueDigit {E : Type*} [Field E] [Algebra K E] (base : K) (u : E) : Nat := by
  classical
  exact ((List.range 5).find? fun i =>
    decide ((algebraMap K E base)^i = u^((Nat.card E - 1)/5))).getD 6

private theorem residueDigit_norm {E : Type*} [Field E] [Algebra K E] [Finite E]
    (hd : Nat.card E = 11 ∨ Nat.card E = 121 ∨ Nat.card E = 14641) (base : K) (u : E) :
    residueDigit base u = character base (Algebra.norm K u) := by
  classical
  have H (i : ℕ) : decide ((algebraMap K E base)^i = u^((Nat.card E - 1)/5)) =
      (base^i == (Algebra.norm K u)^2) := by
    rw [Bool.eq_iff_iff, decide_eq_true_iff, beq_iff_eq,
      ← norm_symbol_eleven hd u, ← map_pow]
    exact (algebraMap K E).injective.eq_iff
  simp only [residueDigit, character, H]

private theorem linear_digit (t : K) : residueDigit 4 t = character 4 t := by
  rw [residueDigit_norm (Or.inl (Nat.card_zmod 11)), Algebra.norm_self]
  rfl

private theorem residueDigit_spectrum {E : Type*} [Field E] [Algebra K E]
    [FiniteDimensional K E]
    (hd : Nat.card E = 11 ∨ Nat.card E = 121 ∨ Nat.card E = 14641)
    (base t : K) (u : E) : residueDigit base (u - algebraMap K E t) =
      character base ((Algebra.lmul K E u).charpoly.eval t) := by
  letI : Finite E := Module.finite_of_finite K
  rw [residueDigit_norm hd, spectrum_eval]
  have hs : (Algebra.norm K (u - algebraMap K E t))^2 =
      (Algebra.norm K (algebraMap K E t - u))^2 := by
    rw [← map_pow, ← map_pow]
    congr 1
    ring
  simp only [character, hs]


/-- Coordinates are in Table 2 order. The base-field shifts 16 and 19 represent
(35-3)/2 and (35+3)/2, respectively. -/
def sixSymbols {E₂ E₄ : Type*} [Field E₂] [Field E₄] [Algebra K E₂] [Algebra K E₄]
    (z l : K) (u : E₂) (v : E₄) : List Nat :=
  [residueDigit 4 (l-16*z), residueDigit 4 (l-19*z),
   residueDigit 5 (u - algebraMap K E₂ (19*z)), residueDigit 5 (u - algebraMap K E₂ (16*z)),
   residueDigit 3 (v - algebraMap K E₄ (16*z)), residueDigit 3 (v - algebraMap K E₄ (19*z))]

/-- Every element of the full unramified product with the specified multiplication
characteristic polynomial gives an actual six-symbol vector in Jaswal's 11-list. -/
theorem product_spectrum_cover {E₂ E₄ : Type*} [Field E₂] [Field E₄]
    [Algebra K E₂] [Algebra K E₄] [FiniteDimensional K E₂] [FiniteDimensional K E₄]
    (d₂ : finrank K E₂ = 2) (d₄ : finrank K E₄ = 4) (z x l : K) (u : E₂) (v : E₄)
    (hnz : z ≠ 0 ∨ x ≠ 0)
    (hs : (Algebra.lmul K (K × E₂ × E₄) (l, u, v)).charpoly = septic z x) :
    sixSymbols z l u v ∈ printed := by
  let s₂ := (Algebra.lmul K E₂ u).charpoly
  let s₄ := (Algebra.lmul K E₄ v).charpoly
  let b := s₂.coeff 1
  let c := s₂.coeff 0
  let q : Quartic := ⟨s₄.coeff 3, s₄.coeff 2, s₄.coeff 1, s₄.coeff 0⟩
  have h₂ : (Algebra.lmul K E₂ u).charpoly = p₂ b c :=
    degree_two_form s₂ (LinearMap.charpoly_monic _) ((LinearMap.charpoly_natDegree _).trans d₂)
  have h₄ : (Algebra.lmul K E₄ v).charpoly = p₄ q :=
    degree_four_form s₄ (LinearMap.charpoly_monic _) ((LinearMap.charpoly_natDegree _).trans d₄)
  have h₁ : (Algebra.lmul K K l).charpoly = X - C l := by
    simpa using (scalar_spectrum (K := K) (E := K) l)
  rw [spectrum_prod, spectrum_prod, h₁, h₂, h₄, ← mul_assoc] at hs
  have hp := polynomial_cover z x l b c q hnz hs (pure₂ d₂ u b c h₂) (pure₄ d₄ v q h₄)
  have hc₂ : Nat.card E₂ = 121 := by
    rw [Module.natCard_eq_pow_finrank (K := K), Nat.card_zmod, d₂]
    decide
  have hc₄ : Nat.card E₄ = 14641 := by
    rw [Module.natCard_eq_pow_finrank (K := K), Nat.card_zmod, d₄]
    decide
  simpa only [sixSymbols, pattern, linear_digit, residueDigit_spectrum (Or.inr (Or.inl hc₂)),
    residueDigit_spectrum (Or.inr (Or.inr hc₄)), h₂, h₄, p₂_eval, p₄_eval] using hp



private theorem map_septic {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (z x : R) :
    (septic z x).map f = septic (f z) (f x) := by
  simp [septic, map_ofNat]

private theorem septic_natDegree (z x : ℤ) : (septic z x).natDegree = 7 := by
  unfold septic
  compute_degree!

/-- An equal-rank surjection from a finite free integer algebra transfers its entire
multiplication polynomial to the residue product, even at positive parameter valuations. -/
theorem integral_charpoly_cover {S E₂ E₄ : Type*} [CommRing S] [Module.Free ℤ S]
    [Module.Finite ℤ S] [Field E₂] [Field E₄] [Algebra K E₂] [Algebra K E₄]
    [FiniteDimensional K E₂] [FiniteDimensional K E₄]
    (d₂ : finrank K E₂ = 2) (d₄ : finrank K E₄ = 4) (f : S →+* K × E₂ × E₄)
    (hs : Function.Surjective f) (hd : finrank K (K × E₂ × E₄) = finrank ℤ S)
    (z x : ℤ) (β : S) (hβ : (Algebra.lmul ℤ S β).charpoly = septic z x)
    (hnz : (z : K) ≠ 0 ∨ (x : K) ≠ 0) :
    sixSymbols (z : K) (f β).1 (f β).2.1 (f β).2.2 ∈ printed := by
  have h := residue_charpoly f hs hd β
  rw [hβ, map_septic] at h
  exact product_spectrum_cover d₂ d₄ (z : K) (x : K) _ _ _ hnz h

/-- Specialization to the full ring of integers. The degree condition follows from
the monic septic and the given dimensions. No index condition on β is required. -/
theorem ring_of_integers_cover {L E₂ E₄ : Type*} [Field L] [NumberField L]
    [Field E₂] [Field E₄] [Algebra K E₂] [Algebra K E₄]
    [FiniteDimensional K E₂] [FiniteDimensional K E₄]
    (d₂ : finrank K E₂ = 2) (d₄ : finrank K E₄ = 4)
    (f : NumberField.RingOfIntegers L →+* K × E₂ × E₄) (hs : Function.Surjective f)
    (hd : finrank K (K × E₂ × E₄) = finrank ℤ (NumberField.RingOfIntegers L))
    (z x : ℤ) (β : NumberField.RingOfIntegers L) (hβ : minpoly ℤ β = septic z x)
    (hnz : (z : K) ≠ 0 ∨ (x : K) ≠ 0) :
    sixSymbols (z : K) (f β).1 (f β).2.1 (f β).2.2 ∈ printed := by
  apply integral_charpoly_cover d₂ d₄ f hs hd z x β _ hnz
  rw [integral_charpoly, hβ]
  rw [hβ, septic_natDegree, ← hd, Module.finrank_prod, Module.finrank_self,
    Module.finrank_prod, d₂, d₄]


/-- The three rows compatible with a genuine fifth-power constant. -/
def powerPrinted : List (List Nat) :=
  [[0,2,0,2,2,0], [1,1,4,3,0,2], [2,0,3,4,3,4]]

set_option maxRecDepth 20000 in
set_option maxHeartbeats 0 in
private theorem check_two_digits : ∀ (z l x : K),
    ((15^6*x^5 != constantTerm z l) ||
      printed.all (fun r => r.take 2 != [character 4 (l-16*z), character 4 (l-19*z)] ||
        powerPrinted.contains r)) = true := by decide

private theorem restrict_two_digits (z l x : K) (hk : 15^6*x^5 = constantTerm z l)
    {r : List Nat} (hr : r ∈ printed)
    (hpair : r.take 2 = [character 4 (l-16*z), character 4 (l-19*z)]) :
    r ∈ powerPrinted := by
  have he := check_two_digits z l x
  simp only [hk, bne_self_eq_false, Bool.false_or] at he
  have hc := List.all_eq_true.mp he r hr
  simpa [hpair] using hc

section Exceptional

open NumberField

variable {L : Type*} [Field L] [NumberField L] {θ : 𝓞 L}

local instance : Field (ResidueFactor quad11) := quad11Field
local instance : Field (ResidueFactor quart11) := quart11Field

/-- The six logs of the actual residue of β in the ordered factors of the fixed field. -/
def exceptionalSymbols11 (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 L) L θ} = ⊤)
    (hθ : minpoly ℤ θ = BealLab.Jaswal357.septic) (z : ℤ) (β : 𝓞 L) : List Nat :=
  let v := residueMap11 hgen hθ β
  sixSymbols (z : K) v.1 v.2.1 v.2.2

/-- The ordered reductions of every β of the prescribed source type lie in the
printed list at 11. The integral hypotheses are precisely primitive θ, the two
minimal polynomials, and the exclusion of simultaneous divisibility of z and x. -/
theorem exceptional_cover11 (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 L) L θ} = ⊤)
    (hθ : minpoly ℤ θ = BealLab.Jaswal357.septic) (x z : ℤ) (β : 𝓞 L)
    (hβ : minpoly ℤ β = sourcePolynomial x z) (hnz : (z : K) ≠ 0 ∨ (x : K) ≠ 0) :
    exceptionalSymbols11 hgen hθ z β ∈ printed := by
  letI : FiniteDimensional K (ResidueFactor quad11) :=
    Module.finite_of_finrank_eq_succ ranks11.2.1
  letI : FiniteDimensional K (ResidueFactor quart11) :=
    Module.finite_of_finrank_eq_succ ranks11.2.2
  have hr : finrank K (K × ResidueFactor quad11 × ResidueFactor quart11) =
      finrank ℤ (𝓞 L) := by
    rw [rank_from_generator θ hgen, hθ, Module.finrank_prod, Module.finrank_self,
      Module.finrank_prod, ranks11.2.1, ranks11.2.2]
    unfold BealLab.Jaswal357.septic
    symm
    compute_degree!
  apply ring_of_integers_cover ranks11.2.1 ranks11.2.2 (residueMap11 hgen hθ)
    (residueMap11_surjective hgen hθ) hr z x β _ hnz
  rw [hβ]
  simp [sourcePolynomial, septic]
  ring


/-- In the same exceptional field only three of the printed rows pass the genuine
fifth-power restriction in the constant term of the source minimal polynomial. -/
theorem exceptional_power_cover11 (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 L) L θ} = ⊤)
    (hθ : minpoly ℤ θ = BealLab.Jaswal357.septic) (x z : ℤ) (β : 𝓞 L)
    (hβ : minpoly ℤ β = sourcePolynomial x z) (hnz : (z : K) ≠ 0 ∨ (x : K) ≠ 0) :
    exceptionalSymbols11 hgen hθ z β ∈ powerPrinted := by
  let f := (RingHom.fst K (ResidueFactor quad11 × ResidueFactor quart11)).comp (residueMap11 hgen hθ)
  have he : aeval β (sourcePolynomial x z) = 0 := hβ ▸ minpoly.aeval ℤ β
  have hs := congrArg f he
  simp [sourcePolynomial, map_ofNat] at hs
  have hk : 15^6*(x : K)^5 = constantTerm (z : K) (f β) := by
    unfold constantTerm
    linear_combination -hs
  apply restrict_two_digits (z : K) (f β) (x : K) hk (exceptional_cover11 hgen hθ x z β hβ hnz)
  simp [exceptionalSymbols11, sixSymbols, linear_digit, f]


end Exceptional

end
end BealLab.Jaswal.Local11

end Connection11Chapter

section AffineObstructionChapter

open BealLab.Jaswal

namespace BealLab.Jaswal357

abbrev Digits := List Nat
abbrev Coordinate := ZMod 5

def affine11 (α γ ρ : Coordinate) : Digits :=
  ([-γ-ρ, 2+γ+ρ, 4+α+γ+ρ, 3-α-γ-ρ, 4+3*α+2*γ+2*ρ, 3+2*α+3*γ+3*ρ] :
    List Coordinate).map ZMod.val

def affine19 (α γ ρ : Coordinate) : Digits :=
  ([-γ+ρ, 3*γ+2*ρ, 3+α-ρ, 1-α+3*γ, 3-α-ρ, 3+2*α-γ, 3+α-ρ] :
    List Coordinate).map ZMod.val

/-- 5 encodes Jaswal's star. The equal-length condition is enforced by recursion. -/
def agrees : Digits → Digits → Bool
  | [], [] => true
  | d::ds, v::vs => (d == 5 || d == v) && agrees ds vs
  | _, _ => false

def admissible19 (v : Digits) := Local19.printed.any fun row => agrees row v

private theorem finite_incompatibility :
    ∀ (α γ ρ : Fin 5), (Local11.printed.contains (affine11 α γ ρ) &&
      admissible19 (affine19 α γ ρ)) = false := by decide

/-- The complete source affine maps (3.20) and (3.21) have no joint point, even when
the unit-part exponent at each zero residue is given complete freedom. -/
theorem affine_obstruction (α γ ρ : Coordinate)
    (h11 : affine11 α γ ρ ∈ Local11.printed) {p : Digits}
    (h19 : p ∈ Local19.printed) (hcomp : agrees p (affine19 α γ ρ) = true) : False := by
  have ha : admissible19 (affine19 α γ ρ) = true :=
    List.any_eq_true.mpr ⟨p,h19,hcomp⟩
  have := finite_incompatibility α γ ρ
  simp [h11, ha] at this

def complete19 (p : Digits) := p.map fun d => if d = 5 then 0 else d

def difference (p : Digits) (i j : Nat) : Coordinate := p[i]?.getD 0 - (p[j]?.getD 0 : Coordinate)

private theorem local_differences_check :
    (Local11.printed.all fun p => difference p 3 0 == 2) &&
    (Local19.printed.all fun p => difference (complete19 p) 2 4 != 2) := by decide

theorem local_differences {p q : Digits} (hp : p ∈ Local11.printed)
    (hq : q ∈ Local19.printed) :
    difference p 3 0 = 2 ∧ difference (complete19 q) 2 4 ≠ 2 := by
  obtain ⟨a,b⟩ := Bool.and_eq_true_iff.mp local_differences_check
  exact ⟨beq_iff_eq.mp (List.all_eq_true.mp a p hp), by simpa using List.all_eq_true.mp b q hq⟩

/-- With all stars resolved, four entries suffice to eliminate all 125 classes. -/
theorem four_coordinate_obstruction {α γ ρ : Coordinate} {p q : Digits}
    (hp : p ∈ Local11.printed) (hq : q ∈ Local19.printed)
    (h11 : difference p 3 0 = difference (affine11 α γ ρ) 3 0)
    (h19 : difference (complete19 q) 2 4 = difference (affine19 α γ ρ) 2 4) : False := by
  have d := local_differences hp hq
  have affine_d : ∀ (a g r : Coordinate),
      difference (affine11 a g r) 3 0 = (3-a : Coordinate) ∧
      difference (affine19 a g r) 2 4 = (2*a : Coordinate) := by decide
  obtain ⟨e,f⟩ := affine_d α γ ρ
  rw [h11,e] at d
  rw [h19,f] at d
  have impossible : ∀ a : Coordinate, (3-a : Coordinate) = 2 → (2*a : Coordinate) = 2 := by decide
  exact d.2 (impossible α d.1)

end BealLab.Jaswal357

end AffineObstructionChapter

section ExceptionalPatternsChapter

open Polynomial NumberField Module
open BealLab.Jaswal

namespace BealLab.Jaswal357

local instance : Fact (Nat.Prime 11) := ⟨by decide⟩
local instance : Fact (Nat.Prime 19) := ⟨by decide⟩

private theorem nonzero_residues (p : Nat) [Fact (Nat.Prime p)] (x z : ℤ)
    (h : IsCoprime x z) : (z : ZMod p) ≠ 0 ∨ (x : ZMod p) ≠ 0 := by
  obtain ⟨a,b,e⟩ := h
  by_contra! hzero
  have he := congrArg (Int.castRingHom (ZMod p)) e
  simp [hzero.1, hzero.2] at he

variable {F : Type*} [Field F] [NumberField F] {θ : 𝓞 F}
variable (hgen : Algebra.adjoin ℚ {algebraMap (𝓞 F) F θ} = ⊤)
variable (hθ : minpoly ℤ θ = septic)

noncomputable def exceptionalRows19 (z : ℤ) (β : 𝓞 F) :=
  let v := residueMap19 hgen hθ β
  Local19.rows (z : Local19.K) v.1 v.2.1 v.2.2.1 v.2.2.2

private theorem integral_spectrum19 (x z : ℤ) (β : 𝓞 F)
    (hβ : minpoly ℤ β = sourcePolynomial x z) :
    (Algebra.lmul Local19.K Product19 (residueMap19 hgen hθ β)).charpoly =
      polynomial19 (z : Local19.K) (15^6*(x : Local19.K)^5) := by
  have dim : finrank ℤ (𝓞 F) = 7 := by
    rw [rank_from_generator θ hgen, hθ]
    unfold septic
    compute_degree!
  have dimB : finrank Local19.K Product19 = finrank ℤ (𝓞 F) := by
    simp [Product19, Module.finrank_prod, QuadraticAlgebra.finrank_eq_two, Local19.Q, dim]
  rw [residue_minpoly (residueMap19 hgen hθ) (residueMap19_surjective hgen hθ) dimB β
    (by rw [hβ, source_degree, dim]), hβ]
  simp [sourcePolynomial, polynomial19, map_ofNat]
  exact Or.inl (by norm_num)

/-- Lemma 3.11 in the fixed field: given (2.1), (3.2) and coprimality, the actual
ordered reductions of β satisfy both local tests. At 19 the hypothesis on a log only
specifies its value when the reduction is nonzero, just as in (3.17). -/
theorem exceptional_local_patterns (x z : ℤ) (β : 𝓞 F)
    (hβ : minpoly ℤ β = sourcePolynomial x z) (hcop : IsCoprime x z)
    (digits19 : List (Fin 5))
    (h19 : List.Forall₂ Local19.unitLog (exceptionalRows19 hgen hθ z β) digits19) :
    Local11.exceptionalSymbols11 hgen hθ z β ∈ Local11.printed ∧
      ∃ p ∈ Local19.printed, List.Forall₂ Local19.compatibleDigit p digits19 := by
  refine ⟨Local11.exceptional_cover11 hgen hθ x z β hβ (nonzero_residues 11 x z hcop), ?_⟩
  let v := residueMap19 hgen hθ β
  have hs := integral_spectrum19 hgen hθ x z β hβ
  have hp := evaluation19_of_spectrum (z : Local19.K) (15^6*(x : Local19.K)^5)
    v.1 v.2.1 v.2.2.1 v.2.2.2 hs
  have hn := primitive_scalar19 (z : Local19.K) (x : Local19.K) v.1 v.2.1 v.2.2.1 v.2.2.2
    (nonzero_residues 19 x z hcop) hs
  exact Local19.cover_unit_logs _ _ _ _ _ hn hp digits19 h19

private theorem match_implies_agrees {p : Digits} {logs : List (Fin 5)}
    (h : List.Forall₂ Local19.compatibleDigit p logs) : agrees p (logs.map Fin.val) = true := by
  induction h with
  | nil => rfl
  | cons h _ ih =>
    rcases h with h | h <;> simp [agrees, h, ih]

/-- Source-qualified exceptional-field exclusion. The affine hypotheses are the
global descent (3.16), after evaluation by (3.18)–(3.21). -/
theorem exceptional_affine_exclusion (x z : ℤ) (β : 𝓞 F)
    (hβ : minpoly ℤ β = sourcePolynomial x z) (hcop : IsCoprime x z)
    (digits19 : List (Fin 5))
    (h19 : List.Forall₂ Local19.unitLog (exceptionalRows19 hgen hθ z β) digits19)
    (α γ ρ : Coordinate)
    (ha : Local11.exceptionalSymbols11 hgen hθ z β = affine11 α γ ρ)
    (hb : digits19.map Fin.val = affine19 α γ ρ) : False := by
  obtain ⟨h11,p,hp,hq⟩ := exceptional_local_patterns hgen hθ x z β hβ hcop digits19 h19
  exact affine_obstruction α γ ρ (ha ▸ h11) hp (hb ▸ match_implies_agrees hq)

/-- The actual specialization algebra from (1.3) furnishes a single β for both primes.
The character at 19 is unrestricted on zero residues and prescribed by fifth-power
reduction on units. The power condition on the fifth base already forces the smaller
three-element list at 11. -/
theorem local_patterns_of_specialization (x z : ℤ) (hz : z ≠ 0) (hcop : IsCoprime x z)
    (e : AdjoinRoot (coverPolynomial x z) ≃ₐ[ℚ] F) :
    ∃ β : 𝓞 F, (algebraMap (𝓞 F) F) β = 15*(z : F)*e (AdjoinRoot.root (coverPolynomial x z)) ∧
      minpoly ℤ β = sourcePolynomial x z ∧
      Local11.exceptionalSymbols11 hgen hθ z β ∈ Local11.powerPrinted ∧
      ∀ logs : List (Fin 5),
        List.Forall₂ Local19.unitLog (exceptionalRows19 hgen hθ z β) logs →
        ∃ row ∈ Local19.printed, List.Forall₂ Local19.compatibleDigit row logs := by
  let v := e (AdjoinRoot.root (coverPolynomial x z))
  obtain ⟨hvgen,hv⟩ := point_of_specialization x z hz e
  have hd : finrank ℤ (𝓞 F) = 7 := by
    rw [rank_from_generator θ hgen, hθ]
    unfold septic
    compute_degree!
  obtain ⟨β,hvalue,hβ⟩ := integral_generator_of_cover x z hz v hvgen hd hv
  refine ⟨β,hvalue,hβ,Local11.exceptional_power_cover11 hgen hθ x z β hβ (nonzero_residues 11 x z hcop),?_⟩
  intro logs hlogs
  exact (exceptional_local_patterns hgen hθ x z β hβ hcop logs hlogs).2


end BealLab.Jaswal357

end ExceptionalPatternsChapter

section FixedFieldPatternsChapter

open NumberField Polynomial
open BealLab.Jaswal

namespace BealLab.Jaswal357

/-- In the concrete exceptional number field, β is the specified multiple of the
image of the root of the specialization algebra.  Its reductions satisfy the
three power-compatible rows at 11 and the complete printed constraint at 19. -/
theorem fixed_field_local_patterns (x z : ℤ) (hz : z ≠ 0) (hcop : IsCoprime x z)
    (e : AdjoinRoot (coverPolynomial x z) ≃ₐ[ℚ] FixedField) :
    ∃ β : 𝓞 FixedField,
      (algebraMap (𝓞 FixedField) FixedField) β =
        15*(z : FixedField)*e (AdjoinRoot.root (coverPolynomial x z)) ∧
      minpoly ℤ β = sourcePolynomial x z ∧
      Local11.exceptionalSymbols11 fixedTheta_primitive fixedTheta_minpoly z β ∈ Local11.powerPrinted ∧
      ∀ logs : List (Fin 5),
        List.Forall₂ Local19.unitLog (exceptionalRows19 fixedTheta_primitive fixedTheta_minpoly z β) logs →
        ∃ row ∈ Local19.printed, List.Forall₂ Local19.compatibleDigit row logs :=
  local_patterns_of_specialization fixedTheta_primitive fixedTheta_minpoly x z hz hcop e

/-- No element of the concrete field with the required integral polynomial
has the pair of local vectors prescribed by a single global affine class. -/
theorem fixed_field_affine_exclusion (x z : ℤ) (β : 𝓞 FixedField)
    (hb : minpoly ℤ β = sourcePolynomial x z) (hc : IsCoprime x z)
    (logs : List (Fin 5))
    (hl : List.Forall₂ Local19.unitLog (exceptionalRows19 fixedTheta_primitive fixedTheta_minpoly z β) logs)
    (α γ ρ : Coordinate)
    (h11 : Local11.exceptionalSymbols11 fixedTheta_primitive fixedTheta_minpoly z β = affine11 α γ ρ)
    (h19 : logs.map Fin.val = affine19 α γ ρ) : False :=
  exceptional_affine_exclusion fixedTheta_primitive fixedTheta_minpoly x z β hb hc logs hl α γ ρ h11 h19


/-- The parameter of a nonzero signed solution is finite and avoids both finite branch values. -/
theorem parameter_of_signed_septic {x y z : ℤ} (h : BakerBeal.SignedSepticSolution x y z) :
    let ν := (x : ℚ)^5 / (z : ℚ)^7
    ν ≠ 0 ∧ ν ≠ 1 ∧ 1 - ν = (y : ℚ)^3 / (z : ℚ)^7 := by
  have hx : (x : ℚ) ≠ 0 := by exact_mod_cast h.x_ne
  have hy : (y : ℚ) ≠ 0 := by exact_mod_cast h.y_ne
  have hz : (z : ℚ) ≠ 0 := by exact_mod_cast h.z_ne
  have he : (x : ℚ)^5 + (y : ℚ)^3 = (z : ℚ)^7 := by exact_mod_cast h.equation
  have hs : 1 - (x : ℚ)^5 / (z : ℚ)^7 = (y : ℚ)^3 / (z : ℚ)^7 := by
    field_simp [hz]
    linarith
  refine ⟨div_ne_zero (pow_ne_zero _ hx) (pow_ne_zero _ hz), ?_, hs⟩
  intro h1
  rw [h1, sub_self] at hs
  exact div_ne_zero (pow_ne_zero _ hy) (pow_ne_zero _ hz) hs.symm

/-- The derivative of the specialization has roots only at 0 and 1.
At a signed solution the cover polynomial vanishes at neither, so it is separable. -/
theorem coverPolynomial_separable_of_signed_septic {x y z : ℤ}
    (h : BakerBeal.SignedSepticSolution x y z) : (coverPolynomial x z).Separable := by
  obtain ⟨h0, h1, _⟩ := parameter_of_signed_septic h
  have hlin (t : ℚ) (ht : ¬ (coverPolynomial x z).IsRoot t) :
      IsCoprime (coverPolynomial x z) (X - C t) :=
    ((irreducible_X_sub_C t).coprime_iff_not_dvd.mpr (mt dvd_iff_isRoot.mp ht)).symm
  have hX : IsCoprime (coverPolynomial x z) X := by
    simpa using hlin 0 (by simpa [coverPolynomial, Polynomial.IsRoot.def] using h0)
  have hX1 : IsCoprime (coverPolynomial x z) (X - 1) := by
    apply (by simpa using hlin 1 : ¬ (coverPolynomial x z).IsRoot 1 → _)
    unfold Polynomial.IsRoot coverPolynomial
    simp only [eval_sub, eval_add, eval_mul, eval_pow, eval_X, eval_C, one_pow, mul_one,
      eval_ofNat]
    intro hf
    exact h1 (by linarith)
  have hd : (coverPolynomial x z).derivative = C (105 : ℚ) * X^4 * (X-1)^2 := by
    norm_num [coverPolynomial, derivative_mul, derivative_pow, C_ofNat]
    ring
  have hu : IsUnit (C (105 : ℚ) : ℚ[X]) := isUnit_C.mpr (isUnit_iff_ne_zero.mpr (by decide))
  rw [separable_def, hd, IsCoprime.mul_right_iff, isCoprime_mul_unit_left_right hu]
  exact ⟨hX.pow_right, hX1.pow_right⟩

/-- The nonexceptional cases in the classification of signed septic solutions
would force every remaining specialization to have the indicated field isomorphism. -/
def FixedFieldClassification : Prop :=
  ∀ x y z : ℤ, BakerBeal.SignedSepticSolution x y z →
    Nonempty (AdjoinRoot (coverPolynomial x z) ≃ₐ[ℚ] FixedField)

/-- The global descent at a signed solution must give the same three affine
coordinates at 11 and 19 for the integral element represented by the root. -/
def FixedFieldAffineDescent : Prop :=
  ∀ x y z : ℤ, BakerBeal.SignedSepticSolution x y z →
    ∀ (e : AdjoinRoot (coverPolynomial x z) ≃ₐ[ℚ] FixedField) (β : 𝓞 FixedField),
      (algebraMap (𝓞 FixedField) FixedField) β =
        15*(z : FixedField)*e (AdjoinRoot.root (coverPolynomial x z)) →
      ∃ (logs : List (Fin 5)) (α γ ρ : Coordinate),
        List.Forall₂ Local19.unitLog (exceptionalRows19 fixedTheta_primitive fixedTheta_minpoly z β) logs ∧
        Local11.exceptionalSymbols11 fixedTheta_primitive fixedTheta_minpoly z β = affine11 α γ ρ ∧
        logs.map Fin.val = affine19 α γ ρ

/-- Given the arithmetic of the global affine class, the two local obstructions
exclude the exceptional field for the actual polynomial of the signed solution. -/
theorem fixed_field_excluded_of_affine_descent (hd : FixedFieldAffineDescent)
    {x y z : ℤ} (hs : BakerBeal.SignedSepticSolution x y z) :
    ¬ Nonempty (AdjoinRoot (coverPolynomial x z) ≃ₐ[ℚ] FixedField) := by
  rintro ⟨e⟩
  obtain ⟨β, hvalue, hmin, _, _⟩ := fixed_field_local_patterns x z hs.z_ne hs.coprime_xz e
  obtain ⟨logs, α, γ, ρ, hlogs, h11, h19⟩ := hd x y z hs e β hvalue
  exact fixed_field_affine_exclusion x z β hmin hs.coprime_xz logs hlogs α γ ρ h11 h19

/-- The field classification and global affine descent suffice for the signed theorem. -/
theorem signed_septic_exclusion_of_fixed_field_inputs
    (hclass : FixedFieldClassification) (hdescent : FixedFieldAffineDescent) :
    BakerBeal.SignedSepticExclusion := fun x y z hs =>
  fixed_field_excluded_of_affine_descent hdescent hs (hclass x y z hs)

end BealLab.Jaswal357

end FixedFieldPatternsChapter

#print axioms BealLab.Jaswal357.fixed_field_local_patterns
#print axioms BealLab.Jaswal357.fixed_field_affine_exclusion
#print axioms BealLab.Jaswal357.four_coordinate_obstruction
#print axioms BealLab.Jaswal357.dvr_nonunit_symbol

#print axioms BealLab.Jaswal357.parameter_of_signed_septic
#print axioms BealLab.Jaswal357.coverPolynomial_separable_of_signed_septic
#print axioms BealLab.Jaswal357.fixed_field_excluded_of_affine_descent
#print axioms BealLab.Jaswal357.signed_septic_exclusion_of_fixed_field_inputs
#check @BealLab.Jaswal357.signed_septic_exclusion_of_fixed_field_inputs
