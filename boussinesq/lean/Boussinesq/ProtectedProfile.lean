import Mathlib

/-! #302. Wronskian jet inversion and the reconstruction identity in X.5.1.
The variables a,b,c,d represent products, with b and c differentiated on one side. -/
namespace Boussinesq.ProtectedProfile

theorem jets (a b c d v : ℝ) (h₀ : b-c = 0) (h₁ : a = 0)
    (h₂ : b+c = 0) (h₃ : 2*v*a+2*d = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 := by
  subst a
  exact ⟨rfl, by linarith, by linarith, by linarith⟩

theorem recovery (a b c d v : ℝ) (h : a*d = b*c) :
    2*a*(2*v*a+2*d) - (b+c)^2 + (b-c)^2 = 4*v*a^2 := by
  linear_combination 4 * h

end Boussinesq.ProtectedProfile
