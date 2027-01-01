import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic

/-!
Research notes for Lotfi Hermi. Lemma 4.3 of tex/eigenvalue-mean-shifts.tex.

`geometric_cap` bounds the weighted intersection of two caps on S⁴ of height 3/5 by 1/40 + 9t²/8, where t is
the inner product of the centers. It is Codex's rational certificate with 39 × 30 cells, together
with the monotonicity and the integral estimates that connect it with the integral. The formula
for `κ` as an integral over the first coordinate is the definition. Lean's kernel checks the cells.
-/
open Real intervalIntegral MeasureTheory
namespace Cap

/-- Upper tail of one coordinate of a uniform point of S³. -/
noncomputable def T (q : ℝ) : ℝ := 2/π*∫ u in q..1, √(1-u^2)
noncomputable def arg (t v : ℝ) : ℝ := (3/5-t*v)/√((1-t^2)*(1-v^2))
noncomputable def weight (v : ℝ) : ℝ := (v-3/5)^2*(1-v^2)
noncomputable def κ (t : ℝ) : ℝ := (46875/184)*∫ v in (3/5)..1, weight v*T (arg t v)

theorem sc : Continuous fun u : ℝ => √(1-u^2) := by fun_prop
theorem ii (a b : ℝ) : IntervalIntegrable (fun u : ℝ => √(1-u^2)) volume a b :=
  sc.intervalIntegrable a b

theorem T_cont : Continuous T := by
  have h := intervalIntegral.continuous_primitive (μ := volume) (fun a b => ii a b) 1
  have e : T = fun q => 2/π*-(∫ u in (1:ℝ)..q, √(1-u^2)) := by
    ext q; rw [T, integral_symm]
  rw [e]; exact (h.neg).const_mul _

theorem T_anti : Antitone T := by
  intro a b h
  unfold T
  have := integral_add_adjacent_intervals (ii a b) (ii b 1)
  have p : 0 ≤ ∫ u in a..b, √(1-u^2) := integral_nonneg h fun u _ => sqrt_nonneg _
  gcongr
  linarith

theorem T_neg_one : T (-1) = 1 := by
  unfold T; rw [integral_sqrt_one_sub_sq]; field_simp

theorem T_zero : T 0 = 1/2 := by
  have h := integral_add_adjacent_intervals (ii (-1) 0) (ii 0 1)
  have n : ∫ s in (-1:ℝ)..0, √(1-s^2) = ∫ s in (0:ℝ)..1, √(1-s^2) := by
    have := integral_comp_neg (a := 0) (b := 1) (fun s : ℝ => √(1-s^2))
    simpa using this.symm
  rw [integral_sqrt_one_sub_sq, n] at h
  have : ∫ s in (0:ℝ)..1, √(1-s^2) = π/4 := by linarith
  unfold T; rw [this]; field_simp; norm_num

theorem T_one : T 1 = 0 := by simp [T]

theorem T_le_one (q : ℝ) : T q ≤ 1 := by
  rcases le_total (-1) q with h | h
  · exact (T_anti h).trans T_neg_one.le
  · have z : ∫ u in q..(-1), √(1-u^2) = 0 := by
      rw [integral_congr (g := fun _ => (0:ℝ))]
      · simp
      · intro u hu
        rw [Set.uIcc_of_le h] at hu
        exact sqrt_eq_zero_of_nonpos (by nlinarith [hu.2])
    have := integral_add_adjacent_intervals (ii q (-1)) (ii (-1) 1)
    rw [z, zero_add] at this
    have e : T q = T (-1) := by unfold T; rw [this]
    rw [e, T_neg_one]

theorem T_nonneg (q : ℝ) : 0 ≤ T q := by
  rcases le_total q 1 with h | h
  · exact T_one ▸ T_anti h
  · have z : ∫ u in q..1, √(1-u^2) = 0 := by
      rw [integral_congr (g := fun _ => (0:ℝ))]
      · simp
      · intro u hu
        rw [Set.uIcc_of_ge h] at hu
        exact sqrt_eq_zero_of_nonpos (by nlinarith [hu.1])
    unfold T; rw [z, mul_zero]

