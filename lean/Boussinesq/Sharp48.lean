import Boussinesq.Cubic

/-!
# Part I, Proposition 4.8: the certificate for the sharp constant `C_* = 1 + 2/(3√3)`

The sharp multiplicity assertion of Proposition 4.8 (`prop:lyapunov`, (eq:criticalshift)). At the
scaled energy `C_*` the shift `a = (1+p)/4 + (1-q₁)/8` varies with the coefficients, `b = -q₁/2`, and
`A = [[0, 5/6, 1+2i/√3], [5/6, -1, 1], [1-2i/√3, 1, 0]]`. Here `√3` is a real `s` with `s² = 3`
(`1/√3 = s/3`, `C_* = 1 + 2s/9`); the final theorem `sharp_pos` takes `s = √3`.

* `sc_pp_pos`, `sc_mp_pos`, `sc_mm_pos`: `F = A N + N* A` is positive definite at the corners
  `(q₁, p) = (1, 1), (-1, 1), (-1, -1)`, by the minors of the table in the paper.
* `sc_pm_psd`: at `(1, -1)` (where `a = 0`), `Re(x* F x) = |x₀ - 2i√3 x₁ + 6x₂|²/18`, i.e. `18F = ww*`.
* `Fs_affine`, `sc_open`: `F` is affine in `(q₁, p)`, so it is positive definite on the open square.
* `sharp_pos`: the same at both energy signs (negative energy uses `Ā` and the shift with `-p`) and both
  shift directions (`-J F̄ J`), via the exact reductions `Fgen_ft`, `Fgen_false` and the transfer lemmas
  `hform_conj`, `hform_Jconj`.

No `sorry`. Not formalized: the dichotomy and spectral argument built on these inequalities.
-/

namespace Boussinesq.Cubic

open Matrix Complex

set_option linter.unusedSimpArgs false
set_option linter.unnecessarySeqFocus false

/-- The coefficient-dependent shift. -/
noncomputable def ash (q p : ℝ) : ℝ := (1 + p) / 4 + (1 - q) / 8

