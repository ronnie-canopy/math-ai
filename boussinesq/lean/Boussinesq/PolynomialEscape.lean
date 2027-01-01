import Mathlib

/-!
Paper X, Corollary 5.1(i). The sum of the multiplicities is at most the dimension of the polynomial space, given enough
eigenvectors at each energy. Their construction is on paper, see notes/first-coefficient-removal.md.
-/

namespace Boussinesq.PolynomialEscape
open Module

/-- The local operator on polynomials projected to their first m jets
has enough eigenvectors at each surviving energy to count multiplicities. -/
theorem count {V : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    (T : Module.End ℂ V) (F : Finset ℂ) (r : ℂ → ℕ)
    (h : ∀ e ∈ F, r e ≤ finrank ℂ (T.eigenspace e)) :
    ∑ e ∈ F, r e ≤ finrank ℂ V := by
  classical
  refine (Finset.sum_le_sum h).trans ?_
  have aux : ∀ s : Finset ℂ, ∑ e ∈ s, finrank ℂ (T.eigenspace e) =
      finrank ℂ (⨆ e ∈ s, T.eigenspace e : Submodule ℂ V) := by
    intro s
    induction s using Finset.induction_on with
    | empty => rw [Finset.sum_empty, ← Finset.sup_eq_iSup, Finset.sup_empty, finrank_bot]
    | @insert e s hs ih =>
      have hd := T.eigenspaces_iSupIndep.disjoint_biSup (y := (s : Set ℂ)) hs
      change Disjoint (T.eigenspace e) (⨆ i ∈ s, T.eigenspace i) at hd
      have hx := Submodule.finrank_sup_add_finrank_inf_eq (T.eigenspace e)
        (⨆ i ∈ s, T.eigenspace i)
      rw [hd.eq_bot, finrank_bot, add_zero] at hx
      rw [Finset.sum_insert hs, ih, ← hx]
      rw [← Finset.sup_eq_iSup, ← Finset.sup_eq_iSup, Finset.sup_insert]
  rw [aux]
  exact Submodule.finrank_le _

end Boussinesq.PolynomialEscape
