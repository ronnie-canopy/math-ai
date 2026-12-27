import Mathlib

/-! IX.3.5. Scalar implications of the trace estimates.
The compactness argument, Sturm comparison, interval shooting,
and change of variables are separate inputs. -/

namespace Boussinesq.CriticalCost

/-- Two orthonormal states with squared projections p,q on the first
mode. Bessel gives p+q ≤ 1, all remaining modes cost at least a. -/
theorem pair_trace (a p q A B : ℝ) (ha : 0 ≤ a) (hb : p+q ≤ 1)
    (hA : -a*p+a*(1-p) ≤ A) (hB : -a*q+a*(1-q) ≤ B) :
    0 ≤ A+B := by
  nlinarith [mul_nonneg ha (sub_nonneg.mpr hb)]

/-- Control the transformed kinetic energy by the number of states. -/
theorem trace_cap {m T B : ℝ} (hm : 0 < m) (hb : B^2 ≤ m*T)
    (hf : 3*T ≤ 7/2*B + 5/4*m) : T < 17/8*m := by
  by_contra! h
  have hpos : 0 < 12*T - 5*m := by linarith
  have hsq : (12*T-5*m)^2 ≤ (14*B)^2 := by
    apply pow_le_pow_left₀ hpos.le _ 2
    linarith
  have hprod : 0 ≤ (8*T-17*m)*(18*T-5/4*m) := by
    apply mul_nonneg <;> linarith
  nlinarith [sq_pos_of_pos hm]

/-- The Dirichlet sum bound and the length estimate imply the
quadratic lower bound for every positive dimension m. -/
theorem quadratic {m T B S L Q : ℝ} (hm : 0 < m)
    (hb : B^2 ≤ m*T) (hf : 3*T ≤ 7/2*B+5/4*m)
    (hs : S^2 ≤ 4/5*L*Q)
    (hd : Real.pi^2*m*(m+1)*(2*m+1) ≤ 6*T*S^2) :
    5*Real.pi^2/51*(m+1)*(2*m+1) ≤ L*Q := by
  have cap := trace_cap hm hb hf
  have h1 := mul_le_mul_of_nonneg_right cap.le (sq_nonneg S)
  have h2 := mul_le_mul_of_nonneg_left hs hm.le
  apply le_of_mul_le_mul_left _ hm
  linarith

/-- Combine the orthogonal complement's kinetic energy with the
pointwise bound for one normalized linear combination. -/
theorem complement {D Q K T : ℝ} (hd : 0 < D)
    (h : D^2 + K^2 ≤ T) (hu : 3*T ≤ Q*D) : 6*K ≤ Q := by
  apply le_of_mul_le_mul_right _ hd
  nlinarith [sq_nonneg (D-K)]

end Boussinesq.CriticalCost
