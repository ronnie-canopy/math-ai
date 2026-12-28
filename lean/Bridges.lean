import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Algebra.InfiniteSum.Order
import Mathlib.Tactic

/-! Prepared for Lotfi Hermi. Two interfaces with the scalar results in
Shift.lean and Cube.lean. The spectral formulas themselves are inputs. -/
open Real Filter
namespace Bridges

/-- The full Riesz bound implies the finite-subset hypothesis of Shift.sharp_shift.
Growth of the sequence rules out a spurious zero from a nonsummable tsum. -/
theorem berezin {eig : ℕ → ℝ} {d P₁ : ℝ} (growth : Tendsto eig atTop atTop)
    (full : ∀ z : ℝ, 0 < z →
      (∑' i, max (z-eig i) 0) ≤ z/(d/2+1)*(z/P₁)^(d/2)*(1-2*d/(d+√(d^2+48*z/(d+2))))) :
    ∀ z : ℝ, 0 < z → ∀ s : Finset ℕ, ∑ i ∈ s, max (z-eig i) 0 ≤
      z/(d/2+1)*(z/P₁)^(d/2)*(1-2*d/(d+√(d^2+48*z/(d+2)))) := by
  intro z hz s
  obtain ⟨N,hN⟩ := eventually_atTop.1 (growth.eventually (eventually_ge_atTop z))
  have hsum : Summable (fun i => max (z-eig i) 0) := by
    apply summable_of_ne_finset_zero (s := Finset.range N)
    intro i hi
    rw [Finset.mem_range, not_lt] at hi
    exact max_eq_right (sub_nonpos.mpr (hN i hi))
  exact (hsum.sum_le_tsum s (fun i _ => le_max_right _ _)).trans (full z hz)

/-- For unit coordinate energies the cube has λ₁=d and λ_(d+1)=d+3.
The left side matches the conclusion of Cube.cube. -/
theorem cube_failure {d B b : ℝ} (hd : 0 < d) (hB : 0 < B) (hb : 0 < b) :
    (3/d+b)^d < B^d*(d+1)^2 ↔
      d+3 < d*B*(d+1)^(2/d)+(1-b)*d := by
  have hpow : (B*(d+1)^(2/d))^d = B^d*(d+1)^2 := by
    rw [mul_rpow hB.le (by positivity), ← rpow_mul (by linarith), div_mul_cancel₀ _ hd.ne']
    norm_cast
  rw [← hpow, rpow_lt_rpow_iff (by positivity) (by positivity) hd]
  rw [← lt_sub_iff_add_lt, div_lt_iff₀ hd]
  constructor <;> intro h <;> linarith

end Bridges
#print axioms Bridges.berezin
#print axioms Bridges.cube_failure
