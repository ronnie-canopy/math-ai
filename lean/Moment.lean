import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Excursion
open Real
noncomputable def evenPart (x : ℝ) := 1 + 5*x/6 + 221*x^2/1512 +
  16565*x^3/1297296 + 51281261*x^4/70396470144
noncomputable def oddPart (x : ℝ) := 1/2 + 5*x/32 + 113*x^2/6144 + 3935*x^3/3096576
noncomputable def upper (x : ℝ) := evenPart x - √(2*π*x)*oddPart x

theorem momentComparison : upper 0.91087 < 2 * exp (0.91087/6-2) := by
  have hs : 2.392313 < √(2*π*0.91087) := by
    apply Real.lt_sqrt_of_sq_lt
    linarith [Real.pi_gt_d6]
  have hu : upper 0.91087 < 0.31504 := by
    unfold upper evenPart oddPart
    linarith
  have he : exp 2 < 7.389057 := by
    rw [show (2 : ℝ) = 1+1 by norm_num, Real.exp_add]
    nlinarith [Real.exp_one_lt_d9, Real.exp_pos 1]
  have hl : 1.16394 < exp (0.91087/6) := by
    have h := Real.sum_le_exp_of_nonneg (x := 0.91087/6) (by norm_num) 5
    norm_num [Finset.sum_range_succ, Nat.factorial] at h
    linarith
  apply hu.trans
  rw [Real.exp_sub, ← mul_div_assoc, lt_div_iff₀ (Real.exp_pos 2)]
  linarith
end Excursion
#print axioms Excursion.momentComparison

theorem Excursion.threshold (ψ : ℝ → ℝ) (x : ℝ) (hx : 0 < x)
    (mono : Antitone ψ)
    (root : ψ x = 2 * Real.exp (x/6-2))
    (moments : ψ 0.91087 ≤ Excursion.upper 0.91087) :
    2.028 < Real.exp 2 / (4*x) := by
  have h : x < 0.91087 := by
    by_contra! h
    have h₁ := mono h
    rw [root] at h₁
    have h₂ := Real.exp_le_exp.mpr (show 0.91087/6-2 ≤ x/6-2 by linarith)
    linarith [Excursion.momentComparison]
  rw [lt_div_iff₀ (by positivity)]
  rw [show (2 : ℝ) = 1+1 by norm_num, Real.exp_add]
  nlinarith [Real.exp_one_gt_d9]
#print axioms Excursion.threshold

/- Research notes for Lotfi Hermi. The even Taylor bound holds at any order. -/
namespace Excursion
open Real MeasureTheory
noncomputable def poly (n : ℕ) (u : ℝ) :=
  ∑ j ∈ Finset.range (n+1), (-u)^j / (j.factorial : ℝ)

