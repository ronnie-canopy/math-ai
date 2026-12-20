import Mathlib

/-!
# Exact algebra in Part V, Theorems 2.8–2.10

* **V.2.8 (`thm:greenjets`), (eq:jetsum).** With `d = det(e₁ᵗ; e₁ᵗJ; e₁ᵗJ²)` and
  `d* = det(e₃, Je₃, J²e₃)`:
  `J₁₃((J²)₂₃ - (J²)₁₂) - (J²)₁₃(J₂₃ - J₁₂) = d + d*` for every `3 × 3` matrix (`jetsum`).
  For trace-free `J` the `(1,3)` entry of `adj(η - J)` is `J₁₃ η + (J²)₁₃` (`adj13`). If `U` has first
  row `(0,1,0)`, third column `(0,1,0)ᵗ` (ordinary jets), then `[U,K]₁₃ = K₂₃ - K₁₂` (`comm13`), which
  gives `N_x = K₂₃ - K₁₂` from `K_x = [U,K]`.
* **V.2.9 (`thm:ordinaryjets`).** The linear coefficients `αₙ, βₙ` obey `v_{n+2} = -v_{n+1} - vₙ/3`
  with `(α₁,β₁) = (-1/3,0)`, `(α₂,β₂) = (1/6,-1/3)`. Then `v_{n+6} = -vₙ/27`; `αₙ = 0` exactly when
  `n ≡ 4 (mod 6)` and `βₙ = 0` exactly when `n ≡ 1 (mod 6)`; consecutive rows are independent; and
  the two coefficients used in the even-genus cases are nonzero.
* **V.2.10 (`thm:manyfibres`).** The line `Z = -Rt` meets the quadric of the local limit where
  `(9R²/4 + c²)t² - 2cdt + 1 = 0` (using `d² - ρ² = 1`), a nonreal pair (`line_quadric`,
  `line_disc_neg`); the bound `√(ρ² - (ct-d)²)/t ≤ cρ` between the real branch values
  (`tangent_bound`); and `w³ - 3w - 2 = (w-2)(w+1)²` at the interior branch value `l = i√2`.

No `sorry`. Not formalized: the Riccati equation that produces the linear terms, and the analysis.
-/

namespace Boussinesq.PartV

open Matrix

section jets

variable {R : Type*} [CommRing R]

/-- `d = det(e₁ᵗ; e₁ᵗ J; e₁ᵗ J²)`. -/
def dRow (J : Matrix (Fin 3) (Fin 3) R) : R :=
  (!![1, 0, 0; J 0 0, J 0 1, J 0 2; (J * J) 0 0, (J * J) 0 1, (J * J) 0 2]).det

/-- `d* = det(e₃, J e₃, J² e₃)`. -/
def dCol (J : Matrix (Fin 3) (Fin 3) R) : R :=
  (!![0, J 0 2, (J * J) 0 2; 0, J 1 2, (J * J) 1 2; 1, J 2 2, (J * J) 2 2]).det

theorem jetsum (J : Matrix (Fin 3) (Fin 3) R) :
    J 0 2 * ((J * J) 1 2 - (J * J) 0 1) - (J * J) 0 2 * (J 1 2 - J 0 1) = dRow J + dCol J := by
  simp [dRow, dCol, Matrix.det_fin_three]
  ring

theorem adj13 (J : Matrix (Fin 3) (Fin 3) R) (η : R) (htr : J 0 0 + J 1 1 + J 2 2 = 0) :
    (adjugate (η • (1 : Matrix (Fin 3) (Fin 3) R) - J)) 0 2 = J 0 2 * η + (J * J) 0 2 := by
  have h22 : J 2 2 = -(J 0 0 + J 1 1) := by linear_combination htr
  simp [adjugate_fin_three, Matrix.mul_apply, Fin.sum_univ_three, h22]
  ring

