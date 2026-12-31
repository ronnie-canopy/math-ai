import Mathlib

/-! IX.6.3. Affine phase reconstruction and the speed constraint.
The complex column equation and the compactness argument are outside Lean. -/
namespace Boussinesq.ScalarPhase

theorem speed (b y l : ℝ) (hy : 2*y = b*l) :
    (-b^2/2 + 3*y^2/2) + b^2/2 = b^2/2 * (3*l^2/4) := by
  rw [show y = b*l/2 by linarith]
  ring

theorem arc (l : ℝ) :
    let d := 3*l^2/4 - 1
    let mr := 1-l^2/4 + d/2
    let mi := l+d*l/4
    2*mr = 1+l^2/4 ∧ (d+1)*mr - l/2*mi = 0 := by
  dsimp
  constructor <;> ring

theorem tail {h p q : ℝ} (hh : 0 < h)
    (cost : 3 * p^2 ≤ 4 * h * q) :
    3/4 * (p/h)^2 * h ≤ q := by
  field_simp
  nlinarith

end Boussinesq.ScalarPhase
