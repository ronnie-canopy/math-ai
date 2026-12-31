import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.SesquilinearForm.Orthogonal

/-!
# Two projections and the rank of a Weyl density

The algebra in VII.2.4(iii), VII.3.2 and VII.3.6. The two idempotents need not commute.
For the spectral application they are adjoints for a nondegenerate, possibly
indefinite Hermitian form. We take the form linear in its first argument.

The density is a nonzero scalar multiple of (P + Q - 1) composed on the right
with an invertible map. We do not identify it with a spectral measure here.
-/

namespace Boussinesq.WeylRank

open Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
variable {P Q : V →ₗ[K] V}

private lemma fixed_of_mem (hP : IsIdempotentElem P) {x : V} (hx : x ∈ P.range) :
    P x = x := by
  obtain ⟨y, rfl⟩ := hx
  exact DFunLike.congr_fun hP.eq y

/-- The kernel splits into the two subspaces on which exactly one projection
acts as the identity and the other vanishes. -/
theorem ker_add_sub_id (hP : IsIdempotentElem P) (hQ : IsIdempotentElem Q) :
    (P + Q - LinearMap.id).ker = (P.range ⊓ Q.ker) ⊔ (Q.range ⊓ P.ker) := by
  apply le_antisymm
  · intro x hx
    change P x + Q x - x = 0 at hx
    have h := sub_eq_zero.mp hx
    have hp : P (P x) = P x := DFunLike.congr_fun hP.eq x
    have hq : Q (Q x) = Q x := DFunLike.congr_fun hQ.eq x
    have hpq := congrArg P h
    have hqp := congrArg Q h
    rw [map_add, hp, add_eq_left] at hpq
    rw [map_add, hq, add_eq_right] at hqp
    exact Submodule.mem_sup.mpr ⟨P x, ⟨⟨x, rfl⟩, hqp⟩, Q x, ⟨⟨x, rfl⟩, hpq⟩, h⟩
  · apply sup_le
    · intro x hx
      change P x + Q x - x = 0
      rw [fixed_of_mem hP hx.1, LinearMap.mem_ker.mp hx.2, add_zero, sub_self]
    · intro x hx
      change P x + Q x - x = 0
      rw [fixed_of_mem hQ hx.1, LinearMap.mem_ker.mp hx.2, zero_add, sub_self]

/-- The sum in `ker_add_sub_id` is direct. -/
theorem disjoint_summands (hP : IsIdempotentElem P) (Q : V →ₗ[K] V) :
    Disjoint (P.range ⊓ Q.ker) (Q.range ⊓ P.ker) := by
  exact Submodule.disjoint_def.mpr fun x hx hy =>
    (fixed_of_mem hP hx.1).symm.trans (LinearMap.mem_ker.mp hy.2)

variable {σ : K →+* K} {B : V →ₗ[K] V →ₛₗ[σ] K}

/-- The right radical of the form restricted to a subspace. -/
def radical (B : V →ₗ[K] V →ₛₗ[σ] K) (W : Submodule K V) : Submodule K V :=
  W ⊓ W.orthogonalBilin B

/-- Idempotence passes to the adjoint, even for an indefinite form. -/
theorem adjoint_idempotent (hB : B.Nondegenerate) (h : B.IsAdjointPair B P Q)
    (hP : IsIdempotentElem P) : IsIdempotentElem Q := by
  change Q * Q = Q
  ext y
  apply sub_eq_zero.mp
  apply hB.2
  intro x
  rw [map_sub, Module.End.mul_apply, ← h x (Q y), ← h (P x) y, ← h x y,
    show P (P x) = P x from DFunLike.congr_fun hP.eq x, sub_self]

/-- The right orthogonal complement of a range is the kernel of the adjoint. -/
theorem perp_range (hB : B.Nondegenerate) (h : B.IsAdjointPair B P Q) :
    P.range.orthogonalBilin B = Q.ker := by
  ext y
  rw [Submodule.mem_orthogonalBilin_iff, LinearMap.mem_ker]
  constructor
  · intro hy
    exact hB.2 _ fun x => (h x y).symm.trans (hy _ ⟨x, rfl⟩)
  · rintro hy _ ⟨x, rfl⟩
    rw [h x y, hy, map_zero]

/-- Reflexivity of orthogonality gives the converse identification. -/
theorem perp_adjoint_range (hB : B.Nondegenerate) (hr : B.IsRefl)
    (h : B.IsAdjointPair B P Q) : Q.range.orthogonalBilin B = P.ker := by
  ext x
  rw [Submodule.mem_orthogonalBilin_iff, LinearMap.mem_ker]
  constructor
  · intro hx
    exact hB.1 _ fun y => (h x y).trans (hr _ _ (hx _ ⟨y, rfl⟩))
  · rintro hx _ ⟨y, rfl⟩
    apply hr
    rw [← h x y, hx, map_zero, LinearMap.zero_apply]

