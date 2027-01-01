import Mathlib

/-!
Gain of positive flux over one cell, and its iteration with variable factors. Observation, interlacing and the Lyapunov limit
are on paper, see notes/weyl-gap.md.
-/

namespace Boussinesq.WeylGap

/-- Both time directions use positive flux after choosing its sign. -/
theorem gain (F H mass normSq eps a M : ℝ) (hm : 0 < M)
    (he : 0 ≤ eps) (ha : 0 ≤ a) (bound : F ≤ M * normSq)
    (obs : a * normSq ≤ mass) (flux : H = F + 2 * eps * mass) :
    (1 + 2 * eps * a / M) * F ≤ H := by
  rw [flux, add_mul, one_mul, add_le_add_iff_left, div_mul_eq_mul_div, div_le_iff₀ hm]
  calc
    _ ≤ 2 * eps * a * (M * normSq) := mul_le_mul_of_nonneg_left bound (by positivity)
    _ = 2 * eps * (a * normSq) * M := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left obs (by positivity)) hm.le

theorem blocks (F q : ℕ → ℝ) (hq : ∀ i, 0 ≤ q i)
    (step : ∀ i, q i * F i ≤ F (i+1)) (n : ℕ) :
    (∏ i ∈ Finset.range n, q i) * F 0 ≤ F n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.prod_range_succ, mul_comm _ (q n), mul_assoc]
    exact (mul_le_mul_of_nonneg_left ih (hq n)).trans (step n)

end Boussinesq.WeylGap
