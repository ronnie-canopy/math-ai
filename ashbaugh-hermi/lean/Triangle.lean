import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Topology.Algebra.InfiniteSum.Order
import Mathlib.Tactic

/-!
Research notes for Lotfi Hermi. Heat paper, Section 1, "Three steps on a triangle".

The estimate from the sharp Young inequality is the hypothesis `young`. The file proves the choice
of the exponent, the convexity step and the extension to all times. The rate is 4πe/27 = 1.265...
-/
open Real Set
namespace Triangle

/-- Z(rT) ≤ Z(T)^r for r ≥ 1. -/
theorem power {ι : Type*} (x : ι → ℝ) (h0 : ∀ i, 0 < x i) (hs : Summable x) {r : ℝ} (hr : 1 ≤ r) :
    ∑' i, x i^r ≤ (∑' i, x i)^r := by
  set S := ∑' i, x i
  have le (i : ι) : x i ≤ S := hs.le_tsum i fun j _ => (h0 j).le
  have each (i : ι) : x i^r ≤ x i*S^(r-1) := by
    have : x i^r = x i*x i^(r-1) := by
      rw [← rpow_one_add' (h0 i).le (by linarith)]; congr 1; ring
    rw [this]
    exact mul_le_mul_of_nonneg_left (rpow_le_rpow (h0 i).le (le i) (by linarith)) (h0 i).le
  have hs' : Summable fun i => x i*S^(r-1) := hs.mul_right _
  have S0 : 0 ≤ S := tsum_nonneg fun i => (h0 i).le
  calc ∑' i, x i^r ≤ ∑' i, x i*S^(r-1) :=
        (hs'.of_nonneg_of_le (fun i => (rpow_pos_of_pos (h0 i) r).le) each).tsum_le_tsum each hs'
    _ = S*S^(r-1) := tsum_mul_right
    _ = S^r := by rw [← rpow_one_add' S0 (by linarith)]; congr 1; ring

theorem exponent {a : ℝ} (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    a-(1+a)*log (1+a)+(2-a)*log (1-a/2) ≤ -a := by
  have hd : ∀ x ∈ Icc (0:ℝ) 1, HasDerivAt
      (fun x => 2*x-(1+x)*log (1+x)+(2-x)*log (1-x/2)) (-log ((1+x)*(1-x/2))) x := by
    intro x hx
    have x0 : 0 < 1+x := by linarith [hx.1]
    have x1 : 0 < 1-x/2 := by linarith [hx.2]
    have i := hasDerivAt_id x
    have a1 := i.const_add 1
    have a2 := (i.div_const 2).const_sub 1
    have h := ((i.const_mul 2).sub (a1.mul (a1.log x0.ne'))).add
      ((i.const_sub 2).mul (a2.log x1.ne'))
    refine (h.congr_deriv ?_).congr_of_eventuallyEq ?_
    · simp only [id]
      rw [log_mul x0.ne' x1.ne']
      have x2 : 2-x ≠ 0 := by linarith
      field_simp
      ring
    · exact Filter.Eventually.of_forall fun y => by simp
  have m : AntitoneOn (fun x => 2*x-(1+x)*log (1+x)+(2-x)*log (1-x/2)) (Icc 0 1) := by
    refine antitoneOn_of_deriv_nonpos (convex_Icc 0 1)
      (fun x hx => (hd x hx).continuousAt.continuousWithinAt)
      (fun x hx => (hd x (interior_subset hx)).differentiableAt.differentiableWithinAt) ?_
    intro x hx
    have hx := interior_subset hx
    rw [(hd x hx).deriv, neg_nonpos]
    exact log_nonneg (by nlinarith [hx.1, hx.2, mul_nonneg hx.1 (sub_nonneg.mpr hx.2)])
  have := m (left_mem_Icc.mpr zero_le_one) ⟨h0, h1⟩ h0
  norm_num at this
  linarith

/-- The heat trace bound with rate 4πe/27, for every d > 0 and every time. -/
theorem heat {ι : Type*} [Nonempty ι] (eig : ι → ℝ) {d : ℝ} (hd : 0 < d)
    (hs : ∀ t : ℝ, 0 < t → Summable fun i => exp (-t*eig i))
    (young : ∀ t a : ℝ, 0 < t → 0 < a → a < 1 →
      2/d*log ((4*π*t)^(d/2)*∑' i, exp (-t*eig i)) ≤
        a*log (27*a/(8*π*t))-(1+a)*log (1+a)+(2-a)*log (1-a/2))
    {t : ℝ} (ht : 0 < t) :
    (4*π*t)^(d/2)*∑' i, exp (-t*eig i) ≤ exp (-(4*π*exp 1/27)*d*t) := by
  have hZ (u : ℝ) (hu : 0 < u) : 0 < ∑' i, exp (-u*eig i) :=
    (hs u hu).tsum_pos (fun i => (exp_pos _).le) (Classical.arbitrary ι) (exp_pos _)
  have short (u : ℝ) (hu : 0 < u) (h : 4*π*u ≤ exp 1) :
      log ((4*π*u)^(d/2)*∑' i, exp (-u*eig i)) ≤ -(4*π*exp 1/27)*d*u := by
    have a0 : 0 < 8*π*exp 1*u/27 := by positivity
    have a1 : 8*π*exp 1*u/27 < 1 := by
      have := exp_one_lt_d9
      have e0 := exp_pos 1
      have : 8*π*exp 1*u = 2*exp 1*(4*π*u) := by ring
      nlinarith
    have y := young u _ hu a0 a1
    have e : 27*(8*π*exp 1*u/27)/(8*π*u) = exp 1 := by field_simp
    rw [e, log_exp, mul_one] at y
    have z := y.trans (exponent a0.le a1.le)
    rw [div_mul_eq_mul_div, div_le_iff₀ hd] at z
    linarith
  rcases le_total (4*π*t) (exp 1) with h | h
  · rw [← log_le_iff_le_exp (mul_pos (by positivity) (hZ t ht))]
    exact short t ht h
  · set T := exp 1/(4*π) with hT
    have T0 : 0 < T := by positivity
    have eT : 4*π*T = exp 1 := by rw [hT]; field_simp
    set r := t/T with hr
    have r1 : 1 ≤ r := by rw [hr, le_div_iff₀ T0, hT, one_mul, div_le_iff₀ (by positivity)]; linarith
    have r0 : 0 < r := by linarith
    have tr : t = T*r := by rw [hr]; field_simp
    have p : ∑' i, exp (-t*eig i) ≤ (∑' i, exp (-T*eig i))^r := by
      have := power (fun i => exp (-T*eig i)) (fun i => exp_pos _) (hs T T0) r1
      refine le_trans (le_of_eq ?_) this
      congr 1; ext i
      rw [← exp_mul, tr]; congr 1; ring
    have s := short T T0 eT.le
    rw [eT, log_mul (by positivity) (hZ T T0).ne', log_rpow (exp_pos 1), log_exp] at s
    rw [← log_le_iff_le_exp (mul_pos (by positivity) (hZ t ht)),
      log_mul (by positivity) (hZ t ht).ne', log_rpow (by positivity)]
    have p' := log_le_log (hZ t ht) p
    rw [log_rpow (hZ T T0)] at p'
    have e : log (4*π*t) = 1+log r := by
      rw [tr, ← mul_assoc, eT, log_mul (exp_pos 1).ne' r0.ne', log_exp]
    have l := log_le_sub_one_of_pos r0
    have s' := mul_le_mul_of_nonneg_left s r0.le
    rw [e]
    have q : d/2*log r ≤ d/2*(r-1) := by gcongr
    have g : -(4*π*exp 1/27)*d*t = r*(-(4*π*exp 1/27)*d*T) := by rw [tr]; ring
    rw [g]
    nlinarith

end Triangle
#print axioms Triangle.power
#print axioms Triangle.exponent
#print axioms Triangle.heat
