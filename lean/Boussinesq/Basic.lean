import Mathlib

/-!
# Double commutation: the identity behind the unitarity of `U` (Part V, Section 3)

Part V, proof of Theorem 3.1, equation (eq:sharp2), first identity. Let `f`, `u`, `v`, `X`, `Y`
be differentiable functions `ℝ → ℂ` and `τ` a differentiable function `ℝ → ℝ` with
`τ' = -|f|²`, `X' = -conj f * u`, `Y' = -conj f * v`, and `τ ≠ 0`. With
`u♯ = u - f X / τ`, `v♯ = v - f Y / τ`,
  `(X * conj Y / τ)' = u♯ * conj v♯ - u * conj v`.
In the paper `X = X_u`, `Y = X_v` come from the Lagrange identity, and the identity gives the
unitarity of `U` (Theorem 3.1(i), Proposition 3.2); Theorem 3.7 uses it again. No property of
the differential equation is used: the identity holds for arbitrary functions.
-/

open Complex ComplexConjugate

namespace Boussinesq

/-- The pointwise algebra: the derivative of `X * conj Y / τ` by the quotient rule, with the given
derivatives inserted, equals `u♯ * conj v♯ - u * conj v`. -/
theorem sharp2_algebra (u v f X Y : ℂ) (τ : ℝ) (hτ : τ ≠ 0) :
    ((-(conj f * u)) * conj Y + X * conj (-(conj f * v))) / (τ : ℂ)
        - X * conj Y * ((-(‖f‖ ^ 2) : ℝ) : ℂ) / (τ : ℂ) ^ 2
      = (u - f * X / τ) * conj (v - f * Y / τ) - u * conj v := by
  have hτ' : (τ : ℂ) ≠ 0 := by exact_mod_cast hτ
  have hn : ((‖f‖ ^ 2 : ℝ) : ℂ) = f * conj f := by
    rw [Complex.mul_conj, Complex.sq_norm]
  simp only [map_sub, map_mul, map_div₀, map_neg, Complex.conj_conj, Complex.conj_ofReal,
    Complex.ofReal_neg, hn]
  field_simp
  ring

/-- (eq:sharp2), first identity, as a statement about derivatives. -/
theorem sharp2 (u v f X Y : ℝ → ℂ) (τ : ℝ → ℝ) (x : ℝ)
    (hτ : HasDerivAt τ (-(‖f x‖ ^ 2)) x) (hX : HasDerivAt X (-(conj (f x) * u x)) x)
    (hY : HasDerivAt Y (-(conj (f x) * v x)) x) (hτ0 : τ x ≠ 0) :
    HasDerivAt (fun t => X t * conj (Y t) / (τ t : ℂ))
      ((u x - f x * X x / τ x) * conj (v x - f x * Y x / τ x) - u x * conj (v x)) x := by
  have hYc : HasDerivAt (fun t => conj (Y t)) (conj (-(conj (f x) * v x))) x := hY.star
  have hτc : HasDerivAt (fun t => (τ t : ℂ)) ((-(‖f x‖ ^ 2) : ℝ) : ℂ) x := hτ.ofReal_comp
  have hτ0' : (τ x : ℂ) ≠ 0 := by exact_mod_cast hτ0
  refine ((hX.mul hYc).div hτc hτ0').congr_deriv ?_
  rw [← sharp2_algebra (u x) (v x) (f x) (X x) (Y x) (τ x) hτ0]
  simp only [Pi.mul_apply]
  field_simp

/-- The factor of the proof of Theorem 3.7 (left asymptotics after one insertion):
`1 - (r_i + conj r_i) / (r_j + conj r_i) = (r_j - r_i) / (r_j + conj r_i)`. -/
theorem left_factor (ri rj : ℂ) (h : rj + conj ri ≠ 0) :
    1 - (ri + conj ri) / (rj + conj ri) = (rj - ri) / (rj + conj ri) := by
  field_simp
  ring

/-- The null-vector lemma used in Theorems 3.6 and 3.7: for the Lagrange form
`B₀(v, w) = v₃ conj w₁ - v₂ conj w₂ + v₁ conj w₃`, a null jet with `v₁ = 0` has `v₂ = 0`. -/
theorem null_jet (v₁ v₂ v₃ : ℂ) (hB : v₃ * conj v₁ - v₂ * conj v₂ + v₁ * conj v₃ = 0)
    (h1 : v₁ = 0) : v₂ = 0 := by
  subst h1
  simp only [map_zero, mul_zero, zero_sub, zero_mul, add_zero, neg_eq_zero] at hB
  rw [Complex.mul_conj] at hB
  exact_mod_cast Complex.normSq_eq_zero.mp (by exact_mod_cast hB)

end Boussinesq
