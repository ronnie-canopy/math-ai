import Mathlib

/-! Part IX.2.1. The real central interval, the normalized jet at a pulse,
and the estimates used after dilation. The existence of the matching
parameters, smoothing, and gluing are separate analytic arguments. -/

namespace Boussinesq.PointSpectrum

/-- At E + p = 0, a solution of 4 f'' = -q f gives a solution of the
modified first-order system. The third coordinate is the modified second
derivative. This formulation does not require differentiating q. -/
theorem square_jet {f g q : ℝ → ℝ} {x : ℝ}
    (hf : HasDerivAt f (g x) x)
    (hg : HasDerivAt g (-q x * f x / 4) x) :
    HasDerivAt (fun y => f y * f y) (2 * f x * g x) x ∧
    HasDerivAt (fun y => 2 * f y * g y)
      (2 * g x ^ 2 - q x * (f x * f x) / 2) x ∧
    HasDerivAt (fun y => 2 * (g y * g y))
      (-q x * (2 * f x * g x) / 2) x := by
  refine ⟨?_, ?_, ?_⟩
  · refine (hf.mul hf).congr_deriv ?_
    ring
  · refine ((hf.const_mul 2).mul hg).congr_deriv ?_
    ring
  · refine ((hg.mul hg).const_mul 2).congr_deriv ?_
    ring

/-- With incoming jet (1, a+ib, h+ik), the two midpoint equations
uniquely determine both pulse masses. -/
theorem half_pulse (a b k m c : ℝ) :
    (a - m / 4 = 0 ∧ k - m * b / 4 - c / 2 = 0) ↔
    (m = 4 * a ∧ c = 2 * k - 2 * a * b) := by
  constructor
  · rintro ⟨hm, hc⟩
    have he : m = 4 * a := by linarith
    rw [he] at hc
    exact ⟨he, by linarith⟩
  · rintro ⟨rfl, rfl⟩
    constructor <;> ring

/-- Exact full pulse matching in normalized complex coordinates.
The desired outgoing jet is (1, -conj v, conj w). -/
theorem full_pulse (v w : ℂ) (m c : ℝ)
    (hm : m = 4 * v.re) (hc : c = 2 * w.im - 2 * v.re * v.im) :
    v - (m : ℂ) / 2 = -star v ∧
    w - (m : ℂ) * v / 2 + (m : ℂ)^2 / 8 - Complex.I * c = star w := by
  subst m c
  constructor <;> apply Complex.ext <;> simp [pow_two] <;> ring

/-- At x = |E|^(1/6), after dilating by x², both costs beat the leading
constant by at least 0.9 x⁴. Inputs are the unit-energy estimates. -/
theorem saving {x Q P : ℝ} (hx : 0 < x) (hx' : x ≤ 1 / 2)
    (hQ : Q ≤ 8 / (2 / x - 2.35 + 2.88))
    (hP : P ≤ 2 * (2 / x - 2.35) + 3.68) :
    max (x^2 * Q) (x^4 * P) < 4*x^3 - 0.9*x^4 := by
  apply max_lt
  · have hd : 0 < 2 / x - 2.35 + 2.88 := by
      linarith [div_pos (by norm_num : (0:ℝ) < 2) hx]
    apply lt_of_le_of_lt (mul_le_mul_of_nonneg_left hQ (sq_nonneg x))
    rw [← mul_div_assoc, div_lt_iff₀ hd]
    field_simp
    nlinarith [mul_pos hx (show 0 < 320 - 477*x by linarith)]
  · apply lt_of_le_of_lt (mul_le_mul_of_nonneg_left hP (by positivity : 0 ≤ x^4))
    field_simp
    linarith


/-- Contradiction in the local oscillation test. These assumptions are
the rescaled energy bounds and the weighted coefficient budget. -/
theorem oscillation_gap {g e n z : ℝ} (hg : 4.1 ≤ g) (he : g^3 ≤ e)
    (hn : 0 ≤ n) (hb : n*g^2 ≤ (1-z)*e) :
    10.1 + 0.101*z*e + 1.61*n < e/4 := by
  have h₂ : (4.1:ℝ)^2 ≤ g^2 := by nlinarith
  have h₃ : (4.1:ℝ)^3 ≤ g^3 := by
    calc
      _ = (4.1:ℝ) * 4.1^2 := by ring
      _ ≤ g * g^2 := mul_le_mul hg h₂ (by norm_num) (by linarith)
      _ = _ := by ring
  linarith [mul_le_mul_of_nonneg_left h₂ hn]

/-- In a countable gluing construction, a single index with strict
slack leaves room for a summable perturbation of both normalized costs.
No uniform margin on the remaining blocks is required. -/
theorem reserve {ι : Type*} {w q p : ι → ℝ} (i : ι)
    (hw : Summable w) (budget : ∑' j, w j ≤ 1)
    (hq : ∀ j, 0 ≤ q j ∧ q j ≤ w j) (hp : ∀ j, 0 ≤ p j ∧ p j ≤ w j)
    (qi : q i < w i) (pi : p i < w i) :
    Summable q ∧ Summable p ∧ ∃ δ : ℝ, 0 < δ ∧
      (∑' j, q j) + δ < 1 ∧ (∑' j, p j) + δ < 1 := by
  have sq := Summable.of_nonneg_of_le (fun j => (hq j).1) (fun j => (hq j).2) hw
  have sp := Summable.of_nonneg_of_le (fun j => (hp j).1) (fun j => (hp j).2) hw
  have aq := lt_of_lt_of_le (sq.tsum_lt_tsum (fun j => (hq j).2) qi hw) budget
  have ap := lt_of_lt_of_le (sp.tsum_lt_tsum (fun j => (hp j).2) pi hw) budget
  obtain ⟨b, hb, hb'⟩ := exists_between (max_lt aq ap)
  exact ⟨sq, sp, 1-b, by linarith, by linarith [(max_lt_iff.mp hb).1],
    by linarith [(max_lt_iff.mp hb).2]⟩

/-- From the integrated flux and the Bessel estimate to the joint
spectral bound. W stands for the integral of the weighted coefficient. -/
theorem weighted_cost {A B W : ℝ} (ha : 0 ≤ A) (hb : 0 ≤ B) (hW : 0 ≤ W)
    (flux : 3*A ≤ 81/8*B + 17/4*Real.sqrt (A*B))
    (mass : B ≤ 81/7*(6*W) + A/294) :
    36.9*B + 4.7*A ≤ 5200*W := by
  have hs : 6 * Real.sqrt (A*B) ≤ A + 9*B := by
    nlinarith [sq_nonneg (A - 9*B), Real.sq_sqrt (mul_nonneg ha hb)]
  linarith

end Boussinesq.PointSpectrum
