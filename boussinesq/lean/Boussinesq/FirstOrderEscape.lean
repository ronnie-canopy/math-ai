import Mathlib

/-!
Paper X, Corollary 5.1(ii). The dimension count that excludes an injective scalar evaluation on the flux annihilator at
a positive intersection. The variation and the differential equations are on paper, see notes/first-coefficient-removal.md.
-/

namespace Boussinesq.FirstOrderEscape
open Module

/-- At a positive intersection the flux annihilator admits no injective
scalar evaluation. The dimension of the annihilator is a hypothesis. -/
theorem noInjection {V : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    (L R W : Submodule ℂ V) (k : ℕ) (hn : finrank ℂ V = 2*k+1)
    (hl : finrank ℂ L ≤ k) (hr : finrank ℂ R ≤ k)
    (hw : finrank ℂ W + finrank ℂ (L ⊔ R : Submodule ℂ V) = finrank ℂ V)
    (hi : 0 < finrank ℂ (L ⊓ R : Submodule ℂ V)) (ev : W →ₗ[ℂ] ℂ) :
    ¬ Function.Injective ev := by
  intro he
  have h := LinearMap.finrank_le_finrank_of_injective he
  rw [Module.finrank_self] at h
  have hd := Submodule.finrank_sup_add_finrank_inf_eq L R
  omega

end Boussinesq.FirstOrderEscape
