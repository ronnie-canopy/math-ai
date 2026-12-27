import Mathlib

/-! #320. Endpoint transfer bounds and the exceptional oblique polarization.
The interpolation lemma and analytic estimates are separate. -/
namespace Boussinesq.CubicSamples

theorem rate (depth slow fast δ : ℝ)
    (forward : δ ≤ -(depth * slow)) (back : -(depth * fast) ≤ δ) :
    depth * slow ≤ -δ ∧ -δ ≤ depth * fast ∧
      (slow = fast → -δ = depth * slow) := by
  refine ⟨by linarith, by linarith, ?_⟩
  intro he
  rw [he] at forward ⊢
  linarith

theorem cancellation (y : ℂ) (hy : y^2 = -3) :
    (1 - (-1 + y)/2) * (1/2 + y/6) = 1 ∧
    (1 - (-1 - y)/2) * (1/2 + y/6) = 1/2 + y/2 := by
  constructor
  · linear_combination -hy / 12
  · linear_combination hy / 12

end Boussinesq.CubicSamples
