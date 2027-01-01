import Mathlib

/-!
# A measure whose Christoffel functions oscillate

Formal proof of the theorem of `tex/christoffel_1_oscillation.tex`, on compact subsets of `(-1,1)`.
`lam μ n x` is the infimum of `∫ P² dμ` over real polynomials `P` of degree less than `n` with `P(x) = 1`.
`christoffel_oscillation`: for every `ε > 0` there is a finite absolutely continuous measure with support `[-2,2]`,
equal to the arcsine law on `(-1,1)`, such that for every `x` in `(-1,1)` the upper limit of `n λₙ(x)` is
`√((4-x²)/(1-x²))`, the lower limit lies in `[1, 1+ε]`, and the cluster set is the entire closed interval between them.
The same high and low indices work uniformly on compact subsets. `christoffel_diverges`: `n λₙ(x)` has no limit at any point of `(-1,1)`.
The construction is the one of the paper with other explicit constants (`mm`, `ss`, `uu`, `qq`, `NN`, `ee`, `dd`).
-/

namespace Boussinesq.Christoffel

/-! ## The arcsine law of `[-1,1]`, its kernel, and the extremal property -/

section ArcsineKernel
open Polynomial Polynomial.Chebyshev MeasureTheory Real Finset

/-- arcsine probability on [-1,1] -/
noncomputable def om : Measure ℝ := ENNReal.ofReal π⁻¹ • measureT

lemma integral_om (f : ℝ → ℝ) : ∫ t, f t ∂om = π⁻¹ * ∫ t, f t ∂measureT := by
  rw [om, integral_smul_measure, ENNReal.toReal_ofReal (by positivity), smul_eq_mul]

lemma integrable_om {f : ℝ → ℝ} (hf : Continuous f) : Integrable f om :=
  (integrable_measureT hf.continuousOn).smul_measure ENNReal.ofReal_ne_top

/-- weights of the orthogonal system -/
def wt (i : ℕ) : ℝ := if i = 0 then 1 else 2

lemma wt_pos (i : ℕ) : 0 < wt i := by unfold wt; split <;> norm_num
lemma wt_le (i : ℕ) : wt i ≤ 2 := by unfold wt; split <;> norm_num

lemma orth (i j : ℕ) :
    ∫ t, (T ℝ i).eval t * (T ℝ j).eval t ∂om = if i = j then (wt i)⁻¹ else 0 := by
  rw [integral_om]
  split_ifs with h
  · subst h
    rcases eq_or_ne i 0 with rfl | hi
    · have := integral_eval_T_real_mul_self_measureT_zero
      simp only [Nat.cast_zero] at *
      rw [this]; simp [wt]
    · rw [integral_T_real_mul_self_measureT_of_ne_zero hi]; simp [wt, hi]; field_simp
  · rw [integral_eval_T_real_mul_eval_T_real_measureT_of_ne h, mul_zero]

lemma expand (n : ℕ) : ∀ P : ℝ[X], P.degree < n →
    ∃ c : ℕ → ℝ, P = ∑ i ∈ range n, C (c i) * T ℝ i := by
  induction n with
  | zero => intro P hP; exact ⟨0, by simpa [Polynomial.degree_eq_bot] using hP⟩
  | succ n ih =>
    intro P hP
    have hl : (T ℝ n).coeff n ≠ 0 := by
      have h1 : (T ℝ n).natDegree = n := by simp [natDegree_T]
      have h2 : (T ℝ n).leadingCoeff ≠ 0 := by
        rw [leadingCoeff_T]; positivity
      rwa [leadingCoeff, h1] at h2
    set a := P.coeff n / (T ℝ n).coeff n
    have hd : (P - C a * T ℝ n).degree < n := by
      rw [degree_lt_iff_coeff_zero]
      intro k hk
      rcases hk.eq_or_lt with rfl | hk
      · simp [a, hl]
      · have h1 : P.coeff k = 0 := by
          apply coeff_eq_zero_of_degree_lt (hP.trans_le _)
          exact_mod_cast hk
        have h2 : (T ℝ n).coeff k = 0 := by
          apply coeff_eq_zero_of_natDegree_lt; simpa [natDegree_T] using hk
        simp [h1, h2]
    obtain ⟨c, hc⟩ := ih _ hd
    refine ⟨Function.update c n a, ?_⟩
    rw [sum_range_succ, Function.update_self]
    rw [sum_congr rfl (g := fun i => C (c i) * T ℝ i)
      (fun i hi => by rw [Function.update_of_ne (by simp at hi; omega)]), ← hc]
    ring

lemma integral_sq (n : ℕ) (c : ℕ → ℝ) :
    ∫ t, ((∑ i ∈ range n, C (c i) * T ℝ i).eval t) ^ 2 ∂om = ∑ i ∈ range n, c i ^ 2 * (wt i)⁻¹ := by
  have h : ∀ t, ((∑ i ∈ range n, C (c i) * T ℝ i).eval t) ^ 2 =
      ∑ i ∈ range n, ∑ j ∈ range n, c i * c j * ((T ℝ i).eval t * (T ℝ j).eval t) := by
    intro t
    rw [eval_finsetSum, sq, sum_mul_sum]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    simp; ring
  simp_rw [h]
  rw [integral_finsetSum _ fun i _ => integrable_om (by fun_prop)]
  refine sum_congr rfl fun i hi => ?_
  rw [integral_finsetSum _ fun j _ => integrable_om (by fun_prop)]
  simp_rw [integral_const_mul, orth]
  simp only [mul_ite, mul_zero, sum_ite_eq, hi, if_true]; ring

/-- diagonal kernel -/
noncomputable def Kd (n : ℕ) (x : ℝ) : ℝ := ∑ i ∈ range n, wt i * (T ℝ i).eval x ^ 2
/-- kernel as a polynomial -/
noncomputable def Kp (n : ℕ) (x : ℝ) : ℝ[X] := ∑ i ∈ range n, C (wt i * (T ℝ i).eval x) * T ℝ i

lemma Kp_eval_self (n : ℕ) (x : ℝ) : (Kp n x).eval x = Kd n x := by
  simp only [Kp, Kd, eval_finsetSum, eval_mul, eval_C]
  exact sum_congr rfl fun i _ => by ring

lemma Kp_sq (n : ℕ) (x : ℝ) : ∫ t, ((Kp n x).eval t) ^ 2 ∂om = Kd n x := by
  rw [Kp, integral_sq, Kd]
  exact sum_congr rfl fun i _ => by have := (wt_pos i).ne'; field_simp

lemma Kd_one_le {n : ℕ} (hn : 1 ≤ n) (x : ℝ) : 1 ≤ Kd n x := by
  have h := single_le_sum (f := fun i => wt i * (T ℝ i).eval x ^ 2) (s := range n)
    (fun i _ => mul_nonneg (wt_pos i).le (sq_nonneg _)) (mem_range.2 hn)
  refine le_trans ?_ h
  simp [wt]

lemma extremal {n : ℕ} {P : ℝ[X]} (hP : P.degree < n) (x : ℝ) :
    P.eval x ^ 2 ≤ Kd n x * ∫ t, (P.eval t) ^ 2 ∂om := by
  obtain ⟨c, rfl⟩ := expand n P hP
  rw [integral_sq, Kd, eval_finsetSum]
  refine sum_sq_le_sum_mul_sum_of_sq_le_mul _ (fun i _ => mul_nonneg (wt_pos i).le (sq_nonneg _))
    (fun i _ => mul_nonneg (sq_nonneg _) (inv_pos.2 (wt_pos i)).le) fun i _ => ?_
  have := (wt_pos i).ne'
  refine le_of_eq ?_
  simp; field_simp

lemma Kd_bound {n : ℕ} (hn : 1 ≤ n) {x : ℝ} (hx : |x| < 1) :
    |Kd n x - n| ≤ 1 / √(1 - x ^ 2) := by
  have hx' := abs_lt.1 hx
  set θ := arccos x
  have hc : cos θ = x := cos_arccos hx'.1.le hx'.2.le
  have hs : sin θ = √(1 - x ^ 2) := sin_arccos x
  have hpos : 0 < √(1 - x ^ 2) := sqrt_pos.2 (by nlinarith [hx'.1, hx'.2])
  have key : ∀ n : ℕ, 1 ≤ n → (Kd n x - n) * (2 * sin θ) = sin ((2 * n - 1) * θ) - sin θ := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => simp [Kd, wt]; norm_num
    | succ n hn ih =>
      have h1 : Kd (n + 1) x = Kd n x + 2 * cos (n * θ) ^ 2 := by
        rw [Kd, sum_range_succ, ← Kd, ← hc]
        have := T_real_cos (θ := θ) (n := n)
        push_cast at this
        rw [this]; simp [wt, show n ≠ 0 by omega]
      rw [h1]; push_cast
      have h2 : (2 * ((n : ℝ) + 1) - 1) * θ = 2 * (n * θ) + θ := by ring
      have h3 : (2 * (n : ℝ) - 1) * θ = 2 * (n * θ) - θ := by ring
      rw [h3, sin_sub] at ih
      rw [h2, sin_add]
      have h4 := cos_sq (n * θ)
      rw [h4]; linear_combination ih
  have h := key n hn
  rw [hs] at h
  rw [le_div_iff₀ hpos]
  have h5 : |(Kd n x - n) * (2 * √(1 - x ^ 2))| ≤ 2 := by
    rw [h, abs_le, ← hs]
    constructor <;> linarith [sin_le_one ((2 * (n:ℝ) - 1) * θ), neg_one_le_sin ((2 * (n:ℝ) - 1) * θ),
      sin_le_one θ, neg_one_le_sin θ]
  rw [abs_mul, abs_of_pos (by positivity : 0 < 2 * √(1 - x ^ 2))] at h5
  linarith

end ArcsineKernel

/-! ## Growth and Lipschitz bounds for Chebyshev polynomials, and the factor with a zero at an outer centre -/

section Factors
open Polynomial Polynomial.Chebyshev MeasureTheory Real Finset

lemma T_growth (n : ℕ) {t : ℝ} (ht : |t| ≤ 2) : |(T ℝ n).eval t| ≤ 5 ^ n := by
  induction n using Nat.twoStepInduction with
  | zero => simp
  | one => simp; linarith
  | more n h0 h1 =>
    have h := T_add_two ℝ n
    push_cast at *
    rw [h]
    simp only [eval_sub, eval_mul, eval_ofNat, eval_X]
    calc |2 * t * (T ℝ (n + 1)).eval t - (T ℝ n).eval t|
        ≤ |2 * t * (T ℝ (n + 1)).eval t| + |(T ℝ n).eval t| := abs_sub _ _
      _ ≤ 4 * 5 ^ (n + 1) + 5 ^ n := by
          rw [abs_mul, abs_mul, abs_two]
          gcongr
          linarith
      _ ≤ 5 ^ (n + 2) := by ring_nf; nlinarith [pow_pos (show (0:ℝ) < 5 by norm_num) n]

lemma U_bound (n : ℕ) {t : ℝ} (ht : |t| ≤ 1) : |(U ℝ n).eval t| ≤ n + 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := U_eq_X_mul_U_add_T ℝ n
    push_cast at *
    rw [h]
    simp only [eval_add, eval_mul, eval_X]
    have h1 := abs_eval_T_real_le_one (n + 1) ht
    have h2 : |t * (U ℝ n).eval t| ≤ 1 * (n + 1) := by rw [abs_mul]; gcongr
    have h3 := abs_add_le (t * (U ℝ n).eval t) ((T ℝ (n + 1)).eval t)
    linarith

lemma T_lip (n : ℕ) {u v : ℝ} (hu : |u| ≤ 1) (hv : |v| ≤ 1) :
    |(T ℝ n).eval u - (T ℝ n).eval v| ≤ n ^ 2 * |u - v| := by
  have h := (convex_Icc (-1:ℝ) 1).norm_image_sub_le_of_norm_deriv_le (f := fun t => (T ℝ n).eval t)
    (C := (n:ℝ) ^ 2) (fun t _ => (T ℝ n).differentiableAt) (fun t ht => ?_)
    (abs_le.1 hv) (abs_le.1 hu)
  · simpa using h
  · rw [Polynomial.deriv, T_derivative_eq_U]
    rcases n with _ | n
    · simp
    · have h1 := U_bound n (abs_le.2 ht)
      push_cast
      simp only [add_sub_cancel_right, eval_mul, eval_add, eval_one, eval_natCast, norm_mul,
        Real.norm_eq_abs]
      rw [abs_of_nonneg (by positivity : (0:ℝ) ≤ n + 1), sq]
      gcongr

/-- factor of a centre y, with zero at y and value one at x -/
noncomputable def Dp (s : ℕ) (x y : ℝ) : ℝ[X] :=
  (1 - C ((y - x) ^ 2)⁻¹ * (X - C x) ^ 2) * (1 - C (1 / 16) * (X - C x) ^ 2) ^ s

lemma Dp_eval (s : ℕ) (x y t : ℝ) : (Dp s x y).eval t =
    (1 - ((y - x) ^ 2)⁻¹ * (t - x) ^ 2) * (1 - 1 / 16 * (t - x) ^ 2) ^ s := by
  simp [Dp]

lemma Dp_self (s : ℕ) (x y : ℝ) : (Dp s x y).eval x = 1 := by simp [Dp_eval]

lemma Dp_natDegree (s : ℕ) (x y : ℝ) : (Dp s x y).natDegree ≤ 2 * (1 + s) := by
  have h1 : ∀ a : ℝ, (1 - C a * (X - C x) ^ 2 : ℝ[X]).natDegree ≤ 2 := by
    intro a; compute_degree
  calc _ ≤ 2 + s * 2 := natDegree_mul_le_of_le (h1 _) (natDegree_pow_le_of_le s (h1 _))
    _ = _ := by ring

variable {m : ℕ} {x y t : ℝ}

lemma g_mem (hx : |x| < 1) (ht : |t| ≤ 2) : 0 ≤ 1 - 1 / 16 * (t - x) ^ 2 ∧ 1 - 1 / 16 * (t - x) ^ 2 ≤ 1 := by
  have h1 := abs_lt.1 hx; have h2 := abs_le.1 ht
  constructor <;> nlinarith [sq_nonneg (t - x)]

lemma dist_sq (hm : 1 ≤ m) (hx : |x| < 1) (hy : 1 + 1 / (2 * m : ℝ) ≤ |y|) :
    1 / (4 * m ^ 2 : ℝ) ≤ (y - x) ^ 2 := by
  have hm' : (0:ℝ) < m := by exact_mod_cast hm
  have h1 : 1 / (2 * m : ℝ) ≤ |y - x| := by
    have := abs_sub_abs_le_abs_sub y x; linarith
  calc 1 / (4 * m ^ 2 : ℝ) = (1 / (2 * m)) ^ 2 := by field_simp; norm_num
    _ ≤ |y - x| ^ 2 := by gcongr
    _ = _ := sq_abs _

lemma Dp_base (hm : 1 ≤ m) (hx : |x| < 1) (hy : 1 + 1 / (2 * m : ℝ) ≤ |y|) (ht : |t| ≤ 1) :
    |(Dp (512 * m ^ 4) x y).eval t| ≤ 1 := by
  have hm' : (1:ℝ) ≤ m := by exact_mod_cast hm
  have hd := dist_sq hm hx hy
  have hdp : 0 < (y - x) ^ 2 := lt_of_lt_of_le (by positivity) hd
  obtain ⟨g0, g1⟩ := g_mem hx (ht.trans one_le_two)
  have h1 := abs_lt.1 hx; have h2 := abs_le.1 ht
  rw [Dp_eval, abs_mul, abs_pow, abs_of_nonneg g0]
  have hB0 : 0 ≤ ((y - x) ^ 2)⁻¹ * (t - x) ^ 2 := by positivity
  by_cases hc : (t - x) ^ 2 ≤ 2 * (y - x) ^ 2
  · have h3 : ((y - x) ^ 2)⁻¹ * (t - x) ^ 2 ≤ 2 := by
      rw [inv_mul_le_iff₀ hdp]; linarith
    have h4 : |1 - ((y - x) ^ 2)⁻¹ * (t - x) ^ 2| ≤ 1 := abs_le.2 ⟨by linarith, by linarith⟩
    exact mul_le_one₀ h4 (by positivity) (pow_le_one₀ g0 g1)
  · push Not at hc
    have h3 : ((y - x) ^ 2)⁻¹ ≤ 4 * m ^ 2 := by
      rw [inv_le_comm₀ hdp (by positivity)]; simpa using hd
    have h5 : ((y - x) ^ 2)⁻¹ * (t - x) ^ 2 ≤ 4 * m ^ 2 * 4 := by
      gcongr; nlinarith
    have h6 : |1 - ((y - x) ^ 2)⁻¹ * (t - x) ^ 2| ≤ 16 * (m:ℝ) ^ 2 := by
      rw [abs_le]; constructor <;> nlinarith
    have h7 : 1 - 1 / 16 * (t - x) ^ 2 ≤ exp (-(1 / (32 * m ^ 2))) := by
      have h8 : 1 / (32 * m ^ 2 : ℝ) ≤ 1 / 16 * (t - x) ^ 2 := by
        have : 1 / (32 * m ^ 2 : ℝ) = 1 / 16 * (2 * (1 / (4 * m ^ 2))) := by field_simp; norm_num
        rw [this]; gcongr; linarith
      have := add_one_le_exp (-(1 / (32 * m ^ 2 : ℝ))); linarith
    have h9 : (1 - 1 / 16 * (t - x) ^ 2) ^ (512 * m ^ 4) ≤ exp (-(16 * m ^ 2)) := by
      calc _ ≤ exp (-(1 / (32 * m ^ 2))) ^ (512 * m ^ 4) := by gcongr
        _ = _ := by rw [← exp_nat_mul]; congr 1; push_cast; field_simp; norm_num
    calc _ ≤ (16 * m ^ 2 : ℝ) * exp (-(16 * m ^ 2)) := by gcongr
      _ ≤ exp (16 * m ^ 2) * exp (-(16 * m ^ 2)) := by
          gcongr; linarith [add_one_le_exp (16 * m ^ 2 : ℝ)]
      _ = 1 := by rw [← exp_add]; simp

