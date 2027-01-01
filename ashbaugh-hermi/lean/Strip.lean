import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi by Codex. The comparison after Corollary 8.2
of tex/berezin-volume-shift.tex.

The interval has unit length and the energy is π² t². The order-two
Riesz sum divided by π⁴ runs over j = 1,...,floor t. An integral endpoint
adds zero. The normalized shift b represents an energy shift π² b.
The factor 8/15 includes the one-dimensional semiclassical constant.

The final theorem proves optimality for the interval sum. The lifting
inequality and passage to long planar rectangles are analytic inputs
in the paper and are outside this file.
-/

noncomputable section
namespace Strip
open Finset

/-- Squared positive part times its square root, i.e. the 5/2 power. -/
def phase (t b : ℝ) : ℝ :=
  (8/15) * (max (t^2-b) 0)^2 * Real.sqrt (max (t^2-b) 0)

def intervalSum (t : ℝ) : ℝ :=
  ∑ j ∈ range ⌊t⌋₊, (t^2 - ((j : ℝ) + 1)^2)^2

def valid (b : ℝ) : Prop := ∀ t : ℝ, 0 ≤ t → intervalSum t ≤ phase t b

private lemma phase_sq (t b : ℝ) :
    (phase t b)^2 = (64/225) * (max (t^2-b) 0)^5 := by
  unfold phase
  rw [mul_pow, Real.sq_sqrt (le_max_right _ _)]
  ring

private lemma phase_nonneg (t b : ℝ) : 0 ≤ phase t b := by
  unfold phase
  positivity

private lemma one_mode (t : ℝ) (ht : 1 ≤ t) :
    (t^2 - 1)^2 ≤ phase t (89/125) := by
  have hp : 0 ≤ t^2-1 := by nlinarith
  let u := 125*(t^2-1)/144
  have hu : 0 ≤ u := by unfold u; positivity
  have gap : 0 ≤ (u-1)^2 * (1024*u^3 + 203*u^2 + 22*u + 1) := by positivity
  have h : ((t^2 - 1)^2)^2 ≤ (phase t (89/125))^2 := by
    rw [phase_sq, max_eq_left (by linarith : 0 ≤ t^2 - 89/125)]
    apply sub_nonneg.mp
    calc
      0 ≤ (64/225)*(36/125)^5 * ((u-1)^2 * (1024*u^3 + 203*u^2 + 22*u + 1)) :=
        mul_nonneg (by norm_num) gap
      _ = _ := by unfold u; ring
  exact le_of_sq_le_sq h (phase_nonneg _ _)

-- Exact finite sum at an arbitrary threshold, including the two-mode case.
private def residual (n r : ℝ) :=
  n^3*(n-2)/2 + n/30 + n*r/3*(n*(6*n-7)+(3*n-8)*r)
    + (4*n^2-3)*r^3/3 + 5*n*r^4/3 + 8*r^5/15

private lemma expansion (t : ℝ) (n : ℕ) :
    8*t^5/15 - t^3 - ∑ j ∈ range n, (t^2 - ((j : ℝ)+1)^2)^2 =
      residual n (t-n) := by
  induction n with
  | zero => simp [residual]; ring
  | succ n ih =>
    rw [sum_range_succ, ← sub_sub, ih]
    push_cast
    unfold residual
    ring

