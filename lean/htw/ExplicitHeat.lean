/-
Paper III, explicit heat correction. Written by Codex for review.
Run with Lean 4.37.1 in strict-dirichlet-polya-100m at commit
f842b58754311cb753d7de51c3919be0c518f9df after building Solution.
See notes/codex-htw-validation.md for the exact scope and run instructions.

Adapted from the budget, bounded-domain and normalization arguments in
StrictPolya/Endpoint/{Budget,Bounded,Normalize}.lean and Solution.lean.
Copyright (c) 2026 Quanyu Tang and Zuoqin Wang.
SPDX-License-Identifier: Apache-2.0
The changes keep two heat times, prove their comparison, adjust the constants
and transfer the later heat time to arbitrary finite-volume open sets.
-/
import Solution
import Mathlib.Tactic
noncomputable section
open HighDimPolya MeasureTheory
open scoped ENNReal
namespace StrictPolya
set_option maxHeartbeats 1200000
set_option backward.isDefEq.respectTransparency false
variable {d : ℕ} {Ω : Set (Ambient d)}

-- Two supporting-line inequalities at the middle time.
lemma twoSlopes {a b t u : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ht : a * (t - 1/4) ≤ b * (1/4 - u)) (x : ℝ) (hx : 0 ≤ x) :
    a * (1 - Real.exp (-t*x)) + b * (1 - Real.exp (-u*x)) ≤
      (a+b) * (1 - Real.exp (-(1/4)*x)) := by
  have tangent (v : ℝ) :
      Real.exp (-(1/4)*x) * ((1/4-v)*x + 1) ≤ Real.exp (-v*x) := by
    calc
      _ ≤ Real.exp (-(1/4)*x) * Real.exp ((1/4-v)*x) :=
        mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (Real.exp_pos _).le
      _ = _ := by rw [← Real.exp_add]; ring_nf
  have gain := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right ht hx)
    (Real.exp_pos (-(1/4)*x)).le
  linarith only [mul_le_mul_of_nonneg_left (tangent t) ha,
    mul_le_mul_of_nonneg_left (tangent u) hb, gain]

lemma timeComparison (hs : MeasurableSet Ω) (hf : volume Ω < ⊤)
    (hd : 100000000 ≤ d) {b t : ℝ} (hb : 0 ≤ b) (ht : 0 ≤ t)
    (h : 0.01347 * (t - 1/4) ≤ b * (1/4 - 0.00025)) :
    0.01347 * heatLoss Ω t ≤ 0.01347 * heatLoss Ω (1/4) + b * upperLoss Ω := by
  have hh := h.trans (mul_le_mul_of_nonneg_left
    (sub_le_sub_left (shortTime_lt hd).le (1/4)) hb)
  let F := fun (v : ℝ) (ξ : Ambient d) => ‖domainFourierIndicator Ω ξ‖ ^ 2 *
    (1 - Real.exp (-v * ‖ξ‖ ^ 2))
  have I (v : ℝ) (hv : 0 ≤ v) : Integrable (F v) (angularFrequencyMeasure d) :=
    integrable_heatLoss hs hf hv
  have haux : ∀ ξ, 0.01347 * F t ξ + b * F (shortTime d) ξ ≤
      (0.01347+b) * F (1/4) ξ := by
    intro ξ
    have h0 := mul_le_mul_of_nonneg_left
      (twoSlopes (by norm_num) hb hh (‖ξ‖^2) (sq_nonneg _))
      (sq_nonneg ‖domainFourierIndicator Ω ξ‖)
    dsimp [F]
    linarith only [h0]
  have i₁ := (I t ht).const_mul (0.01347:ℝ)
  have i₂ := (I _ (shortTime_pos hd).le).const_mul b
  have i₃ := (I (1/4) (by norm_num)).const_mul (0.01347+b)
  have j := integral_mono (i₁.add i₂) i₃ haux
  simp only [Pi.add_apply] at j
  rw [integral_add i₁ i₂, integral_const_mul, integral_const_mul, integral_const_mul] at j
  have hj := mul_le_mul_of_nonneg_left j (phaseDensity_nonneg d)
  unfold upperLoss heatLoss
  dsimp [F] at hj
  linarith only [hj]
