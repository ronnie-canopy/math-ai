import Mathlib

/-! #303. Exact entries of two pulses around a free flight of length t.
The errors a,b,c are bounded as t tends to zero. -/
namespace Boussinesq.ShortTransfer

theorem pulses (r t a b c : ℝ) (hr : r ≠ 0) (ht : t ≠ 0) :
    let u := (r-1)/t
    let v := (1/r-1)/t
    let d := 1+a*t^2
    let f := t+b*t^3
    (d+f*u = r + t^2*(a+b*(r-1))) ∧
    (d+v*f = 1/r+t^2*(a+b*(1/r-1))) ∧
    (v*(d+f*u)+c*t+d*u = t*((1/r-1)*(a+b*(r-1))+c+a*(r-1))) := by
  dsimp
  constructor
  · field_simp
    ring
  constructor <;> field_simp <;> ring

end Boussinesq.ShortTransfer
