import Mathlib

/-! Algebra for notes/halphen-resonance.md. -/
namespace Boussinesq.Halphen

/-- The indicial difference at a pair of frequencies. -/
theorem resonance (u j c : ℂ) :
    c*(u-2*j) - (u-2*j)^3 - (c*u-u^3) = 2*j*(3*(u-j)^2+j^2-c) := by
  ring

/-- The multiplier discriminant on a two-dimensional block scalar modulo z
has a square factor even when the block is not diagonal. -/
theorem scalarBlock {R : Type*} [CommRing R] (s z a b c d : R) :
    (s+z*a + (s+z*d))^2 - 4*((s+z*a)*(s+z*d)-(z*b)*(z*c)) =
      z^2*((a-d)^2+4*b*c) := by
  ring

open Polynomial

/-- First two coefficients of an endpoint polynomial after inversion. -/
theorem productJet {ι : Type*} (s : Finset ι) (a : ι → ℂ) :
    let P := ∏ i ∈ s, (1 - C (a i)*X : ℂ[X]);
    P.eval 0 = 1 ∧ P.derivative.eval 0 = -∑ i ∈ s, a i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    dsimp only at ih ⊢
    rw [Finset.prod_insert hi, Finset.sum_insert hi, derivative_mul]
    simp [ih.1, ih.2, add_comm]

/-- Transfer coefficient comparison for paired end points. -/
theorem pairedSum {ι : Type*} (s : Finset ι) (u l : ι → ℂ) (B : ℂ)
    (jet : (derivative (∏ i ∈ s, (1 - C (u i - 2*l i)*X : ℂ[X]))).eval 0 -
      (derivative (∏ i ∈ s, (1 - C (u i)*X : ℂ[X]))).eval 0 = 2*B) :
    ∑ i ∈ s, l i = B := by
  rw [(productJet s (fun i => u i - 2*l i)).2, (productJet s u).2,
      Finset.sum_sub_distrib, ← Finset.mul_sum] at jet
  linear_combination (1/2 : ℂ) * jet

end Boussinesq.Halphen
