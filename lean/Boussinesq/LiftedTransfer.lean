import Mathlib

/-! #304. A finite collection of possible errors has a common correction
in a generating additive submonoid. The analytic construction of the monoid
of central transfers and the error bound are not formalized. -/
namespace Boussinesq.LiftedTransfer

variable {G : Type*} [AddCommGroup G]

theorem translate (H : AddSubmonoid G)
    (gen : ∀ e : G, ∃ h : G, h ∈ H ∧ h + e ∈ H) (F : Finset G) :
    ∃ p : G, p ∈ H ∧ ∀ e ∈ F, p + e ∈ H := by
  classical
  induction F using Finset.induction_on with
  | empty => exact ⟨0, H.zero_mem, by simp⟩
  | @insert a F _ ih =>
    obtain ⟨p, hp, he⟩ := ih
    obtain ⟨q, hq, ha⟩ := gen a
    refine ⟨p + q, H.add_mem hp hq, ?_⟩
    intro e h
    rcases Finset.mem_insert.mp h with rfl | hf
    · rw [add_assoc]
      exact H.add_mem hp ha
    · rw [add_right_comm]
      exact H.add_mem (he e hf) hq

theorem fill (H : AddSubmonoid G)
    (gen : ∀ e : G, ∃ h : G, h ∈ H ∧ h + e ∈ H) (F : Finset G)
    (C : Set G) (approx : ∀ x ∈ C, ∃ e ∈ F, x - e ∈ H) :
    ∃ p ∈ H, ∀ x ∈ C, p + x ∈ H := by
  obtain ⟨p, hp, corr⟩ := translate H gen F
  refine ⟨p, hp, ?_⟩
  intro x hx
  obtain ⟨e, he, h⟩ := approx x hx
  have hsum := H.add_mem (corr e he) h
  rwa [add_assoc, add_sub_cancel] at hsum

end Boussinesq.LiftedTransfer
