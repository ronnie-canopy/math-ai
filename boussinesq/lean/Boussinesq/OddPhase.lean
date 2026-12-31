import Mathlib

/-! Uniform nonresonant sum bound in VII.5.11 and rational bounds in IV.4.1. -/
namespace Boussinesq.OddPhase

theorem mode (z u : ℂ) (hz : ‖z‖ = 1) (hu : ‖u‖ = 1)
    (hne : z ≠ 1) (n : ℕ) :
    ‖u * ∑ j ∈ Finset.range n, z^j‖ ≤ 2 / ‖z - 1‖ := by
  apply (le_div_iff₀ (norm_pos_iff.mpr (sub_ne_zero.mpr hne))).mpr
  rw [norm_mul, hu, one_mul, ← norm_mul, geom_sum_mul]
  apply (norm_sub_le _ _).trans
  rw [norm_pow, hz, one_pow, norm_one]
  norm_num

theorem circular :
    (0.3558 * (1 + (7/20)^2) : ℝ) < 0.3995 ∧
    (0.4133 : ℝ) < 7/20 * (15/8 - 4/15 - 0.4272) ∧
    (4/15 + 7/20 * 0.3558 : ℝ) < 0.3913 ∧
    (1.73206 * 3 * 1.43263 - 1.875 * (3.14159 / 6 + 1.20162) : ℝ)
      / 3.14159 < 1.34 ∧
    (2 * (1.34 + 0.1461 + 0.3913) : ℝ) / 0.8754 < 4.3 ∧
    (0.8754 : ℝ) < 2 * (7/17 + (7/17)^3/3 + (7/17)^5/5 +
                            (7/17)^7/7 + (7/17)^9/9 + (7/17)^11/11) := by
  norm_num

end Boussinesq.OddPhase
