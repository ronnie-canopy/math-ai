import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic

/-!
Research notes for Lotfi Hermi. Theorem 1.3(ii) of tex/polya-boxes.tex. In every dimension d ≥ 213 the cube
violates the shifted Pólya inequality at k = d+1.

The two Stirling bounds for B_d are hypotheses. Here d may be any real number.
-/
open Real Finset Set
namespace Cube

noncomputable def B₀ (d : ℝ) : ℝ := 2/(π*exp 1)*exp (log (π*d)/d)
noncomputable def F (d : ℝ) : ℝ :=
  1.42+2*log (d+1)+2*log (d+1)^2/d+4*log (d+1)^3/(3*d^2)

theorem exp_upper {x : ℝ} (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    exp x ≤ 1+x+x^2/2+x^3/6+x^4/24+x^5/120+x^6/720+x^7/4410 := by
  have := exp_bound' h0 h1 (n := 7) (by norm_num)
  simp only [sum_range_succ, sum_range_zero, Nat.factorial] at this
  norm_num at this
  nlinarith [pow_nonneg h0 7]

theorem log_low : 5.3659 < log 214 := by
  rw [lt_log_iff_exp_lt (by norm_num)]
  have e : exp 5.3659 = exp 1^5*exp 0.3659 := by rw [← exp_nat_mul, ← exp_add]; norm_num
  have a : exp 1^5 ≤ 2.7182818286^5 := pow_le_pow_left₀ (exp_pos _).le exp_one_lt_d9.le 5
  have b := exp_upper (x := 0.3659) (by norm_num) (by norm_num)
  rw [e]
  refine lt_of_le_of_lt (mul_le_mul a b (exp_pos _).le (by positivity)) (by norm_num)

theorem log_high : log 214 < 5.37 := by
  rw [log_lt_iff_lt_exp (by norm_num)]
  have e : exp 5.37 = exp 1^5*exp 0.37 := by rw [← exp_nat_mul, ← exp_add]; norm_num
  have a : 2.7182818283^5 ≤ exp 1^5 := pow_le_pow_left₀ (by norm_num) exp_one_gt_d9.le 5
  have b := quadratic_le_exp_of_nonneg (x := 0.37) (by norm_num)
  have b' := sum_le_exp_of_nonneg (x := 0.37) (by norm_num) 5
  simp only [sum_range_succ, sum_range_zero, Nat.factorial] at b'
  rw [e]
  refine lt_of_lt_of_le ?_ (mul_le_mul a b' (by positivity) (by positivity))
  norm_num

theorem pilog_low : 6.505 < log (π*213) := by
  rw [lt_log_iff_exp_lt (by positivity)]
  have e : exp 6.505 = exp 1^6*exp 0.505 := by rw [← exp_nat_mul, ← exp_add]; norm_num
  have a : exp 1^6 ≤ 2.7182818286^6 := pow_le_pow_left₀ (exp_pos _).le exp_one_lt_d9.le 6
  have b := exp_upper (x := 0.505) (by norm_num) (by norm_num)
  have c : (2.7182818286:ℝ)^6*(1+0.505+0.505^2/2+0.505^3/6+0.505^4/24+0.505^5/120+0.505^6/720
    +0.505^7/4410) < 3.141592*213 := by norm_num
  rw [e]
  have := mul_le_mul a b (exp_pos _).le (by positivity)
  linarith [pi_gt_d6]

theorem pilog_high : log (π*213) < 6.51 := by
  rw [log_lt_iff_lt_exp (by positivity)]
  have e : exp 6.51 = exp 1^6*exp 0.51 := by rw [← exp_nat_mul, ← exp_add]; norm_num
  have a : 2.7182818283^6 ≤ exp 1^6 := pow_le_pow_left₀ (by norm_num) exp_one_gt_d9.le 6
  have b' := sum_le_exp_of_nonneg (x := 0.51) (by norm_num) 5
  simp only [sum_range_succ, sum_range_zero, Nat.factorial] at b'
  have c := mul_le_mul a b' (by positivity) (by positivity)
  rw [e]
  refine lt_of_lt_of_le ?_ c
  have : (3.141593*213:ℝ) < 669.17 := by norm_num
  refine lt_trans (b := 669.17) (by linarith [pi_lt_d6]) (by norm_num)

theorem half_pi_e : 1.4515 < log (π*exp 1/2) := by
  rw [lt_log_iff_exp_lt (by positivity)]
  have e : exp 1.4515 = exp 1*exp 0.4515 := by rw [← exp_add]; norm_num
  have b := exp_upper (x := 0.4515) (by norm_num) (by norm_num)
  have c : (1+0.4515+0.4515^2/2+0.4515^3/6+0.4515^4/24+0.4515^5/120+0.4515^6/720
    +0.4515^7/4410:ℝ) < 3.141592/2 := by norm_num
  rw [e]
  nlinarith [exp_pos 1, pi_gt_d6]

/-- Both logarithms grow no faster than the square root. -/
theorem log_growth {a x c : ℝ} (ha : 0 < a) (hc : 2 ≤ c) (h : log a ≤ c) {s : ℝ} (hs : 1 ≤ s)
    (hx : x = a*s^2) : log x ≤ c*s := by
  have h0 : 0 < s := by linarith
  rw [hx, log_mul ha.ne' (by positivity), log_pow]
  have := log_le_sub_one_of_pos h0
  push_cast
  nlinarith

theorem logs {d : ℝ} (hd : 213 ≤ d) : ∃ s : ℝ, 1 ≤ s ∧ d = 213*s^2 ∧ 5.3659 ≤ log (d+1) ∧
    log (d+1) ≤ 5.37*s ∧ 6.505 ≤ log (π*d) ∧ log (π*d) ≤ 6.51*s := by
  have h0 : (0:ℝ) ≤ d/213 := by positivity
  have hs : 1 ≤ √(d/213) := by rw [one_le_sqrt, le_div_iff₀] <;> linarith
  have e : d = 213*√(d/213)^2 := by rw [sq_sqrt h0]; ring
  refine ⟨√(d/213), hs, e, ?_, ?_, ?_, ?_⟩
  · exact log_low.le.trans (log_le_log (by norm_num) (by linarith))
  · refine le_trans (log_le_log (by positivity) (y := 214*√(d/213)^2) (by nlinarith))
      (log_growth (by norm_num) (by norm_num) log_high.le hs rfl)
  · exact pilog_low.le.trans (log_le_log (by positivity) (by gcongr))
  · exact log_growth (by positivity) (by norm_num) pilog_high.le hs (by rw [mul_assoc, ← e])

theorem hasDeriv {d : ℝ} (hd : 0 < d) : HasDerivAt (fun x => exp (log (π*x)/x)*F x)
    (exp (log (π*d)/d)*(2/(d+1)+4*log (d+1)/(d*(d+1))-2*log (d+1)^2/d^2
      +4*log (d+1)^2/(d^2*(d+1))-8*log (d+1)^3/(3*d^3)+F d*(1-log (π*d))/d^2)) d := by
  have h1 : HasDerivAt (fun x => log (x+1)) (1/(d+1)) d :=
    ((hasDerivAt_id d).add_const 1).log (by positivity)
  have h2 : HasDerivAt (fun x => log (π*x)) (π*1/(π*d)) d :=
    ((hasDerivAt_id d).const_mul π).log (by positivity)
  have h3 := (h2.div (hasDerivAt_id d) hd.ne').exp
  have h4 := (((h1.const_mul 2).const_add 1.42).add
    (((h1.pow 2).const_mul 2).div (hasDerivAt_id d) hd.ne')).add
    (((h1.pow 3).const_mul 4).div (((hasDerivAt_id d).pow 2).const_mul 3) (by simp; positivity))
  have h5 := h3.mul h4
  refine (h5.congr_deriv ?_).congr_of_eventuallyEq ?_
  · simp only [F, id, Pi.pow_apply, Pi.add_apply, Pi.div_apply]
    field_simp
    ring
  · exact Filter.Eventually.of_forall fun x => by simp [F]

theorem deriv_nonneg {d : ℝ} (hd : 213 ≤ d) :
    0 ≤ 2/(d+1)+4*log (d+1)/(d*(d+1))-2*log (d+1)^2/d^2
      +4*log (d+1)^2/(d^2*(d+1))-8*log (d+1)^3/(3*d^3)+F d*(1-log (π*d))/d^2 := by
  obtain ⟨s, hs, hds, l1, l2, m1, m2⟩ := logs hd
  have hd0 : 0 < d := by linarith
  unfold F
  set L := log (d+1)
  set m := log (π*d)
  have L0 : 0 < L := by linarith
  have q1 : L^2/d ≤ 0.1354 := by
    rw [div_le_iff₀ hd0, hds]; nlinarith [pow_le_pow_left₀ L0.le l2 2]
  have q2 : L/d ≤ 0.0253 := by
    rw [div_le_iff₀ hd0]; rw [div_le_iff₀ hd0] at q1; nlinarith
  have q3 : L*m/d ≤ 0.1642 := by
    rw [div_le_iff₀ hd0]
    have := mul_le_mul l2 m2 (by linarith) (by positivity)
    nlinarith
  have F3 : 1.42+2*L+2*L^2/d+4*L^3/(3*d^2) ≤ 3*L := by
    have e1 : 2*L^2/d = 2*L*(L/d) := by ring
    have e2 : 4*L^3/(3*d^2) = 4/3*L*(L/d)^2 := by field_simp
    have : 0 ≤ L/d := by positivity
    have : (L/d)^2 ≤ 0.0253^2 := pow_le_pow_left₀ this q2 2
    rw [e1, e2]
    nlinarith
  set F' := 1.42+2*L+2*L^2/d+4*L^3/(3*d^2)
  have F0 : 0 ≤ F' := by positivity
  have key : d*(2/(d+1)+4*L/(d*(d+1))-2*L^2/d^2+4*L^2/(d^2*(d+1))-8*L^3/(3*d^3)+F'*(1-m)/d^2)
      = 2*d/(d+1)+4*L/(d+1)-2*(L^2/d)+4*L^2/(d*(d+1))-8/3*(L^2/d)*(L/d)+F'*(1-m)/d := by
    field_simp
  have t1 : 1.99 ≤ 2*d/(d+1) := by rw [le_div_iff₀ (by linarith)]; linarith
  have t2 : -(3*(L*m/d)) ≤ F'*(1-m)/d := by
    have : 3*(L*m/d) = 3*L*m/d := by ring
    rw [this, ← neg_div]
    gcongr
    nlinarith
  have t3 : L^2/d*(L/d) ≤ 0.1354*0.0253 := mul_le_mul q1 q2 (by positivity) (by norm_num)
  have t4 : 0 ≤ 4*L/(d+1) := by positivity
  have t5 : 0 ≤ 4*L^2/(d*(d+1)) := by positivity
  have := nonneg_of_mul_nonneg_right (a := d) (by rw [key]; nlinarith) hd0
  exact this

/-- The scalar lower bound exceeds 3 in every dimension at least 213. -/
theorem endpoint {d : ℝ} (hd : 213 ≤ d) : 3 < B₀ d*F d := by
  have mono : MonotoneOn (fun x => exp (log (π*x)/x)*F x) (Ici 213) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ici _) ?_ ?_ ?_
    · exact fun x hx => (hasDeriv (by linarith [mem_Ici.mp hx])).continuousAt.continuousWithinAt
    · exact fun x hx => (hasDeriv (by
        rw [interior_Ici] at hx; linarith [mem_Ioi.mp hx])).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      have hx := mem_Ioi.mp hx
      rw [(hasDeriv (by linarith)).deriv]
      exact mul_nonneg (exp_pos _).le (deriv_nonneg hx.le)
  have h := mono (mem_Ici.mpr le_rfl) (mem_Ici.mpr hd) hd
  have a : 1.031 ≤ exp (log (π*213)/213) := by
    refine le_trans ?_ (exp_le_exp.mpr
      (div_le_div_of_nonneg_right pilog_low.le (by norm_num : (0:ℝ) ≤ 213)))
    exact le_trans (by norm_num) (quadratic_le_exp_of_nonneg (x := 6.505/213) (by norm_num))
  have b : 12.426 ≤ F 213 := by
    have l := log_low.le
    unfold F
    norm_num
    have l2 := pow_le_pow_left₀ (by norm_num) l 2
    have l3 := pow_le_pow_left₀ (by norm_num) l 3
    norm_num at l l2 l3
    linarith
  have c : 0.234199 ≤ 2/(π*exp 1) := by
    rw [le_div_iff₀ (by positivity)]
    have := mul_le_mul pi_lt_d6.le exp_one_lt_d9.le (exp_pos _).le (by norm_num)
    norm_num at this ⊢
    linarith
  have ab := mul_le_mul a b (by norm_num) (exp_pos _).le
  have := mul_le_mul c (ab.trans h) (by norm_num) (by positivity)
  unfold B₀
  norm_num at this ⊢
  linarith

theorem exp_neg_upper {x : ℝ} (hx : 0 ≤ x) : exp (-x) ≤ 1-x+x^2/2 := by
  have h := quadratic_le_exp_of_nonneg hx
  rw [exp_neg, inv_le_iff_one_le_mul₀ (exp_pos x)]
  have : 0 < 1-x+x^2/2 := by nlinarith [sq_nonneg (x-1)]
  nlinarith [mul_le_mul_of_nonneg_left h this.le, sq_nonneg (x^2)]

/-- The defining equation puts b well below B. -/
theorem gain {d b B : ℝ} (hd : 213 ≤ d) (hB : 0 < B) (hB1 : B ≤ B₀ d*exp (1/(3*d^2)))
    (hb0 : 0 < b) (hb : b^(d-1)*(1-(1-b)/(d+1)^2) = B^d) : b ≤ B*exp (-(1.42/(d-1))) := by
  obtain ⟨s, hs, hds, -, -, m1, m2⟩ := logs hd
  have hd0 : 0 < d := by linarith
  set ε := (1-b)/(d+1)^2
  have hε : ε ≤ 1/(d+1)^2 := by unfold ε; gcongr; linarith
  have hsq : 1/(d+1)^2 < 1 := by rw [div_lt_one (by positivity)]; nlinarith
  have h1 : 0 < 1-ε := by linarith
  have lb : log B ≤ -1.4515+log (π*d)/d+1/(3*d^2) := by
    have := log_le_log hB hB1
    rw [B₀, log_mul (by positivity) (by positivity), log_mul (by positivity) (by positivity),
      log_exp, log_exp] at this
    have e : log (2/(π*exp 1)) = -log (π*exp 1/2) := by rw [← log_inv, inv_div]
    rw [e] at this
    linarith [half_pi_e]
  have m3 : log (π*d)/d ≤ 6.51/213 := by
    rw [div_le_div_iff₀ hd0 (by norm_num)]; nlinarith
  have r1 : 1/(3*d^2) ≤ 0.00001 := by rw [div_le_iff₀ (by positivity)]; nlinarith
  have r2 : (1-ε)⁻¹ ≤ 1.0001 := by
    rw [inv_le_comm₀ h1 (by norm_num)]
    have : 1/(d+1)^2 ≤ 0.00003 := by rw [div_le_iff₀ (by positivity)]; nlinarith
    norm_num
    linarith
  have le := one_sub_inv_le_log_of_pos h1
  have eq := congrArg log hb
  rw [log_mul (by positivity) h1.ne', log_rpow hb0, log_rpow hB] at eq
  have hd1 : 0 < d-1 := by linarith
  have main : (d-1)*(log b-log B) ≤ -1.42 := by norm_num at *; nlinarith
  have : log b ≤ log B+-(1.42/(d-1)) := by
    have : log b-log B ≤ -1.42/(d-1) := by rw [le_div_iff₀ hd1]; linarith
    rw [neg_div] at this; linarith
  calc b = exp (log b) := (exp_log hb0).symm
    _ ≤ exp (log B+-(1.42/(d-1))) := exp_le_exp.mpr this
    _ = _ := by rw [exp_add, exp_log hB]

/-- Inequality (6.1). The cube violates the shifted bound at k = d+1 for every d ≥ 213. -/
theorem cube {d b B : ℝ} (hd : 213 ≤ d) (hB0 : B₀ d ≤ B) (hB1 : B ≤ B₀ d*exp (1/(3*d^2)))
    (hb0 : 0 < b) (hb : b^(d-1)*(1-(1-b)/(d+1)^2) = B^d) :
    (3/d+b)^d < B^d*(d+1)^2 := by
  have hd0 : 0 < d := by linarith
  have hB : 0 < B := lt_of_lt_of_le (by unfold B₀; positivity) hB0
  have g := gain hd hB hB1 hb0 hb
  have hd1 : 0 < d-1 := by linarith
  have g1 : d*(B-b) ≥ B*1.42 := by
    have x0 : 0 ≤ 1.42/(d-1) := by positivity
    have g2 := g.trans (mul_le_mul_of_nonneg_left (exp_neg_upper x0) hB.le)
    set x := 1.42/(d-1) with hx
    have ex : x*(d-1) = 1.42 := by rw [hx]; field_simp
    have hx1 : d*x ≤ 2 := by nlinarith
    have : 1.42 ≤ d*(x-x^2/2) := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left this hB.le]
  have L0 : 0 ≤ log (d+1) := log_nonneg (by linarith)
  have g3 : (d+1)^(2/d) = exp (2*log (d+1)/d) := by
    rw [rpow_def_of_pos (by linarith)]; congr 1; ring
  have g4 : d*(d+1)^(2/d) ≥ d+(F d-1.42) := by
    have := sum_le_exp_of_nonneg (x := 2*log (d+1)/d) (by positivity) 4
    simp only [sum_range_succ, sum_range_zero, Nat.factorial] at this
    rw [g3]
    refine ge_iff_le.mpr (le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_left this hd0.le))
    unfold F
    push_cast
    field_simp
    ring
  have F0 : 0 ≤ F d := by unfold F; positivity
  have g5 : 3 < d*(B*(d+1)^(2/d)-b) := by
    have e := endpoint hd
    have := mul_le_mul_of_nonneg_right hB0 F0
    nlinarith [mul_le_mul_of_nonneg_left g4 hB.le]
  have g6 : 3/d+b < B*(d+1)^(2/d) := by
    have : 3/d < B*(d+1)^(2/d)-b := by rw [div_lt_iff₀ hd0]; linarith
    linarith
  have := rpow_lt_rpow (by positivity) g6 hd0
  rw [mul_rpow hB.le (by positivity), ← rpow_mul (by linarith), div_mul_cancel₀ _ hd0.ne'] at this
  exact_mod_cast this

end Cube
#print axioms Cube.endpoint
#print axioms Cube.gain
#print axioms Cube.cube
