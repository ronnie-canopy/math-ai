import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! Dispersion 5.2. The analytic input is continuity and a positive derivative
at each zero, only on the admissible parameter interval. -/
namespace Boussinesq.ContactCrossing
open Set Filter Topology

theorem noTwoZeros {f : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hc : ∀ x ∈ Icc a b, ContinuousAt f x)
    (hd : ∀ x ∈ Icc a b, f x = 0 → ∃ d : ℝ, 0 < d ∧ HasDerivAt f d x)
    (ha : f a = 0) (hb : f b = 0) : False := by
  obtain ⟨d, hd0, hd1⟩ := hd a (left_mem_Icc.mpr hab.le) ha
  have right := (hasDerivAt_iff_tendsto_slope_left_right.mp hd1).2.eventually
    (eventually_gt_nhds hd0)
  have larger : ∀ᶠ x in 𝓝[>] a, a < x := self_mem_nhdsWithin
  obtain ⟨u, hu, hau, hub⟩ := (right.and (larger.and (eventually_lt_nhds hab |>.filter_mono
      (nhdsWithin_le_nhds : 𝓝[>] a ≤ 𝓝 a)))).exists
  change 0 < slope f a u at hu
  rw [slope_def_field, ha, sub_zero, lt_div_iff₀ (sub_pos.mpr hau), zero_mul] at hu
  have hsub : Icc u b ⊆ Icc a b := Icc_subset_Icc hau.le le_rfl
  have hcon : ContinuousOn f (Icc u b) :=
    fun x hx => (hc x (hsub hx)).continuousWithinAt
  have closed : IsClosed {x ∈ Icc u b | f x ≤ 0} :=
    isClosed_Icc.isClosed_le hcon continuousOn_const
  have compact : IsCompact {x ∈ Icc u b | f x ≤ 0} :=
    isCompact_Icc.of_isClosed_subset closed (fun _ h => h.1)
  obtain ⟨v, ⟨hv, hv0⟩, hmin⟩ :=
    compact.exists_isLeast ⟨b, right_mem_Icc.mpr hub.le, hb.le⟩
  have huv : u < v := lt_of_le_of_ne hv.1 (by rintro rfl; exact (not_lt.mpr hv0) hu)
  have neg : ∀ᶠ x in 𝓝[<] v, f x < 0 := by
    rcases hv0.eq_or_lt with heq | hlt
    · obtain ⟨e, he, he1⟩ := hd v (hsub hv) heq
      have left := (hasDerivAt_iff_tendsto_slope_left_right.mp he1).1.eventually
        (eventually_gt_nhds he)
      filter_upwards [left, self_mem_nhdsWithin] with x hx hxv
      change 0 < slope f v x at hx
      change x < v at hxv
      rwa [slope_def_field, heq, sub_zero, lt_div_iff_of_neg (sub_neg.mpr hxv), zero_mul] at hx
    · exact ((hc v (hsub hv)).eventually (eventually_lt_nhds hlt)).filter_mono nhdsWithin_le_nhds
  have smaller : ∀ᶠ x in 𝓝[<] v, x < v := self_mem_nhdsWithin
  obtain ⟨w, hw, hwv, huw⟩ := (neg.and (smaller.and (eventually_gt_nhds huv |>.filter_mono
      (nhdsWithin_le_nhds : 𝓝[<] v ≤ 𝓝 v)))).exists
  exact (not_lt.mpr (hmin (show w ∈ {x ∈ Icc u b | f x ≤ 0} from
    ⟨⟨huw.le, hwv.le.trans hv.2⟩, hw.le⟩))) hwv

/-- Apply the first crossing formula on the admissible arc. -/
theorem seventhUnique {f : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (dom : ∀ t ∈ Icc a b, 1 < t ∧ t < 3 ∧ 11*t^2+12*t-99 < 0)
    (hc : ∀ t ∈ Icc a b, ContinuousAt f t)
    (hd : ∀ t ∈ Icc a b, f t = 0 →
      HasDerivAt f (-(15*(t-3)^2*(t+3))/(2*(t-1)^2*(11*t^2+12*t-99))) t)
    (ha : f a = 0) (hb : f b = 0) : False := by
  refine noTwoZeros hab hc ?_ ha hb
  intro t ht heq
  obtain ⟨ht1, ht3, hp⟩ := dom t ht
  refine ⟨_, ?_, hd t ht heq⟩
  have h1 : 0 < t - 1 := by linarith
  have h2 : 0 < (t - 3)^2 := sq_pos_of_ne_zero (by linarith)
  have h3 : 0 < t + 3 := by linarith
  exact div_pos_of_neg_of_neg (neg_neg_of_pos (by positivity))
    (mul_neg_of_pos_of_neg (by positivity) hp)

/-- Apply the second crossing formula at the change in channel count. -/
theorem boundaryUnique {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) (ha60 : 60 < a)
    (hc : ∀ u ∈ Icc a b, ContinuousAt f u)
    (hd : ∀ u ∈ Icc a b, f u = 0 →
      HasDerivAt f (4*(u+12)*(u+120)/(3*(u-60)^2*(u+24))) u)
    (ha : f a = 0) (hb : f b = 0) : False := by
  refine noTwoZeros hab hc ?_ ha hb
  intro u hu heq
  refine ⟨_, ?_, hd u hu heq⟩
  have h1 : 0 < u - 60 := sub_pos.mpr (ha60.trans_le hu.1)
  have h2 : 0 < u := by linarith
  positivity

end Boussinesq.ContactCrossing
