import Mathlib

/-! Finite estimates for §18 of notes/christoffel-endpoints.md.
The Volterra estimate and Weyl disk inequality are analytic inputs. -/
namespace Boussinesq.Christoffel.Blocks

open Complex
open scoped ComplexConjugate

/-- Squared area of two complex columns is bounded by their squared lengths. -/
theorem area {a b c d : ℂ} (h : a*d - b*c = 1) :
    1 ≤ (normSq a + normSq b) * (normSq c + normSq d) := by
  have e : (normSq a + normSq b) * (normSq c + normSq d) =
      normSq (a*d - b*c) + normSq (conj a*c + conj b*d) := by
    simp only [normSq_apply, add_re, add_im, sub_re, sub_im, mul_re, mul_im, conj_re, conj_im]
    ring
  rw [e, h, map_one]
  exact le_add_of_nonneg_right (normSq_nonneg _)

/-- The sum of the lower bounds on block areas gives a kernel bound.
u and v are the two block energies, k the kernel, M the Weyl imaginary part. -/
theorem kernel {ι : Type*} (s : Finset ι) {r u v : ι → ℝ} {k M y : ℝ}
    (hu : ∀ i ∈ s, 0 ≤ u i) (hv : ∀ i ∈ s, 0 ≤ v i)
    (ha : ∀ i ∈ s, r i ^ 2 ≤ u i * v i)
    (hk : ∑ i ∈ s, u i ≤ k) (hw : y * (∑ i ∈ s, v i) ≤ M)
    (hy : 0 < y) (hm : 0 < M) :
    y * (∑ i ∈ s, r i)^2 / M ≤ k := by
  have hc := Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s hu hv ha
  have hp := (Finset.sum_nonneg hu).trans hk
  apply (div_le_iff₀ hm).2
  calc
    _ ≤ y * (k * ∑ i ∈ s, v i) :=
      mul_le_mul_of_nonneg_left
        (hc.trans (mul_le_mul_of_nonneg_right hk (Finset.sum_nonneg hv))) hy.le
    _ = k * (y * ∑ i ∈ s, v i) := by ring
    _ ≤ k*M := mul_le_mul_of_nonneg_left hw hp

/-- Growth on one block from the imaginary part of the endpoint pairing. -/
theorem growth {a b : ℂ} {k y r e : ℝ} (hr : 0 ≤ r)
    (h : a.re*b.im - a.im*b.re = y*k)
    (he : r * (normSq a + normSq b) ≤ e) :
    (1 + 2*y*r)*k ≤ k + e := by
  have aux : 2*(y*k) ≤ normSq a + normSq b := by
    rw [← h, normSq_apply, normSq_apply]
    nlinarith [sq_nonneg (a.re-b.im), sq_nonneg (a.im+b.re)]
  linarith only [he, mul_le_mul_of_nonneg_left aux hr]

end Boussinesq.Christoffel.Blocks

#print axioms Boussinesq.Christoffel.Blocks.area
#print axioms Boussinesq.Christoffel.Blocks.kernel
#print axioms Boussinesq.Christoffel.Blocks.growth

namespace Boussinesq.Christoffel.Blocks

open MeasureTheory Set

/-- On the top or either side of the rectangle in Lemma 4.1 the barrier
is bounded below by the smaller of two strictly positive numbers. -/
theorem rectangle {h d x u : ℝ} (hh : 0 < h) (hd : 0 < d) (hu : 0 ≤ u)
    (huh : u ≤ h) (edge : u = h ∨ d ≤ |x|) :
    0 < min (h^2) (d^2) ∧ min (h^2) (d^2) ≤ x^2 + u*(2*h-u) ∧
      u*(2*h-u) ≤ 2*h*u := by
  refine ⟨lt_min (by positivity) (by positivity), ?_, by nlinarith [sq_nonneg u]⟩
  rcases edge with rfl | hs
  · exact (min_le_left _ _).trans (by nlinarith [sq_nonneg x])
  · have hx : d^2 ≤ x^2 := by
      simpa only [sq_abs] using pow_le_pow_left₀ hd.le hs 2
    exact (min_le_right _ _).trans (hx.trans
      (le_add_of_nonneg_right (mul_nonneg hu (by linarith))))

/-- Integration in (19.2) after the determinant-one change of basis.
Use the angle with its sign chosen so that it advances. The angle derivative
estimate and the integral of the transformed trace are hypotheses. -/
theorem half_turn {a b R d : ℝ} {θ f : ℝ → ℝ}
    (hab : a ≤ b) (hr : 0 < R)
    (hac : AbsolutelyContinuousOnInterval θ a b)
    (ht : Real.pi ≤ θ b - θ a)
    (hf : IntervalIntegrable f volume a b)
    (hm : (∫ t in a..b, f t) = 2*d)
    (hs : deriv θ ≤ᵐ[volume.restrict (Icc a b)] fun t => R * f t) :
    Real.pi / (2*R) ≤ d := by
  have h := intervalIntegral.integral_mono_ae_restrict hab hac.intervalIntegrable_deriv
    (hf.const_mul R) hs
  rw [hac.integral_deriv_eq_sub, intervalIntegral.integral_const_mul, hm] at h
  apply (div_le_iff₀ (by positivity : 0 < 2*R)).2
  exact (ht.trans h).trans_eq (by ring)

end Boussinesq.Christoffel.Blocks

#print axioms Boussinesq.Christoffel.Blocks.rectangle
#print axioms Boussinesq.Christoffel.Blocks.half_turn
