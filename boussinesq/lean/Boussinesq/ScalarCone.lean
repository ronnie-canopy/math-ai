import Mathlib

/-! IX.6.2. The two Cauchy bounds on the split interval are inputs.
The flow and the parametrization of null vectors are outside Lean. -/

namespace Boussinesq.ScalarCone

theorem displacement {d p q h L length gain : ℝ}
    (hd : 0 ≤ d) (tri : d ≤ p + q) (hh : 0 < h)
    (split : h^2 * L = length * gain)
    (early : 3 * h * p^2 ≤ length * gain)
    (late : 3 * q^2 ≤ h * L) :
    9 * d^4 ≤ 16 * length * gain * L := by
  have hp : 3 * p^2 ≤ h * L := by
    apply le_of_mul_le_mul_left _ hh
    nlinarith only [early, split]
  have hb : 3 * d^2 ≤ 4 * h * L := by
    have hs := pow_le_pow_left₀ hd tri 2
    nlinarith only [hs, hp, late, sq_nonneg (p-q)]
  calc
    _ = (3*d^2)^2 := by ring
    _ ≤ (4*h*L)^2 := pow_le_pow_left₀ (by positivity) hb 2
    _ = 16 * (h^2*L) * L := by ring
    _ = _ := by rw [split]; ring

theorem strict {a x r : ℝ} (ha : 1 < a) (hx : 0 ≤ x) (hr : a+x ≤ r) :
    x < r^3 * (a*r-1) := by
  have h : 1 ≤ r := by linarith
  have hr3 : 1 ≤ r^3 := one_le_pow₀ h
  have ht : x < a*r-1 := by nlinarith
  exact ht.trans_le (le_mul_of_one_le_left (by linarith) hr3)

end Boussinesq.ScalarCone
