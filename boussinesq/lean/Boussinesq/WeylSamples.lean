import Mathlib

/-! #319. Algebraic part of the Fourier multiplier bound for the paired
box convolutions. The sine estimate and convergence are on paper. -/
namespace Boussinesq.WeylSamples

theorem small (t : ℝ) (ht' : t ≤ 2) :
    (1 + t/4) * (1 - t/8)^2 ≤ 1 := by
  have h : 0 ≤ t^2 * (12-t) := mul_nonneg (sq_nonneg t) (by linarith)
  linarith

theorem large (t : ℝ) (ht : 2 ≤ t) : 1 + t/4 ≤ t := by
  linarith

theorem sineMajorant (t : ℝ) (ht : 0 ≤ t) (ht' : t ≤ 2) :
    1 - t/6 + t^2/120 ≤ 1 - t/8 := by
  nlinarith

end Boussinesq.WeylSamples
