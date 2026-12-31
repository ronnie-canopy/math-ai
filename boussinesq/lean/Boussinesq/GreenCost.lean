import Mathlib

/-! Part IX.3.3. Interval bounds for the Dirichlet Green kernel and
rigidity of component ratios. The input integral inequality at a
maximum is normalized to maximum one. -/

open MeasureTheory Filter Set
open scoped Topology

namespace Boussinesq.GreenCost

noncomputable def green (L x t : ℝ) : ℝ :=
  if x ≤ t then x * (L - t) / L else t * (L - x) / L

theorem kernel_gap {L x t : ℝ} (hl : 0 < L) (hx : x ∈ Icc 0 L)
    (ht : t ∈ Icc 0 L) :
    0 ≤ green L x t ∧ green L x t ≤ t*(L-t)/L := by
  obtain ⟨hx₀, hx₁⟩ := hx
  obtain ⟨ht₀, ht₁⟩ := ht
  unfold green
  split
  · next h =>
      exact ⟨div_nonneg (mul_nonneg hx₀ (sub_nonneg.mpr ht₁)) hl.le,
        div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right h (sub_nonneg.mpr ht₁)) hl.le⟩
  · next h =>
      exact ⟨div_nonneg (mul_nonneg ht₀ (sub_nonneg.mpr hx₁)) hl.le,
        div_le_div_of_nonneg_right
          (mul_le_mul_of_nonneg_left (by linarith : L-x ≤ L-t) ht₀) hl.le⟩

theorem sharp {L x : ℝ} (hl : 0 < L) (hx : x ∈ Icc 0 L)
    {ν : Measure ℝ} [IsFiniteMeasure ν] {f : ℝ → ℝ}
    (support : ∀ᵐ t ∂ν, t ∈ Icc 0 L ∧ f t ≤ 1)
    (hi : Integrable (fun t => green L x t * f t) ν)
    (hmax : 4 ≤ ∫ t, green L x t * f t ∂ν) :
    16 ≤ L * ν.real univ ∧
      (L * ν.real univ = 16 → ∀ᵐ t ∂ν, t = L/2) := by
  have hdiag : (fun t => green L x t * f t) ≤ᵐ[ν] (fun t => t*(L-t)/L) := by
    filter_upwards [support] with t ht
    obtain ⟨h₀, h₁⟩ := kernel_gap hl hx ht.1
    exact (mul_le_of_le_one_right h₀ ht.2).trans h₁
  have hu : (fun t => green L x t * f t) ≤ᵐ[ν] (fun _ => L/4) := by
    filter_upwards [hdiag] with t ht
    exact ht.trans ((div_le_iff₀ hl).mpr (by nlinarith [sq_nonneg (2*t-L)]))
  have hb := integral_mono_ae hi (integrable_const (L/4)) hu
  rw [integral_const, smul_eq_mul] at hb
  refine ⟨by linarith, fun he => ?_⟩
  have heq : (fun t => green L x t * f t) =ᵐ[ν] (fun _ => L/4) := by
    apply (integral_eq_iff_of_ae_le hi (integrable_const (L/4)) hu).mp
    rw [integral_const, smul_eq_mul]
    linarith
  filter_upwards [heq, hdiag] with t ht hd
  have ht' : L/4 ≤ t*(L-t)/L := ht ▸ hd
  have hm := (le_div_iff₀ hl).mp ht'
  nlinarith [sq_nonneg (2*t-L)]

/-- The ratio of two limiting states is locally quadratically flat
on a chart where the denominator stays away from zero. -/
theorem flat_constant {s : Set ℝ} (ho : IsOpen s) (hc : IsPreconnected s)
    {f : ℝ → ℂ} (flat : ∀ x ∈ s, ∃ C : ℝ, 0 < C ∧
        ∀ᶠ y in 𝓝 x, ‖f y - f x‖ ≤ C * ‖y-x‖^2)
    {a b : ℝ} (ha : a ∈ s) (hb : b ∈ s) : f a = f b := by
  have hd : ∀ x ∈ s, HasDerivAt f 0 x := by
    intro x hx
    obtain ⟨C, hC, h⟩ := flat x hx
    rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
    intro ε hε
    filter_upwards [h, Metric.ball_mem_nhds x (div_pos hε hC)] with y hy hy'
    simp only [smul_zero, sub_zero]
    rw [Metric.mem_ball, dist_eq_norm] at hy'
    have hsmall := (lt_div_iff₀ hC).mp hy'
    nlinarith [mul_le_mul_of_nonneg_right hsmall.le (norm_nonneg (y-x))]
  exact ho.is_const_of_deriv_eq_zero hc (fun x hx => (hd x hx).differentiableAt.differentiableWithinAt)
    (fun x hx => (hd x hx).deriv) ha hb

end Boussinesq.GreenCost
