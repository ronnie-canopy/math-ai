import Mathlib

/-! #305. Triangular matrix entries and index split. Analytic inverse
spectral data and the endpoint submersion are outside this file. -/
namespace Boussinesq.TransferInterlacing

theorem split {k j : ℕ → ℤ} (hk : ∀ i, 4 ≤ k (i+1) - k i)
    (hj : ∀ i, j (i+1) - j i = 2) (h : 2 ≤ k 0 - j 0) :
    2 ≤ k 0 - j 0 ∧ ∀ i, 2 ≤ (k (i+1) - j (i+1)) - (k i - j i) := by
  refine ⟨h, fun i => ?_⟩
  linarith [hk i, hj i]

theorem product (a b c d h j l : ℝ) (hb : b ≠ 0) (hj : j ≠ 0)
    (det : a*d-b*c = 1) :
    let r := (a*j/b-h)/j
    let s := (d-l*j/b)/j
    (b/j*(h+j*r) = a) ∧ (b/j*j = b) ∧
    (s*(h+j*r)+j/b*((h*l-1)/j+l*r) = c) ∧ (s*j+j/b*l = d) := by
  dsimp
  have hc : c = (a*d-1)/b := by
    apply (eq_div_iff hb).2
    linarith
  rw [hc]
  refine ⟨?_, ?_, ?_, ?_⟩ <;> field_simp <;> ring

end Boussinesq.TransferInterlacing
