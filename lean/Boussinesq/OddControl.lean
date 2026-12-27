import Mathlib

/-! IX.5.4. Low coefficients of the graded bracket polynomials and
the missing real direction in the cone. The matrix-to-polynomial
correlations and the short-time realization are hypotheses outside Lean. -/

namespace Boussinesq.OddControl
open Polynomial

noncomputable section

def word (n : ℕ) : ℝ[X] := (1-X)^n

theorem low (n : ℕ) :
    (word n).coeff 0 = 1 ∧ (word n).coeff 1 = -(n : ℝ) ∧
    (word n).coeff 2 = n*((n : ℝ)-1)/2 ∧
    (word n).coeff 3 = -((n : ℝ)*(n-1)*(n-2)/6) := by
  induction n with
  | zero => simp [word, coeff_one]
  | succ n ih =>
    obtain ⟨h0,h1,h2,h3⟩ := ih
    have h : word (n+1) = word n - word n * X := by
      rw [word, pow_succ, word, mul_sub, mul_one]
    rw [h]
    simp only [coeff_sub, coeff_mul_X_zero, coeff_mul_X, h0, h1, h2, h3,
      Nat.cast_succ]
    refine ⟨by ring, by ring, by ring, by ring⟩

theorem even_trace (a : ℕ) :
    (word (2*a+2) * (1-X^2)).coeff 2 = (a : ℝ)*(2*a+3) := by
  obtain ⟨h0,_,h2,_⟩ := low (2*a+2)
  rw [mul_sub, mul_one, sq X, ← mul_assoc, coeff_sub, h2,
    coeff_mul_X, coeff_mul_X, h0]
  push_cast
  ring

def form (b x y : ℝ) : ℝ :=
  (2*b + b*(b-1)*(b-2)/6)*x^2 - 2*(1+b*(b-1)/2)*x*y + b*y^2

def tri (x y : ℝ) : ℝ[X] := C x + C y * X + C x * X * X

theorem odd_trace (b : ℕ) (x y : ℝ) :
    -((word b * (tri x y)^2).coeff 3) = form b x y := by
  obtain ⟨h0,h1,h2,h3⟩ := low b
  rw [sq, ← mul_assoc]
  simp only [tri, mul_add, ← mul_assoc, coeff_add, coeff_mul_X, coeff_mul_X_zero,
    coeff_mul_C, h0, h1, h2, h3, form]
  ring

theorem signs (b : ℝ) (h : 5 ≤ b) :
    0 < form b 0 1 ∧ form b b (1+b*(b-1)/2) < 0 := by
  have hb : 0 < b := by linarith
  constructor
  · simpa [form] using hb
  · have hid : form b b (1+b*(b-1)/2) =
        -(b*(b+2)*((b-5)^3+13*(b-5)^2+46*(b-5)+36)/12) := by
      unfold form
      ring
    rw [hid, neg_lt_zero]
    have : 0 ≤ b-5 := by linarith
    positivity

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- A cone containing the kernel of a functional and representatives
of both signs contains every vector in this grade. -/
theorem fill (K : ConvexCone ℝ E) (L : E →ₗ[ℝ] ℝ)
    (hker : ∀ v, L v = 0 → v ∈ K)
    {u w : E} (hu : u ∈ K) (hw : w ∈ K) (hp : 0 < L u) (hn : L w < 0)
    (v : E) : v ∈ K := by
  have lift (z : E) (hz : z ∈ K) (hne : L z ≠ 0) (ht : 0 < L v / L z) :
      v ∈ K := by
    have h : v - (L v / L z) • z ∈ K := by
      apply hker
      rw [map_sub, map_smul, smul_eq_mul, div_mul_cancel₀ _ hne, sub_self]
    simpa using K.add_mem h (K.smul_mem ht hz)
  rcases lt_trichotomy (L v) 0 with h | h | h
  · exact lift w hw hn.ne (div_pos_of_neg_of_neg h hn)
  · exact hker v h
  · exact lift u hu hp.ne' (div_pos h hp)

theorem odd_grade (K : ConvexCone ℝ E) (L : E →ₗ[ℝ] ℝ)
    (hker : ∀ v, L v = 0 → v ∈ K) (b : ℕ) (hb : 5 ≤ b)
    (bracket : ℝ → ℝ → E) (hc : ∀ x y, bracket x y ∈ K)
    (ht : ∀ x y, L (bracket x y) = -((word b * (tri x y)^2).coeff 3))
    (v : E) : v ∈ K ∧ -v ∈ K := by
  have hs := signs b (by exact_mod_cast hb)
  simp_rw [odd_trace] at ht
  have all : ∀ z, z ∈ K := fill K L hker (hc 0 1)
    (hc b (1+(b : ℝ)*(b-1)/2)) (by rw [ht]; exact hs.1) (by rw [ht]; exact hs.2)
  exact ⟨all v, all (-v)⟩

end
end Boussinesq.OddControl
