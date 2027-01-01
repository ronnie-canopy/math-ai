import Mathlib

/-!
Paper XI, Theorem 4.1. Boundary inequalities for three real numbers of sum zero, and factorization of a limit of matrices of
rank one. The passage to the limit is on paper, see notes/interval-cauchy.md.
-/

namespace Boussinesq.IntervalLimit

/-- The normalization can be any linear functional, including trace against
the flux matrix. It prevents the limit of rank-one matrices from vanishing. -/
theorem factor {ι K : Type*} [Field K] (A : Matrix ι ι K)
    (L : Matrix ι ι K →ₗ[K] K) (h : L A = 1)
    (minor : ∀ i j k l, A i j * A k l = A i l * A k j) :
    ∃ k l, A k l ≠ 0 ∧ ∀ i j, A i j = A i l * (A k j / A k l) := by
  have nz : ∃ k l, A k l ≠ 0 := by
    by_contra! hz
    have zero : A = 0 := by ext i j; exact hz i j
    simp [zero] at h
  obtain ⟨k, l, hkl⟩ := nz
  refine ⟨k, l, hkl, fun i j => ?_⟩
  rw [← mul_div_assoc, eq_div_iff hkl]
  exact minor i j k l

/-- Either the three sheets are real or one of the two negative-colour
sheets is paired with the first. Variables are real parts. -/
theorem positiveDifferences (x y z : ℝ) (traceZero : x+y+z = 0)
    (cases : (y ≤ 0 ∧ z ≤ 0) ∨ (x = y ∧ z ≤ 0) ∨ (x = z ∧ y ≤ 0)) :
    0 ≤ x-y ∧ 0 ≤ x-z ∧ 3*x = (x-y)+(x-z) := by
  rcases cases with ⟨hy, hz⟩ | ⟨hy, hz⟩ | ⟨hz, hy⟩ <;> constructor <;> first | linarith | constructor <;> linarith

end Boussinesq.IntervalLimit
