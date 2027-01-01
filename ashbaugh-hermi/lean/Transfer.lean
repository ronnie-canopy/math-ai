import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Algebra.InfiniteSum.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
Research notes for Lotfi Hermi. Four times h times the first Riesz mean at z is at most the second at z + h, and
three bounds for x²/(x²+5). The first step occurs in Section 3 of tex/berezin-volume-shift.tex. The three bounds
belong to an earlier version of that paper, which no longer needs them.
-/

namespace Riesz
theorem shortChord (x : ℝ) (h : x ≤ 2) :
    x^2 / (x^2+5) ≤ x^2*(4-x)/16 := by
  have h₁ : 16 ≤ (4-x)*(x^2+5) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (x-1))]
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left h₁ (sq_nonneg x)]

theorem middleChord (x : ℝ) (a : 2 ≤ x) (b : x ≤ 3) :
    x^2 / (x^2+5) ≤ 1-1/x := by
  have hx : 0 < x := by linarith
  field_simp
  nlinarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b)]

theorem longChord (x : ℝ) (h : 3 ≤ x) :
    x^2 / (x^2+5) ≤ 1-1/(x-1)^2 := by
  have hx : 0 < x-1 := by linarith
  field_simp
  nlinarith [sq_nonneg (x-3)]

theorem shiftSquare (x h : ℝ) : 4*h*x ≤ (x+h)^2 := by
  nlinarith [sq_nonneg (x-h)]
theorem finiteTransfer {ι : Type*} (s : Finset ι) (eig : ι → ℝ) (z h : ℝ)
    (hh : 0 ≤ h) :
    4*h*(∑ i ∈ s, max (z-eig i) 0) ≤ ∑ i ∈ s, (max (z+h-eig i) 0)^2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  by_cases hi : 0 ≤ z-eig i
  · rw [max_eq_left hi, max_eq_left (show 0 ≤ z+h-eig i by linarith)]
    nlinarith [shiftSquare (z-eig i) h]
  · rw [max_eq_right (le_of_not_ge hi), mul_zero]
    exact sq_nonneg _
/-- Cut both sums off at the same sublevel. Multiplicities are allowed. -/
theorem spectralTransfer {ι : Type*} (eig : ι → ℝ)
    (finiteBelow : ∀ t : ℝ, {i | eig i < t}.Finite) (z h : ℝ) (hh : 0 ≤ h) :
    4*h*(∑' i, max (z-eig i) 0) ≤ ∑' i, (max (z+h-eig i) 0)^2 := by
  classical
  let s := (finiteBelow (z+h)).toFinset
  have outside (i : ι) (hi : i ∉ s) : z+h ≤ eig i := by
    simpa [s] using hi
  rw [tsum_eq_sum (s := s) (fun i hi => max_eq_right (show z-eig i ≤ 0 by
    linarith [outside i hi]))]
  rw [tsum_eq_sum (s := s) (fun i hi => show (max (z+h-eig i) 0)^2 = 0 by
    rw [max_eq_right (sub_nonpos.mpr (outside i hi)), zero_pow (by decide)])]
  exact finiteTransfer s eig z h hh
end Riesz
#print axioms Riesz.spectralTransfer
#print axioms Riesz.finiteTransfer
#print axioms Riesz.shortChord
#print axioms Riesz.middleChord
#print axioms Riesz.longChord
#print axioms Riesz.shiftSquare
