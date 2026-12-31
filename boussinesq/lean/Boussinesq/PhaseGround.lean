import Mathlib

/-! Algebra for notes/simon-phase.md. The Riccati equation and integration
by parts are external. The boundary term is retained in the identity. -/
namespace Boussinesq.PhaseGround

theorem polynomial (t c : ℝ) :
    (2*t+c)*(6*(2*t+c)) + t*(t+c)*12 = 6*(6*t*(t+c)+c^2) := by
  ring

theorem split (p r u v : ℝ) :
    p*v^2+6*u^2 = p*(v-r*u)^2 + ((6-p*r^2)*u^2+2*p*r*u*v) := by
  ring

theorem dual (t μ : ℝ) (h : μ ≠ 0) :
    let x := 1+(t-1)/μ
    t*(t+μ-1) = μ^2*x*(x+1/μ-1) := by
  dsimp
  field_simp
  ring

end Boussinesq.PhaseGround
