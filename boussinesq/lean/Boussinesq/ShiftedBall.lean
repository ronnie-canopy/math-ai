import Mathlib

/-! #297. Complete the square for the shifted resolvent. In a complex Hilbert
space take the underlying real inner product. For an input x, put a = D x,
b = T* x, y = Z a, c = T y, d = D y. The assumptions are the two isometries
for D² = I - T*T = I - TT*, commutation, and y = Y (a - c) with Y contractive. -/
namespace Boussinesq.ShiftedBall

open scoped RealInnerProductSpace

theorem contraction {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (x a b y c d : E) (hx : ‖a‖^2 + ‖b‖^2 = ‖x‖^2)
    (hy : ‖c‖^2 + ‖d‖^2 = ‖y‖^2)
    (cross : ⟪d, b⟫ = ⟪a, c⟫) (small : ‖y‖ ≤ ‖a - c‖) :
    ‖d + b‖ ≤ ‖x‖ := by
  have h := pow_le_pow_left₀ (norm_nonneg y) small 2
  rw [norm_sub_sq_real] at h
  have hs : ‖d + b‖^2 ≤ ‖x‖^2 := by
    rw [norm_add_sq_real]
    linarith
  nlinarith [norm_nonneg x, norm_nonneg (d+b)]

end Boussinesq.ShiftedBall
