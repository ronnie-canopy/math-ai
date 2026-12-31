module

import Candidates
import Mathlib.Analysis.RCLike.Basic

open LinearMap

-- A nonsymmetric pairing distinguishes the two orthogonality conventions.
private def pairing : (ℤ × ℤ) →ₗ[ℤ] (ℤ × ℤ) →ₗ[ℤ] ℤ :=
  LinearMap.mk₂ ℤ (fun x y => x.1 * y.2)
    (by intros; simp [add_mul]) (by intros; simp [mul_assoc])
    (by intros; simp [mul_add]) (by intros; simp [mul_left_comm])

example : ((1, 0) : ℤ × ℤ) ∈ (⊤ : Submodule ℤ (ℤ × ℤ)).orthogonalBilin pairing ∧
    ((1, 0) : ℤ × ℤ) ∉ (⊤ : Submodule ℤ (ℤ × ℤ)).orthogonalBilin pairing.flip := by
  constructor
  · intro x _
    simp [pairing]
  · intro h
    have hx := Submodule.mem_orthogonalBilin.mp h (0, 1) Submodule.mem_top
    simp [pairing] at hx

-- Recover the two subspaces of the Weyl projection formula without commutativity.
example {R E : Type*} [Ring R] [AddCommGroup E] [Module R E]
    {p q : E →ₗ[R] E} (hp : IsIdempotentElem p) (hq : IsIdempotentElem q) :
    ker (p + q - 1) = (range p ⊓ ker q) ⊔ (range q ⊓ ker p) := by
  rw [show p + q - 1 = p - (1 - q) by abel, hp.ker_sub hq.one_sub,
    ← hq.ker_eq_range_one_sub, ← hq.range_eq_ker_one_sub, inf_comm (ker p)]

example {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    {σ : K →+* K} {B : V →ₗ[K] V →ₛₗ[σ] K}
    {p q : V →ₗ[K] V} (hB : B.Nondegenerate) (h : B.IsAdjointPair B p q) :
    p.range.orthogonalBilin B = q.ker :=
  h.orthogonalBilin_range hB.2

#print axioms LinearMap.IsIdempotentElem.ker_sub
#print axioms LinearMap.IsAdjointPair.orthogonalBilin_map
#print axioms LinearMap.IsAdjointPair.orthogonalBilin_range

open scoped ComplexOrder
open Matrix

-- Specializes to both real and complex matrices, including the empty matrix.
example {𝕜 : Type*} [RCLike 𝕜] {n : ℕ} {M : Matrix (Fin n) (Fin n) 𝕜} :
    M.PosDef ↔ M.IsHermitian ∧
      ∀ k (hk : k ≤ n), 0 < (M.submatrix (Fin.castLE hk) (Fin.castLE hk)).det :=
  ⟨fun h => ⟨h.1, h.1.posDef_iff_forall_det_submatrix_castLE_pos.mp h⟩,
    fun h => h.1.posDef_iff_forall_det_submatrix_castLE_pos.mpr h.2⟩

#print axioms Matrix.IsHermitian.posDef_iff_forall_det_submatrix_castLE_pos
