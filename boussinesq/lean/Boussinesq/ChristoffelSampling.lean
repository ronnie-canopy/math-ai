import Mathlib

/-! The determinant identity and the interval comparison in §15 of
notes/christoffel-endpoints.md. The canonical representation and absolute
continuity of the reciprocal difference on a positive compact interval are inputs. -/

namespace Boussinesq.Christoffel.Sampling

open MeasureTheory Set

/-- The unscaled canonical kernel, its slope and its mixed derivative. -/
theorem jet_det {a b d A B : ℝ} (h : a*d - b^2 = 1) :
    a * (a*B^2 - 2*b*A*B + d*A^2) - (b*A-a*B)^2 = A^2 := by
  linear_combination A^2 * h

/-- Pointwise derivative comparison when the mixed derivative data are free. -/
theorem reciprocal_deriv {F : ℝ → ℝ} {t u a v : ℝ}
    (hu : 0 < u) (ht : 0 < t) (hf : 0 < F t) (ha : HasDerivAt F a t)
    (h : a*(u*t^2) - v^2 = F t ^ 2) :
    0 ≤ deriv (fun s => (u*s)⁻¹ - (F s)⁻¹) t := by
  have h₁ : HasDerivAt (fun s : ℝ => u*s) u t := by
    simpa using (hasDerivAt_id' t).const_mul u
  have e := ((h₁.inv (mul_pos hu ht).ne').sub (ha.inv hf.ne')).deriv
  change deriv (fun s => (u*s)⁻¹ - (F s)⁻¹) t = _ at e
  rw [e]
  field_simp
  nlinarith [sq_nonneg v]

/-- On a gap between equal diagonal values, the cubic mixed derivative
profile fixes the entire diagonal. The determinant relation is needed
only almost everywhere. -/
theorem diagonal_on_gap {F : ℝ → ℝ} {l r u : ℝ} (hl : 0 < l) (hu : 0 < u)
    (hp : ∀ s ∈ Icc l r, 0 < F s)
    (hac : AbsolutelyContinuousOnInterval (fun s => (u*s)⁻¹ - (F s)⁻¹) l r)
    (hdet : ∀ᵐ s : ℝ, s ∈ Icc l r → ∃ a v : ℝ,
      HasDerivAt F a s ∧ a*(u*s^2)-v^2 = F s ^ 2)
    (hleft : F l = u*l) (hright : F r = u*r) :
    ∀ t ∈ Icc l r, F t = u*t := by
  intro t ht
  let g := fun s => (u*s)⁻¹ - (F s)⁻¹
  have incr : ∀ x y : ℝ, l ≤ x → x ≤ y → y ≤ r → g x ≤ g y := by
    intro x y hx hxy hy
    have inc : Icc x y ⊆ Icc l r := Icc_subset_Icc hx hy
    have ac : AbsolutelyContinuousOnInterval g x y := hac.mono (by
      rw [uIcc_of_le hxy, uIcc_of_le (hx.trans (hxy.trans hy))]
      exact inc)
    have hn : 0 ≤ᵐ[volume.restrict (Icc x y)] deriv g := by
      apply (ae_restrict_iff' measurableSet_Icc).mpr
      filter_upwards [hdet] with s hs hmem
      obtain ⟨a, v, ha, hv⟩ := hs (inc hmem)
      exact reciprocal_deriv hu (hl.trans_le (inc hmem).1) (hp s (inc hmem)) ha hv
    have h := intervalIntegral.integral_nonneg_of_ae_restrict hxy hn
    rw [ac.integral_deriv_eq_sub] at h
    exact sub_nonneg.mp h
  have h₁ := incr l t le_rfl ht.1 ht.2
  have h₂ := incr t r ht.1 ht.2 le_rfl
  have he : g t = 0 := le_antisymm (by simpa [g, hright] using h₂)
    (by simpa [g, hleft] using h₁)
  exact inv_injective (sub_eq_zero.mp he).symm

end Boussinesq.Christoffel.Sampling

#print axioms Boussinesq.Christoffel.Sampling.jet_det
#print axioms Boussinesq.Christoffel.Sampling.reciprocal_deriv
#print axioms Boussinesq.Christoffel.Sampling.diagonal_on_gap