lemma Dp_big (hm : 1 ≤ m) (hx : |x| < 1) (hy : 1 + 1 / (2 * m : ℝ) ≤ |y|) (ht : |t| ≤ 2) :
    |(Dp (512 * m ^ 4) x y).eval t| ≤ 40 * m ^ 2 := by
  have hm' : (1:ℝ) ≤ m := by exact_mod_cast hm
  have hd := dist_sq hm hx hy
  have hdp : 0 < (y - x) ^ 2 := lt_of_lt_of_le (by positivity) hd
  obtain ⟨g0, g1⟩ := g_mem hx ht
  have h1 := abs_lt.1 hx; have h2 := abs_le.1 ht
  rw [Dp_eval, abs_mul, abs_pow, abs_of_nonneg g0]
  have h3 : ((y - x) ^ 2)⁻¹ ≤ 4 * m ^ 2 := by
    rw [inv_le_comm₀ hdp (by positivity)]; simpa using hd
  have h5 : ((y - x) ^ 2)⁻¹ * (t - x) ^ 2 ≤ 4 * m ^ 2 * 9 := by gcongr; nlinarith
  have h0 : 0 ≤ ((y - x) ^ 2)⁻¹ * (t - x) ^ 2 := by positivity
  have h6 : |1 - ((y - x) ^ 2)⁻¹ * (t - x) ^ 2| ≤ 40 * (m:ℝ) ^ 2 := by
    rw [abs_le]; constructor <;> nlinarith
  calc _ ≤ (40 * m ^ 2 : ℝ) * 1 := mul_le_mul h6 (pow_le_one₀ g0 g1) (by positivity) (by positivity)
    _ = _ := mul_one _

