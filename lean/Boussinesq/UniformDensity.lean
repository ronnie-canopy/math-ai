import Mathlib

/-! #295. Scalar estimates after the Fourier multiplier bounds.
The shifted resolvent, interpolation and Fourier integration are analytic inputs. -/
namespace Boussinesq.UniformDensity

theorem floor_mass (n : ℕ) (hn : 9 ≤ n) :
    2 * (n : ℝ) * (3/4 : ℝ)^(n-1) ≤ 2 := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    have h : (9 : ℝ) ≤ n := by exact_mod_cast hn
    have hstep : 2 * ((n : ℝ) + 1) * (3/4) ≤ 2*n := by linarith
    rw [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one]
    calc
      _ = 2 * ((n : ℝ) + 1) * (3/4) * (3/4)^(n-1) := by
        conv => lhs; arg 2; rw [show n = n-1+1 by omega, pow_succ]
        ring
      _ ≤ _ := (mul_le_mul_of_nonneg_right hstep (by positivity)).trans ih

theorem mass (n : ℕ) (hn : 9 ≤ n) :
    2 * (n : ℝ) * (3/4 : ℝ)^(n-1) +
    11/5 * (n : ℝ) * (1/((n : ℝ)-1) + 1/((n : ℝ)+1)) ≤ 13/2 := by
  have h : (9 : ℝ) ≤ n := by exact_mod_cast hn
  have a : 0 < (n : ℝ)-1 := by linarith
  have b : 0 < (n : ℝ)+1 := by linarith
  have tail : (n : ℝ) * (1/((n : ℝ)-1) + 1/((n : ℝ)+1)) ≤ 81/40 := by
    field_simp
    nlinarith
  linarith [floor_mass n hn]

theorem positive {b e g : ℝ} (hb : b ≤ 1/5) (he : 0 ≤ e)
    (h : 2 * Real.pi * (1 - 5*b/4) * e ≤ (13/2)*(5/4)^2*b)
    (diag : 1/2 - e ≤ g) : 1/16 < g := by
  have p : 31/10 < Real.pi := by linarith [Real.pi_gt_d2]
  have x : 2 * (31/10) * (3/4) ≤ 2 * Real.pi * (1 - 5*b/4) := by
    nlinarith [mul_nonneg (le_of_lt Real.pi_pos) (show 0 ≤ 1/5-b by linarith)]
  linarith [mul_le_mul_of_nonneg_right x he]

end Boussinesq.UniformDensity
