import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.RingTheory.RootsOfUnity.Complex
import Mathlib.FieldTheory.KummerExtension
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic

/-! Prepared for Lotfi Hermi. Finite and one-variable steps of tex/gaussian-graphs-and-forests.tex. -/
namespace Forest
open Real Finset

/-! The entropy identity at the start of Section 2. -/

/-- Entropy of an oscillator level with mean occupation a. -/
noncomputable def h (a : ℝ) := (1+a)*log (1+a)-a*log a

theorem entropy_le {a v : ℝ} (ha : 0 < a) (hv : 0 < v) :
    h a ≤ v*(2*a+1)-log (2*sinh v) := by
  set q := exp (-(2*v)) with hq
  have q0 : 0 < q := exp_pos _
  have q1 : 0 < 1-q := sub_pos.mpr (exp_lt_one_iff.mpr (by linarith))
  have e : 2*sinh v = exp v*(1-q) := by
    rw [sinh_eq, hq, mul_sub, ← exp_add]; ring_nf
  have lq : log q = -(2*v) := log_exp _
  have a1 : 0 < 1+a := by linarith
  rw [e, log_mul (exp_pos _).ne' q1.ne', log_exp, h]
  have A := log_le_sub_one_of_pos (show 0 < q*(1+a)/a by positivity)
  have B := log_le_sub_one_of_pos (show 0 < (1-q)*(1+a) by positivity)
  rw [log_div (by positivity) ha.ne', log_mul q0.ne' a1.ne', lq] at A
  rw [log_mul q1.ne' a1.ne'] at B
  have A' := mul_le_mul_of_nonneg_left A ha.le
  have c : a*(q*(1+a)/a-1) = q*(1+a)-a := by field_simp
  rw [c] at A'
  linarith

theorem entropy_eq {a : ℝ} (ha : 0 < a) : 0 < log (1+1/a)/2 ∧
    log (1+1/a)/2*(2*a+1)-log (2*sinh (log (1+1/a)/2)) = h a := by
  have a1 : 0 < 1+a := by linarith
  have p : 0 < log (1+1/a)/2 := half_pos (log_pos (by have := one_div_pos.mpr ha; linarith))
  refine ⟨p, ?_⟩
  have e1 : (1+1/a) = (1+a)/a := by field_simp; ring
  set v := log (1+1/a)/2 with hv
  have tw : 2*v = log (1+a)-log a := by rw [hv, e1, log_div a1.ne' ha.ne']; ring
  have ex : exp (-(2*v)) = a/(1+a) := by
    rw [tw, neg_sub, exp_sub, exp_log ha, exp_log a1]
  have e : 2*sinh v = exp v*(1/(1+a)) := by
    have : 1/(1+a) = 1-exp (-(2*v)) := by rw [ex]; field_simp; ring
    rw [this, sinh_eq, mul_sub, ← exp_add]; ring_nf
  rw [e, log_mul (exp_pos _).ne' (by positivity), log_exp, one_div, log_inv, h]
  linear_combination a*tw

/-- The minimum over s of sE(a)+log H(s), where log H(s) is itself the minimum of
v²/(2πes)-log(2 sinh v), is the oscillator entropy h(a). It is attained. -/
theorem E {a : ℝ} (ha : 0 < a) :
    IsLeast {y | ∃ s > 0, ∃ v > 0, y = s*(2*π*exp 1*(a+1/2)^2)+
      (v^2/(2*π*exp 1*s)-log (2*sinh v))} (h a) := by
  have c0 : 0 < 2*π*exp 1 := by positivity
  generalize 2*π*exp 1 = c at *
  constructor
  · obtain ⟨p, e⟩ := entropy_eq ha
    refine ⟨log (1+1/a)/2/(c*(a+1/2)), by positivity, _, p, ?_⟩
    rw [← e]; field_simp; ring
  · rintro y ⟨s, hs, v, hv, rfl⟩
    have k : v*(2*a+1) ≤ s*(c*(a+1/2)^2)+v^2/(c*s) := by
      have : s*(c*(a+1/2)^2)+v^2/(c*s)-v*(2*a+1) = (c*s*(a+1/2)-v)^2/(c*s) := by field_simp; ring
      have : 0 ≤ (c*s*(a+1/2)-v)^2/(c*s) := by positivity
      linarith
    linarith [entropy_le ha hv]

/-! The cycle determinant. -/

theorem cycle {m : ℕ} (hm : 0 < m) (v : ℝ) :
    ∏ j ∈ range m, (2*cosh (2*v)-2*cos (2*π*j/m)) = 4*sinh (m*v)^2 := by
  have m0 : (m:ℂ) ≠ 0 := by exact_mod_cast hm.ne'
  set ζ := Complex.exp (2*π*Complex.I/m) with hζ
  have prim : IsPrimitiveRoot ζ m := Complex.isPrimitiveRoot_exp m hm.ne'
  have key (x : ℂ) : ∏ j ∈ range m, (x-ζ^j) = x^m-1 := by
    have := congrArg (Polynomial.eval x) (X_pow_sub_C_eq_prod prim hm (one_pow m))
    simpa [Polynomial.eval_prod] using this.symm
  set X := exp (2*v) with hX
  have conj : ∏ j ∈ range m, ((X:ℂ)-star (ζ^j)) = (X:ℂ)^m-1 := by
    have := congrArg star (key X)
    simpa using this
  have term (j : ℕ) : ((2*cosh (2*v)-2*cos (2*π*j/m) : ℝ):ℂ) =
      (exp (-(2*v)) : ℝ)*(((X:ℂ)-ζ^j)*((X:ℂ)-star (ζ^j))) := by
    have z : ζ^j = Complex.exp ((2*π*j/m : ℝ)*Complex.I) := by
      rw [hζ, ← Complex.exp_nat_mul]; congr 1; push_cast; ring
    have u : ζ^j*star (ζ^j) = 1 := by
      rw [z, Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq,
        Complex.norm_exp_ofReal_mul_I]; simp
    have r : ζ^j+star (ζ^j) = ((2*cos (2*π*j/m) : ℝ):ℂ) := by
      rw [Complex.star_def, Complex.add_conj, z, Complex.exp_ofReal_mul_I_re]
    have y : ((exp (-(2*v)) : ℝ):ℂ)*(X:ℂ) = 1 := by
      rw [← Complex.ofReal_mul, hX, ← exp_add]; simp
    have c : ((2*cosh (2*v) : ℝ):ℂ) = (X:ℂ)+(exp (-(2*v)) : ℝ) := by
      rw [← Complex.ofReal_add, cosh_eq, hX]; congr 1; ring
    rw [Complex.ofReal_sub, ← r, c]
    linear_combination (-(X:ℂ)+ζ^j+star (ζ^j))*y-((exp (-(2*v)) : ℝ):ℂ)*u
  have C : ((∏ j ∈ range m, (2*cosh (2*v)-2*cos (2*π*j/m)) : ℝ):ℂ) =
      ((exp (-(2*v))^m*(X^m-1)^2 : ℝ):ℂ) := by
    rw [Complex.ofReal_prod]
    simp_rw [term]
    rw [prod_mul_distrib, prod_mul_distrib, key, conj]
    simp; ring
  rw [Complex.ofReal_injective C, hX, ← exp_nat_mul, ← exp_nat_mul, sinh_eq]
  have a1 : exp ((m:ℝ)*(2*v)) = exp (m*v)^2 := by rw [← exp_nat_mul]; congr 1; push_cast; ring
  have a2 : exp ((m:ℝ)*-(2*v)) = exp (-(m*v))^2 := by rw [← exp_nat_mul]; congr 1; push_cast; ring
  have a3 : exp (-(m*v))*exp (m*v) = 1 := by rw [← exp_add]; simp
  rw [a1, a2]
  linear_combination (exp (-(m*v))*exp (m*v)^3+exp (m*v)^2-2*exp (-(m*v))*exp (m*v))*a3

/-! The number of trees. λ runs over the nonzero Laplacian eigenvalues. -/

variable {ι : Type*} [Fintype ι]

/-- Contributions of the positive modes to B-1 and to the variance. -/
noncomputable def mean (lam : ι → ℝ) (x : ℝ) := 1+∑ i, x/(lam i+x)
noncomputable def var (lam : ι → ℝ) (x : ℝ) := ∑ i, (x/(lam i+x)-(x/(lam i+x))^2)

/-- 0 < V ≤ B-1, and V = x dB/dx. -/
theorem trees [Nonempty ι] {lam : ι → ℝ} (hl : ∀ i, 0 < lam i) {x : ℝ} (hx : 0 < x) :
    0 < var lam x ∧ var lam x ≤ mean lam x-1 ∧
    HasDerivAt (mean lam) (var lam x/x) x := by
  refine ⟨sum_pos (fun i _ => ?_) univ_nonempty, ?_, ?_⟩
  · have := hl i
    rw [show x/(lam i+x)-(x/(lam i+x))^2 = x*lam i/(lam i+x)^2 by field_simp; ring]
    positivity
  · rw [mean, add_sub_cancel_left]
    exact sum_le_sum fun i _ => sub_le_self _ (sq_nonneg _)
  · have := HasDerivAt.fun_sum (u := univ) fun (i : ι) _ =>
      ((hasDerivAt_id x).div ((hasDerivAt_id x).const_add (lam i)) (add_pos (hl i) hx).ne')
    refine (this.const_add 1).congr_deriv ?_
    rw [var, sum_div]
    refine sum_congr rfl fun i _ => ?_
    have := hl i
    simp only [id]; field_simp

/-- Dividing the root weight by four moves the mean by a multiple of the variance. -/
theorem quarter {lam : ι → ℝ} (hl : ∀ i, 0 < lam i) {x : ℝ} (hx : 0 < x) :
    3*var lam x/4 ≤ mean lam x-mean lam (x/4) ∧ mean lam x-mean lam (x/4) ≤ 3*var lam x := by
  have e (i : ι) : x/(lam i+x)-x/4/(lam i+x/4) =
      3*(lam i+x)/(4*lam i+x)*(x/(lam i+x)-(x/(lam i+x))^2) := by
    have := hl i; field_simp; ring
  have p (i : ι) : 0 ≤ x/(lam i+x)-(x/(lam i+x))^2 := by
    have := hl i
    rw [show x/(lam i+x)-(x/(lam i+x))^2 = x*lam i/(lam i+x)^2 by field_simp; ring]
    positivity
  have s : mean lam x-mean lam (x/4) = ∑ i, (x/(lam i+x)-x/4/(lam i+x/4)) := by
    rw [sum_sub_distrib]; unfold mean; ring
  rw [s, var, mul_div_right_comm, mul_sum, mul_sum]
  constructor <;> refine sum_le_sum fun i _ => ?_ <;> rw [e i] <;>
    refine mul_le_mul_of_nonneg_right ?_ (p i) <;> have := hl i
  · rw [div_le_div_iff₀ (by norm_num) (by positivity)]; linarith
  · rw [div_le_iff₀ (by positivity)]; linarith

/-- Two vertices, unit edge, as in the comparison of variance and gap. -/
theorem two (x : ℝ) (hx : 0 < x) :
    var (fun _ : Unit => (2:ℝ)) x = 2*x/(2+x)^2 := by
  simp only [var, univ_unique, sum_singleton]; field_simp; ring

/-! The crossover between a change of width and a moving center. -/

noncomputable def width (u : ℝ) := (1-2*u/sinh (2*u))/2
noncomputable def move (u : ℝ) := π^2/(u^2+π^2)

theorem ratio_anti {x y : ℝ} (hx : 0 < x) (h : x < y) : y/sinh y < x/sinh x := by
  have sx := Real.sinh_pos_iff.mpr hx
  have hy := hx.trans h
  have sy := Real.sinh_pos_iff.mpr hy
  have der (z : ℝ) (hz : 0 < z) : HasDerivAt (fun z => sinh z/z) ((cosh z*z-sinh z*1)/z^2) z :=
    (Real.hasDerivAt_sinh z).div (hasDerivAt_id z) hz.ne'
  have pos (z : ℝ) (hz : 0 < z) : 0 < z*cosh z-sinh z := by
    have m : StrictMonoOn (fun z => z*cosh z-sinh z) (Set.Ici 0) := by
      have d (z : ℝ) : HasDerivAt (fun z => z*cosh z-sinh z) (z*sinh z) z :=
        (((hasDerivAt_id z).mul (Real.hasDerivAt_cosh z)).sub (Real.hasDerivAt_sinh z)).congr_deriv
          (by simp only [id]; ring)
      refine strictMonoOn_of_deriv_pos (convex_Ici 0)
        (fun z _ => (d z).continuousAt.continuousWithinAt) fun z hz => ?_
      rw [interior_Ici] at hz
      rw [(d z).deriv]; exact mul_pos hz (Real.sinh_pos_iff.mpr hz)
    have := m Set.self_mem_Ici hz.le hz
    simpa using this
  have m : StrictMonoOn (fun z => sinh z/z) (Set.Ioi 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ioi 0)
      (fun z hz => (der z hz).continuousAt.continuousWithinAt) fun z hz => ?_
    rw [interior_Ioi] at hz
    rw [(der z hz).deriv]
    have hz : 0 < z := hz
    exact div_pos (by have := pos z hz; linarith) (by positivity)
  have := m hx hy h
  simp only at this
  rw [div_lt_div_iff₀ hx hy] at this
  rw [div_lt_div_iff₀ sy sx]; linarith

/-- The two second-order costs cross exactly once, between π and 3.3. -/
theorem crossover : ∃ u, π < u ∧ u < 3.3 ∧ width u = move u ∧
    ∀ v > 0, (v < u → width v < move v) ∧ (u < v → move v < width v) := by
  have W {x y : ℝ} (hx : 0 < x) (h : x < y) : width x < width y := by
    have := ratio_anti (x := 2*x) (y := 2*y) (by linarith) (by linarith)
    unfold width; linarith
  have M {x y : ℝ} (hx : 0 < x) (h : x < y) : move y < move x := by
    unfold move; gcongr
  have c : ContinuousOn (fun u => width u-move u) (Set.Icc π 3.3) := by
    unfold width move
    intro u hu
    have hu : 0 < u := pi_pos.trans_le hu.1
    have := Real.sinh_pos_iff.mpr (show 0 < 2*u by linarith)
    refine ContinuousAt.continuousWithinAt ?_
    have c1 : ContinuousAt (fun u : ℝ => sinh (2*u)) u := by fun_prop
    refine ContinuousAt.sub (ContinuousAt.div_const (continuousAt_const.sub
      (ContinuousAt.div (by fun_prop) c1 this.ne')) 2)
      (ContinuousAt.div continuousAt_const (by fun_prop) (by positivity))
  have lo : width π-move π < 0 := by
    have : 0 < 2*π/sinh (2*π) := div_pos (by positivity) (Real.sinh_pos_iff.mpr (by positivity))
    have : move π = 1/2 := by unfold move; field_simp; norm_num
    rw [this]; unfold width; linarith
  have hi : 0 < width 3.3-move 3.3 := by
    have E : (387:ℝ) ≤ exp 6.6 := by
      calc (387:ℝ) ≤ 2.7^6 := by norm_num
        _ ≤ exp 1^6 := by gcongr; linarith [exp_one_gt_d9]
        _ = exp 6 := by rw [← exp_nat_mul]; norm_num
        _ ≤ exp 6.6 := exp_le_exp.mpr (by norm_num)
    have S : (190:ℝ) ≤ sinh (2*3.3) := by
      rw [sinh_eq, show (2*3.3:ℝ) = 6.6 by norm_num]
      have : exp (-6.6:ℝ) ≤ 1 := exp_le_one_iff.mpr (by norm_num)
      linarith
    have q : 2*3.3/sinh (2*3.3) ≤ (0.04:ℝ) := by
      rw [div_le_iff₀ (by linarith)]; linarith
    have m : move 3.3 < 0.476 := by
      unfold move
      rw [div_lt_iff₀ (by positivity)]
      have := pi_lt_d4
      nlinarith [pi_pos]
    unfold width; linarith
  have b : π ≤ 3.3 := by have := pi_lt_d2; linarith
  obtain ⟨u, ⟨h1, h2⟩, h0⟩ := intermediate_value_Icc b c ⟨lo.le, hi.le⟩
  simp only at h0
  have n1 : π < u := lt_of_le_of_ne h1 fun h => by rw [← h] at h0; exact lo.ne h0
  have n2 : u < 3.3 := lt_of_le_of_ne h2 fun h => by rw [h] at h0; exact hi.ne' h0
  refine ⟨u, n1, n2, by linarith, fun v hv => ⟨fun h => ?_, fun h => ?_⟩⟩
  · linarith [W hv h, M hv h]
  · linarith [W (pi_pos.trans n1) h, M (pi_pos.trans n1) h]

/-- The limiting variance is at least half of β-1. -/
theorem limit_variance {u : ℝ} (hu : 0 < u) (β : ℝ) : (β-1)/2 ≤ (β-u^2/sinh u^2)/2 := by
  have : u ≤ sinh u := Real.self_le_sinh_iff.mpr hu.le
  have : u^2/sinh u^2 ≤ 1 := (div_le_one (by have := hu.trans_le this; positivity)).mpr (by gcongr)
  linarith

end Forest
#print axioms Forest.E
#print axioms Forest.cycle
#print axioms Forest.trees
#print axioms Forest.quarter
#print axioms Forest.crossover
