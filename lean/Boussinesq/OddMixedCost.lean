import Mathlib

/-! Scalar steps for #230. The two integral inequalities are analytic inputs. -/
namespace Boussinesq.OddMixedCost

/-- High frequency comparison for either branch of the weight. -/
theorem high {κ h : ℝ} (hh : 0 < h) (big : 1 ≤ κ*h)
    {a m : ℕ} (ha : a ≤ m) :
    κ^a ≤ h^m / h^a * κ^m := by
  have hp : (κ*h)^a ≤ (κ*h)^m := pow_le_pow_right₀ big ha
  rw [mul_pow, mul_pow] at hp
  rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity), mul_comm (h^m)]
  exact hp

/-- Choose the counting mesh only after the flux constant is fixed. -/
theorem absorb {A B C M t : ℝ} (ha : 0 ≤ A) (hb : 0 ≤ B) (ht : 0 ≤ t) (hc : 0 ≤ C)
    (flux : A ≤ C*B) (count : B ≤ M + t*A) (small : 2*t*C ≤ 1) :
    A + B ≤ 2*(1+C)*M := by
  have hA : A ≤ 2*C*M := by
    nlinarith [mul_le_mul_of_nonneg_left count hc,
      mul_le_mul_of_nonneg_right small ha]
  have hB : B ≤ 2*M := by
    nlinarith [mul_le_mul_of_nonneg_left flux ht, mul_le_mul_of_nonneg_right small hb]
  linarith

end Boussinesq.OddMixedCost
