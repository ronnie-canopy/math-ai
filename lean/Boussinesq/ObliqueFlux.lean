import Mathlib

/-! #321. The flux pairing of the dominant and paired roots is
(2a²,-6ab) in real coordinates. The oscillatory root has flux -(a²+9b²).
The continuation to the real-energy edge is outside Lean. -/
namespace Boussinesq.ObliqueFlux

theorem quadratic (a b x y u v : ℝ) (ha : 0 < a)
    (flux : (a^2 + 9*b^2)*(u^2 + v^2) = 2*(2*a^2*x + 6*a*b*y)) :
    (u^2 + v^2)^2 ≤ 16*(x^2 + y^2) := by
  have hp : 0 < (a^2 + 9*b^2)^2 := by positivity
  apply le_of_mul_le_mul_left _ hp
  have hs : 0 ≤ 16*a^2*(3*b*x-a*y)^2 +
      144*b^2*(a^2+9*b^2)*(x^2+y^2) := by positivity
  have he := congrArg (fun t : ℝ => t^2) flux
  linarith only [hs, he]

/-- Product rule for the propagated row applied to a difference vector. -/
theorem row (a b c d l u v rate : ℂ) :
    ((a-d)*l-b+l^2*c)*v + (a*u+b*v-rate*u) + l*(c*u+d*v-rate*v) =
    (a+l*c-rate)*(u+l*v) := by
  ring

/-- Absorb a small perturbation of the null flux at the real-energy edge.
Here U and V bound the squared sizes and e bounds the error. -/
theorem absorb (U V e : ℝ) (hU : U ≤ V / 4 + e)
    (hV : 3*V ≤ U + V + e) (he : 0 ≤ e) : U + V ≤ 3*e := by
  linarith

end Boussinesq.ObliqueFlux