#print axioms timeComparison

open Set Filter
open scoped Topology
-- Transfer the estimate to any positive energy, with the later heat time.
def corrected (Ω : Set (Space d)) (ρ z : ℝ) :=
  ρ ^ ((d:ℝ)/2) * upperTerm Ω 0.01347 (z/ρ)

lemma corrected_eq {ρ z : ℝ} (hr : 0 < ρ) (hz : 0 < z) :
    corrected Ω ρ z =
    omega d * z ^ ((d:ℝ)/2) / (2*Real.pi)^d *
      (vol Ω - 0.01347 * (vol Ω - heatContent Ω (ρ*d/(8*z)))) := by
  have h : (d:ℝ) / (8*(z/ρ)) = ρ*d/(8*z) := by field_simp
  unfold corrected upperTerm
  rw [h, Real.div_rpow hz.le hr.le]
  have hr' := Real.rpow_pos_of_pos hr ((d:ℝ)/2)
  field_simp

lemma corrected_half (hd : 0 < d) (ho : IsOpen Ω) (hf : volume Ω < ⊤)
    {ρ : ℝ} (hr : 0 < ρ) :
    corrected Ω ρ ((d:ℝ)/2) =
    weylTerm Ω ((d:ℝ)/2) - 0.01347 * heatLoss Ω (ρ/4) := by
  have hn : (0:ℝ) < d := by exact_mod_cast hd
  have hh : ρ*d/(8*((d:ℝ)/2)) = ρ/4 := by field_simp; ring
  rw [corrected_eq hr (by positivity), hh, heatLoss_eq ho.measurableSet hf (by positivity),
    ← phaseDensity_mul_volume]
  change phaseDensity d * (vol Ω - 0.01347 * (vol Ω - heatContent Ω (ρ/4))) =
    phaseDensity d * vol Ω - _
  ring

