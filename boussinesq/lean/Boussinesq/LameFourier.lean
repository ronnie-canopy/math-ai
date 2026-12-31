import Mathlib

/-! Algebra in notes/lame-fourier.md. The analytic expansions are inputs. -/
namespace Boussinesq.LameFourier
open Polynomial

/-- Twice the t-exponent of a path from the low mode k through l to
a high mode h, including the half-period translation at the source. -/
theorem modeBound (j k l h : ℤ) (high : j ≤ |h|) :
    2*j - |k| ≤ |k-l| + |l-h| + |h| := by
  have h₁ := abs_add_le (k-l) (l-h)
  have h₂ := abs_add_le (h-k) k
  rw [sub_add_sub_cancel, abs_sub_comm k h] at h₁
  rw [sub_add_cancel] at h₂
  omega

/-- Cancellation of the apparent pole of the constant mode after imposing
the elliptic condition at w = 1. -/
theorem zeroMode (w : ℂ) (hw : w ≠ 0) (h₁ : w ≠ 1) :
    (w+1)/(w-1)*(w+w⁻¹-2) = w-w⁻¹ := by
  have h := sub_ne_zero.mpr h₁
  field_simp
  ring

/-- The growing Fourier mode prevents vanishing to the regular Frobenius
order, for every character except the two signs. -/
theorem obstruction (n j : ℕ) (bound : j ≤ n) (P : ℂ[X]) (deg : P.natDegree ≤ j)
    (c w : ℂ) (hc : c ≠ 0) (hw : w ≠ 0) (hp : w ≠ 1) (hm : w ≠ -1)
    (top : P.coeff j = c*(w-w⁻¹)) :
    ¬ (X - C (1 : ℂ))^(n+1) ∣ P := by
  have diff : w-w⁻¹ ≠ 0 := by
    intro h
    have he : w*w = 1 := by
      calc
        w*w = w⁻¹*w := congrArg (fun z : ℂ => z*w) (sub_eq_zero.mp h)
        _ = 1 := inv_mul_cancel₀ hw
    have hn := mul_ne_zero (sub_ne_zero.mpr hp) (sub_ne_zero.mpr hm)
    apply hn
    linear_combination he
  have nz : P ≠ 0 := by
    intro h
    rw [h, coeff_zero] at top
    exact mul_ne_zero hc diff top.symm
  intro dv
  have h := natDegree_le_of_dvd dv nz
  rw [natDegree_pow, natDegree_X_sub_C, mul_one] at h
  omega

end Boussinesq.LameFourier
