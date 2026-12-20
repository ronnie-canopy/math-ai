import Mathlib

/-!
# Part I, Proposition 4.8: the four rational Lyapunov certificates

Part I, Proposition 4.8 (`prop:lyapunov`). After scaling to energy `±C` with `|q₁|, |p| ≤ 1` and
the modified jet `y = (u, u', u'' + q₁u/2)`, the shifted system `v' = N v` has
`N = [[-a,1,0],[b,-a,1],[-i(C+p),b,-a]]`, `b = -q₁/2`. The proof needs, for each row
`(C, a, A)` of the table, that `F N + N* F` is positive definite for all `|b| ≤ 1/2`, `|p| ≤ 1`, at
both energy signs and both shift directions, where `F` is `A`, `Ā` (negative energy) or `-J F̄ J`
(opposite shift), `J = diag(1,-1,1)`.

What is proved here, with no `sorry`:
* `herm_pos`: Sylvester's criterion for `3 × 3` Hermitian matrices (positive leading minors give a
  positive definite form), from an explicit `LDL*` identity (`ldl`).
* `rK_pos` (`K = 1..4`): positivity of `Re(x* (F N + N* F) x)` for every nonzero `x ∈ ℂ³`, every
  real `b, p` in the rectangle, both energy signs and both directions. The 64 corner matrices are
  computed by Lean from `A` and `N`; the rectangle follows because the matrix is affine in `(b, p)`
  (`Gm_affine`).
* `rK_tt_pp_table` and the three other `tt` corners: the strict lower bounds `m₁, m₂, m₃` of the table on the leading minors at the four
  corners, positive energy and forward shift.
* In `CubicExtra.lean`: the zero-free step for the last two rows, the change to the modified jet and
  the rate comparisons.

Not formalized: the passage from the matrix inequalities to the dichotomy (the cone argument of
Theorem 4.5 and its holomorphic continuation), which needs differential equations.
-/

namespace Boussinesq.Cubic

open Matrix Complex

/-- The Hermitian form `Re(x* G x)`. -/
noncomputable def hform (G : Matrix (Fin 3) (Fin 3) ℂ) (x : Fin 3 → ℂ) : ℝ :=
  (star x ⬝ᵥ (G *ᵥ x)).re

