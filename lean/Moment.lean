import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic

/-!
Research notes for Lotfi Hermi. Moments of the Brownian excursion area A in the Pólya paper.

* `four` is Proposition "C_* > 2.028" by the quartic that touches exp(-u) at 0, 1 and 5/3.
* `eighth` is the bound 1.641 of Section 8, from eight moments.

The moments enter through Takács' recurrence, which is a hypothesis.
-/
namespace Excursion
open Real
noncomputable def evenPart (x : ℝ) := 1 + 5*x/6 + 221*x^2/1512 +
  16565*x^3/1297296 + 51281261*x^4/70396470144
noncomputable def oddPart (x : ℝ) := 1/2 + 5*x/32 + 113*x^2/6144 + 3935*x^3/3096576
noncomputable def upper (x : ℝ) := evenPart x - √(2*π*x)*oddPart x

end Excursion

/- The even Taylor bound holds at any order. -/
namespace Excursion
open Real MeasureTheory
noncomputable def poly (n : ℕ) (u : ℝ) :=
  ∑ j ∈ Finset.range (n+1), (-u)^j / (j.factorial : ℝ)

theorem weightedDeriv (n : ℕ) (u : ℝ) :
    HasDerivAt (fun v => exp v * poly n v)
      (exp u * ((-u)^n / (n.factorial : ℝ))) u := by
  induction n with
  | zero => simpa [poly] using Real.hasDerivAt_exp u
  | succ n ih =>
    have hp : (fun v => exp v * poly (n+1) v) =
        (fun v => exp v * poly n v) +
        (fun v => exp v * ((-v)^(n+1) / ((n+1).factorial : ℝ))) := by
      funext v
      simp only [poly, Pi.add_apply, Finset.sum_range_succ, mul_add]
    rw [hp]
    have h := ((hasDerivAt_id' u).neg.pow (n+1)).div_const ((n+1).factorial : ℝ)
    convert ih.add ((Real.hasDerivAt_exp u).mul h) using 1
    all_goals try rfl
    all_goals simp [Nat.factorial_succ, Pi.pow_apply]
    field_simp
    ring

theorem evenTaylor (n : ℕ) (u : ℝ) (hu : 0 ≤ u) :
    exp (-u) ≤ poly (2*n) u := by
  have h := monotone_of_hasDerivAt_nonneg (weightedDeriv (2*n)) (by
    intro v
    change 0 ≤ exp v * ((-v)^(2*n) / ((2*n).factorial : ℝ))
    rw [pow_mul]
    positivity)
  have hz : poly (2*n) 0 = 1 := by
    simp [poly, zero_pow_eq, ite_div]
  rw [exp_neg, inv_le_iff_one_le_mul₀ (exp_pos u)]
  rw [mul_comm]
  simpa [hz] using h hu
end Excursion
#print axioms Excursion.evenTaylor


namespace Excursion
open Real MeasureTheory
open scoped ENNReal

/-- Normalized moments E[(2A)^j]/j!, independent of the evaluation point.
Only entries 0 through 8 will be used. -/
noncomputable def coeff : ℕ → ℝ
  | 0 => 1
  | 1 => √(2*π)/2
  | 2 => 5/6
  | 3 => 5*√(2*π)/32
  | 4 => 221/1512
  | 5 => 113*√(2*π)/6144
  | 6 => 16565/1297296
  | 7 => 3935*√(2*π)/3096576
  | 8 => 51281261/70396470144
  | _ => 0

theorem coeffSum (x : ℝ) (hx : 0 ≤ x) :
    ∑ j ∈ Finset.range 9, (-√x)^j * coeff j = upper x := by
  rw [upper, Real.sqrt_mul (by positivity : 0 ≤ 2*π)]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, coeff, evenPart, oddPart]
  generalize hs : √x = s
  have h : x = s^2 := by rw [← hs, Real.sq_sqrt hx]
  rw [h]
  ring

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {A : Ω → ℝ}
noncomputable def term (A : Ω → ℝ) (j : ℕ) (w : Ω) : ℝ :=
  (2*A w)^j / (j.factorial : ℝ)

theorem integratedBound
    (ha : ∀ᵐ w ∂μ, 0 ≤ A w)
    (hi : ∀ j < 9, Integrable (term A j) μ)
    (hm : ∀ j < 9, (∫ w, term A j w ∂μ) = coeff j)
    (x y : ℝ) (hx : 0 ≤ x) (hy : x ≤ y) :
    (∫ w, exp (-(2*√y*A w)) ∂μ) ≤ upper x := by
  let f := fun (j : ℕ) (w : Ω) => (-√x)^j * term A j w
  have hf : ∀ j ∈ Finset.range 9, Integrable (f j) μ :=
    fun j hj => (hi j (Finset.mem_range.mp hj)).const_mul _
  calc
    _ ≤ ∫ w, ∑ j ∈ Finset.range 9, f j w ∂μ := by
      apply integral_mono_of_nonneg _ (integrable_finsetSum _ hf)
      · filter_upwards [ha] with w hw
        change exp (-(2*√y*A w)) ≤ _
        have hxy := mul_le_mul_of_nonneg_right (Real.sqrt_le_sqrt hy) hw
        refine (Real.exp_le_exp.mpr (show -(2*√y*A w) ≤ -(2*√x*A w) by linarith)).trans ?_
        refine (evenTaylor 4 (2*√x*A w) (by positivity)).trans_eq ?_
        unfold poly
        apply Finset.sum_congr rfl
        intro j _
        rw [show -(2*√x*A w) = (-√x)*(2*A w) by ring, mul_pow]
        unfold f term
        ring
      · filter_upwards with w
        exact (exp_pos _).le
    _ = upper x := by
      rw [integral_finsetSum _ hf, ← coeffSum x hx]
      apply Finset.sum_congr rfl
      intro j hj
      unfold f
      rw [integral_const_mul, hm j (Finset.mem_range.mp hj)]
end Excursion
#print axioms Excursion.integratedBound

namespace Excursion
open Real MeasureTheory
/-- Takács recurrence and moment formula, after reducing half-integer gamma
factors. At zero the integral is the mass of the probability law. -/
noncomputable def normalized (K : ℕ → ℝ) (j : ℕ) : ℝ :=
  if j = 0 then 1 else
  if j % 2 = 0 then
    4 * 2^(j/2) * K j / (∏ i ∈ Finset.range (3*(j/2)-1), ((i : ℝ)+1/2))
  else
    4 * 2^(j/2) * K j * √(2*π) / ((3*(j/2)).factorial : ℝ)

theorem eightCoefficients (K : ℕ → ℝ) (k0 : K 0 = -1/2)
    (recK : ∀ n < 8, K (n+1) = ((3*((n : ℝ)+1)-4)/4)*K n +
      ∑ i ∈ Finset.range n, K (i+1) * K (n-i)) :
    ∀ j < 9, normalized K j = coeff j := by
  have k1 : K 1 = 1/8 := by
    have h := recK 0 (by decide)
    norm_num [Finset.sum_range_succ, k0] at h
    exact h
  have k2 : K 2 = 5/64 := by
    have h := recK 1 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1] at h
    exact h
  have k3 : K 3 = 15/128 := by
    have h := recK 2 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2] at h
    exact h
  have k4 : K 4 = 1105/4096 := by
    have h := recK 3 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3] at h
    exact h
  have k5 : K 5 = 1695/2048 := by
    have h := recK 4 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3, k4] at h
    exact h
  have k6 : K 6 = 414125/131072 := by
    have h := recK 5 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3, k4, k5] at h
    exact h
  have k7 : K 7 = 59025/4096 := by
    have h := recK 6 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3, k4, k5, k6] at h
    exact h
  have k8 : K 8 = 1282031525/16777216 := by
    have h := recK 7 (by decide)
    norm_num [Finset.sum_range_succ, k0, k1, k2, k3, k4, k5, k6, k7] at h
    exact h
  intro j hj
  interval_cases j <;>
    norm_num [normalized, coeff, Finset.prod_range_succ, Nat.factorial,
      k1, k2, k3, k4, k5, k6, k7, k8] <;> ring

