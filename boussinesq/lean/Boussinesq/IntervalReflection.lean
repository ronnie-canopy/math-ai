import Mathlib

/-!
Paper XI, Theorem 3.2. Facts on binary words: a word is determined by its changes, a symmetric set of changes forces
complemented reversal, and the number of free choices. The surface and the operators are on paper, see
notes/interval-reflection.md.
-/

namespace Boussinesq.IntervalReflection

/-- A binary word is determined by its initial symbol and the places where it changes. -/
theorem sameWord (a b : ℕ → Bool) (n : ℕ) (start : a 0 = b 0)
    (steps : ∀ i < n, (a i = a (i+1) ↔ b i = b (i+1))) :
    ∀ i ≤ n, a i = b i := by
  intro i
  induction i with
  | zero => exact fun _ => start
  | succ i ih =>
    intro hi
    have h := steps i hi
    rw [ih (by omega)] at h
    revert h
    cases b i <;> cases a (i+1) <;> cases b (i+1) <;> decide

/-- A symmetric change set and distinct exterior seams force complemented reversal. -/
theorem reflected (a : ℕ → Bool) (n : ℕ) (ends : a 0 ≠ a n)
    (symm : ∀ i < n, (a i = a (i+1) ↔ a (n-i) = a (n-(i+1)))) :
    ∀ i ≤ n, a i = !(a (n-i)) := by
  apply sameWord a (fun i => !(a (n-i))) n
  · simp only [Nat.sub_zero]
    revert ends
    cases a 0 <;> cases a n <;> decide
  · intro i hi
    simpa using symm i hi

theorem evenImpossible (a : ℕ → Bool) (m : ℕ)
    (h : ∀ i ≤ 2*m, a i = !(a (2*m-i))) : False := by
  have atMid := h m (by omega)
  rw [show 2*m-m=m by omega] at atMid
  revert atMid
  cases a m <;> decide

/-- Once the first symbol is fixed, each free half-word gives one normalized word. -/
theorem freeChoices (m : ℕ) : Fintype.card (Fin m → Bool) = 2^m := by
  simp

end Boussinesq.IntervalReflection
