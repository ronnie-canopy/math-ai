import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi, by Claude. Single steps of six papers in tex/, each a statement about real numbers.

* `HalfOrder`: the last two inequalities in the proof of Lemma 2.1 of half-order-shift.tex.
* `Plate`: the elementary bound for buckling in Theorem 1.4 of plate-ratios.tex.
* `Memory`: the values of F_B(0) in dimensions two and three in Corollary 2.4 of position-memory.tex.
* `PowerHeat`: Lemma 4.1 of power-heat.tex and the last inequality for small exponents after it.
* `Bottom`: the bound R_d ≤ 8 + 3 log (ρ/7) in Theorem 4.2 of every-index.tex.
* `HeatLoss`: the elementary inequalities in the proof of Lemma 3.3 of riesz-heat-loss.tex.

The operators, spectra and integrals of these papers do not occur here.
-/

open Real

namespace HalfOrder

/-- The polynomial lower bound for (F - H)/w² on (0,1). -/
theorem polynomial {w : ℝ} (h0 : 0 < w) (h1 : w < 1) :
    1/25 < 62491/420000 - 11057/15750*w + 13187/12600*w^2 + 138139/252000*w^3 - 13859/16800*w^4 := by
  have hc : 0 ≤ w*(1-w) := mul_nonneg h0.le (by linarith)
  -- tangent at .31 plus (w - .31)² times a concave quadratic, which is at least .36 on [0,1]
  have q : 36/100 ≤ 62491/420000 - 11057/15750*w + 13187/12600*w^2 + 138139/252000*w^3 - 13859/16800*w^4
      - (62491/420000 - 11057/15750*w + 13187/12600*w^2 + 138139/252000*w^3 - 13859/16800*w^4)
      + (36/100 + w*(1-w)*(13859/16800)) := by linarith [mul_nonneg hc (by norm_num : (0:ℝ) ≤ 13859/16800)]
  nlinarith [sq_nonneg (w-31/100), mul_nonneg hc (sq_nonneg (w-31/100)), mul_nonneg h0.le (sq_nonneg (w-31/100)),
    mul_nonneg (sub_nonneg.2 h1.le) (sq_nonneg (w-31/100)), q]

/-- The case w ≥ 1. -/
theorem tail {w : ℝ} (h : 1 ≤ w) :
    (96/100 - 43/100*(5/7)/w) + 1/25 ≤ 1 - 8*(10/3-π)/(5*w) := by
  have p := pi_gt_d4
  have w0 : 0 < w := by linarith
  rw [← sub_nonneg]
  have e : 1 - 8*(10/3-π)/(5*w) - (96/100 - 43/100*(5/7)/w + 1/25) = (43/100*(5/7) - 8*(10/3-π)/5)/w := by
    field_simp; ring
  rw [e]
  exact div_nonneg (by linarith) w0.le

end HalfOrder

namespace Plate

/-- The explicit bound for F₂ is below (d² + 8d + 20)/(d + 2)². -/
theorem buckling {d : ℝ} (hd : 0 < d) :
    1 + 4*(d+4)^2/((d+2)*(√(d*(d+2)) + 2*√2)^2) < (d^2+8*d+20)/(d+2)^2 := by
  have a := sq_sqrt (show 0 ≤ d*(d+2) by positivity)
  have b := sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)
  have c : d < √2*√(d*(d+2)) := by
    rw [← sqrt_mul (by norm_num)]
    exact lt_sqrt_of_sq_lt (by nlinarith)
  have key : (d+4)*(d+2) < (√(d*(d+2)) + 2*√2)^2 := by nlinarith
  have e : (d^2+8*d+20)/(d+2)^2 = 1 + 4*(d+4)^2/((d+2)*((d+4)*(d+2))) := by field_simp; ring
  rw [e]
  have := div_lt_div_of_pos_left (show 0 < 4*(d+4)^2 by positivity) (show 0 < (d+2)*((d+4)*(d+2)) by positivity)
    (mul_lt_mul_of_pos_left key (show 0 < d+2 by linarith))
  linarith

/-- In the plane it equals 17/8. -/
theorem buckling_plane : 1 + 4*((2:ℝ)+4)^2/((2+2)*(√(2*(2+2)) + 2*√2)^2) = 17/8 := by
  have e : √((2:ℝ)*(2+2)) = 2*√2 := by
    rw [show (2:ℝ)*(2+2) = 2^2*2 by norm_num, sqrt_mul (by norm_num), sqrt_sq (by norm_num)]
  have b := sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)
  rw [e, show (2*√2 + 2*√2)^2 = 16*√2^2 by ring, b]; norm_num

end Plate

namespace Memory
variable {l R M F : ℝ}

