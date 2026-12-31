import Boussinesq.WeylRank
import Mathlib.Algebra.Field.Rat
import Mathlib.Tactic.Ring

/-!
# A hyperbolic plane with noncommuting adjoint projections

The density has rank one but the form vanishes on its image. In particular
one cannot substitute the rank of the density for the rank of the flux.
All coordinates are rational.
-/

namespace Boussinesq.WeylExample

open Module WeylRank

abbrev Plane := ℚ × ℚ

/-- The hyperbolic form with both coordinate axes null. -/
def form : Plane →ₗ[ℚ] Plane →ₗ[ℚ] ℚ :=
  LinearMap.mk₂ ℚ (fun x y : Plane => x.1 * y.2 + x.2 * y.1)
    (by intros; simp; ring) (by intros; simp; ring)
    (by intros; simp; ring) (by intros; simp; ring)

private theorem symmetric (x y : Plane) : form x y = form y x := by
  simp [form]
  ring

private theorem nondegenerate : form.Nondegenerate := by
  have sep : form.SeparatingRight := by
    intro x hx
    exact Prod.ext (by simpa [form] using hx (0, 1)) (by simpa [form] using hx (1, 0))
  exact ⟨fun x hx => sep x fun y => (symmetric y x).trans (hx y), sep⟩

/-- Projection onto the first coordinate axis along the anti-diagonal. -/
def P : Plane →ₗ[ℚ] Plane :=
  ((LinearMap.fst ℚ ℚ ℚ) + LinearMap.snd ℚ ℚ ℚ).prod 0

/-- Projection onto the diagonal along the first coordinate axis. -/
def Q : Plane →ₗ[ℚ] Plane := (LinearMap.snd ℚ ℚ ℚ).prod (LinearMap.snd ℚ ℚ ℚ)

private theorem idem : IsIdempotentElem P := by
  change P * P = P
  apply LinearMap.ext
  intro x
  simp [P]

private theorem adjoint : form.IsAdjointPair form P Q := by
  intro x y
  simp [form, P, Q]
  ring

theorem noncommuting : P * Q ≠ Q * P := by
  intro h
  have eq := DFunLike.congr_fun h ((0, 1) : Plane)
  norm_num [P, Q] at eq

/-- The matrix of the form is its own inverse and swaps the two axes. -/
def D := density P Q (1 / 2 : ℚ) (LinearEquiv.prodComm ℚ ℚ ℚ)

theorem density_apply (x : Plane) : D x = (x.1, 0) := by
  apply Prod.ext <;> simp [D, density, P, Q]
  ring

private theorem diag_radical : radical form Q.range = ⊥ := by
  apply eq_bot_iff.mpr
  rintro _ ⟨⟨x, rfl⟩, hx⟩
  have hz := (Submodule.mem_orthogonalBilin_iff.mp hx) _ ⟨(0, 1), rfl⟩
  simp [form, Q] at hz
  simp [Q, hz]

private theorem ranks : finrank ℚ P.range = finrank ℚ Q.range := by
  have hp : P.range = (LinearMap.inl ℚ ℚ ℚ).range := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨y.1 + y.2, rfl⟩
    · rintro ⟨a, rfl⟩
      exact ⟨(a, 0), by simp [P]⟩
  let diag : ℚ →ₗ[ℚ] Plane := LinearMap.id.prod LinearMap.id
  have hq : Q.range = diag.range := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨y.2, rfl⟩
    · rintro ⟨a, rfl⟩
      exact ⟨(0, a), rfl⟩
  have hd : Function.Injective diag := fun _ _ h => congrArg Prod.fst h
  rw [hp, hq, LinearMap.finrank_range_of_inj hd,
    LinearMap.finrank_range_of_inj (show Function.Injective (LinearMap.inl ℚ ℚ ℚ) from
      LinearMap.inl_injective)]

/-- The zero map represents the pulled-back form. The rank theorems give
one radical dimension on the first side and density rank one. -/
theorem example_ranks :
    finrank ℚ (radical form P.range) = 1 ∧ finrank ℚ D.range = 1 := by
  have hf : ∀ x y : Plane, form x ((0 : Plane →ₗ[ℚ] Plane) y) = form (D x) (D y) := by
    intro x y
    simp [density_apply, form]
  have hc : (1 / 2 : ℚ) ≠ 0 := by norm_num
  have flux := flux_rank nondegenerate symmetric adjoint idem ranks diag_radical hc
    (LinearEquiv.prodComm ℚ ℚ ℚ) nondegenerate.2 D 0 rfl hf
  have hr : form.IsRefl := fun x y h => (symmetric y x).trans h
  have rankEq := density_rank nondegenerate hr adjoint idem hc (LinearEquiv.prodComm ℚ ℚ ℚ)
  change finrank ℚ D.range + _ = _ at rankEq
  rw [diag_radical, finrank_bot] at rankEq
  have hn : finrank ℚ Plane = 2 := by simp [Plane, finrank_prod]
  rw [LinearMap.range_zero, finrank_bot] at flux
  omega

end Boussinesq.WeylExample