/-- The kernel in the paper, with directness included in the conclusion. -/
theorem ker_radicals (hB : B.Nondegenerate) (hr : B.IsRefl)
    (h : B.IsAdjointPair B P Q) (hP : IsIdempotentElem P) :
    (P + Q - LinearMap.id).ker = radical B P.range ⊔ radical B Q.range ∧
    Disjoint (radical B P.range) (radical B Q.range) := by
  unfold radical
  rw [perp_range hB h, perp_adjoint_range hB hr h]
  exact ⟨ker_add_sub_id hP (adjoint_idempotent hB h hP), disjoint_summands hP Q⟩

/-- In the paper, `c` is one half and `e` is the inverse boundary matrix. -/
def density (P Q : V →ₗ[K] V) (c : K) (e : V ≃ₗ[K] V) : V →ₗ[K] V :=
  (c • (P + Q - LinearMap.id)).comp e.toLinearMap

/-- Normalization does not affect the image. -/
theorem density_range (P Q : V →ₗ[K] V) {c : K} (hc : c ≠ 0) (e : V ≃ₗ[K] V) :
    (density P Q c e).range = (P + Q - LinearMap.id).range := by
  unfold density
  rw [LinearMap.range_comp_of_range_eq_top _
    (LinearMap.range_eq_top.mpr (show Function.Surjective e.toLinearMap from e.surjective)),
    LinearMap.range_smul _ c hc]

variable [FiniteDimensional K V]

/-- Rank-nullity for the normalized density. The additive form of the conclusion
avoids any convention about truncated subtraction on natural numbers. -/
theorem density_rank (hB : B.Nondegenerate) (hr : B.IsRefl)
    (h : B.IsAdjointPair B P Q) (hP : IsIdempotentElem P) {c : K} (hc : c ≠ 0)
    (e : V ≃ₗ[K] V) :
    finrank K (density P Q c e).range +
      (finrank K (radical B P.range) + finrank K (radical B Q.range)) = finrank K V := by
  obtain ⟨hker, hd⟩ := ker_radicals hB hr h hP
  have hdim := Submodule.finrank_sup_add_finrank_inf_eq
    (radical B P.range) (radical B Q.range)
  rw [hd.eq_bot, finrank_bot, add_zero, ← hker] at hdim
  rw [density_range P Q hc e, ← hdim]
  exact LinearMap.finrank_range_add_finrank_ker _

/-- If both Weyl spaces have dimension `p` in dimension `p + q`, then the
density has rank at least the absolute difference of the two indices.
Only the dimensions are used here, not positivity of either space. -/
theorem signature_bound (hB : B.Nondegenerate) (hr : B.IsRefl)
    (h : B.IsAdjointPair B P Q) (hP : IsIdempotentElem P) {c : K} (hc : c ≠ 0)
    (e : V ≃ₗ[K] V) {p q : ℕ} (hn : finrank K V = p + q)
    (hp : finrank K P.range = p) (hq : finrank K Q.range = p) :
    max (p - q) (q - p) ≤ finrank K (density P Q c e).range := by
  have rankEq := density_rank hB hr h hP hc e
  have vRange : radical B P.range ≤ P.range := inf_le_left
  have uRange : radical B Q.range ≤ Q.range := inf_le_left
  have vKer : radical B P.range ≤ Q.ker := by
    rw [← perp_range hB h]
    exact inf_le_right
  have uKer : radical B Q.range ≤ P.ker := by
    rw [← perp_adjoint_range hB hr h]
    exact inf_le_right
  have vRangeDim := Submodule.finrank_mono vRange
  have uRangeDim := Submodule.finrank_mono uRange
  have vKerDim := Submodule.finrank_mono vKer
  have uKerDim := Submodule.finrank_mono uKer
  have dimP := P.finrank_range_add_finrank_ker
  have dimQ := Q.finrank_range_add_finrank_ker
  omega

