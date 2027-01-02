import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi, by Claude. Scalar inequalities in Lemma 6.2 of
tex/tree-eigenvalue-ratios.tex, which compares the phases of one branch at two frequencies.
Not covered: the phase count, the differential comparison along edges and the theorem itself.
The last part has the estimate (7.1) for a cycle, the loop estimate (L6) and the balancing in (C2)
from the notes. For tex/graph-ratio-growth.tex it has the envelope, interval extension and conclusion
of Theorem 1.1 from their stated inputs, and the type Branch shows that the far end
in Remark 3.2 has the least torsional deficit, given the least lengths. For Theorem 1.2 it has the last
estimate. For tex/graph-cycle-cost.tex it has the loss at one join and scalar steps for the savings.
For Steps 11 to 13 of notes/graph-cycle-cost.md it has the balance at a vertex, inequality (A) and the
arithmetic of the counterexample, and for Step 14 the largest gain of one ring and the sum over the sides
of a polygon. Estimates marked as belonging to an earlier proof are not used in the paper now.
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
/-- Two phases and one edge. The product criterion for a pair of vertices. -/
theorem pair_phase (x a b : ℝ) :
    Real.sin (x + a) * Real.sin (x + b) - Real.sin a * Real.sin b
      = Real.sin x * Real.sin (x + a + b) := by
  have h := Real.sin_sq_add_cos_sq x
  simp only [Real.sin_add, Real.cos_add]
  linear_combination (Real.sin a * Real.sin b) * h

/-- Three long edges in a triangle. Here `t` is the room left for the short edges. -/
theorem triangle_budget {a b t : ℝ} (hb : 0 < b) (hab : b ≤ a) (hs : a + b < Real.pi)
    (ht : 0 < t) (hd : t = a + 2 * b - Real.pi) :
    Real.cos a * Real.sin t * Real.sin b ≤ Real.sin (a + b) * Real.sin a := by
  have sa : 0 < Real.sin a := Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
  have sb : 0 < Real.sin b := Real.sin_pos_of_pos_of_lt_pi hb (by linarith)
  have ss : 0 < Real.sin (a + b) := Real.sin_pos_of_pos_of_lt_pi (by linarith) hs
  have st : 0 < Real.sin t := Real.sin_pos_of_pos_of_lt_pi ht (by linarith)
  rcases le_or_gt (Real.pi / 2) a with h | h
  · have ca : Real.cos a ≤ 0 :=
      Real.cos_nonpos_of_pi_div_two_le_of_le h (by linarith [Real.pi_pos])
    nlinarith [mul_pos st sb, mul_pos ss sa]
  · have ca : 0 ≤ Real.cos a := Real.cos_nonneg_of_mem_Icc ⟨by linarith, h.le⟩
    have cb : 0 ≤ Real.cos b := Real.cos_nonneg_of_mem_Icc ⟨by linarith, by linarith⟩
    have h1 : Real.sin t ≤ Real.sin b :=
      Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith) (by linarith) (by linarith)
    have h2 : Real.sin b ≤ Real.sin a :=
      Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith) (by linarith) hab
    have h3 : Real.cos a * Real.sin t ≤ Real.sin (a + b) := by
      rw [Real.sin_add]
      nlinarith [mul_le_mul_of_nonneg_left h1 ca, mul_nonneg sa.le cb]
    exact mul_le_mul h3 h2 sb.le ss.le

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

/-! Prepared for Lotfi Hermi, by Claude. Cycles, loops, balanced splits and many Neumann leaves. -/
noncomputable section
namespace TreeLeaves
open Real

/-- Phase of a Neumann arm of length u with doubled flux, continuous through the poles. -/
def phi (u : ℝ) : ℝ := u + arctan (sin (2 * u) / (3 - cos (2 * u)))

lemma phi_den (u : ℝ) : 0 < 3 - cos (2 * u) := by linarith [cos_le_one (2 * u)]

