import Mathlib

/-! Fixed support, #313. The three endpoint functionals and the trial
in the scaled Riccati equation. The analytic minimization is separate. -/
namespace Boussinesq.FixedCost

theorem momentRank (b : ℝ) :
    0 < Matrix.det (!![1, 0, b/2; 0, 1, -1; b/2, -1, (b^2+4)/3] : Matrix (Fin 3) (Fin 3) ℝ) := by
  rw [Matrix.det_fin_three]
  simp
  nlinarith [sq_nonneg b]

theorem trial (a b r L : ℝ) (ha : a^2 = 3*b^2) :
    let q := 4*a + L*(a^2-r^2)
    let p := 2*a*b + 2*L*b*(a^2-r^2)
    let h := 2*r*b;
    -q/2 + L*(3*b^2-r^2)/2 = -2*a ∧ L*(h-2*r*b) = 0 ∧
      -p-q*b/2 - L*(-8*b^3+r*h+b*(r^2+b^2)/2) = -4*a*b := by
  dsimp
  rw [ha]
  constructor
  · ring
  constructor <;> ring

/-- After removing the means, x = a²(t(1-t)-1/6).
The last term integrates to the gain over the explicit trial. -/
theorem squareGain (b x u v : ℝ) :
    u^2 + v^2 + 2*x*(4*u + 8*b*v) - 2*x*(4*u + 2*b*(b*u + 2*v)) =
      (u - 2*b^2*x)^2 + (v + 4*b*x)^2 - 4*b^2*(b^2 + 4)*x^2 := by
  ring

theorem strictGain (a b : ℝ) (ha : 0 < a) (hb : b ≠ 0) :
    0 < a^4*b^2*(b^2+4)/45 := by
  positivity

end Boussinesq.FixedCost