private lemma residual_pos {n r : ℝ} (hn : 2 ≤ n) (hr : 0 ≤ r) (hr' : r ≤ 1) :
    0 < residual n r := by
  have hn' : 0 < n := by linarith
  have h0 : 0 ≤ n-2 := by linarith
  have h1 : 0 < n*(6*n-7)+(3*n-8)*r := by
    nlinarith [mul_nonneg h0 hr]
  have h2 : 0 < 4*n^2-3 := by nlinarith
  unfold residual
  positivity

-- The tangent lower bound for the power 5/2, proved by a square.
private lemma tangent (t : ℝ) (ht : 2 ≤ t) :
    8*t^5/15 - t^3 ≤ phase t (89/125) := by
  have ht' : 0 ≤ t := by linarith
  have h : 0 ≤ t^2 - 89/125 := by nlinarith
  let q := Real.sqrt (t^2 - 89/125)
  have hq : 0 ≤ q := Real.sqrt_nonneg _
  have sq : q^2 = t^2 - 89/125 := Real.sq_sqrt h
  unfold phase
  rw [max_eq_left h]
  change _ ≤ (8/15) * (t^2-89/125)^2 * q
  rw [← sq]
  have gap : 0 ≤ (q-t)^2*(2*q^3+4*q^2*t+6*q*t^2+3*t^3) := by positivity
  linarith only [gap, congrArg (fun x : ℝ => x * t^3) sq, pow_nonneg ht' 3]

private lemma one_sum {t : ℝ} (hl : 1 ≤ t) (hu : t < 2) :
    intervalSum t = (t^2 - 1)^2 := by
  have h : ⌊t⌋₊ = 1 := Nat.floor_eq_iff (by linarith : 0 ≤ t) |>.mpr
    ⟨by simpa using hl, by push_cast; linarith⟩
  simp [intervalSum, h]

/-- The inequality at the claimed shift, over the whole energy axis. -/
theorem interval_bound : valid (89/125) := by
  intro t ht
  by_cases h : t < 1
  · have hf : ⌊t⌋₊ = 0 := Nat.floor_eq_zero.mpr h
    simpa [intervalSum, hf] using phase_nonneg t (89/125)
  by_cases h' : t < 2
  · rw [one_sum (le_of_not_gt h) h']
    exact one_mode _ (le_of_not_gt h)
  have ht' : 2 ≤ t := le_of_not_gt h'
  have hn : 2 ≤ ⌊t⌋₊ := Nat.le_floor (by simpa using ht')
  have hn' : (2 : ℝ) ≤ (⌊t⌋₊ : ℝ) := by exact_mod_cast hn
  have hr : 0 ≤ t - (⌊t⌋₊ : ℝ) := sub_nonneg.mpr (Nat.floor_le ht)
  have hr' : t - (⌊t⌋₊ : ℝ) ≤ 1 := by linarith [Nat.lt_floor_add_one t]
  have hpos := residual_pos hn' hr hr'
  have hx := expansion t ⌊t⌋₊
  unfold intervalSum
  linarith only [hx, hpos, tangent t ht']

/-- The shift cannot be increased: the energy π²(269/125) already forbids it. -/
theorem necessary {b : ℝ} (hb : valid b) : b ≤ 89/125 := by
  let t := Real.sqrt (269/125)
  have ht : 0 ≤ t := Real.sqrt_nonneg _
  have hs : t^2 = 269/125 := Real.sq_sqrt (by norm_num)
  have hl : 1 ≤ t := by nlinarith
  have hu : t < 2 := by nlinarith
  have h := hb t ht
  rw [one_sum hl hu] at h
  have hp := pow_le_pow_left₀ (sq_nonneg _) h 2
  rw [phase_sq, hs] at hp
  by_contra! hbad
  have hlt : max (269/125-b) 0 < (36/25 : ℝ) :=
    max_lt (by linarith) (by norm_num)
  have hstrict := pow_lt_pow_left₀ hlt (le_max_right _ _) (by decide : 5 ≠ 0)
  linarith only [hp, hstrict]

/-- The valid dimensionless shifts are exactly those at most 89/125. -/
theorem valid_iff (b : ℝ) : valid b ↔ b ≤ 89/125 := by
  refine ⟨necessary, ?_⟩
  intro h t ht
  refine (interval_bound t ht).trans ?_
  apply le_of_sq_le_sq _ (phase_nonneg _ _)
  rw [phase_sq, phase_sq]
  gcongr

#print axioms interval_bound
#print axioms necessary
#print axioms valid_iff
end Strip

