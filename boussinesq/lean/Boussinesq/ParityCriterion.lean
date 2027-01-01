import Mathlib

/-!
Paper X, Section 5. Dimension and parity inferences for the criterion in odd order. The rank of the Wronskian and the
spectral arguments are on paper, see notes/odd-parity-criterion.md.
-/

namespace Boussinesq.ParityCriterion
open Module

/-- In the flux annihilator W, let C be the common space and P its
polynomial subspace constraint. The first variation bounds codim P by
one if C is not contained in P. -/
theorem fill {W : Type*} [AddCommGroup W] [Module ℝ W] [FiniteDimensional ℝ W]
    (C P : Submodule ℝ W) (h : ¬ C ≤ P) (hr : finrank ℝ W ≤ finrank ℝ P + 1) :
    C ⊔ P = ⊤ ∧ finrank ℝ C = finrank ℝ (C ⊓ P : Submodule ℝ W) + 1 := by
  have hs : P < C ⊔ P := lt_of_le_of_ne le_sup_right (by
    intro e
    exact h (sup_le_iff.mp e.symm.le).1)
  have ht := Submodule.finrank_lt_finrank_of_lt hs
  have hu := (C ⊔ P : Submodule ℝ W).finrank_le
  have he := Submodule.finrank_sup_add_finrank_inf_eq C P
  constructor
  · exact Submodule.eq_top_of_finrank_eq (by omega)
  · omega

/-- The extra dimension occurs precisely for odd excess in the filled case. -/
theorem minimum (d r initial : ℕ) (filled : Prop) [Decidable filled]
    (hd : d ≤ r) (hi : r ≤ initial) (he : d < r → filled ∧ r = d+1)
    (hp : filled → initial % 2 = r % 2) :
    r = d + if filled then (initial - d) % 2 else 0 := by
  split
  · rename_i h
    specialize hp h
    by_cases ht : d < r
    · have := (he ht).2
      omega
    · omega
  · rename_i h
    have hn : ¬ d < r := fun ht => h (he ht).1
    omega

end Boussinesq.ParityCriterion

namespace Boussinesq.ParityCriterion
open Module

/-- Two real exterior subspaces containing a common line must both
have dimension k if their sum contains the transfer image of rank 2k-1. -/
theorem exteriors {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    (L R Z : Submodule ℝ V) (k : ℕ) (hl : finrank ℝ L ≤ k) (hr : finrank ℝ R ≤ k)
    (hi : 0 < finrank ℝ (L ⊓ R : Submodule ℝ V)) (hz : Z ≤ L ⊔ R)
    (h : finrank ℝ Z + 1 = 2*k) : finrank ℝ L = k ∧ finrank ℝ R = k := by
  have hd := Submodule.finrank_sup_add_finrank_inf_eq L R
  have hm := Submodule.finrank_mono hz
  omega

end Boussinesq.ParityCriterion
