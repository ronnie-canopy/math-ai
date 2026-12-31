import Mathlib

/-! #307. Sign of the two changes of norming constants, endpoint
corrections, and the number of poles in each gap. -/
namespace Boussinesq.OneTurn

theorem negative {b x : ℝ} (hb : 0 < b) (hx : x < 0) :
    let c := x / (b-x)
    (-1 : ℝ) < c ∧ c < 0 ∧ b*c/(1+c) = x := by
  have hp : 0 < b-x := by linarith
  have h : -1 < x/(b-x) := (lt_div_iff₀ hp).2 (by linarith)
  have h1 : 0 < 1+x/(b-x) := by linarith
  refine ⟨h, div_neg_of_neg_of_pos hx hp, ?_⟩
  apply (div_eq_iff h1.ne').2
  field_simp
  ring

theorem shear (a b d a' d' t : ℝ) (hb : b ≠ 0) :
    let A := t + (a-a')/b
    let B := -t + (d'-d)/b
    a + b*(t-A) = a' ∧ d + b*(B+t) = d' := by
  dsimp
  constructor <;> field_simp <;> ring

theorem gap (x y : ℝ) (h : x + 2 ≤ y) :
    ⌈x⌉ - 1 + 2 ≤ ⌈y⌉ - 1 := by
  have h' := Int.ceil_le_ceil h
  rw [Int.ceil_add_ofNat] at h'
  omega

end Boussinesq.OneTurn
