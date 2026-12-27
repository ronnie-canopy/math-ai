import Mathlib

/-! #296. The low-frequency weighted sum in the shifted Plancherel proof.
Here q is the reciprocal golden ratio, u the squared envelope. -/
namespace Boussinesq.GoldenThreshold

open Finset

theorem budget (q : ℝ) (hq : q^2 + q = 1) (m : ℕ) :
    (∑ j ∈ range m, q^(j+2)) = 1-q^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih, pow_succ q m, pow_add q m 2]
    linear_combination q^m * hq

theorem weighted (q u t : ℝ) (m : ℕ) (hm : 1 ≤ m)
    (hq : q^2 + q = 1) (hp : 0 < q) (hu : q^2 ≤ u) (hu1 : u ≤ 1)
    (ht : 0 ≤ t) (htu : t ≤ u) :
    (∑ j ∈ range m, q^(j+2) * t^(m-1-j)) ≤ u := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : m ≠ 0)
  rw [sum_range_succ, show k.succ - 1 = k by omega, Nat.sub_self, pow_zero, mul_one]
  have step : (∑ j ∈ range k, q^(j+2) * t^(k-j)) ≤
      (∑ j ∈ range k, q^(j+2)) * u := by
    rw [sum_mul]
    apply sum_le_sum
    intro j hj
    have h : j < k := mem_range.mp hj
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    exact (pow_le_of_le_one ht (htu.trans hu1) (by omega : k-j ≠ 0)).trans htu
  rw [budget q hq] at step
  rw [pow_add q k 2]
  nlinarith only [step, mul_le_mul_of_nonneg_left hu (pow_nonneg hp.le k)]

theorem angular_loss {x d : ℝ} (hx : 3/4 ≤ x) (hx1 : x ≤ 1)
    (hd : 0 ≤ d) (hb : d ≤ 8/3*(1-x)) : x ≤ Real.cos d := by
  have hs := pow_le_pow_left₀ hd hb 2
  have h : 1 - d^2/2 ≤ Real.cos d := Real.one_sub_sq_div_two_le_cos
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hx1)]

end Boussinesq.GoldenThreshold
