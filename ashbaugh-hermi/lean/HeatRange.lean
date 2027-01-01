import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi by Codex. Interpolation between two heat times, for the heat comparisons in Section 3 of
tex/eigenvalue-mean-shifts.tex. Curvature bounds and positive gaps at both ends are hypotheses.
-/

namespace HeatRange
open Set

/-- The center c can be moved toward the less favorable endpoint.
Only the scalar comparison requires derivatives. -/
theorem interval {a b C : ℝ} (c : ℝ) (hC : 0 ≤ C)
    {u d dd z : ℝ → ℝ} (hu : ContinuousOn u (Icc a b))
    (hd : ∀ x ∈ interior (Icc a b), HasDerivAt u (d x) x)
    (hdd : ∀ x ∈ interior (Icc a b), HasDerivAt d (dd x) x)
    (bound : ∀ x ∈ interior (Icc a b), dd x ≤ C)
    (hz : ConvexOn ℝ (Icc a b) z)
    (ha : C/2*(a-c)^2 < u a - z a) (hb : C/2*(b-c)^2 < u b - z b)
    {t : ℝ} (ht : t ∈ Icc a b) : z t < u t := by
  let g := fun x => u x - C/2*(x-c)^2
  have hg : ConcaveOn ℝ (Icc a b) g := by
    refine concaveOn_of_hasDerivWithinAt2_nonpos (convex_Icc a b)
      (f' := fun x => d x - C*(x-c)) (f'' := fun x => dd x - C)
      (hu.sub (by fun_prop)) ?_ ?_ (fun x hx => sub_nonpos.mpr (bound x hx))
    · intro x hx
      have h := (hd x hx).sub ((((hasDerivAt_id' x).sub_const c).pow 2).const_mul (C/2))
      have eq : C * (x-c) = C/2 * ((↑(2:ℕ) : ℝ) * (x-c)^(2-1:ℕ) * 1) := by norm_num; ring
      rw [eq]
      exact h.hasDerivWithinAt
    · intro x hx
      simpa only [mul_one] using! ((hdd x hx).sub (((hasDerivAt_id' x).sub_const c).const_mul C)).hasDerivWithinAt
  have hab := ht.1.trans ht.2
  have h := (hg.sub hz).min_le_of_mem_Icc (left_mem_Icc.mpr hab) (right_mem_Icc.mpr hab) ht
  simp only [Pi.sub_apply, g] at h
  have k := lt_of_lt_of_le (lt_min (by linarith : (0:ℝ) < u a - C/2*(a-c)^2 - z a)
    (by linarith)) h
  linarith [mul_nonneg (div_nonneg hC (by norm_num : (0:ℝ) ≤ 2)) (sq_nonneg (t-c))]

end HeatRange
#print axioms HeatRange.interval