theorem comm13 (K : Matrix (Fin 3) (Fin 3) R) (u0 u1 : R) :
    (!![0, 1, 0; 0, 0, 1; u0, u1, 0] * K - K * !![0, 1, 0; 0, 0, 1; u0, u1, 0]) 0 2 = K 1 2 - K 0 1 := by
  simp [Matrix.mul_apply, Fin.sum_univ_three, Matrix.vecMul, dotProduct]

end jets

section riccati

/-- The linear coefficient `αₙ` of `q^{(n-1)}` in `rₙ` (index shifted: `alpha n = α_{n+1}`). -/
def alpha : ℕ → ℚ
  | 0 => -1 / 3
  | 1 => 1 / 6
  | (n + 2) => -alpha (n + 1) - alpha n / 3

/-- The linear coefficient `βₙ` of `i p^{(n-2)}` in `rₙ` (`beta n = β_{n+1}`). -/
def beta : ℕ → ℚ
  | 0 => 0
  | 1 => -1 / 3
  | (n + 2) => -beta (n + 1) - beta n / 3

theorem alpha_six (n : ℕ) : alpha (n + 6) = -alpha n / 27 := by
  simp only [alpha]; ring

theorem beta_six (n : ℕ) : beta (n + 6) = -beta n / 27 := by
  simp only [beta]; ring

theorem alpha_block (k r : ℕ) : alpha (6 * k + r) = (-1 / 27 : ℚ) ^ k * alpha r := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show 6 * (k + 1) + r = (6 * k + r) + 6 by ring, alpha_six, ih, pow_succ]; ring

theorem beta_block (k r : ℕ) : beta (6 * k + r) = (-1 / 27 : ℚ) ^ k * beta r := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [show 6 * (k + 1) + r = (6 * k + r) + 6 by ring, beta_six, ih, pow_succ]; ring

/-- `α_{n+1} = 0` exactly when `n + 1 ≡ 4 (mod 6)`. -/
theorem alpha_eq_zero_iff (n : ℕ) : alpha n = 0 ↔ (n + 1) % 6 = 4 := by
  obtain ⟨k, r, hr, rfl⟩ : ∃ k r, r < 6 ∧ n = 6 * k + r :=
    ⟨n / 6, n % 6, Nat.mod_lt _ (by norm_num), (Nat.div_add_mod n 6).symm⟩
  rw [alpha_block]
  have hp : ((-1 / 27 : ℚ) ^ k) ≠ 0 := pow_ne_zero _ (by norm_num)
  rw [mul_eq_zero, or_iff_right hp]
  have hm : (6 * k + r + 1) % 6 = (r + 1) % 6 := by omega
  rw [hm]
  interval_cases r <;> norm_num [alpha]

/-- `β_{n+1} = 0` exactly when `n + 1 ≡ 1 (mod 6)`. -/
theorem beta_eq_zero_iff (n : ℕ) : beta n = 0 ↔ (n + 1) % 6 = 1 := by
  obtain ⟨k, r, hr, rfl⟩ : ∃ k r, r < 6 ∧ n = 6 * k + r :=
    ⟨n / 6, n % 6, Nat.mod_lt _ (by norm_num), (Nat.div_add_mod n 6).symm⟩
  rw [beta_block]
  have hp : ((-1 / 27 : ℚ) ^ k) ≠ 0 := pow_ne_zero _ (by norm_num)
  rw [mul_eq_zero, or_iff_right hp]
  have hm : (6 * k + r + 1) % 6 = (r + 1) % 6 := by omega
  rw [hm]
  interval_cases r <;> norm_num [beta]

/-- Consecutive rows `(αₙ, βₙ)`, `(α_{n+1}, β_{n+1})` are independent: the determinant is
`(1/3)^n` times the first one, `1/9`. -/
theorem rows_det (n : ℕ) : alpha n * beta (n + 1) - beta n * alpha (n + 1) = (1 / 3 : ℚ) ^ n / 9 := by
  induction n with
  | zero => simp [alpha, beta]; norm_num
  | succ n ih =>
    have ha : alpha (n + 2) = -alpha (n + 1) - alpha n / 3 := rfl
    have hb : beta (n + 2) = -beta (n + 1) - beta n / 3 := rfl
    rw [ha, hb, pow_succ]
    linear_combination (1 / 3 : ℚ) * ih

