import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi, by Claude. Scalar inequalities in Lemma 6.2 of
tex/tree-eigenvalue-ratios.tex, which compares the phases of one branch at two frequencies.
Not covered: the phase count, the differential comparison along edges and the theorem itself.
-/

noncomputable section
namespace TreeLeaves
open Real

/-- Increments of the tangent grow with the base point. -/
theorem tan_increment {s t d : ℝ} (hs : 0 ≤ s) (hst : s ≤ t) (hd : 0 ≤ d) (h : t + d < π / 2) :
    tan (s + d) - tan s ≤ tan (t + d) - tan t := by
  have inc : ∀ {x : ℝ}, 0 ≤ x → x + d < π / 2 →
      tan (x + d) - tan x = sin d / (cos x * cos (x + d)) := by
    intro x hx hxd
    have a : cos x ≠ 0 := (cos_pos_of_mem_Ioo ⟨by linarith [pi_pos], by linarith⟩).ne'
    have b : cos (x + d) ≠ 0 := (cos_pos_of_mem_Ioo ⟨by linarith [pi_pos], hxd⟩).ne'
    have e : sin d = sin (x + d) * cos x - cos (x + d) * sin x := by
      rw [← sin_sub]; congr 1; ring
    rw [tan_eq_sin_div_cos, tan_eq_sin_div_cos, e]
    field_simp
  rw [inc hs (by linarith), inc (hs.trans hst) h]
  have p : 0 < cos t := cos_pos_of_mem_Ioo ⟨by linarith [pi_pos], by linarith⟩
  have p' : 0 < cos (t + d) := cos_pos_of_mem_Ioo ⟨by linarith [pi_pos], h⟩
  have q : cos t ≤ cos s := cos_le_cos_of_nonneg_of_le_pi hs (by linarith [pi_pos]) hst
  have q' : cos (t + d) ≤ cos (s + d) :=
    cos_le_cos_of_nonneg_of_le_pi (by linarith) (by linarith [pi_pos]) (by linarith)
  exact div_le_div_of_nonneg_left (sin_nonneg_of_nonneg_of_le_pi hd (by linarith [pi_pos]))
    (mul_pos p p') (mul_le_mul q q' p'.le (p.le.trans q))

/-- Join of two branches without Dirichlet leaves, the second with phase at most π. -/
theorem join_long_short {t₁ t u d : ℝ} (h₁ : 0 ≤ t₁) (hd : 0 ≤ d)
    (h : t + d < π / 2) (ht : t₁ ≤ t) (add : tan t = tan t₁ + u) :
    tan (t₁ + d) + u ≤ tan (t + d) := by
  linarith [tan_increment h₁ ht hd h]

/-- Join of two branches without Dirichlet leaves, both with phase at least π. -/
theorem join_long_long {t₁ t₂ t d₁ d₂ : ℝ} (h₁ : 0 ≤ t₁) (h₂ : 0 ≤ t₂) (k₁ : 0 ≤ d₁)
    (k₂ : 0 ≤ d₂) (h : t + d₁ + d₂ < π / 2) (l₁ : t₁ ≤ t) (l₂ : t₂ ≤ t)
    (add : tan t = tan t₁ + tan t₂) :
    tan (t₁ + d₁) + tan (t₂ + d₂) ≤ tan (t + d₁ + d₂) := by
  linarith [tan_increment h₁ l₁ k₁ (by linarith), tan_increment h₂ (l₂.trans (by linarith)) k₂ h]

def ct (x : ℝ) : ℝ := cos x / sin x

/-- Join of a branch with and one without Dirichlet leaves, the second with phase at least π. -/
theorem join_mixed {q a a₁ t d : ℝ} (ht : 0 ≤ t) (hd : 0 ≤ d) (h₁ : 0 < q * a₁)
    (base : t ≤ π / 2 - q * a) (grow : d ≤ q * a - q * a₁) :
    tan (t + d) - tan t ≤ ct (q * a₁) - ct (q * a) := by
  have e : ∀ x : ℝ, ct x = tan (π / 2 - x) := by
    intro x; rw [tan_eq_sin_div_cos, sin_pi_div_two_sub, cos_pi_div_two_sub, ct]
  rw [e, e]
  have step := tan_increment (d := d) ht base hd (by linarith)
  have mono : tan (π / 2 - q * a + d) ≤ tan (π / 2 - q * a₁) := by
    rcases (show π / 2 - q * a + d ≤ π / 2 - q * a₁ by linarith).eq_or_lt with h | h
    · rw [h]
    · exact (tan_lt_tan_of_lt_of_lt_pi_div_two (by linarith [pi_pos]) (by linarith) h).le
  linarith

/-- The edge identity for branches without Dirichlet leaves. G is the barrier, r the number of leaves. -/
theorem edge_identity {q x G r : ℝ} (hr : r ≠ 0) :
    q * (1 + (G / r) ^ 2) / (1 + (x / r) ^ 2) * (1 + x ^ 2) - q * (1 + G ^ 2)
      = q * ((1 - 1 / r ^ 2) * (x ^ 2 - G ^ 2)) / (1 + (x / r) ^ 2) := by
  have : 1 + (x / r) ^ 2 ≠ 0 := by positivity
  field_simp
  ring

section quarter
variable {q : ℝ}

lemma sin_scale (hq : 0 < q) (hq1 : q ≤ 1) {x : ℝ} (hx : 0 < x) (hx' : x < π) :
    q * sin x ≤ sin (q * x) := by
  have c := strictConcaveOn_sin_Icc.concaveOn.2 (x := 0) (y := x) ⟨le_rfl, pi_pos.le⟩
    ⟨hx.le, hx'.le⟩ (sub_nonneg.mpr hq1) hq.le (by ring)
  simpa using c

lemma ct_deriv {x : ℝ} (h : sin x ≠ 0) : HasDerivAt ct (-1 / sin x ^ 2) x := by
  have d := (hasDerivAt_cos x).div (hasDerivAt_sin x) h
  have e : (-sin x * sin x - cos x * cos x) / sin x ^ 2 = -1 / sin x ^ 2 := by
    congr 1; nlinarith [sin_sq_add_cos_sq x]
  rw [e] at d
  exact d

/-- The scaled cotangent minus its linear part increases on (0, π). -/
lemma gap_mono (hq : 0 < q) (hq1 : q ≤ 1) :
    MonotoneOn (fun x => ct (q * x) - ct x / q) (Set.Ioo 0 π) := by
  have der : ∀ x ∈ Set.Ioo (0 : ℝ) π,
      HasDerivAt (fun x => ct (q * x) - ct x / q) (-1 / sin (q * x) ^ 2 * q - -1 / sin x ^ 2 / q) x := by
    intro x hx
    have s := sin_pos_of_pos_of_lt_pi hx.1 hx.2
    have s' : 0 < sin (q * x) := lt_of_lt_of_le (mul_pos hq s) (sin_scale hq hq1 hx.1 hx.2)
    have inner : HasDerivAt (fun x => q * x) q x := by simpa using (hasDerivAt_id x).const_mul q
    exact ((ct_deriv s'.ne').comp x inner).sub ((ct_deriv s.ne').div_const q)
  apply monotoneOn_of_deriv_nonneg (convex_Ioo 0 π)
  · exact fun x hx => (der x hx).continuousAt.continuousWithinAt
  · intro x hx
    rw [interior_Ioo] at hx
    exact (der x hx).differentiableAt.differentiableWithinAt
  · intro x hx
    rw [interior_Ioo] at hx
    rw [(der x hx).deriv]
    have s := sin_pos_of_pos_of_lt_pi hx.1 hx.2
    have l := sin_scale hq hq1 hx.1 hx.2
    have s' : 0 < sin (q * x) := lt_of_lt_of_le (mul_pos hq s) l
    have l2 : (q * sin x) ^ 2 ≤ sin (q * x) ^ 2 := pow_le_pow_left₀ (mul_pos hq s).le l 2
    have e : -1 / sin (q * x) ^ 2 * q - -1 / sin x ^ 2 / q
        = (sin (q * x) ^ 2 - (q * sin x) ^ 2) / (sin (q * x) ^ 2 * sin x ^ 2 * q) := by
      field_simp
      ring
    rw [e]
    exact div_nonneg (sub_nonneg.mpr l2) (by positivity)

/-- tan (q y) ≤ q tan y, written with cotangents. -/
lemma ct_scale (hq : 0 < q) (hq1 : q ≤ 1) {y : ℝ} (hy : 0 < y) (hy' : y < π / 2) :
    ct y / q ≤ ct (q * y) := by
  have der : ∀ x ∈ Set.Ico (0 : ℝ) (π / 2), HasDerivAt (fun x => q * tan x - tan (q * x))
      (q * (1 / cos x ^ 2) - 1 / cos (q * x) ^ 2 * q) x := by
    intro x hx
    have qx : q * x ≤ x := mul_le_of_le_one_left hx.1 hq1
    have c : cos x ≠ 0 := (cos_pos_of_mem_Ioo ⟨by linarith [hx.1, pi_pos], hx.2⟩).ne'
    have c' : cos (q * x) ≠ 0 :=
      (cos_pos_of_mem_Ioo ⟨by linarith [mul_nonneg hq.le hx.1, pi_pos], by linarith [hx.2]⟩).ne'
    have inner : HasDerivAt (fun x => q * x) q x := by simpa using (hasDerivAt_id x).const_mul q
    exact ((hasDerivAt_tan c).const_mul q).sub ((hasDerivAt_tan c').comp x inner)
  have mono : MonotoneOn (fun x => q * tan x - tan (q * x)) (Set.Ico 0 (π / 2)) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ico 0 (π / 2))
    · exact fun x hx => (der x hx).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Ico] at hx
      exact (der x ⟨hx.1.le, hx.2⟩).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Ico] at hx
      rw [(der x ⟨hx.1.le, hx.2⟩).deriv]
      have qx : q * x ≤ x := mul_le_of_le_one_left hx.1.le hq1
      have c : 0 < cos x := cos_pos_of_mem_Ioo ⟨by linarith [hx.1, pi_pos], hx.2⟩
      have l : cos x ≤ cos (q * x) :=
        cos_le_cos_of_nonneg_of_le_pi (mul_pos hq hx.1).le (by linarith [hx.2, pi_pos]) qx
      have l2 : 1 / cos (q * x) ^ 2 ≤ 1 / cos x ^ 2 :=
        one_div_le_one_div_of_le (by positivity) (pow_le_pow_left₀ c.le l 2)
      nlinarith
  have key := mono ⟨le_rfl, by linarith [pi_pos]⟩ ⟨hy.le, hy'⟩ hy.le
  simp only [mul_zero, tan_zero, sub_zero] at key
  have qy : q * y ≤ y := mul_le_of_le_one_left hy.le hq1
  have t : 0 < tan (q * y) := tan_pos_of_pos_of_lt_pi_div_two (mul_pos hq hy) (by linarith)
  have e : ∀ x : ℝ, ct x = 1 / tan x := by
    intro x; rw [tan_eq_sin_div_cos, one_div_div, ct]
  rw [e, e, div_div]
  exact one_div_le_one_div_of_le t (by linarith)

/-- Join of two branches with Dirichlet leaves and phases below π/2, at a scaled frequency. -/
theorem join_quarter (hq : 0 < q) (hq1 : q ≤ 1) {x y z : ℝ} (hx : x < π) (hy : 0 < y)
    (hy' : y < π / 2) (hz : 0 < z) (hzx : z ≤ x) (h : ct z = ct x + ct y) :
    ct (q * z) ≤ ct (q * x) + ct (q * y) := by
  have m := gap_mono hq hq1 ⟨hz, by linarith⟩ ⟨by linarith, hx⟩ hzx
  have s := ct_scale hq hq1 hy hy'
  simp only at m
  rw [h, add_div] at m
  linarith

end quarter
end TreeLeaves

#print axioms TreeLeaves.tan_increment
#print axioms TreeLeaves.join_long_short
#print axioms TreeLeaves.join_long_long
#print axioms TreeLeaves.join_mixed
#print axioms TreeLeaves.edge_identity
#print axioms TreeLeaves.join_quarter
/-! Prepared for Lotfi Hermi by Codex. Algebra in the comparison at distinct
nodal cuts in notes/ashbaugh-ratios.md. The differential equation, the
trigonometric bounds on the loads and the spectral arguments are external. -/
namespace TreeLeaves

/-- The cost at a join is dominated by the two incoming costs. -/
theorem join_pin_cost {a b d e f : ℝ} (hd : 0 < d) (he : 0 < e) (hf : d + e ≤ f) :
    (1 + (a + b)^2) / f ≤ (1 + a^2) / d + (1 + b^2) / e := by
  calc
    _ ≤ (1 + (a + b)^2) / (d + e) :=
      div_le_div_of_nonneg_left (by positivity) (by positivity) hf
    _ ≤ _ := by
      field_simp
      nlinarith [sq_nonneg (a*e-b*d), sq_nonneg d, sq_nonneg e, mul_pos hd he]

/-- G'(t) t² dominates q G(t)² for the Neumann envelope of r leaves. -/
theorem envelope_square {r t g q p : ℝ} (hq : 0 ≤ q) (hg : 0 ≤ g) (ht : g ≤ t)
    (hp : p * (r^2 + t^2) = q * (r^2 + g^2)) (hr : 0 < r) :
    q*g^2 ≤ p*t^2 := by
  have h : 0 ≤ q*r^2*(t^2-g^2) :=
    mul_nonneg (by positivity) (sub_nonneg.mpr (pow_le_pow_left₀ hg ht 2))
  apply le_of_mul_le_mul_right _ (show 0 < r^2+t^2 by positivity)
  nlinarith only [h, congrArg (fun z : ℝ => z*t^2) hp]

/-- Supersolution for the difference of the two low frequency cotangents.
Here p = G'(t), g = G(t), x and y are the pruned high and low cotangents. -/
theorem pruned_edge {x y q t p g : ℝ} (hy : 0 ≤ q*y) (hx : x ≤ q*y)
    (hpt : 0 ≤ p*t) (hc : p*t ≤ g) (hs : q*g^2 ≤ p*t^2) :
    q*(g^2-2*y*g) ≤ p*(t^2-2*x*t) := by
  have aux : x*(p*t) ≤ (q*y)*g :=
    (mul_le_mul_of_nonneg_right hx hpt).trans (mul_le_mul_of_nonneg_left hc hy)
  linarith

end TreeLeaves

#print axioms TreeLeaves.join_pin_cost
#print axioms TreeLeaves.envelope_square
#print axioms TreeLeaves.pruned_edge