/-- The quartic that agrees with exp(-u) at 0 and to first order at 1 and 5/3. -/
noncomputable def P (u : ℝ) : ℝ := (u-1)^2*(3*u-5)^2/25+exp (-1)*(u^2*(3*u-5)^2/4)
  +exp (-(5/3))*(9*u*(u-1)^2*(130-69*u)/100)

noncomputable def q (u : ℝ) : ℝ := (3*exp (-1)/4-207*exp (-(5/3))/100+3/25)*u^2
  +(5*exp (-1)/2-144*exp (-(5/3))/25+4/25)*u+(117*exp (-(5/3))/50-11/25)

theorem a_bounds : 0.3678794 < exp (-1) ∧ exp (-1) < 0.36787945 := by
  rw [exp_neg]
  constructor
  · rw [lt_inv_comm₀ (by norm_num) (exp_pos 1)]
    exact exp_one_lt_d9.trans (by norm_num)
  · rw [inv_lt_comm₀ (exp_pos 1) (by norm_num)]
    exact lt_trans (by norm_num) exp_one_gt_d9

theorem b_bounds : 0.1888755 < exp (-(5/3)) ∧ exp (-(5/3)) < 0.1888757 := by
  have e : exp (5/3) = exp 1*exp (2/3) := by rw [← exp_add]; norm_num
  have h1 := exp_bound' (x := 2/3) (by norm_num) (by norm_num) (n := 10) (by norm_num)
  have h2 := sum_le_exp_of_nonneg (x := 2/3) (by norm_num) 10
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial] at h1 h2
  norm_num at h1 h2
  have l1 := exp_one_gt_d9
  have l2 := exp_one_lt_d9
  rw [exp_neg]
  constructor
  · rw [lt_inv_comm₀ (by norm_num) (exp_pos _), e]
    refine lt_of_le_of_lt (mul_le_mul l2.le h1 (exp_pos _).le (by norm_num)) (by norm_num)
  · rw [inv_lt_comm₀ (exp_pos _) (by norm_num), e]
    refine lt_of_lt_of_le ?_ (mul_le_mul l1.le h2 (by norm_num) (exp_pos _).le)
    norm_num

