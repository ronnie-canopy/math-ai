import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi by Codex. The variance of a linear statistic of the roots of a random spanning forest,
and the comparison of Hermite degrees, for Section 8 of tex/gaussian-graphs-and-forests.tex.
The covariance of two sites is a hypothesis.
-/

namespace ForestVariance
open Finset
variable {ι Ω : Type*} [Fintype ι] [Fintype Ω] [DecidableEq ι]

/-- X is the centered occupation indicator. Only its second moments enter. -/
theorem variance (A : ι → ι → ℝ) (a : ι → ℝ) (p : Ω → ℝ) (X : Ω → ι → ℝ)
    (sym : ∀ i j, A i j = A j i)
    (cov : ∀ i j, ∑ o, p o * (X o i * X o j) =
      (if i = j then A i i else 0) - A i j ^ 2) :
    ∑ o, p o * (∑ i, a i * X o i)^2 =
    (∑ i, (A i i - ∑ j, A i j ^ 2) * a i ^ 2) +
    (∑ i, ∑ j, A i j ^ 2 * (a i - a j)^2)/2 := by
  have swap : (∑ i, ∑ j, A i j ^ 2 * a j ^ 2) =
      ∑ i, ∑ j, A i j ^ 2 * a i ^ 2 := by
    rw [sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by rw [sym j i]
  calc
    _ = ∑ i, ∑ j, a i * a j * (∑ o, p o * (X o i * X o j)) := by
      simp only [sq, sum_mul, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm]
      exact sum_congr rfl fun j _ => sum_congr rfl fun o _ => by ring
    _ = (∑ i, A i i * a i ^ 2) - ∑ i, ∑ j, a i * a j * A i j ^ 2 := by
      simp_rw [cov, mul_sub, sum_sub_distrib]
      simp [mul_ite, ← mul_assoc, sq]
      exact sum_congr rfl fun i _ => by ring
    _ = _ := by
      simp only [sub_sq, mul_add, mul_sub, sub_mul, sum_mul, sum_add_distrib, sum_sub_distrib]
      rw [swap]
      have h : (∑ i, ∑ j, A i j ^ 2 * (2 * a i * a j)) =
          2 * ∑ i, ∑ j, a i * a j * A i j ^ 2 := by
        simp only [mul_sum]
        exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
      rw [h]
      ring
omit [DecidableEq ι] in
/-- Comparison for every Hermite degree at least two. No matrix
positivity or determinantal representation is needed for this step. -/
theorem higher (θ a : ι → ℝ) (r : ι → ι → ℝ)
    (hθ : ∀ i, 0 ≤ θ i) (hr : ∀ i j, |r i j| ≤ 1)
    {k : ℕ} (hk : 2 ≤ k) :
    (∑ i, θ i * |a i|^2) - (∑ i, ∑ j, θ i * θ j * r i j^2 * |a i| * |a j|) ≤
    (∑ i, θ i * a i^2) - (∑ i, ∑ j, θ i * θ j * r i j^k * a i * a j) := by
  simp only [sq_abs]
  refine sub_le_sub_left (sum_le_sum fun i _ => sum_le_sum fun j _ => ?_) _
  have hpow := pow_le_pow_of_le_one (abs_nonneg (r i j)) (hr i j) hk
  rw [sq_abs] at hpow
  apply le_trans (le_abs_self _)
  simp only [abs_mul, abs_pow, abs_of_nonneg (hθ i), abs_of_nonneg (hθ j)]
  exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left hpow (mul_nonneg (hθ i) (hθ j)))
    (abs_nonneg _)) (abs_nonneg _)

end ForestVariance
#print axioms ForestVariance.higher
#print axioms ForestVariance.variance
