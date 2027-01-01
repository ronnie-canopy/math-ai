import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi. Steps of Proposition 4.2 of tex/eigenvalue-mean-shifts.tex at k = d = 5.

`cone` passes from averages over directions to the cone inequality, by Codex. `volume` bounds the volume average by 1/4.
The averages of mass and energy and the Faber–Krahn bound in each direction are hypotheses.
-/

open MeasureTheory Real
namespace ConeAverage

lemma tangent {a : ℝ} (ha : 0 < a) :
    4^((2:ℝ)/5)*(7/5-8/5*a) ≤ a^(-(2:ℝ)/5) := by
  let x := (4*a)⁻¹
  have hx : 0 < x := by unfold x; positivity
  have h := one_add_mul_self_le_rpow_one_add (s := x-1) (p := (2:ℝ)/5+1)
    (by linarith) (by norm_num)
  rw [show 1+(x-1) = x by ring, rpow_add_one hx.ne'] at h
  have h1 : 7/5-8/5*a ≤ x^((2:ℝ)/5) := by
    apply le_of_mul_le_mul_right _ hx
    refine le_trans ?_ h
    unfold x
    field_simp
    linarith
  refine (mul_le_mul_of_nonneg_left h1 (by positivity : (0:ℝ) ≤ 4^((2:ℝ)/5))).trans_eq ?_
  rw [← mul_rpow (by norm_num) hx.le, show 4*x = a⁻¹ by unfold x; field_simp,
      inv_rpow ha.le, show -(2:ℝ)/5 = -(2/5:ℝ) by ring, rpow_neg ha.le]

/-- m is normalized mass, A the fraction of total volume, E normalized energy.
The Faber–Krahn bound is needed only on directions of positive mass. -/
theorem cone {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    {m A E : Ω → ℝ} {B M R l : ℝ} (hB : 0 ≤ B) (hl : l ≤ R)
    (hm : Integrable m μ) (hv : Integrable (fun e => m e * A e) μ) (he : Integrable E μ)
    (mass : ∫ e, m e ∂μ = 1) (vol : ∫ e, m e * A e ∂μ ≤ 1/4)
    (energy : ∫ e, E e ∂μ = R+181/46*(M-R))
    (fk : ∀ᵐ e ∂μ, (m e = 0 ∧ 0 ≤ E e) ∨
      (0 < m e ∧ 0 < A e ∧ B*m e*(A e)^(-(2:ℝ)/5) ≤ E e)) :
    B*4^((2:ℝ)/5) ≤ l+181/46*(M-l) := by
  let C := B*4^((2:ℝ)/5)
  have hc : 0 ≤ C := by unfold C; positivity
  have h := integral_mono_ae ((hm.const_mul (C*(7/5))).sub (hv.const_mul (C*(8/5)))) he (by
    filter_upwards [fk] with e h
    simp only [Pi.sub_apply]
    rcases h with ⟨hz,h⟩ | ⟨hp,ha,h⟩
    · simpa [hz] using h
    · refine le_trans ?_ h
      convert mul_le_mul_of_nonneg_left (tangent ha) (mul_nonneg hB hp.le) using 1
      unfold C
      ring)
  simp only [Pi.sub_apply] at h
  rw [integral_sub (hm.const_mul _) (hv.const_mul _), integral_const_mul, integral_const_mul,
    mass, energy] at h
  change C ≤ _
  linarith [mul_le_mul_of_nonneg_left vol hc]

/-- Each component of the modes along a fixed vector u has mass |u|². -/
theorem component {X : Type*} [MeasurableSpace X] {μ : Measure X} {k : ℕ} {ψ : Fin k → X → ℝ}
    (int : ∀ i j, Integrable (fun x => ψ i x*ψ j x) μ)
    (orth : ∀ i j, ∫ x, ψ i x*ψ j x ∂μ = if i = j then 1 else 0) (u : Fin k → ℝ) :
    Integrable (fun x => (∑ i, ψ i x*u i)^2) μ ∧
    ∫ x, (∑ i, ψ i x*u i)^2 ∂μ = ∑ i, u i^2 := by
  have e : (fun x => (∑ i, ψ i x*u i)^2) =
      fun x => ∑ i, ∑ j, u i*u j*(ψ i x*ψ j x) := by
    ext x
    rw [sq, Finset.sum_mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  have I (i j) : Integrable (fun x => u i*u j*(ψ i x*ψ j x)) μ := (int i j).const_mul _
  rw [e]
  refine ⟨integrable_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ => I i j, ?_⟩
  rw [integral_finsetSum _ fun i _ => integrable_finsetSum _ fun j _ => I i j]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [integral_finsetSum _ fun j _ => I i j]
  simp_rw [integral_const_mul, orth]
  simp [sq]

/-- The volume average at k = 5. Here ω is the direction of the vector of the first five modes,
r² is the sum of their squares and κ is the normalized cap intersection. After Fubini the
average of mA over directions is the left side. The bound on κ is `Cap.geometric_cap`. -/
theorem volume {X : Type*} [MeasurableSpace X] {μ : Measure X} [IsProbabilityMeasure μ]
    {ψ ω : Fin 5 → X → ℝ} {r : X → ℝ} {κ : ℝ → ℝ}
    (polar : ∀ i x, ψ i x = r x*ω i x) (unit : ∀ x, ∑ i, ω i x^2 = 1)
    (int : ∀ i j, Integrable (fun x => ψ i x*ψ j x) μ)
    (orth : ∀ i j, ∫ x, ψ i x*ψ j x ∂μ = if i = j then 1 else 0)
    (cap : ∀ t, -1 ≤ t → t ≤ 1 → κ t ≤ 1/40+9/8*t^2)
    (inner : ∀ y, Integrable (fun x => r x^2*κ (∑ i, ω i x*ω i y)) μ)
    (outer : Integrable (fun y => ∫ x, r x^2*κ (∑ i, ω i x*ω i y) ∂μ) μ) :
    (1/5)*∫ y, ∫ x, r x^2*κ (∑ i, ω i x*ω i y) ∂μ ∂μ ≤ 1/4 := by
  have r2 (x : X) : r x^2 = ∑ i, ψ i x*ψ i x := by
    calc r x^2 = r x^2*∑ i, ω i x^2 := by rw [unit, mul_one]
      _ = _ := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => by rw [polar]; ring
  have rI : Integrable (fun x => r x^2) μ := by
    simp_rw [r2]; exact integrable_finsetSum _ fun i _ => int i i
  have rS : ∫ x, r x^2 ∂μ = 5 := by
    simp_rw [r2]
    rw [integral_finsetSum _ fun i _ => int i i]
    simp [orth]
  have bound (y : X) : ∫ x, r x^2*κ (∑ i, ω i x*ω i y) ∂μ ≤ 5/4 := by
    obtain ⟨cI, cS⟩ := component int orth fun i => ω i y
    have := integral_mono (inner y) ((rI.const_mul (1/40)).add (cI.const_mul (9/8))) (fun x => by
      have cs := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i => ω i x) fun i => ω i y
      rw [unit, unit, mul_one, sq_le_one_iff_abs_le_one, abs_le] at cs
      have := mul_le_mul_of_nonneg_left (cap _ cs.1 cs.2) (sq_nonneg (r x))
      simp only [Pi.add_apply]
      refine this.trans (le_of_eq ?_)
      have e : ∑ i, ψ i x*ω i y = r x*∑ i, ω i x*ω i y := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => by rw [polar]; ring
      rw [e]; ring)
    simp only [Pi.add_apply] at this
    rw [integral_add (rI.const_mul _) (cI.const_mul _), integral_const_mul, integral_const_mul,
      rS, cS, unit] at this
    linarith
  have := integral_mono outer (integrable_const (5/4)) bound
  rw [integral_const] at this
  simp at this
  linarith

end ConeAverage
#print axioms ConeAverage.volume
#print axioms ConeAverage.cone