theorem rows_indep (n : ℕ) : alpha n * beta (n + 1) - beta n * alpha (n + 1) ≠ 0 := by
  rw [rows_det]; positivity

/-- For `g ≡ 0 (mod 6)`, `α_{g+1} ≠ 0`, i.e. `alpha g ≠ 0`. -/
theorem even_case_zero (g : ℕ) (hg : g % 6 = 0) : alpha g ≠ 0 := by
  rw [Ne, alpha_eq_zero_iff]; omega

/-- For `g ≡ 4 (mod 6)` (`g ≥ 4`), `α_g + 2 α_{g+1} ≠ 0`, i.e. `alpha (g-1) + 2 alpha g ≠ 0`. -/
theorem even_case_four (k : ℕ) : alpha (6 * k + 3) + 2 * alpha (6 * k + 4) ≠ 0 := by
  rw [alpha_block, alpha_block]
  have hp : ((-1 / 27 : ℚ) ^ k) ≠ 0 := pow_ne_zero _ (by norm_num)
  have : alpha 3 + 2 * alpha 4 = 1 / 27 := by simp [alpha]; norm_num
  intro h
  apply hp
  have h' : (-1 / 27 : ℚ) ^ k * (alpha 3 + 2 * alpha 4) = 0 := by linear_combination h
  rw [this] at h'
  simp at h'

end riccati

section localLimit

theorem line_quadric (R c d ρ t : ℝ) (h : d ^ 2 - ρ ^ 2 = 1) :
    (-R * t - R * t / 2) ^ 2 + (c * t - d) ^ 2 - ρ ^ 2 = (9 * R ^ 2 / 4 + c ^ 2) * t ^ 2 - 2 * c * d * t + 1 := by
  linear_combination h

/-- The intersection quadratic has negative discriminant, so a nonreal pair, when `cρ < R/2`. -/
theorem line_disc_neg (R c d ρ : ℝ) (h : d ^ 2 - ρ ^ 2 = 1) (hc : 0 ≤ c) (hρ : 0 ≤ ρ)
    (hR : c * ρ < R / 2) : (2 * c * d) ^ 2 - 4 * (9 * R ^ 2 / 4 + c ^ 2) < 0 := by
  have hR0 : 0 < R := by nlinarith [mul_nonneg hc hρ]
  have : (c * ρ) ^ 2 < (R / 2) ^ 2 := by nlinarith [mul_nonneg hc hρ]
  nlinarith

/-- With `u = ct - d ∈ [-ρ, ρ]`: `√(ρ² - u²) ≤ ρ(u + d)`, i.e. `√(ρ² - (ct-d)²)/t ≤ cρ` after division by
`t = (u + d)/c`. Equality at the tangent `u = -ρ²/d`. -/
theorem tangent_bound (d ρ u : ℝ) (h : d ^ 2 - ρ ^ 2 = 1) (hd : 0 < d) (hρ : 0 ≤ ρ)
    (hu : |u| ≤ ρ) : Real.sqrt (ρ ^ 2 - u ^ 2) ≤ ρ * (u + d) := by
  have hu' := abs_le.mp hu
  have hdρ : ρ < d := by nlinarith
  have hpos : 0 ≤ ρ * (u + d) := mul_nonneg hρ (by linarith)
  rw [Real.sqrt_le_left hpos]
  nlinarith [sq_nonneg (ρ ^ 2 + u * d)]

theorem branch_factor (w : ℂ) : w ^ 3 - 3 * w - 2 = (w - 2) * (w + 1) ^ 2 := by ring

end localLimit

end Boussinesq.PartV
