import Mathlib

/-!
Minimal periods from integral winding numbers. An integral combination equal to one excludes shorter periods, and a common
divisor gives one. The criterion for periods and the lattice estimates are on paper, see notes/primitive-periods.md.
-/

namespace Boussinesq.PrimitivePeriods

/-- An integral linear functional taking the winding to 1 excludes shorter periods. -/
theorem leastOfBezout {ι : Type*} [Fintype ι] (freq : ι → ℝ) (a : ι → ℤ)
    {T t : ℝ} (Tpos : 0 < T) (tpos : 0 < t)
    (unit : ∑ i, (a i : ℝ) * (T * freq i) = 1)
    (period : ∀ i, ∃ z : ℤ, t * freq i = z) : T ≤ t := by
  choose z hz using period
  let k : ℤ := ∑ i, a i * z i
  have eq : T * k = t := by
    calc
      T * (k : ℝ) = ∑ i, T * ((a i : ℝ) * z i) := by
        simp [k, Finset.mul_sum]
      _ = ∑ i, t * ((a i : ℝ) * (T * freq i)) := by
        apply Finset.sum_congr rfl
        intro i _
        rw [← hz i]
        ring
      _ = t := by rw [← Finset.mul_sum, unit, mul_one]
  have pos : (0 : ℝ) < k := pos_of_mul_pos_right (eq.symm ▸ tpos) Tpos.le
  have kp : 0 < k := by exact_mod_cast pos
  have ge : (1 : ℝ) ≤ k := by exact_mod_cast (show 1 ≤ k by omega)
  calc
    T = T * 1 := by ring
    _ ≤ T * k := mul_le_mul_of_nonneg_left ge Tpos.le
    _ = t := eq

/-- A common winding divisor produces a shorter period. -/
theorem shorten {ι : Type*} (freq : ι → ℝ) {T : ℝ} (Tpos : 0 < T)
    (d : ℕ) (hd : 1 < d) (z : ι → ℤ)
    (hz : ∀ i, T * freq i = d * (z i : ℝ)) :
    0 < T / d ∧ T / d < T ∧ ∀ i, T / d * freq i = z i := by
  have h : (1 : ℝ) < d := by exact_mod_cast hd
  have hp : (0 : ℝ) < d := by linarith
  refine ⟨div_pos Tpos hp, div_lt_self Tpos h, ?_⟩
  intro i
  rw [div_mul_eq_mul_div, hz, mul_div_cancel_left₀ _ hp.ne']

/-- A derivative with trivial periods has no velocity at a branch without a pole of its primitive. -/
theorem velocity (f v : ℝ) (nonzero : f ≠ 0) (regular : v*f/2 = 0) : v = 0 := by
  exact (mul_eq_zero.mp (show v*f = 0 by linarith)).resolve_right nonzero

end Boussinesq.PrimitivePeriods
