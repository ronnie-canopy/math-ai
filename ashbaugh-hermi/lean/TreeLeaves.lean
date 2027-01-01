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
from the notes, and the length bound and the conclusion of Theorem 1.8 from their stated inputs.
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

/-! Steps of Theorem 1.8. The level coordinate and the spectral counts are hypotheses. -/

/-- The length bound (8.3). Component i has length len i, s i eigenvalues below 1, d i Dirichlet
ends and n i free ends. The rest has l components, p of them with one boundary point. -/
theorem length_bound {ι : Type*} (S : Finset ι) (len : ι → ℝ) (s d n : ι → ℕ)
    {N k β γ q l p : ℕ} {total : ℝ}
    (one : ∀ i ∈ S, len i ≤ π * (s i + d i - 1 + n i / 2))
    (ht : total = ∑ i ∈ S, len i) (hs : ∑ i ∈ S, s i + 1 ≤ k + γ) (hd : ∑ i ∈ S, d i = q)
    (hn : ∑ i ∈ S, n i ≤ N + 2 * γ)
    (graph : q + 1 + γ ≤ S.card + l + β) (ends : 2 * l ≤ q + p) :
    total ≤ π * (N / 2 + k - 1 + 2 * β + S.card + p) := by
  have sum : total ≤ π * ((∑ i ∈ S, (s i : ℝ)) + (∑ i ∈ S, (d i : ℝ)) - S.card
      + (∑ i ∈ S, (n i : ℝ)) / 2) := by
    rw [ht]
    refine (Finset.sum_le_sum one).trans_eq ?_
    rw [← Finset.mul_sum, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_add_distrib,
      Finset.sum_div]
    simp
  refine sum.trans (mul_le_mul_of_nonneg_left ?_ pi_pos.le)
  have hs : (∑ i ∈ S, (s i : ℝ)) + 1 ≤ k + γ := by exact_mod_cast hs
  have hd : (∑ i ∈ S, (d i : ℝ)) = q := by exact_mod_cast hd
  have hn : (∑ i ∈ S, (n i : ℝ)) ≤ N + 2 * γ := by exact_mod_cast hn
  have graph : (q : ℝ) + 1 + γ ≤ S.card + l + β := by exact_mod_cast graph
  have ends : 2 * (l : ℝ) ≤ q + p := by exact_mod_cast ends
  linarith

/-- The last two displays in the proof of Theorem 1.8. Here v2, z2, u2 are the squared norms of
v, z and u, and V, Z the energies of v and z. H and P stand for the integrals of t h and t p. -/
theorem many_conclusion {k M a v2 z2 u2 V Z H P : ℝ} (hk : 1 ≤ k) (hM : 0 ≤ M)
    (hv : 0 ≤ V) (hz : 0 ≤ Z)
    (area : v2 ≤ π * M * a ^ 2 + 8 * π * (H + P)) (cut : a ^ 2 ≤ (k - 1) * π * V)
    (hH : H ≤ k * π * log 2 * V) (hP : P ≤ 4 * (k * π) * log 2 * V) (hz2 : z2 ≤ Z)
    (norm : √u2 ≤ √v2 + √z2) (hu : 0 ≤ u2) :
    u2 ≤ (π ^ 2 * (k - 1) * M + 40 * π ^ 2 * k * log 2 + 1) * (V + Z) := by
  have lg : 0 < log 2 := log_pos one_lt_two
  set C := π ^ 2 * (k - 1) * M + 40 * π ^ 2 * k * log 2 with hC
  have C0 : 0 ≤ C := by
    have : 0 ≤ k - 1 := by linarith
    have : 0 ≤ k := by linarith
    positivity
  have bound : v2 ≤ C * V := by
    have a1 := mul_le_mul_of_nonneg_left cut (mul_nonneg pi_pos.le hM)
    have a2 := mul_le_mul_of_nonneg_left (add_le_add hH hP) (show 0 ≤ 8 * π by positivity)
    rw [hC]; linarith
  have tot : √u2 ≤ √C * √V + √Z := by
    rw [← sqrt_mul C0]
    exact norm.trans (add_le_add (sqrt_le_sqrt bound) (sqrt_le_sqrt hz2))
  have sq := pow_le_pow_left₀ (sqrt_nonneg u2) tot 2
  rw [sq_sqrt hu] at sq
  refine sq.trans ?_
  have c := sq_sqrt C0
  have v := sq_sqrt hv
  have z := sq_sqrt hz
  nlinarith [sq_nonneg (√C * √Z - √V)]

end TreeLeaves
end

#print axioms TreeLeaves.tan_phi
#print axioms TreeLeaves.loop_estimate
#print axioms TreeLeaves.budget_superadd
#print axioms TreeLeaves.loop_budget
#print axioms TreeLeaves.split_concave
#print axioms TreeLeaves.balance
#print axioms TreeLeaves.length_bound
#print axioms TreeLeaves.many_conclusion
