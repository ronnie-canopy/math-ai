import Boussinesq.Cubic

/-!
# Part I, Proposition 4.8: the remaining exact steps

* `jet_change`: with `T = [[1,0,0],[0,1,0],[q/2,0,1]]` (the modified jet `y = (u, u', u'' + q u/2)`),
  `(T M + T') T⁻¹` is the matrix of the modified system, so `q'` drops out. Here `M` is the jet matrix
  of `u''' + q u' + (q'/2) u + i p u = -i E u`, that is `L₃ u = -i E u` with `q₀ = i p`.
* `row3_zero_free`, `row4_zero_free`: `A + J Ā J` is nonnegative on vectors with first coordinate
  zero, for the last two rows. Its restriction is twice `[[4,5i],[-5i,7]]`, respectively twice
  `[[3,3i],[-3i,3]]` (`row3_restrict`, `row4_restrict`). At a zero of the central solution both
  forms are negative on its jet, which gives the contradiction in the proof.
* `rate_last`: `(11/20)(|λ|/2)^{1/3} > (√3/4)|λ|^{1/3}`, in the cubed form `(11/20)³ > 2 (√3/4)³`.
* `rate_second`: `((13/50)/(11/50))³ > 31/20`, the comparison of the second row with the former rate.
-/

namespace Boussinesq.Cubic

set_option linter.unusedSimpArgs false
set_option linter.unnecessarySeqFocus false

open Matrix Complex

theorem jet_change (q dq p E : ℂ) :
    (!![1, 0, 0; 0, 1, 0; q / 2, 0, 1] * !![0, 1, 0; 0, 0, 1; -I * (E + p) - dq / 2, -q, 0]
        + !![0, 0, 0; 0, 0, 0; dq / 2, 0, 0]) * !![1, 0, 0; 0, 1, 0; -q / 2, 0, 1]
      = !![0, 1, 0; -q / 2, 0, 1; -I * (E + p), -q / 2, 0] := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_three] <;> ring

theorem jet_change_inv (q : ℂ) :
    !![1, 0, 0; 0, 1, 0; q / 2, 0, 1] * !![1, 0, 0; 0, 1, 0; -q / 2, 0, (1 : ℂ)] = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_three] <;> ring

theorem row3_restrict :
    (A3 + Jm * A3.map (starRingEnd ℂ) * Jm) 1 1 = 8 ∧ (A3 + Jm * A3.map (starRingEnd ℂ) * Jm) 1 2 = 10 * I
      ∧ (A3 + Jm * A3.map (starRingEnd ℂ) * Jm) 2 2 = 14 := by
  refine ⟨?_, ?_, ?_⟩ <;>
  simp [A3, herm, Jm, Matrix.mul_apply, Fin.sum_univ_three, Complex.ext_iff, map_div₀, map_ofNat, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail, Matrix.map_apply] <;> norm_num

theorem row4_restrict :
    (A4 + Jm * A4.map (starRingEnd ℂ) * Jm) 1 1 = 6 ∧ (A4 + Jm * A4.map (starRingEnd ℂ) * Jm) 1 2 = 6 * I
      ∧ (A4 + Jm * A4.map (starRingEnd ℂ) * Jm) 2 2 = 6 := by
  refine ⟨?_, ?_, ?_⟩ <;>
  simp [A4, herm, Jm, Matrix.mul_apply, Fin.sum_univ_three, Complex.ext_iff, map_div₀, map_ofNat, Matrix.vecMul, dotProduct, Matrix.vecHead, Matrix.vecTail, Matrix.map_apply] <;> norm_num

theorem row3_zero_free (x : Fin 3 → ℂ) (hx : x 0 = 0) :
    0 ≤ hform (A3 + Jm * A3.map (starRingEnd ℂ) * Jm) x := by
  simp [hform, A3, herm, Jm, Matrix.mul_apply, Fin.sum_univ_three, dotProduct, mulVec, hx, map_ofNat,
    Matrix.vecMul, Matrix.vecHead, Matrix.vecTail, Matrix.map_apply]
  nlinarith [sq_nonneg (4 * (x 1).re - 5 * (x 2).im), sq_nonneg (4 * (x 1).im + 5 * (x 2).re),
    sq_nonneg (x 2).re, sq_nonneg (x 2).im]

theorem row4_zero_free (x : Fin 3 → ℂ) (hx : x 0 = 0) :
    0 ≤ hform (A4 + Jm * A4.map (starRingEnd ℂ) * Jm) x := by
  simp [hform, A4, herm, Jm, Matrix.mul_apply, Fin.sum_univ_three, dotProduct, mulVec, hx, map_ofNat,
    Matrix.vecMul, Matrix.vecHead, Matrix.vecTail, Matrix.map_apply]
  nlinarith [sq_nonneg ((x 1).re - (x 2).im), sq_nonneg ((x 1).im + (x 2).re)]

theorem rate_last : (11 / 20 : ℝ) ^ 3 > 2 * (Real.sqrt 3 / 4) ^ 3 := by
  have h3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hs : 0 ≤ Real.sqrt 3 := Real.sqrt_nonneg 3
  have hlt : Real.sqrt 3 < 1.7321 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  nlinarith [mul_nonneg hs hs]

theorem rate_second : ((13 / 50 : ℝ) / (11 / 50)) ^ 3 > 31 / 20 := by norm_num

end Boussinesq.Cubic
