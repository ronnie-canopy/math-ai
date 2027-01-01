import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic

/-! Prepared for Lotfi Hermi. Section 2.3 of tex/moving-domains.tex. The product identity for the cost is an input from independent
bridge coordinates. The scalar response limits are the interval instances of (1.1). -/
open Filter Topology Finset Real
namespace BoxResponse
variable {ι : Type*} [Fintype ι]

/-- The common action coefficient q is tν²/8. No division by a direction component
is needed on an axis where that component vanishes. -/
theorem directional (C : ι → ℝ → ℝ) (B : ℝ → ℝ) (e R : ι → ℝ) {q : ℝ}
    (hq : 0 < q) (zero : ∀ i, C i 0 = 0)
    (product : ∀ a, B a = ∑ i, C i (a * e i))
    (response : ∀ i, Tendsto (fun a => C i a / (a^2*q)) (𝓝[≠] 0) (𝓝 (R i))) :
    Tendsto (fun a => B a / (a^2*q)) (𝓝[≠] 0) (𝓝 (∑ i, e i^2 * R i)) := by
  simp_rw [product, sum_div]
  refine tendsto_finsetSum _ fun i _ => ?_
  by_cases hi : e i = 0
  · simp [hi, zero]
  have h : Tendsto (fun a : ℝ => a * e i) (𝓝[≠] 0) (𝓝[≠] 0) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_, ?_⟩
    · simpa using (tendsto_nhdsWithin_of_tendsto_nhds (s := ({0} : Set ℝ)ᶜ)
        (tendsto_id.mul_const (e i) : Tendsto (fun a : ℝ => a * e i) (𝓝 0) (𝓝 (0 * e i))))
    · filter_upwards [self_mem_nhdsWithin] with a ha
      exact mul_ne_zero ha hi
  refine (((response i).comp h).const_mul (e i^2)).congr' ?_
  filter_upwards [self_mem_nhdsWithin] with a ha
  have ha' : a ≠ 0 := ha
  simp only [Function.comp_apply]
  field_simp

noncomputable def F (ν L j : ℝ) := (j*π^2/L^2)^2/((j*π^2/L^2)^2+ν^2)
noncomputable def c := 256/(27*π^2)

lemma mono {ν L D j : ℝ} (hn : 0 < ν) (hD : 0 < D) (hL : D ≤ L) (hj : 0 ≤ j) :
    F ν L j ≤ F ν D j := by
  have h : (j*π^2/L^2)^2 ≤ (j*π^2/D^2)^2 := by
    apply pow_le_pow_left₀ (by positivity)
    exact div_le_div_of_nonneg_left (by positivity) (by positivity) (by gcongr)
  unfold F
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg ν)]

/-- Uniform lower bound in terms of any upper bound L on the side lengths. -/
theorem longest {ν L : ℝ} (hn : 0 < ν) (D e R : ι → ℝ)
    (hD : ∀ i, 0 < D i) (hL : ∀ i, D i ≤ L) (unit : ∑ i, e i^2 = 1)
    (interval : ∀ i, c*F ν (D i) 3 + (1-c)*F ν (D i) 5 ≤ R i) :
    c*F ν L 3 + (1-c)*F ν L 5 ≤ ∑ i, e i^2 * R i := by
  have hc : 0 ≤ 1-c := by
    unfold c
    rw [sub_nonneg, div_le_one (by positivity)]
    nlinarith [Real.pi_gt_d2, sq_nonneg (π-3.14)]
  calc
    _ = ∑ i, e i^2 * (c*F ν L 3 + (1-c)*F ν L 5) := by rw [← sum_mul, unit, one_mul]
    _ ≤ _ := by
      refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (le_trans ?_ (interval i)) (sq_nonneg _)
      exact add_le_add (mul_le_mul_of_nonneg_left (mono hn (hD i) (hL i) (by norm_num))
        (by unfold c; positivity)) (mul_le_mul_of_nonneg_left (mono hn (hD i) (hL i) (by norm_num)) hc)

end BoxResponse
#print axioms BoxResponse.directional
#print axioms BoxResponse.longest
