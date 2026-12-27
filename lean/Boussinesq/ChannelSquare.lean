import Mathlib

/-! Scalar identity behind the simultaneous packet obstruction in #223.
Here b + i c is the off-diagonal entry of a traceless Hermitian matrix. -/
namespace Boussinesq.ChannelSquare

theorem centered_norm (a b c x y u v : ℝ) :
    (a*x+b*u-c*v)^2 + (a*y+b*v+c*u)^2 +
    (b*x+c*y-a*u)^2 + (b*y-c*x-a*v)^2 =
    (a^2+b^2+c^2)*(x^2+y^2+u^2+v^2) := by ring

theorem mixed_norm (d p b c : ℝ) (h : b^2+c^2 = p*(1-p)) :
    (d*p)^2 + (d*b)^2 + (d*c)^2 = d^2*p := by
  calc
    _ = d^2*(p^2+(b^2+c^2)) := by ring
    _ = _ := by rw [h]; ring

end Boussinesq.ChannelSquare