theorem hasDerivP (u : ℝ) : HasDerivAt (fun v => exp v*P v) (exp u*((u-1)*(3*u-5)*q u)) u := by
  have h : HasDerivAt P (2*(u-1)*(3*u-5)^2/25+(u-1)^2*(2*(3*u-5)*3)/25
      +exp (-1)*((2*u*(3*u-5)^2+u^2*(2*(3*u-5)*3))/4)
      +exp (-(5/3))*((9*(u-1)^2*(130-69*u)+9*u*(2*(u-1))*(130-69*u)-9*u*(u-1)^2*69)/100)) u := by
    have i := hasDerivAt_id u
    have h1 := ((i.sub_const 1).pow 2)
    have h2 := (((i.const_mul 3).sub_const 5).pow 2)
    have h3 := ((h1.mul h2).div_const 25)
    have h4 := ((((i.pow 2).mul h2).div_const 4).const_mul (exp (-1)))
    have h5 := (((((i.const_mul 9).mul h1).mul ((i.const_mul 69).const_sub 130)).div_const 100).const_mul
      (exp (-(5/3))))
    refine (((h3.add h4).add h5).congr_deriv ?_).congr_of_eventuallyEq ?_
    · simp only [id, Pi.pow_apply, Pi.mul_apply]
      ring
    · exact Filter.Eventually.of_forall fun x => by simp [P]
  refine ((Real.hasDerivAt_exp u).mul h).congr_deriv ?_
  unfold P q
  ring