def G {K : Type*} [Field K] (u : K) : K := u-u^3/6-u^5/40

theorem dens {u : ℝ} (h0 : -1 ≤ u) (h1 : u ≤ 1) :
    2/π*√(1-u^2) ≤ 100/157*(1-u^2/2-u^4/8) := by
  have u2 : u^2 ≤ 1 := by nlinarith
  have u4 : u^4 ≤ 1 := by nlinarith [sq_nonneg (u^2)]
  have a : √(1-u^2) ≤ 1-u^2/2-u^4/8 := by
    rw [sqrt_le_left (by linarith)]
    have : (1-u^2/2-u^4/8)^2-(1-u^2) = (u^2)^3/8+(u^2)^4/64 := by ring
    have : 0 ≤ (u^2)^3/8+(u^2)^4/64 := by positivity
    linarith
  have b : 2/π ≤ 100/157 := by
    rw [div_le_div_iff₀ pi_pos (by norm_num)]; linarith [pi_gt_d6]
  exact mul_le_mul b a (sqrt_nonneg _) (by norm_num)

theorem piece {a b : ℝ} (h0 : -1 ≤ a) (h : a ≤ b) (h1 : b ≤ 1) :
    2/π*(∫ u in a..b, √(1-u^2)) ≤ 100/157*(G b-G a) := by
  have e : ∫ u in a..b, 100/157*(1-u^2/2-u^4/8) = 100/157*(G b-G a) := by
    have d : ∀ u ∈ Set.uIcc a b, HasDerivAt (fun x : ℝ => 100/157*G x) (100/157*(1-u^2/2-u^4/8)) u := by
      intro u _
      have := (((hasDerivAt_id u).sub ((hasDerivAt_pow 3 u).div_const 6)).sub
        ((hasDerivAt_pow 5 u).div_const 40)).const_mul (100/157)
      refine (this.congr_deriv ?_).congr_of_eventuallyEq
        (Filter.Eventually.of_forall fun x => by simp [G])
      push_cast; ring
    rw [integral_eq_sub_of_hasDerivAt d (Continuous.intervalIntegrable (by fun_prop) _ _)]
    ring
  rw [← e, ← intervalIntegral.integral_const_mul]
  exact integral_mono_on h ((ii a b).const_mul _) (Continuous.intervalIntegrable (by fun_prop) _ _)
    fun u hu => dens (h0.trans hu.1) (hu.2.trans h1)

/-- Rational upper bound for the tail. -/
def surv (q : ℚ) : ℚ :=
  if 1 ≤ q then 0 else if q ≤ -1 then 1
  else if q < 0 then min 1 (1/2-100/157*G q) else min (1/2) (100/157*(G 1-G q))

theorem T_le_surv (q : ℚ) : T q ≤ (surv q : ℝ) := by
  unfold surv
  split_ifs with h1 h2 h3
  · have : (1:ℝ) ≤ q := by exact_mod_cast h1
    simpa [T_one] using T_anti this
  · simpa using T_le_one (q:ℝ)
  · have a : (-1:ℝ) ≤ q := by exact_mod_cast (not_le.mp h2).le
    have b : (q:ℝ) ≤ 0 := by exact_mod_cast h3.le
    push_cast
    refine le_min (T_le_one _) ?_
    have p := piece a b zero_le_one
    have s := integral_add_adjacent_intervals (ii q 0) (ii 0 1)
    have z := T_zero
    unfold T at z ⊢
    rw [← s, mul_add, z]
    have g : (G (0:ℝ)) = 0 := by simp [G]
    have g2 : ((G q : ℚ) : ℝ) = G (q:ℝ) := by unfold G; push_cast; ring
    rw [g] at p; rw [g2]; linarith
  · have a : (0:ℝ) ≤ q := by exact_mod_cast not_lt.mp h3
    have b : (q:ℝ) ≤ 1 := by exact_mod_cast (not_le.mp h1).le
    push_cast
    refine le_min (by have := T_anti a; rw [T_zero] at this; simpa using this) ?_
    have g1 : ((G 1 : ℚ) : ℝ) = G (1:ℝ) := by unfold G; push_cast; ring
    have g2 : ((G q : ℚ) : ℝ) = G (q:ℝ) := by unfold G; push_cast; ring
    rw [g1, g2]
    exact piece (by linarith) b le_rfl

