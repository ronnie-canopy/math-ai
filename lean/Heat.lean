import Mathlib.Analysis.SpecialFunctions.Stirling
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.MeasureTheory.Measure.Lebesgue.VolumeOfBalls
import Mathlib.Order.Filter.AtTopBot.Floor
import Mathlib.Tactic

/-!
# The dimension-uniform heat trace bound

Prepared for Lotfi Hermi by Claude, 27 December 2026. Formalizes Theorem 1 of `tex/heat-trace-bound.tex`
apart from three analytic inputs, which appear as hypotheses and not as axioms.

* Luttinger's inequality for product domains (`Comparison`, first clause).
* Min-max comparison of the ball with the harmonic oscillator (`Comparison`, second clause).
* Min-max on angular trial spaces of the ball (`trial` in `sharp`).

The eigenvalues are arbitrary real families. The Dirichlet Laplacian is not defined here.
-/

open Real Filter Topology Set MeasureTheory

namespace Heat

theorem sinh_lt_mul_cosh {u : ℝ} (hu : 0 < u) : sinh u < u * cosh u := by
  have hd : ∀ x : ℝ, HasDerivAt (fun x => x * cosh x - sinh x) (x * sinh x) x := fun x => by
    have := ((hasDerivAt_id x).mul (hasDerivAt_cosh x)).sub (hasDerivAt_sinh x)
    refine this.congr_deriv ?_
    simp
  have hm : StrictMonoOn (fun x => x * cosh x - sinh x) (Ici 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0)
      (fun x _ => (hd x).continuousAt.continuousWithinAt) fun x hx => ?_
    rw [interior_Ici, mem_Ioi] at hx
    rw [(hd x).deriv]
    exact mul_pos hx (sinh_pos_iff.2 hx)
  have := hm (mem_Ici.2 le_rfl) (mem_Ici.2 hu.le) hu
  simp only [zero_mul, sinh_zero, sub_zero] at this
  linarith

/-- The scalar inequality behind the coefficient `1/6`. -/
theorem slope {u : ℝ} (hu : 0 < u) :
    3 * sinh u * cosh u < u * (3 * cosh u ^ 2 - sinh u ^ 2) := by
  have hd : ∀ x : ℝ, HasDerivAt
      (fun x => x * (3 * cosh x ^ 2 - sinh x ^ 2) - 3 * sinh x * cosh x)
      (4 * sinh x * (x * cosh x - sinh x)) x := fun x => by
    have hs := hasDerivAt_sinh x
    have hc := hasDerivAt_cosh x
    have := ((hasDerivAt_id x).mul (((hc.pow 2).const_mul 3).sub (hs.pow 2))).sub
      ((hs.const_mul 3).mul hc)
    refine this.congr_deriv ?_
    simp only [id, Pi.pow_apply, Pi.sub_apply]
    push_cast
    ring_nf
  have hm : StrictMonoOn
      (fun x => x * (3 * cosh x ^ 2 - sinh x ^ 2) - 3 * sinh x * cosh x) (Ici 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0)
      (fun x _ => (hd x).continuousAt.continuousWithinAt) fun x hx => ?_
    rw [interior_Ici, mem_Ioi] at hx
    rw [(hd x).deriv]
    have h1 := sinh_pos_iff.2 hx
    have h2 := sinh_lt_mul_cosh hx
    exact mul_pos (by linarith) (by linarith)
  have := hm (mem_Ici.2 le_rfl) (mem_Ici.2 hu.le) hu
  simp only [zero_mul, sinh_zero, mul_zero, sub_zero] at this
  linarith

noncomputable def gap (u : ℝ) : ℝ :=
  log (sinh u / u * cosh u) - u * cosh u / sinh u + 1 - u * sinh u / (3 * cosh u)

