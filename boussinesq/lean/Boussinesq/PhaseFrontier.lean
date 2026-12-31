import Mathlib

/-! Algebra for #213. Exponential factors and quadratic costs are inputs.
No Taylor remainder, minimization or interval certificate is formalized. -/
namespace Boussinesq.PhaseFrontier

theorem excess {p q r s c : ℝ} (hp : 0 ≤ p) (hq : 1 ≤ q)
    (hr : 1 ≤ r) (hs : 1 ≤ s) (hc : c ≤ 1) :
    p * (q-c) ≤ p*r * (q*s-c) := by
  have h : q ≤ q*s := le_mul_of_one_le_right (by linarith) hs
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left
    ((show q-c ≤ q*s-c by linarith).trans
      (le_mul_of_one_le_left (by linarith) hr)) hp

theorem quartic (b d v : ℝ) :
    (b^2/2 - ((b-d)^2/2 - (b-d)*(9/2*v^2) + 27/8*v^4)) =
    b*d-d^2/2+9/2*(b-d)*v^2-27/8*v^4 := by ring

theorem remainder (r L : ℝ) :
    -(L^2)/4 ≤ r^2-L*r := by nlinarith [sq_nonneg (r-L/2)]

end Boussinesq.PhaseFrontier
