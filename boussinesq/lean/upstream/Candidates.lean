module

public import Mathlib.LinearAlgebra.Matrix.PosDef
public import Mathlib.LinearAlgebra.Projection
public import Mathlib.LinearAlgebra.SesquilinearForm.Orthogonal

import Mathlib.LinearAlgebra.Matrix.SchurComplement

/-! # Projections, adjoints and Sylvester's criterion -/

@[expose] public section

namespace LinearMap

variable {S : Type*} [Semiring S]

/-- Two idempotents agree precisely on the sum of their common range and common kernel.
They need not commute. -/
theorem IsIdempotentElem.ker_sub {E : Type*} [AddCommGroup E] [Module S E]
    {p q : E →ₗ[S] E} (hp : IsIdempotentElem p) (hq : IsIdempotentElem q) :
    ker (p - q) = (range p ⊓ range q) ⊔ (ker p ⊓ ker q) := by
  refine le_antisymm ?_ (sup_le ?_ ?_)
  · intro x hx
    have h : p x = q x := sub_eq_zero.mp (mem_ker.mp hx)
    have hp' : p (p x) = p x := DFunLike.congr_fun hp.eq x
    have hq' : q (q x) = q x := DFunLike.congr_fun hq.eq x
    refine Submodule.mem_sup.mpr ⟨p x, ⟨⟨x, rfl⟩, ⟨x, h.symm⟩⟩, x - p x, ⟨?_, ?_⟩,
      add_sub_cancel ..⟩
    · exact mem_ker.mpr (by rw [map_sub, hp', sub_self])
    · exact mem_ker.mpr (by rw [map_sub, h, hq', sub_self])
  · intro x hx
    rw [mem_ker, LinearMap.sub_apply, (mem_range_iff hp).mp hx.1, (mem_range_iff hq).mp hx.2,
      sub_self]
  · intro x hx
    rw [mem_ker, LinearMap.sub_apply, mem_ker.mp hx.1, mem_ker.mp hx.2, sub_self]

variable {R M M₁ M₂ : Type*}

section AdjointPair

variable [CommSemiring R] [AddCommMonoid M] [Module R M]
  [AddCommMonoid M₁] [Module R M₁] [AddCommMonoid M₂] [Module R M₂]
  {I : R →+* R} {B : M₁ →ₗ[R] M₁ →ₛₗ[I] M} {B' : M₂ →ₗ[R] M₂ →ₛₗ[I] M}
  {f : M₁ →ₗ[R] M₂} {g : M₂ →ₗ[R] M₁}

/-- For an adjoint pair, taking orthogonal complements turns images into preimages. -/
theorem IsAdjointPair.orthogonalBilin_map (h : B.IsAdjointPair B' f g) (S : Submodule R M₁) :
    (S.map f).orthogonalBilin B' = (S.orthogonalBilin B).comap g := by
  ext y
  simp [h _ _]

/-- The orthogonal complement of the range is the kernel of the adjoint
if the pairing on the domain separates points in its second argument. -/
theorem IsAdjointPair.orthogonalBilin_range (h : B.IsAdjointPair B' f g)
    (hB : B.SeparatingRight) : f.range.orthogonalBilin B' = g.ker := by
  rw [← Submodule.map_top, h.orthogonalBilin_map, Submodule.orthogonalBilin_top_eq_ker,
    separatingRight_iff_flip_ker_eq_bot.mp hB, Submodule.comap_bot]

end AdjointPair

end LinearMap

namespace Matrix

section Sylvester

variable {K : Type*} [Field K] [PartialOrder K] [StarRing K] [StarOrderedRing K]
  [IsOrderedRing K] [PosMulReflectLT K]

/-- **Sylvester's criterion**. A Hermitian matrix is positive definite if and only if
all its leading principal minors are positive. -/
theorem IsHermitian.posDef_iff_forall_det_submatrix_castLE_pos {n : ℕ}
    {M : Matrix (Fin n) (Fin n) K} (hM : M.IsHermitian) :
    M.PosDef ↔ ∀ k (hk : k ≤ n), 0 < (M.submatrix (Fin.castLE hk) (Fin.castLE hk)).det := by
  refine ⟨fun h _ hk ↦ (h.submatrix (Fin.castLE_injective hk)).det_pos, ?_⟩
  induction n with
  | zero => exact fun _ ↦ ⟨hM, fun x hx ↦ (hx (Subsingleton.elim x 0)).elim⟩
  | succ n ih =>
    intro h
    have hdet : 0 < M.det := h (n + 1) le_rfl
    -- Split off the last row and column. The Schur complement has size one.
    let e : Fin n ⊕ Fin 1 ≃ Fin (n + 1) := finSumFinEquiv
    let N := M.submatrix e e
    have hA : N.toBlocks₁₁.PosDef :=
      ih (hM.submatrix Fin.castSucc) fun k hk ↦ h k (hk.trans n.le_succ)
    have hB : N.toBlocks₂₁ = N.toBlocks₁₂ᴴ := by
      ext i j
      exact ((hM.submatrix e).apply _ _).symm
    have hblock := fromBlocks_toBlocks N
    rw [hB] at hblock
    let _ := hA.isUnit.invertible
    let S := N.toBlocks₂₂ - N.toBlocks₁₂ᴴ * N.toBlocks₁₁⁻¹ * N.toBlocks₁₂
    have hprod : M.det = N.toBlocks₁₁.det * S.det := by
      rw [← det_submatrix_equiv_self e M]
      change N.det = _
      exact (congrArg det hblock.symm).trans (by rw [det_fromBlocks₁₁, invOf_eq_nonsing_inv])
    have hS : 0 < S.det :=
      lt_of_mul_lt_mul_left (by rwa [mul_zero, ← hprod]) hA.det_pos.le
    refine (PosSemidef.posDef_iff_det_ne_zero ?_).mpr hdet.ne'
    rw [← posSemidef_submatrix_equiv e]
    change N.PosSemidef
    rw [← hblock, PosDef.fromBlocks₁₁ _ _ hA]
    change S.PosSemidef
    have hdiag : S = diagonal fun _ ↦ S 0 0 := by
      ext i j
      simp [Fin.fin_one_eq_zero i, Fin.fin_one_eq_zero j]
    rw [hdiag, posSemidef_diagonal_iff]
    rw [det_fin_one] at hS
    exact fun _ ↦ hS.le

end Sylvester

end Matrix