lemma transfer (hd : 0 < d) (ho : IsOpen Ω) (hf : volume Ω < ⊤)
    {ρ E : ℝ} (hr : 0 < ρ) (he : 0 < E)
    (middle : ∀ U : Set (Space d), volume U < ⊤ → IsOpen U → Bornology.IsBounded U →
      (count U ((d:ℝ)/2) : ℝ) ≤ weylTerm U ((d:ℝ)/2) - 0.01347 * heatLoss U (ρ/4)) :
    (count Ω E : ℝ) ≤ corrected Ω ρ E := by
  by_contra! h
  have hc : ContinuousAt (corrected Ω ρ) E :=
    continuousAt_const.mul ((upperTerm_continuousAt hd ho.measurableSet hf 0.01347
      (div_pos he hr)).comp (f := fun z : ℝ => z/ρ) (continuousAt_id.div_const ρ))
  have he' : ∀ᶠ z in 𝓝[>] E, corrected Ω ρ z < (count Ω E : ℝ) :=
    (hc.tendsto.mono_left nhdsWithin_le_nhds).eventually (gt_mem_nhds h)
  obtain ⟨z, hEz, hz⟩ := ((show ∀ᶠ z in 𝓝[>] E, E < z from self_mem_nhdsWithin).and he').exists
  obtain ⟨m, hm⟩ := (count_truncation ho hf hEz).exists
  let U := Ω ∩ Metric.ball 0 (m:ℝ)
  have hu : U ⊆ Ω := inter_subset_left
  have huopen : IsOpen U := ho.inter Metric.isOpen_ball
  have hfu := (measure_mono hu).trans_lt hf
  have hzu := he.trans hEz
  have hbad : corrected U ρ z < (count U z : ℝ) := by
    refine lt_of_le_of_lt ?_ (lt_of_lt_of_le hz (Nat.cast_le.mpr hm))
    exact mul_le_mul_of_nonneg_left (upperTerm_mono hd hu hf (by norm_num) (by norm_num)
      (div_pos hzu hr)) (by positivity)
  have hn : U.Nonempty := by
    by_contra! h0
    rw [h0, corrected, upperTerm_empty, count_empty, Nat.cast_zero, mul_zero] at hbad
    exact lt_irrefl _ hbad
  let b := Real.sqrt (((d:ℝ)/2)/z)
  have hb : 0 < b := by unfold b; positivity
  let A := AxisSimilarity.dilation d hb
  let V := A.P ⁻¹' U
  have hv : IsOpen V := huopen.preimage A.P.continuous
  have hp := huopen.measure_pos volume hn
  have hvol : volume V = A.k * volume U := A.volume_preimage huopen.measurableSet
  have hvp : 0 < volume V := hvol.symm ▸ ENNReal.mul_pos A.hk.ne' hp.ne'
  have hvf : volume V < ⊤ := hvol.symm ▸ ENNReal.mul_lt_top (lt_top_iff_ne_top.mpr A.hfin) hfu
  have hscale : b^2 * z = (d:ℝ)/2 := by
    unfold b
    rw [Real.sq_sqrt (by positivity), div_mul_cancel₀ _ hzu.ne']
  have reduced := middle V hvf hv (A.P.antilipschitzWith.isBounded_preimage
    (Metric.isBounded_ball.subset inter_subset_right))
  rw [← corrected_half hd hv hvf hr, ← hscale, count_eq hv hvf] at reduced
  rw [count_eq huopen hfu] at hbad
  have hb' : corrected U ρ z < corrected V ρ (b^2*z) :=
    hbad.trans_le ((Nat.cast_le.mpr (A.count_le huopen hfu hvf z)).trans reduced)
  have hw : weylTerm V (b^2*(z/ρ)) = weylTerm U (z/ρ) :=
    AxisSimilarity.dilation_weyl hb huopen.measurableSet (div_pos hzu hr)
  have hdef : heatDeficit V (b^2*(z/ρ)) = heatDeficit U (z/ρ) :=
    AxisSimilarity.dilation_deficit hd hb huopen.measurableSet (div_pos hzu hr)
  unfold corrected at hb'
  rw [mul_div_assoc, upperTerm_eq hp hfu, upperTerm_eq hvp hvf, hw, hdef] at hb'
  exact lt_irrefl _ hb'
#print axioms transfer

namespace Closing
open Rows Frames StrictPolya.Random
variable (hd : 100000000 ≤ d)
include hd

lemma keptBudget (hs : MeasurableSet Ω) (hf : volume Ω < ⊤)
    {b : ℝ}
    (hc : 65 / ((d:ℝ)*levelWidth^2) + 64000 / ((d:ℝ)*levelWidth) + b ≤ 0.566) :
    separation Ω + 0.137 * upperLoss Ω + restoration Ω ≤
    -(0.01347 * heatLoss Ω (1/4) + b * upperLoss Ω) := by
  have hi := upperLoss_nonneg hd hs hf
  have hm := mul_le_mul_of_nonneg_right hc hi
  have h := heatLoss_nonneg Ω (by norm_num : (0:ℝ) ≤ 1/4)
  have he : upperLoss Ω = heatLoss Ω (1/4) - heatLoss Ω (shortTime d) := rfl
  unfold separation Diagonal.pressureCost restoration
  norm_num
  linarith only [hm,h,he]

theorem retained (hf : volume Ω < ⊤) (ho : IsOpen Ω) (hΩ : Bornology.IsBounded Ω)
    {b t : ℝ} (hb : 0 ≤ b) (ht : 0 ≤ t)
    (hc : 65 / ((d:ℝ)*levelWidth^2) + 64000 / ((d:ℝ)*levelWidth) + b ≤ 0.566)
    (hslope : 0.01347 * (t - 1/4) ≤ b * (1/4 - 0.00025)) :
    (count Ω ((d:ℝ)/2) : ℝ) ≤
      weylTerm Ω ((d:ℝ)/2) - 0.01347 * heatLoss Ω t := by
  have h₁ := separated hd ho.measurableSet hf hΩ
  have h₂ := Signed.comparison hd ho.measurableSet hf
  have h₃ := Residual.restore ho.measurableSet hf hd (Rows.short_bound ho.measurableSet hf hd)
  have hbudget := keptBudget hd ho.measurableSet hf hc
  have h := ((((h₁.add h₂).add h₃).le hbudget).mono
    (g:=fun _ => (realDirichletCount ho hf ((d:ℝ)/2) : ℝ) - weylTerm Ω ((d:ℝ)/2))
    (rotated hd hf ho)).bound
  rw [count_eq ho hf]
  linarith only [h, timeComparison ho.measurableSet hf hd hb ht hslope]

omit hd in
lemma price {n : ℕ} (hn : n ≤ d) (hp : 0 < (n : ℝ)) :
    65 / ((d:ℝ)*levelWidth^2) + 64000 / ((d:ℝ)*levelWidth) ≤
    65 / ((n:ℝ)*levelWidth^2) + 64000 / ((n:ℝ)*levelWidth) := by
  have hn' : (n:ℝ) ≤ d := by exact_mod_cast hn
  have hw : 0 < levelWidth := by norm_num [levelWidth]
  exact add_le_add
    (div_le_div_of_nonneg_left (by norm_num) (by positivity)
      (mul_le_mul_of_nonneg_right hn' (sq_nonneg levelWidth)))
    (div_le_div_of_nonneg_left (by norm_num) (by positivity)
      (mul_le_mul_of_nonneg_right hn' hw.le))

theorem firstTime (hf : volume Ω < ⊤) (ho : IsOpen Ω) (hΩ : Bornology.IsBounded Ω) :
    (count Ω ((d:ℝ)/2) : ℝ) ≤
    weylTerm Ω ((d:ℝ)/2) - 0.01347 * heatLoss Ω (1.7/4) := by
  refine retained hd hf ho hΩ (b:=0.0098) (by norm_num) (by norm_num) ?_ (by norm_num)
  exact (add_le_add (price hd (by norm_num)) le_rfl).trans (by norm_num [levelWidth])

omit hd in
theorem secondTime (hd' : 200000000 ≤ d)
    (hf : volume Ω < ⊤) (ho : IsOpen Ω) (hΩ : Bornology.IsBounded Ω) :
    (count Ω ((d:ℝ)/2) : ℝ) ≤
    weylTerm Ω ((d:ℝ)/2) - 0.01347 * heatLoss Ω (22/4) := by
  have hd : 100000000 ≤ d := by omega
  refine retained hd hf ho hΩ (b:=0.287) (by norm_num) (by norm_num) ?_ (by norm_num)
  exact (add_le_add (price hd' (by norm_num)) le_rfl).trans (by norm_num [levelWidth])
end Closing

theorem explicitThirteen (hd : 100000000 ≤ d) (ho : IsOpen Ω) (hf : volume Ω < ⊤)
    (E : ℝ) (hE : 0 < E) :
    (count Ω E : ℝ) ≤ omega d * E ^ ((d : ℝ) / 2) / (2 * Real.pi) ^ d *
      (vol Ω - 13 / 1000 * (vol Ω - heatContent Ω ((d : ℝ) / (8 * E)))) := by
  exact Closing.global_bound hd hf ho (by norm_num : (0 : ℝ) ≤ 13/1000)
    (by norm_num) hE (fun hs hfin => Rows.short_bound hs hfin hd)

#print axioms explicitThirteen
#print axioms Closing.firstTime
#print axioms Closing.secondTime

theorem longerTime {ρ E : ℝ} (hE : 0 < E)
    (ho : IsOpen Ω) (hf : volume Ω < ⊤)
    (h : (100000000 ≤ d ∧ ρ = 1.7) ∨ (200000000 ≤ d ∧ ρ = 22)) :
    (count Ω E : ℝ) ≤ omega d * E ^ ((d : ℝ) / 2) / (2 * Real.pi) ^ d *
      (vol Ω - 0.01347 * (vol Ω - heatContent Ω (ρ*d/(8*E)))) := by
  have hr : 0 < ρ := by rcases h with ⟨_, rfl⟩ | ⟨_, rfl⟩ <;> norm_num
  rw [← corrected_eq hr hE]
  apply transfer (by rcases h with ⟨h₀,_⟩ | ⟨h₀,_⟩ <;> omega) ho hf hr hE
  intro U hfu hu hbu
  rcases h with ⟨hd,rfl⟩ | ⟨hd,rfl⟩
  · exact Closing.firstTime hd hfu hu hbu
  · exact Closing.secondTime hd hfu hu hbu

#print axioms longerTime
end StrictPolya
