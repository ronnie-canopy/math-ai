import Mathlib

/-! Algebra and differentiation used in notes/collision-asymptotic.md. -/
namespace Boussinesq.CollisionCount

/-- Changing the two negative phases by opposite errors costs only their gap. -/
theorem radialError (a b c u v : ℝ) :
    (a+u)^2 + (b-u-v)^2 + (c+v)^2 - (a^2+b^2+c^2) =
      2*(a-b)*u + 2*(c-b)*v + u^2 + (u+v)^2 + v^2 := by ring

/-- Exact radial quantization at a triple collision, in turns. -/
theorem tripleRadius (a b c : ℝ) (m n : ℤ) (sum : a+b+c=0)
    (first : b-a=m) (second : c-b=n) :
    3*(a^2+b^2+c^2) = 2*((m:ℝ)^2+m*n+(n:ℝ)^2) := by
  rw [← first, ← second]
  linear_combination (a+b+c)*sum

/-- First differentiation after dividing the radial derivative by x'. -/
theorem rolleStep {x y f g h : ℝ → ℝ} {t : ℝ}
    (dx : HasDerivAt x (f t) t) (dy : HasDerivAt y (g t) t)
    (ratio : ∀ z, g z = f z * h z)
    (dh : HasDerivAt h (deriv h t) t) (_nz : f t ≠ 0) :
    HasDerivAt (fun z => x z + y z * h z)
      ((f t ^ 2 + g t ^ 2) / f t + y t * deriv h t) t := by
  have eq : (f t ^ 2 + g t ^ 2) / f t + y t * deriv h t =
      f t + (g t * h t + y t * deriv h t) := by
    rw [ratio]
    field_simp
    ring
  rw [eq]
  exact dx.add (dy.mul dh)

/-- Integer counts for three pairwise sets with all pair intersections equal. -/
theorem distinctCount {α : Type*} [DecidableEq α] (A B C T : Finset α)
    (ab : A ∩ B = T) (ac : A ∩ C = T) (bc : B ∩ C = T) :
    (A ∪ B ∪ C).card + 2*T.card = A.card + B.card + C.card := by
  have first := Finset.card_union_add_card_inter A B
  have second := Finset.card_union_add_card_inter (A ∪ B) C
  rw [ab] at first
  rw [Finset.union_inter_distrib_right, ac, bc, Finset.union_idempotent] at second
  omega

end Boussinesq.CollisionCount