/-- The Hermitian form `A` of (eq:criticalshift), with `2/√3 = 2s/3`. -/
noncomputable def As (s : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  herm 0 (-1) 0 (5 / 6) ((1 : ℝ) + ((2 * s / 3 : ℝ) : ℂ) * I) 1

/-- The shifted modified-jet matrix at energy `C_* = 1 + 2s/9`, `b = -q/2`. -/
noncomputable def Ns (s q p : ℝ) : Matrix (Fin 3) (Fin 3) ℂ := Nm (1 + 2 * s / 9) (ash q p) 1 1 (-q / 2) p

noncomputable def Fs (s q p : ℝ) : Matrix (Fin 3) (Fin 3) ℂ := As s * Ns s q p + (Ns s q p)ᴴ * As s

theorem sc_pp_eq (s : ℝ) : Fs s (1:ℝ) (1:ℝ) = herm (8*s^2/27 + 8*s/3 - 5/6) (5/3) (2) (((-5/6) : ℝ) + ((2 - s/9) : ℝ) * I) (((-2/3) : ℝ) + ((-2*s/3) : ℝ) * I) (((-1) : ℝ) + ((2*s/3) : ℝ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
    simp [Fs, As, Ns, ash, Nm, herm, Matrix.mul_apply, Fin.sum_univ_three, Matrix.conjTranspose_apply,
      map_ofNat, map_div₀, pow_two] <;> ring

theorem sc_pp_pos (s : ℝ) (hs : s ^ 2 = 3) (hlo : 1.732 < s) (hhi : s < 1.7321) (x : Fin 3 → ℂ) (hx : x ≠ 0) :
    0 < hform (Fs s (1:ℝ) (1:ℝ)) x := by
  rw [sc_pp_eq]
  apply herm_pos _ _ _ _ _ _ _ _ _ x hx
  · nlinarith
  · have e2 : (8*s^2/27 + 8*s/3 - 5/6) * (5/3) - normSq ((((-5/6) : ℝ) : ℂ) + (((2 - s/9) : ℝ) : ℂ) * I) = (44*s/9 - 167/36) := by
      simp only [normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, Complex.conj_re, Complex.conj_im]; linear_combination (13/27) * hs
    rw [e2]; nlinarith
  · have e3 : minor3 (8*s^2/27 + 8*s/3 - 5/6) (5/3) (2) (((-5/6) : ℝ) + ((2 - s/9) : ℝ) * I) (((-2/3) : ℝ) + ((-2*s/3) : ℝ) * I) (((-1) : ℝ) + ((2*s/3) : ℝ) * I) = (8*s - 12) := by
      simp only [minor3, normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, Complex.conj_re, Complex.conj_im]; linear_combination (-32*s^2/243 - 32*s/27 + 32/81) * hs
    rw [e3]; nlinarith

theorem sc_mp_eq (s : ℝ) : Fs s ((-1):ℝ) (1:ℝ) = herm (8*s^2/27 + 8*s/3 + 5/6) (25/6) (2) (((-5/4) : ℝ) + ((5*s/9 + 2) : ℝ) * I) (((-1/6) : ℝ) + ((-s) : ℝ) * I) (((-3/2) : ℝ) + ((2*s/3) : ℝ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
    simp [Fs, As, Ns, ash, Nm, herm, Matrix.mul_apply, Fin.sum_univ_three, Matrix.conjTranspose_apply,
      map_ofNat, map_div₀, pow_two] <;> ring

theorem sc_mp_pos (s : ℝ) (hs : s ^ 2 = 3) (hlo : 1.732 < s) (hhi : s < 1.7321) (x : Fin 3 → ℂ) (hx : x ≠ 0) :
    0 < hform (Fs s ((-1):ℝ) (1:ℝ)) x := by
  rw [sc_mp_eq]
  apply herm_pos _ _ _ _ _ _ _ _ _ x hx
  · nlinarith
  · have e2 : (8*s^2/27 + 8*s/3 + 5/6) * (25/6) - normSq ((((-5/4) : ℝ) : ℂ) + (((5*s/9 + 2) : ℝ) : ℂ) * I) = (80*s/9 + 11/16) := by
      simp only [normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, Complex.conj_re, Complex.conj_im]; linear_combination (25/27) * hs
    rw [e2]; nlinarith
  · have e3 : minor3 (8*s^2/27 + 8*s/3 + 5/6) (25/6) (2) (((-5/4) : ℝ) + ((5*s/9 + 2) : ℝ) * I) (((-1/6) : ℝ) + ((-s) : ℝ) * I) (((-3/2) : ℝ) + ((2*s/3) : ℝ) * I) = (44*s/3 - 23/3) := by
      simp only [minor3, normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, Complex.conj_re, Complex.conj_im]; linear_combination (-32*s^2/243 - 32*s/27 - 47/162) * hs
    rw [e3]; nlinarith

theorem sc_mm_eq (s : ℝ) : Fs s ((-1):ℝ) ((-1):ℝ) = herm (8*s^2/27 + 5/6) (19/6) (2) (((-5/12) : ℝ) + ((5*s/9) : ℝ) * I) (((5/6) : ℝ) + ((-s/3) : ℝ) * I) (((-1/2) : ℝ) + ((2*s/3) : ℝ) * I) := by
  ext i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
    simp [Fs, As, Ns, ash, Nm, herm, Matrix.mul_apply, Fin.sum_univ_three, Matrix.conjTranspose_apply,
      map_ofNat, map_div₀, pow_two] <;> ring

theorem sc_mm_pos (s : ℝ) (hs : s ^ 2 = 3) (hlo : 1.732 < s) (hhi : s < 1.7321) (x : Fin 3 → ℂ) (hx : x ≠ 0) :
    0 < hform (Fs s ((-1):ℝ) ((-1):ℝ)) x := by
  rw [sc_mm_eq]
  apply herm_pos _ _ _ _ _ _ _ _ _ x hx
  · nlinarith
  · have e2 : (8*s^2/27 + 5/6) * (19/6) - normSq ((((-5/12) : ℝ) : ℂ) + (((5*s/9) : ℝ) : ℂ) * I) = (209/48) := by
      simp only [normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, Complex.conj_re, Complex.conj_im]; linear_combination (17/27) * hs
    rw [e2]; nlinarith
  · have e3 : minor3 (8*s^2/27 + 5/6) (19/6) (2) (((-5/12) : ℝ) + ((5*s/9) : ℝ) * I) (((5/6) : ℝ) + ((-s/3) : ℝ) * I) (((-1/2) : ℝ) + ((2*s/3) : ℝ) * I) = (7/3) := by
      simp only [minor3, normSq_apply, Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, Complex.conj_re, Complex.conj_im]; linear_combination (-32*s^2/243 - 29/162) * hs
    rw [e3]; nlinarith

theorem sc_pm_psd (s : ℝ) (hs : s ^ 2 = 3) (x : Fin 3 → ℂ) :
    hform (Fs s 1 (-1)) x = normSq (x 0 - 2 * (s : ℂ) * I * x 1 + 6 * x 2) / 18 := by
  simp [hform, Fs, As, Ns, ash, Nm, herm, Matrix.mul_apply, Fin.sum_univ_three, Matrix.conjTranspose_apply,
    dotProduct, mulVec, normSq_apply, map_ofNat, map_div₀]
  linear_combination (8*(x 0).im^2/27 - 2*(x 1).im^2/9 + 8*(x 0).re^2/27 - 2*(x 1).re^2/9) * hs

/-- Bilinear weights of the corners `(qk, pk)` of the square. -/
noncomputable def W (qk pk q p : ℝ) : ℝ := (1 + qk * q) * (1 + pk * p) / 4

set_option maxHeartbeats 2000000 in
theorem Fs_affine (s q p : ℝ) :
    Fs s q p = ((W 1 1 q p : ℝ) : ℂ) • Fs s 1 1 + ((W 1 (-1) q p : ℝ) : ℂ) • Fs s 1 (-1)
      + ((W (-1) 1 q p : ℝ) : ℂ) • Fs s (-1) 1 + ((W (-1) (-1) q p : ℝ) : ℂ) • Fs s (-1) (-1) := by
  ext i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
    simp [Fs, As, Ns, ash, Nm, herm, W, Matrix.mul_apply, Fin.sum_univ_three, Matrix.conjTranspose_apply,
      map_ofNat, map_div₀, pow_two] <;> ring

theorem sc_open (s : ℝ) (hs : s ^ 2 = 3) (hlo : 1.732 < s) (hhi : s < 1.7321) (q p : ℝ)
    (hq : |q| < 1) (hp : |p| < 1) (x : Fin 3 → ℂ) (hx : x ≠ 0) : 0 < hform (Fs s q p) x := by
  rw [Fs_affine, hform_add, hform_add, hform_add, hform_smul, hform_smul, hform_smul, hform_smul]
  have hq' := abs_lt.mp hq
  have hp' := abs_lt.mp hp
  have w1 : 0 ≤ W 1 1 q p := by unfold W; apply div_nonneg _ (by norm_num); nlinarith
  have w2 : 0 ≤ W 1 (-1) q p := by unfold W; apply div_nonneg _ (by norm_num); nlinarith
  have w3 : 0 ≤ W (-1) 1 q p := by unfold W; apply div_nonneg _ (by norm_num); nlinarith
  have w4 : 0 < W (-1) (-1) q p := by unfold W; apply div_pos _ (by norm_num); nlinarith
  have g1 := sc_pp_pos s hs hlo hhi x hx
  have g2 : 0 ≤ hform (Fs s 1 (-1)) x := by rw [sc_pm_psd s hs]; exact div_nonneg (normSq_nonneg _) (by norm_num)
  have g3 := sc_mp_pos s hs hlo hhi x hx
  have g4 := sc_mm_pos s hs hlo hhi x hx
  have := mul_pos w4 g4
  nlinarith [mul_nonneg w1 g1.le, mul_nonneg w2 g2, mul_nonneg w3 g3.le]

/-! ## Both energy signs and both shift directions -/

/-- `F` for energy sign `σ` and shift direction `δ`: form `formOf (As s) σ δ`, shift chosen with
`σ p` in place of `p`. -/
noncomputable def Fgen (s : ℝ) (σ δ : Bool) (q p : ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  formOf (As s) σ δ * Nm (1 + 2 * s / 9) (ash q (sgn σ * p)) (sgn σ) (sgn δ) (-q / 2) p
    + (Nm (1 + 2 * s / 9) (ash q (sgn σ * p)) (sgn σ) (sgn δ) (-q / 2) p)ᴴ * formOf (As s) σ δ

theorem Fgen_tt (s q p : ℝ) : Fgen s true true q p = Fs s q p := by
  simp [Fgen, Fs, Ns, formOf, sgn]

set_option maxHeartbeats 2000000 in
theorem Fgen_ft (s q p : ℝ) : Fgen s false true q p = (Fs s q (-p)).map (starRingEnd ℂ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
    simp [Fgen, Fs, As, Ns, ash, Nm, herm, formOf, sgn, Matrix.mul_apply, Fin.sum_univ_three,
      Matrix.conjTranspose_apply, map_ofNat, map_div₀, pow_two] <;> ring

set_option maxHeartbeats 4000000 in
theorem Fgen_false (s : ℝ) (σ : Bool) (q p : ℝ) :
    Fgen s σ false q p = Jm * (Fgen s σ true q p).map (starRingEnd ℂ) * Jm := by
  cases σ <;>
  · ext i j
    fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
      simp [Fgen, As, ash, Nm, herm, formOf, sgn, Jm, Matrix.mul_apply, Fin.sum_univ_three,
        Matrix.conjTranspose_apply, map_ofNat, map_div₀, Matrix.vecMul, dotProduct, Matrix.vecHead,
        Matrix.vecTail, Matrix.map_apply] <;> ring

theorem hform_conj (G : Matrix (Fin 3) (Fin 3) ℂ) (x : Fin 3 → ℂ) :
    hform (G.map (starRingEnd ℂ)) x = hform G (fun i => (starRingEnd ℂ) (x i)) := by
  simp [hform, dotProduct, mulVec, Fin.sum_univ_three, Matrix.map_apply]
  ring

theorem hform_Jconj (G : Matrix (Fin 3) (Fin 3) ℂ) (x : Fin 3 → ℂ) :
    hform (Jm * G.map (starRingEnd ℂ) * Jm) x
      = hform G (fun i => (starRingEnd ℂ) (![x 0, -x 1, x 2] i)) := by
  simp [hform, Jm, dotProduct, mulVec, Fin.sum_univ_three, Matrix.map_apply, Matrix.mul_apply,
    Matrix.vecMul, Matrix.vecHead, Matrix.vecTail]
  ring

theorem conj_ne_zero (x : Fin 3 → ℂ) (hx : x ≠ 0) : (fun i => (starRingEnd ℂ) (x i)) ≠ 0 := by
  intro h; apply hx; ext i
  have := congrFun h i
  simpa using this

theorem Jconj_ne_zero (x : Fin 3 → ℂ) (hx : x ≠ 0) :
    (fun i => (starRingEnd ℂ) (![x 0, -x 1, x 2] i)) ≠ 0 := by
  intro h; apply hx; ext i
  have := congrFun h i
  fin_cases i <;> simpa using this

/-- The sharp certificate: with `s = √3`, for both energy signs and both shift directions,
`F` is positive definite for all coefficients in the open square. -/
theorem sharp_pos (σ δ : Bool) (q p : ℝ) (hq : |q| < 1) (hp : |p| < 1) (x : Fin 3 → ℂ) (hx : x ≠ 0) :
    0 < hform (Fgen (Real.sqrt 3) σ δ q p) x := by
  have hs : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hlo : (1.732 : ℝ) < Real.sqrt 3 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  have hhi : Real.sqrt 3 < 1.7321 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hp' : |-p| < 1 := by rwa [abs_neg]
  have tt : ∀ y : Fin 3 → ℂ, y ≠ 0 → 0 < hform (Fgen (Real.sqrt 3) true true q p) y := by
    intro y hy; rw [Fgen_tt]; exact sc_open _ hs hlo hhi q p hq hp y hy
  have ft : ∀ y : Fin 3 → ℂ, y ≠ 0 → 0 < hform (Fgen (Real.sqrt 3) false true q p) y := by
    intro y hy; rw [Fgen_ft, hform_conj]
    exact sc_open _ hs hlo hhi q (-p) hq hp' _ (conj_ne_zero y hy)
  cases δ
  · rw [Fgen_false, hform_Jconj]
    cases σ
    · exact ft _ (Jconj_ne_zero x hx)
    · exact tt _ (Jconj_ne_zero x hx)
  · cases σ
    · exact ft x hx
    · exact tt x hx

end Boussinesq.Cubic
