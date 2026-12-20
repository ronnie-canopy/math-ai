import Mathlib

/-!
# Sylvester's criterion

A Hermitian matrix over `ℝ` or `ℂ` (more generally over an `RCLike` field) is positive definite if
and only if all its leading principal minors are positive.

Draft written for a possible contribution to Mathlib; not yet proposed there.

## Main results

* `Matrix.posDef_of_forall_det_submatrix_castLE_pos`: a Hermitian matrix whose leading principal
  minors are all positive is positive definite.
* `Matrix.posDef_iff_forall_det_submatrix_castLE_pos`: Sylvester's criterion, both directions.

## Implementation notes

The leading principal submatrix of size `k ≤ n` of `M : Matrix (Fin n) (Fin n) 𝕜` is
`M.submatrix (Fin.castLE hk) (Fin.castLE hk)`. The proof goes by induction on `n`. Split off the last
row and column with `finSumFinEquiv`. The top-left block is positive definite by induction. The Schur
complement is a `1 × 1` matrix whose determinant is `det M / det A > 0`. So the whole matrix is
positive semidefinite (`Matrix.PosSemidef.fromBlocks₁₁`). It is then positive definite because its
determinant is nonzero (`Matrix.PosSemidef.posDef_iff_det_ne_zero`).

## References

* J. J. Sylvester, *A demonstration of the theorem that every homogeneous quadratic polynomial is
  reducible by real orthogonal substitutions to the form of a sum of positive and negative squares*,
  Philosophical Magazine 4 (1852).
* R. A. Horn and C. R. Johnson, *Matrix Analysis*, 2nd ed., Theorem 7.2.5.
-/

open scoped ComplexOrder

namespace Matrix

variable {𝕜 : Type*} [RCLike 𝕜]

/-- **Sylvester's criterion**, the nontrivial direction: a Hermitian matrix whose leading principal
minors are all positive is positive definite. -/
theorem posDef_of_forall_det_submatrix_castLE_pos :
    ∀ {n : ℕ} {M : Matrix (Fin n) (Fin n) 𝕜}, M.IsHermitian →
      (∀ k (hk : k ≤ n), 0 < (M.submatrix (Fin.castLE hk) (Fin.castLE hk)).det) → M.PosDef
  | 0, M, hM, _ => posDef_iff_dotProduct_mulVec.2 ⟨hM, fun x hx => (hx (funext fun i => Fin.elim0 i)).elim⟩
  | n + 1, M, hM, h => by
    set A : Matrix (Fin n) (Fin n) 𝕜 := M.submatrix Fin.castSucc Fin.castSucc with hAdef
    have hA : A.PosDef := by
      refine posDef_of_forall_det_submatrix_castLE_pos (hM.submatrix _) fun k hk => ?_
      have hk' : k ≤ n + 1 := hk.trans n.le_succ
      convert h k hk' using 2
      ext i j; rfl
    have hdet : 0 < M.det := by
      have := h (n + 1) le_rfl
      convert this using 2
      ext i j; rfl
    refine (PosSemidef.posDef_iff_det_ne_zero ?_).2 hdet.ne'
    let e : Fin n ⊕ Fin 1 ≃ Fin (n + 1) := finSumFinEquiv
    set B : Matrix (Fin n) (Fin 1) 𝕜 := fun i _ => M i.castSucc (Fin.last n) with hBdef
    set D : Matrix (Fin 1) (Fin 1) 𝕜 := fun _ _ => M (Fin.last n) (Fin.last n) with hDdef
    have hlast : ∀ j : Fin 1, Fin.natAdd n j = Fin.last n := fun j => by
      ext; simp [Fin.fin_one_eq_zero j]
    have hblk : M.submatrix e e = fromBlocks A B Bᴴ D := by
      ext (i | i) (j | j)
      · simp [e, A]; rfl
      · simp [e, B, hlast]; rfl
      · simp only [e, submatrix_apply, finSumFinEquiv_apply_right, finSumFinEquiv_apply_left,
          B, hlast]
        rw [← hM.apply]; rfl
      · simp only [e, submatrix_apply, finSumFinEquiv_apply_right, hlast]; rfl
    rw [← posSemidef_submatrix_equiv e, hblk]
    have : Invertible A := hA.isUnit.invertible
    rw [PosDef.fromBlocks₁₁ B D hA]
    set S := D - Bᴴ * A⁻¹ * B with hSdef
    have hdetS : 0 < S.det := by
      have h1 : M.det = A.det * S.det := by
        rw [← det_submatrix_equiv_self e M, hblk, det_fromBlocks₁₁, invOf_eq_nonsing_inv]
      rw [h1] at hdet
      exact lt_of_mul_lt_mul_left (by simpa using hdet) hA.det_pos.le
    have hS : S = diagonal fun _ => S 0 0 := by
      ext i j
      simp [Fin.fin_one_eq_zero i, Fin.fin_one_eq_zero j]
    rw [hS, posSemidef_diagonal_iff]
    intro _
    rw [det_fin_one] at hdetS
    exact hdetS.le

/-- **Sylvester's criterion**: a matrix over an `RCLike` field is positive definite if and only if it
is Hermitian and all its leading principal minors are positive. -/
theorem posDef_iff_forall_det_submatrix_castLE_pos {n : ℕ} {M : Matrix (Fin n) (Fin n) 𝕜} :
    M.PosDef ↔
      M.IsHermitian ∧ ∀ k (hk : k ≤ n), 0 < (M.submatrix (Fin.castLE hk) (Fin.castLE hk)).det :=
  ⟨fun h => ⟨h.isHermitian, fun _ hk => (h.submatrix (Fin.castLE_injective hk)).det_pos⟩,
    fun h => posDef_of_forall_det_submatrix_castLE_pos h.1 h.2⟩

end Matrix
