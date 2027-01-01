import Mathlib

/-!
Paper X, Theorem 4.1. Two slopes in a given interval that avoid all exceptional energies, by the finiteness of the roots of a
polynomial. The determinant and the analytic argument are on paper, see notes/scalar-removal.md.
-/

namespace Boussinesq.ScalarRemoval

open Polynomial

/-- First choose a slope making the energy polynomial nonzero at zero.
Then one second slope works at all its exceptional energies simultaneously. -/
theorem twoSlopes (P Q : ℝ → ℝ[X]) (R : ℝ[X]) (hR : R ≠ 0)
    (hP : ∀ t, (P t).eval 0 = R.eval t) (hQ : ∀ e, Q e ≠ 0)
    {a b : ℝ} (hab : a < b) :
    ∃ t ∈ Set.Ioo a b, ∃ u ∈ Set.Ioo a b, ∀ e : ℝ,
      (P t).eval e ≠ 0 ∨ (Q e).eval u ≠ 0 := by
  obtain ⟨t, ht, hn⟩ := (Set.Ioo_infinite hab).exists_notMem_finite
    (finite_setOfPred_isRoot hR)
  have hp : P t ≠ 0 := by
    intro h
    apply hn
    change R.eval t = 0
    rw [← hP, h, eval_zero]
  have hf : (⋃ e ∈ {x | IsRoot (P t) x}, {x | IsRoot (Q e) x}).Finite :=
    (finite_setOfPred_isRoot hp).biUnion (fun e _ => finite_setOfPred_isRoot (hQ e))
  obtain ⟨u, hu, h⟩ := (Set.Ioo_infinite hab).exists_notMem_finite hf
  refine ⟨t, ht, u, hu, fun e => ?_⟩
  by_cases he : (P t).eval e = 0
  · right
    intro hz
    exact h (Set.mem_iUnion₂.mpr ⟨e, he, hz⟩)
  · exact Or.inl he

end Boussinesq.ScalarRemoval
