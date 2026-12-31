import Boussinesq.Sharp

/-!
Differential and pairing identities for Parts I–III. The second factor v represents the
conjugate of a second wave, or of u on the diagonal. As in Sharp, it is an
independent field element. Positivity, integration and limits are external.
-/

namespace Boussinesq

variable {K : Type*} [Field K] (D : Derivation ℤ K K)

/-- Part I, eq:convexjet, with the two factors allowed to differ. -/
theorem convexity_mixed (q u v : K) :
    D (D (u * v)) = 3 * D u * D v - q * (u * v) + Bform D q u v := by
  unfold Bform
  simp only [Derivation.leibniz, smul_eq_mul, map_add]
  ring

/-- The diagonal version with the conjugate jet supplied as ub. -/
theorem convexity_jet (q u ub : K) :
    D (D (u * ub)) = 3 * (D u * D ub) - q * (u * ub) + Bform D q u ub := by
  rw [convexity_mixed D q]
  ring

/-- F from Part I, Theorem 5.4. -/
def velocityF (a u v : K) := D (u * v) - 3 * a * (u * v)

/-- Part I, eq:velsquare, first equality. -/
theorem velocity_square (q m a u v : K) (ha : 3 * (D a + a ^ 2) = -q - m) :
    D (velocityF D a u v) =
      Bform D q u v + 3 * (D u - a * u) * (D v - a * v) + m * (u * v) := by
  have h3 : D (3 : K) = 0 := by simpa using D.map_natCast 3
  unfold velocityF
  rw [map_sub, convexity_mixed D q]
  simp only [Derivation.leibniz, smul_eq_mul, h3]
  linear_combination -(u * v) * ha

/-- Part I, eq:velsquare, second equality. -/
theorem velocity_product (a u v : K) :
    D (u * v) = 3 * (v * (D u - a * u) + u * (D v - a * v)) - 2 * velocityF D a u v := by
  unfold velocityF
  simp only [Derivation.leibniz, smul_eq_mul]
  ring

/-- The square used to integrate (Y/t)' towards either end. -/
theorem velocity_quotient (a u v t : K) (ht : D t = 1) (ht0 : t ≠ 0) :
    D ((u * v) / t) =
      9 * (D u - a * u) * (D v - a * v)
        - (3 * (D u - a * u) - u / t) * (3 * (D v - a * v) - v / t)
        - 2 * velocityF D a u v / t := by
  unfold velocityF
  simp only [Derivation.leibniz_div, Derivation.leibniz, smul_eq_mul, ht]
  field_simp
  ring

/-- Part II after Proposition 4.2, before integrating out the total derivative. -/
theorem velocity_cutoff (q η u v : K) :
    3 * D (η * u) * D (η * v) - q * η ^ 2 * (u * v) =
      (2 * D η ^ 2 - η * D (D η)) * (u * v) - η ^ 2 * Bform D q u v
        + D (η * D η * (u * v) + η ^ 2 * D (u * v)) := by
  unfold Bform
  simp only [map_add, Derivation.leibniz, Derivation.leibniz_pow, smul_eq_mul,
    nsmul_eq_mul, Nat.cast_ofNat]
  ring

/-- III.4.7, Step 2. Conjugation commutes with the spatial derivative
and fixes the logarithmic derivative of the positive ground solution. -/
theorem velocity_polarized [StarRing K] (q m a u v : K)
    (ha : 3 * (D a + a ^ 2) = -q - m) (haReal : star a = a)
    (hstar : ∀ x, D (star x) = star (D x)) :
    D (velocityF D a u (star v)) = Bform D q u (star v) + m * (u * star v)
      + 3 * (D u - a * u) * star (D v - a * v) := by
  rw [velocity_square D q m a u (star v) ha, hstar v, star_sub, star_mul, haReal]
  ring

