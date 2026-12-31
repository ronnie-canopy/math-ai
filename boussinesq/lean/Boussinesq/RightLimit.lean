import Mathlib

/-! Scalar iteration in the graph diameter estimate of #220.
The jet and observability inequalities are hypotheses. -/
namespace Boussinesq.RightLimit

theorem growth (F : ℕ → ℝ) {c u : ℝ} (hc : 0 < c)
    (first : c*u^2 ≤ F 1) (step : ∀ j, (1+c)*F j ≤ F (j+1)) (m : ℕ) :
    c*(1+c)^m*u^2 ≤ F (m+1) := by
  induction m with
  | zero => simpa using first
  | succ m ih =>
    refine le_trans ?_ (step (m+1))
    rw [pow_succ]
    exact le_trans (le_of_eq (by ring)) (mul_le_mul_of_nonneg_left ih (by positivity))

theorem diameter {d u v b : ℝ} (hb : 0 < b) (hu : b*u^2 ≤ 1)
    (hv : b*v^2 ≤ 1) (hd : d^2 ≤ (u+v)^2) : b*d^2 ≤ 4 := by
  calc
    b*d^2 ≤ b*(2*u^2+2*v^2) := by
      apply mul_le_mul_of_nonneg_left _ hb.le
      nlinarith [sq_nonneg (u-v)]
    _ ≤ 4 := by linarith

end Boussinesq.RightLimit
