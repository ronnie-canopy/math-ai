import Mathlib

/-! The scalar limiting step for the mixed flux estimate in #227. -/
namespace Boussinesq.MeanMultiplicity
open Filter Topology

theorem radical {a b g : ℕ → ℝ} {A C M : ℝ}
    (ha : Tendsto a atTop (𝓝 A)) (hb : Tendsto b atTop (𝓝 0))
    (pos : ∀ j, 0 ≤ C * b j) (bound : ∀ j, g j ≤ M)
    (flux : ∀ j, a j ^ 2 ≤ C * b j * g j) : A = 0 := by
  have h := le_of_tendsto_of_tendsto (ha.pow 2)
    ((tendsto_const_nhds.mul hb).mul (tendsto_const_nhds (x := M)))
    (Eventually.of_forall fun j => (flux j).trans
      (mul_le_mul_of_nonneg_left (bound j) (pos j)))
  nlinarith [show A ^ 2 ≤ 0 by simpa using h]

end Boussinesq.MeanMultiplicity

namespace Boussinesq.MeanMultiplicity

/-- Combine the two mixed pairings and the error of replacing one jet by
the other. Here p is the projected norm and δ bounds the least flux singular value. -/
theorem projection {a b r c p g h k γ δ : ℝ}
    (hp : 0 < p) (hc : 0 ≤ c) (hd : 0 ≤ δ) (hg : 0 ≤ γ)
    (lower : δ*p ≤ a+b+r)
    (left : a^2 ≤ c*p*g) (right : b^2 ≤ c*p*h) (err : r^2 ≤ c*p*k)
    (cost : γ*(g+h+k) ≤ 1) : γ*δ^2*p ≤ 3*c := by
  have hs : (δ*p)^2 ≤ (a+b+r)^2 :=
    pow_le_pow_left₀ (mul_nonneg hd hp.le) lower 2
  have hu : (δ*p)^2 ≤ 3*(c*p)*(g+h+k) := by
    nlinarith [sq_nonneg (a-b), sq_nonneg (a-r), sq_nonneg (b-r)]
  apply le_of_mul_le_mul_right _ hp
  calc
    γ*δ^2*p*p = γ*(δ*p)^2 := by ring
    _ ≤ γ*(3*(c*p)*(g+h+k)) := mul_le_mul_of_nonneg_left hu hg
    _ = 3*c*p*(γ*(g+h+k)) := by ring
    _ ≤ 3*c*p := mul_le_of_le_one_right (by positivity) cost

end Boussinesq.MeanMultiplicity
