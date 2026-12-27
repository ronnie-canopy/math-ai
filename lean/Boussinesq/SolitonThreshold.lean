import Mathlib

/-! Scalar estimates in #222. Residues, spectral positivity and limiting
Green kernels are analytic inputs. -/
namespace Boussinesq.SolitonThreshold

theorem denominator (r t : ℝ) :
    3*r^4/4 ≤ (r^2-t^2)^2+r^2*t^2 := by
  nlinarith [sq_nonneg (t^2-r^2/2)]

theorem ratio_bound {ι : Type*} (s : Finset ι) (a d w : ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hw : ∀ i ∈ s, 0 < w i)
    (hd : ∀ i ∈ s, w i ≤ 2*d i)
    (h : ∑ i ∈ s, a i / w i ≤ 1) :
    ∑ i ∈ s, a i / d i ≤ 2 := by
  calc
    _ ≤ ∑ i ∈ s, 2 * (a i / w i) := by
      apply Finset.sum_le_sum
      intro i hi
      have hp := hw i hi
      have hq := hd i hi
      have hd' : 0 < d i := by linarith
      rw [← mul_div_assoc, div_le_div_iff₀ hd' hp]
      nlinarith [mul_le_mul_of_nonneg_left hq (ha i hi)]
    _ ≤ 2 := by rw [← Finset.mul_sum]; linarith

theorem no_atom {m : ℝ} (hm : 0 ≤ m) (h : ∀ t : ℝ, 0 < t → m ≤ t) :
    m = 0 := by
  by_contra hn
  have hp : 0 < m/2 := by exact half_pos (lt_of_le_of_ne hm (Ne.symm hn))
  linarith [h (m/2) hp]

end Boussinesq.SolitonThreshold
