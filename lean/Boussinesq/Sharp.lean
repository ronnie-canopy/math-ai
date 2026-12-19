import Mathlib

/-!
# Double commutation: the transformation identity (eq:sharp), Part V, proof of Theorem 3.1

Part V writes `H = i L₃`, `L₃ u = u''' + q₁ u' + ½ q₁' u + q₀ u` with `q₀ = i p`, `q₁`, `p` real. For
`f` with `H f = λ₀ f`, `τ' = -|f|²`, `τ = -B(f,f)/(2ν)` (`λ₀ = μ + iν`) and `Y' = -conj f · g`,
(eq:sharp) says
  `H♯ (g - f Y / τ) = H g - (f / τ) (conj λ₀ · Y - i B(g, f))`,
where `H♯` has the coefficients `q₁♯ = q₁ + 3 (log τ)''`, `p♯ = p - 3 (Im (f' conj f) / τ)'`.

Divided by `i`, and with `z₀ = -i λ₀`, this is the identity below for `L₃`, in which `i` no longer
appears: `q₀♯ = q₀ - (3/2) ((f' f̄ - f f̄') / τ)'`, `L f = z₀ f`, and the conjugate equation for
`f̄` uses `conj q₀ = -q₀` (that is, `p` real). The normalization of `τ` becomes
`B(f, f̄) = -(z₀ + conj z₀) τ`.

We prove it in an arbitrary differential field `(K, D)` of characteristic zero, with `f̄` an
independent element: no analysis is used, only the Leibniz rule. The conjugate equation for `f̄`
is not needed (only `f̄`, `f̄'`, `f̄''` occur); `f̄` enters through `τ' = -f f̄`, `Y' = -f̄ g` and the
normalization of `τ`. The kernel checks the field identity below. To apply it to smooth
functions at a point with τ ≠ 0, take their formal Taylor series there in the differential
field ℂ((X)) with derivation d/dX. The Taylor map preserves products and differentiation,
and the series for τ is a unit in ℂ[[X]]. Taking constant terms gives the pointwise result.
This last application is a mathematical argument outside the Lean proof.
-/

namespace Boussinesq

variable {K : Type*} [Field K] [CharZero K]

/-- `L₃ u = u''' + q₁ u' + ½ q₁' u + q₀ u` in a differential field. -/
def Lop (D : Derivation ℤ K K) (q₁ q₀ u : K) : K :=
  D (D (D u)) + q₁ * D u + D q₁ * u / 2 + q₀ * u

/-- The Lagrange form `B(u, v) = u'' v̄ - u' v̄' + u v̄'' + q₁ u v̄`, with `v̄` given as an element. -/
def Bform (D : Derivation ℤ K K) (q₁ u vbar : K) : K :=
  D (D u) * vbar - D u * D vbar + u * D (D vbar) + q₁ * u * vbar

/-- (eq:sharp) of Part V, divided by `i`. -/
theorem sharp (D : Derivation ℤ K K) (f fb g Y τ q₁ q₀ z₀ z₀b : K)
    (hf : D (D (D f)) = z₀ * f - q₁ * D f - D q₁ * f / 2 - q₀ * f)
    (hτ : D τ = -(f * fb)) (hY : D Y = -(fb * g))
    (hB : Bform D q₁ f fb = -((z₀ + z₀b) * τ)) (hτ0 : τ ≠ 0) :
    Lop D (q₁ + 3 * D (D τ / τ)) (q₀ - 3 / 2 * D ((D f * fb - f * D fb) / τ)) (g - f * Y / τ)
      = Lop D q₁ q₀ g + f / τ * (z₀b * Y + Bform D q₁ g fb) := by
  have h2 : D (2 : K) = 0 := by simpa using D.map_natCast 2
  have h3 : D (3 : K) = 0 := by simpa using D.map_natCast 3
  unfold Lop Bform at *
  linear_combination (norm := skip) (-(Y * f / τ ^ 2)) * hB
  simp only [map_add, map_sub, map_neg, Derivation.leibniz, Derivation.leibniz_div, Derivation.leibniz_pow,
    Derivation.leibniz_inv, smul_eq_mul, nsmul_eq_mul, Nat.cast_ofNat, hf, hτ, hY, h2, h3]
  field_simp
  ring_nf
  field_simp
  ring

end Boussinesq