/-- The argument decreases in t. -/
theorem arg_anti {t s v : ℝ} (ht : -1 < t) (h : t ≤ s) (hs : s < 1) (hv : 3/5 ≤ v) (hv1 : v < 1) :
    arg s v ≤ arg t v := by
  have a0 : 0 < 1-t^2 := by nlinarith
  have b0 : 0 < 1-s^2 := by nlinarith
  have w0 : 0 < 1-v^2 := by nlinarith
  unfold arg
  rw [sqrt_mul a0.le, sqrt_mul b0.le, div_le_div_iff₀ (by positivity) (by positivity)]
  set a := √(1-t^2)
  set b := √(1-s^2)
  have ha : 0 < a := sqrt_pos.mpr a0
  have hb : 0 < b := sqrt_pos.mpr b0
  have a2 : a^2 = 1-t^2 := sq_sqrt a0.le
  have b2 : b^2 = 1-s^2 := sq_sqrt b0.le
  have p1 : a*(1-s) ≤ b*(1-t) := by
    refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero (mul_nonneg hb.le (by linarith)) ?_
    rw [mul_pow, mul_pow, a2, b2]
    have : (1-s^2)*(1-t)^2-(1-t^2)*(1-s)^2 = 2*(1-s)*(1-t)*(s-t) := by ring
    have : 0 ≤ 2*(1-s)*(1-t)*(s-t) :=
      mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
    linarith
  have p2 : t*b ≤ s*a := by
    rcases le_total 0 t with h0 | h0
    · refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero (mul_nonneg (h0.trans h) ha.le) ?_
      rw [mul_pow, mul_pow, a2, b2]; nlinarith
    · rcases le_total 0 s with h1 | h1
      · nlinarith [mul_nonneg h1 ha.le, mul_nonneg (neg_nonneg.mpr h0) hb.le]
      · have : (-s)*a ≤ (-t)*b := by
          refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero (mul_nonneg (by linarith) hb.le) ?_
          rw [mul_pow, mul_pow, a2, b2]; nlinarith
        linarith
  have : (3/5-s*v)*a ≤ (3/5-t*v)*b := by nlinarith [mul_nonneg (sub_nonneg.mpr hv) (sub_nonneg.mpr p2)]
  nlinarith [mul_le_mul_of_nonneg_right this (sqrt_nonneg (1-v^2))]

def V (j : ℕ) : ℚ := (45+j)/75
def num (i j : ℕ) : ℚ := 3/5-(i/40:ℚ)*V (j+1)
/-- A candidate for a lower bound of the argument. Nothing depends on how it is found. -/
def cand (i j : ℕ) : ℚ :=
  let n : ℤ := 1800-i*(46+j)
  if 0 ≤ n then ((1000*n/(Nat.sqrt ((1600-i^2)*(5625-(45+j)^2))+1) : ℤ) : ℚ)/1000
  else -(((1000*(-n)/(Nat.sqrt ((1600-i^2)*(5625-(46+j)^2))) : ℤ) : ℚ)+1)/1000
def good (i j : ℕ) : Prop :=
  (0 ≤ num i j ∧ 0 ≤ cand i j ∧ cand i j^2*((1-(i/40:ℚ)^2)*(1-V j^2)) ≤ num i j^2) ∨
  (num i j < 0 ∧ cand i j ≤ 0 ∧ num i j^2 ≤ cand i j^2*((1-(i/40:ℚ)^2)*(1-V (j+1)^2)))