/-- Pulling a form back by L loses precisely the radical on the image of L.
Here A is the pairing used to represent the pulled-back form by C. -/
theorem pullback_rank {A : V →ₗ[K] V →ₛₗ[σ] K} (hA : A.SeparatingRight)
    (L C : V →ₗ[K] V) (hC : ∀ x y, A x (C y) = B (L x) (L y)) :
    finrank K C.range + finrank K (radical B L.range) = finrank K L.range := by
  have iffKer (y : V) : y ∈ C.ker ↔ L y ∈ L.range.orthogonalBilin B := by
    rw [LinearMap.mem_ker, Submodule.mem_orthogonalBilin_iff]
    constructor
    · rintro hy _ ⟨x, rfl⟩
      rw [← hC, hy, map_zero]
    · exact fun hy => hA _ fun x => (hC x y).trans (hy _ ⟨x, rfl⟩)
  have image : C.ker.map L = radical B L.range := by
    ext z
    constructor
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, rfl⟩, (iffKer y).mp hy⟩
    · rintro ⟨⟨y, rfl⟩, hy⟩
      exact ⟨y, (iffKer y).mpr hy, rfl⟩
  have kernel : (L.domRestrict C.ker).ker.map C.ker.subtype = L.ker := by
    ext y
    constructor
    · rintro ⟨z, hz, rfl⟩
      exact hz
    · intro hy
      have hy' : y ∈ C.ker := (iffKer y).mpr (by
        rw [LinearMap.mem_ker.mp hy]
        exact Submodule.zero_mem _)
      exact ⟨⟨y, hy'⟩, hy, rfl⟩
  have dim := (L.domRestrict C.ker).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, image, ← Submodule.finrank_map_subtype_eq C.ker,
    kernel] at dim
  have dimC := C.finrank_range_add_finrank_ker
  have dimL := L.finrank_range_add_finrank_ker
  omega

/-- If Q has nondegenerate image, P maps that image onto its own range.
On the image of Q the map P + Q - 1 agrees with P. -/
private theorem range_le_sum (hQ : IsIdempotentElem Q)
    (hdim : finrank K P.range = finrank K Q.range) (hd : Q.range ⊓ P.ker = ⊥) :
    P.range ≤ (P + Q - LinearMap.id).range := by
  have hinj : Function.Injective (P.domRestrict Q.range) :=
    LinearMap.injective_domRestrict_iff.mpr (disjoint_iff.mpr hd)
  have heq : (P.domRestrict Q.range).range = P.range :=
    Submodule.eq_of_le_of_finrank_eq (by
      rintro _ ⟨x, rfl⟩
      exact ⟨x.val, rfl⟩) ((LinearMap.finrank_range_of_inj hinj).trans hdim.symm)
  intro y hy
  rw [← heq] at hy
  obtain ⟨x, rfl⟩ := hy
  refine ⟨x.val, ?_⟩
  change P x.val + Q x.val - x.val = P x.val
  rw [fixed_of_mem hQ x.property, add_sub_cancel_right]

/-- Flux rank in VII.3.2 after replacing one end. L can be any factor
with the same range as the density. In the paper L is its positive square root. -/
theorem flux_rank (hB : B.Nondegenerate) (hs : ∀ x y, σ (B x y) = B y x)
    (h : B.IsAdjointPair B P Q) (hP : IsIdempotentElem P)
    (hdim : finrank K P.range = finrank K Q.range) (hu : radical B Q.range = ⊥)
    {c : K} (hc : c ≠ 0) (e : V ≃ₗ[K] V)
    {A : V →ₗ[K] V →ₛₗ[σ] K} (hA : A.SeparatingRight)
    (L C : V →ₗ[K] V) (hL : L.range = (density P Q c e).range)
    (hC : ∀ x y, A x (C y) = B (L x) (L y)) :
    finrank K C.range + 2 * finrank K (radical B P.range) = finrank K V := by
  have hr : B.IsRefl := by
    intro x y hxy
    rw [← hs, hxy, map_zero]
  have hrev : B.IsAdjointPair B Q P := by
    intro x y
    rw [← hs y (Q x), ← h y x, hs]
  let M : V →ₗ[K] V := P + Q - LinearMap.id
  have hself : B.IsAdjointPair B M M := by
    intro x y
    change B (P x + Q x - x) y = B x (P y + Q y - y)
    rw [map_sub, map_add, LinearMap.sub_apply, LinearMap.add_apply, h x y,
      hrev x y, map_sub, map_add, add_comm]
  have hker := (ker_radicals hB hr h hP).1
  rw [hu, sup_bot_eq] at hker
  have hd := hu
  unfold radical at hd
  rw [perp_adjoint_range hB hr h] at hd
  have hle := range_le_sum (adjoint_idempotent hB h hP) hdim hd
  have hrad : radical B L.range = radical B P.range := by
    rw [hL, density_range P Q hc e]
    unfold radical at hker ⊢
    rw [perp_range hB (P := M) (Q := M) hself, hker, inf_eq_right.mpr (inf_le_left.trans hle)]
  have pulled := pullback_rank hA L C hC
  rw [hrad, hL] at pulled
  have total := density_rank hB hr h hP hc e
  rw [hu, finrank_bot] at total
  omega

end Boussinesq.WeylRank