lemma Dp_near (hm : 1 ≤ m) (hx : |x| < 1) (hy : 1 + 1 / (2 * m : ℝ) ≤ |y|) (hy2 : |y| ≤ 2)
    (ht : |t| ≤ 2) {d : ℝ} (hd' : |t - y| ≤ d) :
    |(Dp (512 * m ^ 4) x y).eval t| ≤ 40 * m ^ 2 * d := by
  have hm' : (1:ℝ) ≤ m := by exact_mod_cast hm
  have hd := dist_sq hm hx hy
  have hdp : 0 < (y - x) ^ 2 := lt_of_lt_of_le (by positivity) hd
  obtain ⟨g0, g1⟩ := g_mem hx ht
  have h1 := abs_lt.1 hx; have h2 := abs_le.1 ht; have h2' := abs_le.1 hy2
  rw [Dp_eval, abs_mul, abs_pow, abs_of_nonneg g0]
  have h3 : ((y - x) ^ 2)⁻¹ ≤ 4 * m ^ 2 := by
    rw [inv_le_comm₀ hdp (by positivity)]; simpa using hd
  have h4 : 1 - ((y - x) ^ 2)⁻¹ * (t - x) ^ 2 = ((y - x) ^ 2)⁻¹ * ((y - t) * (y + t - 2 * x)) := by
    have hne : (y - x) ^ 2 ≠ 0 := hdp.ne'
    rw [eq_inv_mul_iff_mul_eq₀ hne, mul_sub, ← mul_assoc, mul_inv_cancel₀ hne]; ring
  have h6 : |1 - ((y - x) ^ 2)⁻¹ * (t - x) ^ 2| ≤ 40 * m ^ 2 * d := by
    rw [h4, abs_mul, abs_mul, abs_of_pos (inv_pos.2 hdp), abs_sub_comm y t]
    have h7 : |y + t - 2 * x| ≤ 6 := abs_le.2 ⟨by linarith, by linarith⟩
    have hd0 : 0 ≤ d := (abs_nonneg _).trans hd'
    calc _ ≤ 4 * (m:ℝ) ^ 2 * (d * 6) := by gcongr
      _ ≤ _ := by nlinarith [mul_nonneg (sq_nonneg (m:ℝ)) hd0]
  calc _ ≤ (40 * m ^ 2 * d : ℝ) * 1 :=
        mul_le_mul h6 (pow_le_one₀ g0 g1) (by positivity) ((abs_nonneg _).trans h6)
    _ = _ := mul_one _

end Factors

/-! ## The explicit constants and the measure -/

section TheMeasure
open Polynomial Polynomial.Chebyshev MeasureTheory Real Finset
open scoped ENNReal

/-! explicit constants: `e` is the stage parameter -/
def mm (e : ℕ) : ℕ := 2 * e ^ 9
def ss (e : ℕ) : ℕ := 512 * mm e ^ 4
def uu (e : ℕ) : ℕ := 4 * mm e * (1 + ss e)
def qq (K e : ℕ) : ℕ := K * 2 ^ e * uu e
def NN (K e : ℕ) : ℕ := e ^ 3 * qq K e
def ee (K : ℕ) : ℕ → ℕ
  | 0 => 32
  | j + 1 => 10 * NN K (ee K j)
noncomputable def dd (K e : ℕ) : ℝ := (1 / 2) ^ (8 * qq K e)

variable {K : ℕ}

lemma mm_pos {e : ℕ} (he : 1 ≤ e) : 1 ≤ mm e := by unfold mm; have : 1 ≤ e ^ 9 := Nat.one_le_pow _ _ he; omega
lemma uu_pos {e : ℕ} (he : 1 ≤ e) : 1 ≤ uu e := by
  have := mm_pos he; unfold uu; nlinarith [Nat.zero_le (ss e)]
lemma qq_pos (hK : 1 ≤ K) {e : ℕ} (he : 1 ≤ e) : 1 ≤ qq K e :=
  Nat.mul_pos (Nat.mul_pos hK (by positivity)) (uu_pos he)
lemma mm_le_qq (hK : 1 ≤ K) {e : ℕ} : 4 * mm e ≤ qq K e := by
  have h1 : 4 * mm e ≤ uu e := by unfold uu; nlinarith [Nat.zero_le (ss e)]
  have h2 : 1 ≤ K * 2 ^ e := Nat.mul_pos hK (by positivity)
  unfold qq; nlinarith
lemma NN_ge (hK : 1 ≤ K) {e : ℕ} (he : 1 ≤ e) : e ≤ NN K e := by
  have h1 := qq_pos hK he
  have h2 : e ≤ e ^ 3 := Nat.le_self_pow (by norm_num) e
  unfold NN; nlinarith
lemma ee_ge (hK : 1 ≤ K) (j : ℕ) : 32 + j ≤ ee K j := by
  induction j with
  | zero => simp [ee]
  | succ j ih => have := NN_ge hK (show 1 ≤ ee K j by omega); simp only [ee]; omega
lemma ee_pos (hK : 1 ≤ K) (j : ℕ) : 1 ≤ ee K j := by have := ee_ge hK j; omega
lemma ee_late (hK : 1 ≤ K) (j k : ℕ) : 10 * NN K (ee K j) + k ≤ ee K (j + 1 + k) := by
  induction k with
  | zero => simp [ee]
  | succ k ih =>
    have := NN_ge hK (ee_pos hK (j + 1 + k))
    have h : ee K (j + 1 + (k + 1)) = 10 * NN K (ee K (j + 1 + k)) := rfl
    have := ee_pos hK (j + 1 + k)
    omega
lemma ee_tail (hK : 1 ≤ K) {i j : ℕ} (h : j < i) : 9 * NN K (ee K j) + i ≤ ee K i := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt h
  have h1 := ee_late hK j k
  have h2 := NN_ge hK (ee_pos hK j)
  have h3 := ee_ge hK j
  have : j + k + 1 = j + 1 + k := by ring
  rw [this]; omega
lemma qq_dvd {i j : ℕ} (h : i ≤ j) : qq K (ee K i) ∣ NN K (ee K j) := by
  induction j, h using Nat.le_induction with
  | base => exact Dvd.intro_left _ rfl
  | succ j _ ih =>
    refine ih.trans ?_
    have h1 : NN K (ee K j) ∣ ee K (j + 1) := Dvd.intro_left _ rfl
    exact (h1.trans (dvd_pow_self _ (by norm_num))).trans (Dvd.intro _ rfl)

lemma dd_pos (K e : ℕ) : 0 < dd K e := by unfold dd; positivity
lemma dd_le (hK : 1 ≤ K) {e : ℕ} (he : 1 ≤ e) : dd K e ≤ 1 / (4 * mm e) := by
  have h1 : 4 * mm e ≤ 2 ^ (8 * qq K e) :=
    calc 4 * mm e ≤ qq K e := mm_le_qq hK
      _ ≤ 8 * qq K e := by omega
      _ ≤ _ := Nat.lt_two_pow_self.le
  have h2 : (0:ℝ) < mm e := by exact_mod_cast mm_pos he
  unfold dd
  rw [one_div_pow]
  apply one_div_le_one_div_of_le (by positivity)
  exact_mod_cast h1

/-- centres of a stage -/
noncomputable def cy (m : ℕ) (p : Fin m × Bool) : ℝ :=
  (if p.2 then 1 else -1) * (1 + (2 * (p.1 : ℕ) + 1) / (2 * m))

lemma cy_abs (m : ℕ) (p : Fin m × Bool) : |cy m p| = 1 + (2 * (p.1 : ℕ) + 1) / (2 * m) := by
  have : (0:ℝ) ≤ 1 + (2 * (p.1 : ℕ) + 1) / (2 * m) := by positivity
  unfold cy; rw [abs_mul, abs_of_nonneg this]; split_ifs <;> simp
lemma cy_lower (m : ℕ) (p : Fin m × Bool) : 1 + 1 / (2 * m : ℝ) ≤ |cy m p| := by
  rw [cy_abs]; gcongr; linarith [Nat.cast_nonneg (α := ℝ) (p.1 : ℕ)]
lemma cy_upper (m : ℕ) (p : Fin m × Bool) : |cy m p| ≤ 2 - 1 / (2 * m) := by
  have h : ((p.1 : ℕ) : ℝ) + 1 ≤ m := by exact_mod_cast p.1.2
  have hm : (0:ℝ) < m := by linarith [Nat.cast_nonneg (α := ℝ) (p.1 : ℕ)]
  rw [cy_abs]
  have : (2 * ((p.1 : ℕ):ℝ) + 1) / (2 * m) + 1 / (2 * m) ≤ 1 := by
    rw [← add_div, div_le_one (by positivity)]; linarith
  linarith

/-- one short interval of stage `e` -/
noncomputable def pm (K e : ℕ) (p : Fin (mm e) × Bool) : Measure ℝ :=
  ENNReal.ofReal ((1 / 2) ^ e / (2 * mm e) / (2 * dd K e)) •
    volume.restrict (Set.Icc (cy (mm e) p - dd K e) (cy (mm e) p + dd K e))
/-- stage `e` -/
noncomputable def nu (K e : ℕ) : Measure ℝ := Measure.sum (pm K e)
/-- the outer part -/
noncomputable def outer (K : ℕ) : Measure ℝ := Measure.sum fun j => nu K (ee K j)
/-- the measure of the theorem -/
noncomputable def mu (K : ℕ) : Measure ℝ := om + outer K

lemma pm_univ (K e : ℕ) (p) : pm K e p Set.univ = ENNReal.ofReal ((1 / 2) ^ e / (2 * mm e)) := by
  have h := dd_pos K e
  rw [pm, Measure.smul_apply, Measure.restrict_apply_univ, Real.volume_Icc, smul_eq_mul,
    ← ENNReal.ofReal_mul (by positivity)]
  congr 1; field_simp; ring

lemma nu_univ (K : ℕ) {e : ℕ} (he : 1 ≤ e) : nu K e Set.univ = ENNReal.ofReal ((1 / 2) ^ e) := by
  have h2 : (0:ℝ) < mm e := by exact_mod_cast mm_pos he
  rw [nu, Measure.sum_apply _ MeasurableSet.univ, tsum_fintype]
  simp_rw [pm_univ]
  rw [sum_const, ← ENNReal.ofReal_nsmul]
  congr 1
  simp [Fintype.card_prod]; field_simp

instance : IsProbabilityMeasure om := ⟨by
  have h : ∫ t, (1:ℝ) ∂om = 1 := by simpa [wt] using orth 0 0
  have hf : IsFiniteMeasure om := by
    have := integrable_om (f := fun _ => (1:ℝ)) continuous_const
    rw [integrable_const_iff] at this
    simpa [isFiniteMeasure_iff] using this
  rw [integral_const, smul_eq_mul, mul_one] at h
  rw [← ENNReal.toReal_eq_one_iff]; exact h⟩

lemma outer_univ (hK : 1 ≤ K) : outer K Set.univ ≤ 2 := by
  rw [outer, Measure.sum_apply _ MeasurableSet.univ]
  simp_rw [fun j => nu_univ K (ee_pos hK j)]
  calc ∑' j, ENNReal.ofReal ((1 / 2) ^ ee K j) ≤ ∑' j : ℕ, ENNReal.ofReal ((1 / 2) ^ j) := by
        refine ENNReal.tsum_le_tsum fun j => ENNReal.ofReal_le_ofReal ?_
        exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (by have := ee_ge hK j; omega)
    _ = 2 := by
        rw [← ENNReal.ofReal_tsum_of_nonneg (fun _ => by positivity) summable_geometric_two,
          tsum_geometric_two]; simp

lemma finite_outer (hK : 1 ≤ K) : IsFiniteMeasure (outer K) :=
  ⟨(outer_univ hK).trans_lt (by simp)⟩
lemma finite_mu (hK : 1 ≤ K) : IsFiniteMeasure (mu K) := by
  have := finite_outer hK; unfold mu; infer_instance

lemma om_ac : om ≪ volume := by
  have h : measureT ≪ volume := by
    unfold measureT
    exact (Measure.restrict_le_self.absolutelyContinuous).trans (withDensity_absolutelyContinuous _ _)
  exact (Measure.smul_absolutelyContinuous).trans h

lemma mu_ac (K : ℕ) : mu K ≪ volume := by
  refine Measure.AbsolutelyContinuous.add_left_iff.2 ⟨om_ac, ?_⟩
  refine Measure.absolutelyContinuous_sum_left fun j => Measure.absolutelyContinuous_sum_left fun p => ?_
  exact (Measure.smul_absolutelyContinuous).trans Measure.restrict_le_self.absolutelyContinuous

lemma om_ae : ∀ᵐ t ∂om, |t| ≤ 1 := by
  have h : ∀ᵐ t ∂measureT, |t| ≤ 1 := by
    unfold measureT
    filter_upwards [ae_restrict_mem measurableSet_Ioc] with t ht
    exact abs_le.2 ⟨ht.1.le, ht.2⟩
  exact Measure.ae_smul_measure h _

lemma pm_ae (K e : ℕ) (p) : ∀ᵐ t ∂pm K e p, |t - cy (mm e) p| ≤ dd K e := by
  refine Measure.ae_smul_measure ?_ _
  filter_upwards [ae_restrict_mem measurableSet_Icc] with t ht
  exact abs_le.2 ⟨by linarith [ht.1], by linarith [ht.2]⟩

lemma near_le (hK : 1 ≤ K) {e : ℕ} (he : 1 ≤ e) {p} {t : ℝ} (h : |t - cy (mm e) p| ≤ dd K e) :
    |t| ≤ 2 := by
  have h1 := cy_upper (mm e) p
  have h2 := dd_le hK he
  have h3 : (0:ℝ) < mm e := by exact_mod_cast mm_pos he
  have h4 : |t| ≤ |t - cy (mm e) p| + |cy (mm e) p| := by
    simpa using abs_add_le (t - cy (mm e) p) (cy (mm e) p)
  have h5 : 1 / (4 * mm e : ℝ) ≤ 1 / (2 * mm e) := by gcongr; norm_num
  linarith

lemma nu_ae (K e : ℕ) : ∀ᵐ t ∂nu K e, ∃ p, |t - cy (mm e) p| ≤ dd K e := by
  rw [nu, Measure.ae_sum_iff]
  exact fun p => (pm_ae K e p).mono fun t ht => ⟨p, ht⟩

lemma outer_ae (hK : 1 ≤ K) : ∀ᵐ t ∂outer K, |t| ≤ 2 := by
  rw [outer, Measure.ae_sum_iff]
  exact fun j => (nu_ae K _).mono fun t ⟨p, ht⟩ => near_le hK (ee_pos hK j) ht

lemma integrable_outer (hK : 1 ≤ K) {f : ℝ → ℝ} (hf : Continuous f) : Integrable f (outer K) := by
  have := finite_outer hK
  obtain ⟨C, hC⟩ := (isCompact_Icc (a := (-2:ℝ)) (b := 2)).exists_bound_of_continuousOn hf.continuousOn
  exact Integrable.of_bound hf.aestronglyMeasurable C
    ((outer_ae hK).mono fun t ht => hC t (abs_le.1 ht))

lemma integral_mu (hK : 1 ≤ K) {f : ℝ → ℝ} (hf : Continuous f) :
    ∫ t, f t ∂mu K = ∫ t, f t ∂om + ∫ t, f t ∂outer K :=
  integral_add_measure (integrable_om hf) (integrable_outer hK hf)

/-- a geometric bound on every stage bounds the outer integral -/
lemma outer_bound (hK : 1 ≤ K) {f : ℝ → ℝ} (hf : Continuous f) {c : ℝ} (B : ℕ → ℝ)
    (hB : ∀ j, ∀ᵐ t ∂nu K (ee K j), |f t| ≤ B j)
    (hc : ∀ j, B j * (1 / 2) ^ ee K j ≤ c * (1 / 2) ^ j) :
    ∫ t, f t ∂outer K ≤ 2 * c := by
  have hs := hasSum_integral_measure (μ := fun j => nu K (ee K j)) (integrable_outer hK hf)
  have h1 : ∀ j, ∫ t, f t ∂nu K (ee K j) ≤ c * (1 / 2) ^ j := by
    intro j
    have hm := nu_univ K (ee_pos hK j)
    have : IsFiniteMeasure (nu K (ee K j)) := ⟨by rw [hm]; exact ENNReal.ofReal_lt_top⟩
    have h2 := norm_integral_le_of_norm_le_const (μ := nu K (ee K j)) (f := f) (C := B j)
      (by simpa only [Real.norm_eq_abs] using hB j)
    rw [Measure.real, hm, ENNReal.toReal_ofReal (by positivity)] at h2
    exact (le_abs_self _).trans (h2.trans (hc j))
  have h3 := hasSum_le h1 hs (hasSum_geometric_two.mul_left c)
  rw [outer]; linarith

end TheMeasure

/-! ## Low indices: a trial polynomial that vanishes near all earlier outer intervals -/

section LowIndices
open Polynomial Polynomial.Chebyshev MeasureTheory Real Finset

variable {K : ℕ}

/-- the Christoffel function, by its extremal property over real polynomials of degree less than `n` -/
noncomputable def lam (μ : Measure ℝ) (n : ℕ) (x : ℝ) : ℝ :=
  sInf {I | ∃ P : ℝ[X], P.degree < n ∧ P.eval x = 1 ∧ ∫ t, (P.eval t) ^ 2 ∂μ = I}

lemma lam_le {μ : Measure ℝ} {n : ℕ} {x : ℝ} {P : ℝ[X]} (h1 : P.degree < n) (h2 : P.eval x = 1) :
    lam μ n x ≤ ∫ t, (P.eval t) ^ 2 ∂μ :=
  csInf_le ⟨0, by rintro _ ⟨P, -, -, rfl⟩; exact integral_nonneg fun t => sq_nonneg _⟩ ⟨P, h1, h2, rfl⟩

lemma le_lam {μ : Measure ℝ} {n : ℕ} {x b : ℝ} (hn : 1 ≤ n)
    (h : ∀ P : ℝ[X], P.degree < n → P.eval x = 1 → b ≤ ∫ t, (P.eval t) ^ 2 ∂μ) : b ≤ lam μ n x := by
  refine le_csInf ⟨_, 1, ?_, by simp, rfl⟩ ?_
  · rw [degree_one]; exact_mod_cast hn
  · rintro _ ⟨P, h1, h2, rfl⟩; exact h P h1 h2

/-- all factors of one stage, each centre with multiplicity `k` -/
noncomputable def stageP (x : ℝ) (e k : ℕ) : ℝ[X] :=
  ∏ p : Fin (mm e) × Bool, (Dp (ss e) x (cy (mm e) p)) ^ k

lemma stage_deg (x : ℝ) (e k : ℕ) : (stageP x e k).natDegree ≤ uu e * k := by
  refine (natDegree_prod_le _ _).trans ?_
  calc _ ≤ ∑ _p : Fin (mm e) × Bool, k * (2 * (1 + ss e)) :=
        sum_le_sum fun p _ => natDegree_pow_le_of_le k (Dp_natDegree _ _ _)
    _ = _ := by simp [uu]; ring

lemma stage_self (x : ℝ) (e k : ℕ) : (stageP x e k).eval x = 1 := by
  simp [stageP, eval_prod, Dp_self]

variable {x t : ℝ} {e k : ℕ}

lemma stage_base (he : 1 ≤ e) (hx : |x| < 1) (ht : |t| ≤ 1) : |(stageP x e k).eval t| ≤ 1 := by
  rw [stageP, eval_prod, abs_prod]
  refine prod_le_one (fun _ _ => abs_nonneg _) fun p _ => ?_
  rw [eval_pow, abs_pow]
  exact pow_le_one₀ (abs_nonneg _) (Dp_base (mm_pos he) hx (cy_lower _ p) ht)

lemma stage_const (he : 1 ≤ e) : ((40 * mm e ^ 2 : ℝ)) ^ (mm e * 2 * k) ≤ 2 ^ (uu e * k) := by
  have hm := mm_pos he
  have h1 : 40 * mm e ^ 2 ≤ 2 ^ (40 * mm e ^ 2) := Nat.lt_two_pow_self.le
  have h2 : 40 * mm e ^ 2 * (mm e * 2 * k) ≤ uu e * k := by
    have h3 : 40 * mm e ^ 2 * (mm e * 2) ≤ uu e := by
      have h4 : mm e ^ 3 ≤ mm e ^ 5 := Nat.pow_le_pow_right hm (by norm_num)
      unfold uu ss; nlinarith
    calc _ = 40 * mm e ^ 2 * (mm e * 2) * k := by ring
      _ ≤ _ := Nat.mul_le_mul_right k h3
  have h5 : (40 * mm e ^ 2) ^ (mm e * 2 * k) ≤ 2 ^ (uu e * k) :=
    calc _ ≤ (2 ^ (40 * mm e ^ 2)) ^ (mm e * 2 * k) := Nat.pow_le_pow_left h1 _
      _ = 2 ^ (40 * mm e ^ 2 * (mm e * 2 * k)) := (pow_mul _ _ _).symm
      _ ≤ _ := Nat.pow_le_pow_right (by norm_num) h2
  exact_mod_cast h5

lemma stage_big (he : 1 ≤ e) (hx : |x| < 1) (ht : |t| ≤ 2) :
    |(stageP x e k).eval t| ≤ 2 ^ (uu e * k) := by
  rw [stageP, eval_prod, abs_prod]
  calc _ ≤ ∏ _p : Fin (mm e) × Bool, (40 * mm e ^ 2 : ℝ) ^ k := by
        refine prod_le_prod (fun _ _ => abs_nonneg _) fun p _ => ?_
        rw [eval_pow, abs_pow]
        exact pow_le_pow_left₀ (abs_nonneg _) (Dp_big (mm_pos he) hx (cy_lower _ p) ht) k
    _ = (40 * mm e ^ 2 : ℝ) ^ (mm e * 2 * k) := by simp [← pow_mul]; congr 1; ring
    _ ≤ _ := stage_const he

lemma stage_near (hK : 1 ≤ K) (he : 1 ≤ e) (hx : |x| < 1) {p₀} (ht : |t - cy (mm e) p₀| ≤ dd K e) :
    |(stageP x e k).eval t| ≤ 2 ^ (uu e * k) * dd K e ^ k := by
  have ht2 := near_le hK he ht
  rw [stageP, eval_prod, abs_prod]
  calc _ ≤ ∏ p : Fin (mm e) × Bool, ((40 * mm e ^ 2 : ℝ) ^ k * if p = p₀ then dd K e ^ k else 1) := by
        refine prod_le_prod (fun _ _ => abs_nonneg _) fun p _ => ?_
        rw [eval_pow, abs_pow]
        split_ifs with h
        · subst h
          rw [← mul_pow]
          refine pow_le_pow_left₀ (abs_nonneg _) (Dp_near (mm_pos he) hx (cy_lower _ p) ?_ ht2 ht) k
          exact (cy_upper _ p).trans (by linarith [show (0:ℝ) ≤ 1 / (2 * mm e) by positivity])
        · rw [mul_one]
          exact pow_le_pow_left₀ (abs_nonneg _) (Dp_big (mm_pos he) hx (cy_lower _ p) ht2) k
    _ = (40 * mm e ^ 2 : ℝ) ^ (mm e * 2 * k) * dd K e ^ k := by
        rw [prod_mul_distrib]; simp [← pow_mul]; left; congr 1; ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (stage_const he) (pow_nonneg (dd_pos K e).le k)

/-- multiplicity of the centres of stage `i` in step `j` -/
def kk (K j i : ℕ) : ℕ := NN K (ee K j) / qq K (ee K i)
/-- degree spent on the stages up to `j` -/
def UU (K j : ℕ) : ℕ := ∑ i ∈ range (j + 1), uu (ee K i) * kk K j i

lemma kk_mul {i j : ℕ} (h : i ≤ j) : kk K j i * qq K (ee K i) = NN K (ee K j) :=
  Nat.div_mul_cancel (qq_dvd h)

lemma UU_le (hK : 1 ≤ K) (j : ℕ) : (K : ℝ) * UU K j ≤ NN K (ee K j) := by
  have h1 : ∀ i ∈ range (j + 1), (K : ℝ) * ((uu (ee K i) * kk K j i : ℕ) : ℝ) ≤
      NN K (ee K j) * ((1 / 2) ^ (i + 1)) := by
    intro i hi
    have h2 := kk_mul (K := K) (Nat.lt_succ_iff.1 (mem_range.1 hi))
    have h3 : ((kk K j i : ℝ) * (K * 2 ^ ee K i * uu (ee K i))) = NN K (ee K j) := by
      rw [← h2]; simp [qq]
    have h4 : (2:ℝ) ^ (i + 1) ≤ 2 ^ ee K i :=
      pow_le_pow_right₀ (by norm_num) (by have := ee_ge hK i; omega)
    rw [one_div_pow, mul_one_div, le_div_iff₀ (by positivity), ← h3]
    push_cast
    calc _ = (K * (uu (ee K i) * kk K j i) : ℝ) * 2 ^ (i + 1) := by ring
      _ ≤ (K * (uu (ee K i) * kk K j i) : ℝ) * 2 ^ ee K i := by gcongr
      _ = _ := by ring
  calc (K : ℝ) * UU K j = ∑ i ∈ range (j + 1), (K : ℝ) * ((uu (ee K i) * kk K j i : ℕ) : ℝ) := by
        rw [UU, Nat.cast_sum, mul_sum]
    _ ≤ ∑ i ∈ range (j + 1), (NN K (ee K j) : ℝ) * ((1 / 2) ^ (i + 1)) := sum_le_sum h1
    _ = NN K (ee K j) * (1 - (1 / 2) ^ (j + 1)) := by
        rw [← mul_sum]; congr 1
        induction j + 1 with
        | zero => simp
        | succ n ih => rw [sum_range_succ, ih]; ring
    _ ≤ NN K (ee K j) * 1 := by
        gcongr; linarith [show (0:ℝ) < (1 / 2) ^ (j + 1) by positivity]
    _ = _ := mul_one _

/-- remaining degree -/
def ll (K j : ℕ) : ℕ := NN K (ee K j) - UU K j

noncomputable def lowP (K j : ℕ) (x : ℝ) : ℝ[X] :=
  Kp (ll K j) x * C (Kd (ll K j) x)⁻¹ * ∏ i ∈ range (j + 1), stageP x (ee K i) (kk K j i)

lemma Kp_deg {n : ℕ} (hn : 1 ≤ n) (x : ℝ) : (Kp n x).natDegree ≤ n - 1 := by
  refine natDegree_sum_le_of_forall_le _ _ fun i hi => ?_
  refine (natDegree_C_mul_le _ _).trans ?_
  have := mem_range.1 hi
  simp [natDegree_T]; omega

lemma Kp_growth (n : ℕ) (hx : |x| < 1) (ht : |t| ≤ 2) : |(Kp n x).eval t| ≤ 5 ^ n := by
  rw [Kp, eval_finsetSum]
  calc _ ≤ ∑ i ∈ range n, |(C (wt i * (T ℝ i).eval x) * T ℝ i).eval t| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ range n, 2 * 5 ^ i := by
        refine sum_le_sum fun i _ => ?_
        rw [eval_mul, eval_C, abs_mul, abs_mul, abs_of_pos (wt_pos i)]
        calc _ ≤ 2 * 1 * (5:ℝ) ^ i := by
              gcongr
              · exact wt_le i
              · exact abs_eval_T_real_le_one _ hx.le
              · exact T_growth i ht
          _ = _ := by ring
    _ ≤ 5 ^ n := by
        induction n with
        | zero => simp
        | succ n ih => rw [sum_range_succ, pow_succ]; linarith [pow_pos (show (0:ℝ) < 5 by norm_num) n]

section low
variable (hK : 2 ≤ K) (j : ℕ) (hx : |x| < 1)
include hK

lemma UU_lt : 2 * UU K j ≤ NN K (ee K j) := by
  have h := UU_le (K := K) (by omega) j
  have h2 : (2:ℝ) ≤ K := by exact_mod_cast hK
  have h3 : (2:ℝ) * UU K j ≤ NN K (ee K j) := le_trans (by gcongr) h
  exact_mod_cast h3

lemma ll_add : ll K j + UU K j = NN K (ee K j) := by
  have := UU_lt hK j; unfold ll; omega

lemma ll_pos : 1 ≤ ll K j := by
  have h1 := UU_lt hK j; have h2 := ll_add hK j
  have hK1 : 1 ≤ K := by omega
  have h4 := ee_pos hK1 j
  have h3 := NN_ge hK1 h4
  omega

lemma lowP_deg : (lowP K j x).degree < NN K (ee K j) := by
  have h1 : (lowP K j x).natDegree ≤ (ll K j - 1) + UU K j := by
    refine natDegree_mul_le_of_le ((natDegree_mul_C_le _ _).trans (Kp_deg (ll_pos hK j) x)) ?_
    exact (natDegree_prod_le _ _).trans (sum_le_sum fun i _ => stage_deg _ _ _)
  have h2 := ll_add hK j; have h3 := ll_pos hK j
  refine lt_of_le_of_lt degree_le_natDegree ?_
  exact_mod_cast (show (lowP K j x).natDegree < NN K (ee K j) by omega)

lemma lowP_self : (lowP K j x).eval x = 1 := by
  have h := Kd_one_le (ll_pos hK j) x
  rw [lowP, eval_mul, eval_mul, eval_C, Kp_eval_self, eval_prod]
  simp only [stage_self, prod_const_one, mul_one]
  exact mul_inv_cancel₀ (by linarith)

include hx
lemma low_base : ∫ t, ((lowP K j x).eval t) ^ 2 ∂om ≤ (Kd (ll K j) x)⁻¹ := by
  have h := Kd_one_le (ll_pos hK j) x
  calc _ ≤ ∫ t, ((Kd (ll K j) x)⁻¹) ^ 2 * ((Kp (ll K j) x).eval t) ^ 2 ∂om := by
        refine integral_mono_ae (integrable_om (by fun_prop)) (integrable_om (by fun_prop)) ?_
        filter_upwards [om_ae] with t ht
        have h1 : |(∏ i ∈ range (j + 1), stageP x (ee K i) (kk K j i)).eval t| ≤ 1 := by
          rw [eval_prod, abs_prod]
          exact prod_le_one (fun _ _ => abs_nonneg _) fun i _ =>
            stage_base (ee_pos (by omega) i) hx ht
        have h2 := (sq_le_one_iff_abs_le_one _).2 h1
        simp only [lowP, eval_mul, eval_C]
        calc _ = ((Kd (ll K j) x)⁻¹) ^ 2 * ((Kp (ll K j) x).eval t) ^ 2 *
              ((∏ i ∈ range (j + 1), stageP x (ee K i) (kk K j i)).eval t) ^ 2 := by ring
          _ ≤ _ := mul_le_of_le_one_right (by positivity) h2
    _ = _ := by
        rw [integral_const_mul, Kp_sq]; field_simp

lemma low_head (ht : |t| ≤ 2) : |(Kp (ll K j) x * C (Kd (ll K j) x)⁻¹).eval t| ≤ 5 ^ ll K j := by
  have h := Kd_one_le (ll_pos hK j) x
  have h0 : 0 < (Kd (ll K j) x)⁻¹ := inv_pos.2 (by linarith)
  rw [eval_mul, eval_C, abs_mul, abs_of_pos h0]
  calc _ ≤ (5:ℝ) ^ ll K j * 1 := by
        gcongr
        · exact Kp_growth _ hx ht
        · exact inv_le_one_of_one_le₀ h
    _ = _ := mul_one _

lemma low_big (ht : |t| ≤ 2) : |(lowP K j x).eval t| ≤ 5 ^ NN K (ee K j) := by
  rw [lowP, eval_mul, abs_mul, eval_prod, abs_prod]
  calc _ ≤ (5:ℝ) ^ ll K j * ∏ i ∈ range (j + 1), (2:ℝ) ^ (uu (ee K i) * kk K j i) := by
        gcongr
        · exact low_head hK j hx ht
        · exact stage_big (ee_pos (by omega) _) hx ht
    _ = (5:ℝ) ^ ll K j * 2 ^ UU K j := by rw [prod_pow_eq_pow_sum, UU]
    _ ≤ (5:ℝ) ^ ll K j * 5 ^ UU K j := by gcongr; norm_num
    _ = _ := by rw [← pow_add, ll_add hK j]

lemma low_near {i : ℕ} (hi : i ≤ j) {p} (ht : |t - cy (mm (ee K i)) p| ≤ dd K (ee K i)) :
    |(lowP K j x).eval t| ≤ 5 ^ NN K (ee K j) * (1 / 2) ^ (8 * NN K (ee K j)) := by
  have hK1 : 1 ≤ K := by omega
  have ht2 := near_le hK1 (ee_pos hK1 i) ht
  rw [lowP, eval_mul, abs_mul, eval_prod, abs_prod]
  have hd : dd K (ee K i) ^ kk K j i = (1 / 2) ^ (8 * NN K (ee K j)) := by
    rw [dd, ← pow_mul, ← kk_mul hi]; congr 1; ring
  calc _ ≤ (5:ℝ) ^ ll K j * ∏ i' ∈ range (j + 1), ((2:ℝ) ^ (uu (ee K i') * kk K j i') *
          if i' = i then (1 / 2) ^ (8 * NN K (ee K j)) else 1) := by
        gcongr with i' hi'
        · exact low_head hK j hx ht2
        · split_ifs with h
          · subst h; rw [← hd]; exact stage_near hK1 (ee_pos hK1 _) hx ht
          · rw [mul_one]; exact stage_big (ee_pos hK1 _) hx ht2
    _ = (5:ℝ) ^ ll K j * 2 ^ UU K j * (1 / 2) ^ (8 * NN K (ee K j)) := by
        rw [prod_mul_distrib, prod_pow_eq_pow_sum, ← UU, prod_ite_eq' , if_pos (by simp; omega)]; ring
    _ ≤ (5:ℝ) ^ ll K j * 5 ^ UU K j * (1 / 2) ^ (8 * NN K (ee K j)) := by gcongr; norm_num
    _ = _ := by rw [← pow_add, ll_add hK j]

theorem low_bound : lam (mu K) (NN K (ee K j)) x ≤
    (Kd (ll K j) x)⁻¹ + 2 * (1 / 2) ^ (4 * NN K (ee K j)) := by
  have hK1 : 1 ≤ K := by omega
  refine (lam_le (lowP_deg hK j) (lowP_self hK j)).trans ?_
  rw [integral_mu hK1 (by fun_prop)]
  refine add_le_add (low_base hK j hx) ?_
  set N := NN K (ee K j)
  have h5 : ((5:ℝ) ^ N) ^ 2 ≤ 2 ^ (5 * N) := by
    rw [← pow_mul, mul_comm N 2, pow_mul, pow_mul]
    exact pow_le_pow_left₀ (by norm_num) (by norm_num) N
  refine outer_bound hK1 (by fun_prop)
    (fun i => if i ≤ j then 2 ^ (5 * N) * ((1 / 2) ^ (8 * N)) ^ 2 else 2 ^ (5 * N)) ?_ ?_
  · intro i
    filter_upwards [nu_ae K (ee K i)] with t ⟨p, ht⟩
    rw [abs_of_nonneg (sq_nonneg _), ← sq_abs]
    split_ifs with h
    · calc _ ≤ (5 ^ N * (1 / 2) ^ (8 * N) : ℝ) ^ 2 := by gcongr; exact low_near hK j hx h ht
        _ = (5 ^ N : ℝ) ^ 2 * ((1 / 2) ^ (8 * N)) ^ 2 := mul_pow _ _ _
        _ ≤ _ := by gcongr
    · refine le_trans ?_ h5
      gcongr; exact low_big hK j hx (near_le hK1 (ee_pos hK1 i) ht)
  · intro i
    have h2 : (2:ℝ) ^ (5 * N) * (1 / 2) ^ (5 * N) = 1 := by rw [← mul_pow]; norm_num
    have hhalf : ∀ {a b : ℕ}, a ≤ b → ((1:ℝ) / 2) ^ b ≤ (1 / 2) ^ a := fun h =>
      pow_le_pow_of_le_one (by norm_num) (by norm_num) h
    split_ifs with h
    · calc _ = (2:ℝ) ^ (5 * N) * (1 / 2) ^ (5 * N) * ((1 / 2) ^ (11 * N) * (1 / 2) ^ ee K i) := by
            rw [← pow_mul, show 8 * N * 2 = 5 * N + 11 * N by ring, pow_add]; ring
        _ ≤ _ := by
            rw [h2, one_mul]
            have := ee_ge hK1 i
            exact mul_le_mul (hhalf (by omega)) (hhalf (by omega)) (by positivity) (by positivity)
    · have h3 := ee_tail hK1 (not_le.1 h)
      calc _ ≤ (2:ℝ) ^ (5 * N) * (1 / 2) ^ (5 * N + (4 * N + i)) := by
            exact mul_le_mul_of_nonneg_left (hhalf (by omega)) (by positivity)
        _ = _ := by rw [pow_add, ← mul_assoc, h2, one_mul, pow_add]
end low

end LowIndices

/-! ## Comparison of `[-1,1]` with `[-2,2]`, and the bound of a polynomial by its integral -/

section Windows
open Polynomial Polynomial.Chebyshev MeasureTheory Real Finset

variable {K : ℕ}

/-- ratio of the arcsine densities of [-1,1] and [-2,2] -/
noncomputable def AA (x : ℝ) : ℝ := √((4 - x ^ 2) / (1 - x ^ 2))

lemma AA_pos {x : ℝ} (hx : |x| < 1) : 0 < AA x := by
  have h := abs_lt.1 hx
  have : 0 < 1 - x ^ 2 := by nlinarith
  exact sqrt_pos.2 (div_pos (by nlinarith) this)

lemma two_le_AA {x : ℝ} (hx : |x| < 1) : 2 ≤ AA x := by
  have h := abs_lt.1 hx
  have : 0 < 1 - x ^ 2 := by nlinarith
  refine le_sqrt_of_sq_le ?_
  rw [le_div_iff₀ this]; nlinarith [sq_nonneg x]

lemma dens_eq {t : ℝ} (ht : |t| < 1) : AA t * (√(1 - (t / 2) ^ 2)⁻¹ * (1 / 2)) = √(1 - t ^ 2)⁻¹ := by
  have h := abs_lt.1 ht
  have h1 : 0 < 1 - t ^ 2 := by nlinarith
  have h2 : 0 < 4 - t ^ 2 := by nlinarith
  have h3 : √(1 - (t / 2) ^ 2) = √(4 - t ^ 2) / 2 := by
    rw [show 1 - (t / 2) ^ 2 = (4 - t ^ 2) / 2 ^ 2 by ring, sqrt_div h2.le, sqrt_sq (by norm_num)]
  have h4 := sqrt_pos.2 h1; have h5 := sqrt_pos.2 h2
  rw [AA, sqrt_div h2.le]
  simp only [sqrt_inv] at *
  rw [h3]; field_simp

lemma dens_int {a b : ℝ} (ha : -1 ≤ a) (hab : a ≤ b) (hb : b ≤ 1) {f : ℝ → ℝ} (hf : Continuous f) :
    IntervalIntegrable (fun t => f t * √(1 - t ^ 2)⁻¹) volume a b := by
  have h := intervalIntegrable_sqrt_one_sub_sq_inv.continuousOn_mul (g := f) hf.continuousOn
  exact h.mono_set (by rw [Set.uIcc_of_le hab, Set.uIcc_of_le (by norm_num)]; exact Set.Icc_subset_Icc ha hb)

lemma om_window {a b : ℝ} (ha : -1 ≤ a) (hab : a ≤ b) (hb : b ≤ 1) (f : ℝ → ℝ) :
    ∫ t, (Set.Ioc a b).indicator f t ∂om = π⁻¹ * ∫ t in a..b, f t * √(1 - t ^ 2)⁻¹ := by
  rw [integral_om, integral_measureT]
  congr 1
  rw [intervalIntegral.integral_of_le (by norm_num), intervalIntegral.integral_of_le hab]
  have : ∀ t, (Set.Ioc a b).indicator f t * √(1 - t ^ 2)⁻¹ =
      (Set.Ioc a b).indicator (fun t => f t * √(1 - t ^ 2)⁻¹) t := by
    intro t; by_cases h : t ∈ Set.Ioc a b <;> simp [h]
  simp_rw [this]
  rw [setIntegral_indicator measurableSet_Ioc, Set.inter_eq_right.2 (Set.Ioc_subset_Ioc ha hb)]

lemma scale (a b : ℝ) (f : ℝ → ℝ) :
    ∫ u in a / 2..b / 2, f (2 * u) * √(1 - u ^ 2)⁻¹ =
      ∫ t in a..b, f t * (√(1 - (t / 2) ^ 2)⁻¹ * (1 / 2)) := by
  have h := intervalIntegral.integral_comp_div (a := a) (b := b)
    (fun u => f (2 * u) * √(1 - u ^ 2)⁻¹) (two_ne_zero)
  simp only [smul_eq_mul] at h
  have h2 : ∫ t in a..b, f t * (√(1 - (t / 2) ^ 2)⁻¹ * (1 / 2)) =
      (1 / 2) * ∫ t in a..b, f (2 * (t / 2)) * √(1 - (t / 2) ^ 2)⁻¹ := by
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun t _ => ?_
    simp only [mul_div_cancel₀ t (two_ne_zero' ℝ)]; ring
  rw [h2, h]; ring

variable {a b : ℝ}

/-- from [-2,2] to [-1,1] in a window -/
lemma window_up (ha : -1 < a) (hab : a ≤ b) (hb : b < 1) {f : ℝ → ℝ} (hf : Continuous f)
    (h0 : ∀ t, 0 ≤ f t) {B : ℝ} (hB : ∀ t ∈ Set.Icc a b, B ≤ AA t) :
    B * ∫ u, (Set.Ioc (a / 2) (b / 2)).indicator (fun u => f (2 * u)) u ∂om ≤ ∫ t, f t ∂om := by
  rw [om_window (by linarith) (by linarith) (by linarith), scale]
  have h1 : ∫ t, (Set.Ioc a b).indicator f t ∂om ≤ ∫ t, f t ∂om :=
    integral_mono_of_nonneg (.of_forall fun t => Set.indicator_nonneg (fun t _ => h0 t) t)
      (integrable_om hf) (.of_forall fun t => Set.indicator_le_self' (fun t _ => h0 t) t)
  refine le_trans ?_ h1
  rw [om_window ha.le hab hb.le, mul_left_comm, ← intervalIntegral.integral_const_mul B]
  have hc : ContinuousOn (fun t : ℝ => √(1 - (t / 2) ^ 2)⁻¹) (Set.uIcc a b) := by
    rw [Set.uIcc_of_le hab]
    intro t ht
    have : 1 - (t / 2) ^ 2 ≠ 0 := by nlinarith [ht.1, ht.2]
    exact ContinuousAt.continuousWithinAt (by fun_prop (disch := assumption))
  gcongr
  refine intervalIntegral.integral_mono_on hab ?_ (dens_int ha.le hab hb.le hf) fun t ht => ?_
  · exact ((hf.continuousOn.mul (hc.mul continuousOn_const)).const_smul B).intervalIntegrable
  · have ht1 : |t| < 1 := abs_lt.2 ⟨by linarith [ht.1], by linarith [ht.2]⟩
    rw [← dens_eq ht1]
    have h3 : 0 ≤ √(1 - (t / 2) ^ 2)⁻¹ * (1 / 2) := by positivity
    calc _ = f t * (B * (√(1 - (t / 2) ^ 2)⁻¹ * (1 / 2))) := by ring
      _ ≤ _ := by gcongr; exacts [h0 t, hB t ht]

/-- from [-1,1] to [-2,2] in a window -/
lemma window_down (ha : -1 < a) (hab : a ≤ b) (hb : b < 1) {f : ℝ → ℝ} (hf : Continuous f)
    (h0 : ∀ t, 0 ≤ f t) {B : ℝ} (hB : ∀ t ∈ Set.Icc a b, AA t ≤ B) :
    ∫ t, (Set.Ioc a b).indicator f t ∂om ≤ B * ∫ u, f (2 * u) ∂om := by
  have hB0 : 0 ≤ B := (sqrt_nonneg _).trans (hB a ⟨le_rfl, hab⟩)
  have h1 : ∫ u, (Set.Ioc (a / 2) (b / 2)).indicator (fun u => f (2 * u)) u ∂om ≤ ∫ u, f (2 * u) ∂om :=
    integral_mono_of_nonneg (.of_forall fun t => Set.indicator_nonneg (fun t _ => h0 _) t)
      (integrable_om (by fun_prop)) (.of_forall fun t => Set.indicator_le_self' (fun t _ => h0 _) t)
  refine le_trans ?_ (mul_le_mul_of_nonneg_left h1 hB0)
  rw [om_window ha.le hab hb.le, om_window (by linarith) (by linarith) (by linarith), scale,
    mul_left_comm, ← intervalIntegral.integral_const_mul B]
  have hc : ContinuousOn (fun t : ℝ => √(1 - (t / 2) ^ 2)⁻¹) (Set.uIcc a b) := by
    rw [Set.uIcc_of_le hab]
    intro t ht
    have : 1 - (t / 2) ^ 2 ≠ 0 := by nlinarith [ht.1, ht.2]
    exact ContinuousAt.continuousWithinAt (by fun_prop (disch := assumption))
  gcongr
  refine intervalIntegral.integral_mono_on hab (dens_int ha.le hab hb.le hf) ?_ fun t ht => ?_
  · exact ((hf.continuousOn.mul (hc.mul continuousOn_const)).const_smul B).intervalIntegrable
  · have ht1 : |t| < 1 := abs_lt.2 ⟨by linarith [ht.1], by linarith [ht.2]⟩
    rw [← dens_eq ht1]
    have h3 : 0 ≤ √(1 - (t / 2) ^ 2)⁻¹ * (1 / 2) := by positivity
    calc _ ≤ f t * (B * (√(1 - (t / 2) ^ 2)⁻¹ * (1 / 2))) := by gcongr; exacts [h0 t, hB t ht]
      _ = _ := by ring

/-- a crude Lipschitz bound in place of Markov's inequality -/
lemma poly_lip {n : ℕ} {P : ℝ[X]} (hP : P.degree < n) {M : ℝ} (hM : ∀ t, |t| ≤ 2 → |P.eval t| ≤ M)
    {t s : ℝ} (ht : |t| ≤ 2) (hs : |s| ≤ 2) : |P.eval t - P.eval s| ≤ M * n ^ 3 * |t - s| := by
  have hM0 : 0 ≤ M := (abs_nonneg _).trans (hM 0 (by simp))
  set Q := P.comp (C 2 * X)
  have hQe : ∀ u, Q.eval u = P.eval (2 * u) := fun u => by simp [Q]
  have hQ : Q.degree < n := by
    rcases eq_or_ne P 0 with rfl | h0
    · simp [Q]
    have h1 : Q.natDegree ≤ P.natDegree := by
      refine natDegree_comp_le.trans ?_
      have : (C (2:ℝ) * X).natDegree ≤ 1 := (natDegree_C_mul_le _ _).trans natDegree_X_le
      nlinarith
    refine lt_of_le_of_lt degree_le_natDegree ?_
    have h2 := (natDegree_lt_iff_degree_lt h0).2 hP
    exact_mod_cast h1.trans_lt h2
  obtain ⟨c, hc⟩ := expand n Q hQ
  have hcb : ∀ i ∈ range n, |c i| ≤ 2 * M := by
    intro i hi
    have h1 : ∫ u, Q.eval u * (T ℝ i).eval u ∂om = c i * (wt i)⁻¹ := by
      have : ∀ u, Q.eval u * (T ℝ i).eval u =
          ∑ k ∈ range n, c k * ((T ℝ k).eval u * (T ℝ i).eval u) := by
        intro u; rw [hc, eval_finsetSum, sum_mul]
        exact sum_congr rfl fun k _ => by simp; ring
      simp_rw [this]
      rw [integral_finsetSum _ fun k _ => integrable_om (by fun_prop)]
      simp_rw [integral_const_mul, orth]
      simp [hi] 
    have h2 : |∫ u, Q.eval u * (T ℝ i).eval u ∂om| ≤ M := by
      have h3 : ∀ᵐ u ∂om, ‖Q.eval u * (T ℝ i).eval u‖ ≤ M := by
        filter_upwards [om_ae] with u hu
        rw [Real.norm_eq_abs, abs_mul, hQe]
        calc _ ≤ M * 1 := by
              gcongr
              · exact hM _ (by rw [abs_mul, abs_two]; linarith)
              · exact abs_eval_T_real_le_one _ hu
          _ = M := mul_one M
      simpa using norm_integral_le_of_norm_le_const h3
    rw [h1, abs_mul, abs_of_pos (inv_pos.2 (wt_pos i)), ← div_eq_mul_inv, div_le_iff₀ (wt_pos i)] at h2
    nlinarith [wt_le i]
  have e1 : P.eval t = Q.eval (t / 2) := by rw [hQe]; congr 1; ring
  have e2 : P.eval s = Q.eval (s / 2) := by rw [hQe]; congr 1; ring
  have ht' : |t / 2| ≤ 1 := by rw [abs_div, abs_two]; linarith
  have hs' : |s / 2| ≤ 1 := by rw [abs_div, abs_two]; linarith
  rw [e1, e2, hc, eval_finsetSum, eval_finsetSum, ← sum_sub_distrib]
  calc _ ≤ ∑ i ∈ range n, |(C (c i) * T ℝ i).eval (t / 2) - (C (c i) * T ℝ i).eval (s / 2)| :=
        abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ range n, M * n ^ 2 * |t - s| := by
        refine sum_le_sum fun i hi => ?_
        simp only [eval_mul, eval_C]
        rw [← mul_sub, abs_mul]
        have hi' : (i:ℝ) ≤ n := by exact_mod_cast (mem_range.1 hi).le
        calc _ ≤ (2 * M) * (n ^ 2 * |t / 2 - s / 2|) := by
              gcongr
              · exact hcb i hi
              · exact (T_lip i ht' hs').trans (by gcongr)
          _ = _ := by rw [← sub_div, abs_div, abs_two]; ring
    _ = _ := by simp; ring

lemma centre_near {m : ℕ} (hm : 1 ≤ m) {t : ℝ} (h1 : 1 ≤ |t|) (h2 : |t| ≤ 2) :
    ∃ p, |t - cy m p| ≤ 1 / (2 * m) := by
  have hm' : (0:ℝ) < m := by exact_mod_cast hm
  obtain ⟨i, hi, hi1, hi2⟩ : ∃ i : ℕ, i < m ∧ (i:ℝ) ≤ (|t| - 1) * m ∧ (|t| - 1) * m ≤ i + 1 := by
    have h0 : 0 ≤ (|t| - 1) * m := mul_nonneg (by linarith) hm'.le
    have h3 : (|t| - 1) * m ≤ m := by nlinarith
    by_cases h : ⌊(|t| - 1) * m⌋₊ < m
    · exact ⟨_, h, Nat.floor_le h0, (Nat.lt_floor_add_one _).le⟩
    · have h4 : (m:ℝ) ≤ (|t| - 1) * m := (by exact_mod_cast not_lt.1 h : (m:ℝ) ≤ _).trans (Nat.floor_le h0)
      refine ⟨m - 1, by omega, ?_, ?_⟩ <;> rw [Nat.cast_sub hm] <;> push_cast <;> linarith
  have key : |(|t| - (1 + (2 * (i:ℝ) + 1) / (2 * m)))| ≤ 1 / (2 * m) := by
    have : |t| - (1 + (2 * (i:ℝ) + 1) / (2 * m)) = ((|t| - 1) * m * 2 - (2 * i + 1)) / (2 * m) := by
      field_simp; ring
    rw [this, abs_div, abs_of_pos (by positivity : (0:ℝ) < 2 * m)]
    gcongr
    exact abs_le.2 ⟨by linarith, by linarith⟩
  rcases le_total 0 t with h | h
  · exact ⟨(⟨i, hi⟩, true), by simpa [cy, abs_of_nonneg h] using key⟩
  · refine ⟨(⟨i, hi⟩, false), ?_⟩
    rw [abs_of_nonpos h] at key
    rw [← abs_neg]
    convert key using 2
    simp [cy]; ring

lemma om_le_mu (hK : 1 ≤ K) {f : ℝ → ℝ} (hf : Continuous f) (h0 : ∀ t, 0 ≤ f t) :
    ∫ t, f t ∂om ≤ ∫ t, f t ∂mu K := by
  rw [integral_mu hK hf]; linarith [integral_nonneg (μ := outer K) (f := f) fun t => h0 t]

/-- Lemma 3.1 of the note -/
lemma sup_bound (hK : 1 ≤ K) (j : ℕ) {P : ℝ[X]} (hP : P.degree < (ee K j ^ 3 : ℕ)) {t₀ : ℝ}
    (ht₀ : |t₀| ≤ 2) (hmax : ∀ t, |t| ≤ 2 → |P.eval t| ≤ |P.eval t₀|) :
    P.eval t₀ ^ 2 ≤ 8 * mm (ee K j) * 2 ^ ee K j * ∫ t, (P.eval t) ^ 2 ∂mu K := by
  set e := ee K j with he
  have he1 : 1 ≤ e := ee_pos hK j
  have hm := mm_pos he1
  have hm' : (0:ℝ) < mm e := by exact_mod_cast hm
  have hI0 : 0 ≤ ∫ t, (P.eval t) ^ 2 ∂mu K := integral_nonneg fun t => sq_nonneg _
  by_cases h : |t₀| ≤ 1
  · have h1 := extremal hP t₀
    have h2 : Kd (e ^ 3) t₀ ≤ 2 * (e ^ 3 : ℕ) := by
      calc Kd (e ^ 3) t₀ ≤ ∑ _i ∈ range (e ^ 3), (2:ℝ) := by
            refine sum_le_sum fun i _ => ?_
            have := (sq_le_one_iff_abs_le_one _).2 (abs_eval_T_real_le_one i h)
            calc _ ≤ (2:ℝ) * 1 := by gcongr; exact wt_le i
              _ = 2 := by norm_num
        _ = _ := by simp; ring
    have h3 := om_le_mu (K := K) hK (f := fun t => (P.eval t) ^ 2) (by fun_prop) fun t => sq_nonneg _
    have h4 : 2 * e ^ 3 ≤ 8 * mm e * 2 ^ e := by
      have h5 : e ^ 3 ≤ e ^ 9 := Nat.pow_le_pow_right he1 (by norm_num)
      have h6 : 1 ≤ 2 ^ e := Nat.one_le_two_pow
      calc 2 * e ^ 3 ≤ 8 * mm e * 1 := by unfold mm; omega
        _ ≤ _ := Nat.mul_le_mul_left _ h6
    have h4' : (2 * (e ^ 3 : ℕ) : ℝ) ≤ 8 * mm e * 2 ^ e := by exact_mod_cast h4
    calc _ ≤ _ := h1
      _ ≤ (2 * (e ^ 3 : ℕ) : ℝ) * ∫ t, (P.eval t) ^ 2 ∂mu K := by
          gcongr
      _ ≤ _ := by gcongr
  · push Not at h
    obtain ⟨p, hp⟩ := centre_near hm h.le ht₀
    have hnear : ∀ t, |t - cy (mm e) p| ≤ dd K e → (P.eval t₀) ^ 2 / 4 ≤ (P.eval t) ^ 2 := by
      intro t ht
      have ht2 := near_le hK he1 ht
      have h1 : |t₀ - t| ≤ 3 / (4 * mm e) := by
        have h2 : |t₀ - t| ≤ |t₀ - cy (mm e) p| + |t - cy (mm e) p| := by
          rw [abs_sub_comm t]; exact abs_sub_le _ _ _
        have h3 := dd_le hK he1
        have h4 : 3 / (4 * mm e : ℝ) = 1 / (2 * mm e) + 1 / (4 * mm e) := by field_simp; norm_num
        linarith
      have h2 := poly_lip hP hmax ht₀ ht2
      have h3 : |P.eval t₀ - P.eval t| ≤ |P.eval t₀| / 2 := by
        refine h2.trans ?_
        calc _ ≤ |P.eval t₀| * ((e ^ 3 : ℕ) : ℝ) ^ 3 * (3 / (4 * mm e)) := by gcongr
          _ = |P.eval t₀| * (3 / 8) := by
              have : (e:ℝ) ≠ 0 := by exact_mod_cast (by omega : e ≠ 0)
              unfold mm; push_cast; field_simp; ring
          _ ≤ _ := by linarith [abs_nonneg (P.eval t₀)]
      have h4 : |P.eval t₀| / 2 ≤ |P.eval t| := by
        have := abs_sub_abs_le_abs_sub (P.eval t₀) (P.eval t); linarith
      calc _ = (|P.eval t₀| / 2) ^ 2 := by rw [div_pow, sq_abs]; norm_num
        _ ≤ |P.eval t| ^ 2 := by gcongr
        _ = _ := sq_abs _
    have hfin := finite_mu hK
    have hle : pm K e p ≤ mu K :=
      (Measure.le_sum (pm K e) p).trans <| (Measure.le_sum (fun j => nu K (ee K j)) j).trans <|
        Measure.le_add_left le_rfl
    have hint : Integrable (fun t => (P.eval t) ^ 2) (mu K) :=
      (integrable_om (by fun_prop)).add_measure (integrable_outer hK (by fun_prop))
    have h1 : ∫ t, (P.eval t) ^ 2 ∂pm K e p ≤ ∫ t, (P.eval t) ^ 2 ∂mu K :=
      integral_mono_measure hle (.of_forall fun t => sq_nonneg _) hint
    have hpf : IsFiniteMeasure (pm K e p) := ⟨by rw [pm_univ]; exact ENNReal.ofReal_lt_top⟩
    have h2 : (P.eval t₀) ^ 2 / 4 * ((1 / 2) ^ e / (2 * mm e)) ≤ ∫ t, (P.eval t) ^ 2 ∂pm K e p := by
      have h3 : ∫ _t, (P.eval t₀) ^ 2 / 4 ∂pm K e p ≤ ∫ t, (P.eval t) ^ 2 ∂pm K e p := by
        refine integral_mono_ae (integrable_const _) (hint.mono_measure hle) ?_
        filter_upwards [pm_ae K e p] with t ht using hnear t ht
      rwa [integral_const, Measure.real, pm_univ, ENNReal.toReal_ofReal (by positivity), smul_eq_mul,
        mul_comm] at h3
    have h3 := h2.trans h1
    calc (P.eval t₀) ^ 2 = 8 * mm e * 2 ^ e * ((P.eval t₀) ^ 2 / 4 * ((1 / 2) ^ e / (2 * mm e))) := by
          rw [one_div_pow]; field_simp; ring
      _ ≤ _ := by gcongr

end Windows

/-! ## Bounds at all indices and at the high indices -/

section Estimates
open Polynomial Polynomial.Chebyshev MeasureTheory Real Finset

variable {K : ℕ} {x t r : ℝ}

/-- the localizing factor -/
noncomputable def GG (x : ℝ) : ℝ[X] := 1 - C (1 / 16) * (X - C x) ^ 2
lemma GG_eval (x t : ℝ) : (GG x).eval t = 1 - 1 / 16 * (t - x) ^ 2 := by simp [GG]
lemma GG_deg (x : ℝ) : (GG x).natDegree ≤ 2 := by
  unfold GG
  refine (natDegree_sub_le _ _).trans (max_le (by simp) ?_)
  refine (natDegree_C_mul_le _ _).trans ?_
  exact natDegree_pow_le_of_le 2 (natDegree_X_sub_C_le x)

lemma GG_pow_le_one (hx : |x| < 1) (ht : |t| ≤ 2) (L : ℕ) : ((GG x).eval t ^ L) ^ 2 ≤ 1 := by
  obtain ⟨h0, h1⟩ := g_mem hx ht
  rw [GG_eval]
  exact pow_le_one₀ (pow_nonneg h0 _) (pow_le_one₀ h0 h1)

lemma GG_pow_le (hx : |x| < 1) (ht : |t| ≤ 2) (hr : 0 < r) (htr : r ≤ |t - x|) (L : ℕ) :
    ((GG x).eval t ^ L) ^ 2 ≤ (1 - r ^ 2 / 16) ^ (2 * L) := by
  obtain ⟨h0, h1⟩ := g_mem hx ht
  rw [GG_eval, ← pow_mul, mul_comm L 2]
  refine pow_le_pow_left₀ h0 ?_ _
  have : r ^ 2 ≤ (t - x) ^ 2 := by rw [← sq_abs (t - x)]; exact pow_le_pow_left₀ hr.le htr 2
  linarith

lemma not_window (ht : t ∉ Set.Ioc (x - r) (x + r)) : r ≤ |t - x| := by
  by_contra h
  have := abs_lt.1 (not_le.1 h)
  exact ht ⟨by linarith, by linarith⟩

lemma natDegree_half (P : ℝ[X]) (c : ℝ) : (P.comp (C c * X)).natDegree ≤ P.natDegree := by
  refine natDegree_comp_le.trans ?_
  have : (C c * X).natDegree ≤ 1 := (natDegree_C_mul_le _ _).trans natDegree_X_le
  nlinarith

lemma Kp_bdd {n : ℕ} {y u : ℝ} (hy : |y| ≤ 1) (hu : |u| ≤ 1) : |(Kp n y).eval u| ≤ 2 * n := by
  rw [Kp, eval_finsetSum]
  calc _ ≤ ∑ i ∈ range n, |(C (wt i * (T ℝ i).eval y) * T ℝ i).eval u| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ range n, (2:ℝ) := by
        refine sum_le_sum fun i _ => ?_
        rw [eval_mul, eval_C, abs_mul, abs_mul, abs_of_pos (wt_pos i)]
        calc _ ≤ 2 * 1 * (1:ℝ) := by
              gcongr
              · exact wt_le i
              · exact abs_eval_T_real_le_one _ hy
              · exact abs_eval_T_real_le_one _ hu
          _ = _ := by ring
    _ = _ := by simp; ring

lemma outer_ae_lower (hK : 1 ≤ K) : ∀ᵐ t ∂outer K, 1 < |t| := by
  rw [outer, Measure.ae_sum_iff]
  refine fun j => (nu_ae K _).mono fun t ⟨p, ht⟩ => ?_
  have he := ee_pos hK j
  have h1 := cy_lower (mm (ee K j)) p
  have h2 := dd_le hK he
  have h3 : (0:ℝ) < mm (ee K j) := by exact_mod_cast mm_pos he
  have h4 := abs_sub_abs_le_abs_sub (cy (mm (ee K j)) p) t
  rw [abs_sub_comm] at h4
  have h5 : 1 / (4 * mm (ee K j) : ℝ) < 1 / (2 * mm (ee K j)) := by
    apply one_div_lt_one_div_of_lt <;> linarith
  linarith

/-- lower bound valid for every index, since `mu ≥ om` -/
lemma lam_all_low (hK : 1 ≤ K) {n : ℕ} (hn : 1 ≤ n) (x : ℝ) : (Kd n x)⁻¹ ≤ lam (mu K) n x := by
  refine le_lam hn fun P hP h1 => ?_
  have hk := Kd_one_le hn x
  have h2 := extremal hP x
  have h3 := om_le_mu (K := K) hK (f := fun t => (P.eval t) ^ 2) (by fun_prop) fun t => sq_nonneg _
  rw [h1, one_pow] at h2
  refine le_trans ?_ h3
  rwa [inv_le_iff_one_le_mul₀' (by linarith)]

/-- upper bound valid for every index, by the kernel of `[-2,2]` -/
lemma lam_all_up (hK : 1 ≤ K) (hx : |x| < 1) (hr : 0 < r) (h1 : -1 < x - r) (h2 : x + r < 1)
    {B : ℝ} (hB : ∀ t ∈ Set.Icc (x - r) (x + r), AA t ≤ B) {n l L : ℕ} (hl : 1 ≤ l)
    (hn : n = l + 2 * L) :
    lam (mu K) n x ≤ B * (Kd l (x / 2))⁻¹ + 3 * ((2 * l) ^ 2 * (1 - r ^ 2 / 16) ^ (2 * L)) := by
  have hk := Kd_one_le hl (x / 2)
  have hk0 : 0 < (Kd l (x / 2))⁻¹ := inv_pos.2 (by linarith)
  have hx2 : |x / 2| ≤ 1 := by rw [abs_div, abs_two]; linarith
  set ρ := (1 - r ^ 2 / 16) ^ (2 * L) with hρ
  set W : ℝ[X] := (Kp l (x / 2)).comp (C (1 / 2) * X) * C (Kd l (x / 2))⁻¹ with hW
  set R : ℝ[X] := W * (GG x) ^ L with hR
  have hWe : ∀ t, W.eval t = (Kp l (x / 2)).eval (t / 2) * (Kd l (x / 2))⁻¹ := fun t => by
    simp only [hW, eval_mul, eval_comp, eval_C, eval_X]; congr 2; ring
  have hWb : ∀ t, |t| ≤ 2 → (W.eval t) ^ 2 ≤ (2 * l) ^ 2 := fun t ht => by
    rw [← sq_abs, hWe, abs_mul, abs_of_pos hk0]
    refine pow_le_pow_left₀ (by positivity) ?_ 2
    calc _ ≤ (2 * l : ℝ) * 1 := by
          gcongr
          · exact Kp_bdd hx2 (by rw [abs_div, abs_two]; linarith)
          · exact inv_le_one_of_one_le₀ hk
      _ = _ := mul_one _
  have hdeg : R.degree < n := by
    have h3 : R.natDegree ≤ (l - 1) + 2 * L := by
      refine natDegree_mul_le_of_le ?_ ?_
      · exact (natDegree_mul_C_le _ _).trans ((natDegree_half _ _).trans (Kp_deg hl _))
      · have := natDegree_pow_le_of_le L (GG_deg x); rwa [mul_comm] at this
    refine lt_of_le_of_lt degree_le_natDegree ?_
    exact_mod_cast (show R.natDegree < n by omega)
  have hself : R.eval x = 1 := by
    rw [hR, eval_mul, eval_pow, hWe, Kp_eval_self, GG_eval]
    simp [mul_inv_cancel₀ (show Kd l (x / 2) ≠ 0 by linarith)]
  have hoff : ∀ t, |t| ≤ 2 → r ≤ |t - x| → (R.eval t) ^ 2 ≤ (2 * l) ^ 2 * ρ := fun t ht htr => by
    rw [hR, eval_mul, eval_pow, mul_pow]
    exact mul_le_mul (hWb t ht) (GG_pow_le hx ht hr htr L) (sq_nonneg _) (by positivity)
  refine (lam_le hdeg hself).trans ?_
  rw [integral_mu hK (by fun_prop)]
  have hin : ∫ t, (R.eval t) ^ 2 ∂om ≤ B * (Kd l (x / 2))⁻¹ + (2 * l) ^ 2 * ρ := by
    have hc0 : 0 ≤ (2 * l : ℝ) ^ 2 * ρ := by
      have := hoff (-2) (by simp) (by rw [abs_sub_comm]; exact le_abs.2 (Or.inl (by linarith)))
      exact (sq_nonneg _).trans this
    have hi : Integrable ((Set.Ioc (x - r) (x + r)).indicator fun t => (W.eval t) ^ 2) om :=
      (integrable_om (by fun_prop)).indicator measurableSet_Ioc
    calc _ ≤ ∫ t, ((Set.Ioc (x - r) (x + r)).indicator (fun t => (W.eval t) ^ 2) t + (2 * l) ^ 2 * ρ) ∂om := by
          refine integral_mono_ae (integrable_om (by fun_prop)) (hi.add (integrable_const _)) ?_
          filter_upwards [om_ae] with t ht
          have ht2 : |t| ≤ 2 := by linarith
          by_cases hw : t ∈ Set.Ioc (x - r) (x + r)
          · simp only [Set.indicator_of_mem hw]
            have : (R.eval t) ^ 2 ≤ (W.eval t) ^ 2 := by
              rw [hR, eval_mul, eval_pow, mul_pow]
              exact mul_le_of_le_one_right (sq_nonneg _) (GG_pow_le_one hx ht2 L)
            linarith
          · simp only [Set.indicator_of_notMem hw, zero_add]
            exact hoff t ht2 (not_window hw)
      _ = ∫ t, (Set.Ioc (x - r) (x + r)).indicator (fun t => (W.eval t) ^ 2) t ∂om + (2 * l) ^ 2 * ρ := by
          rw [integral_add hi (integrable_const _)]; simp
      _ ≤ _ := by
          gcongr
          refine (window_down h1 (by linarith) h2 (f := fun t => (W.eval t) ^ 2) (by fun_prop)
            (fun t => sq_nonneg _) hB).trans (le_of_eq ?_)
          congr 1
          have : ∀ u : ℝ, (W.eval (2 * u)) ^ 2 =
              ((Kd l (x / 2))⁻¹) ^ 2 * ((Kp l (x / 2)).eval u) ^ 2 := fun u => by
            rw [hWe, show 2 * u / 2 = u by ring]; ring
          simp_rw [this]
          rw [integral_const_mul, Kp_sq]
          have : Kd l (x / 2) ≠ 0 := by linarith
          field_simp
  have hout : ∫ t, (R.eval t) ^ 2 ∂outer K ≤ 2 * ((2 * l) ^ 2 * ρ) := by
    have hf := finite_outer hK
    have hb : ∀ᵐ t ∂outer K, ‖(R.eval t) ^ 2‖ ≤ (2 * l) ^ 2 * ρ := by
      filter_upwards [outer_ae hK, outer_ae_lower hK] with t ht ht1
      rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)]
      refine hoff t ht (not_window fun hw => ?_)
      exact absurd (abs_lt.2 ⟨by linarith [hw.1], by linarith [hw.2]⟩) (not_lt.2 ht1.le)
    have hc0 : 0 ≤ (2 * l : ℝ) ^ 2 * ρ := by
      have := hoff (-2) (by simp) (by rw [abs_sub_comm]; exact le_abs.2 (Or.inl (by linarith)))
      exact (sq_nonneg _).trans this
    have h3 := norm_integral_le_of_norm_le_const hb
    have h4 : (outer K).real Set.univ ≤ 2 := by
      have := ENNReal.toReal_mono (by simp) (outer_univ hK)
      simpa [Measure.real] using this
    calc _ ≤ (2 * l) ^ 2 * ρ * (outer K).real Set.univ := (le_abs_self _).trans h3
      _ ≤ (2 * l) ^ 2 * ρ * 2 := by gcongr
      _ = _ := by ring
  linarith

/-- high indices: between two stages the measure behaves like an arcsine law of `[-2,2]` -/
lemma lam_high (hK : 1 ≤ K) (j : ℕ) (hx : |x| < 1) (hr : 0 < r) (h1 : -1 < x - r) (h2 : x + r < 1)
    {B : ℝ} (hB0 : 0 < B) (hB : ∀ t ∈ Set.Icc (x - r) (x + r), B ≤ AA t) (L : ℕ) :
    (Kd (ee K j ^ 3 + 2 * L) (x / 2) *
      (B⁻¹ + 8 * mm (ee K j) * 2 ^ ee K j * (1 - r ^ 2 / 16) ^ (2 * L)))⁻¹ ≤
      lam (mu K) (ee K j ^ 3) x := by
  have he := ee_pos hK j
  set e := ee K j with hee
  have he3 : 1 ≤ e ^ 3 := Nat.one_le_pow _ _ he
  refine le_lam he3 fun P hP hPx => ?_
  have hk := Kd_one_le (show 1 ≤ e ^ 3 + 2 * L by omega) (x / 2)
  set ρ := (1 - r ^ 2 / 16) ^ (2 * L) with hρ
  have hρ0 : 0 ≤ ρ := by
    have h3 : r ≤ 1 := by linarith
    exact pow_nonneg (by nlinarith) _
  set I := ∫ t, (P.eval t) ^ 2 ∂mu K with hI
  have hI0 : 0 ≤ I := integral_nonneg fun t => sq_nonneg _
  set D : ℝ := 8 * mm e * 2 ^ e with hD
  have hD0 : 0 ≤ D := by positivity
  obtain ⟨t₀, ht₀, hmax⟩ := (isCompact_Icc (a := (-2:ℝ)) (b := 2)).exists_isMaxOn ⟨0, by simp⟩
    (f := fun t => |P.eval t|) (by fun_prop)
  have hmax' : ∀ t, |t| ≤ 2 → |P.eval t| ≤ |P.eval t₀| := fun t ht => hmax (abs_le.1 ht)
  have hM : P.eval t₀ ^ 2 ≤ D * I := sup_bound hK j hP (abs_le.2 ht₀) hmax'
  set Q : ℝ[X] := P * (GG x) ^ L with hQ
  have hQe : ∀ t, (Q.eval t) ^ 2 = (P.eval t) ^ 2 * ((GG x).eval t ^ L) ^ 2 := fun t => by
    rw [hQ, eval_mul, eval_pow, mul_pow]
  have hP0 : P ≠ 0 := by rintro rfl; simp at hPx
  have hdeg : (Q.comp (C 2 * X)).degree < (e ^ 3 + 2 * L : ℕ) := by
    have h3 : P.natDegree < e ^ 3 := (natDegree_lt_iff_degree_lt hP0).2 hP
    have h4 : Q.natDegree ≤ P.natDegree + 2 * L := by
      refine natDegree_mul_le_of_le le_rfl ?_
      have := natDegree_pow_le_of_le L (GG_deg x); rwa [mul_comm] at this
    refine lt_of_le_of_lt degree_le_natDegree ?_
    have h5 := (natDegree_half Q 2).trans h4
    exact_mod_cast (show (Q.comp (C 2 * X)).natDegree < e ^ 3 + 2 * L by omega)
  have hex := extremal hdeg (x / 2)
  have hcomp : ∀ u, (Q.comp (C 2 * X)).eval u = Q.eval (2 * u) := fun u => by simp
  simp_rw [hcomp] at hex
  rw [show 2 * (x / 2) = x by ring, hQe, hPx, GG_eval] at hex
  simp only [sub_self, one_pow, mul_one, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow,
    mul_zero, sub_zero] at hex
  have hi : Integrable ((Set.Ioc ((x - r) / 2) ((x + r) / 2)).indicator
      fun u => (Q.eval (2 * u)) ^ 2) om :=
    (integrable_om (by fun_prop)).indicator measurableSet_Ioc
  have hint : ∫ u, (Q.eval (2 * u)) ^ 2 ∂om ≤ I * (B⁻¹ + D * ρ) := by
    calc _ ≤ ∫ u, ((Set.Ioc ((x - r) / 2) ((x + r) / 2)).indicator
            (fun u => (Q.eval (2 * u)) ^ 2) u + D * I * ρ) ∂om := by
          refine integral_mono_ae (integrable_om (by fun_prop)) (hi.add (integrable_const _)) ?_
          filter_upwards [om_ae] with u hu
          have hu2 : |2 * u| ≤ 2 := by rw [abs_mul, abs_two]; linarith
          by_cases hw : u ∈ Set.Ioc ((x - r) / 2) ((x + r) / 2)
          · simp only [Set.indicator_of_mem hw]
            have : 0 ≤ D * I * ρ := by positivity
            linarith
          · simp only [Set.indicator_of_notMem hw, zero_add]
            have hw' : 2 * u ∉ Set.Ioc (x - r) (x + r) := fun h =>
              hw ⟨by linarith [h.1], by linarith [h.2]⟩
            rw [hQe]
            refine mul_le_mul ?_ (GG_pow_le hx hu2 hr (not_window hw') L) (sq_nonneg _) (by positivity)
            refine le_trans ?_ hM
            rw [← sq_abs, ← sq_abs (P.eval t₀)]
            exact pow_le_pow_left₀ (abs_nonneg _) (hmax' _ hu2) 2
      _ = ∫ u, (Set.Ioc ((x - r) / 2) ((x + r) / 2)).indicator
            (fun u => (Q.eval (2 * u)) ^ 2) u ∂om + D * I * ρ := by
          rw [integral_add hi (integrable_const _)]; simp
      _ ≤ B⁻¹ * I + D * I * ρ := by
          gcongr
          rw [le_inv_mul_iff₀ hB0]
          refine (window_up h1 (by linarith) h2 (f := fun t => (Q.eval t) ^ 2) (by fun_prop)
            (fun t => sq_nonneg _) hB).trans ?_
          refine le_trans ?_ (om_le_mu (K := K) hK (f := fun t => (P.eval t) ^ 2) (by fun_prop)
            fun t => sq_nonneg _)
          refine integral_mono_ae (integrable_om (by fun_prop)) (integrable_om (by fun_prop)) ?_
          filter_upwards [om_ae] with t ht
          rw [hQe]
          exact mul_le_of_le_one_right (sq_nonneg _) (GG_pow_le_one hx (by linarith) L)
      _ = _ := by ring
  have hpos : 0 < B⁻¹ + D * ρ := by positivity
  rw [inv_le_iff_one_le_mul₀' (by positivity)]
  calc (1:ℝ) ≤ _ := hex
    _ ≤ Kd (e ^ 3 + 2 * L) (x / 2) * (I * (B⁻¹ + D * ρ)) := by gcongr
    _ = _ := by ring

end Estimates

/-! ## Limits of the explicit bounds -/

section Limits
open MeasureTheory Real Finset Filter Topology

lemma Kd_ratio {y : ℝ} (hy : |y| < 1) : Tendsto (fun n : ℕ => Kd n y / n) atTop (𝓝 1) := by
  rw [tendsto_iff_norm_sub_tendsto_zero]
  refine squeeze_zero' (.of_forall fun n => norm_nonneg _) ?_
    (tendsto_const_div_atTop_nhds_zero_nat (1 / √(1 - y ^ 2)))
  filter_upwards [eventually_ge_atTop 1] with n hn
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  rw [Real.norm_eq_abs, show Kd n y / n - 1 = (Kd n y - n) / n by field_simp, abs_div, abs_of_pos hn']
  gcongr
  exact Kd_bound hn hy

lemma Kd_ratio_inv {y : ℝ} (hy : |y| < 1) : Tendsto (fun n : ℕ => (n:ℝ) * (Kd n y)⁻¹) atTop (𝓝 1) := by
  have h := (Kd_ratio hy).inv₀ one_ne_zero
  rw [inv_one] at h
  refine h.congr fun n => ?_
  rw [inv_div, div_eq_mul_inv]

lemma sqrt_atTop : Tendsto Nat.sqrt atTop atTop := by
  refine tendsto_atTop.2 fun b => ?_
  filter_upwards [eventually_ge_atTop (b * b)] with n hn using Nat.le_sqrt.2 hn

lemma sqrt_ratio : Tendsto (fun n : ℕ => (Nat.sqrt n : ℝ) / n) atTop (𝓝 0) := by
  have h : Tendsto (fun n : ℕ => (1:ℝ) / (Nat.sqrt n : ℝ)) atTop (𝓝 0) :=
    (tendsto_const_div_atTop_nhds_zero_nat (1:ℝ)).comp sqrt_atTop
  refine squeeze_zero' (.of_forall fun n => by positivity) ?_ h
  filter_upwards [eventually_ge_atTop 1] with n hn
  have h1 : 0 < Nat.sqrt n := Nat.sqrt_pos.2 hn
  have h2 : (Nat.sqrt n * Nat.sqrt n : ℝ) ≤ n := by exact_mod_cast Nat.sqrt_le n
  have h3 : (0:ℝ) < Nat.sqrt n := by exact_mod_cast h1
  rw [div_le_div_iff₀ (by exact_mod_cast hn) h3]; linarith

/-- the limit used for the upper bound at all indices -/
lemma lim_up {B ρ : ℝ} {F : ℕ → ℝ}
    (hy : Tendsto (fun n : ℕ => (n:ℝ) * (F n)⁻¹) atTop (𝓝 1)) (hρ0 : 0 < ρ) (hρ1 : ρ < 1) :
    Tendsto (fun n : ℕ => (n:ℝ) * (B * (F (n - 2 * Nat.sqrt n))⁻¹ +
      3 * ((2 * ((n - 2 * Nat.sqrt n : ℕ) : ℝ)) ^ 2 * ρ ^ (2 * Nat.sqrt n)))) atTop (𝓝 B) := by
  have hle : ∀ᶠ n : ℕ in atTop, 2 * Nat.sqrt n + 1 ≤ n ∧ Nat.sqrt n ≤ n - 2 * Nat.sqrt n := by
    filter_upwards [eventually_ge_atTop 16] with n hn
    have h1 : 4 ≤ Nat.sqrt n := Nat.le_sqrt.2 (by omega)
    have h2 := Nat.sqrt_le n
    constructor
    · nlinarith
    · have : 3 * Nat.sqrt n ≤ n := by nlinarith
      omega
  have hl : Tendsto (fun n : ℕ => n - 2 * Nat.sqrt n) atTop atTop :=
    tendsto_atTop_mono' _ (hle.mono fun n h => h.2) sqrt_atTop
  have h1 : Tendsto (fun n : ℕ => (((n - 2 * Nat.sqrt n : ℕ) : ℝ) / n)) atTop (𝓝 1) := by
    have h := (sqrt_ratio.const_mul 2).const_sub 1
    rw [mul_zero, sub_zero] at h
    refine h.congr' ?_
    filter_upwards [hle] with n hn
    have : (n:ℝ) ≠ 0 := by exact_mod_cast (by omega : n ≠ 0)
    rw [Nat.cast_sub (by omega)]; push_cast; field_simp
  have h2 : Tendsto (fun n : ℕ => (n:ℝ) * (F (n - 2 * Nat.sqrt n))⁻¹) atTop (𝓝 1) := by
    have h := (h1.inv₀ one_ne_zero).mul (hy.comp hl)
    rw [inv_one, one_mul] at h
    refine h.congr' ?_
    filter_upwards [hle] with n hn
    have h3 : ((n - 2 * Nat.sqrt n : ℕ) : ℝ) ≠ 0 := by exact_mod_cast (by omega)
    simp only [Function.comp]
    field_simp
  have h3 : Tendsto (fun n : ℕ => (n:ℝ) * (3 * ((2 * ((n - 2 * Nat.sqrt n : ℕ) : ℝ)) ^ 2 *
      ρ ^ (2 * Nat.sqrt n)))) atTop (𝓝 0) := by
    have hr : |ρ ^ 2| < 1 := by
      rw [abs_of_pos (by positivity)]; exact pow_lt_one₀ hρ0.le hρ1 two_ne_zero
    have h := ((tendsto_pow_const_mul_const_pow_of_abs_lt_one 6 hr).comp
      ((tendsto_add_atTop_nat 1).comp sqrt_atTop)).const_mul (12 * (ρ ^ 2)⁻¹)
    rw [mul_zero] at h
    refine squeeze_zero (fun n => by positivity) (fun n => ?_) h
    simp only [Function.comp]
    have h4 : (n:ℝ) ≤ (Nat.sqrt n + 1) ^ 2 := by
      have := (Nat.lt_succ_sqrt n).le
      rw [sq]; exact_mod_cast this
    have h5 : ((n - 2 * Nat.sqrt n : ℕ) : ℝ) ≤ n := by exact_mod_cast Nat.sub_le _ _
    calc _ = 12 * ((n:ℝ) * ((n - 2 * Nat.sqrt n : ℕ) : ℝ) ^ 2) * ρ ^ (2 * Nat.sqrt n) := by ring
      _ ≤ 12 * ((Nat.sqrt n + 1) ^ 2 * ((Nat.sqrt n + 1) ^ 2) ^ 2) * ρ ^ (2 * Nat.sqrt n) := by
          gcongr; exact h5.trans h4
      _ = _ := by push_cast; rw [pow_succ, pow_mul]; field_simp; ring
  have h := (h2.const_mul B).add h3
  rw [mul_one, add_zero] at h
  refine h.congr fun n => by ring

/-- the limit used at the high indices -/
lemma lim_high {B ρ : ℝ} {F : ℕ → ℝ}
    (hy : Tendsto (fun n : ℕ => (n:ℝ) * (F n)⁻¹) atTop (𝓝 1)) (hB : 0 < B) (hρ0 : 0 < ρ) (hρ1 : ρ < 1) :
    Tendsto (fun e : ℕ => ((e ^ 3 : ℕ) : ℝ) * (F (e ^ 3 + 2 * e ^ 2) *
      (B⁻¹ + 8 * mm e * 2 ^ e * ρ ^ (2 * e ^ 2)))⁻¹) atTop (𝓝 B) := by
  have hn : Tendsto (fun e : ℕ => e ^ 3 + 2 * e ^ 2) atTop atTop :=
    tendsto_atTop_mono (fun e => (Nat.le_self_pow three_ne_zero e).trans (Nat.le_add_right _ _))
      tendsto_id
  have h1 : Tendsto (fun e : ℕ => ((e ^ 3 : ℕ) : ℝ) / ((e ^ 3 + 2 * e ^ 2 : ℕ) : ℝ)) atTop (𝓝 1) := by
    have h := ((tendsto_const_div_atTop_nhds_zero_nat (2:ℝ)).const_add 1).inv₀ (by norm_num)
    rw [add_zero, inv_one] at h
    refine h.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with e he
    have : (0:ℝ) < e := by exact_mod_cast he
    push_cast; field_simp
  have h2 : Tendsto (fun e : ℕ => ((e ^ 3 : ℕ) : ℝ) * (F (e ^ 3 + 2 * e ^ 2))⁻¹) atTop (𝓝 1) := by
    have h := h1.mul (hy.comp hn)
    rw [one_mul] at h
    refine h.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with e he
    have h3 : ((e ^ 3 + 2 * e ^ 2 : ℕ) : ℝ) ≠ 0 := by
      have : 1 ≤ e ^ 3 := Nat.one_le_pow _ _ he
      exact_mod_cast (by omega : e ^ 3 + 2 * e ^ 2 ≠ 0)
    simp only [Function.comp]
    field_simp
  have h3 : Tendsto (fun e : ℕ => (8 * mm e * 2 ^ e * ρ ^ (2 * e ^ 2) : ℝ)) atTop (𝓝 0) := by
    have hz : Tendsto (fun e : ℕ => 2 * (ρ ^ 2) ^ e) atTop (𝓝 0) := by
      have := (tendsto_pow_atTop_nhds_zero_of_lt_one (sq_nonneg ρ)
        (pow_lt_one₀ hρ0.le hρ1 two_ne_zero)).const_mul 2
      rwa [mul_zero] at this
    have hg := (tendsto_pow_const_mul_const_pow_of_abs_lt_one 9
      (show |(1 / 2 : ℝ)| < 1 by norm_num [abs_of_pos])).const_mul 16
    rw [mul_zero] at hg
    refine squeeze_zero' (.of_forall fun e => by positivity) ?_ hg
    filter_upwards [hz.eventually_le_const (show (0:ℝ) < 1 / 2 by norm_num)] with e he
    calc _ = 16 * ((e:ℝ) ^ 9 * (2 * (ρ ^ 2) ^ e) ^ e) := by
          unfold mm; push_cast; rw [mul_pow, ← pow_mul, ← pow_mul]
          rw [show 2 * e ^ 2 = 2 * e * e by ring]; ring
      _ ≤ _ := by gcongr
  have h := h2.mul ((h3.const_add B⁻¹).inv₀ (by simpa using hB.ne'))
  rw [add_zero, inv_inv, one_mul] at h
  refine h.congr fun e => ?_
  rw [mul_inv, mul_assoc]

/-- the limit used at the low indices -/
lemma lim_low {κ M : ℝ} (hκ : 0 < κ) :
    Tendsto (fun N : ℕ => (N:ℝ) * ((κ * N - M)⁻¹ + 2 * (1 / 2) ^ (4 * N))) atTop (𝓝 κ⁻¹) := by
  have h1 : Tendsto (fun N : ℕ => (κ - M / N)⁻¹) atTop (𝓝 κ⁻¹) := by
    have h := ((tendsto_const_div_atTop_nhds_zero_nat M).const_sub κ)
    rw [sub_zero] at h
    exact h.inv₀ hκ.ne'
  have h2 : Tendsto (fun N : ℕ => 2 * ((N:ℝ) ^ 1 * (1 / 16 : ℝ) ^ N)) atTop (𝓝 0) := by
    have := (tendsto_pow_const_mul_const_pow_of_abs_lt_one 1
      (show |(1 / 16 : ℝ)| < 1 by norm_num [abs_of_pos])).const_mul 2
    rwa [mul_zero] at this
  have h := h1.add h2
  rw [add_zero] at h
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with N hN
  have hN' : (N:ℝ) ≠ 0 := by exact_mod_cast (by omega : N ≠ 0)
  rw [pow_mul, show ((1:ℝ) / 2) ^ 4 = 1 / 16 by norm_num, mul_add,
    show κ * N - M = N * (κ - M / N) by field_simp, mul_inv, mul_inv_cancel_left₀ hN']
  ring

lemma ee_atTop {K : ℕ} (hK : 1 ≤ K) : Tendsto (ee K) atTop atTop :=
  tendsto_atTop_mono (fun j => (Nat.le_add_left j 32).trans (ee_ge hK j)) tendsto_id

lemma NN_atTop {K : ℕ} (hK : 1 ≤ K) : Tendsto (fun j => NN K (ee K j)) atTop atTop :=
  tendsto_atTop_mono (fun j => NN_ge hK (ee_pos hK j)) (ee_atTop hK)

end Limits

/-! ## The divergence theorem -/

section Conclusion
open Polynomial MeasureTheory Real Finset Filter Topology

variable {K : ℕ} {x : ℝ}

lemma AA_cont (hx : |x| < 1) : ContinuousAt AA x := by
  have h := abs_lt.1 hx
  have h1 : (1:ℝ) - x ^ 2 ≠ 0 := by nlinarith
  have h2 : ContinuousAt (fun y : ℝ => (4 - y ^ 2) / (1 - y ^ 2)) x := by
    fun_prop (disch := exact h1)
  exact h2.sqrt

/-- a symmetric window inside `(-1,1)` on which a neighbourhood condition on `AA` holds -/
lemma window (hx : |x| < 1) {p : ℝ → Prop} (hp : ∀ᶠ y in 𝓝 (AA x), p y) :
    ∃ r, 0 < r ∧ -1 < x - r ∧ x + r < 1 ∧ ∀ t ∈ Set.Icc (x - r) (x + r), p (AA t) := by
  have h := abs_lt.1 hx
  obtain ⟨d, hd, hball⟩ := Metric.eventually_nhds_iff.1 ((AA_cont hx).eventually hp)
  refine ⟨min (d / 2) ((1 - |x|) / 2), lt_min (by linarith) (by linarith), ?_, ?_, fun t ht => hball ?_⟩
  · have := min_le_right (d / 2) ((1 - |x|) / 2); have := neg_abs_le x; linarith
  · have := min_le_right (d / 2) ((1 - |x|) / 2); have := le_abs_self x; linarith
  · have := min_le_left (d / 2) ((1 - |x|) / 2)
    rw [Real.dist_eq]
    exact lt_of_le_of_lt (abs_le.2 ⟨by linarith [ht.1], by linarith [ht.2]⟩) (by linarith : d / 2 < d)

/-- `n` times the Christoffel function -/
noncomputable def un (K : ℕ) (x : ℝ) (n : ℕ) : ℝ := n * lam (mu K) n x

lemma half_lt (hx : |x| < 1) : |x / 2| < 1 := by rw [abs_div, abs_two]; linarith

lemma rho_mem {r : ℝ} (hr : 0 < r) (h1 : -1 < x - r) (h2 : x + r < 1) :
    0 < 1 - r ^ 2 / 16 ∧ 1 - r ^ 2 / 16 < 1 := ⟨by nlinarith, by nlinarith [sq_pos_of_pos hr]⟩

lemma ev_low (hK : 1 ≤ K) (hx : |x| < 1) {v : ℝ} (hv : v < 1) : ∀ᶠ n in atTop, v < un K x n := by
  filter_upwards [(Kd_ratio_inv hx).eventually_const_lt hv, eventually_ge_atTop 1] with n hn h1
  exact hn.trans_le (mul_le_mul_of_nonneg_left (lam_all_low hK h1 x) (Nat.cast_nonneg n))

/-- The comparison kernels n ± M both give the same limiting normalization. -/
lemma shift_ratio (M : ℝ) :
    Tendsto (fun n : ℕ => (n:ℝ) * ((n:ℝ) + M)⁻¹) atTop (𝓝 1) := by
  have h := ((tendsto_const_div_atTop_nhds_zero_nat M).const_add 1).inv₀ (by norm_num)
  rw [add_zero, inv_one] at h
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with n hn
  have : (n:ℝ) ≠ 0 := by exact_mod_cast (by omega : n ≠ 0)
  rw [← div_self this, ← add_div, inv_div, div_eq_mul_inv]

/-- Bounding the kernel error on the half-interval costs at most two. -/
lemma half_error {n : ℕ} (hn : 1 ≤ n) (hx : |x| < 1) :
    |Kd n (x / 2) - n| ≤ 2 := by
  refine (Kd_bound hn (half_lt hx)).trans ?_
  have hx' := abs_lt.1 hx
  have h : (1:ℝ) / 2 ≤ √(1 - (x / 2) ^ 2) := by
    rw [Real.le_sqrt (by norm_num) (by nlinarith)]
    nlinarith
  rw [div_le_iff₀ (by linarith : 0 < √(1 - (x / 2) ^ 2))]
  linarith

/-- A window of half the radius works for all nearby centres. -/
lemma moving_window (hx : |x| < 1) {p : ℝ → Prop} (hp : ∀ᶠ y in 𝓝 (AA x), p y) :
    ∃ r, 0 < r ∧ -1 < x - r ∧ x + r < 1 ∧
      ∀ᶠ y in 𝓝 x, |y| < 1 ∧ -1 < y - r ∧ y + r < 1 ∧
        ∀ t ∈ Set.Icc (y - r) (y + r), p (AA t) := by
  obtain ⟨r, hr, h1, h2, h3⟩ := window hx hp
  refine ⟨r/2, by linarith, by linarith, by linarith, ?_⟩
  filter_upwards [Metric.ball_mem_nhds x (half_pos hr)] with y hy
  rw [Metric.mem_ball, Real.dist_eq, abs_lt] at hy
  refine ⟨abs_lt.2 ⟨by linarith, by linarith⟩, by linarith, by linarith, fun t ht => h3 t ?_⟩
  exact ⟨by linarith [ht.1], by linarith [ht.2]⟩

lemma compact_bound {S : Set ℝ} (hs : IsCompact S) (hi : S ⊆ Set.Ioo (-1) 1)
    {P : ℕ → ℝ → Prop}
    (h : ∀ x : ℝ, |x| < 1 → ∀ᶠ z in (atTop : Filter ℕ) ×ˢ 𝓝 x, P z.1 z.2) :
    ∀ᶠ n in atTop, ∀ y ∈ S, P n y := by
  have hev : ∀ᶠ z in (atTop : Filter ℕ) ×ˢ 𝓝ˢ S, P z.1 z.2 :=
    hs.mem_prod_nhdsSet_of_forall fun x hx => h x (abs_lt.2 (hi hx))
  exact hev.curry.mono fun _ hn => hn.self_of_nhdsSet

lemma local_up (hK : 1 ≤ K) (hx : |x| < 1) {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ z in (atTop : Filter ℕ) ×ˢ 𝓝 x, un K z.2 z.1 < AA z.2 + δ := by
  obtain ⟨B, hb, hb'⟩ := exists_between (show AA x < AA x + δ by linarith)
  obtain ⟨v, hv, hv'⟩ := exists_between hb'
  obtain ⟨r, hr, h1, h2, hw⟩ := moving_window hx (eventually_le_nhds hb)
  obtain ⟨h0, hρ⟩ := rho_mem hr h1 h2
  have ha := (AA_cont hx).eventually (lt_mem_nhds (show v - δ < AA x by linarith))
  have ht := (lim_up (B := B) (shift_ratio (-2)) h0 hρ).eventually_lt_const hv
  filter_upwards [((ht.and (eventually_ge_atTop 16)).prod_mk (hw.and ha))] with ⟨n,y⟩ hz
  rcases hz with ⟨⟨hn,h16⟩, ⟨hy,hy1,hy2,hbnd⟩,hyv⟩
  have h4 : 4 ≤ Nat.sqrt n := Nat.le_sqrt.2 (by omega)
  have h5 := Nat.sqrt_le n
  have h6 : 4 ≤ n - 2 * Nat.sqrt n := by
    have : 2 * Nat.sqrt n + 4 ≤ n := by nlinarith
    omega
  have hl : 1 ≤ n - 2 * Nat.sqrt n := by omega
  have hp : (0:ℝ) < ((n - 2 * Nat.sqrt n : ℕ) : ℝ) + -2 := by
    have : (4:ℝ) ≤ ((n - 2 * Nat.sqrt n : ℕ) : ℝ) := by exact_mod_cast h6
    linarith
  have hk : ((n - 2 * Nat.sqrt n : ℕ) : ℝ) + -2 ≤ Kd (n - 2 * Nat.sqrt n) (y / 2) :=
    by linarith [(abs_le.1 (half_error hl hy)).1]
  have hb0 := (AA_pos hx).trans hb
  change un K y n < AA y + δ
  change v - δ < AA y at hyv
  refine lt_trans (lt_of_le_of_lt ?_ hn) (by linarith)
  unfold un
  refine mul_le_mul_of_nonneg_left ((lam_all_up hK hy hr hy1 hy2 hbnd hl
    (L := Nat.sqrt n) (by omega)).trans ?_) (Nat.cast_nonneg _)
  exact add_le_add (mul_le_mul_of_nonneg_left (inv_anti₀ hp hk) hb0.le) le_rfl

lemma local_high (hK : 1 ≤ K) (hx : |x| < 1) {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ z in (atTop : Filter ℕ) ×ˢ 𝓝 x, AA z.2 - δ < un K z.2 (ee K z.1 ^ 3) := by
  obtain ⟨B, hb, hb'⟩ := exists_between (max_lt (show AA x - δ < AA x by linarith) (AA_pos hx))
  have hb0 := (le_max_right _ _).trans_lt hb
  obtain ⟨v, hv, hv'⟩ := exists_between ((le_max_left _ _).trans_lt hb)
  obtain ⟨r, hr, h1, h2, hw⟩ := moving_window hx (eventually_ge_nhds hb')
  obtain ⟨h0, hρ⟩ := rho_mem hr h1 h2
  have ha := (AA_cont hx).eventually (gt_mem_nhds (show AA x < v + δ by linarith))
  have ht := (ee_atTop hK).eventually ((lim_high (shift_ratio 2) hb0 h0 hρ).eventually_const_lt hv')
  filter_upwards [ht.prod_mk (hw.and ha)] with ⟨j,y⟩ hz
  rcases hz with ⟨hj, ⟨hy,hy1,hy2,hbnd⟩,hyv⟩
  change AA y - δ < un K y (ee K j ^ 3)
  change AA y < v + δ at hyv
  have hn : 1 ≤ ee K j ^ 3 + 2 * ee K j ^ 2 :=
    (Nat.one_le_pow _ _ (ee_pos hK j)).trans (Nat.le_add_right _ _)
  have hk := (abs_le.1 (half_error hn hy)).2
  have hk' : Kd (ee K j ^ 3 + 2 * ee K j ^ 2) (y / 2) ≤
      ((ee K j ^ 3 + 2 * ee K j ^ 2 : ℕ) : ℝ) + 2 := by linarith
  have hp : 0 < Kd (ee K j ^ 3 + 2 * ee K j ^ 2) (y / 2) :=
    zero_lt_one.trans_le (Kd_one_le hn _)
  refine lt_trans (show AA y - δ < v by linarith) (hj.trans_le ?_)
  unfold un
  refine mul_le_mul_of_nonneg_left (le_trans ?_ (lam_high hK j hy hr hy1 hy2 hb0 hbnd
    (ee K j ^ 2))) (Nat.cast_nonneg _)
  exact inv_anti₀ (by positivity) (mul_le_mul_of_nonneg_right hk' (by positivity))

lemma kernel_near (hx : |x| < 1) :
    ∃ M : ℝ, ∀ᶠ y in 𝓝 x, |y| < 1 ∧ 1 / √(1 - y ^ 2) ≤ M := by
  have hh := abs_lt.1 hx
  have h0 : 0 < √(1 - x ^ 2) := sqrt_pos.2 (by nlinarith)
  have hc : ContinuousAt (fun y : ℝ => 1 / √(1 - y ^ 2)) x := by
    fun_prop (disch := exact h0.ne')
  refine ⟨_, (continuous_abs.continuousAt.eventually (gt_mem_nhds hx)).and
    (hc.eventually (ge_mem_nhds (lt_add_one _)))⟩

lemma local_lower (hK : 1 ≤ K) (hx : |x| < 1) {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ z in (atTop : Filter ℕ) ×ˢ 𝓝 x, 1 - δ < un K z.2 z.1 := by
  obtain ⟨M, hm⟩ := kernel_near hx
  have ht := (shift_ratio M).eventually_const_lt (show 1 - δ < 1 by linarith)
  filter_upwards [(ht.and (eventually_ge_atTop 1)).prod_mk hm] with ⟨n,y⟩ hz
  rcases hz with ⟨⟨hn,hn1⟩,hy,hM⟩
  have h : Kd n y ≤ n + M := by linarith [(abs_le.1 (Kd_bound hn1 hy)).2]
  refine hn.trans_le (mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _))
  exact (inv_anti₀ (zero_lt_one.trans_le (Kd_one_le hn1 y)) h).trans (lam_all_low hK hn1 y)

lemma local_low (hK : 2 ≤ K) (hx : |x| < 1) {v : ℝ} (hv : (1 - 1 / (K:ℝ))⁻¹ < v) :
    ∀ᶠ z in (atTop : Filter ℕ) ×ˢ 𝓝 x, un K z.2 (NN K (ee K z.1)) < v := by
  have hK1 : 1 ≤ K := by omega
  have hK' : (2:ℝ) ≤ K := by exact_mod_cast hK
  have hκ : 0 < 1 - 1 / (K:ℝ) := by
    have : 1 / (K:ℝ) ≤ 1 / 2 := one_div_le_one_div_of_le (by norm_num) hK'
    linarith
  obtain ⟨M, hm⟩ := kernel_near hx
  have hev := (NN_atTop hK1).eventually ((lim_low (M := M) hκ).eventually_lt_const hv)
  have hbig := (NN_atTop hK1).eventually (eventually_ge_atTop (⌈(M + 1) / (1 - 1 / (K:ℝ))⌉₊))
  filter_upwards [(hev.and hbig).prod_mk hm] with ⟨j,y⟩ hz
  rcases hz with ⟨⟨h1, h2⟩, hy, hM⟩
  refine lt_of_le_of_lt (mul_le_mul_of_nonneg_left ((low_bound hK j hy).trans ?_) (Nat.cast_nonneg _)) h1
  have h3 : (M + 1) / (1 - 1 / (K:ℝ)) ≤ NN K (ee K j) := (Nat.le_ceil _).trans (by exact_mod_cast h2)
  rw [div_le_iff₀ hκ] at h3
  have h4 := abs_le.1 ((Kd_bound (ll_pos hK j) hy).trans hM)
  have h5 := UU_le hK1 j
  have h6 : (ll K j : ℝ) + UU K j = NN K (ee K j) := by exact_mod_cast ll_add hK j
  have h7 : (UU K j : ℝ) ≤ 1 / K * NN K (ee K j) := by
    rw [one_div, le_inv_mul_iff₀ (by linarith)]; exact h5
  have h8 : (1 - 1 / (K:ℝ)) * NN K (ee K j) - M ≤ Kd (ll K j) y := by nlinarith [h4.1]
  have h9 : 0 < (1 - 1 / (K:ℝ)) * NN K (ee K j) - M := by nlinarith
  gcongr

lemma ev_up (hK : 1 ≤ K) (hx : |x| < 1) {v : ℝ} (hv : AA x < v) : ∀ᶠ n in atTop, un K x n < v := by
  filter_upwards [(local_up hK hx (sub_pos.2 hv)).curry] with n hn
  simpa using hn.self_of_nhds

lemma fr_high (hK : 1 ≤ K) (hx : |x| < 1) {v : ℝ} (hv : v < AA x) : ∃ᶠ n in atTop, v < un K x n := by
  have hidx : Tendsto (fun j => ee K j ^ 3) atTop atTop :=
    tendsto_atTop_mono (fun j => Nat.le_self_pow three_ne_zero _) (ee_atTop hK)
  apply hidx.frequently
  apply Eventually.frequently
  filter_upwards [(local_high hK hx (sub_pos.2 hv)).curry] with j hj
  simpa using hj.self_of_nhds

lemma fr_low (hK : 2 ≤ K) (hx : |x| < 1) {v : ℝ} (hv : (1 - 1 / (K:ℝ))⁻¹ < v) :
    ∃ᶠ n in atTop, un K x n < v := by
  have hK1 : 1 ≤ K := by omega
  apply (NN_atTop hK1).frequently
  exact ((local_low hK hx hv).curry.mono fun _ hj => hj.self_of_nhds).frequently

lemma lam_nonneg (μ : Measure ℝ) (n : ℕ) (x : ℝ) : 0 ≤ lam μ n x :=
  Real.sInf_nonneg (by rintro _ ⟨P, -, -, rfl⟩; exact integral_nonneg fun t => sq_nonneg _)

lemma lam_anti {μ : Measure ℝ} {n : ℕ} (hn : 1 ≤ n) (x : ℝ) : lam μ (n + 1) x ≤ lam μ n x := by
  refine le_lam hn fun P hP h1 => lam_le (hP.trans ?_) h1
  exact_mod_cast n.lt_succ_self

/-- upward steps of `n λₙ` are small, so the limit points have no gap -/
lemma cluster (hK : 1 ≤ K) (hx : |x| < 1) {v w : ℝ} (hwv : w < v)
    (hw : ∃ᶠ n in atTop, un K x n < w) (hv : v < AA x) : MapClusterPt v atTop (un K x) := by
  rw [Metric.nhds_basis_ball.mapClusterPt_iff_frequently]
  intro δ hδ
  have hstep : ∀ᶠ n in atTop, un K x (n + 1) < un K x n + δ := by
    have h1 : Tendsto (fun n : ℕ => (AA x + 1) / (n:ℝ)) atTop (𝓝 0) :=
      tendsto_const_div_atTop_nhds_zero_nat _
    filter_upwards [h1.eventually_lt_const hδ, ev_up hK hx (lt_add_one (AA x)),
      eventually_ge_atTop 1] with n h2 h3 h4
    have hn : (0:ℝ) < n := by exact_mod_cast h4
    have h5 : lam (mu K) n x < δ := by
      refine lt_of_le_of_lt ?_ h2
      rw [le_div_iff₀ hn, mul_comm]; exact h3.le
    have h6 := mul_le_mul_of_nonneg_left (lam_anti (μ := mu K) h4 x) (Nat.cast_nonneg (α := ℝ) (n + 1))
    unfold un; push_cast at h6 ⊢; linarith
  rw [frequently_atTop]
  intro a
  obtain ⟨b, hb⟩ := eventually_atTop.1 hstep
  obtain ⟨n, hn, hnw⟩ := frequently_atTop.1 hw (max a b)
  obtain ⟨m, hm, hmv⟩ := frequently_atTop.1 (fr_high hK hx hv) n
  have hex : ∃ k, v ≤ un K x (n + k) := ⟨m - n, by rw [Nat.add_sub_cancel' hm]; exact hmv.le⟩
  classical
  have hs := Nat.find_spec hex
  rcases hk : Nat.find hex with _ | k
  · rw [hk] at hs; simp only [add_zero] at hs; linarith
  · have hlt := not_le.1 (Nat.find_min hex (m := k) (by omega))
    rw [hk] at hs
    have h7 := hb (n + k) (by have := le_max_right a b; omega)
    refine ⟨n + (k + 1), by have := le_max_left a b; omega, ?_⟩
    rw [Metric.mem_ball, Real.dist_eq, abs_lt]
    have h8 : un K x (n + (k + 1)) < un K x (n + k) + δ := h7
    constructor <;> linarith

lemma all_clusters (hK : 1 ≤ K) (hx : |x| < 1)
    (hs : limsup (un K x) atTop = AA x) (v : ℝ) :
    MapClusterPt v atTop (un K x) ↔ v ∈ Set.Icc (liminf (un K x) atTop) (AA x) := by
  have hu : IsBoundedUnder (· ≤ ·) atTop (un K x) :=
    isBoundedUnder_of_eventually_le ((ev_up hK hx (lt_add_one _)).mono fun n h => h.le)
  have hl : IsBoundedUnder (· ≥ ·) atTop (un K x) :=
    isBoundedUnder_of_eventually_ge ((ev_low hK hx zero_lt_one).mono fun n h => h.le)
  constructor
  · exact fun h => ⟨h.liminf_le hl, (h.le_limsup hu).trans hs.le⟩
  rintro ⟨h1, h2⟩
  rcases h1.eq_or_lt with he | he
  · rw [← he]
    exact MapClusterPt.liminf hu.isCoboundedUnder_ge hl
  rcases h2.eq_or_lt with hf | hf
  · rw [hf, ← hs]
    exact MapClusterPt.limsup hl.isCoboundedUnder_le hu
  obtain ⟨w, hw, hw'⟩ := exists_between he
  exact cluster hK hx hw' (frequently_lt_of_liminf_lt hu.isCoboundedUnder_ge hw) hf

lemma ae_mu (hK : 1 ≤ K) : ∀ᵐ t ∂mu K, t ∈ Set.Icc (-2:ℝ) 2 := by
  rw [mu, ae_add_measure_iff]
  exact ⟨om_ae.mono fun t ht => abs_le.1 (by linarith), (outer_ae hK).mono fun t ht => abs_le.1 ht⟩

lemma mu_inner (hK : 1 ≤ K) : (mu K).restrict (Set.Ioo (-1) 1) =
    (volume.restrict (Set.Ioo (-1:ℝ) 1)).withDensity (fun t => ENNReal.ofReal (1 / (π * √(1 - t ^ 2)))) := by
  have h0 : (outer K).restrict (Set.Ioo (-1) 1) = 0 := by
    rw [Measure.restrict_eq_zero, ← nonpos_iff_eq_zero]
    refine (measure_mono_null (fun t ht => ?_) (ae_iff.1 (outer_ae_lower hK))).le
    exact not_lt.2 (abs_lt.2 ht).le
  rw [mu, Measure.restrict_add, h0, add_zero, om, Measure.restrict_smul,
    Polynomial.Chebyshev.measureT, Measure.restrict_restrict measurableSet_Ioo,
    Set.inter_eq_left.2 Set.Ioo_subset_Ioc_self, restrict_withDensity measurableSet_Ioo]
  have hfun : (fun t : ℝ => ENNReal.ofNNReal (NNReal.mk (√(1 - t ^ 2)⁻¹) (by positivity))) =
      fun t => ENNReal.ofReal √(1 - t ^ 2)⁻¹ := by
    funext t; exact (ENNReal.ofReal_eq_coe_nnreal (by positivity)).symm
  rw [hfun, ← withDensity_smul _ (by fun_prop)]
  congr 1
  funext t
  simp only [Pi.smul_apply, smul_eq_mul]
  rw [← ENNReal.ofReal_mul (by positivity)]
  congr 1
  rw [sqrt_inv, one_div, mul_inv]

lemma mu_ball (hK : 1 ≤ K) {t : ℝ} (ht : t ∈ Set.Icc (-2:ℝ) 2) {r : ℝ} (hr : 0 < r) :
    0 < mu K (Metric.ball t r) := by
  by_cases h : |t| < 1
  · have h1 : (mu K).restrict (Set.Ioo (-1) 1) (Metric.ball t r) ≤ mu K (Metric.ball t r) :=
      Measure.restrict_apply_le _ _
    refine lt_of_lt_of_le ?_ h1
    rw [mu_inner hK, pos_iff_ne_zero, Ne, withDensity_apply_eq_zero (by fun_prop),
      Measure.restrict_apply' measurableSet_Ioo]
    have hsub : Metric.ball t r ∩ Set.Ioo (-1) 1 ⊆
        ({s | ENNReal.ofReal (1 / (π * √(1 - s ^ 2))) ≠ 0} ∩ Metric.ball t r) ∩ Set.Ioo (-1) 1 := by
      rintro s ⟨hs1, hs2⟩
      refine ⟨⟨?_, hs1⟩, hs2⟩
      have : 0 < √(1 - s ^ 2) := sqrt_pos.2 (by nlinarith [hs2.1, hs2.2])
      simp only [Set.mem_ofPred_eq, ne_eq, ENNReal.ofReal_eq_zero, not_le]
      positivity
    intro h0
    have h2 := measure_mono_null hsub h0
    have h3 : IsOpen (Metric.ball t r ∩ Set.Ioo (-1:ℝ) 1) := Metric.isOpen_ball.inter isOpen_Ioo
    exact (h3.measure_pos volume ⟨t, Metric.mem_ball_self hr, abs_lt.1 h⟩).ne' h2
  · have ht2 := abs_le.2 ht
    obtain ⟨j, hj⟩ : ∃ j : ℕ, 1 / ((j:ℝ) + 1) < r := exists_nat_one_div_lt hr
    have he := ee_pos hK j
    have hm := mm_pos he
    have hm' : (0:ℝ) < mm (ee K j) := by exact_mod_cast hm
    obtain ⟨p, hp⟩ := centre_near hm (not_lt.1 h) ht2
    have hd := dd_le hK he
    have hmj : ((j:ℝ) + 1) ≤ mm (ee K j) := by
      have h1 := ee_ge hK j
      have h2 : ee K j ≤ ee K j ^ 9 := Nat.le_self_pow (by norm_num) _
      have : j + 1 ≤ mm (ee K j) := by unfold mm; omega
      exact_mod_cast this
    have hsub : {s | |s - cy (mm (ee K j)) p| ≤ dd K (ee K j)} ⊆ Metric.ball t r := by
      intro s hs
      rw [Metric.mem_ball, Real.dist_eq]
      have h1 : |s - t| ≤ |s - cy (mm (ee K j)) p| + |t - cy (mm (ee K j)) p| := by
        rw [abs_sub_comm t]; exact abs_sub_le _ _ _
      have h2 : 1 / (2 * mm (ee K j) : ℝ) + 1 / (4 * mm (ee K j)) = 3 / 4 * (1 / mm (ee K j)) := by
        field_simp; norm_num
      have h3 : 1 / (mm (ee K j) : ℝ) ≤ 1 / ((j:ℝ) + 1) :=
        one_div_le_one_div_of_le (by positivity) hmj
      have h4 : 0 < 1 / (mm (ee K j) : ℝ) := by positivity
      have hs' : |s - cy (mm (ee K j)) p| ≤ dd K (ee K j) := hs
      linarith
    have hle : pm K (ee K j) p ≤ mu K :=
      (Measure.le_sum (pm K (ee K j)) p).trans <| (Measure.le_sum (fun j => nu K (ee K j)) j).trans <|
        Measure.le_add_left le_rfl
    have hfull : pm K (ee K j) p (Metric.ball t r) = pm K (ee K j) p Set.univ := by
      refine measure_congr ?_
      filter_upwards [pm_ae K (ee K j) p] with s hs
      exact propext ⟨fun _ => trivial, fun _ => hsub hs⟩
    refine lt_of_lt_of_le ?_ (hle _)
    rw [hfull, pm_univ]
    exact ENNReal.ofReal_pos.2 (by positivity)

/-- **The divergence theorem.** -/
theorem christoffel_oscillation {ε : ℝ} (hε : 0 < ε) :
    ∃ (μ : Measure ℝ) (H N : ℕ → ℕ), IsFiniteMeasure μ ∧ μ ≪ volume ∧
      Tendsto H atTop atTop ∧ Tendsto N atTop atTop ∧
      (∀ᵐ t ∂μ, t ∈ Set.Icc (-2:ℝ) 2) ∧
      (∀ t ∈ Set.Icc (-2:ℝ) 2, ∀ r > 0, 0 < μ (Metric.ball t r)) ∧
      μ.restrict (Set.Ioo (-1) 1) = (volume.restrict (Set.Ioo (-1:ℝ) 1)).withDensity
        (fun t => ENNReal.ofReal (1 / (π * √(1 - t ^ 2)))) ∧
      (∀ S : Set ℝ, IsCompact S → S ⊆ Set.Ioo (-1) 1 → ∀ δ : ℝ, 0 < δ →
        (∀ᶠ n : ℕ in atTop, ∀ x ∈ S, 1 - δ < n * lam μ n x ∧ n * lam μ n x < AA x + δ) ∧
        (∀ᶠ j in atTop, ∀ x ∈ S, |H j * lam μ (H j) x - AA x| < δ) ∧
        (∀ᶠ j in atTop, ∀ x ∈ S, N j * lam μ (N j) x < 1 + ε)) ∧
      ∀ x ∈ Set.Ioo (-1:ℝ) 1,
        limsup (fun n : ℕ => n * lam μ n x) atTop = √((4 - x ^ 2) / (1 - x ^ 2)) ∧
        1 ≤ liminf (fun n : ℕ => n * lam μ n x) atTop ∧
        liminf (fun n : ℕ => n * lam μ n x) atTop ≤ 1 + ε ∧
        (∀ v, MapClusterPt v atTop (fun n : ℕ => n * lam μ n x) ↔
          v ∈ Set.Icc (liminf (fun n : ℕ => n * lam μ n x) atTop) √((4 - x ^ 2) / (1 - x ^ 2))) := by
  obtain ⟨k, hk⟩ := exists_nat_gt (1 / ε)
  have hk0 : 0 < (k:ℝ) := (by positivity : 0 < 1 / ε).trans hk
  have hk1 : 1 ≤ k := by exact_mod_cast hk0
  set K := k + 1 with hKdef
  have hK : 2 ≤ K := by omega
  have hK1 : 1 ≤ K := by omega
  have hc : (1 - 1 / (K:ℝ))⁻¹ < 1 + ε := by
    have h1 : (1 - 1 / (K:ℝ))⁻¹ = 1 + 1 / k := by
      have hk2 : (k:ℝ) ≠ 0 := hk0.ne'
      have hk3 : (k:ℝ) + 1 ≠ 0 := by positivity
      have h2 : 1 - 1 / ((k:ℝ) + 1) = k / (k + 1) := by field_simp; ring
      rw [hKdef]; push_cast; rw [h2, inv_div, add_div, div_self hk2]
    rw [h1]
    have : 1 / (k:ℝ) < ε := by rw [div_lt_comm₀ hk0 hε]; exact hk
    linarith
  have hidx : Tendsto (fun j => ee K j ^ 3) atTop atTop :=
    tendsto_atTop_mono (fun j => Nat.le_self_pow three_ne_zero _) (ee_atTop hK1)
  refine ⟨mu K, fun j => ee K j ^ 3, fun j => NN K (ee K j), finite_mu hK1, mu_ac K,
    hidx, NN_atTop hK1, ae_mu hK1, fun t ht r hr => mu_ball hK1 ht hr, mu_inner hK1,
    ?_, fun x hx => ?_⟩
  · intro S hs hi δ hd
    have hup := compact_bound hs hi (P := fun n y => un K y n < AA y + δ)
      (fun _ hx => local_up hK1 hx hd)
    have hlo := compact_bound hs hi (P := fun n y => 1 - δ < un K y n)
      (fun _ hx => local_lower hK1 hx hd)
    have hhi := compact_bound hs hi (P := fun j y => AA y - δ < un K y (ee K j ^ 3))
      (fun _ hx => local_high hK1 hx hd)
    refine ⟨?_, ?_, compact_bound hs hi (P := fun j y => un K y (NN K (ee K j)) < 1 + ε)
      (fun _ hx => local_low hK hx hc)⟩
    · filter_upwards [hlo, hup] with n hn hu
      exact fun y hy => ⟨hn y hy, hu y hy⟩
    · filter_upwards [hhi, hidx.eventually hup] with j hj hu
      intro y hy
      change |un K y (ee K j ^ 3) - AA y| < δ
      have h1 : AA y - δ < un K y (ee K j ^ 3) := hj y hy
      have h2 : un K y (ee K j ^ 3) < AA y + δ := hu y hy
      rw [abs_lt]
      constructor <;> linarith
  have hx' : |x| < 1 := abs_lt.2 hx
  have hbu : IsBoundedUnder (· ≤ ·) atTop (un K x) :=
    isBoundedUnder_of_eventually_le ((ev_up hK1 hx' (lt_add_one _)).mono fun n h => h.le)
  have hbl : IsBoundedUnder (· ≥ ·) atTop (un K x) :=
    isBoundedUnder_of_eventually_ge ((ev_low hK1 hx' zero_lt_one).mono fun n h => h.le)
  have hs : limsup (un K x) atTop = AA x := by
    apply le_antisymm
    · exact le_of_forall_gt_imp_ge_of_dense fun v hv =>
        limsup_le_of_le hbl.isCoboundedUnder_le ((ev_up hK1 hx' hv).mono fun n h => h.le)
    · exact le_of_forall_lt_imp_le_of_dense fun v hv =>
        le_limsup_of_frequently_le ((fr_high hK1 hx' hv).mono fun n h => h.le) hbu
  refine ⟨hs, ?_, ?_, all_clusters hK1 hx' hs⟩
  · exact le_of_forall_lt_imp_le_of_dense fun v hv =>
      le_liminf_of_le hbu.isCoboundedUnder_ge ((ev_low hK1 hx' hv).mono fun n h => h.le)
  · exact liminf_le_of_frequently_le ((fr_low hK hx' hc).mono fun n h => h.le) hbl

/-- In particular `n λₙ(x)` has no limit at any point of `(-1,1)`. -/
theorem christoffel_diverges :
    ∃ μ : Measure ℝ, IsFiniteMeasure μ ∧ μ ≪ volume ∧
      ∀ x ∈ Set.Ioo (-1:ℝ) 1, ¬ ∃ l : ℝ, Tendsto (fun n : ℕ => n * lam μ n x) atTop (𝓝 l) := by
  obtain ⟨μ, -, -, h1, h2, -, -, -, -, -, -, h⟩ := christoffel_oscillation (show (0:ℝ) < 1 / 2 by norm_num)
  refine ⟨μ, h1, h2, fun x hx ⟨l, hl⟩ => ?_⟩
  obtain ⟨h3, -, h4, -⟩ := h x hx
  have h5 := two_le_AA (abs_lt.2 hx)
  rw [hl.limsup_eq] at h3; rw [hl.liminf_eq] at h4
  unfold AA at h5; linarith

end Conclusion

end Boussinesq.Christoffel