theorem tan_phi {u : ℝ} (h : cos u ≠ 0) : tan (phi u) = 2 * tan u := by
  have e : sin (2 * u) / (3 - cos (2 * u)) = sin u * cos u / (1 + sin u ^ 2) := by
    have := (phi_den u).ne'
    have h1 : 1 + sin u ^ 2 ≠ 0 := by positivity
    rw [div_eq_div_iff this h1, sin_two_mul, cos_two_mul, cos_sq']
    ring
  have h1 : 1 + sin u ^ 2 ≠ 0 := by positivity
  set y := sin u * cos u / (1 + sin u ^ 2) with hy
  have hr : √(1 + y ^ 2) ≠ 0 := by positivity
  have s : sin u + cos u * y = 2 * sin u / (1 + sin u ^ 2) := by
    rw [hy, eq_div_iff h1]; field_simp; linear_combination sin u * sin_sq_add_cos_sq u
  have c : cos u - sin u * y = cos u / (1 + sin u ^ 2) := by
    rw [hy]; field_simp; ring
  rw [phi, e, tan_eq_sin_div_cos, sin_add, cos_add, sin_arctan, cos_arctan, tan_eq_sin_div_cos]
  have s' : sin u * (1 / √(1 + y ^ 2)) + cos u * (y / √(1 + y ^ 2))
      = (2 * sin u / (1 + sin u ^ 2)) / √(1 + y ^ 2) := by rw [← s]; ring
  have c' : cos u * (1 / √(1 + y ^ 2)) - sin u * (y / √(1 + y ^ 2))
      = (cos u / (1 + sin u ^ 2)) / √(1 + y ^ 2) := by rw [← c]; ring
  rw [s', c']
  field_simp

theorem phi_deriv (u : ℝ) : HasDerivAt phi (4 / (5 - 3 * cos (2 * u))) u := by
  have two : HasDerivAt (fun u : ℝ => 2 * u) 2 u := by simpa using (hasDerivAt_id u).const_mul 2
  have hn := (hasDerivAt_sin (2 * u)).comp u two
  have hd := ((hasDerivAt_cos (2 * u)).comp u two).const_sub 3
  have h := (hasDerivAt_id u).add ((hn.div hd (phi_den u).ne').arctan)
  refine h.congr_deriv ?_
  have a := (phi_den u).ne'
  have b : 5 - 3 * cos (2 * u) ≠ 0 := by linarith [cos_le_one (2 * u)] |> ne_of_gt
  have t := sin_sq_add_cos_sq (2 * u)
  have sq : 1 + (sin (2 * u) / (3 - cos (2 * u))) ^ 2
      = 2 * (5 - 3 * cos (2 * u)) / (3 - cos (2 * u)) ^ 2 := by
    rw [div_pow, eq_div_iff (pow_ne_zero 2 a), add_mul, div_mul_cancel₀ _ (pow_ne_zero 2 a)]
    linear_combination t
  change 1 + 1 / (1 + (sin (2 * u) / (3 - cos (2 * u))) ^ 2) * ((cos (2 * u) * 2 *
    (3 - cos (2 * u)) - sin (2 * u) * -(-sin (2 * u) * 2)) / (3 - cos (2 * u)) ^ 2) = _
  rw [sq]
  field_simp
  linear_combination -t

lemma phi_diff : Differentiable ℝ phi := fun u => (phi_deriv u).differentiableAt
lemma phi_den' (u : ℝ) : 0 < 5 - 3 * cos (2 * u) := by linarith [cos_le_one (2 * u)]

theorem phi_add_pi (u : ℝ) : phi (u + π) = phi u + π := by
  have e : 2 * (u + π) = 2 * u + 2 * π := by ring
  rw [phi, phi, e, sin_add_two_pi, cos_add_two_pi]; ring

lemma phi_add_nat (u : ℝ) (n : ℕ) : phi (u + n * π) = phi u + n * π := by
  induction n with
  | zero => simp
  | succ n ih =>
    have e : u + ((n + 1 : ℕ) : ℝ) * π = u + n * π + π := by push_cast; ring
    rw [e, phi_add_pi, ih]; push_cast; ring

/-- φ' ≤ 2. -/
lemma phi_le {u v : ℝ} (h : u ≤ v) : phi v - phi u ≤ 2 * (v - u) := by
  have m : Monotone (fun u => 2 * u - phi u) := by
    apply monotone_of_deriv_nonneg ((differentiable_id.const_mul 2).sub phi_diff)
    intro x
    have d : HasDerivAt (fun u => 2 * u - phi u) (2 * 1 - 4 / (5 - 3 * cos (2 * x))) x :=
      ((hasDerivAt_id x).const_mul 2).sub (phi_deriv x)
    refine (?_ : (0 : ℝ) ≤ _).trans_eq d.deriv.symm
    rw [ sub_nonneg, div_le_iff₀ (phi_den' x)]
    linarith [cos_le_one (2 * x)]
  have := m h
  simp only at this
  linarith

/-- φ' ≥ 1/2. -/
lemma phi_ge {u v : ℝ} (h : u ≤ v) : (v - u) / 2 ≤ phi v - phi u := by
  have m : Monotone (fun u => phi u - u / 2) := by
    apply monotone_of_deriv_nonneg (phi_diff.sub (differentiable_id.div_const 2))
    intro x
    have d : HasDerivAt (fun u => phi u - u / 2) (4 / (5 - 3 * cos (2 * x)) - 1 / 2) x :=
      (phi_deriv x).sub ((hasDerivAt_id x).div_const 2)
    refine (?_ : (0 : ℝ) ≤ _).trans_eq d.deriv.symm
    rw [ sub_nonneg, div_le_div_iff₀ two_pos (phi_den' x)]
    linarith [neg_one_le_cos (2 * x)]
  have := m h
  simp only at this
  linarith

/-- Inequality (7.1) on the first half turn. The maximum is at u = π - x. -/
theorem loop_first {k q x u : ℝ} (hq : 0 < q) (hq1 : q < 1) (hx : x * (1 + q) = q * π)
    (root : (k - 1) * x + phi x = π / 2) (hu : 0 ≤ u) (hu' : u ≤ π) :
    phi (q * u) - q * phi u ≤ π / 2 - q * (k - 1 / 2) * π := by
  set g : ℝ → ℝ := fun u => phi (q * u) - q * phi u with hg
  have der : ∀ v, HasDerivAt g
      (4 / (5 - 3 * cos (2 * (q * v))) * q - q * (4 / (5 - 3 * cos (2 * v)))) v := by
    intro v
    have inner : HasDerivAt (fun u => q * u) q v := by simpa using (hasDerivAt_id v).const_mul q
    exact ((phi_deriv (q * v)).comp v inner).sub ((phi_deriv v).const_mul q)
  have cont : Continuous g := continuous_iff_continuousAt.2 fun v => (der v).continuousAt
  have diff : Differentiable ℝ g := fun v => (der v).differentiableAt
  have fac : ∀ v, cos (2 * (q * v)) - cos (2 * v) = 2 * sin ((1 + q) * v) * sin ((1 - q) * v) := by
    intro v
    have a : 2 * (q * v) = (1 + q) * v - (1 - q) * v := by ring
    have b : 2 * v = (1 + q) * v + (1 - q) * v := by ring
    rw [a, b, cos_sub, cos_add]; ring
  have top : (1 + q) * (π - x) = π := by linarith
  have xpos : 0 < x := by
    by_contra h
    have : 0 < q * π := mul_pos hq pi_pos
    nlinarith
  have val : g (π - x) = π / 2 - q * (k - 1 / 2) * π := by
    have e : q * (π - x) = x := by linarith
    have r : phi (π - x) = π - phi x := by
      have a : 2 * (π - x) = 2 * π - 2 * x := by ring
      rw [phi, phi, a, sin_two_pi_sub, cos_two_pi_sub, neg_div, arctan_neg]; ring
    simp only [hg]
    rw [e, r, show phi x = π / 2 - (k - 1) * x by linarith]
    linear_combination (-(k - 1)) * hx
  rw [← val]
  have sgn : ∀ v, 0 ≤ v → v ≤ π → 0 ≤ sin ((1 - q) * v) := fun v h h' =>
    sin_nonneg_of_nonneg_of_le_pi (mul_nonneg (by linarith) h) (by nlinarith)
  rcases le_total u (π - x) with h | h
  · have m : MonotoneOn g (Set.Icc 0 (π - x)) := by
      apply monotoneOn_of_deriv_nonneg (convex_Icc _ _) cont.continuousOn diff.differentiableOn
      intro v hv
      rw [interior_Icc] at hv
      have s : 0 ≤ sin ((1 + q) * v) := sin_nonneg_of_nonneg_of_le_pi
        (mul_nonneg (by linarith) hv.1.le) (by nlinarith [hv.2])
      have f := fac v
      have p := mul_nonneg (mul_nonneg two_pos.le s) (sgn v hv.1.le (by linarith [hv.2]))
      have := div_le_div_of_nonneg_left (by norm_num : (0 : ℝ) ≤ 4) (phi_den' (q * v))
        (show 5 - 3 * cos (2 * (q * v)) ≤ 5 - 3 * cos (2 * v) by linarith)
      rw [(der v).deriv]
      nlinarith
    exact m ⟨hu, h⟩ ⟨by linarith, le_rfl⟩ h
  · have m : AntitoneOn g (Set.Icc (π - x) π) := by
      apply antitoneOn_of_deriv_nonpos (convex_Icc _ _) cont.continuousOn diff.differentiableOn
      intro v hv
      rw [interior_Icc] at hv
      have v0 : 0 ≤ v := by nlinarith [hv.1, pi_pos]
      have s : sin ((1 + q) * v) ≤ 0 := by
        have : 0 ≤ sin ((1 + q) * v - π) := sin_nonneg_of_nonneg_of_le_pi
          (by nlinarith [hv.1]) (by nlinarith [hv.2])
        rw [sin_sub_pi] at this; linarith
      have f := fac v
      have p := mul_nonneg (mul_nonneg two_pos.le (neg_nonneg.2 s)) (sgn v v0 hv.2.le)
      have := div_le_div_of_nonneg_left (by norm_num : (0 : ℝ) ≤ 4) (phi_den' v)
        (show 5 - 3 * cos (2 * v) ≤ 5 - 3 * cos (2 * (q * v)) by nlinarith)
      rw [(der v).deriv]
      nlinarith
    exact m ⟨le_rfl, by linarith⟩ ⟨h, hu'⟩ h

/-- Inequality (7.1) for every half length u of the cycle. -/
theorem loop_estimate {k q x u : ℝ} (hq : 0 < q) (hq1 : q < 1) (hx : x * (1 + q) = q * π)
    (root : (k - 1) * x + phi x = π / 2) (hu : 0 ≤ u) :
    phi (q * u) - q * (phi u + π * ⌊u / π⌋₊) ≤ π / 2 - q * (k - 1 / 2) * π := by
  set n := ⌊u / π⌋₊
  have lo : (n : ℝ) * π ≤ u := (le_div_iff₀ pi_pos).1 (Nat.floor_le (by positivity))
  have hi : u < (n + 1) * π := (div_lt_iff₀ pi_pos).1 (Nat.lt_floor_add_one _)
  have base := loop_first (u := u - n * π) hq hq1 hx root (by linarith) (by linarith)
  have turn : phi u = phi (u - n * π) + n * π := by
    rw [← phi_add_nat]; congr 1; ring
  have step := phi_le (show q * (u - n * π) ≤ q * u by
    nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) n) pi_pos.le])
  rw [turn]
  nlinarith

lemma ct_sub {x y : ℝ} (hx : sin x ≠ 0) (hy : sin y ≠ 0) :
    ct x - ct y = sin (y - x) / (sin x * sin y) := by
  rw [ct, ct, sin_sub]; field_simp

lemma ct_anti {x y : ℝ} (hx : 0 < x) (hxy : x ≤ y) (hy : y < π) : ct y ≤ ct x := by
  have a := sin_pos_of_pos_of_lt_pi hx (by linarith)
  have b := sin_pos_of_pos_of_lt_pi (by linarith) hy
  have := ct_sub a.ne' b.ne'
  have c : 0 ≤ sin (y - x) := sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith)
  linarith [div_nonneg c (mul_pos a b).le]

/-- Superadditivity of B(d) = cot (K - q d) - cot K. -/
theorem budget_superadd {K x y : ℝ} (hK : K ≤ π / 2) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : x + y < K) :
    (ct (K - x) - ct K) + (ct (K - y) - ct K) ≤ ct (K - (x + y)) - ct K := by
  have e : ∀ x : ℝ, ct x = tan (π / 2 - x) := by
    intro x; rw [tan_eq_sin_div_cos, sin_pi_div_two_sub, cos_pi_div_two_sub, ct]
  have := tan_increment (s := π / 2 - K) (t := π / 2 - K + x) (d := y)
    (by linarith) (by linarith) hy (by linarith)
  rw [e, e, e, e, show π / 2 - (K - x) = π / 2 - K + x by ring,
    show π / 2 - (K - y) = π / 2 - K + y by ring,
    show π / 2 - (K - (x + y)) = π / 2 - K + x + y by ring]
  linarith

/-- The comparison behind (L6), with the least possible excess (u - π/2)/2. -/
theorem loop_budget_aux {q K u : ℝ} (hq : 0 < q) (hK : K ≤ 1 / 2)
    (start : 2 * sin K ≤ cos (q * (π / 2))) (hu : π / 2 ≤ u) (hqu : q * u ≤ 1 / 2)
    (hKu : q * ((u - π / 2) / 2) < K) :
    2 * tan (q * u) - 2 * tan (q * (π / 2)) ≤ ct (K - q * ((u - π / 2) / 2)) - ct K := by
  have pi3 := pi_gt_three
  have arg : ∀ v ∈ Set.Icc (π / 2) u, 0 < q * v ∧ q * v ≤ 1 / 2 ∧
      0 < K - q * ((v - π / 2) / 2) ∧ K - q * ((v - π / 2) / 2) ≤ 1 / 2 := by
    intro v hv
    have a : q * v ≤ q * u := mul_le_mul_of_nonneg_left hv.2 hq.le
    have b : 0 ≤ q * ((v - π / 2) / 2) := mul_nonneg hq.le (by linarith [hv.1])
    have c : q * ((v - π / 2) / 2) ≤ q * ((u - π / 2) / 2) :=
      mul_le_mul_of_nonneg_left (by linarith [hv.2]) hq.le
    exact ⟨mul_pos hq (by linarith [hv.1]), by linarith, by linarith, by linarith⟩
  have inner : ∀ v, HasDerivAt (fun v => q * v) q v := fun v => by
    simpa using (hasDerivAt_id v).const_mul q
  have inner' : ∀ v, HasDerivAt (fun v => K - q * ((v - π / 2) / 2)) (-(q / 2)) v := fun v => by
    have := ((((hasDerivAt_id v).sub_const (π / 2)).div_const 2).const_mul q).const_sub K
    exact this.congr_deriv (by ring)
  -- the pointwise inequality 2 sin h ≤ cos (q s)
  have point : ∀ v ∈ Set.Icc (π / 2) u,
      2 * sin (K - q * ((v - π / 2) / 2)) ≤ cos (q * v) := by
    have d : ∀ v, HasDerivAt (fun v => cos (q * v) - 2 * sin (K - q * ((v - π / 2) / 2)))
        (-sin (q * v) * q - 2 * (cos (K - q * ((v - π / 2) / 2)) * -(q / 2))) v := fun v =>
      ((hasDerivAt_cos _).comp v (inner v)).sub (((hasDerivAt_sin _).comp v (inner' v)).const_mul 2)
    have m : MonotoneOn (fun v => cos (q * v) - 2 * sin (K - q * ((v - π / 2) / 2)))
        (Set.Icc (π / 2) u) := by
      apply monotoneOn_of_deriv_nonneg (convex_Icc _ _)
      · exact fun v _ => (d v).continuousAt.continuousWithinAt
      · exact fun v _ => (d v).differentiableAt.differentiableWithinAt
      · intro v hv
        obtain ⟨a, b, c, e⟩ := arg v (interior_subset hv)
        have s : sin (q * v) ≤ cos (K - q * ((v - π / 2) / 2)) := by
          rw [← sin_pi_div_two_sub]
          exact sin_le_sin_of_le_of_le_pi_div_two (by linarith) (by linarith) (by linarith)
        rw [(d v).deriv]
        nlinarith
    intro v hv
    have := m ⟨le_rfl, hu⟩ hv hv.1
    simp only [sub_self, zero_div, mul_zero, sub_zero] at this
    linarith
  have d : ∀ v ∈ Set.Icc (π / 2) u,
      HasDerivAt (fun v => ct (K - q * ((v - π / 2) / 2)) - 2 * tan (q * v))
        (-1 / sin (K - q * ((v - π / 2) / 2)) ^ 2 * -(q / 2)
          - 2 * (1 / cos (q * v) ^ 2 * q)) v := by
    intro v hv
    obtain ⟨a, b, c, e⟩ := arg v hv
    have s : sin (K - q * ((v - π / 2) / 2)) ≠ 0 :=
      (sin_pos_of_pos_of_lt_pi c (by linarith)).ne'
    have t : cos (q * v) ≠ 0 := (cos_pos_of_mem_Ioo ⟨by linarith, by linarith⟩).ne'
    exact ((ct_deriv s).comp v (inner' v)).sub
      (((hasDerivAt_tan t).comp v (inner v)).const_mul 2)
  have m : MonotoneOn (fun v => ct (K - q * ((v - π / 2) / 2)) - 2 * tan (q * v))
      (Set.Icc (π / 2) u) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc _ _)
    · exact fun v hv => (d v hv).continuousAt.continuousWithinAt
    · exact fun v hv => (d v (interior_subset hv)).differentiableAt.differentiableWithinAt
    · intro v hv
      have hv := interior_subset hv
      obtain ⟨a, b, c, e⟩ := arg v hv
      have s : 0 < sin (K - q * ((v - π / 2) / 2)) := sin_pos_of_pos_of_lt_pi c (by linarith)
      have t : 0 < cos (q * v) := cos_pos_of_mem_Ioo ⟨by linarith, by linarith⟩
      have sq := pow_le_pow_left₀ (by positivity) (point v hv) 2
      have r : 1 / cos (q * v) ^ 2 ≤ 1 / (2 * sin (K - q * ((v - π / 2) / 2))) ^ 2 :=
        one_div_le_one_div_of_le (by positivity) sq
      have r' : 1 / (2 * sin (K - q * ((v - π / 2) / 2))) ^ 2
          = 1 / sin (K - q * ((v - π / 2) / 2)) ^ 2 / 4 := by field_simp; norm_num
      rw [(d v hv).deriv, neg_div]
      rw [r'] at r
      nlinarith
  have := m ⟨le_rfl, hu⟩ ⟨hu, le_rfl⟩ hu
  simp only [sub_self, zero_div, mul_zero, sub_zero] at this
  linarith

lemma phi_half : phi (π / 2) = π / 2 := by
  rw [phi, show 2 * (π / 2) = π by ring, sin_pi, zero_div, arctan_zero, add_zero]

/-- Inequality (L6) for a loop of half length u ≥ π/2. The number d is its phase minus π. -/
theorem loop_budget {q K u d : ℝ} (hq : 0 < q) (hK : K ≤ 1 / 2)
    (start : 2 * sin K ≤ cos (q * (π / 2))) (hu : π / 2 ≤ u) (hqu : q * u ≤ 1 / 2)
    (hd : d = phi u + π * ⌊u / π⌋₊ - π / 2) (hdK : q * d < K) :
    2 * tan (q * u) ≤ 2 * tan (q * (π / 2)) + (ct (K - q * d) - ct K) := by
  have low : (u - π / 2) / 2 ≤ d := by
    have := phi_ge hu
    rw [phi_half] at this
    have : 0 ≤ π * (⌊u / π⌋₊ : ℝ) := by positivity
    linarith
  have low' : q * ((u - π / 2) / 2) ≤ q * d := mul_le_mul_of_nonneg_left low hq.le
  have a := loop_budget_aux hq hK start hu hqu (by linarith)
  have b := ct_anti (x := K - q * d) (y := K - q * ((u - π / 2) / 2)) (by linarith) (by linarith)
    (by nlinarith [pi_gt_three, mul_nonneg hq.le (show 0 ≤ (u - π / 2) / 2 by linarith)])
  linarith

/-! Balanced splits in (C2): s ↦ cot (c arccot s), with arccot s = π/2 - arctan s. -/
section balance
variable {c : ℝ}

def split (c s : ℝ) : ℝ := ct (c * (π / 2 - arctan s))

/-- sin x / sin (c x) increases strictly while c x < π. -/
lemma sin_ratio (hc : 1 < c) {x y : ℝ} (hx : 0 < x) (hxy : x < y) (hy : c * y < π) :
    sin x / sin (c * x) < sin y / sin (c * y) := by
  have c0 : 0 < c := by linarith
  have inner : ∀ v, HasDerivAt (fun v => c * v) c v := fun v => by
    simpa using (hasDerivAt_id v).const_mul c
  have small : ∀ v, 0 < v → v ≤ y → 0 < sin v ∧ 0 < sin (c * v) := fun v h h' => by
    have : c * v ≤ c * y := mul_le_mul_of_nonneg_left h' c0.le
    exact ⟨sin_pos_of_pos_of_lt_pi h (by nlinarith), sin_pos_of_pos_of_lt_pi (by positivity) (by linarith)⟩
  have d : ∀ v, HasDerivAt (fun v => cos v * sin (c * v) - sin v * (cos (c * v) * c))
      ((c ^ 2 - 1) * (sin v * sin (c * v))) v := by
    intro v
    have h := ((hasDerivAt_cos v).mul ((hasDerivAt_sin _).comp v (inner v))).sub
      ((hasDerivAt_sin v).mul (((hasDerivAt_cos _).comp v (inner v)).mul_const c))
    exact h.congr_deriv (by simp only [Function.comp_apply]; ring)
  have num : ∀ v, 0 < v → v ≤ y → 0 < cos v * sin (c * v) - sin v * (cos (c * v) * c) := by
    have m : StrictMonoOn (fun v => cos v * sin (c * v) - sin v * (cos (c * v) * c))
        (Set.Icc 0 y) := by
      apply strictMonoOn_of_deriv_pos (convex_Icc _ _)
      · exact fun v _ => (d v).continuousAt.continuousWithinAt
      · intro v hv
        rw [interior_Icc] at hv
        have s := small v hv.1 hv.2.le
        rw [(d v).deriv]
        exact mul_pos (by nlinarith) (mul_pos s.1 s.2)
    intro v h h'
    simpa using m ⟨le_rfl, h.le.trans h'⟩ ⟨h.le, h'⟩ h
  have e : ∀ v ∈ Set.Icc x y, HasDerivAt (fun v => sin v / sin (c * v))
      ((cos v * sin (c * v) - sin v * (cos (c * v) * c)) / sin (c * v) ^ 2) v := fun v hv =>
    (hasDerivAt_sin v).div ((hasDerivAt_sin _).comp v (inner v))
      (small v (hx.trans_le hv.1) hv.2).2.ne'
  have m : StrictMonoOn (fun v => sin v / sin (c * v)) (Set.Icc x y) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc _ _)
    · exact fun v hv => (e v hv).continuousAt.continuousWithinAt
    · intro v hv
      have hv := interior_subset hv
      have h0 := hx.trans_le hv.1
      rw [(e v hv).deriv]
      exact div_pos (num v h0 hv.2) (pow_pos (small v h0 hv.2).2 2)
  exact m ⟨le_rfl, hxy.le⟩ ⟨hxy.le, le_rfl⟩ hxy

/-- Strict concavity of s ↦ cot (c arccot s) where c arccot s < π. -/
theorem split_concave (hc : 1 < c) {a : ℝ} (ha : c * (π / 2 - arctan a) < π) :
    StrictConcaveOn ℝ (Set.Ici a) (split c) := by
  have c0 : 0 < c := by linarith
  have arg : ∀ s, a ≤ s → 0 < π / 2 - arctan s ∧ c * (π / 2 - arctan s) < π := fun s h => by
    have := arctan_strictMono.monotone h
    exact ⟨by linarith [arctan_lt_pi_div_two s], by nlinarith⟩
  have d : ∀ s, a ≤ s → HasDerivAt (split c)
      (c * (sin (π / 2 - arctan s) / sin (c * (π / 2 - arctan s))) ^ 2) s := by
    intro s h
    obtain ⟨p, r⟩ := arg s h
    have i := (((hasDerivAt_arctan s).const_sub (π / 2)).const_mul c)
    have n : sin (c * (π / 2 - arctan s)) ≠ 0 := (sin_pos_of_pos_of_lt_pi (by positivity) r).ne'
    have t := (ct_deriv n).comp s i
    refine t.congr_deriv ?_
    rw [sin_pi_div_two_sub, div_pow, cos_sq_arctan]
    field_simp
  apply StrictAntiOn.strictConcaveOn_of_deriv (convex_Ici a)
  · exact fun s h => (d s h).continuousAt.continuousWithinAt
  · intro s hs t ht hst
    rw [interior_Ici] at hs ht
    have hs : a < s := hs
    have ht : a < t := ht
    rw [(d s hs.le).deriv, (d t ht.le).deriv]
    obtain ⟨p, r⟩ := arg t ht.le
    obtain ⟨p', r'⟩ := arg s hs.le
    have l := sin_ratio hc p (by linarith [arctan_strictMono hst]) r'
    have n : 0 < sin (π / 2 - arctan t) / sin (c * (π / 2 - arctan t)) :=
      div_pos (sin_pos_of_pos_of_lt_pi p (by nlinarith))
        (sin_pos_of_pos_of_lt_pi (by positivity) r)
    exact mul_lt_mul_of_pos_left (pow_lt_pow_left₀ l n.le two_ne_zero) c0

/-- Moving one leaf from a branch with n leaves to one with m ≤ n - 2 raises the sum in (C2). -/
theorem balance (hc : 1 < c) {T m n : ℝ} (hT : 0 < T) (hmn : m + 2 ≤ n)
    (hm : c * (π / 2 - arctan (m * T)) < π) :
    split c (m * T) + split c (n * T) < split c ((m + 1) * T) + split c ((n - 1) * T) := by
  have f := split_concave hc hm
  have w : 0 < n - m := by linarith
  have mem : ∀ r, m ≤ r → r * T ∈ Set.Ici (m * T) := fun r h =>
    mul_le_mul_of_nonneg_right h hT.le
  have ne : m * T ≠ n * T := (mul_lt_mul_of_pos_right (by linarith) hT).ne
  have p : 0 < 1 / (n - m) := by positivity
  have p' : 0 < 1 - 1 / (n - m) := by
    rw [sub_pos, div_lt_one w]; linarith
  have h1 := f.2 (mem m le_rfl) (mem n (by linarith)) ne p' p (by ring)
  have h2 := f.2 (mem m le_rfl) (mem n (by linarith)) ne p p' (by ring)
  simp only [smul_eq_mul] at h1 h2
  have e1 : (1 - 1 / (n - m)) * (m * T) + 1 / (n - m) * (n * T) = (m + 1) * T := by
    field_simp; ring
  have e2 : 1 / (n - m) * (m * T) + (1 - 1 / (n - m)) * (n * T) = (n - 1) * T := by
    field_simp; ring
  rw [e1] at h1
  rw [e2] at h2
  linarith

end balance

/-! Theorem 1.1 of tex/graph-ratio-growth.tex. The length theorem, the variational comparison and
the integrated inequalities are analytical inputs. -/

/-- Pointwise reciprocal-flux estimate before integrating over the level. -/
theorem reciprocal_flux {ι : Type*} (S : Finset ι) (f : ι → ℝ) {F : ℝ}
    (pos : ∀ i ∈ S, 0 < f i) (hp : 0 < F) (total : ∑ i ∈ S, f i = F) :
    (S.card : ℝ)^2/F ≤ ∑ i ∈ S, 1/f i := by
  have pt : ∀ i ∈ S, 2*S.card*F - (S.card : ℝ)^2*f i ≤ F^2*(1/f i) := by
    intro i hi
    have hf := pos i hi
    rw [← mul_div_assoc, mul_one, le_div_iff₀ hf]
    linarith only [sq_nonneg (F - S.card*f i)]
  have sum := Finset.sum_le_sum pt
  rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum,
      ← Finset.mul_sum, total] at sum
  rw [div_le_iff₀ hp]
  apply le_of_mul_le_mul_left _ hp
  linarith only [sum]

/-- (2.3) there from the length bound on the contracted graph and the
sum-of-lengths lower bound. Here l is the number of lower components. -/
theorem length_bound {l y L S R W : ℝ} (hl : 1 ≤ l) (hy : 0 < y)
    (total : L + S ≤ R + W + π*(l-1)) (arms : l^2*y ≤ S) :
    L ≤ R - y + W + max (π/2-y) 0 ^ 2 / y := by
  rw [← sub_le_iff_le_add', le_div_iff₀ hy]
  have base : L - (R-y+W) ≤ π*(l-1) - (l^2-1)*y := by linarith
  have h := mul_le_mul_of_nonneg_right base hy.le
  rcases le_total y (π/2) with lo | hi
  · rw [max_eq_left (sub_nonneg.mpr lo)]
    linarith only [h, sq_nonneg (l*y-π/2)]
  · rw [max_eq_right (sub_nonpos.mpr hi)]
    have prod : 0 ≤ (l-1)*((l+1)*y-π) := by
      apply mul_nonneg (by linarith)
      nlinarith [mul_le_mul_of_nonneg_right hl hy.le]
    have neg : L - (R-y+W) ≤ 0 := by linarith only [base, prod]
    simpa using mul_nonpos_of_nonpos_of_nonneg neg hy.le

/-- Cost of connecting a linear initial segment to the unchanged tail.
p is the Hardy exponent and d the additional length. -/
theorem hardy_extension {M C A : ℝ} (hM : 0 < M) (hC : π^2 ≤ C)
    (ha : A + π^2/M ≤ C) :
    let R := π*M
    let h := π/2
    let p := 1-2*h^2/C
    let d := h*(1/p-1)
    1/2 ≤ p ∧ h^2 ≤ C*p*(1-p) ∧ (1+d/R)^2*A ≤ C := by
  intro R h p d
  have cp : 0 < C := lt_of_lt_of_le (by positivity) hC
  have rp : 0 < R := mul_pos pi_pos hM
  have half : 1/2 ≤ p := by
    dsimp [p,h]
    rw [le_sub_comm, div_le_iff₀ cp]
    linarith
  have pp : 0 < p := by linarith
  have pt : C*(1-p) = 2*h^2 := by
    dsimp [p]
    field_simp
    ring
  have ps : p ≤ 1 := by dsimp [p]; exact sub_le_self _ (by positivity)
  have dp : 0 ≤ d := mul_nonneg (by dsimp [h]; positivity)
    (sub_nonneg.mpr ((le_div_iff₀ pp).mpr (by linarith)))
  have cost : 2*C*(d/R) ≤ π^2/M := by
    have e : 2*C*(d/R) = π^2/(2*p*M) := by
      dsimp [d,R]
      field_simp
      dsimp [h] at pt ⊢
      linarith only [congrArg (fun x : ℝ => x*π) pt]
    rw [e]
    exact div_le_div_of_nonneg_left (sq_nonneg _) hM (by nlinarith)
  refine ⟨half, ?_, ?_⟩
  · linarith only [congrArg (fun x : ℝ => x*p) pt,
      mul_le_mul_of_nonneg_right half (sq_nonneg h)]
  · set x := d/R
    have hx : 0 ≤ x := div_nonneg dp rp.le
    have hA : A ≤ C-2*C*x := by linarith only [ha,cost]
    apply le_trans (mul_le_mul_of_nonneg_left hA (sq_nonneg (1+x)))
    linarith only [show 0 ≤ C*x^2*(3+2*x) by positivity]

/-- The terminal mass increment fits inside the chosen upper bound.
e is either zero or π²/M. -/
theorem mass_increment {A C R W e : ℝ} (ha : 1 < A)
    (hr : 0 ≤ R) (hw : 0 ≤ W) (he : 0 ≤ e) (c : C = A+R*W/(A-1)+e) :
    1 < C ∧ A + R*(W/(C-1)) + e ≤ C := by
  have pos : 0 < A-1 := by linarith
  have cmp : A ≤ C := by
    have : 0 ≤ R*W/(A-1) := by positivity
    linarith
  have h := div_le_div_of_nonneg_left (mul_nonneg hr hw) pos
    (show A-1 ≤ C-1 by linarith)
  rw [mul_div_assoc] at h
  exact ⟨ha.trans_le cmp, by linarith only [h,c]⟩

/-- Final estimate using the layer inequality, the terminal length bound,
the cutoff and the weighted comparison. The symbols G, V, Z denote
the weighted integral and the two energies in Section 2 there. -/
theorem many_conclusion {C a W L G V Z v2 z2 u2 : ℝ} (hc : 1 < C)
    (layer : v2 ≤ G+W*a^2) (tail : L ≤ W) (cut : z2 ≤ Z)
    (young : u2 ≤ v2+C*z2+L*a^2/(C-1))
    (comparison : G+(W+W/(C-1))*a^2 ≤ C*V) :
    u2 ≤ C*(V+Z) := by
  have h := div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_right tail (sq_nonneg a))
      (sub_nonneg.mpr hc.le)
  rw [mul_div_right_comm W] at h
  linarith only [layer,young,comparison,h,
    mul_le_mul_of_nonneg_left cut (show 0 ≤ C by linarith)]

/-- The lower side of (1.4) there from the mass and energy of the trial on
the lasso tree. The upper eigenvalue is normalized to one. -/
theorem lasso_trial {L H energy mass ratio : ℝ} (hl : 0 < L)
    (he : 0 < energy) (hm : 0 ≤ mass)
    (energy_bound : energy ≤ π^2/(8*L))
    (mass_bound : L/2 - π^2*H^3/(6*L^2) ≤ mass)
    (trial : mass/energy ≤ ratio) :
    (2*L/π)^2 - 4*H^3/(3*L) ≤ ratio := by
  have bound := div_le_div_of_nonneg_left hm he energy_bound
  apply le_trans _ (bound.trans trial)
  apply le_trans _ (div_le_div_of_nonneg_right mass_bound (by positivity : 0 ≤ π^2/(8*L)))
  apply le_of_eq
  field_simp
  ring

/-- The cubic term in the endpoint comparison of Theorem 1.1 there. -/
theorem tan_cubic {x : ℝ} (hx : 0 ≤ x) (h : x < π/2) :
    x + x^3/3 ≤ tan x := by
  have der : ∀ y ∈ Set.Ico (0 : ℝ) (π/2), HasDerivAt (fun z => tan z - (z + z^3/3))
      (tan y^2 - y^2) y := by
    intro y hy
    have c : cos y ≠ 0 := (cos_pos_of_mem_Ioo ⟨by linarith [hy.1,pi_pos], hy.2⟩).ne'
    have d : HasDerivAt (fun z : ℝ => z + z^3/3) (1+y^2) y := by
      convert (hasDerivAt_id' y).add (((hasDerivAt_id' y).pow 3).div_const 3) using 1
      all_goals first | rfl | ring
    have e : 1 / cos y ^ 2 = 1 + tan y ^ 2 :=
      (div_eq_iff (pow_ne_zero 2 c)).mpr (one_add_tan_sq_mul_cos_sq_eq_one c).symm
    convert (hasDerivAt_tan c).sub d using 1
    all_goals first | rfl | linarith
  have mono : MonotoneOn (fun z => tan z - (z + z^3/3)) (Set.Ico 0 (π/2)) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ico 0 (π/2))
    · exact fun y hy => (der y hy).continuousAt.continuousWithinAt
    · intro y hy
      rw [interior_Ico] at hy
      exact (der y ⟨hy.1.le,hy.2⟩).differentiableAt.differentiableWithinAt
    · intro y hy
      rw [interior_Ico] at hy
      rw [(der y ⟨hy.1.le,hy.2⟩).deriv]
      exact sub_nonneg.mpr (pow_le_pow_left₀ hy.1.le (le_tan hy.1.le hy.2) 2)
  have key := mono ⟨le_rfl,by linarith [pi_pos]⟩ ⟨hx,h⟩ hx
  norm_num at key
  linarith

/-- The error from the initial line is zero in the two-free-end tree
case. For three or more units of s, allow an error up to 4/C. -/
theorem deficit_budget {s C u : ℝ} (hs : 2 ≤ s) (hc : 12 ≤ C)
    (cl : 3/4*(s+2)^2 ≤ C)
    (cost : (s = 2 ∧ C*u ≤ s^3/8) ∨ (3 ≤ s ∧ C*u ≤ s^3/8 + 4)) :
    u ≤ s/6 ∧ C*u + s*C/(C-1) ≤ (π/2)^2/3 * (s-u)^3 := by
  have sp : 0 < s := by linarith
  have cp : 0 < C := by linarith
  have tail : s*C/(C-1) ≤ 12*s/11 := by
    rw [div_le_iff₀ (by linarith : 0 < C-1)]
    nlinarith [mul_nonneg sp.le (sub_nonneg.mpr hc)]
  have base := mul_le_mul_of_nonneg_left cl sp.le
  have both : u ≤ s/6 ∧ C*u + s*C/(C-1) ≤ 17/40*s^3 := by
    constructor
    · apply le_of_mul_le_mul_left _ cp
      rcases cost with ⟨e,h⟩ | ⟨e,h⟩
      · subst s; linarith
      · nlinarith [show 9 ≤ s^2 by nlinarith]
    · rcases cost with ⟨e,h⟩ | ⟨e,h⟩
      · subst s; linarith
      · have cube := mul_le_mul_of_nonneg_right (show 9 ≤ s^2 by nlinarith) sp.le
        nlinarith
  refine ⟨both.1, both.2.trans ?_⟩
  have cube := pow_le_pow_left₀ (by positivity : 0 ≤ 5*s/6)
      (show 5*s/6 ≤ s-u by linarith [both.1]) 3
  have sq : 3/4 ≤ (π/2)^2/3 := by nlinarith [pi_gt_three]
  apply le_trans _ (mul_le_mul_of_nonneg_right sq (by linarith [cube, pow_pos sp 3] : 0 ≤ (s-u)^3))
  linarith [pow_pos sp 3]

/-- At r = sqrt C the remaining angle supports the terminal mass B. -/
theorem deficit_tangent {s r u : ℝ} (hr : 0 < r) (hu : u < s)
    (ha : s-u < r) (hc : 12 ≤ r^2)
    (budget : r^2*u + s*r^2/(r^2-1) ≤ (π/2)^2/3*(s-u)^3) :
    (π/2)*s*r^2/(r^2-1) ≤ r*tan (π/2*(s-u)/r) := by
  have pos : 0 < π/2 := by positivity
  have a : π/2*(s-u)/r < π/2 := (div_lt_iff₀ hr).mpr (mul_lt_mul_of_pos_left ha pos)
  have f := tan_cubic (by have := sub_pos.mpr hu; positivity) a
  apply le_trans _ (mul_le_mul_of_nonneg_left f hr.le)
  have diff : 0 < r^2-1 := by linarith
  have key := mul_le_mul_of_nonneg_left budget pos.le
  field_simp at key ⊢
  linarith

/-- Check the choice of the target C and the length correction d/h.
The first case uses the tree maximizer with one Dirichlet leaf. -/
theorem deficit_inputs {s T r C b : ℝ} (hs : 2 ≤ s) (ht : s+2 ≤ T)
    (hr : 0 < r) (root : r^2 = C) (target : C = T^2 - s^3/(4*T))
    (shift : (s = 2 ∧ b = 0) ∨ (3 ≤ s ∧ b = 3/(C-3))) :
    12 ≤ C ∧ 3/4*(s+2)^2 ≤ C ∧
    ((s = 2 ∧ C*(T-r+b) ≤ s^3/8) ∨ (3 ≤ s ∧ C*(T-r+b) ≤ s^3/8+4)) := by
  have tp : 0 < T := by linarith
  have sp : 0 < s := by linarith
  have cube := pow_le_pow_left₀ sp.le (show s ≤ T by linarith) 3
  have low : 3/4*(s+2)^2 ≤ C := by
    have h : s^3/(4*T) ≤ T^2/4 := (div_le_iff₀ (by positivity)).mpr (by linarith)
    linarith [pow_le_pow_left₀ (by positivity : 0 ≤ s+2) ht 2]
  have hc : 12 ≤ C := by nlinarith
  have rt : r ≤ T := by
    nlinarith [show 0 ≤ s^3/(4*T) by positivity]
  have eq : 4*T*(T^2-r^2) = s^3 := by
    rw [root,target]
    field_simp
    ring
  have bound : C*(T-r) ≤ s^3/8 := by
    have lhs : 2*C ≤ T*(T+r) := by nlinarith
    linarith [mul_le_mul_of_nonneg_right lhs (sub_nonneg.mpr rt)]
  refine ⟨hc,low,?_⟩
  rcases shift with ⟨h,z⟩ | ⟨h,z⟩
  · exact Or.inl ⟨h,by rw [z,add_zero]; exact bound⟩
  · have cost : C*b ≤ 4 := by
      rw [z, ← mul_div_assoc,div_le_iff₀ (by linarith : 0 < C-3)]
      linarith
    exact Or.inr ⟨h,by linarith⟩

/-- The shorter line correction used when s is at least three. -/
theorem deficit_line {C : ℝ} (hc : 75/4 ≤ C) :
    let p := 1-3/C
    0 < p ∧ (π/2)^2 ≤ C*p*(1-p) ∧ 1/p-1 = 3/(C-3) := by
  intro p
  have cp : 0 < C := by linarith
  have diff : 0 < C-3 := by linarith
  have pos : 0 < p := sub_pos.mpr ((div_lt_iff₀ cp).mpr (by linarith))
  refine ⟨pos,?_,?_⟩
  · have eq : C*p*(1-p) = 3 - 9/C := by unfold p; field_simp; ring
    rw [eq]
    have small : 9/C ≤ 1/2 := (div_le_iff₀ cp).mpr (by linarith)
    nlinarith [pi_lt_d2,pi_pos]
  · have eq : p = (C-3)/C := by unfold p; field_simp
    rw [eq]
    field_simp
    ring

/-- Remark 2.1 there. The phase equation and the partial fraction expansion
of cotangent are inputs. The trace is the sum over m²-v². -/
theorem trace_normalization {T a r y v trace : ℝ} (ha : 0 < a)
    (phase : T-r = a*(1-y*ct y))
    (expansion : 1-y*ct y = 2*v^2*trace) :
    T*(T^2-r^2)/a^3 = 2*T*(T+r)*v^2/a^2*trace := by
  rw [sq_sub_sq,phase,expansion]
  field_simp

/-! Loops in the earlier proof of the growth law, now Corollary 1.3 of graph-ratio-growth. -/

/-- Loss in the length bound when a selected loop has half-length π-d.
Only the phase derivative is needed in addition to the chord bound. -/
theorem loop_shortfall {d : ℝ} (hd : 0 ≤ d) (hp : d ≤ π) :
    d^3/64 ≤ 2*d-phi d := by
  have m : MonotoneOn (fun x : ℝ => 2*x-phi x-x^3/8) (Set.Icc 0 (π/2)) := by
    have der : ∀ x : ℝ, HasDerivAt (fun y : ℝ => 2*y-phi y-y^3/8)
        (2-4/(5-3*cos (2*x))-3*x^2/8) x := by
      intro x
      convert (((hasDerivAt_id' x).const_mul 2).sub (phi_deriv x)).sub
        (((hasDerivAt_id' x).pow 3).div_const 8) using 1
      all_goals first | rfl | ring
    apply monotoneOn_of_deriv_nonneg (convex_Icc 0 (π/2))
    · exact fun x _ => (der x).continuousAt.continuousWithinAt
    · exact fun x _ => (der x).differentiableAt.differentiableWithinAt
    intro x hx
    rw [interior_Icc] at hx
    rw [(der x).deriv, sub_nonneg, le_sub_comm, div_le_iff₀ (phi_den' x)]
    have q : 1/2 ≤ 2/π := (le_div_iff₀ pi_pos).mpr (by linarith [pi_lt_four])
    have sx := (mul_le_mul_of_nonneg_right q hx.1.le).trans (mul_le_sin hx.1.le hx.2.le)
    have low := pow_le_pow_left₀ (by linarith [hx.1] : 0 ≤ 1/2*x) sx 2
    have high : sin x ^ 2 ≤ 1 := by nlinarith [sin_sq_add_cos_sq x, sq_nonneg (cos x)]
    rw [cos_two_mul',cos_sq']
    nlinarith [mul_le_mul_of_nonneg_right high (sq_nonneg x)]
  have half : d/2 ≤ π/2 := by linarith
  have u := m ⟨le_rfl,pi_div_two_pos.le⟩ ⟨by linarith,half⟩ (by linarith)
  simp only [show phi 0 = 0 by simp [phi]] at u
  linarith [phi_le (show d/2 ≤ d by linarith)]

/-- With u equal to the half length times the test frequency, the
odd-mode count n and the phase of the new Neumann arm account for
the exact length cost. -/
theorem loop_winding_loss (n : ℕ) {r : ℝ} (hr : 0 ≤ r) (hp : r ≤ π) :
    (π-r)^3/64 ≤ π + n*π - (2*(r+n*π)-phi (r+n*π)) := by
  have flip : phi (π-r) = π-phi r := by
    rw [show π-r = -r+π by ring,phi_add_pi]
    simp only [phi, mul_neg, sin_neg, neg_div, cos_neg, arctan_neg]
    ring
  have key := loop_shortfall (sub_nonneg.mpr hp) (show π-r ≤ π by linarith)
  rw [flip] at key
  rw [phi_add_nat]
  linarith

/-- The point penalties after removing segments, together with the
loops skipped because the shortfall is large, limit the coordinate. -/
theorem loop_coordinate {M b m y Y P U V : ℝ}
    (index : y - P ≤ π*(M-m+1)) (last : Y ≤ y+π)
    (paid : P ≤ 4*U) (skipped : (b-m)*π ≤ 4*V) :
    Y ≤ π*(M-b)+2*π+4*(U+V) := by
  linarith

/-- Optimizing K x - c x^3 for the dimensionless variable x = T d / s.
The parameter B can be any number at least sqrt(K/c). -/
theorem loop_tradeoff {K c B x : ℝ} (hk : 0 ≤ K) (hc : 0 ≤ c) (hb : 0 ≤ B)
    (hx : 0 ≤ x) (h : K ≤ c*B^2) : K*x-c*x^3 ≤ K*B := by
  rcases le_total x B with small | large
  · exact (sub_le_self _ (by positivity)).trans (mul_le_mul_of_nonneg_left small hk)
  · have a := h.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hb large 2) hc)
    nlinarith [mul_le_mul_of_nonneg_right a hx, mul_nonneg hk hb]

/-- The end of a sharp graph in units of a quarter wave, built by joining two branches at a time.
An edge of length g may follow each join. The least lengths hold for the graphs that attain the length bound. -/
inductive Branch
  | free (a : ℝ) (h : 1 ≤ a)
  | lasso (p a : ℝ) (hp : 1 ≤ p) (ha : 2 ≤ a)
  | join (g : ℝ) (hg : 0 ≤ g) (x y : Branch)

namespace Branch

/-- Total length. A lasso has a stem p and a loop of length 2a. -/
def size : Branch → ℝ
  | free a _ => a
  | lasso p a _ _ => p+2*a
  | join g _ x y => g+x.size+y.size

/-- Torsional rigidity with the root fixed. An edge of length g before a part of length b adds
the integral of (b+x)^2 over [0,g]. -/
def rigidity : Branch → ℝ
  | free a _ => a^3/3
  | lasso p a _ _ => ((p+2*a)^3-(2*a)^3)/3+2*a^3/3
  | join g _ x y => ((g+x.size+y.size)^3-(x.size+y.size)^3)/3+x.rigidity+y.rigidity

/-- Number of free ends. -/
def ends : Branch → ℕ
  | free _ _ => 1
  | lasso _ _ _ _ => 0
  | join _ _ x y => x.ends+y.ends

/-- Number of loops. -/
def loops : Branch → ℕ
  | free _ _ => 0
  | lasso _ _ _ _ => 1
  | join _ _ x y => x.loops+y.loops

theorem size_ge (u : Branch) : (u.ends:ℝ)+5*u.loops ≤ u.size := by
  induction u with
  | free a h => simpa [ends, loops, size] using h
  | lasso p a hp ha => simp only [ends, loops, size]; push_cast; linarith
  | join g hg x y hx hy => simp only [ends, loops, size]; push_cast; linarith

/-- The torsional deficit K of Remark 3.2 in tex/graph-ratio-growth.tex is least for the star of free arms and lassos. -/
theorem torsional_deficit (u : Branch) :
    ((u.ends:ℝ)+5*u.loops)^3-u.ends-77*u.loops ≤ u.size^3-3*u.rigidity := by
  induction u with
  | free a h => simp only [ends, loops, size, rigidity]; push_cast; linarith
  | lasso p a hp ha =>
    have c := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 2) ha 3
    simp only [ends, loops, size, rigidity]; push_cast; linarith
  | join g hg x y hx hy =>
    have sx := x.size_ge
    have sy := y.size_ge
    have mx : (0:ℝ) ≤ (x.ends:ℝ)+5*x.loops := by positivity
    have my : (0:ℝ) ≤ (y.ends:ℝ)+5*y.loops := by positivity
    have grow := mul_le_mul (mul_le_mul sx sy my (mx.trans sx)) (add_le_add sx sy)
      (add_nonneg mx my) (mul_nonneg (mx.trans sx) (my.trans sy))
    simp only [ends, loops, size, rigidity]; push_cast
    linarith

end Branch

/-! Joins at the lower frequency in graph-ratio-growth. Theorem 1.2 uses the derivative and the strict
slope at the end of the file. The estimates for slopes at least 3/5, effective lengths and half waves
belong to the earlier proof for T ≥ 16 s^(3/2), recorded in notes/tree-eigenvalue-ratios.md.
The last two statements take the two mean value slopes and high-phase ordering as inputs. -/
theorem join_derivative {x y : ℝ} (c : cos x ≠ 0) :
    HasDerivAt (fun z => arctan (tan z + tan y))
      ((1 + tan x ^ 2) / (1 + (tan x + tan y) ^ 2)) x := by
  have e : 1 / cos x ^ 2 = 1 + tan x ^ 2 :=
    (div_eq_iff (pow_ne_zero 2 c)).mpr (one_add_tan_sq_mul_cos_sq_eq_one c).symm
  have d := ((hasDerivAt_tan c).add_const (tan y)).arctan
  rw [e, one_div, inv_mul_eq_div] at d
  exact d

theorem join_slope {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a + b ≤ 2/3) :
    3/5 ≤ (1+a^2)/(1+(a+b)^2) ∧ (1+a^2)/(1+(a+b)^2) ≤ 1 := by
  have p : 0 < 1+(a+b)^2 := by positivity
  rw [le_div_iff₀ p, div_le_iff₀ p]
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ 2/3 + (a+b) by positivity),
      sq_nonneg a]
  · nlinarith [mul_nonneg ha hb, sq_nonneg b]

theorem join_negative {x y z a b q : ℝ} (hq : 0 ≤ q) (hx : x ≤ 0) (hy : y ≤ 0)
    (xz : x ≤ z) (yz : y ≤ z) (ha : 3/5 ≤ a) (hb : 3/5 ≤ b) :
    a*(q*x) + b*(q*y) ≤ q*z - q*(|x|+|y|)/10 := by
  rw [abs_of_nonpos hx, abs_of_nonpos hy]
  have h : a*x + b*y ≤ z + (x+y)/10 := by
    linarith [mul_le_mul_of_nonpos_right ha hx, mul_le_mul_of_nonpos_right hb hy]
  linarith [mul_le_mul_of_nonneg_left h hq]

theorem join_mixed_slack {x y z a b q : ℝ} (hq : 0 ≤ q) (hx : 0 ≤ x) (hy : y ≤ 0)
    (xz : x ≤ z) (ha : a ≤ 1) (hb : 3/5 ≤ b) :
    a*(q*x) + b*(q*y) ≤ q*z - 3/5*q*|y| := by
  rw [abs_of_nonpos hy]
  have h : a*x + b*y ≤ z + 3/5*y := by
    linarith [mul_le_mul_of_nonneg_right ha hx, mul_le_mul_of_nonpos_right hb hy]
  linarith [mul_le_mul_of_nonneg_left h hq]

/-! Effective length estimates of the earlier proof. The cut estimate
takes the energy and integrated error estimates after multiplication by T². -/
theorem cut_length {T S e : ℝ} (hT : 16 ≤ T) (hS : 8 ≤ S)
    (hg : 256*S ≤ T^2) (he : (T^2-5*T)*e ≤ 32*S+9) : e < 1/6 := by
  have ht : 45 ≤ T := by
    by_contra! h
    nlinarith
  have gap : 6*(32*S+9) < T^2 - 5*T := by
    nlinarith [mul_nonneg (show 0 ≤ T by linarith) (sub_nonneg.mpr ht)]
  by_contra! h
  linarith [mul_le_mul_of_nonneg_left h (show 0 ≤ T^2-5*T by linarith)]

theorem cut_one {T e : ℝ} (hT : 16 ≤ T) (he : (T^2-5*T)*e ≤ 9) : e < 1/6 := by
  have gap : 54 < T^2-5*T := by nlinarith
  by_contra! h
  linarith [mul_le_mul_of_nonneg_left h (show 0 ≤ T^2-5*T by linarith)]

theorem fold_derivative {x y : ℝ} (hx : 0 ≤ x) (hs : 9*x/10 ≤ y) (h : y ≤ x)
    (hb : x ≤ 2/3) : 2*x^2 ≤ 2 - 2/(1+3*y^2) := by
  rw [le_sub_comm, div_le_iff₀ (by positivity : 0 < 1+3*y^2)]
  have lo : 81*x^2/100 ≤ y^2 := by
    nlinarith [mul_self_le_mul_self (by positivity : 0 ≤ 9*x/10) hs]
  have hi : y^2 ≤ 4/9 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hi (sq_nonneg x)]

theorem wave_budget {K M L J m b : ℕ} (hk : K + J = M+1)
    (hK : K = 1+L+m) (hl : L = b+J) : m+2*J+b = M := by omega

theorem join_strict_slope {a b : ℝ} (ha : 0 ≤ a) (hb : 0 < b) :
    (1+a^2)/(1+(a+b)^2) < 1 := by
  rw [div_lt_iff₀ (by positivity : 0 < 1+(a+b)^2)]
  nlinarith [mul_nonneg ha hb.le, sq_pos_of_pos hb]

/-! The loss at one join (Lemma 2.1 of graph-cycle-cost) and the last estimate in the proof of
Theorem 1.2 of graph-ratio-growth. The phase counts, the cuts and the capped comparison are inputs. -/
theorem ct_lt {x y : ℝ} (hx : 0 < x) (h : x < y) (hy : y < π) : ct y < ct x := by
  have sx := sin_pos_of_pos_of_lt_pi hx (h.trans hy)
  have sy := sin_pos_of_pos_of_lt_pi (hx.trans h) hy
  have d := sin_pos_of_pos_of_lt_pi (sub_pos.mpr h) (by linarith)
  rw [sin_sub] at d
  unfold ct
  rw [div_lt_div_iff₀ sy sx]
  linarith

theorem le_of_ct_le {x y : ℝ} (hx : x < π) (hy : 0 < y) (h : ct y ≤ ct x) : x ≤ y := by
  by_contra! k
  linarith [ct_lt hy k hx]

theorem ct_half {y : ℝ} (hy : 0 < y) (h : y < π / 2) : 2 * ct (2 * y) ≤ ct y := by
  have s := sin_pos_of_pos_of_lt_pi hy (by linarith)
  have c := cos_pos_of_mem_Ioo (x := y) ⟨by linarith, h⟩
  unfold ct
  rw [sin_two_mul, cos_two_mul', ← mul_div_assoc, div_le_div_iff₀ (by positivity) s]
  nlinarith [mul_pos s (pow_pos s 2)]

theorem ct_pi_sub (x : ℝ) : ct (π - x) = -ct x := by
  unfold ct; rw [cos_pi_sub, sin_pi_sub, neg_div]

/-- Every input and the output lie within σ of a multiple of π. -/
theorem join_loss {a b B σ : ℝ} (ha : 0 < a) (hab : a ≤ b) (hb : b < π) (hB : 0 < B) (hB' : B < π)
    (e : ct B = ct a + ct b) (hσ : σ = π + B - a - b) (hs : 0 ≤ σ) :
    min a (π - a) ≤ σ ∧ min b (π - b) ≤ σ ∧ min B (π - B) ≤ σ := by
  have sa := sin_pos_of_pos_of_lt_pi ha (hab.trans_lt hb)
  have sb := sin_pos_of_pos_of_lt_pi (ha.trans_le hab) hb
  have sB := sin_pos_of_pos_of_lt_pi hB hB'
  have high : ∀ x : ℝ, π/2 ≤ x → x < π → cos x ≤ 0 := by
    intro x hx hx'
    have h := cos_nonneg_of_mem_Icc (x := π-x) ⟨by linarith [pi_pos], by linarith⟩
    rw [cos_pi_sub] at h
    linarith
  by_cases h : π/2 ≤ σ
  · have aux : ∀ x : ℝ, min x (π-x) ≤ σ := fun x => by
      by_cases t : x ≤ σ
      · exact min_le_of_left_le t
      · exact min_le_of_right_le (by linarith)
    exact ⟨aux a, aux b, aux B⟩
  have pos := cos_pos_of_mem_Ioo (x := σ) ⟨by linarith [pi_pos], by linarith⟩
  have eq : cos B * (sin a * sin b) = sin B * sin (a+b) := by
    unfold ct at e
    field_simp at e
    rw [sin_add]
    linarith
  have sign : sin (a+b) * (cos a * cos b) < 0 := by
    have iden : cos σ * (sin a * sin b) = -(sin B * (sin (a+b) * (cos a * cos b))) := by
      rw [show σ = π + (B-(a+b)) by linarith, cos_add, cos_pi, sin_pi, cos_sub]
      rw [cos_add a b]
      linear_combination -(cos a * cos b - sin a * sin b) * eq
    exact neg_of_mul_neg_right (by linarith [mul_pos pos (mul_pos sa sb)] :
      sin B * (sin (a+b) * (cos a * cos b)) < 0) sB.le
  have cb : cos b ≤ 0 := by
    by_contra! k
    have l : b < π/2 := lt_of_not_ge fun t => (high b t hb).not_gt k
    have ca := cos_nonneg_of_mem_Icc (x := a) ⟨by linarith [pi_pos], by linarith⟩
    exact sign.not_ge (mul_nonneg (sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith))
      (mul_nonneg ca k.le))
  have rise : a ≤ B := le_of_ct_le (hab.trans_lt hb) hB (by
    have : ct b ≤ 0 := div_nonpos_of_nonpos_of_nonneg cb sb.le
    linarith)
  rcases le_total (π/2) a with t | t
  · have : ct a ≤ 0 := div_nonpos_of_nonpos_of_nonneg (high a t (hab.trans_lt hb)) sa.le
    have := le_of_ct_le hb hB (show ct B ≤ ct b by linarith)
    exact ⟨min_le_of_right_le (by linarith), min_le_of_right_le (by linarith), min_le_of_right_le (by linarith)⟩
  · have ca := cos_nonneg_of_mem_Icc (x := a) ⟨by linarith [pi_pos], t⟩
    have ab : a+b ≤ π := by
      by_contra! k
      have z := sin_nonneg_of_nonneg_of_le_pi (x := a+b-π) (by linarith) (by linarith)
      rw [sin_sub_pi] at z
      exact sign.not_ge (mul_nonneg_of_nonpos_of_nonpos (by linarith) (mul_nonpos_of_nonneg_of_nonpos ca cb))
    exact ⟨min_le_of_left_le (by linarith), min_le_of_right_le (by linarith), min_le_of_left_le (by linarith)⟩
/-- The largest mean gain at a join is less than an eighth of a turn of the phase. -/
theorem gain_lt : arcsin (1 / 3) < π / 8 := by
  have hp := pi_pos
  rw [arcsin_lt_iff_lt_sin' ⟨by linarith, by linarith⟩]
  have q : sin (π / 8) ^ 2 = (1 - √2 / 2) / 2 := by
    have := cos_sq (π / 8)
    rw [show 2 * (π / 8) = π / 4 by ring, cos_pi_div_four] at this
    linarith [sin_sq_add_cos_sq (π / 8)]
  have r : √2 < 3 / 2 := by rw [sqrt_lt' (by norm_num)]; norm_num
  have p : 0 < sin (π / 8) := sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
  nlinarith

/-- Budget of a block of rank ρ with t inputs and m contacts. The first term of each case is the
bound for the circle or theta graph, the last in hF the cost of the hanging trees. -/
theorem block_budget {t ρ m c L F : ℝ}
    (hc : (ρ = 1 ∧ c ≤ (m+1)/4*(π/2)) ∨ (ρ = 2 ∧ c ≤ (m+11)/4*(π/2)))
    (hF : L - c - (t+1-m)*(π/8) ≤ F) :
    3*π/8*t + π/4*ρ ≤ F - L - t*(π/2) + (t-1)*π + 3*(π/2)*ρ := by
  rcases hc with ⟨rfl, h⟩ | ⟨rfl, h⟩ <;> nlinarith [pi_pos]

/-- An arcsine bound from the cubic lower bound of the sine. -/
theorem arcsin_lt_of_cube {x y : ℝ} (hy : 0 < y) (hy' : y < 3/2) (h : x ≤ y - y^3/6) :
    arcsin x < y := by
  rw [arcsin_lt_iff_lt_sin' ⟨by linarith [pi_pos], by linarith [pi_gt_d20]⟩]
  linarith [sin_gt_sub_cube hy]

/-- Hanging trees with two, three and four tips cost less than an eighth of π per extra tip. -/
theorem hanging_trees :
    arcsin (1/3) < π/8 ∧ arcsin (1/9) + arcsin (1/2) < 2*(π/8) ∧
    max (arcsin (1/9) + arcsin (1/6)) (arcsin (7/27)) + arcsin (3/5) < 3*(π/8) := by
  have a := arcsin_lt_of_cube (x := 1/9) (y := 0.112) (by norm_num) (by norm_num) (by norm_num)
  have b := arcsin_lt_of_cube (x := 1/2) (y := 0.53) (by norm_num) (by norm_num) (by norm_num)
  have c := arcsin_lt_of_cube (x := 1/6) (y := 0.17) (by norm_num) (by norm_num) (by norm_num)
  have d := arcsin_lt_of_cube (x := 7/27) (y := 0.264) (by norm_num) (by norm_num) (by norm_num)
  have e := arcsin_lt_of_cube (x := 3/5) (y := 0.645) (by norm_num) (by norm_num) (by norm_num)
  have m : max (arcsin (1/9) + arcsin (1/6)) (arcsin (7/27)) < 0.282 :=
    max_lt (by linarith) (by linarith)
  refine ⟨gain_lt, ?_, ?_⟩ <;> linarith [pi_gt_d20]

/-- Requests of one single tip and the surplus of every further one. -/
theorem single_tips : π/8 + arcsin (1/9) < 0.505 ∧ 0.05 < π/8 - arcsin (1/3) := by
  have a := arcsin_lt_of_cube (x := 1/9) (y := 0.1118) (by norm_num) (by norm_num) (by norm_num)
  have k := arcsin_lt_of_cube (x := 1/3) (y := 0.341) (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith [pi_gt_d20, pi_lt_d20]

/-- Independent pairs of shapes with at most seven tips, in the order T0 with T2 or P0, T0 with P1,
T1 with T1, T1 with T2 or P0. -/
theorem shape_pairs :
    π/4 + 0.244 + 0.1 < π/2 - arcsin ((1/3 + 3/5 + 1/3*(3/5))/3) ∧
    π/4 + 0.037 + 0.1 < π/2 - arcsin ((1/3 + 2/3 + 1/3*(2/3))/3) ∧
    0.505 + 0.505 + 0.1 < π/2 - arcsin ((1/2 + 1/2 + 1/2*(1/2))/3) ∧
    0.505 + 0.244 + 0.1 < π/2 - arcsin ((1/2 + 3/5 + 1/2*(3/5))/3) := by
  have a := arcsin_lt_of_cube (x := (1/3 + 3/5 + 1/3*(3/5))/3) (y := 0.39)
    (by norm_num) (by norm_num) (by norm_num)
  have b := arcsin_lt_of_cube (x := (1/3 + 2/3 + 1/3*(2/3))/3) (y := 0.422)
    (by norm_num) (by norm_num) (by norm_num)
  have c := arcsin_lt_of_cube (x := (1/2 + 1/2 + 1/2*(1/2))/3) (y := 0.432)
    (by norm_num) (by norm_num) (by norm_num)
  have d := arcsin_lt_of_cube (x := (1/2 + 3/5 + 1/2*(3/5))/3) (y := 0.49)
    (by norm_num) (by norm_num) (by norm_num)
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith [pi_gt_d20]

/-- The Fourier bound F(r) for one input with centre of modulus r. -/
def oneInput (r : ℝ) : ℝ :=
  1 - 0.677*r - 0.144*r^2 - 4/π*(r^3/9 + r^4/16 + r^5/(25*(1-r)))

/-- One input pays its own request and that of a second child with at least eight tips in all. -/
theorem one_input_values :
    0.505 + 0.037 < oneInput (1/2) ∧ 2*0.244 < oneInput (3/5) ∧ 2*0.037 < π/4*((1-2/3)/(1+2/3)) := by
  have q : 4/π < 1.274 := by rw [div_lt_iff₀ pi_pos]; linarith [pi_gt_d20]
  refine ⟨?_, ?_, ?_⟩
  · unfold oneInput; norm_num; nlinarith
  · unfold oneInput; norm_num; nlinarith
  · linarith [pi_gt_d20]

/-- Two single tips above a pair of tips act like one join with centres x and ξ/3. -/
theorem two_singles {x ξ : ℂ} (hx : 3 - x ≠ 0) :
    (3-x)*(3 - ξ*((1+x)/(3-x))) = 3*(3 - x - ξ/3 - x*(ξ/3)) := by
  field_simp; ring

/-- The factor of a third single tip, with w the centre that enters the second. -/
theorem third_single {w y : ℂ} (hw : 3 - w ≠ 0) (hy : 3 - y ≠ 0) :
    (3-w)*(3 - 3*y*((1+w)/(3-w))) = 3*(3-y)*(1 - w*((1+y)/(3-y))) := by
  field_simp; ring

/-- Each cut has two tips and the kept edges make up the rest of the rank. -/
theorem tip_count {b q t z total e : ℝ} (tips : t = 2*q) (blocks : z = b-q)
    (surplus : 3*π/8*t + π/4*z ≤ total) (saving : total - q*(π/2) ≤ e) : π/4*b ≤ e := by
  subst t z
  linarith

/-- At the join, u is the outgoing remainder, v the supplement of the other input.
The terminal input x has ct x = 2 ct z, with z = φ(x). -/
theorem join_midpoint {u v z : ℝ} (hu : 0 < u) (hu' : u < π) (hv : 0 < v) (hv' : v < π)
    (hz : 0 < z) (hz' : z < π/2) (eq : ct u + ct v = 2 * ct z) :
    2 * z ≤ u + v := by
  by_cases h : π ≤ u + v
  · linarith
  let m := (u + v) / 2
  have e : 2*m = u+v := by unfold m; ring
  have hm : 0 < m := by linarith
  have su := sin_pos_of_pos_of_lt_pi hu hu'
  have sv := sin_pos_of_pos_of_lt_pi hv hv'
  have sm := sin_pos_of_pos_of_lt_pi hm (by linarith)
  have cm := cos_pos_of_mem_Ioo (x := m) ⟨by linarith [pi_pos], by linarith⟩
  have prod : sin u * sin v ≤ sin m ^ 2 := by
    have a := cos_le_one (u - v)
    have b := cos_two_mul' m
    rw [cos_sub] at a
    rw [e, cos_add] at b
    linarith [sin_sq_add_cos_sq m]
  have mid : 2 * ct m ≤ ct u + ct v := by
    have t := sin_two_mul m
    rw [e, sin_add] at t
    unfold ct
    field_simp
    nlinarith only [congrArg (fun w : ℝ => w * sin m) t, mul_le_mul_of_nonneg_right prod cm.le]
  have lo := le_of_ct_le (x := z) (by linarith) hm (by linarith)
  linarith

/-- Closing margins in Theorem 1.2 for 5T ≥ 27a. -/
theorem cycle_margin {e : ℝ} (he : e ≤ 0.087) :
    8 * e < 7/10 ∧ 10 * e / 3 < 3/10 ∧ 5 * (1-e) > 91/20 ∧ 5 * e < 1 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

/-- The short terminal estimate from the two chords bounding 2φ(x)-x below. -/
theorem short_terminal {D σ R : ℝ} (hR : 0 ≤ R) (hσ : 0 ≤ σ) (near : D ≤ π/2 → D ≤ σ)
    (far : π/2 < D → D < π → 9/5 * min (π - D) (π/4) ≤ σ)
    (rest : π/2 < D → D - 3*π/4 ≤ R) :
    D ≤ 5*σ/3 + 4*R := by
  rcases le_or_gt D (π/2) with a | a
  · linarith [near a]
  rcases lt_or_ge D π with b | b
  · have t := far a b
    rcases le_total (π - D) (π/4) with c | c
    · rw [min_eq_left c] at t
      linarith [rest a]
    · rw [min_eq_right c] at t
      linarith
  · linarith [rest a]

/-- The last estimate. v is the near phase, u the far angle, tF and t the angles of the
terminals and of the best graph, n the bound for short terminals, P the length 2π(β₀+b)
and m the length of the long arm. -/
theorem phase_closing {h q r v u x g tF t P m n R loss c e : ℝ} (hq : 0 < q) (he : 0 ≤ e)
    (near : v ≤ q * x + q * (r * h / 2)) (far : u ≤ tF + q * (g - (1 - e) * R + e * n))
    (short : n ≤ 10 * loss / 3 + 4 * R) (one : x + g < m + P - loss) (two : x + g ≤ m + P - c)
    (angle : q * (11 / 20 * (h * r) + P - 8 * e * c) ≤ t - tF) (root : t + q * m = h) :
    v + u < h - q * (h * r / 20 + (3 / 10 - 10 * e / 3) * loss + (1 - 5 * e) * R +
      (7 / 10 - 8 * e) * c) := by
  have a : x + g < m + P - (3*loss + 7*c) / 10 := by linarith
  have b := mul_lt_mul_of_pos_left a hq
  have d := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left short he) hq.le
  nlinarith

/-! Angles in Lemma 3.1 of graph-cycle-cost, on one cycle. The phase map, the counts and the
means over a uniform phase are inputs. -/

/-- The largest gain at two points is arcsin(1/3) for each. -/
theorem phase_gain {t : ℝ} (_ht : 0 ≤ t) : arctan (2 * t) - arctan t ≤ arcsin (1 / 3) := by
  have e : arctan (2 * t) - arctan t = arctan (t / (1 + 2 * t ^ 2)) := by
    rw [sub_eq_add_neg, ← arctan_neg, arctan_add (by nlinarith [sq_nonneg t])]
    congr 1
    rw [show 1 - 2 * t * -t = 1 + 2 * t ^ 2 by ring]; ring
  have r : arcsin (1 / 3) = arctan (1 / 3 / √(1 - (1 / 3) ^ 2)) := by
    rw [arcsin_eq_arctan (by constructor <;> norm_num)]
  rw [e, r]
  apply arctan_strictMono.monotone
  have s : 0 < √(1 - (1 / 3 : ℝ) ^ 2) := sqrt_pos.mpr (by norm_num)
  have q := sq_sqrt (show (0 : ℝ) ≤ 1 - (1 / 3) ^ 2 by norm_num)
  rw [div_le_div_iff₀ (by positivity) s]
  nlinarith [sq_nonneg (√(1 - (1 / 3 : ℝ) ^ 2) * t - 2 / 3), sq_nonneg t, sq_nonneg (3 * √(1 - (1 / 3 : ℝ) ^ 2) * t - 2)]

theorem half_tan {x : ℝ} (hx : 0 ≤ x) (h : x < π / 2) : x / 2 ≤ arctan (tan x / 2) := by
  have c : 0 < cos (x / 2) := cos_pos_of_mem_Ioo ⟨by linarith [pi_pos], by linarith⟩
  have c' : 0 < cos x := cos_pos_of_mem_Ioo ⟨by linarith [pi_pos], h⟩
  have s : 0 ≤ sin (x / 2) := sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith [pi_pos])
  have k : tan (x / 2) ≤ tan x / 2 := by
    have a : sin x = 2 * sin (x / 2) * cos (x / 2) := by rw [← sin_two_mul]; ring_nf
    have b : cos x = 2 * cos (x / 2) ^ 2 - 1 := by rw [← cos_two_mul]; ring_nf
    rw [tan_eq_sin_div_cos, tan_eq_sin_div_cos, div_div, div_le_div_iff₀ c (by positivity), a, b]
    nlinarith [sin_sq_add_cos_sq (x / 2), mul_nonneg s (sq_nonneg (sin (x / 2)))]
  calc x / 2 = arctan (tan (x / 2)) := (arctan_tan (by linarith [pi_pos]) (by linarith)).symm
    _ ≤ _ := arctan_strictMono.monotone k

/-- The mean losses of two neighbouring points of negative strength add to at least a right angle. -/
theorem mean_loss {x y : ℝ} (hx : 0 ≤ x) (hx' : x < π / 2) (hy : 0 ≤ y) (hy' : y < π / 2) :
    (x - arctan (tan x / 2)) + (y - arctan (tan y / 2)) ≤ arccos (cos x * cos y) := by
  have cx : 0 ≤ cos x := cos_nonneg_of_mem_Icc ⟨by linarith [pi_pos], hx'.le⟩
  have cy : 0 ≤ cos y := cos_nonneg_of_mem_Icc ⟨by linarith [pi_pos], hy'.le⟩
  have a : x ≤ arccos (cos x * cos y) := by
    conv_lhs => rw [← arccos_cos hx (by linarith [pi_pos])]
    exact antitone_arccos (mul_le_of_le_one_right cx (cos_le_one y))
  have b : y ≤ arccos (cos x * cos y) := by
    conv_lhs => rw [← arccos_cos hy (by linarith [pi_pos])]
    exact antitone_arccos (mul_le_of_le_one_left cy (cos_le_one x))
  linarith [half_tan hx hx', half_tan hy hy']

/-! Section 4 of graph-ratio-growth. The phase estimates are hypotheses.
The differential comparison and the grouping of terminals remain analytic inputs. -/

theorem split_cost {x h f p σ : ℝ} (hx : 0 ≤ x) (hx' : x ≤ h) (hf0 : 0 ≤ f) (hf : f ≤ h)
    (gain : f ≤ x + h/2) (hs : f ≤ σ) (hp : 0 ≤ p) (hp' : p ≤ 1) :
    let J := (2*f-x)/3
    let L := (2-3*p)*h + p*f - (1-p)*x - max ((2-3*p)*h) 0
    J ≤ h/2 ∧ J ≤ 2*σ/3 ∧ L ≤ J ∧ L ≤ p*σ := by
  dsimp only
  have a := le_max_left ((2-3*p)*h) (0 : ℝ)
  have b := le_max_right ((2-3*p)*h) (0 : ℝ)
  refine ⟨by linarith, by linarith, ?_, ?_⟩
  · rcases le_total p (2/3) with c | c
    · nlinarith [mul_nonneg (sub_nonneg.mpr c) (show 0 ≤ f+x by linarith)]
    · nlinarith [mul_nonneg (sub_nonneg.mpr c) (show 0 ≤ 3*h-f-x by linarith)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hp') hx, mul_le_mul_of_nonneg_left hs hp]

/-- Charge of a lasso with deficit `D = 2h - x` to its first join, for the length bound at small indices. -/
theorem few_modes_charge {D R x h f σ : ℝ} (hD : D = 2*h-x) (hR : h-f ≤ R) (hs : f ≤ σ)
    (hx : 0 ≤ x) (half : (2*f-x)/3 ≤ h/2) :
    D/2-R ≤ σ-x/2 ∧ D/2-R ≤ 3*h/4 ∧ (2*h ≤ D → D-h ≤ R → D/2-R ≤ 0) := by
  refine ⟨by linarith, by linarith, fun a b => by linarith⟩

/-- The budget for a branch with `b` loops and `n` whole half waves in its phase `n*2h+ψ`. -/
theorem few_modes_budget {E S R D g b n ψ h : ℝ} (hE : E = S+R) (hg : 0 ≤ g) (hψ : ψ ≤ 2*h)
    (phase : n*(2*h)+ψ = (b+1)*(2*h)+g-D+S) (charge : D/2-R ≤ 3/2*S) :
    h*(b-n) ≤ E := by
  nlinarith

theorem arctan_subadditive {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    arctan (a+b) ≤ arctan a + arctan b := by
  rcases lt_or_ge (a*b) 1 with h | h
  · rw [arctan_add h]
    apply arctan_strictMono.monotone
    rw [le_div_iff₀ (by linarith)]
    nlinarith [mul_pos ha hb]
  · have i : arctan a⁻¹ ≤ arctan b := by
      apply arctan_strictMono.monotone
      rw [inv_le_iff_one_le_mul₀ ha]
      linarith
    rw [arctan_inv_of_pos ha] at i
    linarith [arctan_lt_pi_div_two (a+b)]

/-- Three phases at one vertex, for the length bound when few modes lie below the frequency. -/
theorem vertex_phase (a b c : ℝ) :
    arctan (b+c) + arctan (a+c) + arctan (a+b) - arctan a - arctan b - arctan c < π := by
  have key : ∀ x y z : ℝ, x ≤ 0 →
      arctan (y+z) + arctan (x+z) + arctan (x+y) - arctan x - arctan y - arctan z < π := by
    intro x y z hx
    have p : arctan (x+z) ≤ arctan z := arctan_strictMono.monotone (by linarith)
    have q : arctan (x+y) ≤ arctan y := arctan_strictMono.monotone (by linarith)
    linarith [arctan_lt_pi_div_two (y+z), neg_pi_div_two_lt_arctan x]
  rcases le_or_gt a 0 with ha | ha
  · exact key a b c ha
  rcases le_or_gt b 0 with hb | hb
  · have := key b a c hb
    rw [add_comm b a] at this
    linarith
  rcases le_or_gt c 0 with hc | hc
  · have := key c a b hc
    rw [add_comm c a, add_comm c b] at this
    linarith
  · linarith [arctan_subadditive ha hb, arctan_subadditive ha hc, arctan_subadditive hb hc,
      arctan_lt_pi_div_two (a+b), arctan_lt_pi_div_two (a+c), arctan_lt_pi_div_two (b+c), pi_pos]

theorem split_exact {D R p q h : ℝ} (hd : h ≤ D) (hh : 14/9 < h)
    (hr : 0 ≤ R) (hp : 2/3 + 27*q^2 < p) :
    (1-p)*D - p*R < D/3 - 2*R/3 - 42*q^2 := by
  have a : 0 < D+R := by linarith
  nlinarith [mul_lt_mul_of_pos_right hp a, mul_le_mul_of_nonneg_right
    (show 14/9 ≤ D+R by linarith) (sq_nonneg q)]

/-- Two deficits merge. Tangent bounds add before traversing the next edge. -/
theorem group_join {u v U V d a b q K : ℝ} (hq : 0 ≤ q) (hd : 0 ≤ d)
    (ha : d ≤ a) (hb : d ≤ b)
    (hu : u ≤ U - q*a*max 1 (K*U)) (hv : v ≤ V - q*b*max 1 (K*V)) :
    u+v ≤ U+V - q*d*max 2 (K*(U+V)) := by
  have z : max 2 (K*(U+V)) ≤ max 1 (K*U)+max 1 (K*V) := by
    apply max_le
    · linarith [le_max_left (1 : ℝ) (K*U), le_max_left (1 : ℝ) (K*V)]
    · linarith [le_max_right (1 : ℝ) (K*U), le_max_right (1 : ℝ) (K*V)]
  have zu : 0 ≤ max 1 (K*U) := by positivity
  have zv : 0 ≤ max 1 (K*V) := by positivity
  linarith [mul_le_mul_of_nonneg_left z (mul_nonneg hq hd),
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left ha hq) zu,
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hb hq) zv]

theorem group_slope {Y K : ℝ} (hY : 0 ≤ Y) (hK : 1+Y ≤ K) :
    1+Y^2 ≤ max 2 (K*Y) := by
  rcases le_total Y 1 with a | a
  · exact le_max_of_le_left (by nlinarith)
  · exact le_max_of_le_right (by nlinarith [mul_le_mul_of_nonneg_right hK hY])

/-- The tangent at the real maximizer, including the endpoint allowance. -/
theorem split_support {m j u b Δ q p : ℝ} (hq : 0 < q) (hj : 0 ≤ j)
    (pos : 0 < π*q-p*Δ → u = b) (neg : π*q-p*Δ < 0 → u = 0) :
    q*(m+j*π)+p*(u-j)*Δ+q*(b-j)*max (π-p*Δ/q) 0 ≤ q*(m+u*π) := by
  have id : q*(π-p*Δ/q) = π*q-p*Δ := by field_simp
  rcases lt_trichotomy (π-p*Δ/q) 0 with e | e | e
  · rw [max_eq_right e.le, neg (by linarith [mul_neg_of_pos_of_neg hq e])]
    have hn : π*q-p*Δ ≤ 0 := by linarith [mul_neg_of_pos_of_neg hq e]
    linarith [mul_nonpos_of_nonneg_of_nonpos hj hn]
  · rw [max_eq_right e.le]
    rw [e, mul_zero] at id
    linarith [congrArg (fun z : ℝ => (j-u)*z) id]
  · rw [max_eq_left e.le, pos (by linarith [mul_pos hq e])]
    rw [mul_right_comm q (b-j), id]
    exact le_of_eq (by ring)

theorem split_limit {C t r p B X h : ℝ} (hx : X = (1-3*t)*r)
    (hr : (C-1+2*t)*r + arctan X = h)
    (opt : B * max (2-3*p) 0 = t*(2-3*p)) :
    arctan X - p*X + r*(C-1+p+B*max (2-3*p) 0) = h := by
  rw [opt]
  rw [← hr]
  rw [hx]
  ring

/-- Three slopes with sum zero: the phases at a vertex of degree three add up to less than a quarter wave. -/
theorem vertex_balance {a b c : ℝ} (h : a+b+c = 0) :
    |arctan a+arctan b+arctan c| < π/2 := by
  have npos : ∀ {x : ℝ}, x ≤ 0 → arctan x ≤ 0 := fun {x} hx => by simpa using arctan_mono hx
  have key : ∀ {x y z : ℝ}, x+y+z = 0 → arctan x+arctan y+arctan z < π/2 := by
    intro x y z h
    rcases le_or_gt x 0 with hx | hx
    · rcases le_or_gt y 0 with hy | hy
      · linarith [arctan_lt_pi_div_two z, npos hx, npos hy]
      · have : arctan z ≤ arctan (-x) := arctan_mono (by linarith)
        rw [arctan_neg] at this; linarith [arctan_lt_pi_div_two y]
    · have : arctan z ≤ arctan (-y) := arctan_mono (by linarith)
      rw [arctan_neg] at this; linarith [arctan_lt_pi_div_two x]
  have n := key (x := -a) (y := -b) (z := -c) (by linarith)
  rw [arctan_neg, arctan_neg, arctan_neg] at n
  exact abs_lt.mpr ⟨by linarith, key h⟩

/-- A nonnegative pair covers a third number: its arctangents pay for it. -/
theorem arctan_cover {p q n : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (h : 0 ≤ p+q+n) :
    0 ≤ arctan p+arctan q+arctan n := by
  have m : arctan (-(p+q)) ≤ arctan n := arctan_mono (by linarith)
  rw [arctan_neg] at m
  rcases hp.eq_or_lt with rfl | hp'
  · simp at m ⊢; linarith
  rcases hq.eq_or_lt with rfl | hq'
  · simp at m ⊢; linarith
  linarith [arctan_subadditive hp' hq']

/-- Three negative edges 12, 23, 34 on a path in K₄. -/
theorem k4_path {a b c d e f : ℝ} (ha : a < 0) (hd : d < 0) (hf : f < 0)
    (h2 : 0 < a+d+e) (h3 : 0 < b+d+f) (h13 : b^2 < (a+b+c)*(b+d+f)) :
    0 ≤ arctan a+arctan b+arctan c+arctan d+arctan e+arctan f := by
  have h1 : b < a+b+c := by
    by_contra h
    have hb : 0 < b := by linarith
    nlinarith [mul_le_mul_of_nonneg_right (not_lt.mp h) h3.le]
  have x := arctan_cover (p := c) (q := 0) (n := a) (by linarith) le_rfl (by linarith)
  have y := arctan_cover (p := b) (q := 0) (n := f) (by linarith) le_rfl (by linarith)
  have z := arctan_cover (p := e) (q := 0) (n := d) (by linarith) le_rfl (by linarith)
  simp only [arctan_zero] at x y z
  linarith

/-- K₄ with a negative edge 12. The edges are a = 12, b = 13, c = 14, d = 23, e = 24, f = 34. -/
theorem k4_edge {a b c d e f : ℝ} (ha : a < 0)
    (h1 : 0 < a+b+c) (h2 : 0 < a+d+e) (h3 : 0 < b+d+f) (h4 : 0 < c+e+f)
    (h12 : a^2 < (a+b+c)*(a+d+e)) (h13 : b^2 < (a+b+c)*(b+d+f)) (h14 : c^2 < (a+b+c)*(c+e+f))
    (h23 : d^2 < (a+d+e)*(b+d+f)) (h24 : e^2 < (a+d+e)*(c+e+f)) :
    0 ≤ arctan a+arctan b+arctan c+arctan d+arctan e+arctan f := by
  have one : ∀ {p n : ℝ}, 0 ≤ p → 0 ≤ p+n → 0 ≤ arctan p+arctan n := by
    intro p n hp h
    have := arctan_cover (p := p) (q := 0) (n := n) hp le_rfl (by linarith)
    simpa using this
  have pos : ∀ {p : ℝ}, 0 ≤ p → 0 ≤ arctan p := fun h => arctan_nonneg.mpr h
  rcases lt_or_ge b 0 with hb | hb
  · have hc : 0 < c := by linarith
    rcases lt_or_ge f 0 with hf | hf
    · linarith [k4_path (a := a) (b := d) (c := e) (d := b) (e := c) (f := f) ha hb hf
        (by linarith) (by linarith) (by nlinarith)]
    rcases lt_or_ge e 0 with he | he
    · linarith [k4_path (a := b) (b := d) (c := f) (d := a) (e := c) (f := e) hb ha he
        (by linarith) (by linarith) (by nlinarith)]
    rcases lt_or_ge d 0 with hd | hd
    · linarith [one hc.le (by linarith : 0 ≤ c+a), one he (by linarith : 0 ≤ e+d),
        one hf (by linarith : 0 ≤ f+b)]
    · linarith [one hc.le (by linarith : 0 ≤ c+b), arctan_cover hd he (by linarith : 0 ≤ d+e+a),
        pos hf]
  rcases lt_or_ge c 0 with hc | hc
  · rcases lt_or_ge f 0 with hf | hf
    · linarith [k4_path (a := a) (b := e) (c := d) (d := c) (e := b) (f := f) ha hc hf
        (by linarith) (by linarith) (by nlinarith)]
    rcases lt_or_ge d 0 with hd | hd
    · linarith [k4_path (a := c) (b := e) (c := f) (d := a) (e := b) (f := d) hc ha hd
        (by linarith) (by linarith) (by nlinarith)]
    rcases lt_or_ge e 0 with he | he
    · linarith [one hb (by linarith : 0 ≤ b+a), one hd (by linarith : 0 ≤ d+e),
        one hf (by linarith : 0 ≤ f+c)]
    · linarith [one hb (by linarith : 0 ≤ b+c), arctan_cover hd he (by linarith : 0 ≤ d+e+a),
        pos hf]
  rcases lt_or_ge d 0 with hd | hd
  · rcases lt_or_ge f 0 with hf | hf
    · linarith [k4_path (a := a) (b := b) (c := c) (d := d) (e := e) (f := f) ha hd hf
        (by linarith) (by linarith) (by nlinarith)]
    · linarith [one (p := e) (by linarith) (by linarith : 0 ≤ e+d),
        arctan_cover hb hc (by linarith : 0 ≤ b+c+a), pos hf]
  rcases lt_or_ge e 0 with he | he
  · rcases lt_or_ge f 0 with hf | hf
    · linarith [k4_path (a := a) (b := c) (c := b) (d := e) (e := d) (f := f) ha he hf
        (by linarith) (by linarith) (by nlinarith)]
    · linarith [one hd (by linarith : 0 ≤ d+e), arctan_cover hb hc (by linarith : 0 ≤ b+c+a),
        pos hf]
  rcases lt_or_ge f 0 with hf | hf
  · linarith [arctan_cover hb hc (by linarith : 0 ≤ b+c+a),
      arctan_cover hd he (by linarith : 0 ≤ d+e+a), arctan_cover hb hd (by linarith : 0 ≤ b+d+f),
      arctan_cover hc he (by linarith : 0 ≤ c+e+f)]
  · linarith [arctan_cover hb hc (by linarith : 0 ≤ b+c+a), pos hd, pos he, pos hf]

/-- Inequality (A) of Step 12 for K₄: principal minors of order one and two suffice. -/
theorem k4_phase_sum {a b c d e f : ℝ}
    (h1 : 0 < a+b+c) (h2 : 0 < a+d+e) (h3 : 0 < b+d+f) (h4 : 0 < c+e+f)
    (h12 : a^2 < (a+b+c)*(a+d+e)) (h13 : b^2 < (a+b+c)*(b+d+f)) (h14 : c^2 < (a+b+c)*(c+e+f))
    (h23 : d^2 < (a+d+e)*(b+d+f)) (h24 : e^2 < (a+d+e)*(c+e+f)) (h34 : f^2 < (b+d+f)*(c+e+f)) :
    0 ≤ arctan a+arctan b+arctan c+arctan d+arctan e+arctan f := by
  have pos : ∀ {p : ℝ}, 0 ≤ p → 0 ≤ arctan p := fun h => arctan_nonneg.mpr h
  rcases lt_or_ge a 0 with ha | ha
  · exact k4_edge ha h1 h2 h3 h4 h12 h13 h14 h23 h24
  rcases lt_or_ge f 0 with hf | hf
  · linarith [k4_edge (a := f) (b := b) (c := d) (d := c) (e := e) (f := a) hf (by linarith)
      (by linarith) (by linarith) (by linarith) (by nlinarith) (by nlinarith) (by nlinarith)
      (by nlinarith) (by nlinarith)]
  rcases lt_or_ge b 0 with hb | hb
  · linarith [k4_edge (a := b) (b := a) (c := c) (d := d) (e := f) (f := e) hb (by linarith)
      (by linarith) (by linarith) (by linarith) (by nlinarith) (by nlinarith) (by nlinarith)
      (by nlinarith) (by nlinarith)]
  rcases lt_or_ge c 0 with hc | hc
  · linarith [k4_edge (a := c) (b := a) (c := b) (d := e) (e := f) (f := d) hc (by linarith)
      (by linarith) (by linarith) (by linarith) (by nlinarith) (by nlinarith) (by nlinarith)
      (by nlinarith) (by nlinarith)]
  rcases lt_or_ge d 0 with hd | hd
  · linarith [k4_edge (a := d) (b := a) (c := e) (d := b) (e := f) (f := c) hd (by linarith)
      (by linarith) (by linarith) (by linarith) (by nlinarith) (by nlinarith) (by nlinarith)
      (by nlinarith) (by nlinarith)]
  rcases lt_or_ge e 0 with he | he
  · linarith [k4_edge (a := e) (b := a) (c := d) (d := c) (e := f) (f := b) he (by linarith)
      (by linarith) (by linarith) (by linarith) (by nlinarith) (by nlinarith) (by nlinarith)
      (by nlinarith) (by nlinarith)]
  linarith [pos ha, pos hb, pos hc, pos hd, pos he, pos hf]

/-- A double edge in Step 12: the minor bounds its two phases from below. -/
theorem double_edge {a a' τ : ℝ} (hS : 0 ≤ a+a') (hτ : 0 ≤ τ)
    (h : τ+|√(1+a^2)-√(1+a'^2)| ≤ a+a') : arctan τ ≤ arctan a+arctan a' := by
  wlog haa : a' ≤ a generalizing a a'
  · linarith [this (a := a') (a' := a) (by linarith) (by rw [abs_sub_comm]; linarith) (by linarith)]
  have ha : 0 ≤ a := by linarith
  rcases le_or_gt 0 a' with h' | h'
  · have k := arctan_cover (p := a) (q := a') (n := -τ) ha h'
      (by linarith [abs_nonneg (√(1+a^2)-√(1+a'^2))])
    rw [arctan_neg] at k; linarith
  -- Let r = √(1+a²)-a and s = √(1+p²)-p with p = -a'. Then a = (1-r²)/(2r) and τ ≤ s-r.
  obtain ⟨p, rfl⟩ : ∃ p, a' = -p := ⟨-a', by ring⟩
  have hp : 0 < p := by linarith
  have root : ∀ {x : ℝ}, 0 ≤ x → ∃ r, √(1+x^2) = x+r ∧ 0 < r ∧ r ≤ 1 ∧ 2*r*x = 1-r^2 := by
    intro x hx
    have e : √(1+x^2)^2 = 1+x^2 := sq_sqrt (by positivity)
    have n : 0 ≤ √(1+x^2) := sqrt_nonneg _
    refine ⟨√(1+x^2)-x, by ring, ?_, ?_, by nlinarith⟩ <;> nlinarith
  obtain ⟨r, er, hr, hr1, ra⟩ := root ha
  obtain ⟨s, es, hs, hs1, sp⟩ := root hp.le
  rw [neg_sq, er, es] at h
  have ht : τ ≤ s-r := by linarith [le_abs_self (a+r-(p+s))]
  have key : τ*(1+a*p) ≤ a-p := by
    have rs : 0 < r*s := mul_pos hr hs
    have l : 4*(r*s)*(1+a*p) = 4*(r*s)+(1-r^2)*(1-s^2) := by rw [← ra, ← sp]; ring
    have m : 4*(r*s)*(a-p) = 2*(s-r)*(1+r*s) := by
      have : 4*(r*s)*(a-p) = 2*s*(2*r*a)-2*r*(2*s*p) := by ring
      rw [this, ra, sp]; ring
    have b : 4*(r*s)+(1-r^2)*(1-s^2) ≤ 2*(1+r*s) := by
      nlinarith [sq_nonneg (s-r), mul_le_one₀ hr1 hs.le hs1]
    have g : τ*(4*(r*s)*(1+a*p)) ≤ 4*(r*s)*(a-p) := by
      rw [l, m]
      calc τ*(4*(r*s)+(1-r^2)*(1-s^2)) ≤ τ*(2*(1+r*s)) := mul_le_mul_of_nonneg_left b hτ
        _ ≤ (s-r)*(2*(1+r*s)) := mul_le_mul_of_nonneg_right ht (by positivity)
        _ = 2*(s-r)*(1+r*s) := by ring
    nlinarith
  have q : arctan a - arctan p = arctan ((a-p)/(1+a*p)) := by
    rw [sub_eq_add_neg, ← arctan_neg, arctan_add (by nlinarith)]
    congr 1; ring
  rw [arctan_neg, ← sub_eq_add_neg, q]
  exact arctan_mono ((le_div_iff₀ (by positivity)).mpr key)

/-- Concavity of the arctangent at the midpoint. -/
theorem mean_arctan {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) :
    arctan x+arctan y ≤ 2*arctan ((x+y)/2) := by
  set t := (x+y)/2
  have ht : 0 ≤ t := by positivity
  have step : ∀ {u w : ℝ}, 0 ≤ u → 0 ≤ w → arctan u-arctan w = arctan ((u-w)/(1+u*w)) := by
    intro u w hu hw
    rw [sub_eq_add_neg, ← arctan_neg, arctan_add (by nlinarith [mul_nonneg hu hw])]
    congr 1; ring
  wlog h : x ≤ y generalizing x y
  · have := this hy hx (by positivity) (by linarith)
    rw [add_comm y x] at this; linarith
  have g : arctan y-arctan t ≤ arctan t-arctan x := by
    rw [step hy ht, step ht hx]
    apply arctan_mono
    have e : y-t = t-x := by simp only [t]; ring
    rw [e]
    have hxy : x ≤ t := by simp only [t]; linarith
    exact div_le_div_of_nonneg_left (by linarith) (by positivity)
      (by nlinarith [mul_le_mul_of_nonneg_left h ht])
  linarith

/-- Inequality (A) of Step 12 for the ring with double edges a, a' and b, b' and single edges c, d. -/
theorem ring_phase_sum {a a' b b' c d : ℝ}
    (h1 : 0 < a+a'+d) (h2 : 0 < a+a'+c) (h3 : 0 < b+b'+c) (h4 : 0 < b+b'+d)
    (h12 : (√(1+a^2)-√(1+a'^2))^2 ≤ (a+a'+c)*(a+a'+d))
    (h34 : (√(1+b^2)-√(1+b'^2))^2 ≤ (b+b'+c)*(b+b'+d))
    (h23 : c^2 < (a+a'+c)*(b+b'+c)) :
    0 ≤ arctan a+arctan a'+arctan b+arctan b'+arctan c+arctan d := by
  have mono : ∀ {x y : ℝ}, 0 ≤ x+y → 0 ≤ arctan x+arctan y := by
    intro x y h
    have := arctan_mono (show -y ≤ x by linarith)
    rw [arctan_neg] at this; linarith
  -- One double edge with negative sum is paid for by the two single edges.
  have low : ∀ {x y : ℝ}, x+y < 0 → 0 < x+y+c → 0 < x+y+d →
      0 ≤ arctan x+arctan y+arctan c+arctan d := by
    intro x y hn hc hd
    rcases le_or_gt 0 x with hx | hx
    · linarith [arctan_cover hx (by linarith : 0 ≤ c) (by linarith : 0 ≤ x+c+y),
        arctan_nonneg.mpr (by linarith : 0 ≤ d)]
    rcases le_or_gt 0 y with hy | hy
    · linarith [arctan_cover hy (by linarith : 0 ≤ c) (by linarith : 0 ≤ y+c+x),
        arctan_nonneg.mpr (by linarith : 0 ≤ d)]
    · linarith [mono (by linarith : 0 ≤ c+x), mono (by linarith : 0 ≤ d+y)]
  rcases lt_or_ge (a+a') 0 with hS | hS
  · have hT : 0 ≤ b+b' := by
      by_contra hT
      have hc : 0 < c := by linarith
      nlinarith [mul_lt_mul'' (by linarith : a+a'+c < c) (by linarith : b+b'+c < c) h2.le h3.le]
    linarith [low hS h2 h1, mono hT]
  rcases lt_or_ge (b+b') 0 with hT | hT
  · linarith [low hT h3 h4, mono hS]
  rcases le_or_gt 0 (c+d) with hcd | hcd
  · linarith [mono hS, mono hT, mono hcd]
  -- Both single edges together are negative. Each double edge pays for their mean.
  have pay : ∀ {x y : ℝ}, 0 ≤ x+y → 0 < x+y+c → 0 < x+y+d →
      (√(1+x^2)-√(1+y^2))^2 ≤ (x+y+c)*(x+y+d) → arctan (-(c+d)/2) ≤ arctan x+arctan y := by
    intro x y h hc hd m
    refine double_edge h (by linarith) ?_
    have : |√(1+x^2)-√(1+y^2)| ≤ x+y+(c+d)/2 :=
      abs_le_of_sq_le_sq (by nlinarith [sq_nonneg (c-d)]) (by linarith)
    linarith
  have two : 0 ≤ 2*arctan (-(c+d)/2)+arctan c+arctan d := by
    have half : ∀ {x y : ℝ}, x ≤ y → x+y < 0 → 0 ≤ 2*arctan (-(x+y)/2)+arctan x+arctan y := by
      intro x y hxy hs
      have ht : 0 < -(x+y)/2 := by linarith
      rcases le_or_gt 0 y with hy | hy
      · have i := arctan_subadditive ht ht
        have k := arctan_cover (p := -(x+y)) (q := y) (n := x) (by linarith) hy (by linarith)
        rw [show -(x+y)/2+-(x+y)/2 = -(x+y) by ring] at i
        linarith
      · have v := mean_arctan (x := -x) (y := -y) (by linarith) (by linarith)
        rw [arctan_neg, arctan_neg, show (-x+-y)/2 = -(x+y)/2 by ring] at v
        linarith
    rcases le_total c d with h | h
    · exact half h hcd
    · have := half h (by linarith : d+c < 0)
      rw [add_comm d c] at this; linarith
  linarith [pay hS h2 h1 h12, pay hT h3 h4 h34]

/-- Step 13: the two vertex values of the ring are free at frequency one, and five rings in a closed chain
have at least fifteen modes up to one on a length below fourteen half waves. -/
theorem chain_of_rings {p τ : ℝ} (hp : cos p = -(1/√2)*sin p) (hτ : cos τ = √2*sin τ)
    (sp : sin p ≠ 0) (sτ : sin τ ≠ 0) :
    cos τ/sin τ+2*(cos p/sin p) = 0 ∧ 5*(3*π-arccos (7/9)) < 14*π := by
  constructor
  · rw [hp, hτ]
    have h : √2*√2 = 2 := mul_self_sqrt (by norm_num)
    have n : √2 ≠ 0 := by positivity
    field_simp
    nlinarith
  · have a : π/5 < arccos (7/9) := by
      have c : (7/9 : ℝ) < cos (π/5) := by
        rw [cos_pi_div_five]
        have : (19/9 : ℝ) < √5 := by
          rw [show (19/9 : ℝ) = √((19/9)^2) from (sqrt_sq (by norm_num)).symm]
          exact sqrt_lt_sqrt (by norm_num) (by norm_num)
        linarith
      have d := arccos_lt_arccos (by norm_num : (-1 : ℝ) ≤ 7/9) c (cos_le_one _)
      rwa [arccos_cos (by positivity) (by linarith [pi_pos])] at d
    linarith

/-- Step 14, one ring: the largest gain of a symmetric ring, attained at `tan v = √2`. -/
theorem ring_gain {T : ℝ} (hT : 0 ≤ T) :
    arctan T - arctan (T / 2) ≤ arctan (√2 / 4) := by
  have hs : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have h0 : 0 < √2 := Real.sqrt_pos.mpr (by norm_num)
  have h1 : arctan T - arctan (T / 2) = arctan (T / (2 + T ^ 2)) := by
    have h : arctan T + arctan (-(T / 2)) = arctan ((T + -(T / 2)) / (1 - T * -(T / 2))) :=
      Real.arctan_add (by nlinarith [sq_nonneg T])
    rw [Real.arctan_neg] at h
    rw [sub_eq_add_neg, h]
    congr 1
    have : (2 + T ^ 2) ≠ 0 := by positivity
    have : (1 - T * -(T / 2)) ≠ 0 := by nlinarith [sq_nonneg T]
    rw [div_eq_div_iff (by assumption) (by assumption)]
    ring
  rw [h1]
  apply Real.arctan_strictMono.monotone
  rw [div_le_div_iff₀ (by positivity) (by norm_num)]
  nlinarith [mul_nonneg h0.le (sq_nonneg (T - √2))]

/-- Window paper, Theorem 1.3. A closed chain holds more than `∑ φ + ∑ u - 2 max u` only if the gains
`g u i` of the pieces over their lengths outweigh twice the largest reflection angle `u j`. -/
theorem chain_budget {ι : Type*} [Fintype ι] (φ ℓ u : ι → ℝ) (g A : ℝ) (j : ι) (hg : 0 ≤ g)
    (hmax : ∀ i, u i ≤ u j) (hring : ∀ i, φ i ≤ ℓ i - (1 - g) * u i)
    (hclose : A ≤ ∑ i, (φ i + u i) - 2 * u j) :
    A - ∑ i, ℓ i ≤ (Fintype.card ι * g - 2) * u j := by
  have h1 : ∑ i, (φ i + u i) ≤ ∑ i, (ℓ i + g * u j) :=
    Finset.sum_le_sum fun i _ => by nlinarith [hring i, mul_le_mul_of_nonneg_left (hmax i) hg]
  have h2 : ∑ i, (ℓ i + g * u j) = ∑ i, ℓ i + Fintype.card ι * (g * u j) := by
    simp [Finset.sum_add_distrib]
  rw [h2] at h1
  linarith [show (Fintype.card ι * g - 2) * u j = Fintype.card ι * (g * u j) - 2 * u j by ring]

/-- Window paper, Proposition 8.1. Two double edges and one piece that never gains by itself. -/
theorem five_cycle_budget {x y z m g : ℝ} (hg : 0 ≤ g) (hg' : 2 * g ≤ 1) (hm : 0 ≤ m)
    (hx : x ≤ m) (hy : y ≤ m) (hz : z ≤ m) : g * (x + y) + z - 2 * m ≤ 0 := by
  nlinarith [mul_le_mul_of_nonneg_left hx hg, mul_le_mul_of_nonneg_left hy hg,
    mul_le_mul_of_nonneg_right hg' hm]

/-- The gain `2 γ / π` of a double edge with `γ = arccos (7/9)` is below one half. -/
theorem ring_gain_lt_half : 4 * arccos (7 / 9) < π := by
  have h : arccos (7 / 9) < arccos (√2 / 2) := by
    refine arccos_lt_arccos (by linarith [sqrt_nonneg 2]) ?_ (by norm_num)
    nlinarith [sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num), sqrt_nonneg 2]
  rw [← cos_pi_div_four, arccos_cos (by positivity) (by linarith [pi_pos])] at h
  linarith

/-- Step 16. Energy of the unit current with circulations `ξ` and `η` through `K₄` without the edge `pq`.
The resistances `a b c d e` on `pr ps rq sq rs` may have either sign. -/
def currentEnergy (a b c d e ξ η : ℝ) : ℝ :=
  a * (1 / 2 + ξ) ^ 2 + b * (1 / 2 - ξ) ^ 2 + c * (1 / 2 + η) ^ 2 + d * (1 / 2 - η) ^ 2 + e * (ξ - η) ^ 2

/-- A random unit current with mean square one on every edge. If no unit current has energy below `R`,
then `R` is at most the sum of the resistances, whatever their signs. -/
theorem resistance_le_length {a b c d e R : ℝ} (h : ∀ ξ η, R ≤ currentEnergy a b c d e ξ η) :
    R ≤ a + b + c + d + e := by
  have h1 := h 1 1
  have h2 := h (-1) (-1)
  have h3 := h 1 (-1)
  have h4 := h (-1) 1
  have h5 := h 0 0
  simp only [currentEnergy] at *
  linarith

/-- The excess of the length over the energy of the symmetric current is at least half the trace
of the circulation form, if that form is at least `-κ`. -/
theorem circulation_trace {a b c d e κ : ℝ}
    (h : ∀ x y : ℝ, -κ * (x ^ 2 + y ^ 2) ≤ (a + b + e) * x ^ 2 - 2 * e * x * y + (c + d + e) * y ^ 2) :
    ((a + b + e) + (c + d + e)) / 2 - κ / 2 ≤ a + b + c + d + e - (a + b + c + d) / 4 := by
  have h1 := h 1 1
  linarith

end TreeLeaves

end

#print axioms TreeLeaves.tan_phi
#print axioms TreeLeaves.loop_estimate
#print axioms TreeLeaves.budget_superadd
#print axioms TreeLeaves.loop_budget
#print axioms TreeLeaves.split_concave
#print axioms TreeLeaves.balance
#print axioms TreeLeaves.length_bound
#print axioms TreeLeaves.reciprocal_flux
#print axioms TreeLeaves.hardy_extension
#print axioms TreeLeaves.mass_increment
#print axioms TreeLeaves.many_conclusion
#print axioms TreeLeaves.lasso_trial
#print axioms TreeLeaves.tan_cubic
#print axioms TreeLeaves.deficit_budget
#print axioms TreeLeaves.deficit_tangent
#print axioms TreeLeaves.deficit_inputs
#print axioms TreeLeaves.deficit_line
#print axioms TreeLeaves.trace_normalization
#print axioms TreeLeaves.loop_shortfall
#print axioms TreeLeaves.loop_winding_loss
#print axioms TreeLeaves.loop_coordinate
#print axioms TreeLeaves.loop_tradeoff
#print axioms TreeLeaves.Branch.size_ge
#print axioms TreeLeaves.Branch.torsional_deficit
#print axioms TreeLeaves.join_derivative
#print axioms TreeLeaves.join_slope
#print axioms TreeLeaves.join_negative
#print axioms TreeLeaves.join_mixed_slack
#print axioms TreeLeaves.cut_length
#print axioms TreeLeaves.cut_one
#print axioms TreeLeaves.fold_derivative
#print axioms TreeLeaves.wave_budget
#print axioms TreeLeaves.join_strict_slope
#print axioms TreeLeaves.join_loss
#print axioms TreeLeaves.gain_lt
#print axioms TreeLeaves.block_budget
#print axioms TreeLeaves.arcsin_lt_of_cube
#print axioms TreeLeaves.hanging_trees
#print axioms TreeLeaves.single_tips
#print axioms TreeLeaves.shape_pairs
#print axioms TreeLeaves.one_input_values
#print axioms TreeLeaves.two_singles
#print axioms TreeLeaves.third_single
#print axioms TreeLeaves.tip_count
#print axioms TreeLeaves.join_midpoint
#print axioms TreeLeaves.cycle_margin
#print axioms TreeLeaves.short_terminal
#print axioms TreeLeaves.phase_closing
#print axioms TreeLeaves.phase_gain
#print axioms TreeLeaves.mean_loss
#print axioms TreeLeaves.split_cost
#print axioms TreeLeaves.few_modes_charge
#print axioms TreeLeaves.few_modes_budget
#print axioms TreeLeaves.arctan_subadditive
#print axioms TreeLeaves.vertex_phase
#print axioms TreeLeaves.split_exact
#print axioms TreeLeaves.group_join
#print axioms TreeLeaves.group_slope
#print axioms TreeLeaves.split_support
#print axioms TreeLeaves.split_limit
#print axioms TreeLeaves.pair_phase
#print axioms TreeLeaves.triangle_budget
#print axioms TreeLeaves.arctan_cover
#print axioms TreeLeaves.k4_path
#print axioms TreeLeaves.k4_edge
#print axioms TreeLeaves.k4_phase_sum
#print axioms TreeLeaves.double_edge
#print axioms TreeLeaves.mean_arctan
#print axioms TreeLeaves.ring_phase_sum
#print axioms TreeLeaves.vertex_balance
#print axioms TreeLeaves.chain_of_rings
#print axioms TreeLeaves.ring_gain
#print axioms TreeLeaves.chain_budget
#print axioms TreeLeaves.five_cycle_budget
#print axioms TreeLeaves.ring_gain_lt_half
#print axioms TreeLeaves.resistance_le_length
#print axioms TreeLeaves.circulation_trace