instance (i j : ℕ) : Decidable (good i j) := by unfold good; infer_instance
def prob (i j : ℕ) : ℚ := if good i j then surv (cand i j) else 1

theorem cell {i j : ℕ} (hi : i < 40) {v : ℝ} (h1 : (V j:ℝ) ≤ v) (h2 : v ≤ V (j+1))
    (hv : v < 1) : T (arg (i/40) v) ≤ (prob i j : ℝ) := by
  unfold prob
  split_ifs with g
  swap
  · simpa using T_le_one _
  refine (T_anti ?_).trans (T_le_surv _)
  have i0 : (0:ℝ) ≤ i/40 := by positivity
  have i1 : (i:ℝ)/40 < 1 := by
    rw [div_lt_one (by norm_num)]; exact_mod_cast hi
  have V0 : (0:ℝ) ≤ V j := by unfold V; push_cast; positivity
  have v0 : 0 ≤ v := V0.trans h1
  set t : ℝ := i/40 with ht
  have A : 0 < 1-t^2 := by nlinarith
  have W : 0 < 1-v^2 := by nlinarith
  have nn : (num i j : ℝ) ≤ 3/5-t*v := by
    unfold num; push_cast; rw [← ht]; nlinarith [mul_le_mul_of_nonneg_left h2 i0]
  have R : 0 < √((1-t^2)*(1-v^2)) := by positivity
  have R2 := sq_sqrt (mul_pos A W).le
  unfold arg
  rw [le_div_iff₀ R]
  rcases g with ⟨g1, g2, g3⟩ | ⟨g1, g2, g3⟩
  · have g1 : (0:ℝ) ≤ num i j := by exact_mod_cast g1
    have g2 : (0:ℝ) ≤ cand i j := by exact_mod_cast g2
    have g3 : (cand i j:ℝ)^2*((1-t^2)*(1-(V j:ℝ)^2)) ≤ (num i j:ℝ)^2 := by
      have := (Rat.cast_le (K := ℝ)).mpr g3
      push_cast at this; rw [ht]; exact this
    refine le_trans ?_ nn
    refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero g1 ?_
    rw [mul_pow, R2]
    refine le_trans ?_ g3
    gcongr
  · have g1 : (num i j:ℝ) < 0 := by exact_mod_cast g1
    have g2 : (cand i j:ℝ) ≤ 0 := by exact_mod_cast g2
    have g3 : (num i j:ℝ)^2 ≤ (cand i j:ℝ)^2*((1-t^2)*(1-(V (j+1):ℝ)^2)) := by
      have := (Rat.cast_le (K := ℝ)).mpr g3
      push_cast at this; rw [ht]; exact this
    refine le_trans ?_ nn
    have : -(num i j:ℝ) ≤ -(cand i j:ℝ)*√((1-t^2)*(1-v^2)) := by
      refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero (mul_nonneg (by linarith) R.le) ?_
      rw [mul_pow, R2, neg_sq, neg_sq]
      refine g3.trans ?_
      gcongr
    linarith

def W {K : Type*} [Field K] (v : K) : K := -v^5/5+3*v^4/10+16/75*v^3-3/5*v^2+9/25*v

theorem weight_int (a b : ℝ) : ∫ v in a..b, weight v = W b-W a := by
  apply integral_eq_sub_of_hasDerivAt
  · intro v _
    have := ((((((hasDerivAt_pow 5 v).neg.div_const 5).add
      (((hasDerivAt_pow 4 v).const_mul 3).div_const 10)).add
      ((hasDerivAt_pow 3 v).const_mul (16/75))).sub
      ((hasDerivAt_pow 2 v).const_mul (3/5))).add ((hasDerivAt_id v).const_mul (9/25)))
    refine (this.congr_deriv ?_).congr_of_eventuallyEq
      (Filter.Eventually.of_forall fun x => by simp [W])
    unfold weight; push_cast; ring
  · exact Continuous.intervalIntegrable (by unfold weight; fun_prop) _ _

