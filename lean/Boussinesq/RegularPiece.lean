import Mathlib

/-! Part IX.5.6. Analytic persistence of the variation determinant
under flat amplitude scaling. The amplitude expansion is supplied,
and the length order of its first nonzero coefficient is derived. -/

open Filter Set
open scoped Topology

namespace Boussinesq.RegularPiece

noncomputable def amp (x : ℝ) := Real.exp (-x⁻¹)

theorem flat (m : ℕ) :
    Tendsto (fun x : ℝ => (x⁻¹)^m * amp x) (𝓝[>] 0) (𝓝 0) :=
  (Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero m).comp tendsto_inv_nhdsGT_zero

theorem scaled_nonzero (a : ℝ → ℝ) (r : ℝ × ℝ → ℝ)
    (ha : AnalyticAt ℝ a 0) (hn : ¬ ∀ᶠ x in 𝓝 0, a x = 0)
    (hr : ContinuousAt r (0, 0)) :
    ∀ᶠ x in 𝓝[>] (0 : ℝ), a x + amp x * r (x, amp x) ≠ 0 := by
  obtain ⟨m, g, hg, hnz, heq⟩ := ha.exists_eventuallyEq_pow_smul_nonzero_iff.mpr hn
  have hx : Tendsto (fun x : ℝ => x) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hz : Tendsto amp (𝓝[>] 0) (𝓝 0) := by simpa using flat 0
  have ht := hr.tendsto.comp (hx.prodMk_nhds hz)
  have hlim : Tendsto (fun x => g x + ((x⁻¹)^m * amp x)*r (x, amp x))
      (𝓝[>] (0 : ℝ)) (𝓝 (g 0)) := by
    simpa only [zero_mul, add_zero, Function.comp_def] using
      (hg.continuousAt.tendsto.comp hx).add ((flat m).mul ht)
  filter_upwards [hlim.eventually_ne hnz, heq.filter_mono nhdsWithin_le_nhds,
    self_mem_nhdsWithin] with x hne he hpos
  have h0 : x ≠ 0 := ne_of_gt (show 0 < x from hpos)
  rw [he, sub_zero, smul_eq_mul]
  convert mul_ne_zero (pow_ne_zero m h0) hne using 1
  rw [mul_add, ← mul_assoc, ← mul_assoc, ← mul_pow, mul_inv_cancel₀ h0, one_pow, one_mul]

theorem determinant (f : ℝ × ℝ → ℝ) (k : ℕ) (a : ℝ → ℝ) (r : ℝ × ℝ → ℝ)
    (ha : AnalyticAt ℝ a 0) (hn : ¬ ∀ᶠ x in 𝓝 0, a x = 0)
    (hr : ContinuousAt r (0, 0))
    (hex : ∀ᶠ p in 𝓝 ((0, 0) : ℝ × ℝ), f p = p.2^k * (a p.1 + p.2*r p)) :
    ∀ᶠ x in 𝓝[>] (0 : ℝ), f (x, amp x) ≠ 0 := by
  have hx : Tendsto (fun x : ℝ => x) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have hz : Tendsto amp (𝓝[>] 0) (𝓝 0) := by simpa using flat 0
  filter_upwards [(hx.prodMk_nhds hz).eventually hex, scaled_nonzero a r ha hn hr] with x h he
  rw [h]
  exact mul_ne_zero (pow_ne_zero _ (Real.exp_pos _).ne') he

end Boussinesq.RegularPiece
