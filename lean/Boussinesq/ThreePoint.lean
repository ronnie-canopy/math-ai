import Mathlib

/-!
# The polynomial identities behind Lemma 5.1 of Part II (three-point eigenvalues)

Part II, Lemma 5.1 (`lem:threepoint`). For a `3 × 3` matrix `M` put
  `𝔇(M)  = m₁₂ [M²]₁₃ - m₁₃ [M²]₁₂`,
  `𝔇'(M) = m₁₃ [M²]₂₃ - m₂₃ [M²]₁₃`.
In the paper `M` is the monodromy matrix, the zeros of `𝔇(λ, x)` are the three-point eigenvalues,
and the three identities below are the algebra of the proof of Lemma 5.1(i), (ii).

* `det_shift`: `det(m₁₃ M + (m₁₂ m₂₃ - m₁₃ m₂₂) I) = -𝔇(M) 𝔇'(M)` (first identity of (i)).
* `dual_D`: with the matrix `B` of the Lagrange form (Part I, Lemma 2.2) for any value `q` of `q₁`
  and `K = B adj(M) B⁻¹`, `K₂₁ [K²]₃₁ - K₃₁ [K²]₂₁ = -det(M) 𝔇'(M)`. The paper uses it for
  `det M = 1`, where `adj M = M⁻¹` (second identity of (i)); it holds for every `M`.
* `D_vandermonde`: for `M = U diag(ρ) adj(U)`, `𝔇(M) = det(U)² (ρ₂-ρ₁)(ρ₃-ρ₁)(ρ₃-ρ₂) U₁₁ U₁₂ U₁₃`.
  With `adj U = det(U) U⁻¹` and `𝔇` homogeneous of degree three this is
  `𝔇(U diag(ρ) U⁻¹) · 𝒲 = (ρ₂-ρ₁)(ρ₃-ρ₁)(ρ₃-ρ₂) ψ₁ψ₂ψ₃` of (ii), `𝒲 = det U`, where the columns of
  `U` are the jets of the Floquet solutions `ψ_k` (first components `U₁ₖ = ψ_k(x)`).

All three hold over any commutative ring; the proofs expand the entries and use `ring`.
Indices in Lean start at 0: `m₁₂` is `M 0 1`.
-/

namespace Boussinesq

open Matrix

variable {R : Type*} [CommRing R]

/-- `𝔇(M) = m₁₂ [M²]₁₃ - m₁₃ [M²]₁₂`. -/
def frakD (M : Matrix (Fin 3) (Fin 3) R) : R :=
  M 0 1 * (M * M) 0 2 - M 0 2 * (M * M) 0 1

/-- `𝔇'(M) = m₁₃ [M²]₂₃ - m₂₃ [M²]₁₃`. -/
def frakD' (M : Matrix (Fin 3) (Fin 3) R) : R :=
  M 0 2 * (M * M) 1 2 - M 1 2 * (M * M) 0 2

/-- The matrix of the Lagrange form `B` on jets (Part I, Lemma 2.2), with `q = q₁(x)`. -/
def lagB (q : R) : Matrix (Fin 3) (Fin 3) R := !![q, 0, 1; 0, -1, 0; 1, 0, 0]

/-- Its inverse. -/
def lagBinv (q : R) : Matrix (Fin 3) (Fin 3) R := !![0, 0, 1; 0, -1, 0; 1, 0, -q]

theorem lagB_mul_inv (q : R) : lagB q * lagBinv q = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [lagB, lagBinv, Matrix.mul_apply, Fin.sum_univ_three]

theorem lagBinv_mul (q : R) : lagBinv q * lagB q = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [lagB, lagBinv, Matrix.mul_apply, Fin.sum_univ_three]

/-- Part II, Lemma 5.1(i), first identity. -/
theorem det_shift (M : Matrix (Fin 3) (Fin 3) R) :
    (M 0 2 • M + (M 0 1 * M 1 2 - M 0 2 * M 1 1) • (1 : Matrix (Fin 3) (Fin 3) R)).det
      = -(frakD M * frakD' M) := by
  simp only [frakD, frakD', Matrix.det_fin_three, Matrix.mul_apply, Fin.sum_univ_three,
    Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul]
  simp
  ring

/-- Part II, Lemma 5.1(i), second identity, for every `M` (the paper needs `det M = 1`). -/
theorem dual_D (q : R) (M : Matrix (Fin 3) (Fin 3) R) :
    let K := lagB q * M.adjugate * lagBinv q
    K 1 0 * (K * K) 2 0 - K 2 0 * (K * K) 1 0 = -(M.det * frakD' M) := by
  simp only [frakD', lagB, lagBinv, Matrix.adjugate_fin_three, Matrix.det_fin_three,
    Matrix.mul_apply, Fin.sum_univ_three]
  simp
  ring

/-- Part II, Lemma 5.1(ii): the Vandermonde bracket and the cofactor identity. -/
theorem D_vandermonde (U : Matrix (Fin 3) (Fin 3) R) (r : Fin 3 → R) :
    frakD (U * Matrix.diagonal r * U.adjugate)
      = U.det ^ 2 * ((r 1 - r 0) * (r 2 - r 0) * (r 2 - r 1)) * (U 0 0 * U 0 1 * U 0 2) := by
  simp only [frakD, Matrix.adjugate_fin_three, Matrix.det_fin_three, Matrix.mul_apply,
    Matrix.diagonal_apply, Fin.sum_univ_three]
  simp
  ring

end Boussinesq