theorem weight_nonneg {v : ℝ} (h0 : 0 ≤ v) (h : v ≤ 1) : 0 ≤ weight v :=
  mul_nonneg (sq_nonneg _) (by nlinarith)

theorem integrable (t : ℝ) {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hb : b ≤ 1) :
    IntervalIntegrable (fun v => weight v*T (arg t v)) volume a b := by
  have wc : Continuous weight := by unfold weight; fun_prop
  have am : Measurable (arg t) := by unfold arg; fun_prop
  refine IntervalIntegrable.mono_fun' (wc.intervalIntegrable a b)
    (wc.measurable.mul (T_cont.measurable.comp am)).aestronglyMeasurable ?_
  refine (ae_restrict_mem measurableSet_uIoc).mono fun v hv => ?_
  rw [Set.uIoc_of_le hab] at hv
  have w := weight_nonneg (ha.trans hv.1.le) (hv.2.trans hb)
  have := mul_le_mul_of_nonneg_left (T_le_one (arg t v)) w
  change ‖weight v*T (arg t v)‖ ≤ weight v
  rw [Real.norm_of_nonneg (mul_nonneg w (T_nonneg _))]
  linarith

/-- The finite certificate, 39 × 30 cells in exact rational arithmetic. -/
theorem table : ∀ i ∈ Finset.Icc 1 39,
    46875/184*∑ j ∈ Finset.range 30, (W (V (j+1))-W (V j))*prob i j ≤ 1/40+9/8*((i-1:ℚ)/40)^2 := by
  decide +kernel

theorem κ_le_one (t : ℝ) : κ t ≤ 1 := by
  have wc : Continuous weight := by unfold weight; fun_prop
  have h : ∫ v in (3/5:ℝ)..1, weight v*T (arg t v) ≤ ∫ v in (3/5:ℝ)..1, weight v := by
    refine integral_mono_on (by norm_num) (integrable t (by norm_num) (by norm_num) le_rfl)
      (wc.intervalIntegrable _ _) fun v hv => ?_
    have := mul_le_mul_of_nonneg_left (T_le_one (arg t v))
      (weight_nonneg (by linarith [hv.1] : 0 ≤ v) hv.2)
    linarith
  rw [weight_int] at h
  unfold κ
  have : W (1:ℝ)-W (3/5) = 184/46875 := by unfold W; norm_num
  linarith

/-- For t up to i/40 the integral is at most the i-th row of the table. -/
theorem slab {i : ℕ} (hi : i ∈ Finset.Icc 1 39) {t : ℝ} (h0 : -1 < t) (h1 : t ≤ i/40) :
    κ t ≤ 1/40+9/8*(((i:ℝ)-1)/40)^2 := by
  have hi' := Finset.mem_Icc.mp hi
  have i1 : (i:ℝ)/40 < 1 := by
    rw [div_lt_one (by norm_num)]; exact_mod_cast (show i < 40 by omega)
  have step (j : ℕ) : ((V (j+1) : ℚ) : ℝ) = V j+1/75 := by unfold V; push_cast; ring
  have V0 (j : ℕ) : (3/5:ℝ) ≤ V j := by
    unfold V; push_cast; rw [le_div_iff₀ (by norm_num)]; have : (0:ℝ) ≤ j := by positivity
    linarith
  have V1 (j : ℕ) (hj : j ≤ 30) : ((V j : ℚ) : ℝ) ≤ 1 := by
    unfold V; push_cast; rw [div_le_one (by norm_num)]
    have : (j:ℝ) ≤ 30 := by exact_mod_cast hj
    linarith
  have int (j : ℕ) (hj : j < 30) :
      IntervalIntegrable (fun v => weight v*T (arg t v)) volume (V j) (V (j+1)) :=
    integrable t (by linarith [V0 j]) (by rw [step]; linarith) (V1 _ hj)
  have wc : Continuous weight := by unfold weight; fun_prop
  have cells : ∀ j ∈ Finset.range 30, ∫ v in (V j:ℝ)..(V (j+1)), weight v*T (arg t v) ≤
      (W (V (j+1):ℝ)-W (V j:ℝ))*prob i j := by
    intro j hj
    have hj := Finset.mem_range.mp hj
    rw [← weight_int, ← intervalIntegral.integral_mul_const]
    refine integral_mono_on (by rw [step]; linarith) (int j hj)
      ((wc.intervalIntegrable _ _).mul_const _) fun v hv => ?_
    have v0 := (V0 j).trans hv.1
    have v1 := hv.2.trans (V1 _ hj)
    have w := weight_nonneg (by linarith : 0 ≤ v) v1
    rcases v1.lt_or_eq with h | h
    · refine mul_le_mul_of_nonneg_left ?_ w
      exact (T_anti (arg_anti h0 h1 i1 v0 h)).trans (cell (by omega) hv.1 hv.2 h)
    · have : weight v = 0 := by rw [h]; unfold weight; norm_num
      rw [this, zero_mul, zero_mul]
  have total := sum_integral_adjacent_intervals (μ := volume) (n := 30)
    (a := fun j => ((V j : ℚ) : ℝ)) (f := fun v => weight v*T (arg t v)) int
  have e0 : ((V 0 : ℚ) : ℝ) = 3/5 := by norm_num [V]
  have e1 : ((V 30 : ℚ) : ℝ) = 1 := by norm_num [V]
  rw [e0, e1] at total
  have tab := (Rat.cast_le (K := ℝ)).mpr (table i hi)
  have cw (q : ℚ) : ((W q : ℚ) : ℝ) = W (q:ℝ) := by unfold W; push_cast; ring
  push_cast [cw] at tab
  unfold κ
  rw [← total]
  exact (mul_le_mul_of_nonneg_left (Finset.sum_le_sum cells) (by norm_num)).trans tab