/-- I.5.4. The logarithmic derivative of a nonzero gauge solution
satisfies the Riccati identity, even for a variable coefficient g. -/
theorem velocity_riccati (q g w : K) (hw : w ≠ 0)
    (heq : -3 * D (D w) - q * w = g * w) :
    3 * (D (D w / w) + (D w / w) ^ 2) = -q - g := by
  let a := D w / w
  have h : a * w = D w := div_mul_cancel₀ _ hw
  have hd := congrArg D h
  simp only [Derivation.leibniz, smul_eq_mul] at hd
  change 3 * (D a + a ^ 2) = -q - g
  apply mul_right_cancel₀ hw
  linear_combination 3 * hd - heq + 3 * a * h

/-- I.5.4, eq:velsquare, starting with the gauge equation.
Products with star represent squared absolute values. -/
theorem velocity_gauge [StarRing K] (q g w u : K) (hw : w ≠ 0)
    (heq : -3 * D (D w) - q * w = g * w) (hwReal : star w = w)
    (hstar : ∀ x, D (star x) = star (D x)) :
    D (velocityF D (D w / w) u (star u)) =
      Bform D q u (star u)
        + 3 * ((D u - D w / w * u) * star (D u - D w / w * u))
        + g * (u * star u) := by
  have ha : star (D w / w) = D w / w := by
    rw [star_div₀, ← hstar w, hwReal]
  rw [velocity_polarized D q g (D w / w) u u (velocity_riccati D q g w hw heq) ha hstar]
  ring

open ComplexConjugate

/-- The pairing of normalized modified jets (1,r,α) at the base point. -/
def normalizedPair (r₁ α₁ r₂ α₂ : ℂ) : ℂ :=
  α₁ + conj α₂ - r₁ * conj r₂

/-- III.4.7, Step 3. This orientation takes the base energy first.
Only the first diagonal pairing has to vanish. -/
theorem velocity_pair_delta (r₁ α₁ r₂ α₂ : ℂ) (h₁ : normalizedPair r₁ α₁ r₁ α₁ = 0) :
    normalizedPair r₁ α₁ r₂ α₂ = conj (α₂ - α₁ - conj r₁ * (r₂ - r₁)) := by
  unfold normalizedPair at *
  simp only [map_sub, map_mul, Complex.conj_conj]
  linear_combination h₁

/-- The real-part identity for two null jets, with increments from 1 to 2. -/
theorem velocity_pair_real (r₁ α₁ r₂ α₂ : ℂ)
    (h₁ : normalizedPair r₁ α₁ r₁ α₁ = 0) (h₂ : normalizedPair r₂ α₂ r₂ α₂ = 0) :
    0 = 2 * (α₂ - α₁ - conj r₁ * (r₂ - r₁)).re - ‖r₂ - r₁‖ ^ 2 := by
  unfold normalizedPair at *
  apply Complex.ofReal_injective
  rw [← Complex.normSq_eq_norm_sq, Complex.ofReal_zero, Complex.ofReal_sub,
    ← Complex.add_conj, ← Complex.mul_conj]
  simp only [map_sub, map_mul, Complex.conj_conj]
  linear_combination h₁ - h₂

/-- A bound on the mixed pairing controls the squared slope difference. -/
theorem velocity_pair_bound (r₁ α₁ r₂ α₂ : ℂ)
    (h₁ : normalizedPair r₁ α₁ r₁ α₁ = 0) (h₂ : normalizedPair r₂ α₂ r₂ α₂ = 0) :
    ‖r₂ - r₁‖ ^ 2 ≤ 2 * ‖normalizedPair r₁ α₁ r₂ α₂‖ := by
  have h := Complex.re_le_norm (normalizedPair r₁ α₁ r₂ α₂)
  rw [velocity_pair_delta r₁ α₁ r₂ α₂ h₁, Complex.conj_re] at h
  rw [velocity_pair_delta r₁ α₁ r₂ α₂ h₁]
  linarith [velocity_pair_real r₁ α₁ r₂ α₂ h₁ h₂]

end Boussinesq
