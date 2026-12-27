import Mathlib

/-! VII.5.9. Uniform observation on shrinking height windows.

Use the product of the vector unit sphere with the compact height
interval [-1,1]. The height function is the absolute imaginary part.
At height zero, an observing block gives positive denominator. A vector
with nonzero observed complement has divergent window integrals.
-/

open Set

namespace Boussinesq.ObservedWindow

variable {X : Type*} [TopologicalSpace X]

theorem uniform {s : Set X} (hs : IsCompact s)
    (height residual : X → ℝ) (q : ℕ → X → ℝ)
    (hh : Continuous height) (hr : Continuous residual)
    (hc : ∀ n, Continuous (q n)) (hm : Monotone q)
    (hn : ∀ x ∈ s, 0 ≤ height x)
    (ho : ∀ x ∈ s, height x = 0 → ∃ n, 0 < q n x)
    (hd : ∀ x ∈ s, height x = 0 → 0 < residual x → ∀ b : ℝ, ∃ n, b < q n x)
    {ε : ℝ} (he : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ x ∈ s, (n : ℝ) * height x ≤ 1 →
      residual x < ε * q n x := by
  let U (n : ℕ) := {x | 1 < (n : ℝ) * height x} ∪ {x | residual x < ε * q n x}
  have hU (n : ℕ) : IsOpen (U n) :=
    (isOpen_lt continuous_const (continuous_const.mul hh)).union
      (isOpen_lt hr (continuous_const.mul (hc n)))
  have hmono : Monotone U := by
    intro i j hij x hx
    rcases hx with hx | hx
    · change 1 < (i : ℝ) * height x at hx
      have hpos : 0 < height x := by
        by_contra! h
        have := mul_nonpos_of_nonneg_of_nonpos (Nat.cast_nonneg (α := ℝ) i) h
        linarith
      exact Or.inl (hx.trans_le (mul_le_mul_of_nonneg_right
        (Nat.cast_le.mpr hij) hpos.le))
    · exact Or.inr (lt_of_lt_of_le hx (mul_le_mul_of_nonneg_left (hm hij x) he.le))
  have hcov : s ⊆ ⋃ n, U n := by
    intro x hx
    apply mem_iUnion.mpr
    rcases (hn x hx).eq_or_lt with hz | hp
    · by_cases h : 0 < residual x
      · obtain ⟨i, hi⟩ := hd x hx hz.symm h (residual x / ε)
        exact ⟨i, Or.inr (by simpa [mul_comm] using (div_lt_iff₀ he).mp hi)⟩
      · obtain ⟨i, hi⟩ := ho x hx hz.symm
        exact ⟨i, Or.inr (lt_of_le_of_lt (not_lt.mp h) (mul_pos he hi))⟩
    · obtain ⟨i, hi⟩ := exists_nat_gt (1 / height x)
      exact ⟨i, Or.inl ((div_lt_iff₀ hp).mp hi)⟩
  obtain ⟨N, hN⟩ := hs.elim_directed_cover U hU hcov hmono.directed_le
  refine ⟨N, ?_⟩
  intro n hn' x hx h
  exact (hmono hn' (hN hx)).resolve_left (not_lt.mpr h)

end Boussinesq.ObservedWindow