/-- The cap bound used at k = 5. -/
theorem cap {t : ℝ} (h0 : -1 ≤ t) (h1 : t ≤ 1) : κ t ≤ 1/40+9/8*t^2 := by
  rcases h0.eq_or_lt with h | h
  · rw [← h]; exact (κ_le_one _).trans (by norm_num)
  rcases le_or_gt t (1/40) with a | a
  · have := slab (i := 1) (by decide) h (by push_cast; linarith)
    norm_num at this
    nlinarith [sq_nonneg t]
  rcases le_or_gt t (39/40) with b | b
  · have hc := Nat.le_ceil (40*t)
    have hc' := Nat.ceil_lt_add_one (show 0 ≤ 40*t by linarith)
    set i := ⌈40*t⌉₊
    have i1 : 1 ≤ i := Nat.one_le_iff_ne_zero.mpr fun z => by
      rw [z] at hc; push_cast at hc; linarith
    have i2 : i ≤ 39 := Nat.ceil_le.mpr (by push_cast; linarith)
    have := slab (i := i) (Finset.mem_Icc.mpr ⟨i1, i2⟩) h (by linarith)
    have c : (((i:ℝ)-1)/40)^2 ≤ t^2 := by
      have : (1:ℝ) ≤ i := by exact_mod_cast i1
      apply pow_le_pow_left₀ (by apply div_nonneg <;> linarith)
      linarith
    linarith
  · exact (κ_le_one _).trans (by nlinarith)

/-- The average that enters `Shift.five_five`: with five modes the volume fraction is 1/4. -/
theorem fraction : (1/40+9/8/5 : ℝ) = 1/4 := by norm_num

/-- At parallel axes the conditional slice degenerates. Evaluate the event directly. -/
noncomputable def capIntersection (t : ℝ) : ℝ :=
  if t = 1 then 1 else if t = -1 then 0 else κ t

theorem geometric_cap {t : ℝ} (h0 : -1 ≤ t) (h1 : t ≤ 1) :
    capIntersection t ≤ 1/40+9/8*t^2 := by
  unfold capIntersection
  split_ifs with h k
  · subst t
    norm_num
  · subst t
    norm_num
  · exact cap h0 h1

end Cap
#print axioms Cap.geometric_cap
#print axioms Cap.cap