/-- λ² F_B(0) = (j² + 4)/12 in the plane, with j² = λR². -/
theorem plane (first : 8*l*F = 2*R^2 + (2-6)*M) (second : 3*l*M = l*R^2 + 2*(2-4)/2) :
    l^2*F = (l*R^2+4)/12 := by
  linear_combination l/8*first - 1/6*second

/-- F_B(0) for the unit ball in three dimensions, where λ = π². -/
theorem space (first : 8*π^2*F = 3*1^2 + (3-6)*M) (second : 3*π^2*M = π^2*1^2 + 3*(3-4)/2) :
    F = (3+4*π^2)/(16*π^4) := by
  have p := pi_pos
  rw [eq_div_iff (by positivity)]
  linear_combination 2*π^2*first - 2*second

end Memory

namespace PowerHeat
variable {a c : ℝ}

lemma tangent (ha : 0 ≤ a) (ha1 : a ≤ 1) {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    x^a ≤ y^a + a*y^(a-1)*(x-y) := by
  have h := rpow_one_add_le_one_add_mul_self (s := x/y-1) (p := a) (by linarith [div_pos hx hy]) ha ha1
  rw [show 1+(x/y-1) = x/y by ring, div_rpow hx.le hy.le, div_le_iff₀ (rpow_pos_of_pos hy a)] at h
  rw [rpow_sub_one hy.ne']
  calc x^a ≤ (1+a*(x/y-1))*y^a := h
    _ = _ := by field_simp

/-- The trapezoidal rule for the concave function x^a lies below the integral. -/
lemma trapezoid (ha : 0 < a) (ha1 : a ≤ 1) {x : ℝ} (hx : 0 < x) :
    (x^a + (x+1)^a)/2 ≤ ((x+1)^(a+1) - x^(a+1))/(a+1) := by
  have d : ∀ s : ℝ, 0 ≤ s → HasDerivAt
      (fun s => ((x+s)^(a+1) - x^(a+1))/(a+1) - s/2*(x^a+(x+s)^a))
      (((x+s)^a - x^a - s*(a*(x+s)^(a-1)))/2) s := by
    intro s hs
    have p : 0 < x+s := by linarith
    have i : HasDerivAt (fun s => x+s) 1 s := by simpa using (hasDerivAt_id s).const_add x
    have d1 := ((i.rpow_const (p := a+1) (Or.inl p.ne')).sub_const (x^(a+1))).div_const (a+1)
    have d2 := ((hasDerivAt_id s).div_const 2).mul ((i.rpow_const (p := a) (Or.inl p.ne')).const_add (x^a))
    refine (d1.sub d2).congr_deriv ?_
    have : a+1 ≠ 0 := by linarith
    rw [show a+1-1 = a by ring]
    simp only [id]
    field_simp
    ring
  have m : MonotoneOn (fun s => ((x+s)^(a+1) - x^(a+1))/(a+1) - s/2*(x^a+(x+s)^a)) (Set.Icc 0 1) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc _ _)
    · exact fun s hs => (d s hs.1).continuousAt.continuousWithinAt
    · exact fun s hs => (d s (interior_subset hs).1).differentiableAt.differentiableWithinAt
    · intro s hs
      have hs := interior_subset hs
      rw [(d s hs.1).deriv]
      have := tangent ha.le ha1 hx (show 0 < x+s by linarith [hs.1])
      linarith
  have := m ⟨le_rfl, zero_le_one⟩ ⟨zero_le_one, le_rfl⟩ zero_le_one
  simp only [add_zero, sub_self, zero_div, zero_mul] at this
  linarith

/-- Lemma 4.1 before division, with F k = (k + c)^a. Here B and C₀ are the coefficients of the form L. -/
theorem margin (ha : 0 < a) (ha1 : a ≤ 1) (hc : 0 < c) {n : ℕ} (hn : 1 ≤ n) :
    n*a*c^a - (c-(1-a)/2)*((n+c)^a - c^a) ≤
      (1+a)*((n-a)/(1+a)*(n+c)^a + (n*a-1)/(1+a)*c^a - ∑ k ∈ Finset.Ico 1 n, ((k:ℝ)+c)^a) := by
  have sum : ∀ n : ℕ, 1 ≤ n → ∑ k ∈ Finset.Ico 1 n, ((k:ℝ)+c)^a ≤
      ((n+c)^(a+1) - c^(a+1))/(a+1) - (c^a + (n+c)^a)/2 := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base =>
      have := trapezoid ha ha1 hc
      simp only [Finset.Ico_self, Finset.sum_empty, Nat.cast_one]
      rw [add_comm 1 c]
      linarith
    | succ n hn ih =>
      rw [Finset.sum_Ico_succ_top hn]
      have := trapezoid ha ha1 (show 0 < (n:ℝ)+c by positivity)
      push_cast
      rw [show (n:ℝ)+1+c = n+c+1 by ring]
      have e : ((n+c+1)^(a+1) - c^(a+1))/(a+1) =
          ((n+c)^(a+1) - c^(a+1))/(a+1) + ((n+c+1)^(a+1) - (n+c)^(a+1))/(a+1) := by ring
      rw [e]; linarith
  have h := sum n hn
  have p : 0 < (n:ℝ)+c := by positivity
  rw [rpow_add_one p.ne', rpow_add_one hc.ne'] at h
  have a1 : 0 < 1+a := by linarith
  have h' := mul_le_mul_of_nonneg_left h a1.le
  have e1 : (1+a)*(((n+c)^a*(n+c) - c^a*c)/(a+1) - (c^a + (n+c)^a)/2)
      = ((n+c)^a*(n+c) - c^a*c) - (1+a)*(c^a + (n+c)^a)/2 := by field_simp; ring
  have e2 : (1+a)*((n-a)/(1+a)*(n+c)^a + (n*a-1)/(1+a)*c^a - ∑ k ∈ Finset.Ico 1 n, ((k:ℝ)+c)^a)
      = (n-a)*(n+c)^a + (n*a-1)*c^a - (1+a)*∑ k ∈ Finset.Ico 1 n, ((k:ℝ)+c)^a := by field_simp
  rw [e1] at h'
  rw [e2]
  linarith

/-- The right side of the bound for small exponents is positive, for 0 < a ≤ 2/3 and n ≥ 2. -/
theorem small {n : ℝ} (ha : 0 < a) (ha1 : a ≤ 2/3) (hn : 2 ≤ n) :
    0 < (n*(3/4) - (3/4-(1-a)/2)*(11*n/20+53/100))/(1+a) - 23/100*(n-1)
      - 3/10*max (-((n*a-1)/(1+a))) 0 := by
  have a1 : 0 < 1+a := by linarith
  have e : max (-((n*a-1)/(1+a))) 0 = max (1-n*a) 0/(1+a) := by
    rw [← neg_div, neg_sub]
    rcases le_total 0 (1-n*a) with h | h
    · rw [max_eq_left h, max_eq_left (div_nonneg h a1.le)]
    · rw [max_eq_right h, max_eq_right (div_nonpos_of_nonpos_of_nonneg h a1.le), zero_div]
  rw [e]
  have f : (n*(3/4) - (3/4-(1-a)/2)*(11*n/20+53/100))/(1+a) - 23/100*(n-1) - 3/10*(max (1-n*a) 0/(1+a))
      = (n*(3/4) - (3/4-(1-a)/2)*(11*n/20+53/100) - 23/100*(n-1)*(1+a) - 3/10*max (1-n*a) 0)/(1+a) := by
    field_simp
  rw [f]
  apply div_pos _ a1
  rcases le_total 0 (1-n*a) with h | h
  · rw [max_eq_left h]; nlinarith [mul_nonneg (sub_nonneg.2 hn) ha.le]
  · rw [max_eq_right h]; nlinarith [mul_nonneg (sub_nonneg.2 hn) (sub_nonneg.2 ha1)]

end PowerHeat

namespace Bottom

/-- If t > 6 solves exp t = .29 ρ (t - .13)³ and ρ ≥ 7, then log ρ + t ≤ 8 + 3 log (ρ/7). -/
theorem radius {r t : ℝ} (hr : 7 ≤ r) (ht : 6 < t) (root : exp t = 29/100*r*(t-13/100)^3) :
    log r + t ≤ 8 + 3*log (r/7) := by
  have r0 : 0 < r := by linarith
  rw [log_div r0.ne' (by norm_num)]
  by_contra! h
  set y := (t-13/100)/6 with hy
  have y0 : 0 < y := by rw [hy]; linarith
  have t' : t = 6*y+13/100 := by rw [hy]; ring
  -- exp (y - 1) ≥ y, so exp (t/2) ≥ exp (3 + .065) y³
  have g : y^3 ≤ exp (3*y-3) := by
    have := pow_le_pow_left₀ y0.le (by linarith [add_one_le_exp (y-1)] : y ≤ exp (y-1)) 3
    rwa [← exp_nat_mul, show ((3:ℕ):ℝ)*(y-1) = 3*y-3 by push_cast; ring] at this
  -- the assumption bounds ρ² above
  have up : r^2 < 7^3*exp (t-8) := by
    rw [← log_lt_log_iff (by positivity) (by positivity), log_mul (by positivity) (exp_pos _).ne', log_exp,
      log_pow, log_pow]
    push_cast; linarith
  have num : (29/100*216:ℝ)^2*343 < exp (1413/100) := by
    have e1 : (2.7182818283:ℝ)^14 < exp 14 := by
      have := pow_lt_pow_left₀ exp_one_gt_d9 (by norm_num) (n := 14) (by norm_num)
      rwa [← exp_nat_mul, mul_one] at this
    have e2 : (1+13/100+(13/100)^2/2:ℝ) ≤ exp (13/100) := quadratic_le_exp_of_nonneg (by norm_num)
    rw [show (1413/100:ℝ) = 14+13/100 by norm_num, exp_add]
    calc (29/100*216:ℝ)^2*343 < (2.7182818283:ℝ)^14*(1+13/100+(13/100)^2/2) := by norm_num
      _ ≤ _ := mul_le_mul e1.le e2 (by norm_num) (exp_pos _).le
  have sq : exp t^2 = (29/100*216)^2*r^2*(y^3)^2 := by rw [root, t']; ring
  have low : (y^3)^2 ≤ exp (6*y-6) := by
    have := pow_le_pow_left₀ (by positivity) g 2
    rwa [← exp_nat_mul, show ((2:ℕ):ℝ)*(3*y-3) = 6*y-6 by push_cast; ring] at this
  have s1 : exp t^2 < (29/100*216)^2*(7^3*exp (t-8))*exp (6*y-6) := by
    rw [sq]
    exact mul_lt_mul (mul_lt_mul_of_pos_left up (by norm_num)) low (by positivity) (by positivity)
  have s2 : exp t^2 = exp (1413/100)*(exp (t-8)*exp (6*y-6)) := by
    rw [← exp_add, ← exp_add, ← exp_nat_mul]; congr 1; rw [t']; push_cast; ring
  rw [s2] at s1
  have pos : 0 < exp (t-8)*exp (6*y-6) := by positivity
  nlinarith

end Bottom

namespace HeatLoss

/-- Below the threshold (p+2)b/(p+1) each summand of 2z R₁ - (p+2) R₂ is nonnegative. -/
theorem below {p b z l : ℝ} (hp : 0 < p) (hb : 0 < b) (hl : b ≤ l) (hz : z ≤ (p+2)*b/(p+1)) :
    0 ≤ max (z-l) 0*(2*z-(p+2)*max (z-l) 0) := by
  rcases le_total (z-l) 0 with h | h
  · rw [max_eq_right h]; simp
  · rw [max_eq_left h]
    rw [le_div_iff₀ (by linarith)] at hz
    exact mul_nonneg h (by nlinarith)

/-- Above it the loss from rounding is at most 2(p+2)(z-b)². -/
theorem above {p b z : ℝ} (hp : 0 < p) (hb : 0 < b) (hz : (p+2)*b/(p+1) ≤ z) :
    2*z*(z-b) ≤ 2*(p+2)*(z-b)^2 := by
  rw [div_le_iff₀ (by linarith)] at hz
  have : 0 ≤ z-b := by nlinarith
  nlinarith [mul_nonneg this (show 0 ≤ (p+2)*(z-b)-z by linarith)]

/-- The count beyond A. Here s = √(A/E) and K' = 1 - K. -/
theorem count {p H A E K' s : ℝ} (hp : 1 ≤ p) (hE : 0 < E) (hA : 0 ≤ A) (hAE : A ≤ E) (hH : 0 ≤ H)
    (hK : 0 ≤ K') (hK1 : K' ≤ 1) (large : p*H ≤ K'*A) (hs : s = √(A/E)) :
    1 - K'*s ≤ (1-H/E)^p := by
  have q : A/E ≤ s := by
    rw [hs]
    exact le_sqrt_of_sq_le (by
      have a0 : 0 ≤ A/E := by positivity
      have a1 : A/E ≤ 1 := (div_le_one hE).2 hAE
      nlinarith)
  have HE : H ≤ E := by nlinarith
  have b := one_add_mul_self_le_rpow_one_add (s := -(H/E)) (by linarith [(div_le_one hE).2 HE]) hp
  rw [← sub_eq_add_neg] at b
  have l : p*(H/E) ≤ K'*(A/E) := by
    rw [← mul_div_assoc, ← mul_div_assoc]; exact div_le_div_of_nonneg_right large hE.le
  have := mul_le_mul_of_nonneg_left q hK
  linarith

end HeatLoss

#print axioms HalfOrder.polynomial
#print axioms HalfOrder.tail
#print axioms Plate.buckling
#print axioms Plate.buckling_plane
#print axioms Memory.plane
#print axioms Memory.space
#print axioms PowerHeat.margin
#print axioms PowerHeat.small
#print axioms Bottom.radius
#print axioms HeatLoss.below
#print axioms HeatLoss.above
#print axioms HeatLoss.count