theorem weightedDeriv (n : ℕ) (u : ℝ) :
    HasDerivAt (fun v => exp v * poly n v)
      (exp u * ((-u)^n / (n.factorial : ℝ))) u := by
  induction n with
  | zero => simpa [poly] using Real.hasDerivAt_exp u
  | succ n ih =>
    have hp : (fun v => exp v * poly (n+1) v) =
        (fun v => exp v * poly n v) +
        (fun v => exp v * ((-v)^(n+1) / ((n+1).factorial : ℝ))) := by
      funext v
      simp only [poly, Pi.add_apply, Finset.sum_range_succ, mul_add]
    rw [hp]
    have h := ((hasDerivAt_id' u).neg.pow (n+1)).div_const ((n+1).factorial : ℝ)
    convert ih.add ((Real.hasDerivAt_exp u).mul h) using 1
    all_goals try rfl
    all_goals simp [Nat.factorial_succ, Pi.pow_apply]
    field_simp
    ring

theorem evenTaylor (n : ℕ) (u : ℝ) (hu : 0 ≤ u) :
    exp (-u) ≤ poly (2*n) u := by
  have h := monotone_of_hasDerivAt_nonneg (weightedDeriv (2*n)) (by
    intro v
    change 0 ≤ exp v * ((-v)^(2*n) / ((2*n).factorial : ℝ))
    rw [pow_mul]
    positivity)
  have hz : poly (2*n) 0 = 1 := by
    simp [poly, zero_pow_eq, ite_div]
  rw [exp_neg, inv_le_iff_one_le_mul₀ (exp_pos u)]
  rw [mul_comm]
  simpa [hz] using h hu
end Excursion
#print axioms Excursion.evenTaylor


namespace Excursion
open Real MeasureTheory
open scoped ENNReal

/-- Normalized moments E[(2A)^j]/j!, independent of the evaluation point.
Only entries 0 through 8 will be used. -/
noncomputable def coeff : ℕ → ℝ
  | 0 => 1
  | 1 => √(2*π)/2
  | 2 => 5/6
  | 3 => 5*√(2*π)/32
  | 4 => 221/1512
  | 5 => 113*√(2*π)/6144
  | 6 => 16565/1297296
  | 7 => 3935*√(2*π)/3096576
  | 8 => 51281261/70396470144
  | _ => 0

theorem coeffSum (x : ℝ) (hx : 0 ≤ x) :
    ∑ j ∈ Finset.range 9, (-√x)^j * coeff j = upper x := by
  rw [upper, Real.sqrt_mul (by positivity : 0 ≤ 2*π)]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, coeff, evenPart, oddPart]
  generalize hs : √x = s
  have h : x = s^2 := by rw [← hs, Real.sq_sqrt hx]
  rw [h]
  ring

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {A : Ω → ℝ}
noncomputable def term (A : Ω → ℝ) (j : ℕ) (w : Ω) : ℝ :=
  (2*A w)^j / (j.factorial : ℝ)

theorem integratedBound
    (ha : ∀ᵐ w ∂μ, 0 ≤ A w)
    (hi : ∀ j < 9, Integrable (term A j) μ)
    (hm : ∀ j < 9, (∫ w, term A j w ∂μ) = coeff j)
    (x y : ℝ) (hx : 0 ≤ x) (hy : x ≤ y) :
    (∫ w, exp (-(2*√y*A w)) ∂μ) ≤ upper x := by
  let f := fun (j : ℕ) (w : Ω) => (-√x)^j * term A j w
  have hf : ∀ j ∈ Finset.range 9, Integrable (f j) μ :=
    fun j hj => (hi j (Finset.mem_range.mp hj)).const_mul _
  calc
    _ ≤ ∫ w, ∑ j ∈ Finset.range 9, f j w ∂μ := by
      apply integral_mono_of_nonneg _ (integrable_finsetSum _ hf)
      · filter_upwards [ha] with w hw
        change exp (-(2*√y*A w)) ≤ _
        have hxy := mul_le_mul_of_nonneg_right (Real.sqrt_le_sqrt hy) hw
        refine (Real.exp_le_exp.mpr (show -(2*√y*A w) ≤ -(2*√x*A w) by linarith)).trans ?_
        refine (evenTaylor 4 (2*√x*A w) (by positivity)).trans_eq ?_
        unfold poly
        apply Finset.sum_congr rfl
        intro j _
        rw [show -(2*√x*A w) = (-√x)*(2*A w) by ring, mul_pow]
        unfold f term
        ring
      · filter_upwards with w
        exact (exp_pos _).le
    _ = upper x := by
      rw [integral_finsetSum _ hf, ← coeffSum x hx]
      apply Finset.sum_congr rfl
      intro j hj
      unfold f
      rw [integral_const_mul, hm j (Finset.mem_range.mp hj)]
end Excursion
#print axioms Excursion.integratedBound

namespace Excursion
open Real MeasureTheory
/-- Takács recurrence and moment formula, after reducing half-integer gamma
factors. At zero the integral is the mass of the probability law. -/
noncomputable def normalized (K : ℕ → ℝ) (j : ℕ) : ℝ :=
  if j = 0 then 1 else
  if j % 2 = 0 then
    4 * 2^(j/2) * K j / (∏ i ∈ Finset.range (3*(j/2)-1), ((i : ℝ)+1/2))
  else
    4 * 2^(j/2) * K j * √(2*π) / ((3*(j/2)).factorial : ℝ)

theorem eightCoefficients (K : ℕ → ℝ) (k0 : K 0 = -1/2)
    (recK : ∀ n < 8, K (n+1) = ((3*((n : ℝ)+1)-4)/4)*K n +
      ∑ i ∈ Finset.range n, K (i+1) * K (n-i)) :
    ∀ j < 9, normalized K j = coeff j := by
  have k1 : K 1 = 1/8 := by
    have h := recK 0 (by decide)
    norm_num [Finset.sum_range_succ, k0] at h
    exact h
  have k2 : K 2 = 5/64 := by
    have h := recK 1 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1] at h
    exact h
  have k3 : K 3 = 15/128 := by
    have h := recK 2 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2] at h
    exact h
  have k4 : K 4 = 1105/4096 := by
    have h := recK 3 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3] at h
    exact h
  have k5 : K 5 = 1695/2048 := by
    have h := recK 4 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3, k4] at h
    exact h
  have k6 : K 6 = 414125/131072 := by
    have h := recK 5 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3, k4, k5] at h
    exact h
  have k7 : K 7 = 59025/4096 := by
    have h := recK 6 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3, k4, k5, k6] at h
    exact h
  have k8 : K 8 = 1282031525/16777216 := by
    have h := recK 7 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3, k4, k5, k6, k7] at h
    exact h
  intro j hj
  interval_cases j <;>
    norm_num [normalized, coeff, Finset.prod_range_succ, Nat.factorial,
      k1, k2, k3, k4, k5, k6, k7, k8] <;> ring

theorem fromRecurrence {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {A : Ω → ℝ}
    (ha : ∀ᵐ w ∂μ, 0 ≤ A w)
    (hi : ∀ j < 9, Integrable (term A j) μ)
    (K : ℕ → ℝ) (k0 : K 0 = -1/2)
    (recK : ∀ n < 8, K (n+1) = ((3*((n : ℝ)+1)-4)/4)*K n +
      ∑ i ∈ Finset.range n, K (i+1) * K (n-i))
    (hm : ∀ j < 9, (∫ w, term A j w ∂μ) = normalized K j)
    (x : ℝ) (hx : 0 < x)
    (root : (∫ w, exp (-(2*√x*A w)) ∂μ) = 2 * exp (x/6-2)) :
    2.028 < exp 2 / (4*x) := by
  have h : x < 0.91087 := by
    by_contra! h
    have h₁ := integratedBound ha hi
      (fun j hj => (hm j hj).trans (eightCoefficients K k0 recK j hj))
      0.91087 x (by norm_num) h
    rw [root] at h₁
    have h₂ := exp_le_exp.mpr (show 0.91087/6-2 ≤ x/6-2 by linarith)
    linarith [momentComparison]
  rw [lt_div_iff₀ (by positivity)]
  rw [show (2 : ℝ) = 1+1 by norm_num, exp_add]
  nlinarith [exp_one_gt_d9]
end Excursion
#print axioms Excursion.fromRecurrence