/-- The sign pattern of the derivative replaces the Hermite remainder formula. -/
theorem quartic (u : ℝ) (hu : 0 ≤ u) : exp (-u) ≤ P u := by
  obtain ⟨a1, a2⟩ := a_bounds
  obtain ⟨b1, b2⟩ := b_bounds
  have lead : 0 < 3*exp (-1)/4-207*exp (-(5/3))/100+3/25 := by linarith
  have q0 : 0 < q 0 := by unfold q; linarith
  have q1 : q 1 < 0 := by unfold q; linarith
  have q2 : 0 < q (5/3) := by unfold q; linarith
  have G0 : exp 0*P 0 = 1 := by unfold P; norm_num
  have G1 : exp 1*P 1 = 1 := by
    have : P 1 = exp (-1) := by unfold P; ring
    rw [this, ← exp_add]; norm_num
  have G2 : exp (5/3)*P (5/3) = 1 := by
    have : P (5/3) = exp (-(5/3)) := by unfold P; ring
    rw [this, ← exp_add]; norm_num
  -- convexity of q: a chord argument
  have cvx : ∀ x y z : ℝ, x ≤ y → y ≤ z → (z-x)*q y ≤ (z-y)*q x+(y-x)*q z := by
    intro x y z h1 h2
    have : (z-y)*q x+(y-x)*q z-(z-x)*q y
        = (3*exp (-1)/4-207*exp (-(5/3))/100+3/25)*((y-x)*(z-y)*(z-x)) := by unfold q; ring
    have : 0 ≤ (3*exp (-1)/4-207*exp (-(5/3))/100+3/25)*((y-x)*(z-y)*(z-x)) :=
      mul_nonneg lead.le (mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith))
    linarith
  have cont : Continuous (fun v => exp v*P v) := by unfold P; fun_prop
  have up : ∀ x y : ℝ, x ≤ y → (∀ v ∈ Set.Ioo x y, 0 ≤ (v-1)*(3*v-5)*q v) →
      exp x*P x ≤ exp y*P y := by
    intro x y h H
    refine monotoneOn_of_deriv_nonneg (convex_Icc x y) cont.continuousOn
      (fun v _ => (hasDerivP v).differentiableAt.differentiableWithinAt) ?_
      (Set.left_mem_Icc.mpr h) (Set.right_mem_Icc.mpr h) h
    intro v hv
    rw [interior_Icc] at hv
    rw [(hasDerivP v).deriv]
    exact mul_nonneg (exp_pos v).le (H v hv)
  have down : ∀ x y : ℝ, x ≤ y → (∀ v ∈ Set.Ioo x y, (v-1)*(3*v-5)*q v ≤ 0) →
      exp y*P y ≤ exp x*P x := by
    intro x y h H
    refine antitoneOn_of_deriv_nonpos (convex_Icc x y) cont.continuousOn
      (fun v _ => (hasDerivP v).differentiableAt.differentiableWithinAt) ?_
      (Set.left_mem_Icc.mpr h) (Set.right_mem_Icc.mpr h) h
    intro v hv
    rw [interior_Icc] at hv
    rw [(hasDerivP v).deriv]
    exact mul_nonpos_of_nonneg_of_nonpos (exp_pos v).le (H v hv)
  have key : 1 ≤ exp u*P u := by
    rcases le_total u 1 with h1 | h1
    · rcases le_total 0 (q u) with hq | hq
      · rw [← G0]
        refine up 0 u hu fun v hv => ?_
        have hv1 : 0 < v := hv.1
        have hv2 : v < u := hv.2
        have hqv : 0 ≤ q v := by
          have := cvx v u 1 hv2.le h1
          by_contra! c
          rcases h1.lt_or_eq with h | h
          · nlinarith
          · rw [h] at hq; linarith
        exact mul_nonneg (by nlinarith) hqv
      · rw [← G1]
        refine down u 1 h1 fun v hv => ?_
        have hv1 : u < v := hv.1
        have hv2 : v < 1 := hv.2
        have hqv : q v ≤ 0 := by
          have := cvx u v 1 hv1.le hv2.le
          by_contra! c
          nlinarith
        exact mul_nonpos_of_nonneg_of_nonpos (by nlinarith) hqv
    · rcases le_total u (5/3) with h2 | h2
      · rcases le_total 0 (q u) with hq | hq
        · rw [← G2]
          refine down u (5/3) h2 fun v hv => ?_
          have hv1 : u < v := hv.1
          have hv2 : v < 5/3 := hv.2
          have hqv : 0 ≤ q v := by
            have := cvx 1 u v h1 hv1.le
            by_contra! c
            rcases h1.lt_or_eq with h | h
            · nlinarith
            · rw [← h] at hq; linarith
          exact mul_nonpos_of_nonpos_of_nonneg (by nlinarith) hqv
        · rw [← G1]
          refine up 1 u h1 fun v hv => ?_
          have hv1 : 1 < v := hv.1
          have hv2 : v < u := hv.2
          have hqv : q v ≤ 0 := by
            have := cvx 1 v u hv1.le hv2.le
            by_contra! c
            nlinarith
          exact mul_nonneg_of_nonpos_of_nonpos (by nlinarith) hqv
      · rw [← G2]
        refine up (5/3) u h2 fun v hv => ?_
        have hv1 : 5/3 < v := hv.1
        have hqv : 0 ≤ q v := by
          have := cvx 1 (5/3) v (by norm_num) hv1.le
          by_contra! c
          nlinarith
        exact mul_nonneg (by nlinarith) hqv
  rw [exp_neg, inv_le_iff_one_le_mul₀ (exp_pos u), mul_comm]
  exact key