theorem gap_deriv {u : ℝ} (hu : 0 < u) : HasDerivAt gap
    ((sinh u * cosh u + u) * (u * (3 * cosh u ^ 2 - sinh u ^ 2) - 3 * sinh u * cosh u)
      / (3 * u * sinh u ^ 2 * cosh u ^ 2)) u := by
  have hs := hasDerivAt_sinh u
  have hc := hasDerivAt_cosh u
  have hi := hasDerivAt_id u
  have s0 := sinh_pos_iff.2 hu
  have c0 := cosh_pos u
  have h1 := ((hs.div hi hu.ne').mul hc).log (by simp only [id, Pi.div_apply, Pi.mul_apply]; positivity)
  have h2 := (hi.mul hc).div hs s0.ne'
  have h3 := (hi.mul hs).div (hc.const_mul 3) (by positivity)
  have := ((h1.sub h2).add_const 1).sub h3
  refine (this.congr_deriv ?_)
  have h := cosh_sq u
  simp only [id, Pi.div_apply, Pi.mul_apply]
  field_simp
  have h4 : cosh u ^ 4 = (sinh u ^ 2 + 1) ^ 2 := by rw [← h]; ring
  have h3 : cosh u ^ 3 = (sinh u ^ 2 + 1) * cosh u := by rw [← h]; ring
  ring_nf
  simp only [h, h3, h4]
  ring

theorem gap_tendsto : Tendsto gap (𝓝[>] 0) (𝓝 0) := by
  have h1 : Tendsto (fun u : ℝ => sinh u / u) (𝓝[>] 0) (𝓝 1) := by
    have := (hasDerivAt_sinh 0).tendsto_slope_zero_right
    simp only [zero_add, sinh_zero, sub_zero, cosh_zero, smul_eq_mul] at this
    refine this.congr fun u => by rw [div_eq_inv_mul]
  have hc : Tendsto cosh (𝓝[>] (0:ℝ)) (𝓝 1) := by
    have := (continuous_cosh.tendsto (0:ℝ)).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    simpa using this
  have hs : Tendsto sinh (𝓝[>] (0:ℝ)) (𝓝 0) := by
    have := (continuous_sinh.tendsto (0:ℝ)).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    simpa using this
  have hi : Tendsto (fun u : ℝ => u) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
  have a := ((h1.mul hc).log (by norm_num))
  have b := hc.div h1 one_ne_zero
  have c := (hi.mul hs).div (hc.const_mul 3) (by norm_num)
  have := ((a.sub b).add_const 1).sub c
  norm_num at this
  refine this.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with u hu
  have s0 := sinh_pos_iff.2 (mem_Ioi.1 hu)
  have hu' : u ≠ 0 := (mem_Ioi.1 hu).ne'
  simp only [gap]
  field_simp

theorem gap_pos {u : ℝ} (hu : 0 < u) : 0 < gap u := by
  have hm : StrictMonoOn gap (Ioi 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ioi 0)
      (fun x hx => (gap_deriv hx).continuousAt.continuousWithinAt) fun x hx => ?_
    rw [interior_Ioi, mem_Ioi] at hx
    rw [(gap_deriv hx).deriv]
    have h1 := sinh_pos_iff.2 hx
    have h2 := cosh_pos x
    have h3 := slope hx
    have : 0 < x * (3 * cosh x ^ 2 - sinh x ^ 2) - 3 * sinh x * cosh x := by linarith
    positivity
  have h2 : (0:ℝ) < u / 2 := by linarith
  have hle : 0 ≤ gap (u / 2) := by
    refine le_of_tendsto gap_tendsto ?_
    filter_upwards [Ioo_mem_nhdsGT h2] with x hx
    exact (hm hx.1 h2 hx.2).le
  exact hle.trans_lt (hm h2 hu (by linarith))

/-- One-dimensional oscillator partition function. -/
theorem oscillator {x : ℝ} (hx : 0 < x) :
    HasSum (fun n : ℕ => exp (-((2 * n + 1) * x))) (2 * sinh x)⁻¹ := by
  have h1 : exp (-(2 * x)) < 1 := by rw [exp_lt_one_iff]; linarith
  have := (hasSum_geometric_of_lt_one (exp_pos _).le h1).mul_left (exp (-x))
  have hv : exp (-x) * (1 - exp (-(2 * x)))⁻¹ = (2 * sinh x)⁻¹ := by
    rw [sinh_eq]
    have e1 : exp (-(2 * x)) = exp (-x) * exp (-x) := by rw [← exp_add]; congr 1; ring
    have e2 : exp x * exp (-x) = 1 := by rw [← exp_add]; simp
    have h0 := exp_pos (-x)
    have h3 : (1 : ℝ) - exp (-x) * exp (-x) = exp (-x) * (exp x - exp (-x)) := by
      rw [mul_sub, mul_comm (exp (-x)) (exp x), e2]
    have h4 : exp x - exp (-x) ≠ 0 := by
      have : exp (-x) < exp x := exp_lt_exp.2 (by linarith)
      linarith
    rw [e1, h3]
    field_simp
  rw [← hv]
  have hf : (fun n : ℕ => exp (-((2 * n + 1) * x))) = fun n : ℕ => exp (-x) * exp (-(2 * x)) ^ n := by
    ext n
    rw [← exp_nat_mul, ← exp_add]; congr 1; ring
  rw [hf]; exact this

/-- The trace of `m` independent copies is the `m`-th power. -/
theorem copies {ι : Type*} {f : ι → ℝ} {a : ℝ} (h0 : ∀ i, 0 ≤ f i) (hf : HasSum f a) (m : ℕ) :
    HasSum (fun g : Fin m → ι => ∏ i, f (g i)) (a ^ m) := by
  induction m with
  | zero => simp [hasSum_unique]
  | succ m ih =>
    have hs : Summable fun p : ι × (Fin m → ι) => f p.1 * ∏ i, f (p.2 i) :=
      Summable.mul_of_nonneg (f := f) (g := fun g : Fin m → ι => ∏ i, f (g i))
        hf.summable ih.summable (fun i => h0 i) (fun g => Finset.prod_nonneg fun i _ => h0 _)
    have := hf.mul ih hs
    rw [pow_succ', ← (Fin.consEquiv fun _ => ι).hasSum_iff]
    have hf : (fun g : Fin (m + 1) → ι => ∏ i, f (g i)) ∘ (Fin.consEquiv fun _ => ι) =
        fun p => f p.1 * ∏ i, f (p.2 i) := by
      ext p
      simp [Fin.prod_univ_succ, Fin.consEquiv]
    rw [hf]; exact this

/-- Squared radius of the ball of volume one in dimension `D`. -/
noncomputable def radiusSq (D : ℕ) : ℝ := Gamma (D / 2 + 1) ^ (2 / (D : ℝ)) / π

theorem radiusSq_pos (D : ℕ) : 0 < radiusSq D := by
  have : 0 < Gamma ((D : ℝ) / 2 + 1) := Gamma_pos_of_pos (by positivity)
  unfold radiusSq; positivity

/-- The definition agrees with Lebesgue measure. -/
theorem volume_unit_ball {D : ℕ} (hD : 0 < D) :
    volume (Metric.ball (0 : EuclideanSpace ℝ (Fin D)) (√(radiusSq D))) = 1 := by
  have : Nonempty (Fin D) := ⟨⟨0, hD⟩⟩
  have hG : 0 < Gamma ((D : ℝ) / 2 + 1) := Gamma_pos_of_pos (by positivity)
  have hD' : (D : ℝ) ≠ 0 := by positivity
  rw [EuclideanSpace.volume_ball, Fintype.card_fin, ← ENNReal.ofReal_pow (sqrt_nonneg _),
    ← ENNReal.ofReal_mul (by positivity)]
  rw [ENNReal.ofReal_eq_one]
  have h1 : √(radiusSq D) ^ D * √π ^ D = Gamma ((D : ℝ) / 2 + 1) := by
    rw [← mul_pow, ← sqrt_mul (radiusSq_pos D).le, radiusSq, div_mul_cancel₀ _ pi_ne_zero,
      sqrt_eq_rpow, ← rpow_mul hG.le, ← rpow_natCast, ← rpow_mul hG.le]
    rw [show 2 / (D : ℝ) * (1 / 2) * D = 1 by field_simp, rpow_one]
  rw [← mul_div_assoc, h1, div_self hG.ne']

/-- Stirling: along even dimensions `R_D² / D → 1 / (2 π e)`. -/
theorem radius_limit :
    Tendsto (fun n : ℕ => radiusSq (2 * n) / ((2 * n : ℕ) : ℝ)) atTop (𝓝 (1 / (2 * π * exp 1))) := by
  have h1 : Tendsto (fun n : ℕ => log (Stirling.stirlingSeq n) / n) atTop (𝓝 0) :=
    ((Stirling.tendsto_stirlingSeq_sqrt_pi).log (by positivity)).div_atTop
      tendsto_natCast_atTop_atTop
  have h2 : Tendsto (fun n : ℕ => 1 / 2 * log (2 * n) / n) atTop (𝓝 0) := by
    have a : Tendsto (fun x : ℝ => log x / x) atTop (𝓝 0) := by
      simpa using (isLittleO_log_id_atTop.tendsto_div_nhds_zero)
    have b : Tendsto (fun n : ℕ => (2 : ℝ) * n) atTop atTop :=
      tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
    have := a.comp b
    refine this.congr fun n => ?_
    simp only [Function.comp]
    ring
  have h3 := (continuous_exp.tendsto _).comp ((h1.add h2).sub_const 1)
  have h4 := h3.const_mul (1 / (2 * π))
  have e : 1 / (2 * π) * exp (0 + 0 - 1) = 1 / (2 * π * exp 1) := by
    rw [show (0 : ℝ) + 0 - 1 = -1 by ring, exp_neg]; field_simp
  rw [e] at h4
  refine h4.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hf : (0 : ℝ) < (n.factorial : ℝ) := by exact_mod_cast n.factorial_pos
  have g : Gamma (((2 * n : ℕ) : ℝ) / 2 + 1) = n.factorial := by
    rw [← Gamma_nat_eq_factorial]; congr 1; push_cast; ring
  have l := Stirling.log_stirlingSeq_formula n
  rw [log_div hn'.ne' (exp_pos 1).ne', log_exp] at l
  have : log (Stirling.stirlingSeq n) / n + 1 / 2 * log (2 * n) / n - 1
      = log n.factorial / n - log n := by
    rw [l]; field_simp; ring
  simp only [Function.comp, radiusSq, g]
  rw [this, exp_sub, exp_log hn', rpow_def_of_pos hf]
  push_cast
  rw [show log (n.factorial : ℝ) * (2 / (2 * n)) = log n.factorial / n by field_simp]
  field_simp

/-- What is assumed about the domain. `eig` lists its Dirichlet eigenvalues at volume one.
For each power `m`, `μ` lists the eigenvalues of the unit-volume ball in dimension `m * d`.
The first clause is Luttinger's inequality for the `m`-fold product domain.
The second is the min-max comparison of the ball with the oscillator `-Δ + ω²|x|²`. -/
def Comparison {ι : Type*} (eig : ι → ℝ) (d : ℕ) (s : ℝ) : Prop :=
  ∀ m : ℕ, 0 < m → ∃ μ : ℕ → ℝ, Summable (fun j => exp (-(s * μ j))) ∧
    (∑' g : Fin m → ι, exp (-(s * ∑ i, eig (g i))) ≤ ∑' j, exp (-(s * μ j))) ∧
    ∀ ω : ℝ, 0 < ω → ∃ e : ℕ → (Fin (m * d) → ℕ), Function.Injective e ∧
      ∀ j, ∑ i, (2 * (e j i : ℝ) + 1) * ω ≤ μ j + ω ^ 2 * radiusSq (m * d)

theorem power_bound {ι : Type*} {eig : ι → ℝ} {d : ℕ} {s : ℝ} (hs : 0 < s)
    (hZ : Summable fun i => exp (-(s * eig i))) (h : Comparison eig d s)
    {m : ℕ} (hm : 0 < m) {ω : ℝ} (hω : 0 < ω) :
    (∑' i, exp (-(s * eig i))) ^ m ≤
      exp (s * ω ^ 2 * radiusSq (m * d)) * ((2 * sinh (s * ω))⁻¹) ^ (m * d) := by
  obtain ⟨μ, hμ, hL, hO⟩ := h m hm
  obtain ⟨e, he, hc⟩ := hO ω hω
  have h1 := (copies (fun i => (exp_pos (-(s * eig i))).le) hZ.hasSum m).tsum_eq
  have h1' : ∑' g : Fin m → ι, exp (-(s * ∑ i, eig (g i))) =
      (∑' i, exp (-(s * eig i))) ^ m := by
    rw [← h1]
    refine tsum_congr fun g => ?_
    rw [← exp_sum, Finset.sum_neg_distrib, Finset.mul_sum]
  have h2 := copies (fun n : ℕ => (exp_pos (-((2 * (n : ℝ) + 1) * (s * ω)))).le)
    (oscillator (mul_pos hs hω)) (m * d)
  rw [← h1']
  refine hL.trans ?_
  have h3 := h2.summable.comp_injective he
  have h4 : ∀ j, exp (-(s * μ j)) ≤ exp (s * ω ^ 2 * radiusSq (m * d)) *
      ∏ i, exp (-((2 * (e j i : ℝ) + 1) * (s * ω))) := fun j => by
    rw [← exp_sum, ← exp_add, exp_le_exp]
    have := mul_le_mul_of_nonneg_left (hc j) hs.le
    rw [Finset.sum_neg_distrib]
    have e2 : ∑ i, (2 * (e j i : ℝ) + 1) * (s * ω) = s * ∑ i, (2 * (e j i : ℝ) + 1) * ω := by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    rw [e2]; nlinarith
  calc ∑' j, exp (-(s * μ j))
      ≤ ∑' j, exp (s * ω ^ 2 * radiusSq (m * d)) *
          ∏ i, exp (-((2 * (e j i : ℝ) + 1) * (s * ω))) :=
        hμ.tsum_le_tsum h4 (h3.mul_left _)
    _ = exp (s * ω ^ 2 * radiusSq (m * d)) *
          ∑' j, ∏ i, exp (-((2 * (e j i : ℝ) + 1) * (s * ω))) := tsum_mul_left
    _ ≤ _ := by
        refine mul_le_mul_of_nonneg_left ?_ (exp_pos _).le
        rw [← h2.tsum_eq]
        exact tsum_comp_le_tsum_of_inj h2.summable
          (fun g => Finset.prod_nonneg fun i _ => (exp_pos _).le) he

/-- Letting the number of copies grow. -/
theorem log_bound {ι : Type*} {eig : ι → ℝ} {d : ℕ} (hd : 0 < d) {s : ℝ} (hs : 0 < s)
    (hZ : Summable fun i => exp (-(s * eig i))) (h : Comparison eig d s)
    (h0 : 0 < ∑' i, exp (-(s * eig i))) {v : ℝ} (hv : 0 < v) :
    log (∑' i, exp (-(s * eig i))) / d ≤ v ^ 2 / (2 * (π * exp 1 * s)) - log (2 * sinh v) := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have hω : 0 < v / s := by positivity
  have hsv : s * (v / s) = v := by field_simp
  have s0 := sinh_pos_iff.2 hv
  have lim : Tendsto (fun k : ℕ => v ^ 2 / s * (radiusSq (2 * (k * d)) / ((2 * (k * d) : ℕ) : ℝ))
      - log (2 * sinh v)) atTop (𝓝 (v ^ 2 / s * (1 / (2 * π * exp 1)) - log (2 * sinh v))) :=
    ((radius_limit.comp (tendsto_id.atTop_mul_const' hd)).const_mul _).sub_const _
  have e1 : v ^ 2 / s * (1 / (2 * π * exp 1)) = v ^ 2 / (2 * (π * exp 1 * s)) := by field_simp
  rw [e1] at lim
  refine ge_of_tendsto lim ?_
  filter_upwards [eventually_gt_atTop 0] with k hk
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  have b := power_bound hs hZ h (m := 2 * k) (by omega) hω
  rw [hsv] at b
  have b' := log_le_log (by positivity) b
  rw [log_pow, log_mul (exp_pos _).ne' (by positivity), log_exp, log_pow, log_inv] at b'
  have e2 : s * (v / s) ^ 2 = v ^ 2 / s := by field_simp
  rw [e2, show 2 * k * d = 2 * (k * d) by ring] at b'
  rw [div_le_iff₀ hd']
  push_cast at b' ⊢
  have e3 : (v ^ 2 / s * (radiusSq (2 * (k * d)) / (2 * (k * d))) - log (2 * sinh v)) * (d : ℝ)
      = (v ^ 2 / s * radiusSq (2 * (k * d)) + 2 * (k * d) * -log (2 * sinh v)) / (2 * k) := by
    field_simp; ring
  rw [e3, le_div_iff₀ (by positivity)]
  linarith

theorem exists_saddle {y : ℝ} (hy : 0 < y) : ∃ u, 0 < u ∧ u * sinh u / cosh u = y := by
  have hc : Continuous fun u : ℝ => u * sinh u / cosh u :=
    (continuous_id.mul continuous_sinh).div continuous_cosh fun u => (cosh_pos u).ne'
  have h1 : y ≤ (y + 1) * sinh (y + 1) / cosh (y + 1) := by
    rw [le_div_iff₀ (cosh_pos _)]
    have a : cosh (y + 1) - sinh (y + 1) = exp (-(y + 1)) := cosh_sub_sinh _
    have b : (y + 1) * exp (-(y + 1)) ≤ 1 := by
      rw [exp_neg, ← div_eq_mul_inv, div_le_one (exp_pos _)]
      linarith [add_one_le_exp (y + 1)]
    have c := one_le_cosh (y + 1)
    have : (y + 1) * sinh (y + 1) = (y + 1) * cosh (y + 1) - (y + 1) * exp (-(y + 1)) := by
      rw [← a]; ring
    rw [this]; linarith
  obtain ⟨u, hu, hu'⟩ := intermediate_value_Icc (by linarith : (0 : ℝ) ≤ y + 1) hc.continuousOn
    (show y ∈ Icc _ _ from ⟨by simpa using hy.le, h1⟩)
  refine ⟨u, lt_of_le_of_ne hu.1 fun h => ?_, hu'⟩
  rw [← h] at hu'; simp at hu'; linarith

/-- `log H` in the paper, in terms of the saddle `u`. -/
noncomputable def logH (u : ℝ) : ℝ := u * cosh u / (2 * sinh u) - log (2 * sinh u)

theorem logH_eq {u s : ℝ} (hu : 0 < u) (h : u * sinh u / cosh u = π * exp 1 * s) :
    logH u = -(1 / 2) * log (4 * π * s) - π * exp 1 * s / 6 - gap u / 2 := by
  have s0 := sinh_pos_iff.2 hu
  have c0 := cosh_pos u
  have e1 : 4 * π * s = 4 * (u * sinh u / cosh u) / exp 1 := by rw [h]; field_simp
  have l1 : log (4 * (u * sinh u / cosh u) / exp 1) =
      2 * log 2 + (log u + log (sinh u) - log (cosh u)) - 1 := by
    rw [log_div (by positivity) (exp_pos 1).ne', log_exp, log_mul (by norm_num) (by positivity),
      log_div (by positivity) c0.ne', log_mul hu.ne' s0.ne', show (4 : ℝ) = 2 ^ 2 by norm_num, log_pow]
    push_cast; ring
  have l2 : log (sinh u / u * cosh u) = log (sinh u) - log u + log (cosh u) := by
    rw [log_mul (by positivity) c0.ne', log_div s0.ne' hu.ne']
  have l3 : log (2 * sinh u) = log 2 + log (sinh u) := log_mul (by norm_num) s0.ne'
  rw [e1, ← h, logH, gap, l1, l2, l3]
  field_simp
  ring

/-- Theorem 1, first inequality, at volume one. -/
theorem envelope {ι : Type*} {eig : ι → ℝ} {d : ℕ} (hd : 0 < d) {s u : ℝ} (hs : 0 < s)
    (hu : 0 < u) (hus : u * sinh u / cosh u = π * exp 1 * s)
    (hZ : Summable fun i => exp (-(s * eig i))) (h : Comparison eig d s) :
    ∑' i, exp (-(s * eig i)) ≤ exp (d * logH u) := by
  rcases (tsum_nonneg fun i => (exp_pos (-(s * eig i))).le).eq_or_lt with h0 | h0
  · rw [← h0]; exact (exp_pos _).le
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have s0 := sinh_pos_iff.2 hu
  have c0 := cosh_pos u
  have b := log_bound hd hs hZ h h0 hu
  have e : u ^ 2 / (2 * (π * exp 1 * s)) = u * cosh u / (2 * sinh u) := by
    rw [← hus]; field_simp
  rw [e, div_le_iff₀ hd'] at b
  rw [← log_le_iff_le_exp h0, logH]
  linarith

/-- Theorem 1 at volume one: Kac's bound with the extra factor `exp (-(π e / 6) d s)`. -/
theorem heat_bound {ι : Type*} {eig : ι → ℝ} {d : ℕ} (hd : 0 < d) {s : ℝ} (hs : 0 < s)
    (hZ : Summable fun i => exp (-(s * eig i))) (h : Comparison eig d s) :
    ∑' i, exp (-(s * eig i)) <
      1 / (4 * π * s) ^ ((d : ℝ) / 2) * exp (-(π * exp 1 / 6 * d * s)) := by
  obtain ⟨u, hu, hus⟩ := exists_saddle (y := π * exp 1 * s) (by positivity)
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  refine (envelope hd hs hu hus hZ h).trans_lt ?_
  rw [one_div, ← rpow_neg (by positivity), rpow_def_of_pos (by positivity), ← exp_add, exp_lt_exp,
    logH_eq hu hus]
  have := mul_pos hd' (gap_pos hu)
  nlinarith

/-- Theorem 1 for volume `V`. The assumption concerns the domain rescaled to volume one. -/
theorem heat_bound_volume {ι : Type*} {eig : ι → ℝ} {d : ℕ} (hd : 0 < d) {t V : ℝ}
    (ht : 0 < t) (hV : 0 < V) (hZ : Summable fun i => exp (-(t * eig i)))
    (h : Comparison (fun i => V ^ (2 / (d : ℝ)) * eig i) d (t * V ^ (-(2 / (d : ℝ))))) :
    ∑' i, exp (-(t * eig i)) < V / (4 * π * t) ^ ((d : ℝ) / 2) *
      exp (-(π * exp 1 / 6 * d * t * V ^ (-(2 / (d : ℝ))))) := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have e : ∀ i, t * V ^ (-(2 / (d : ℝ))) * (V ^ (2 / (d : ℝ)) * eig i) = t * eig i := fun i => by
    have : V ^ (-(2 / (d : ℝ))) * V ^ (2 / (d : ℝ)) = 1 := by rw [← rpow_add hV]; simp
    calc _ = t * (V ^ (-(2 / (d : ℝ))) * V ^ (2 / (d : ℝ))) * eig i := by ring
      _ = _ := by rw [this, mul_one]
  have b := heat_bound hd (s := t * V ^ (-(2 / (d : ℝ)))) (by positivity) (by simpa only [e] using hZ) h
  simp only [e] at b
  have e2 : (4 * π * (t * V ^ (-(2 / (d : ℝ))))) ^ ((d : ℝ) / 2) =
      (4 * π * t) ^ ((d : ℝ) / 2) / V := by
    rw [← mul_assoc, mul_rpow (by positivity) (by positivity), ← rpow_mul hV.le,
      show -(2 / (d : ℝ)) * ((d : ℝ) / 2) = -1 by field_simp, rpow_neg_one, ← div_eq_mul_inv]
  rw [e2, one_div_div] at b
  convert b using 3
  ring

/-- Entropy growth of the spherical harmonic multiplicities. -/
noncomputable def entropy (a : ℝ) : ℝ := (1 + a) * log (1 + a) - a * log a

theorem entropy_saddle {u s : ℝ} (hu : 0 < u) (h : u * sinh u / cosh u = π * exp 1 * s) :
    entropy (exp (-u) / (2 * sinh u)) -
      2 * (π * exp 1 * s) * (exp (-u) / (2 * sinh u) + 1 / 2) ^ 2 = logH u := by
  have s0 := sinh_pos_iff.2 hu
  have c0 := cosh_pos u
  have e0 : exp (-u) = cosh u - sinh u := (cosh_sub_sinh u).symm
  have e1 : exp u = cosh u + sinh u := (cosh_add_sinh u).symm
  have h1 : 1 + exp (-u) / (2 * sinh u) = exp u / (2 * sinh u) := by
    rw [e0, e1]; field_simp; ring
  have h2 : exp (-u) / (2 * sinh u) + 1 / 2 = cosh u / (2 * sinh u) := by
    rw [e0]; field_simp; ring
  rw [entropy, h1, h2, log_div (exp_pos _).ne' (by positivity),
    log_div (exp_pos _).ne' (by positivity), log_exp, log_exp, ← h, logH, e0, e1]
  field_simp
  ring

theorem sinh_le_mul_exp {x : ℝ} (hx : 0 < x) : sinh x ≤ x * exp (x ^ 2 / 6) := by
  have h1 := hasSum_sinh x
  have h2 : HasSum (fun n : ℕ => x * ((x ^ 2 / 6) ^ n / n.factorial)) (x * exp (x ^ 2 / 6)) := by
    have := (NormedSpace.expSeries_div_hasSum_exp (x ^ 2 / 6)).mul_left x
    rwa [← Real.exp_eq_exp_ℝ] at this
  refine hasSum_le (fun n => ?_) h1 h2
  have hf : (6 : ℝ) ^ n * n.factorial ≤ (2 * n + 1).factorial := by
    induction n with
    | zero => simp
    | succ n ih =>
      have e : (2 * (n + 1) + 1).factorial = (2 * n + 3) * ((2 * n + 2) * (2 * n + 1).factorial) := by
        rw [show 2 * (n + 1) + 1 = (2 * n + 2) + 1 by ring, Nat.factorial_succ,
          Nat.factorial_succ (2 * n + 1)]
      rw [e, Nat.factorial_succ]
      push_cast
      have hp : (0 : ℝ) < (2 * n + 1).factorial := by exact_mod_cast Nat.factorial_pos _
      have hn : (0 : ℝ) ≤ n := Nat.cast_nonneg n
      calc (6 : ℝ) ^ (n + 1) * ((n + 1) * n.factorial)
          = 6 * (n + 1) * (6 ^ n * n.factorial) := by ring
        _ ≤ 6 * (n + 1) * (2 * n + 1).factorial := by gcongr
        _ ≤ _ := by nlinarith [mul_nonneg hn hn, mul_nonneg (mul_nonneg hn hn) hp.le, mul_nonneg hn hp.le]
  have hp : (0 : ℝ) < n.factorial := by exact_mod_cast n.factorial_pos
  have e : x * ((x ^ 2 / 6) ^ n / n.factorial) = x ^ (2 * n + 1) / (6 ^ n * n.factorial) := by
    rw [div_pow, ← pow_mul, pow_succ]; field_simp
  rw [e]
  gcongr

theorem gap_le {u : ℝ} (hu : 0 < u) : gap u ≤ 2 / 3 * (u ^ 2 - u * sinh u / cosh u) := by
  have s0 := sinh_pos_iff.2 hu
  have c0 := cosh_pos u
  have a : log (sinh u / u * cosh u) ≤ 2 / 3 * u ^ 2 := by
    rw [log_le_iff_le_exp (by positivity)]
    have := sinh_le_mul_exp (x := 2 * u) (by positivity)
    rw [sinh_two_mul] at this
    rw [show 2 / 3 * u ^ 2 = (2 * u) ^ 2 / 6 by ring, div_mul_eq_mul_div, div_le_iff₀ hu]
    linarith
  have b : u * sinh u / (3 * cosh u) ≤ u * cosh u / sinh u - 1 := by
    have := slope hu
    rw [le_sub_iff_add_le, div_add_one (by positivity), div_le_div_iff₀ (by positivity) s0]
    nlinarith
  have e : u * sinh u / cosh u = 3 * (u * sinh u / (3 * cosh u)) := by field_simp
  rw [gap, e]; linarith

/-- If `c` satisfies the bound against the limiting envelope at every time, then `c ≤ π e / 6`. -/
theorem constant_optimal {c : ℝ}
    (h : ∀ s u : ℝ, 0 < s → 0 < u → u * sinh u / cosh u = π * exp 1 * s →
      logH u ≤ -(1 / 2) * log (4 * π * s) - c * s) : c ≤ π * exp 1 / 6 := by
  have key : ∀ u : ℝ, 0 < u → c ≤ π * exp 1 / 6 + π * exp 1 / 3 * (u * cosh u / sinh u - 1) := by
    intro u hu
    have s0 := sinh_pos_iff.2 hu
    have c0 := cosh_pos u
    have hK : 0 < π * exp 1 := by positivity
    have hs : 0 < u * sinh u / cosh u / (π * exp 1) := by positivity
    have e : u * sinh u / cosh u = π * exp 1 * (u * sinh u / cosh u / (π * exp 1)) := by field_simp
    have b := h _ u hs hu e
    rw [logH_eq hu e] at b
    have g := gap_le hu
    set s := u * sinh u / cosh u / (π * exp 1) with hsd
    have b2 : c * s ≤ π * exp 1 * s / 6 + 1 / 3 * (u ^ 2 - π * exp 1 * s) := by
      rw [e] at g; linarith
    have e3 : u ^ 2 = π * exp 1 * s * (u * cosh u / sinh u) := by rw [← e]; field_simp
    rw [e3] at b2
    refine le_of_mul_le_mul_right (b2.trans_eq ?_) hs
    ring
  have lim : Tendsto (fun u : ℝ => π * exp 1 / 6 + π * exp 1 / 3 * (u * cosh u / sinh u - 1))
      (𝓝[>] 0) (𝓝 (π * exp 1 / 6 + π * exp 1 / 3 * (1 - 1))) := by
    have h1 : Tendsto (fun u : ℝ => sinh u / u) (𝓝[>] 0) (𝓝 1) := by
      have := (hasDerivAt_sinh 0).tendsto_slope_zero_right
      simp only [zero_add, sinh_zero, sub_zero, cosh_zero, smul_eq_mul] at this
      exact this.congr fun u => by rw [div_eq_inv_mul]
    have hc : Tendsto cosh (𝓝[>] (0:ℝ)) (𝓝 1) := by
      have := (continuous_cosh.tendsto (0:ℝ)).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
      simpa using this
    have := hc.div h1 one_ne_zero
    rw [div_one] at this
    refine (((this.congr' ?_).sub_const 1).const_mul _).const_add _
    filter_upwards [self_mem_nhdsWithin] with u hu
    have hu' : u ≠ 0 := (mem_Ioi.1 hu).ne'
    have s0 := (sinh_pos_iff.2 (mem_Ioi.1 hu)).ne'
    simp only [Pi.div_apply]
    field_simp
  have := ge_of_tendsto lim (by filter_upwards [self_mem_nhdsWithin] with u hu using key u hu)
  simpa using this

theorem log_factorial_limit : Tendsto (fun n : ℕ => log n.factorial / n - log n) atTop (𝓝 (-1)) := by
  have h := (radius_limit.log (by positivity)).add_const (log (2 * π))
  have e : log (1 / (2 * π * exp 1)) + log (2 * π) = -1 := by
    rw [one_div, log_inv, log_mul (by positivity) (exp_pos 1).ne', log_exp]; ring
  rw [e] at h
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hf : (0 : ℝ) < (n.factorial : ℝ) := by exact_mod_cast n.factorial_pos
  have g : Gamma (((2 * n : ℕ) : ℝ) / 2 + 1) = n.factorial := by
    rw [← Gamma_nat_eq_factorial]; congr 1; push_cast; ring
  rw [radiusSq, g]
  push_cast
  have hp : (0 : ℝ) < (n.factorial : ℝ) ^ (2 / (2 * (n : ℝ))) := by positivity
  rw [log_div (by positivity) (by positivity), log_div hp.ne' pi_ne_zero, log_rpow hf,
    log_mul (by norm_num) hn'.ne', log_mul (by norm_num) pi_ne_zero]
  field_simp
  ring

theorem factorial_scaled {k : ℕ → ℕ} {p : ℝ} (hp : 0 < p)
    (hk : Tendsto (fun n : ℕ => (k n : ℝ) / (2 * n)) atTop (𝓝 p)) :
    Tendsto (fun n : ℕ => log (k n).factorial / (2 * n) - k n / (2 * n) * log (2 * n)) atTop
      (𝓝 (p * log p - p)) := by
  have hn2 : Tendsto (fun n : ℕ => (2 : ℝ) * n) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  have hk' : Tendsto (fun n => (k n : ℝ)) atTop atTop := by
    refine (hk.pos_mul_atTop hp hn2).congr' ?_
    filter_upwards [eventually_gt_atTop 0] with n hn
    have : (0 : ℝ) < n := by exact_mod_cast hn
    field_simp
  have hkn : Tendsto k atTop atTop := tendsto_natCast_atTop_iff.1 hk'
  have h1 := hk.mul (log_factorial_limit.comp hkn)
  have h2 := h1.add (hk.mul (hk.log hp.ne'))
  rw [show p * -1 + p * log p = p * log p - p by ring] at h2
  refine h2.congr' ?_
  filter_upwards [eventually_gt_atTop 0, hkn.eventually_gt_atTop 0] with n hn hkn
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hk0 : (0 : ℝ) < k n := by exact_mod_cast hkn
  simp only [Function.comp]
  rw [log_div hk0.ne' (by positivity)]
  field_simp
  ring

theorem choose_limit {a : ℝ} (ha : 0 < a) :
    Tendsto (fun n : ℕ => log ((⌊a * (2 * n)⌋₊ + (2 * n - 3)).choose ⌊a * (2 * n)⌋₊) / (2 * n))
      atTop (𝓝 (entropy a)) := by
  have hn2 : Tendsto (fun n : ℕ => (2 : ℝ) * n) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  have h1 : Tendsto (fun n : ℕ => (⌊a * (2 * n)⌋₊ : ℝ) / (2 * n)) atTop (𝓝 a) :=
    (tendsto_nat_floor_mul_div_atTop ha.le).comp hn2
  have h2 : Tendsto (fun n : ℕ => ((2 * n - 3 : ℕ) : ℝ) / (2 * n)) atTop (𝓝 1) := by
    have := (tendsto_const_nhds (x := (3 : ℝ))).div_atTop hn2
    have := this.const_sub 1
    rw [sub_zero] at this
    refine this.congr' ?_
    filter_upwards [eventually_ge_atTop 2] with n hn
    have hn' : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
    rw [Nat.cast_sub (by omega)]; push_cast; field_simp
  have h3 : Tendsto (fun n : ℕ => ((⌊a * (2 * n)⌋₊ + (2 * n - 3) : ℕ) : ℝ) / (2 * n)) atTop
      (𝓝 (a + 1)) := by
    refine (h1.add h2).congr fun n => ?_
    push_cast; ring
  have := ((factorial_scaled (by positivity) h3).sub (factorial_scaled ha h1)).sub
    (factorial_scaled one_pos h2)
  have e : (a + 1) * log (a + 1) - (a + 1) - (a * log a - a) - (1 * log 1 - 1) = entropy a := by
    rw [entropy, log_one, add_comm 1 a]; ring
  rw [e] at this
  refine this.congr fun n => ?_
  have hc := Nat.add_choose_mul_factorial_mul_factorial ⌊a * (2 * (n : ℝ))⌋₊ (2 * n - 3)
  rw [← Nat.choose_symm_add] at hc
  set l := ⌊a * (2 * (n : ℝ))⌋₊
  have p1 : (0 : ℝ) < ((l + (2 * n - 3)).choose l : ℝ) := by
    exact_mod_cast Nat.choose_pos (Nat.le_add_right _ _)
  have p2 : (0 : ℝ) < (l.factorial : ℝ) := by exact_mod_cast l.factorial_pos
  have p3 : (0 : ℝ) < ((2 * n - 3).factorial : ℝ) := by exact_mod_cast Nat.factorial_pos _
  have hc' : (((l + (2 * n - 3)).factorial : ℕ) : ℝ) =
      (l + (2 * n - 3)).choose l * l.factorial * (2 * n - 3).factorial := by exact_mod_cast hc.symm
  rw [hc', log_mul (by positivity) p3.ne', log_mul p1.ne' p2.ne']
  push_cast
  ring

/-- The energy bound for the angular trial space of degree `l` in dimension `2 n`, with the
radial factor supported in the outer layer of relative width `η`. -/
noncomputable def trialEnergy (n l : ℕ) (η : ℝ) : ℝ :=
  (π ^ 2 / η ^ 2 + (((l : ℝ) + (n - 1)) ^ 2 - 1 / 4) / (1 - η) ^ 2) / radiusSq (2 * n)

theorem energy_limit {a η : ℝ} (ha : 0 < a) :
    Tendsto (fun n : ℕ => trialEnergy n ⌊a * (2 * n)⌋₊ η / (2 * n)) atTop
      (𝓝 (2 * π * exp 1 * ((a + 1 / 2) ^ 2 / (1 - η) ^ 2))) := by
  have hn2 : Tendsto (fun n : ℕ => (2 : ℝ) * n) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num)
  have h1 : Tendsto (fun n : ℕ => (⌊a * (2 * n)⌋₊ : ℝ) / (2 * n)) atTop (𝓝 a) :=
    (tendsto_nat_floor_mul_div_atTop ha.le).comp hn2
  have hi : ∀ c : ℝ, Tendsto (fun n : ℕ => c / (2 * (n : ℝ))) atTop (𝓝 0) := fun c =>
    tendsto_const_nhds.div_atTop hn2
  have hr := radius_limit.inv₀ (by positivity)
  have hx := (((h1.add_const (1 / 2)).sub (hi 1)).pow 2).sub ((hi (1 / 2)).pow 2)
  have hy := ((hi (π / η)).pow 2).add (hx.div_const ((1 - η) ^ 2))
  have := hr.mul hy
  have e : (1 / (2 * π * exp 1))⁻¹ * (0 ^ 2 + ((a + 1 / 2 - 0) ^ 2 - 0 ^ 2) / (1 - η) ^ 2) =
      2 * π * exp 1 * ((a + 1 / 2) ^ 2 / (1 - η) ^ 2) := by
    rw [one_div, inv_inv]; ring
  rw [e] at this
  refine this.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have := radiusSq_pos (2 * n)
  rw [trialEnergy, inv_div]
  push_cast
  have e1 : (⌊a * (2 * (n : ℝ))⌋₊ / (2 * (n : ℝ)) + 1 / 2 - 1 / (2 * n)) ^ 2 - (1 / 2 / (2 * n)) ^ 2
      = (((⌊a * (2 * (n : ℝ))⌋₊ : ℝ) + (n - 1)) ^ 2 - 1 / 4) / (2 * n) ^ 2 := by
    field_simp; ring
  have e2 : (π / η / (2 * (n : ℝ))) ^ 2 = π ^ 2 / η ^ 2 / (2 * n) ^ 2 := by
    rw [div_pow, div_pow]
  have e3 : ∀ P X q r m : ℝ, 0 < r → 0 < m → m / r * (P / m ^ 2 + X / m ^ 2 / q) =
      (P + X / q) / r / m := by
    intro P X q r m hr hm
    rw [div_right_comm X, ← add_div]
    generalize P + X / q = Y
    field_simp
  rw [e1, e2]
  exact e3 _ _ _ _ _ this (by positivity)

/-- Sharpness of `π e / 6` across dimensions. `Z n s` is the heat trace of the unit-volume ball in
dimension `2 n`. The hypothesis `trial` is min-max on the angular trial spaces, keeping only a
binomial part of the multiplicity. If one constant `c` works in all these dimensions at all times,
then `c ≤ π e / 6`. -/
theorem sharp {c : ℝ} (Z : ℕ → ℝ → ℝ)
    (trial : ∀ n l : ℕ, 2 ≤ n → ∀ η s : ℝ, 0 < η → η < 1 → 0 < s →
      ((l + (2 * n - 3)).choose l : ℝ) * exp (-(s * trialEnergy n l η)) ≤ Z n s)
    (upper : ∀ n : ℕ, 2 ≤ n → ∀ s : ℝ, 0 < s →
      Z n s ≤ 1 / (4 * π * s) ^ (((2 * n : ℕ) : ℝ) / 2) * exp (-(c * (2 * n : ℕ) * s))) :
    c ≤ π * exp 1 / 6 := by
  refine constant_optimal fun s u hs hu hus => ?_
  have s0 := sinh_pos_iff.2 hu
  have ha : 0 < exp (-u) / (2 * sinh u) := by positivity
  rw [← entropy_saddle hu hus]
  set a := exp (-u) / (2 * sinh u)
  have key : ∀ η : ℝ, 0 < η → η < 1 →
      entropy a - s * (2 * π * exp 1 * ((a + 1 / 2) ^ 2 / (1 - η) ^ 2)) ≤
        -(1 / 2) * log (4 * π * s) - c * s := by
    intro η h0 h1
    refine le_of_tendsto ((choose_limit ha).sub ((energy_limit (η := η) ha).const_mul s)) ?_
    filter_upwards [eventually_ge_atTop 2] with n hn
    have hn' : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
    have b := (trial n ⌊a * (2 * n)⌋₊ hn η s h0 h1 hs).trans (upper n hn s hs)
    have p1 : (0 : ℝ) < ((⌊a * (2 * (n : ℝ))⌋₊ + (2 * n - 3)).choose ⌊a * (2 * (n : ℝ))⌋₊ : ℝ) := by
      exact_mod_cast Nat.choose_pos (Nat.le_add_right _ _)
    have b' := log_le_log (by positivity) b
    rw [log_mul p1.ne' (exp_pos _).ne', log_exp, log_mul (by positivity) (exp_pos _).ne', log_exp,
      one_div, log_inv, log_rpow (by positivity)] at b'
    push_cast at b'
    rw [← mul_div_assoc, ← sub_div, div_le_iff₀ (by positivity)]
    linarith
  have lim : Tendsto (fun η : ℝ => entropy a - s * (2 * π * exp 1 * ((a + 1 / 2) ^ 2 / (1 - η) ^ 2)))
      (𝓝[>] 0) (𝓝 (entropy a - s * (2 * π * exp 1 * ((a + 1 / 2) ^ 2 / (1 - 0) ^ 2)))) := by
    have h : Tendsto (fun η : ℝ => η) (𝓝[>] 0) (𝓝 0) := nhdsWithin_le_nhds
    exact ((((tendsto_const_nhds.div ((h.const_sub 1).pow 2) (by norm_num)).const_mul _).const_mul
      _).const_sub _)
  have := le_of_tendsto lim (by
    filter_upwards [Ioo_mem_nhdsGT one_pos] with η hη using key η hη.1 hη.2)
  rw [sub_zero, one_pow, div_one] at this
  linarith

end Heat

#print axioms Heat.envelope
#print axioms Heat.heat_bound
#print axioms Heat.heat_bound_volume
#print axioms Heat.sharp
#print axioms Heat.volume_unit_ball
#print axioms Heat.radius_limit
#print axioms Heat.gap_pos
