import Mathlib

/-! Scalar localization inequalities for the Poisson integral in #234. -/
namespace Boussinesq.UpperExponent

/-- Compare the tail at two heights. -/
theorem poisson_tail {x y r : ℝ} (hy : 0 < y) (hr : 0 < r) (hx : r^2 ≤ x^2) :
    y / (x^2 + y^2) ≤ (2*y/r) * (r / (x^2 + r^2)) := by
  rw [div_mul_div_comm]
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  have h : x^2 + r^2 ≤ 2 * (x^2 + y^2) := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h (mul_pos hy hr).le]

/-- Local mass after bounding the outer Poisson contribution. -/
theorem local_mass {m F tail y A : ℝ} (hy : 0 < y)
    (lower : A ≤ F) (split : F ≤ m/y + tail) (small : tail ≤ A/2) :
    A*y/2 ≤ m := by
  have h : A/2 ≤ m/y := by linarith
  linarith [(le_div_iff₀ hy).mp h]

end Boussinesq.UpperExponent

namespace Boussinesq.UpperExponent

/-- In #233, g i tests the direct mean at L / 2^i on the flux-dual
vector. The inverse means are compared only at the two endpoints. -/
theorem shells (g : ℕ → ℝ) {δ : ℝ} (hd : δ ≤ 1) (j : ℕ)
    (step : ∀ i < j, g (i+1) ≤ 2 * (1-δ) * g i) :
    g j / 2^j ≤ (1-δ)^j * g 0 := by
  have h : g j ≤ (2*(1-δ))^j * g 0 := by
    induction j with
    | zero => simp
    | succ j ih =>
        have hj := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
        have hp : 0 ≤ 2*(1-δ) := mul_nonneg (by norm_num) (sub_nonneg.mpr hd)
        refine (step j (Nat.lt_succ_self j)).trans ?_
        rw [pow_succ', mul_assoc (2*(1-δ)) _ (g 0)]
        exact mul_le_mul_of_nonneg_left hj hp
  rw [mul_pow, mul_assoc] at h
  rw [div_le_iff₀ (by positivity), mul_comm _ ((2:ℝ)^j)]
  exact h

/-- Transfer the dyadic estimate to inverse means without iterating
the constants from the two endpoint comparisons. -/
theorem inverseShells (g : ℕ → ℝ) {δ C K start finish : ℝ}
    (hd : δ ≤ 1) (hc : 0 ≤ C) (j : ℕ)
    (step : ∀ i < j, g (i+1) ≤ 2 * (1-δ) * g i)
    (atSmall : finish ≤ C * g j) (atLarge : g 0 ≤ K * start) :
    finish / 2^j ≤ C*K*(1-δ)^j * start := by
  have scale : 0 ≤ (1-δ)^j := pow_nonneg (sub_nonneg.mpr hd) j
  calc
    finish / 2^j ≤ (C * g j) / 2^j :=
      div_le_div_of_nonneg_right atSmall (by positivity)
    _ = C * (g j / 2^j) := by ring
    _ ≤ C * ((1-δ)^j * g 0) :=
      mul_le_mul_of_nonneg_left (shells g hd j step) hc
    _ ≤ C * ((1-δ)^j * (K * start)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left atLarge scale) hc
    _ = C*K*(1-δ)^j * start := by ring

end Boussinesq.UpperExponent

namespace Boussinesq.UpperExponent

/-- Finite window in #233 (6). A and B are the Poisson integrals
at the two heights. The terminal comparison cost K is paid once. -/
theorem windowTail (g : ℕ → ℝ) {δ C K A B tail : ℝ}
    (hd : δ ≤ 1) (hc : 0 ≤ C) (hb : 0 ≤ B) (j : ℕ)
    (step : ∀ i < j, g (i+1) ≤ 2 * (1-δ) * g i)
    (outer : tail ≤ 2 * (A / 2^j))
    (small : A ≤ C * g j) (large : g 0 ≤ K * B)
    (budget : 2 * (C*K*(1-δ)^j) ≤ 1/2) : tail ≤ B/2 := by
  have h := inverseShells g hd hc j step small large
  have bound := mul_le_mul_of_nonneg_right budget hb
  linarith only [outer, h, bound]

end Boussinesq.UpperExponent

namespace Boussinesq.UpperExponent

/-- The initial weighted resolvent is measured against the unweighted
resolvent of the same source. Subsequent powers cost a factor two. -/
theorem weightedPowers (u : ℕ → ℝ) {base : ℝ}
    (first : u 0 ≤ base + u 0 / 2)
    (step : ∀ i, u (i+1) ≤ u i + u (i+1) / 2) (j : ℕ) :
    u j ≤ 2^(j+1) * base := by
  induction j with
  | zero => norm_num; linarith
  | succ j ih =>
    rw [pow_succ _ (j+1)]
    linarith [step j]

/-- Recover the mass after spatial and high frequency errors.
Here b is the inverse Gram quadratic form, p the projected norm
and w the norm of the spatially truncated solution. -/
theorem filteredMass {b p w R C spatial high : ℝ}
    (hb : 0 < b)
    (pair : b ≤ p*w + spatial + high)
    (errors : spatial + high ≤ b/2)
    (cutoff : w^2 ≤ C*R*b) :
    b ≤ 4*C*R*p^2 := by
  have h : b/2 ≤ p*w := by linarith
  have hsq := pow_le_pow_left₀ (by positivity : 0 ≤ b/2) h 2
  have hcut := mul_le_mul_of_nonneg_left cutoff (sq_nonneg p)
  apply le_of_mul_le_mul_right _ hb
  nlinarith only [hsq, hcut]

end Boussinesq.UpperExponent

namespace Boussinesq.UpperExponent

/-- A bounded remainder in the difference of two logarithmic
resolvent norms gives a mass lower bound after removing the tail. -/
theorem criticalDifference {small large mainSmall mainLarge err tail mass factor : ℝ}
    (lo : mainLarge - err ≤ large) (hi : small ≤ mainSmall + err)
    (split : large - small ≤ factor * mass + tail)
    (surplus : 2*err + tail + 1 ≤ mainLarge - mainSmall) :
    1 ≤ factor * mass := by
  linarith

/-- The variational penalty absorbs the linear error from a forced jet. -/
theorem criticalPenalty {norm main C L residual : ℝ}
    (lo : main - C * L * residual ≤ norm) :
    main - C^2/4 ≤ norm + L^2 * residual^2 := by
  nlinarith [sq_nonneg (L*residual - C/2)]

end Boussinesq.UpperExponent

namespace Boussinesq.UpperExponent

/-- Combine a smaller-radius bound for the slowest channel with the
induction bound for all faster channels at the original radius. -/
theorem separatedChannels {x y total A B C ε : ℝ}
    (hx : 0 ≤ x) (he : 0 ≤ ε)
    (slow : x ≤ A*total + ε*y) (fast : y ≤ B*(total+C*x))
    (gap : ε*B*C ≤ 1/2) : x ≤ 2*(A+ε*B)*total := by
  have h₁ := mul_le_mul_of_nonneg_left fast he
  have h₂ := mul_le_mul_of_nonneg_right gap hx
  nlinarith only [h₁, h₂, slow]

end Boussinesq.UpperExponent

namespace Boussinesq.UpperExponent

/-- At x = (t/r)^2 the change in the Poisson weight on doubling r
controls the error in approximating the interval indicator. -/
theorem indicatorError {x : ℝ} (hx : 0 ≤ x) :
    |(if x ≤ 1 then (1 : ℝ) else 0) - 1/(1+x)| ≤
      (5/3) * (4/(4+x) - 1/(1+x)) := by
  split_ifs with h
  · rw [abs_of_nonneg (sub_nonneg.mpr (by
      rw [div_le_iff₀ (by positivity)]
      linarith))]
    field_simp
    nlinarith [mul_nonneg hx (sub_nonneg.mpr h)]
  · rw [zero_sub, abs_neg, abs_of_pos (by positivity)]
    field_simp
    linarith

/-- The reciprocal of a quantity with bounded additive error has
a quadratic error in the reciprocal scale. -/
theorem reciprocalBound {x y C : ℝ} (hx : 0 < x) (hy : x/2 ≤ y)
    (herr : |x-y| ≤ C) : |1/y - 1/x| ≤ 2*C/x^2 := by
  have ypos : 0 < y := by linarith
  have hc : 0 ≤ C := (abs_nonneg _).trans herr
  rw [div_sub_div _ _ ypos.ne' hx.ne', one_mul, mul_one, abs_div,
      abs_of_pos (mul_pos ypos hx)]
  apply le_trans (div_le_div_of_nonneg_right herr (by positivity))
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_left hy (mul_nonneg hc hx.le)]

end Boussinesq.UpperExponent
