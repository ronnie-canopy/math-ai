import Mathlib

/-! #299. The constant and quadratic terms can be estimated together.
These are scalar estimates before the shifted Plancherel step. -/
namespace Boussinesq.FiniteThreshold

theorem pair {a b u : ℝ} (h : a ≤ b*u) (hu : u ≤ 1) :
    a + b*u^2 ≤ (a+b)*u := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hu)]

theorem weighted (n : ℕ) (hn : 3 ≤ n) (a : ℕ → ℝ) (ha : ∀ j, 0 ≤ a j)
    {t u : ℝ} (ht : 0 ≤ t) (htu : t ≤ u) (hu : u ≤ 1) (h : a 0 ≤ a 2*u) :
    (∑ j ∈ Finset.range n, a j*t^j) ≤ (∑ j ∈ Finset.range n, a j)*u := by
  induction n, hn using Nat.le_induction with
  | base =>
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add, pow_zero, mul_one, pow_one]
    linarith [pair h hu, mul_le_mul_of_nonneg_left htu (ha 1),
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ht htu 2) (ha 2)]
  | succ n hn ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, add_mul]
    exact add_le_add ih (mul_le_mul_of_nonneg_left
      ((pow_le_of_le_one ht (htu.trans hu) (by omega : n ≠ 0)).trans htu) (ha n))

end Boussinesq.FiniteThreshold