theorem quartic_terms (s A : ℝ) : P (2*s*A) =
    1*((2*A)^0/(Nat.factorial 0 : ℝ))
    +(117*exp (-(5/3))/10-16/5)*s*((2*A)^1/(Nat.factorial 1 : ℝ))
    +(25*exp (-1)/4-2961*exp (-(5/3))/100+94/25)*2*s^2*((2*A)^2/(Nat.factorial 2 : ℝ))
    +(-15*exp (-1)/2+603*exp (-(5/3))/25-48/25)*6*s^3*((2*A)^3/(Nat.factorial 3 : ℝ))
    +(9*exp (-1)/4-621*exp (-(5/3))/100+9/25)*24*s^4*((2*A)^4/(Nat.factorial 4 : ℝ)) := by
  simp only [Nat.factorial]
  unfold P
  push_cast
  ring

/-- The expectation of the quartic at x = 0.9108. -/
theorem quartic_integral {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {A : Ω → ℝ}
    (ha : ∀ᵐ w ∂μ, 0 ≤ A w) (hi : ∀ j < 9, Integrable (term A j) μ)
    (hm : ∀ j < 9, (∫ w, term A j w ∂μ) = coeff j) (y : ℝ) (hy : 0.9108 ≤ y) :
    (∫ w, exp (-(2*√y*A w)) ∂μ) < 0.31503 := by
  set s := √(0.9108:ℝ) with hs
  have s2 : s^2 = 0.9108 := sq_sqrt (by norm_num)
  have s0 : 0 ≤ s := sqrt_nonneg _
  set c1 := (117*exp (-(5/3))/10-16/5)*s
  set c2 := (25*exp (-1)/4-2961*exp (-(5/3))/100+94/25)*2*s^2
  set c3 := (-15*exp (-1)/2+603*exp (-(5/3))/25-48/25)*6*s^3
  set c4 := (9*exp (-1)/4-621*exp (-(5/3))/100+9/25)*24*s^4
  have i0 := (hi 0 (by norm_num)).const_mul 1
  have i1 := (hi 1 (by norm_num)).const_mul c1
  have i2 := (hi 2 (by norm_num)).const_mul c2
  have i3 := (hi 3 (by norm_num)).const_mul c3
  have i4 := (hi 4 (by norm_num)).const_mul c4
  have step : (∫ w, exp (-(2*√y*A w)) ∂μ) ≤
      ∫ w, (1*term A 0 w+c1*term A 1 w+c2*term A 2 w+c3*term A 3 w+c4*term A 4 w) ∂μ := by
    apply integral_mono_of_nonneg
    · filter_upwards with w
      exact (exp_pos _).le
    · exact (((i0.add i1).add i2).add i3).add i4
    · filter_upwards [ha] with w hw
      have hxy : s*A w ≤ √y*A w := mul_le_mul_of_nonneg_right (sqrt_le_sqrt hy) hw
      refine (exp_le_exp.mpr (show -(2*√y*A w) ≤ -(2*s*A w) by linarith)).trans ?_
      refine (quartic _ (by positivity)).trans (le_of_eq ?_)
      exact quartic_terms s (A w)
  have val : (∫ w, (1*term A 0 w+c1*term A 1 w+c2*term A 2 w+c3*term A 3 w+c4*term A 4 w) ∂μ)
      = 1*coeff 0+c1*coeff 1+c2*coeff 2+c3*coeff 3+c4*coeff 4 := by
    have e1 := integral_add (((i0.add i1).add i2).add i3) i4
    have e2 := integral_add ((i0.add i1).add i2) i3
    have e3 := integral_add (i0.add i1) i2
    have e4 := integral_add i0 i1
    simp only [Pi.add_apply] at e1 e2 e3 e4
    rw [e1, e2, e3, e4]
    simp only [integral_const_mul]
    rw [hm 0 (by norm_num), hm 1 (by norm_num), hm 2 (by norm_num), hm 3 (by norm_num),
      hm 4 (by norm_num)]
  rw [val] at step
  refine step.trans_lt ?_
  set r := s*√(2*π) with hr
  have r2 : r^2 = 0.9108*(2*π) := by rw [hr, mul_pow, s2, sq_sqrt (by positivity)]
  have r0 : 0 ≤ r := by positivity
  have p1 := pi_gt_d20
  have p2 := pi_lt_d20
  have r1 : 2.392221807 < r := by
    refine lt_of_pow_lt_pow_left₀ 2 r0 ?_
    rw [r2]; norm_num at p1 ⊢; linarith
  have r3 : r < 2.392221808 := by
    refine lt_of_pow_lt_pow_left₀ 2 (by norm_num) ?_
    rw [r2]; norm_num at p2 ⊢; linarith
  obtain ⟨a1, a2⟩ := a_bounds
  obtain ⟨b1, b2⟩ := b_bounds
  have form : 1*coeff 0+c1*coeff 1+c2*coeff 2+c3*coeff 3+c4*coeff 4 =
      (1-16/5*(r/2)+94/25*(5*0.9108/3)-48/25*(15*0.9108*r/16)+9/25*(221*0.9108^2/63))
      +exp (-1)*(25/4*(5*0.9108/3)-15/2*(15*0.9108*r/16)+9/4*(221*0.9108^2/63))
      +exp (-(5/3))*(117/10*(r/2)-2961/100*(5*0.9108/3)+603/25*(15*0.9108*r/16)
        -621/100*(221*0.9108^2/63)) := by
    have s3 : s^3 = 0.9108*s := by rw [pow_succ, s2]
    have s4 : s^4 = 0.9108^2 := by rw [← s2]; ring
    simp only [c1, c2, c3, c4, coeff, s2, s3, s4, hr]
    ring
  rw [form]
  have k0 : 1-16/5*(r/2)+94/25*(5*0.9108/3)-48/25*(15*0.9108*r/16)+9/25*(221*0.9108^2/63)
      < 0.005833 := by linarith
  have k1 : 25/4*(5*0.9108/3)-15/2*(15*0.9108*r/16)+9/4*(221*0.9108^2/63) < 0.715135 := by
    linarith
  have k2 : 117/10*(r/2)-2961/100*(5*0.9108/3)+603/25*(15*0.9108*r/16)
      -621/100*(221*0.9108^2/63) < 0.244140 := by linarith
  have m1 := mul_le_mul_of_nonneg_left k1.le (exp_pos (-1)).le
  have m2 := mul_le_mul_of_nonneg_left k2.le (exp_pos (-(5/3))).le
  linarith

/-- Proposition "C_* > 2.028" of the Pólya paper, from the first four moments. -/
theorem four {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {A : Ω → ℝ}
    (ha : ∀ᵐ w ∂μ, 0 ≤ A w) (hi : ∀ j < 9, Integrable (term A j) μ)
    (K : ℕ → ℝ) (k0 : K 0 = -1/2)
    (recK : ∀ n < 8, K (n+1) = ((3*((n : ℝ)+1)-4)/4)*K n +
      ∑ i ∈ Finset.range n, K (i+1) * K (n-i))
    (hm : ∀ j < 9, (∫ w, term A j w ∂μ) = normalized K j)
    (x : ℝ) (hx : 0 < x)
    (root : (∫ w, exp (-(2*√x*A w)) ∂μ) = 2 * exp (x/6-2)) :
    2.028 < exp 2 / (4*x) := by
  have h : x < 0.9108 := by
    by_contra! h
    have h1 := quartic_integral ha hi
      (fun j hj => (hm j hj).trans (eightCoefficients K k0 recK j hj)) x h
    rw [root] at h1
    have h2 : exp (-1.8482) ≤ exp (x/6-2) := exp_le_exp.mpr (by linarith)
    have h3 : 0.31504 < 2*exp (-1.8482) := by
      have e : exp 1.8482 = exp 1*exp 0.8482 := by rw [← exp_add]; norm_num
      have u := exp_bound' (x := 0.8482) (by norm_num) (by norm_num) (n := 10) (by norm_num)
      simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial] at u
      have : exp 1.8482 < 2/0.31504 := by
        rw [e]
        refine lt_of_le_of_lt (mul_le_mul exp_one_lt_d9.le u (exp_pos _).le (by norm_num)) ?_
        norm_num
      rw [exp_neg, ← div_eq_mul_inv, lt_div_iff₀ (exp_pos _)]
      rw [lt_div_iff₀ (by norm_num)] at this
      linarith
    linarith
  rw [lt_div_iff₀ (by positivity)]
  rw [show (2 : ℝ) = 1+1 by norm_num, exp_add]
  nlinarith [exp_one_gt_d9]

/-- The bound 1.641 in Section 8. Here Θ(x) = exp(-x/6) E exp(-2√x A) and w = 14/5. -/
theorem eighth {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} {A : Ω → ℝ}
    (ha : ∀ᵐ w ∂μ, 0 ≤ A w) (hi : ∀ j < 9, Integrable (term A j) μ)
    (hm : ∀ j < 9, (∫ w, term A j w ∂μ) = coeff j) :
    2*exp (14/5)/(14/5)^2*(exp (-(exp 2/15/6))*∫ w, exp (-(2*√(exp 2/15)*A w)) ∂μ) < 1.641 := by
  have e2 : 7.389 < exp 2 := by
    rw [show (2 : ℝ) = 1+1 by norm_num, exp_add]; nlinarith [exp_one_gt_d9]
  have h := integratedBound ha hi hm 0.4926 (exp 2/15) (by norm_num) (by linarith)
  have hr : 1.75928 < √(2*π*0.4926) := by
    apply lt_sqrt_of_sq_lt; norm_num; linarith [pi_gt_d6]
  have hu : upper 0.4926 < 0.4244 := by unfold upper evenPart oddPart; linarith
  have h1 : exp (14/5)*exp (-(exp 2/15/6)) ≤ exp 2.7179 := by
    rw [← exp_add]; exact exp_le_exp.mpr (by linarith)
  have h2 : exp 2.7179 < 15.1486 := by
    have e : exp 2.7179 = exp 1^2*exp 0.7179 := by rw [← exp_nat_mul, ← exp_add]; norm_num
    have u := exp_bound' (x := 0.7179) (by norm_num) (by norm_num) (n := 9) (by norm_num)
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial] at u
    have a : exp 1^2 ≤ 2.7182818286^2 := pow_le_pow_left₀ (exp_pos _).le exp_one_lt_d9.le 2
    rw [e]
    refine lt_of_le_of_lt (mul_le_mul a u (exp_pos _).le (by positivity)) (by norm_num)
  have i0 : 0 ≤ ∫ w, exp (-(2*√(exp 2/15)*A w)) ∂μ :=
    integral_nonneg fun w => (exp_pos _).le
  have m := mul_le_mul (h1.trans h2.le) (h.trans hu.le) i0 (by norm_num)
  calc _ = 2/(14/5)^2*(exp (14/5)*exp (-(exp 2/15/6))*∫ w, exp (-(2*√(exp 2/15)*A w)) ∂μ) := by
        ring
    _ ≤ 2/(14/5)^2*(15.1486*0.4244) := by gcongr
    _ < _ := by norm_num

end Excursion
#print axioms Excursion.quartic
#print axioms Excursion.four
#print axioms Excursion.eighth
