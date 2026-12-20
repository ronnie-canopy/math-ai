import Mathlib

/-!
# Paper 0, Proposition 7.5: the example on `y³ - y = z⁴ - z`

The example after Proposition 7.5 (`prop:invfibre`), with `m = 4`, `g = 3`, `p = 3`. The divisor `D`
consists of `(z, y) = (1, 0)` and two of the three points `(0, -1), (0, 0), (0, 1)` over `z = 0`.

* `smooth_affine`: the affine curve `F = y³ - y - z⁴ + z = 0` has no singular point over `ℂ`.
* `on_curve`: the four points lie on the curve.
* `nonspecial`: no nonzero element of `span{1, z, y} = L(4P∞) = L(K)` vanishes on `D`, so `D` is
  nonspecial (`ℓ(K - D) = 0`).
* `W1_eq`: an element `c₀ + c₁z + c₂y + c₃z² + c₄zy` of `L(7P∞)` vanishes on `D` exactly when
  `c₀ = c₂ = 0` and `c₁ + c₃ = 0`. So `W₁ = L(7P∞ - D) = span{z² - z, zy}` for all three choices.
* `extra_zero`: both `z² - z` and `zy` vanish at all three points over `z = 0`, so the common zero
  divisor of `W₁` is larger than `D`. The determinant in `1, y` is `2z²(z - 1)` (`det_1y`).

The identification of `L(nP∞)` with the monomials of pole order at most `n` (`1, z, y, z², zy` with
orders `0, 3, 4, 6, 7`) is the standard Weierstrass gap computation and is not formalized.
-/

namespace Boussinesq.InvFibre

/-- `F(z, y) = y³ - y - z⁴ + z`. -/
def F (z y : ℂ) : ℂ := y ^ 3 - y - z ^ 4 + z

theorem smooth_affine (z y : ℂ) (h : F z y = 0) (hy : 3 * y ^ 2 - 1 = 0) (hz : -4 * z ^ 3 + 1 = 0) :
    False := by
  unfold F at h
  -- On the critical sets, `y³ - y = -2y/3` and `z⁴ - z = -3z/4`, so `z = 8y/9`.
  have hz8 : z = 8 * y / 9 := by
    linear_combination (4 / 3 : ℂ) * h - (4 * y / 9) * hy - (z / 3) * hz
  -- Then `1/4 = z³ = 512 y³/729 = 512 y/2187`, so `y = 2187/2048`.
  have hy' : y = 2187 / 2048 := by
    rw [hz8] at hz
    linear_combination (-2187 / 2048 : ℂ) * hz - y * hy
  rw [hy'] at hy
  norm_num at hy

theorem on_curve : F 1 0 = 0 ∧ F 0 (-1) = 0 ∧ F 0 0 = 0 ∧ F 0 1 = 0 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num [F]

/-- `a ≠ b` are the `y`-values of the two chosen points over `z = 0`. -/
theorem nonspecial (a b c0 c1 c2 : ℂ) (hab : a ≠ b)
    (h1 : c0 + c1 * 1 + c2 * 0 = 0) (ha : c0 + c1 * 0 + c2 * a = 0) (hb : c0 + c1 * 0 + c2 * b = 0) :
    c0 = 0 ∧ c1 = 0 ∧ c2 = 0 := by
  have hc2 : c2 = 0 := by
    have : c2 * (a - b) = 0 := by linear_combination ha - hb
    rcases mul_eq_zero.mp this with h | h
    · exact h
    · exact absurd (sub_eq_zero.mp h) hab
  have hc0 : c0 = 0 := by rw [hc2] at ha; linear_combination ha
  refine ⟨hc0, ?_, hc2⟩
  rw [hc0, hc2] at h1; linear_combination h1

/-- The value of `c₀ + c₁z + c₂y + c₃z² + c₄zy` at `(z, y)`. -/
def ev (c0 c1 c2 c3 c4 z y : ℂ) : ℂ := c0 + c1 * z + c2 * y + c3 * z ^ 2 + c4 * z * y

theorem W1_eq (a b c0 c1 c2 c3 c4 : ℂ) (hab : a ≠ b) :
    (ev c0 c1 c2 c3 c4 1 0 = 0 ∧ ev c0 c1 c2 c3 c4 0 a = 0 ∧ ev c0 c1 c2 c3 c4 0 b = 0)
      ↔ (c0 = 0 ∧ c2 = 0 ∧ c1 + c3 = 0) := by
  unfold ev
  constructor
  · rintro ⟨h1, ha, hb⟩
    have hc2 : c2 = 0 := by
      have : c2 * (a - b) = 0 := by linear_combination ha - hb
      rcases mul_eq_zero.mp this with h | h
      · exact h
      · exact absurd (sub_eq_zero.mp h) hab
    have hc0 : c0 = 0 := by rw [hc2] at ha; linear_combination ha
    refine ⟨hc0, hc2, ?_⟩
    rw [hc0] at h1; linear_combination h1
  · rintro ⟨hc0, hc2, h13⟩
    refine ⟨?_, ?_, ?_⟩ <;> simp [hc0, hc2]; linear_combination h13

theorem extra_zero (y : ℂ) : (0 : ℂ) ^ 2 - 0 = 0 ∧ (0 : ℂ) * y = 0 := by simp

theorem det_1y (z : ℂ) : (z * (z - 1)) * (2 * z) - 0 * 0 = 2 * z ^ 2 * (z - 1) := by ring

end Boussinesq.InvFibre
