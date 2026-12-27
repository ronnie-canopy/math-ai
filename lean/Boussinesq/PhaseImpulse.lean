import Mathlib

/-! #217. Eliminate the two positive segment lengths after multiplying
the two endpoint bounds by L. The analytic classification is external. -/
namespace Boussinesq.PhaseImpulse

theorem criterion {L Q U V : ℝ} (hL : 0 < L) (hQ : 0 < Q) :
    (∃ a x : ℝ, 0 < a ∧ 0 < x ∧ a + x = L ∧ Q*x ≤ U*a ∧ Q*a ≤ V*x) ↔
    0 < U ∧ 0 < V ∧ Q^2 ≤ U*V := by
  constructor
  · rintro ⟨a, x, ha, hx, _, h, k⟩
    have hu : 0 < U := pos_of_mul_pos_left (lt_of_lt_of_le (mul_pos hQ hx) h) ha.le
    have hv : 0 < V := pos_of_mul_pos_left (lt_of_lt_of_le (mul_pos hQ ha) k) hx.le
    refine ⟨hu, hv, le_of_mul_le_mul_right ?_ (mul_pos ha hx)⟩
    calc
      Q^2 * (a*x) = (Q*x)*(Q*a) := by ring
      _ ≤ (U*a)*(V*x) := mul_le_mul h k (by positivity) (by positivity)
      _ = U*V*(a*x) := by ring
  · rintro ⟨_, hv, h⟩
    refine ⟨L*V/(Q+V), L*Q/(Q+V), by positivity, by positivity, ?_, ?_, ?_⟩
    · field_simp
      ring
    · rw [← mul_div_assoc, ← mul_div_assoc]
      apply div_le_div_of_nonneg_right _ (by positivity)
      nlinarith [mul_le_mul_of_nonneg_left h hL.le]
    · exact le_of_eq (by ring)

end Boussinesq.PhaseImpulse
