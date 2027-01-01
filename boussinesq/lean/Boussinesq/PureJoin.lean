import Mathlib

/-!
Paper X, Theorem 4.1. Bounds for the real coordinates of a unit vector when a denominator is small, and the corresponding gap
for contractions. The transfer derivative and the probability estimate are on paper, see notes/pure-join.md.
-/

namespace Boussinesq.PureJoin

/-- In a unitary frame u = (r,0), v = (a+ib,c+id), a small denominator
confines the phase and the two transverse coordinates at different scales. -/
theorem cap {r a b c d t : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1)
    (hv : a^2+b^2+c^2+d^2 ≤ 1) (ht : t < 1/2)
    (small : (1-r*a)^2+(r*b)^2 ≤ t^2) (ht0 : 0 ≤ t) :
    |b| ≤ 2*t ∧ c^2+d^2 ≤ 2*t := by
  have ha : a ≤ 1 := by nlinarith [sq_nonneg b, sq_nonneg c, sq_nonneg d, sq_nonneg (a-1)]
  have h : 1-r*a ≤ t := by
    by_contra! hn
    nlinarith [sq_nonneg (r*b)]
  have half : 1/2 ≤ r := by nlinarith
  have hb : |r*b| ≤ t := by
    rw [abs_le]
    constructor <;> nlinarith [sq_nonneg (1-r*a)]
  rw [abs_mul, abs_of_nonneg hr] at hb
  have ha0 : 0 ≤ a := by
    by_contra! neg
    nlinarith
  constructor
  · nlinarith [abs_nonneg b]
  · nlinarith [sq_nonneg (a-1), sq_nonneg b]

end Boussinesq.PureJoin

namespace Boussinesq.PureJoin

open scoped InnerProductSpace

/-- Apply to the lifted vector in the Schur
complement. The bound is independent of the dimension of the kernel. -/
theorem contraction_gap {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F] [CompleteSpace E] [CompleteSpace F]
    (X Y : E →L[ℂ] F) (a : E) (hx : ‖X a‖ ≤ ‖a‖) (hy : ‖Y a‖ ≤ ‖a‖) :
    ‖X a - Y a‖ ^ 2 ≤
      2 * (⟪a - (ContinuousLinearMap.adjoint Y) (X a), a⟫_ℂ).re := by
  rw [norm_sub_sq (𝕜 := ℂ), inner_sub_left, ContinuousLinearMap.adjoint_inner_left,
    Complex.sub_re]
  have hs : (⟪a, a⟫_ℂ).re = ‖a‖ ^ 2 := inner_self_eq_norm_sq (𝕜 := ℂ) a
  rw [hs]
  simp only [RCLike.re_to_complex]
  nlinarith [norm_nonneg (X a), norm_nonneg (Y a)]

end Boussinesq.PureJoin
