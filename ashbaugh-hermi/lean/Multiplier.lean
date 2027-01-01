import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic

/-! Prepared for Lotfi Hermi. The comparison g ≤ h in part (b) of the
proof of Proposition 2.1 of tex/berezin-volume-shift.tex.
The Fourier reduction, ODE and boundary data for g remain analytic inputs.
A positive maximum of g-h would contradict the ODE even at the singular point 1. -/
open Set Filter Topology
namespace Multiplier

noncomputable def barrier (d x : ℝ) : ℝ := (1 + (d+2)/3*x^2)⁻¹

theorem comparison {d : ℝ} (hd : 0 < d) {g : ℝ → ℝ}
    (hc : ContinuousOn g (Ici 0)) (h0 : g 0 = 1)
    (hinf : Tendsto g atTop (𝓝 0))
    (ode : ∀ x : ℝ, 0 < x → ∃ v : ℝ, HasDerivAt g v x ∧
      x*(1-x^2)*v + (1+(d+2)*x^2)*g x = 1)
    {y : ℝ} (hy : 0 ≤ y) : g y ≤ barrier d y := by
  have hp (x : ℝ) : 0 < 1+(d+2)/3*x^2 := by positivity
  have cont : Continuous (barrier d) := by
    unfold barrier
    exact Continuous.inv₀ (by fun_prop) (fun x => (hp x).ne')
  let w := fun x => g x - barrier d x
  by_contra! bad
  have hw : 0 < w y := sub_pos.mpr bad
  obtain ⟨R, hRy, hR⟩ := ((eventually_gt_atTop y).and
    (hinf.eventually (gt_mem_nhds hw))).exists
  have wy : y ∈ Icc 0 R := ⟨hy,hRy.le⟩
  have hR' : w R < w y := lt_trans (sub_lt_self _ (inv_pos.mpr (hp R))) hR
  have cw : ContinuousOn w (Icc 0 R) :=
    (hc.mono Icc_subset_Ici_self).sub cont.continuousOn
  obtain ⟨x, hx, hmax⟩ := isCompact_Icc.exists_isMaxOn ⟨y,wy⟩ cw
  have hyx : w y ≤ w x := hmax wy
  have hx0 : 0 < x := by
    refine lt_of_le_of_ne hx.1 ?_
    rintro rfl
    simp [w, barrier, h0] at hyx
    exact (not_le.mpr bad) hyx
  have hxR : x < R := lt_of_le_of_ne hx.2 (by rintro rfl; exact hR'.not_ge hyx)
  obtain ⟨v,hv,he⟩ := ode x hx0
  obtain ⟨b, hb, hsup⟩ : ∃ b, HasDerivAt (barrier d) b x ∧
      x*(1-x^2)*b + (1+(d+2)*x^2)*barrier d x =
        1+2*(d+2)/3*(1+(d+2)/3)*x^4*(barrier d x)^2 := by
    unfold barrier
    refine ⟨_, (((hasDerivAt_pow 2 x).const_mul ((d+2)/3)).const_add 1).inv (hp x).ne', ?_⟩
    have hne := (hp x).ne'
    field_simp
    ring
  have eq : v - b = 0 :=
    (hmax.isLocalMax (Icc_mem_nhds hx0 hxR)).hasDerivAt_eq_zero (hv.sub hb)
  have pos : 0 < (1+(d+2)*x^2)*(g x - barrier d x) :=
    mul_pos (by positivity) (hw.trans_le hyx)
  have rem : 0 ≤ 2*(d+2)/3*(1+(d+2)/3)*x^4*(barrier d x)^2 := by positivity
  rw [sub_eq_zero.mp eq] at he
  linarith

end Multiplier
#print axioms Multiplier.comparison