/-- The Hermitian matrix with real diagonal `d₁, d₂, d₃` and upper triangle `e, f, h`. -/
noncomputable def herm (d1 d2 d3 : ℝ) (e f h : ℂ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![(d1 : ℂ), e, f; (starRingEnd ℂ) e, (d2 : ℂ), h; (starRingEnd ℂ) f, (starRingEnd ℂ) h, (d3 : ℂ)]

/-- Third leading minor (the determinant) of `herm`. -/
noncomputable def minor3 (d1 d2 d3 : ℝ) (e f h : ℂ) : ℝ :=
  d1 * d2 * d3 + 2 * (e * h * (starRingEnd ℂ) f).re - d1 * normSq h - d2 * normSq f - d3 * normSq e

theorem minor3_eq_det (d1 d2 d3 : ℝ) (e f h : ℂ) :
    ((herm d1 d2 d3 e f h).det : ℂ) = (minor3 d1 d2 d3 e f h : ℂ) := by
  apply Complex.ext <;>
  simp [herm, minor3, Matrix.det_fin_three, normSq_apply] <;> ring

/-- The `LDL*` identity: `d₁ m₂ Q = m₂ |d₁x₁+ex₂+fx₃|² + |m₂x₂+(d₁h-ē f)x₃|² + d₁ m₃ |x₃|²`. -/
theorem ldl (d1 d2 d3 : ℝ) (e f h : ℂ) (x : Fin 3 → ℂ) :
    d1 * (d1 * d2 - normSq e) * hform (herm d1 d2 d3 e f h) x
      = (d1 * d2 - normSq e) * normSq (d1 * x 0 + e * x 1 + f * x 2)
        + normSq (((d1 * d2 - normSq e : ℝ) : ℂ) * x 1 + (d1 * h - (starRingEnd ℂ) e * f) * x 2)
        + d1 * minor3 d1 d2 d3 e f h * normSq (x 2) := by
  simp [hform, herm, minor3, dotProduct, mulVec, Fin.sum_univ_three, normSq_apply]
  ring

/-- Sylvester's criterion for `3 × 3` Hermitian matrices, in the direction used here. -/
theorem herm_pos (d1 d2 d3 : ℝ) (e f h : ℂ) (h1 : 0 < d1) (h2 : 0 < d1 * d2 - normSq e)
    (h3 : 0 < minor3 d1 d2 d3 e f h) (x : Fin 3 → ℂ) (hx : x ≠ 0) :
    0 < hform (herm d1 d2 d3 e f h) x := by
  have key := ldl d1 d2 d3 e f h x
  have hpos : 0 < d1 * (d1 * d2 - normSq e) := mul_pos h1 h2
  suffices 0 < d1 * (d1 * d2 - normSq e) * hform (herm d1 d2 d3 e f h) x by
    exact pos_of_mul_pos_right this hpos.le
  rw [key]
  have a1 := normSq_nonneg (d1 * x 0 + e * x 1 + f * x 2)
  have a2 := normSq_nonneg (((d1 * d2 - normSq e : ℝ) : ℂ) * x 1 + (d1 * h - (starRingEnd ℂ) e * f) * x 2)
  by_cases hx2 : x 2 = 0
  · by_cases hx1 : x 1 = 0
    · have hx0 : x 0 ≠ 0 := by
        intro hx0; apply hx; ext i; fin_cases i <;> simp [hx0, hx1, hx2]
      have : 0 < normSq (d1 * x 0 + e * x 1 + f * x 2) := by
        rw [hx1, hx2]; simp only [mul_zero, add_zero]
        exact normSq_pos.mpr (mul_ne_zero (by exact_mod_cast h1.ne') hx0)
      have := mul_pos h2 this
      nlinarith [normSq_nonneg (x 2), mul_pos h1 h3]
    · have : 0 < normSq (((d1 * d2 - normSq e : ℝ) : ℂ) * x 1 + (d1 * h - (starRingEnd ℂ) e * f) * x 2) := by
        rw [hx2]; simp only [mul_zero, add_zero]
        exact normSq_pos.mpr (mul_ne_zero (by exact_mod_cast h2.ne') hx1)
      nlinarith [mul_nonneg (mul_pos h1 h3).le (normSq_nonneg (x 2)), mul_nonneg h2.le a1]
  · have : 0 < normSq (x 2) := normSq_pos.mpr hx2
    nlinarith [mul_pos (mul_pos h1 h3) this, mul_nonneg h2.le a1]

/-- `J = diag(1, -1, 1)`. -/
noncomputable def Jm : Matrix (Fin 3) (Fin 3) ℂ := !![1, 0, 0; 0, -1, 0; 0, 0, 1]

/-- The matrix `N` of the modified-jet system `v' = N v` after scaling: energy `σ C`
(`σ = ±1`), weight `e^{-δ a x}` (`δ = ±1`), `b = -q₁/2`, potential value `p`. -/
noncomputable def Nm (C a σ δ b p : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![((-(δ * a) : ℝ) : ℂ), 1, 0; (b : ℂ), ((-(δ * a) : ℝ) : ℂ), 1;
     -I * ((σ * C + p : ℝ) : ℂ), (b : ℂ), ((-(δ * a) : ℝ) : ℂ)]

/-- The form used for energy sign `σ` and shift direction `δ`: `A`, its conjugate at negative
energy, and `-J F̄ J` for the opposite shift. -/
noncomputable def formOf (A : Matrix (Fin 3) (Fin 3) ℂ) (σpos δpos : Bool) : Matrix (Fin 3) (Fin 3) ℂ :=
  let F := if σpos then A else A.map (starRingEnd ℂ)
  if δpos then F else -(Jm * F.map (starRingEnd ℂ) * Jm)

noncomputable def sgn (b : Bool) : ℝ := if b then 1 else -1

/-- `F N + N* F`. -/
noncomputable def Gm (A : Matrix (Fin 3) (Fin 3) ℂ) (C a : ℝ) (σpos δpos : Bool) (b p : ℝ) :
    Matrix (Fin 3) (Fin 3) ℂ :=
  formOf A σpos δpos * Nm C a (sgn σpos) (sgn δpos) b p
    + (Nm C a (sgn σpos) (sgn δpos) b p)ᴴ * formOf A σpos δpos


set_option linter.unusedSimpArgs false

/-! ## Affine dependence on `(b, p)` -/

/-- Bilinear weights of the four corners `(sb/2, sp)` of the rectangle. -/
noncomputable def wt (sb sp b p : ℝ) : ℝ := (1 / 2 + sb * b) * (1 + sp * p) / 2

theorem Gm_affine (A : Matrix (Fin 3) (Fin 3) ℂ) (C a : ℝ) (s d : Bool) (b p : ℝ) :
    Gm A C a s d b p =
      ((wt 1 1 b p : ℝ) : ℂ) • Gm A C a s d (1 / 2) 1 + ((wt 1 (-1) b p : ℝ) : ℂ) • Gm A C a s d (1 / 2) (-1)
      + ((wt (-1) 1 b p : ℝ) : ℂ) • Gm A C a s d (-1 / 2) 1
      + ((wt (-1) (-1) b p : ℝ) : ℂ) • Gm A C a s d (-1 / 2) (-1) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
  simp [Gm, Nm, wt, Matrix.mul_apply, Fin.sum_univ_three, Matrix.conjTranspose_apply, map_inv₀,
    map_ofNat, map_div₀] <;> ring

theorem hform_add (G H : Matrix (Fin 3) (Fin 3) ℂ) (x : Fin 3 → ℂ) :
    hform (G + H) x = hform G x + hform H x := by
  simp [hform, Matrix.add_mulVec, dotProduct_add]

theorem hform_smul (r : ℝ) (G : Matrix (Fin 3) (Fin 3) ℂ) (x : Fin 3 → ℂ) :
    hform ((r : ℂ) • G) x = r * hform G x := by
  simp [hform, Matrix.smul_mulVec, dotProduct_smul]

theorem convex4 (u v w z : ℝ) (hu : 0 < u) (hv : 0 < v) (hw : 0 < w) (hz : 0 < z)
    (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) (hs : a + b + c + d = 1) :
    0 < a * u + b * v + c * w + d * z := by
  set m := min (min u v) (min w z)
  have hm : 0 < m := lt_min (lt_min hu hv) (lt_min hw hz)
  have e1 : m ≤ u := le_trans (min_le_left _ _) (min_le_left _ _)
  have e2 : m ≤ v := le_trans (min_le_left _ _) (min_le_right _ _)
  have e3 : m ≤ w := le_trans (min_le_right _ _) (min_le_left _ _)
  have e4 : m ≤ z := le_trans (min_le_right _ _) (min_le_right _ _)
  nlinarith [mul_le_mul_of_nonneg_left e1 ha, mul_le_mul_of_nonneg_left e2 hb,
    mul_le_mul_of_nonneg_left e3 hc, mul_le_mul_of_nonneg_left e4 hd]

/-- Positivity at the four corners gives positivity on the whole rectangle. -/
theorem rect_pos (A : Matrix (Fin 3) (Fin 3) ℂ) (C a : ℝ) (s d : Bool)
    (h1 : ∀ x : Fin 3 → ℂ, x ≠ 0 → 0 < hform (Gm A C a s d (1 / 2) 1) x)
    (h2 : ∀ x : Fin 3 → ℂ, x ≠ 0 → 0 < hform (Gm A C a s d (1 / 2) (-1)) x)
    (h3 : ∀ x : Fin 3 → ℂ, x ≠ 0 → 0 < hform (Gm A C a s d (-1 / 2) 1) x)
    (h4 : ∀ x : Fin 3 → ℂ, x ≠ 0 → 0 < hform (Gm A C a s d (-1 / 2) (-1)) x)
    (b p : ℝ) (hb : |b| ≤ 1 / 2) (hp : |p| ≤ 1) (x : Fin 3 → ℂ) (hx : x ≠ 0) :
    0 < hform (Gm A C a s d b p) x := by
  rw [Gm_affine, hform_add, hform_add, hform_add, hform_smul, hform_smul, hform_smul, hform_smul]
  have hb' := abs_le.mp hb
  have hp' := abs_le.mp hp
  have w1 : 0 ≤ wt 1 1 b p := by unfold wt; apply div_nonneg _ (by norm_num); nlinarith
  have w2 : 0 ≤ wt 1 (-1) b p := by unfold wt; apply div_nonneg _ (by norm_num); nlinarith
  have w3 : 0 ≤ wt (-1) 1 b p := by unfold wt; apply div_nonneg _ (by norm_num); nlinarith
  have w4 : 0 ≤ wt (-1) (-1) b p := by unfold wt; apply div_nonneg _ (by norm_num); nlinarith
  have hs : wt 1 1 b p + wt 1 (-1) b p + wt (-1) 1 b p + wt (-1) (-1) b p = 1 := by unfold wt; ring
  exact convex4 _ _ _ _ (h1 x hx) (h2 x hx) (h3 x hx) (h4 x hx) _ _ _ _ w1 w2 w3 w4 hs

/-! ## The four rows of the table -/

/-- Row `C = 1.405`, `a = 1/100`. -/
noncomputable def A1 : Matrix (Fin 3) (Fin 3) ℂ := herm 0 (-221) 0 11 (221 + 15 * I) 10

theorem r1_tt_pp_eq :
    Gm A1 (281/200) (1/100) true true (1 / 2) 1
      = herm (1663/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (631/20 : ℂ) * I) ((579/50 : ℂ) + (-3/10 : ℂ) * I) ((-1/5 : ℂ) + (15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_tt_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) true true (1 / 2) 1) x := by
  rw [r1_tt_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_tt_pp_table :
    (1 : ℝ) < 1663/20 ∧ (6 : ℝ) < (1663/20 * 1821/50 - normSq ((-11/50 : ℂ) + (631/20 : ℂ) * I))
      ∧ (2 : ℝ) < minor3 (1663/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (631/20 : ℂ) * I) ((579/50 : ℂ) + (-3/10 : ℂ) * I) ((-1/5 : ℂ) + (15 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r1_tt_pm_eq :
    Gm A1 (281/200) (1/100) true true (1 / 2) (-1)
      = herm (463/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (231/20 : ℂ) * I) ((579/50 : ℂ) + (-3/10 : ℂ) * I) ((-1/5 : ℂ) + (15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_tt_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) true true (1 / 2) (-1)) x := by
  rw [r1_tt_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_tt_pm_table :
    (1 : ℝ) < 463/20 ∧ (6 : ℝ) < (463/20 * 1821/50 - normSq ((-11/50 : ℂ) + (231/20 : ℂ) * I))
      ∧ (2 : ℝ) < minor3 (463/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (231/20 : ℂ) * I) ((579/50 : ℂ) + (-3/10 : ℂ) * I) ((-1/5 : ℂ) + (15 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r1_tt_mp_eq :
    Gm A1 (281/200) (1/100) true true (-1 / 2) 1
      = herm (1223/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (331/20 : ℂ) * I) ((79/50 : ℂ) + (-3/10 : ℂ) * I) ((-1/5 : ℂ) + (15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_tt_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) true true (-1 / 2) 1) x := by
  rw [r1_tt_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_tt_mp_table :
    (1 : ℝ) < 1223/20 ∧ (6 : ℝ) < (1223/20 * 821/50 - normSq ((-11/50 : ℂ) + (331/20 : ℂ) * I))
      ∧ (2 : ℝ) < minor3 (1223/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (331/20 : ℂ) * I) ((79/50 : ℂ) + (-3/10 : ℂ) * I) ((-1/5 : ℂ) + (15 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r1_tt_mm_eq :
    Gm A1 (281/200) (1/100) true true (-1 / 2) (-1)
      = herm (23/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (-69/20 : ℂ) * I) ((79/50 : ℂ) + (-3/10 : ℂ) * I) ((-1/5 : ℂ) + (15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_tt_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) true true (-1 / 2) (-1)) x := by
  rw [r1_tt_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_tt_mm_table :
    (1 : ℝ) < 23/20 ∧ (6 : ℝ) < (23/20 * 821/50 - normSq ((-11/50 : ℂ) + (-69/20 : ℂ) * I))
      ∧ (2 : ℝ) < minor3 (23/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (-69/20 : ℂ) * I) ((79/50 : ℂ) + (-3/10 : ℂ) * I) ((-1/5 : ℂ) + (15 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r1_tf_pp_eq :
    Gm A1 (281/200) (1/100) true false (1 / 2) 1
      = herm (1663/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((11/50 : ℂ) + (631/20 : ℂ) * I) ((579/50 : ℂ) + (3/10 : ℂ) * I) ((1/5 : ℂ) + (15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_tf_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) true false (1 / 2) 1) x := by
  rw [r1_tf_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_tf_pm_eq :
    Gm A1 (281/200) (1/100) true false (1 / 2) (-1)
      = herm (463/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((11/50 : ℂ) + (231/20 : ℂ) * I) ((579/50 : ℂ) + (3/10 : ℂ) * I) ((1/5 : ℂ) + (15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_tf_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) true false (1 / 2) (-1)) x := by
  rw [r1_tf_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_tf_mp_eq :
    Gm A1 (281/200) (1/100) true false (-1 / 2) 1
      = herm (1223/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((11/50 : ℂ) + (331/20 : ℂ) * I) ((79/50 : ℂ) + (3/10 : ℂ) * I) ((1/5 : ℂ) + (15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_tf_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) true false (-1 / 2) 1) x := by
  rw [r1_tf_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_tf_mm_eq :
    Gm A1 (281/200) (1/100) true false (-1 / 2) (-1)
      = herm (23/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((11/50 : ℂ) + (-69/20 : ℂ) * I) ((79/50 : ℂ) + (3/10 : ℂ) * I) ((1/5 : ℂ) + (15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_tf_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) true false (-1 / 2) (-1)) x := by
  rw [r1_tf_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_ft_pp_eq :
    Gm A1 (281/200) (1/100) false true (1 / 2) 1
      = herm (463/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (-231/20 : ℂ) * I) ((579/50 : ℂ) + (3/10 : ℂ) * I) ((-1/5 : ℂ) + (-15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_ft_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) false true (1 / 2) 1) x := by
  rw [r1_ft_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_ft_pm_eq :
    Gm A1 (281/200) (1/100) false true (1 / 2) (-1)
      = herm (1663/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (-631/20 : ℂ) * I) ((579/50 : ℂ) + (3/10 : ℂ) * I) ((-1/5 : ℂ) + (-15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_ft_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) false true (1 / 2) (-1)) x := by
  rw [r1_ft_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_ft_mp_eq :
    Gm A1 (281/200) (1/100) false true (-1 / 2) 1
      = herm (23/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (69/20 : ℂ) * I) ((79/50 : ℂ) + (3/10 : ℂ) * I) ((-1/5 : ℂ) + (-15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_ft_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) false true (-1 / 2) 1) x := by
  rw [r1_ft_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_ft_mm_eq :
    Gm A1 (281/200) (1/100) false true (-1 / 2) (-1)
      = herm (1223/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((-11/50 : ℂ) + (-331/20 : ℂ) * I) ((79/50 : ℂ) + (3/10 : ℂ) * I) ((-1/5 : ℂ) + (-15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_ft_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) false true (-1 / 2) (-1)) x := by
  rw [r1_ft_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_ff_pp_eq :
    Gm A1 (281/200) (1/100) false false (1 / 2) 1
      = herm (463/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((11/50 : ℂ) + (-231/20 : ℂ) * I) ((579/50 : ℂ) + (-3/10 : ℂ) * I) ((1/5 : ℂ) + (-15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_ff_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) false false (1 / 2) 1) x := by
  rw [r1_ff_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_ff_pm_eq :
    Gm A1 (281/200) (1/100) false false (1 / 2) (-1)
      = herm (1663/20 : ℝ) (1821/50 : ℝ) (20 : ℝ) ((11/50 : ℂ) + (-631/20 : ℂ) * I) ((579/50 : ℂ) + (-3/10 : ℂ) * I) ((1/5 : ℂ) + (-15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_ff_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) false false (1 / 2) (-1)) x := by
  rw [r1_ff_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_ff_mp_eq :
    Gm A1 (281/200) (1/100) false false (-1 / 2) 1
      = herm (23/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((11/50 : ℂ) + (69/20 : ℂ) * I) ((79/50 : ℂ) + (-3/10 : ℂ) * I) ((1/5 : ℂ) + (-15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_ff_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) false false (-1 / 2) 1) x := by
  rw [r1_ff_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r1_ff_mm_eq :
    Gm A1 (281/200) (1/100) false false (-1 / 2) (-1)
      = herm (1223/20 : ℝ) (821/50 : ℝ) (20 : ℝ) ((11/50 : ℂ) + (-331/20 : ℂ) * I) ((79/50 : ℂ) + (-3/10 : ℂ) * I) ((1/5 : ℂ) + (-15 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A1, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r1_ff_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) false false (-1 / 2) (-1)) x := by
  rw [r1_ff_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

/-- Row `C = 1.405`: `F N + N* F` is positive definite on the whole rectangle, at both energy
signs and both shift directions. -/
theorem r1_pos (s d : Bool) (b p : ℝ) (hb : |b| ≤ 1 / 2) (hp : |p| ≤ 1) (x : Fin 3 → ℂ)
    (hx : x ≠ 0) : 0 < hform (Gm A1 (281/200) (1/100) s d b p) x := by
  cases s <;> cases d
  · exact rect_pos _ _ _ _ _ r1_ff_pp_pos r1_ff_pm_pos r1_ff_mp_pos r1_ff_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r1_ft_pp_pos r1_ft_pm_pos r1_ft_mp_pos r1_ft_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r1_tf_pp_pos r1_tf_pm_pos r1_tf_mp_pos r1_tf_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r1_tt_pp_pos r1_tt_pm_pos r1_tt_mp_pos r1_tt_mm_pos b p hb hp x hx

/-- Row `C = 1.55`, `a = 13/50`. -/
noncomputable def A2 : Matrix (Fin 3) (Fin 3) ℂ := herm (-1) (-2) (-1) (3 + 2 * I) (1 + 3 * I) (3 + I)

theorem r2_tt_pp_eq :
    Gm A2 (31/20) (13/50) true true (1 / 2) 1
      = herm (941/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((-51/100 : ℂ) + (811/100 : ℂ) * I) ((199/50 : ℂ) + (-161/100 : ℂ) * I) ((-153/50 : ℂ) + (62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_tt_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) true true (1 / 2) 1) x := by
  rw [r2_tt_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_tt_pp_table :
    (4/5 : ℝ) < 941/50 ∧ (1/5 : ℝ) < (941/50 * 251/25 - normSq ((-51/100 : ℂ) + (811/100 : ℂ) * I))
      ∧ (2/5 : ℝ) < minor3 (941/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((-51/100 : ℂ) + (811/100 : ℂ) * I) ((199/50 : ℂ) + (-161/100 : ℂ) * I) ((-153/50 : ℂ) + (62/25 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r2_tt_pm_eq :
    Gm A2 (31/20) (13/50) true true (1 / 2) (-1)
      = herm (341/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((-251/100 : ℂ) + (211/100 : ℂ) * I) ((199/50 : ℂ) + (39/100 : ℂ) * I) ((-153/50 : ℂ) + (62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_tt_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) true true (1 / 2) (-1)) x := by
  rw [r2_tt_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_tt_pm_table :
    (4/5 : ℝ) < 341/50 ∧ (1/5 : ℝ) < (341/50 * 251/25 - normSq ((-251/100 : ℂ) + (211/100 : ℂ) * I))
      ∧ (2/5 : ℝ) < minor3 (341/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((-251/100 : ℂ) + (211/100 : ℂ) * I) ((199/50 : ℂ) + (39/100 : ℂ) * I) ((-153/50 : ℂ) + (62/25 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r2_tt_mp_eq :
    Gm A2 (31/20) (13/50) true true (-1 / 2) 1
      = herm (641/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((49/100 : ℂ) + (511/100 : ℂ) * I) ((49/50 : ℂ) + (-261/100 : ℂ) * I) ((-103/50 : ℂ) + (62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_tt_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) true true (-1 / 2) 1) x := by
  rw [r2_tt_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_tt_mp_table :
    (4/5 : ℝ) < 641/50 ∧ (1/5 : ℝ) < (641/50 * 101/25 - normSq ((49/100 : ℂ) + (511/100 : ℂ) * I))
      ∧ (2/5 : ℝ) < minor3 (641/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((49/100 : ℂ) + (511/100 : ℂ) * I) ((49/50 : ℂ) + (-261/100 : ℂ) * I) ((-103/50 : ℂ) + (62/25 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r2_tt_mm_eq :
    Gm A2 (31/20) (13/50) true true (-1 / 2) (-1)
      = herm (41/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((-151/100 : ℂ) + (-89/100 : ℂ) * I) ((49/50 : ℂ) + (-61/100 : ℂ) * I) ((-103/50 : ℂ) + (62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_tt_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) true true (-1 / 2) (-1)) x := by
  rw [r2_tt_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_tt_mm_table :
    (4/5 : ℝ) < 41/50 ∧ (1/5 : ℝ) < (41/50 * 101/25 - normSq ((-151/100 : ℂ) + (-89/100 : ℂ) * I))
      ∧ (2/5 : ℝ) < minor3 (41/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((-151/100 : ℂ) + (-89/100 : ℂ) * I) ((49/50 : ℂ) + (-61/100 : ℂ) * I) ((-103/50 : ℂ) + (62/25 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r2_tf_pp_eq :
    Gm A2 (31/20) (13/50) true false (1 / 2) 1
      = herm (941/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((51/100 : ℂ) + (811/100 : ℂ) * I) ((199/50 : ℂ) + (161/100 : ℂ) * I) ((153/50 : ℂ) + (62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_tf_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) true false (1 / 2) 1) x := by
  rw [r2_tf_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_tf_pm_eq :
    Gm A2 (31/20) (13/50) true false (1 / 2) (-1)
      = herm (341/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((251/100 : ℂ) + (211/100 : ℂ) * I) ((199/50 : ℂ) + (-39/100 : ℂ) * I) ((153/50 : ℂ) + (62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_tf_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) true false (1 / 2) (-1)) x := by
  rw [r2_tf_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_tf_mp_eq :
    Gm A2 (31/20) (13/50) true false (-1 / 2) 1
      = herm (641/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((-49/100 : ℂ) + (511/100 : ℂ) * I) ((49/50 : ℂ) + (261/100 : ℂ) * I) ((103/50 : ℂ) + (62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_tf_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) true false (-1 / 2) 1) x := by
  rw [r2_tf_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_tf_mm_eq :
    Gm A2 (31/20) (13/50) true false (-1 / 2) (-1)
      = herm (41/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((151/100 : ℂ) + (-89/100 : ℂ) * I) ((49/50 : ℂ) + (61/100 : ℂ) * I) ((103/50 : ℂ) + (62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_tf_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) true false (-1 / 2) (-1)) x := by
  rw [r2_tf_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_ft_pp_eq :
    Gm A2 (31/20) (13/50) false true (1 / 2) 1
      = herm (341/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((-251/100 : ℂ) + (-211/100 : ℂ) * I) ((199/50 : ℂ) + (-39/100 : ℂ) * I) ((-153/50 : ℂ) + (-62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_ft_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) false true (1 / 2) 1) x := by
  rw [r2_ft_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_ft_pm_eq :
    Gm A2 (31/20) (13/50) false true (1 / 2) (-1)
      = herm (941/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((-51/100 : ℂ) + (-811/100 : ℂ) * I) ((199/50 : ℂ) + (161/100 : ℂ) * I) ((-153/50 : ℂ) + (-62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_ft_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) false true (1 / 2) (-1)) x := by
  rw [r2_ft_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_ft_mp_eq :
    Gm A2 (31/20) (13/50) false true (-1 / 2) 1
      = herm (41/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((-151/100 : ℂ) + (89/100 : ℂ) * I) ((49/50 : ℂ) + (61/100 : ℂ) * I) ((-103/50 : ℂ) + (-62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_ft_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) false true (-1 / 2) 1) x := by
  rw [r2_ft_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_ft_mm_eq :
    Gm A2 (31/20) (13/50) false true (-1 / 2) (-1)
      = herm (641/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((49/100 : ℂ) + (-511/100 : ℂ) * I) ((49/50 : ℂ) + (261/100 : ℂ) * I) ((-103/50 : ℂ) + (-62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_ft_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) false true (-1 / 2) (-1)) x := by
  rw [r2_ft_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_ff_pp_eq :
    Gm A2 (31/20) (13/50) false false (1 / 2) 1
      = herm (341/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((251/100 : ℂ) + (-211/100 : ℂ) * I) ((199/50 : ℂ) + (39/100 : ℂ) * I) ((153/50 : ℂ) + (-62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_ff_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) false false (1 / 2) 1) x := by
  rw [r2_ff_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_ff_pm_eq :
    Gm A2 (31/20) (13/50) false false (1 / 2) (-1)
      = herm (941/50 : ℝ) (251/25 : ℝ) (163/25 : ℝ) ((51/100 : ℂ) + (-811/100 : ℂ) * I) ((199/50 : ℂ) + (-161/100 : ℂ) * I) ((153/50 : ℂ) + (-62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_ff_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) false false (1 / 2) (-1)) x := by
  rw [r2_ff_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_ff_mp_eq :
    Gm A2 (31/20) (13/50) false false (-1 / 2) 1
      = herm (41/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((151/100 : ℂ) + (89/100 : ℂ) * I) ((49/50 : ℂ) + (-61/100 : ℂ) * I) ((103/50 : ℂ) + (-62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_ff_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) false false (-1 / 2) 1) x := by
  rw [r2_ff_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r2_ff_mm_eq :
    Gm A2 (31/20) (13/50) false false (-1 / 2) (-1)
      = herm (641/50 : ℝ) (101/25 : ℝ) (163/25 : ℝ) ((-49/100 : ℂ) + (-511/100 : ℂ) * I) ((49/50 : ℂ) + (-261/100 : ℂ) * I) ((103/50 : ℂ) + (-62/25 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A2, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r2_ff_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) false false (-1 / 2) (-1)) x := by
  rw [r2_ff_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

/-- Row `C = 1.55`: `F N + N* F` is positive definite on the whole rectangle, at both energy
signs and both shift directions. -/
theorem r2_pos (s d : Bool) (b p : ℝ) (hb : |b| ≤ 1 / 2) (hp : |p| ≤ 1) (x : Fin 3 → ℂ)
    (hx : x ≠ 0) : 0 < hform (Gm A2 (31/20) (13/50) s d b p) x := by
  cases s <;> cases d
  · exact rect_pos _ _ _ _ _ r2_ff_pp_pos r2_ff_pm_pos r2_ff_mp_pos r2_ff_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r2_ft_pp_pos r2_ft_pm_pos r2_ft_mp_pos r2_ft_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r2_tf_pp_pos r2_tf_pm_pos r2_tf_mp_pos r2_tf_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r2_tt_pp_pos r2_tt_pm_pos r2_tt_mp_pos r2_tt_mm_pos b p hb hp x hx

/-- Row `C = 1.70`, `a = 3/10`. -/
noncomputable def A3 : Matrix (Fin 3) (Fin 3) ℂ := herm 19 4 7 (30 + 14 * I) (18 + 33 * I) (22 + 5 * I)

theorem r3_tt_pp_eq :
    Gm A3 (17/10) (3/10) true true (1 / 2) 1
      = herm (984/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((51/2 : ℂ) + (135/2 : ℂ) * I) ((151/5 : ℂ) + (78/5 : ℂ) * I) ((123/10 : ℂ) + (30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_tt_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) true true (1 / 2) 1) x := by
  rw [r3_tt_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_tt_pp_table :
    (4 : ℝ) < 984/5 ∧ (38 : ℝ) < (984/5 * 398/5 - normSq ((51/2 : ℂ) + (135/2 : ℂ) * I))
      ∧ (44 : ℝ) < minor3 (984/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((51/2 : ℂ) + (135/2 : ℂ) * I) ((151/5 : ℂ) + (78/5 : ℂ) * I) ((123/10 : ℂ) + (30 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r3_tt_pm_eq :
    Gm A3 (17/10) (3/10) true true (1 / 2) (-1)
      = herm (324/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((31/2 : ℂ) + (47/2 : ℂ) * I) ((151/5 : ℂ) + (8/5 : ℂ) * I) ((123/10 : ℂ) + (30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_tt_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) true true (1 / 2) (-1)) x := by
  rw [r3_tt_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_tt_pm_table :
    (4 : ℝ) < 324/5 ∧ (38 : ℝ) < (324/5 * 398/5 - normSq ((31/2 : ℂ) + (47/2 : ℂ) * I))
      ∧ (44 : ℝ) < minor3 (324/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((31/2 : ℂ) + (47/2 : ℂ) * I) ((151/5 : ℂ) + (8/5 : ℂ) * I) ((123/10 : ℂ) + (30 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r3_tt_mp_eq :
    Gm A3 (17/10) (3/10) true true (-1 / 2) 1
      = herm (684/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((7/2 : ℂ) + (69/2 : ℂ) * I) ((41/5 : ℂ) + (53/5 : ℂ) * I) ((53/10 : ℂ) + (30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_tt_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) true true (-1 / 2) 1) x := by
  rw [r3_tt_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_tt_mp_table :
    (4 : ℝ) < 684/5 ∧ (38 : ℝ) < (684/5 * 178/5 - normSq ((7/2 : ℂ) + (69/2 : ℂ) * I))
      ∧ (44 : ℝ) < minor3 (684/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((7/2 : ℂ) + (69/2 : ℂ) * I) ((41/5 : ℂ) + (53/5 : ℂ) * I) ((53/10 : ℂ) + (30 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r3_tt_mm_eq :
    Gm A3 (17/10) (3/10) true true (-1 / 2) (-1)
      = herm (24/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((-13/2 : ℂ) + (-19/2 : ℂ) * I) ((41/5 : ℂ) + (-17/5 : ℂ) * I) ((53/10 : ℂ) + (30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_tt_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) true true (-1 / 2) (-1)) x := by
  rw [r3_tt_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_tt_mm_table :
    (4 : ℝ) < 24/5 ∧ (38 : ℝ) < (24/5 * 178/5 - normSq ((-13/2 : ℂ) + (-19/2 : ℂ) * I))
      ∧ (44 : ℝ) < minor3 (24/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((-13/2 : ℂ) + (-19/2 : ℂ) * I) ((41/5 : ℂ) + (-17/5 : ℂ) * I) ((53/10 : ℂ) + (30 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r3_tf_pp_eq :
    Gm A3 (17/10) (3/10) true false (1 / 2) 1
      = herm (984/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((-51/2 : ℂ) + (135/2 : ℂ) * I) ((151/5 : ℂ) + (-78/5 : ℂ) * I) ((-123/10 : ℂ) + (30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_tf_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) true false (1 / 2) 1) x := by
  rw [r3_tf_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_tf_pm_eq :
    Gm A3 (17/10) (3/10) true false (1 / 2) (-1)
      = herm (324/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((-31/2 : ℂ) + (47/2 : ℂ) * I) ((151/5 : ℂ) + (-8/5 : ℂ) * I) ((-123/10 : ℂ) + (30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_tf_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) true false (1 / 2) (-1)) x := by
  rw [r3_tf_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_tf_mp_eq :
    Gm A3 (17/10) (3/10) true false (-1 / 2) 1
      = herm (684/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((-7/2 : ℂ) + (69/2 : ℂ) * I) ((41/5 : ℂ) + (-53/5 : ℂ) * I) ((-53/10 : ℂ) + (30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_tf_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) true false (-1 / 2) 1) x := by
  rw [r3_tf_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_tf_mm_eq :
    Gm A3 (17/10) (3/10) true false (-1 / 2) (-1)
      = herm (24/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((13/2 : ℂ) + (-19/2 : ℂ) * I) ((41/5 : ℂ) + (17/5 : ℂ) * I) ((-53/10 : ℂ) + (30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_tf_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) true false (-1 / 2) (-1)) x := by
  rw [r3_tf_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_ft_pp_eq :
    Gm A3 (17/10) (3/10) false true (1 / 2) 1
      = herm (324/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((31/2 : ℂ) + (-47/2 : ℂ) * I) ((151/5 : ℂ) + (-8/5 : ℂ) * I) ((123/10 : ℂ) + (-30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_ft_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) false true (1 / 2) 1) x := by
  rw [r3_ft_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_ft_pm_eq :
    Gm A3 (17/10) (3/10) false true (1 / 2) (-1)
      = herm (984/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((51/2 : ℂ) + (-135/2 : ℂ) * I) ((151/5 : ℂ) + (-78/5 : ℂ) * I) ((123/10 : ℂ) + (-30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_ft_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) false true (1 / 2) (-1)) x := by
  rw [r3_ft_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_ft_mp_eq :
    Gm A3 (17/10) (3/10) false true (-1 / 2) 1
      = herm (24/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((-13/2 : ℂ) + (19/2 : ℂ) * I) ((41/5 : ℂ) + (17/5 : ℂ) * I) ((53/10 : ℂ) + (-30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_ft_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) false true (-1 / 2) 1) x := by
  rw [r3_ft_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_ft_mm_eq :
    Gm A3 (17/10) (3/10) false true (-1 / 2) (-1)
      = herm (684/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((7/2 : ℂ) + (-69/2 : ℂ) * I) ((41/5 : ℂ) + (-53/5 : ℂ) * I) ((53/10 : ℂ) + (-30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_ft_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) false true (-1 / 2) (-1)) x := by
  rw [r3_ft_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_ff_pp_eq :
    Gm A3 (17/10) (3/10) false false (1 / 2) 1
      = herm (324/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((-31/2 : ℂ) + (-47/2 : ℂ) * I) ((151/5 : ℂ) + (8/5 : ℂ) * I) ((-123/10 : ℂ) + (-30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_ff_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) false false (1 / 2) 1) x := by
  rw [r3_ff_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_ff_pm_eq :
    Gm A3 (17/10) (3/10) false false (1 / 2) (-1)
      = herm (984/5 : ℝ) (398/5 : ℝ) (199/5 : ℝ) ((-51/2 : ℂ) + (-135/2 : ℂ) * I) ((151/5 : ℂ) + (78/5 : ℂ) * I) ((-123/10 : ℂ) + (-30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_ff_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) false false (1 / 2) (-1)) x := by
  rw [r3_ff_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_ff_mp_eq :
    Gm A3 (17/10) (3/10) false false (-1 / 2) 1
      = herm (24/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((13/2 : ℂ) + (19/2 : ℂ) * I) ((41/5 : ℂ) + (-17/5 : ℂ) * I) ((-53/10 : ℂ) + (-30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_ff_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) false false (-1 / 2) 1) x := by
  rw [r3_ff_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r3_ff_mm_eq :
    Gm A3 (17/10) (3/10) false false (-1 / 2) (-1)
      = herm (684/5 : ℝ) (178/5 : ℝ) (199/5 : ℝ) ((-7/2 : ℂ) + (-69/2 : ℂ) * I) ((41/5 : ℂ) + (53/5 : ℂ) * I) ((-53/10 : ℂ) + (-30 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A3, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r3_ff_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) false false (-1 / 2) (-1)) x := by
  rw [r3_ff_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

/-- Row `C = 1.70`: `F N + N* F` is positive definite on the whole rectangle, at both energy
signs and both shift directions. -/
theorem r3_pos (s d : Bool) (b p : ℝ) (hb : |b| ≤ 1 / 2) (hp : |p| ≤ 1) (x : Fin 3 → ℂ)
    (hx : x ≠ 0) : 0 < hform (Gm A3 (17/10) (3/10) s d b p) x := by
  cases s <;> cases d
  · exact rect_pos _ _ _ _ _ r3_ff_pp_pos r3_ff_pm_pos r3_ff_mp_pos r3_ff_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r3_ft_pp_pos r3_ft_pm_pos r3_ft_mp_pos r3_ft_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r3_tf_pp_pos r3_tf_pm_pos r3_tf_mp_pos r3_tf_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r3_tt_pp_pos r3_tt_pm_pos r3_tt_mp_pos r3_tt_mm_pos b p hb hp x hx

/-- Row `C = 2`, `a = 11/20`. -/
noncomputable def A4 : Matrix (Fin 3) (Fin 3) ℂ := herm 2 3 3 (6 + 2 * I) (3 + 7 * I) (4 + 3 * I)

theorem r4_tt_pp_eq :
    Gm A4 (2) (11/20) true true (1 / 2) 1
      = herm (229/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((37/5 : ℂ) + (133/10 : ℂ) * I) ((47/10 : ℂ) + (24/5 : ℂ) * I) ((31/10 : ℂ) + (37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_tt_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) true true (1 / 2) 1) x := by
  rw [r4_tt_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_tt_pp_table :
    (5 : ℝ) < 229/5 ∧ (3 : ℝ) < (229/5 * 127/10 - normSq ((37/5 : ℂ) + (133/10 : ℂ) * I))
      ∧ (2 : ℝ) < minor3 (229/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((37/5 : ℂ) + (133/10 : ℂ) * I) ((47/10 : ℂ) + (24/5 : ℂ) * I) ((31/10 : ℂ) + (37/10 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r4_tt_pm_eq :
    Gm A4 (2) (11/20) true true (1 / 2) (-1)
      = herm (89/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((7/5 : ℂ) + (53/10 : ℂ) * I) ((47/10 : ℂ) + (-6/5 : ℂ) * I) ((31/10 : ℂ) + (37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_tt_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) true true (1 / 2) (-1)) x := by
  rw [r4_tt_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_tt_pm_table :
    (5 : ℝ) < 89/5 ∧ (3 : ℝ) < (89/5 * 127/10 - normSq ((7/5 : ℂ) + (53/10 : ℂ) * I))
      ∧ (2 : ℝ) < minor3 (89/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((7/5 : ℂ) + (53/10 : ℂ) * I) ((47/10 : ℂ) + (-6/5 : ℂ) * I) ((31/10 : ℂ) + (37/10 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r4_tt_mp_eq :
    Gm A4 (2) (11/20) true true (-1 / 2) 1
      = herm (169/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((7/5 : ℂ) + (63/10 : ℂ) * I) ((7/10 : ℂ) + (9/5 : ℂ) * I) ((1/10 : ℂ) + (37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_tt_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) true true (-1 / 2) 1) x := by
  rw [r4_tt_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_tt_mp_table :
    (5 : ℝ) < 169/5 ∧ (3 : ℝ) < (169/5 * 47/10 - normSq ((7/5 : ℂ) + (63/10 : ℂ) * I))
      ∧ (2 : ℝ) < minor3 (169/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((7/5 : ℂ) + (63/10 : ℂ) * I) ((7/10 : ℂ) + (9/5 : ℂ) * I) ((1/10 : ℂ) + (37/10 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r4_tt_mm_eq :
    Gm A4 (2) (11/20) true true (-1 / 2) (-1)
      = herm (29/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((-23/5 : ℂ) + (-17/10 : ℂ) * I) ((7/10 : ℂ) + (-21/5 : ℂ) * I) ((1/10 : ℂ) + (37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_tt_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) true true (-1 / 2) (-1)) x := by
  rw [r4_tt_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_tt_mm_table :
    (5 : ℝ) < 29/5 ∧ (3 : ℝ) < (29/5 * 47/10 - normSq ((-23/5 : ℂ) + (-17/10 : ℂ) * I))
      ∧ (2 : ℝ) < minor3 (29/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((-23/5 : ℂ) + (-17/10 : ℂ) * I) ((7/10 : ℂ) + (-21/5 : ℂ) * I) ((1/10 : ℂ) + (37/10 : ℂ) * I) := by
  refine ⟨by norm_num, by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg], by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]⟩

theorem r4_tf_pp_eq :
    Gm A4 (2) (11/20) true false (1 / 2) 1
      = herm (229/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((-37/5 : ℂ) + (133/10 : ℂ) * I) ((47/10 : ℂ) + (-24/5 : ℂ) * I) ((-31/10 : ℂ) + (37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_tf_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) true false (1 / 2) 1) x := by
  rw [r4_tf_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_tf_pm_eq :
    Gm A4 (2) (11/20) true false (1 / 2) (-1)
      = herm (89/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((-7/5 : ℂ) + (53/10 : ℂ) * I) ((47/10 : ℂ) + (6/5 : ℂ) * I) ((-31/10 : ℂ) + (37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_tf_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) true false (1 / 2) (-1)) x := by
  rw [r4_tf_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_tf_mp_eq :
    Gm A4 (2) (11/20) true false (-1 / 2) 1
      = herm (169/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((-7/5 : ℂ) + (63/10 : ℂ) * I) ((7/10 : ℂ) + (-9/5 : ℂ) * I) ((-1/10 : ℂ) + (37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_tf_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) true false (-1 / 2) 1) x := by
  rw [r4_tf_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_tf_mm_eq :
    Gm A4 (2) (11/20) true false (-1 / 2) (-1)
      = herm (29/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((23/5 : ℂ) + (-17/10 : ℂ) * I) ((7/10 : ℂ) + (21/5 : ℂ) * I) ((-1/10 : ℂ) + (37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_tf_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) true false (-1 / 2) (-1)) x := by
  rw [r4_tf_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_ft_pp_eq :
    Gm A4 (2) (11/20) false true (1 / 2) 1
      = herm (89/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((7/5 : ℂ) + (-53/10 : ℂ) * I) ((47/10 : ℂ) + (6/5 : ℂ) * I) ((31/10 : ℂ) + (-37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_ft_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) false true (1 / 2) 1) x := by
  rw [r4_ft_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_ft_pm_eq :
    Gm A4 (2) (11/20) false true (1 / 2) (-1)
      = herm (229/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((37/5 : ℂ) + (-133/10 : ℂ) * I) ((47/10 : ℂ) + (-24/5 : ℂ) * I) ((31/10 : ℂ) + (-37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_ft_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) false true (1 / 2) (-1)) x := by
  rw [r4_ft_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_ft_mp_eq :
    Gm A4 (2) (11/20) false true (-1 / 2) 1
      = herm (29/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((-23/5 : ℂ) + (17/10 : ℂ) * I) ((7/10 : ℂ) + (21/5 : ℂ) * I) ((1/10 : ℂ) + (-37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_ft_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) false true (-1 / 2) 1) x := by
  rw [r4_ft_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_ft_mm_eq :
    Gm A4 (2) (11/20) false true (-1 / 2) (-1)
      = herm (169/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((7/5 : ℂ) + (-63/10 : ℂ) * I) ((7/10 : ℂ) + (-9/5 : ℂ) * I) ((1/10 : ℂ) + (-37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_ft_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) false true (-1 / 2) (-1)) x := by
  rw [r4_ft_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_ff_pp_eq :
    Gm A4 (2) (11/20) false false (1 / 2) 1
      = herm (89/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((-7/5 : ℂ) + (-53/10 : ℂ) * I) ((47/10 : ℂ) + (-6/5 : ℂ) * I) ((-31/10 : ℂ) + (-37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_ff_pp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) false false (1 / 2) 1) x := by
  rw [r4_ff_pp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_ff_pm_eq :
    Gm A4 (2) (11/20) false false (1 / 2) (-1)
      = herm (229/5 : ℝ) (127/10 : ℝ) (47/10 : ℝ) ((-37/5 : ℂ) + (-133/10 : ℂ) * I) ((47/10 : ℂ) + (24/5 : ℂ) * I) ((-31/10 : ℂ) + (-37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_ff_pm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) false false (1 / 2) (-1)) x := by
  rw [r4_ff_pm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_ff_mp_eq :
    Gm A4 (2) (11/20) false false (-1 / 2) 1
      = herm (29/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((23/5 : ℂ) + (17/10 : ℂ) * I) ((7/10 : ℂ) + (-21/5 : ℂ) * I) ((-1/10 : ℂ) + (-37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_ff_mp_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) false false (-1 / 2) 1) x := by
  rw [r4_ff_mp_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

theorem r4_ff_mm_eq :
    Gm A4 (2) (11/20) false false (-1 / 2) (-1)
      = herm (169/5 : ℝ) (47/10 : ℝ) (47/10 : ℝ) ((-7/5 : ℂ) + (-63/10 : ℂ) * I) ((7/10 : ℂ) + (9/5 : ℂ) * I) ((-1/10 : ℂ) + (-37/10 : ℂ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Gm, formOf, Nm, Jm, herm, A4, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, Complex.ext_iff, map_div₀, map_ofNat, Complex.div_ofNat_re,
      Complex.div_ofNat_im, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail,
      Matrix.neg_apply, Matrix.map_apply] <;> norm_num

theorem r4_ff_mm_pos (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) false false (-1 / 2) (-1)) x := by
  rw [r4_ff_mm_eq]
  exact herm_pos _ _ _ _ _ _ (by norm_num) (by norm_num [normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg])
    (by norm_num [minor3, normSq_apply, map_div₀, map_ofNat, Complex.div_ofNat_re, Complex.div_ofNat_im, map_neg]) x hx

/-- Row `C = 2`: `F N + N* F` is positive definite on the whole rectangle, at both energy
signs and both shift directions. -/
theorem r4_pos (s d : Bool) (b p : ℝ) (hb : |b| ≤ 1 / 2) (hp : |p| ≤ 1) (x : Fin 3 → ℂ)
    (hx : x ≠ 0) : 0 < hform (Gm A4 (2) (11/20) s d b p) x := by
  cases s <;> cases d
  · exact rect_pos _ _ _ _ _ r4_ff_pp_pos r4_ff_pm_pos r4_ff_mp_pos r4_ff_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r4_ft_pp_pos r4_ft_pm_pos r4_ft_mp_pos r4_ft_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r4_tf_pp_pos r4_tf_pm_pos r4_tf_mp_pos r4_tf_mm_pos b p hb hp x hx
  · exact rect_pos _ _ _ _ _ r4_tt_pp_pos r4_tt_pm_pos r4_tt_mp_pos r4_tt_mm_pos b p hb hp x hx

end Boussinesq.Cubic
