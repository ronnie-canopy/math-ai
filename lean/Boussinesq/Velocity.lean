import Mathlib

/-!
# Exact identities in the proof of Theorem 9.5 of the velocity note (`thm:hulltransport`)

For a Jacobi matrix `a(n)δ_{n+1} + a(n-1)δ_{n-1} + b(n)δ_n`, Green's function
`G(n,l) = u₋(n)u₊(l)/W` (`n ≤ l`) with `W = a(n)(u₋(n)u₊(n+1) - u₋(n+1)u₊(n))`, and
`hₙ = 2a(n)G(n,n+1) - 1`:

* `h_sq`: `hₙ² = 1 + 4a(n)² gₙ g_{n+1}` (`gₙ = G(n,n)`).
* `h_sum`: `hₙ + h_{n-1} = 2(z - b(n)) gₙ`, from the difference equation for `u₋` at `n` and the
  constancy of the Wronskian.
* `detB_one`: if `a·Im(φ̄₀φ₁) = -1/2` (the Wronskian normalization of the note), the two-site matrix
  `B = 2a [[|φ₀|², Re(φ̄₀φ₁)], [Re(φ̄₀φ₁), |φ₁|²]]` has determinant one.
* `trace_norm`: `det B = 1` gives `|z| = tr B` for `z = (2, B₀₀ - B₁₁, 2B₀₁)`.
* `speed_bound`: `4a² d₀ d₁ ≥ 1` (from `h₀² ≤ 0`) gives `d₀ + d₁ ≥ 1/a`, the source of `v ≤ 2‖a‖∞`.

No `sorry`.
-/

namespace Boussinesq.Velocity

open Complex

theorem h_sq (a um0 um1 up0 up1 W : ℂ) (hW : W ≠ 0) (hWn : W = a * (um0 * up1 - um1 * up0)) :
    (2 * a * (um0 * up1 / W) - 1) ^ 2 = 1 + 4 * a ^ 2 * (um0 * up0 / W) * (um1 * up1 / W) := by
  field_simp
  rw [hWn]
  ring

/-- `um_` are `u₋(n-1), u₋(n), u₋(n+1)`, `up_` are `u₊(n), u₊(n+1)`; `hm` is the equation
for `u₋` at `n`. `W` is the (constant) Wronskian, used for both `G(n-1,n)` and `G(n,n+1)`. -/
theorem h_sum (a0 a1 b z umm um0 um1 up0 up1 W : ℂ) (hW : W ≠ 0)
    (hm : a1 * um1 + a0 * umm + b * um0 = z * um0)
    (hWn : W = a1 * (um0 * up1 - um1 * up0)) :
    (2 * a1 * (um0 * up1 / W) - 1) + (2 * a0 * (umm * up0 / W) - 1) = 2 * (z - b) * (um0 * up0 / W) := by
  field_simp
  linear_combination (2 * up0) * hm - 2 * hWn

theorem detB_one (a : ℝ) (φ0 φ1 : ℂ) (hW : a * ((starRingEnd ℂ) φ0 * φ1).im = -1 / 2) :
    (2 * a * normSq φ0) * (2 * a * normSq φ1) - (2 * a * ((starRingEnd ℂ) φ0 * φ1).re) ^ 2 = 1 := by
  have : (2 * a * normSq φ0) * (2 * a * normSq φ1) - (2 * a * ((starRingEnd ℂ) φ0 * φ1).re) ^ 2
      = 4 * (a * ((starRingEnd ℂ) φ0 * φ1).im) ^ 2 := by
    simp [normSq_apply]; ring
  rw [this, hW]; norm_num

theorem trace_norm (B00 B01 B11 : ℝ) (h : B00 * B11 - B01 ^ 2 = 1) :
    2 ^ 2 + (B00 - B11) ^ 2 + (2 * B01) ^ 2 = (B00 + B11) ^ 2 := by
  linear_combination (-4) * h

theorem speed_bound (a d0 d1 : ℝ) (ha : 0 < a) (h0 : 0 ≤ d0) (h1 : 0 ≤ d1)
    (h : 1 ≤ 4 * a ^ 2 * d0 * d1) : 1 / a ≤ d0 + d1 := by
  rw [div_le_iff₀ ha]
  have h2 : 1 ≤ (a * (d0 + d1)) ^ 2 := by nlinarith [sq_nonneg (d0 - d1), sq_nonneg a]
  have h3 : 0 ≤ a * (d0 + d1) := mul_nonneg ha.le (by linarith)
  nlinarith [h2, h3]

end Boussinesq.Velocity
