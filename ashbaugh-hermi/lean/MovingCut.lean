import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.NumberTheory.ZetaValues
import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Topology.Algebra.InfiniteSum.NatInt
import Mathlib.Tactic

/-!
Prepared for Lotfi Hermi, mostly by Codex. Responses of moving domains, tex/moving-domains.tex.

`graph` is the cut bound (2.2), from the unit sums at the vertices. The second part takes the sine modes of an
interval, computes the position integrals and the vertex sums, and proves the bounds of Section 2.2 and the box
bound of Section 2.3 for the edge sum in (1.1). That (1.1) is the response of the loops is not proved here.
-/

namespace MovingCut
noncomputable def f (ν v : ℝ) := v^2/(v^2 + ν^2)

lemma increasing {ν x y : ℝ} (hn : 0 < ν) (hx : 0 ≤ x) (h : x ≤ y) :
    f ν x ≤ f ν y := by
  unfold f
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hx h 2) (sq_nonneg ν)]

/-- Joint mass on cut m and edge e is the consecutive Gibbs drop times
the conductance on crossing edges and zero elsewhere. -/
theorem cut {ι : Type*} {ν : ℝ} (hn : 0 < ν)
    (w gap : ℕ → ℝ) (span : ι → ℝ) (p : ℕ → ι → ℝ)
    (hp : ∀ m e, 0 ≤ p m e) (rows : ∀ m, HasSum (p m) (w m))
    (total : HasSum w 1)
    (cross : ∀ m e, p m e ≠ 0 → 0 ≤ gap m ∧ gap m ≤ span e) :
    (∑' m, w m * f ν (gap m)) ≤ ∑' m, ∑' e, p m e * f ν (span e) := by
  have pos (x : ℝ) : 0 ≤ f ν x := by unfold f; positivity
  have bound (x : ℝ) : f ν x ≤ 1 := by
    unfold f
    exact (div_le_one (by positivity)).mpr (by nlinarith)
  have upper (a x : ℝ) (ha : 0 ≤ a) : a * f ν x ≤ a :=
    mul_le_of_le_one_right ha (bound x)
  have hs (m : ℕ) : Summable (fun e => p m e * f ν (span e)) :=
    Summable.of_nonneg_of_le (fun e => mul_nonneg (hp m e) (pos _))
      (fun e => upper _ _ (hp m e)) (rows m).summable
  have hw (m : ℕ) : 0 ≤ w m := by
    rw [← (rows m).tsum_eq]
    exact tsum_nonneg (hp m)
  refine Summable.tsum_le_tsum ?_ (Summable.of_nonneg_of_le
    (fun m => mul_nonneg (hw m) (pos _)) (fun m => upper _ _ (hw m)) total.summable)
    (Summable.of_nonneg_of_le (fun m => tsum_nonneg fun e => mul_nonneg (hp m e) (pos _))
      (fun m => hasSum_le (fun e => upper _ _ (hp m e)) (hs m).hasSum (rows m)) total.summable)
  intro m
  refine hasSum_le ?_ ((rows m).mul_right (f ν (gap m))) (hs m).hasSum
  intro e
  by_cases h : p m e = 0
  · simp [h]
  exact mul_le_mul_of_nonneg_left (increasing hn (cross m e h).1 (cross m e h).2) (hp m e)

open Finset Filter Topology

lemma joint {α β : Type*} {p : α → β → ℝ} {w : α → ℝ}
    (hp : ∀ i j, 0 ≤ p i j) (row : ∀ i, HasSum (p i) (w i))
    (hw : HasSum w 1) : Summable (Function.uncurry p) := by
  refine (summable_prod_of_nonneg (fun x => hp x.1 x.2)).mpr
    ⟨fun i => (row i).summable, ?_⟩
  exact hw.summable.congr fun i => (row i).tsum_eq.symm

/-- Count each drop once for every vertex at or below its cut. -/
theorem drops {ρ : ℕ → ℝ} (dec : Antitone ρ) (prob : HasSum ρ 1) :
    HasSum (fun m : ℕ => (m+1:ℝ)*(ρ m - ρ (m+1))) 1 := by
  let p := fun i m : ℕ => if i ≤ m then ρ m - ρ (m+1) else 0
  have hn (i m) : 0 ≤ p i m := by
    unfold p
    split
    · exact sub_nonneg.mpr (dec (Nat.le_succ _))
    · exact le_rfl
  have row (i) : HasSum (p i) (ρ i) := by
    rw [hasSum_iff_tendsto_nat_of_nonneg (hn i)]
    have h := (tendsto_const_nhds (x := ρ i)).sub prob.summable.tendsto_atTop_zero
    rw [sub_zero] at h
    apply h.congr'
    filter_upwards [eventually_ge_atTop i] with n hin
    rw [← neg_sub, ← sum_Ico_sub ρ hin, ← sum_neg_distrib]
    rw [show Ico i n = (range n).filter (i ≤ ·) by ext; simp [and_comm], sum_filter]
    simp [p]
  have col (m) : HasSum (fun i => p i m) ((m+1:ℝ)*(ρ m - ρ (m+1))) := by
    have h := hasSum_sum_of_ne_finset_zero (L := .unconditional _) (f := fun i => p i m)
      (s := range (m+1)) (fun i hi => if_neg (by simp at hi; omega))
    convert h using 1
    rw [sum_congr rfl (g := fun _ => ρ m - ρ (m+1)) (fun i hi =>
      if_pos (Nat.le_of_lt_succ (mem_range.mp hi)))]
    simp [mul_sub]
  have hs := joint hn row prob
  have e : (∑' i, ∑' m, p i m) = 1 := by
    simp_rw [fun i => (row i).tsum_eq]
    exact prob.tsum_eq
  rw [← hs.tsum_comm] at e
  have h := hs.prod_symm.prod.hasSum
  change HasSum (fun m => ∑' i, p i m) (∑' m, ∑' i, p i m) at h
  rw [e] at h
  exact h.congr_fun (fun m => (col m).tsum_eq.symm)

variable {ι : Type*} (L R : ι → ℕ) (c : ι → ℝ)

noncomputable def flux (i : ℕ) (e : ι) :=
  (if L e = i then c e else 0) - (if R e = i then c e else 0)

noncomputable def across (m : ℕ) (e : ι) :=
  if L e ≤ m ∧ m < R e then c e else 0

lemma capacity (order : ∀ e, L e ≤ R e) (rule : ∀ i, HasSum (flux L R c i) 1)
    (m : ℕ) : HasSum (across L R c m) (m+1:ℝ) := by
  have h := hasSum_sum (f := flux L R c) (a := fun _ => (1:ℝ))
    (s := range (m+1)) (fun i _ => rule i)
  simp only [sum_const, card_range, nsmul_eq_mul, mul_one, Nat.cast_add, Nat.cast_one] at h
  refine h.congr_fun fun e => ?_
  simp [flux, across, sum_sub_distrib]
  have := order e
  split_ifs <;> first | omega | ring

lemma telescope (ρ : ℕ → ℝ) (order : ∀ e, L e ≤ R e) (e : ι) :
    HasSum (fun m => across L R c m e * (ρ m - ρ (m+1)))
      (c e * (ρ (L e) - ρ (R e))) := by
  have h := hasSum_sum_of_ne_finset_zero (L := .unconditional _) (s := Ico (L e) (R e))
    (f := fun m => across L R c m e * (ρ m - ρ (m+1)))
    (fun m hm => by rw [across, if_neg (mt mem_Ico.mpr hm), zero_mul])
  rw [← neg_sub, ← sum_Ico_sub ρ (order e), ← sum_neg_distrib, mul_sum]
  convert h using 1
  exact sum_congr rfl fun m hm => by rw [across, if_pos (mem_Ico.mp hm), neg_sub]

/-- The entire discrete implication from unit divergence to (2.2).
Indices start at zero. Equal energies and parallel edges are allowed. -/
theorem graph {ν : ℝ} (hn : 0 < ν) {E ρ : ℕ → ℝ}
    (energy : Monotone E) (dec : Antitone ρ) (prob : HasSum ρ 1)
    (order : ∀ e, L e ≤ R e) (hc : ∀ e, 0 ≤ c e)
    (rule : ∀ i, HasSum (flux L R c i) 1) :
    HasSum (fun e => c e * (ρ (L e) - ρ (R e))) 1 ∧
    (∑' m : ℕ, (m+1:ℝ)*(ρ m - ρ (m+1))*f ν (E (m+1) - E m)) ≤
      ∑' e, c e * (ρ (L e) - ρ (R e))*f ν (E (R e) - E (L e)) := by
  let p := fun m e => across L R c m e * (ρ m - ρ (m+1))
  let w := fun m : ℕ => (m+1:ℝ)*(ρ m - ρ (m+1))
  let span := fun e => E (R e) - E (L e)
  have hp (m e) : 0 ≤ p m e := by
    exact mul_nonneg (by unfold across; split; exact hc e; exact le_rfl)
      (sub_nonneg.mpr (dec (Nat.le_succ _)))
  have row (m) : HasSum (p m) (w m) :=
    (capacity L R c order rule m).mul_right _
  have hw := drops dec prob
  have hs := joint hp row hw
  have col (e) : HasSum (fun m => p m e) (c e * (ρ (L e) - ρ (R e))) :=
    telescope L R c ρ order e
  constructor
  · have h := hs.prod_symm.prod.hasSum
    change HasSum (fun e => ∑' m, p m e) (∑' e, ∑' m, p m e) at h
    rw [hs.tsum_comm] at h
    have he : (∑' m, ∑' e, p m e) = 1 := by
      simp_rw [fun m => (row m).tsum_eq]
      exact hw.tsum_eq
    rw [he] at h
    exact h.congr_fun fun e => (col e).tsum_eq.symm
  · let q := fun m e => p m e * f ν (span e)
    have hq : Summable (Function.uncurry q) := by
      refine Summable.of_nonneg_of_le (fun x => mul_nonneg (hp x.1 x.2)
        (by unfold f; positivity)) (fun x => mul_le_of_le_one_right (hp x.1 x.2) ?_) hs
      unfold f
      exact (div_le_one (by positivity)).mpr (by nlinarith)
    have eq (e) : (∑' m, q m e) = c e * (ρ (L e) - ρ (R e))*f ν (span e) :=
      ((col e).mul_right _).tsum_eq
    change _ ≤ ∑' e, c e * (ρ (L e) - ρ (R e))*f ν (span e)
    simp_rw [← eq]
    rw [hq.tsum_comm]
    refine cut hn w (fun m => E (m+1) - E m) span p hp row hw ?_
    intro m e h
    have hle : L e ≤ m ∧ m < R e := by
      by_contra hh
      exact h (by simp [p, across, hh])
    exact ⟨sub_nonneg.mpr (energy (Nat.le_succ _)),
      sub_le_sub (energy hle.2) (energy hle.1)⟩

end MovingCut

/-! ### The interval, from its sine modes -/
open Real Set Filter Topology
namespace MovingCut

/-- Position matrix element between the normalized modes √(2/D) sin(aπx/D). -/
noncomputable def pos (D : ℝ) (a b : ℕ) : ℝ :=
  ∫ x in (0:ℝ)..D, x*(√(2/D)*sin (a*π*x/D))*(√(2/D)*sin (b*π*x/D))

theorem x_cos {D : ℝ} (hD : 0 < D) {k : ℤ} (hk : k ≠ 0) :
    ∫ x in (0:ℝ)..D, x*cos (k*π*x/D) = D^2*((-1)^k-1)/(k^2*π^2) := by
  have k0 : (k:ℝ) ≠ 0 := by exact_mod_cast hk
  have p0 := pi_pos.ne'
  have d0 := hD.ne'
  have der (x : ℝ) : HasDerivAt (fun x => x*(D/(k*π))*sin (k*π*x/D)+(D/(k*π))^2*cos (k*π*x/D))
      (x*cos (k*π*x/D)) x := by
    have t : HasDerivAt (fun x : ℝ => k*π*x/D) (k*π/D) x := by
      have := ((hasDerivAt_id x).const_mul ((k:ℝ)*π)).div_const D
      simpa using this
    refine ((((hasDerivAt_id x).mul_const (D/(k*π))).mul t.sin).add
      (t.cos.const_mul ((D/(k*π))^2))).congr_deriv ?_
    simp only [id]; field_simp; ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun x _ => der x)
    (Continuous.intervalIntegrable (by fun_prop) _ _)]
  have e : (k:ℝ)*π*D/D = k*π := by field_simp
  simp only [e, sin_int_mul_pi, cos_int_mul_pi]
  simp; field_simp

/-- The elements vanish for equal parity, and have an explicit value otherwise. -/
theorem pos_eq {D : ℝ} (hD : 0 < D) {a b : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b) (h : a ≠ b) :
    pos D a b = if Odd (a+b) then -(8*D*a*b)/(π^2*((a:ℝ)^2-b^2)^2) else 0 := by
  have d0 := hD.ne'
  have e : ∀ x, x*(√(2/D)*sin (a*π*x/D))*(√(2/D)*sin (b*π*x/D)) =
      1/D*(x*cos (((a:ℤ)-b:ℤ)*π*x/D))-1/D*(x*cos (((a:ℤ)+b:ℤ)*π*x/D)) := by
    intro x
    have s : √(2/D)*√(2/D) = 2/D := mul_self_sqrt (by positivity)
    have c1 : ((((a:ℤ)-b:ℤ):ℝ))*π*x/D = a*π*x/D-b*π*x/D := by push_cast; ring
    have c2 : ((((a:ℤ)+b:ℤ):ℝ))*π*x/D = a*π*x/D+b*π*x/D := by push_cast; ring
    rw [c1, c2, cos_sub, cos_add]
    linear_combination x*sin (a*π*x/D)*sin (b*π*x/D)*s
  have i1 : (a:ℤ)-b ≠ 0 := by omega
  have i2 : (a:ℤ)+b ≠ 0 := by omega
  simp only [pos, e]
  rw [intervalIntegral.integral_sub (Continuous.intervalIntegrable (by fun_prop) _ _)
    (Continuous.intervalIntegrable (by fun_prop) _ _), intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul, x_cos hD i1, x_cos hD i2]
  have r1 : ((a:ℝ)-b) ≠ 0 := by
    have : (((a:ℤ)-b:ℤ):ℝ) ≠ 0 := by exact_mod_cast i1
    simpa using this
  have r2 : ((a:ℝ)+b) ≠ 0 := by positivity
  have r3 : ((a:ℝ)^2-b^2) ≠ 0 := by
    rw [show (a:ℝ)^2-b^2 = (a-b)*(a+b) by ring]; exact mul_ne_zero r1 r2
  split_ifs with o
  · have o1 : Odd ((a:ℤ)-b) := by rw [Int.odd_sub]; have := o; rw [Nat.odd_add] at this; exact_mod_cast this
    have o2 : Odd ((a:ℤ)+b) := by exact_mod_cast o
    rw [o1.neg_one_zpow, o2.neg_one_zpow]
    push_cast
    rw [show ((a:ℝ)^2-b^2)^2 = (a-b)^2*(a+b)^2 by ring]
    field_simp; ring
  · have o := Nat.not_odd_iff_even.mp o
    have o1 : Even ((a:ℤ)-b) := by rw [Int.even_sub]; have := o; rw [Nat.even_add] at this; exact_mod_cast this
    have o2 : Even ((a:ℤ)+b) := by exact_mod_cast o
    rw [o1.neg_one_zpow, o2.neg_one_zpow]; simp

/-! The vertex rule. All sums run over the odd integers 2k+1. -/

theorem odd_ne (k : ℤ) : (2*(k:ℝ)+1) ≠ 0 := by
  have : (2*k+1) ≠ 0 := by omega
  exact_mod_cast this

theorem odd_sq : HasSum (fun k : ℤ => 1/(2*(k:ℝ)+1)^2) (π^2/4) := by
  have H := hasSum_zeta_two
  have ev : HasSum (fun n : ℕ => 1/((2*n:ℕ):ℝ)^2) (1/4*(π^2/6)) := by
    refine (H.mul_left (1/4)).congr_fun fun n => ?_
    push_cast; rw [mul_pow]; field_simp; norm_num
  have od : Summable fun n : ℕ => 1/((2*n+1:ℕ):ℝ)^2 :=
    (H.summable.comp_injective (i := fun n : ℕ => 2*n+1) (fun a b h => by
      have : 2*a+1 = 2*b+1 := h
      omega)).congr fun n => by rw [Function.comp_apply]
  have tot := (HasSum.even_add_odd (f := fun n : ℕ => 1/(n:ℝ)^2) ev od.hasSum).unique H
  have val : ∑' n : ℕ, 1/((2*n+1:ℕ):ℝ)^2 = π^2/8 := by linarith
  have o := od.hasSum
  rw [val] at o
  have := HasSum.of_nat_of_neg_add_one (f := fun k : ℤ => 1/(2*(k:ℝ)+1)^2)
    (o.congr_fun fun n => by push_cast; ring_nf) (o.congr_fun fun n => by
      push_cast; rw [show 2*(-((n:ℝ)+1))+1 = -(2*n+1) by ring, neg_sq])
  rw [show π^2/8+π^2/8 = π^2/4 by ring] at this
  exact this

theorem step : HasSum (fun k : ℤ => 1/(2*(k:ℝ)+1)-1/(2*((k:ℝ)+1)+1)) 0 := by
  have t0 : Tendsto (fun n : ℕ => 1/(2*(n:ℝ)+1)) atTop (𝓝 0) := by
    have t : Tendsto (fun n : ℕ => 2*(n:ℝ)+1) atTop atTop :=
      tendsto_atTop_add_const_right _ _ (tendsto_natCast_atTop_atTop.const_mul_atTop two_pos)
    exact t.inv_tendsto_atTop.congr fun n => by simp [one_div]
  have p : HasSum (fun n : ℕ => 1/(2*(n:ℝ)+1)-1/(2*((n:ℝ)+1)+1)) 1 := by
    rw [hasSum_iff_tendsto_nat_of_nonneg (fun n => by
      rw [sub_nonneg]; gcongr; linarith)]
    have e : ∀ N : ℕ, ∑ n ∈ Finset.range N, (1/(2*(n:ℝ)+1)-1/(2*((n:ℝ)+1)+1)) = 1-1/(2*(N:ℝ)+1) := by
      intro N
      have := Finset.sum_range_sub' (fun n : ℕ => 1/(2*(n:ℝ)+1)) N
      push_cast at this; rw [this]; norm_num
    simp_rw [e]
    simpa using (tendsto_const_nhds (x := (1:ℝ))).sub t0
  have q : HasSum (fun n : ℕ => 1/(2*(n:ℝ)-1)-1/(2*(n:ℝ)+1)) (-1) := by
    rw [← hasSum_nat_add_iff' 1]
    simp only [Finset.sum_range_one]
    norm_num
    refine p.congr_fun fun n => ?_
    rw [show 2*((n:ℝ)+1)-1 = 2*n+1 by ring]; norm_num
  have := HasSum.of_nat_of_neg_add_one (f := fun k : ℤ => 1/(2*(k:ℝ)+1)-1/(2*((k:ℝ)+1)+1))
    (p.congr_fun fun n => by push_cast; rfl) (q.congr_fun fun n => by
      push_cast
      rw [show 2*(-((n:ℝ)+1))+1 = -(2*n+1) by ring, show 2*(-((n:ℝ)+1)+1)+1 = -(2*n-1) by ring,
        div_neg, div_neg]; ring)
  simpa using this

theorem shift_sum {f : ℤ → ℝ} {S : ℝ} (h : HasSum f S) (a : ℤ) : HasSum (fun k => f (k+a)) S :=
  (Equiv.addRight a).hasSum_iff.mpr h

theorem steps (a : ℕ) : HasSum (fun k : ℤ => 1/(2*(k:ℝ)+1)-1/(2*((k:ℝ)+a)+1)) 0 := by
  induction a with
  | zero => simp
  | succ a ih =>
    have := ih.add (shift_sum step a)
    rw [add_zero] at this
    refine this.congr_fun fun k => ?_
    push_cast; ring_nf

theorem cubes (a : ℕ) : HasSum (fun k : ℤ => 1/(2*(k:ℝ)+1)^3-1/(2*((k:ℝ)+a)+1)^3) 0 := by
  have s : Summable fun k : ℤ => 1/(2*(k:ℝ)+1)^3 := by
    refine Summable.of_norm_bounded odd_sq.summable fun k => ?_
    have : (1:ℝ) ≤ |2*(k:ℝ)+1| := by
      have : 1 ≤ |2*k+1| := Int.one_le_abs (by omega)
      exact_mod_cast this
    rw [Real.norm_eq_abs, abs_div, abs_one, abs_pow, ← sq_abs (2*(k:ℝ)+1)]
    gcongr; norm_num
  have := s.hasSum.sub (shift_sum s.hasSum a)
  rw [sub_self] at this
  refine this.congr_fun fun k => ?_
  push_cast; rfl

/-- Conductance term between modes a and b, with a sign and without the parity condition. -/
noncomputable def term (a b : ℝ) : ℝ := 64*a^2*b^2/(b^2-a^2)^3

theorem split {a m n : ℝ} (ha : a ≠ 0) (hm : m ≠ 0) (hn : n ≠ 0) (h : n = m+2*a) :
    term a (m+a) = 4*(1/m^2+1/n^2+2*a*(1/m^3-1/n^3)-1/a*(1/m-1/n)) := by
  have e : (m+a)^2-a^2 = m*n := by rw [h]; ring
  rw [term, e]
  field_simp
  rw [h]; ring

theorem over_odd {a : ℕ} (ha : 1 ≤ a) : HasSum (fun k : ℤ => term a (2*k+1+a)) (2*π^2) := by
  have a0 : (a:ℝ) ≠ 0 := by positivity
  have h := ((odd_sq.add (shift_sum odd_sq a)).add ((cubes a).mul_left (2*(a:ℝ)))).sub
    ((steps a).mul_left (1/(a:ℝ)))
  have := h.mul_left 4
  rw [show 4*(π^2/4+π^2/4+2*(a:ℝ)*0-1/(a:ℝ)*0) = 2*π^2 by ring] at this
  refine this.congr_fun fun k => ?_
  have m0 := odd_ne k
  have n0 := odd_ne (k+a)
  push_cast at n0 ⊢
  exact split a0 m0 n0 (by ring)

/-- The rule over all integers of the opposite parity. -/
theorem over_int {a : ℕ} (ha : 1 ≤ a) :
    HasSum (fun b : ℤ => if Odd ((a:ℤ)+b) then term a b else 0) (2*π^2) := by
  have inj : Function.Injective fun k : ℤ => 2*k+1+(a:ℤ) := fun x y h => by
    simp only at h; omega
  refine (inj.hasSum_iff fun b hb => if_neg fun o => hb ?_).mp
    ((over_odd ha).congr_fun fun k => ?_)
  · obtain ⟨k, hk⟩ := o
    exact ⟨k-a, by simp only; omega⟩
  · have : Odd ((a:ℤ)+(2*k+1+a)) := ⟨a+k, by ring⟩
    simp only [Function.comp_apply, if_pos this]; push_cast; rfl

/-- The vertex rule over the levels, counted from zero. -/
theorem over_nat (i : ℕ) :
    HasSum (fun j : ℕ => if Odd (i+j) then term (i+1) (j+1)/π^2 else 0) 1 := by
  have h := (over_int (a := i+1) (by omega)).nat_add_neg
  have z : (if Odd (((i+1:ℕ):ℤ)+0) then term ((i+1:ℕ):ℝ) ((0:ℤ):ℝ) else 0) = 0 := by simp [term]
  rw [z, add_zero] at h
  have h := h.div_const (2*π^2)
  rw [div_self (by positivity), ← hasSum_nat_add_iff' 1] at h
  simp only [Finset.sum_range_one] at h
  have z' : ((if Odd (((i+1:ℕ):ℤ)+((0:ℕ):ℤ)) then term ((i+1:ℕ):ℝ) (((0:ℕ):ℤ):ℝ) else 0)+
    (if Odd (((i+1:ℕ):ℤ)+-((0:ℕ):ℤ)) then term ((i+1:ℕ):ℝ) ((-((0:ℕ):ℤ):ℤ):ℝ) else 0))/(2*π^2) = 0 := by
    simp [term]
  rw [z', sub_zero] at h
  refine h.congr_fun fun j => ?_
  have p1 : Odd (((i+1:ℕ):ℤ)+((j+1:ℕ):ℤ)) ↔ Odd (i+j) := by
    rw [← Nat.cast_add, Int.odd_coe_nat, show i+1+(j+1) = i+j+2 by ring, Nat.odd_add]; simp
  have p2 : Odd (((i+1:ℕ):ℤ)+-((j+1:ℕ):ℤ)) ↔ Odd (i+j) := by
    rw [← p1]; simp only [Int.odd_iff]; omega
  simp only [p1, p2]
  split_ifs
  · simp only [term]; push_cast; rw [neg_sq]; field_simp; ring
  · simp

/-! The interval as a graph. Edge (i,k) joins level i to level i+2k+1. -/

/-- Dirichlet levels of an interval of length D, counted from zero. -/
noncomputable def level (D : ℝ) (i : ℕ) : ℝ := π^2*((i:ℝ)+1)^2/D^2
def low (e : ℕ × ℕ) : ℕ := e.1
def high (e : ℕ × ℕ) : ℕ := e.1+2*e.2+1
/-- Conductance (E_j-E_i)|X_ij|², from the actual position integrals. -/
noncomputable def weight (D : ℝ) (e : ℕ × ℕ) : ℝ :=
  (level D (high e)-level D (low e))*(pos D (low e+1) (high e+1))^2

theorem weight_eq {D : ℝ} (hD : 0 < D) (e : ℕ × ℕ) :
    weight D e = term (low e+1) (high e+1)/π^2 := by
  have o : Odd (low e+1+(high e+1)) := ⟨e.1+e.2+1, by simp only [low, high]; ring⟩
  have ne : low e+1 ≠ high e+1 := by simp only [low, high]; omega
  have lt : ((low e:ℕ):ℝ)+1 < (high e:ℕ)+1 := by
    have : low e < high e := by simp only [low, high]; omega
    have : ((low e:ℕ):ℝ) < (high e:ℕ) := by exact_mod_cast this
    linarith
  have l0 : (0:ℝ) < ((low e:ℕ):ℝ)+1 := by positivity
  rw [weight, pos_eq hD (by omega) (by omega) ne, if_pos o, level, level, term]
  push_cast
  generalize ((low e:ℕ):ℝ)+1 = a at *
  generalize ((high e:ℕ):ℝ)+1 = b at *
  have s : b^2-a^2 ≠ 0 := by nlinarith
  have s' : a^2-b^2 ≠ 0 := by nlinarith
  have d0 := hD.ne'
  rw [show (-(8*D*a*b)/(π^2*(a^2-b^2)^2))^2 = 64*D^2*a^2*b^2/(π^4*(b^2-a^2)^4) by
    rw [show (b^2-a^2)^4 = ((a^2-b^2)^2)^2 by ring]; field_simp; ring]
  field_simp

theorem weight_nonneg {D : ℝ} (e : ℕ × ℕ) : 0 ≤ weight D e := by
  refine mul_nonneg (sub_nonneg.mpr ?_) (sq_nonneg _)
  unfold level low high
  gcongr; linarith [(Nat.cast_nonneg e.2 : (0:ℝ) ≤ (e.2:ℝ))]

theorem vertex {D : ℝ} (hD : 0 < D) (i : ℕ) : HasSum (flux low high (weight D) i) 1 := by
  let φ : {j : ℕ // Odd (i+j)} → ℕ × ℕ := fun j =>
    if i < j then (i,(j.1-i-1)/2) else (j.1,(i-j.1-1)/2)
  have inj : Function.Injective φ := by
    rintro ⟨x, ⟨p, hp⟩⟩ ⟨y, ⟨q, hq⟩⟩ h
    simp only [φ] at h
    apply Subtype.ext
    simp only
    split_ifs at h <;> simp only [Prod.mk.injEq] at h <;> omega
  refine (inj.hasSum_iff fun e he => ?_).mp ?_
  · obtain ⟨u, v⟩ := e
    have h1 : low (u,v) ≠ i := fun h => by
      have h : u = i := h
      refine he ⟨⟨u+2*v+1, ⟨u+v, by omega⟩⟩, ?_⟩
      simp only [φ]
      rw [if_pos (by omega)]
      ext <;> simp only <;> omega
    have h2 : high (u,v) ≠ i := fun h => by
      have h : u+2*v+1 = i := h
      refine he ⟨⟨u, ⟨u+v, by omega⟩⟩, ?_⟩
      simp only [φ]
      rw [if_neg (by omega)]
      ext <;> simp only <;> omega
    simp [flux, h1, h2]
  · have h := over_nat i
    have ind : (fun j : ℕ => if Odd (i+j) then term (i+1) (j+1)/π^2 else 0) =
        Set.indicator {j | Odd (i+j)} (fun j : ℕ => term (i+1) (j+1)/π^2) := by
      ext j; simp [Set.indicator]
    rw [ind, ← hasSum_subtype_iff_indicator] at h
    refine h.congr_fun fun j => ?_
    obtain ⟨j, ⟨q, hq⟩⟩ := j
    simp only [Function.comp_apply, φ]
    split_ifs with c
    · have a1 : low (i,(j-i-1)/2) = i := rfl
      have a2 : high (i,(j-i-1)/2) = j := by simp only [high]; omega
      rw [flux, a1, a2, if_pos rfl, if_neg (by omega), sub_zero, weight_eq hD, a1, a2]
    · have a1 : low (j,(i-j-1)/2) = j := rfl
      have a2 : high (j,(i-j-1)/2) = i := by simp only [high]; omega
      rw [flux, a1, a2, if_neg (by omega), if_pos rfl, zero_sub, weight_eq hD, a1, a2, term, term,
        show ((i:ℝ)+1)^2-((j:ℝ)+1)^2 = -(((j:ℝ)+1)^2-((i:ℝ)+1)^2) by ring, Odd.neg_pow (by decide)]
      rw [div_neg, neg_div, neg_neg]; ring

/-- For the interval, the frequency response at every temperature is at least
its ground value for the first gap 3π²/D². No spectral hypothesis is left. The populations
may be any decreasing probabilities, in particular the Gibbs ones. -/
theorem interval {D ν : ℝ} (hD : 0 < D) (hn : 0 < ν) {ρ : ℕ → ℝ} (dec : Antitone ρ)
    (prob : HasSum ρ 1) :
    HasSum (fun e => weight D e*(ρ (low e)-ρ (high e))) 1 ∧
    f ν (3*π^2/D^2) ≤ ∑' e, weight D e*(ρ (low e)-ρ (high e))*
      f ν (level D (high e)-level D (low e)) := by
  have mono : Monotone (level D) := fun i j h => by unfold level; gcongr
  have G := graph low high (weight D) hn mono dec prob
    (fun e => by simp only [low, high]; omega) weight_nonneg (vertex hD)
  refine ⟨G.1, le_trans ?_ G.2⟩
  have d := drops dec prob
  have w0 (m : ℕ) : 0 ≤ ((m:ℝ)+1)*(ρ m-ρ (m+1)) :=
    mul_nonneg (by positivity) (sub_nonneg.mpr (dec (Nat.le_succ _)))
  have L := d.mul_right (f ν (3*π^2/D^2))
  rw [one_mul] at L
  have up (m : ℕ) : f ν (3*π^2/D^2) ≤ f ν (level D (m+1)-level D m) := by
    refine increasing hn (by positivity) ?_
    unfold level
    rw [← sub_div]
    gcongr; push_cast
    nlinarith [sq_nonneg π, mul_nonneg (sq_nonneg π) (Nat.cast_nonneg m : (0:ℝ) ≤ m)]
  have b1 (x : ℝ) : 0 ≤ f ν x ∧ f ν x ≤ 1 := by
    unfold f
    exact ⟨by positivity, (div_le_one (by positivity)).mpr (by nlinarith)⟩
  have S : Summable fun m : ℕ => ((m:ℝ)+1)*(ρ m-ρ (m+1))*f ν (level D (m+1)-level D m) :=
    Summable.of_nonneg_of_le (fun m => mul_nonneg (w0 m) (b1 _).1)
      (fun m => mul_le_of_le_one_right (w0 m) (b1 _).2) d.summable
  exact hasSum_le (fun m => mul_le_mul_of_nonneg_left (up m) (w0 m)) L S.hasSum

theorem summable_level {D t : ℝ} (hD : 0 < D) (ht : 0 < t) :
    Summable fun m => exp (-t*level D m) := by
  have p0 := pi_pos
  have g := (summable_geometric_of_lt_one (exp_pos (-(t*π^2/D^2))).le
    (exp_lt_one_iff.mpr (by rw [neg_lt_zero]; positivity)))
  refine Summable.of_nonneg_of_le (fun _ => (exp_pos _).le) (fun m => ?_) g
  rw [← Real.exp_nat_mul]
  apply exp_le_exp.mpr
  unfold level
  rw [show -t*(π^2*((m:ℝ)+1)^2/D^2) = -(t*π^2/D^2)*((m:ℝ)+1)^2 by ring,
    show (m:ℝ)*-(t*π^2/D^2) = -(t*π^2/D^2)*m by ring]
  refine mul_le_mul_of_nonpos_left ?_ (by rw [neg_nonpos]; positivity)
  nlinarith [(Nat.cast_nonneg m : (0:ℝ) ≤ m)]

/-- Gibbs populations of the interval are decreasing probabilities. -/
theorem gibbs {D t ν : ℝ} (hD : 0 < D) (ht : 0 < t) (hn : 0 < ν) :
    f ν (3*π^2/D^2) ≤ ∑' e, weight D e*
      ((exp (-t*level D (low e))-exp (-t*level D (high e)))/∑' m, exp (-t*level D m))*
      f ν (level D (high e)-level D (low e)) := by
  have p0 := pi_pos
  have S := summable_level hD ht
  have Z : 0 < ∑' m, exp (-t*level D m) := S.tsum_pos (fun _ => (exp_pos _).le) 0 (exp_pos _)
  have mono : Monotone (level D) := fun i j h => by unfold level; gcongr
  have H := (interval (ρ := fun m => exp (-t*level D m)/∑' m, exp (-t*level D m)) hD hn
    (fun i j h => by
      simp only
      gcongr ?_/_
      exact exp_le_exp.mpr (by nlinarith [mono h])) (by
      have := S.hasSum.div_const (∑' m, exp (-t*level D m))
      rwa [div_self Z.ne'] at this)).2
  simpa only [← sub_div] using H

/-! Two steps used at both ends of the temperature range. -/

/-- If the averaged response passes the comparison at one frequency, it passes it at
every higher one. So the lowest harmonic is the hardest. -/
theorem hardest {ι : Type*} {w Δ : ι → ℝ} (hw : ∀ e, 0 ≤ w e) (prob : HasSum w 1)
    {g ν μ : ℝ} (hn : 0 < ν) (le : ν ≤ μ)
    (h : f ν g ≤ ∑' e, w e*f ν (Δ e)) : f μ g ≤ ∑' e, w e*f μ (Δ e) := by
  have hm := hn.trans_le le
  have b1 {x : ℝ} (hx : 0 < x) (v : ℝ) : 0 ≤ f x v ∧ f x v ≤ 1 := by
    unfold f
    exact ⟨by positivity, (div_le_one (by positivity)).mpr (by nlinarith)⟩
  have S {x : ℝ} (hx : 0 < x) : Summable fun e => w e*f x (Δ e) :=
    Summable.of_nonneg_of_le (fun e => mul_nonneg (hw e) (b1 hx _).1)
      (fun e => mul_le_of_le_one_right (hw e) (b1 hx _).2) prob.summable
  set κ := μ^2*(g^2+ν^2)^2/(ν^2*(g^2+μ^2)^2) with hκ
  have k0 : 0 ≤ κ := by positivity
  have point (v : ℝ) : κ*(f ν v-f ν g) ≤ f μ v-f μ g := by
    have sq : ν^2 ≤ μ^2 := pow_le_pow_left₀ hn.le le 2
    have e : f μ v-f μ g-κ*(f ν v-f ν g) =
        μ^2*(v^2-g^2)^2*(μ^2-ν^2)/((v^2+μ^2)*(g^2+μ^2)^2*(v^2+ν^2)) := by
      rw [hκ]; unfold f; field_simp; ring
    have : 0 ≤ μ^2*(v^2-g^2)^2*(μ^2-ν^2)/((v^2+μ^2)*(g^2+μ^2)^2*(v^2+ν^2)) :=
      div_nonneg (mul_nonneg (by positivity) (sub_nonneg.mpr sq)) (by positivity)
    linarith
  have H := hasSum_le (fun e => by
      have := mul_le_mul_of_nonneg_left (point (Δ e)) (hw e)
      show κ*(w e*f ν (Δ e)-w e*f ν g) ≤ w e*f μ (Δ e)-w e*f μ g
      linarith)
    (((S hn).hasSum.sub (prob.mul_right (f ν g))).mul_left κ)
    ((S hm).hasSum.sub (prob.mul_right (f μ g)))
  have := mul_nonneg k0 (sub_nonneg.mpr h)
  linarith

/-- The tangent at a ≥ 1 lies below 1/(1+y²) for all y ≥ 0. -/
theorem tangent {a y : ℝ} (ha : 1 ≤ a) (hy : 0 ≤ y) :
    1/(1+a^2)-2*a/(1+a^2)^2*(y-a) ≤ 1/(1+y^2) := by
  have e : 1/(1+y^2)-(1/(1+a^2)-2*a/(1+a^2)^2*(y-a)) =
      (y-a)^2*(2*a*y+a^2-1)/((1+y^2)*(1+a^2)^2) := by field_simp; ring
  have : 0 ≤ (y-a)^2*(2*a*y+a^2-1)/((1+y^2)*(1+a^2)^2) := by
    have : 0 ≤ 2*a*y+a^2-1 := by nlinarith [mul_nonneg (by linarith : 0 ≤ a) hy]
    positivity
  linarith

/-- The mean transition bound follows from first moments in the same way. If the
average of 1/Δ is at most 1/g and ν ≥ g, the comparison holds. -/
theorem hot {ι : Type*} {w Δ : ι → ℝ} (hw : ∀ e, 0 ≤ w e) (hΔ : ∀ e, 0 < Δ e)
    (prob : HasSum w 1) {m g ν : ℝ} (hg : 0 < g) (hn : g ≤ ν)
    (mean : HasSum (fun e => w e*(1/Δ e)) m) (hm : m ≤ 1/g) :
    f ν g ≤ ∑' e, w e*f ν (Δ e) := by
  have n0 := hg.trans_le hn
  have ha : 1 ≤ ν/g := (one_le_div hg).mpr hn
  have flip {v : ℝ} (hv : 0 < v) : f ν v = 1/(1+(ν/v)^2) := by unfold f; field_simp
  have b1 (v : ℝ) : 0 ≤ f ν v ∧ f ν v ≤ 1 := by
    unfold f
    exact ⟨by positivity, (div_le_one (by positivity)).mpr (by nlinarith)⟩
  have S : Summable fun e => w e*f ν (Δ e) :=
    Summable.of_nonneg_of_le (fun e => mul_nonneg (hw e) (b1 _).1)
      (fun e => mul_le_of_le_one_right (hw e) (b1 _).2) prob.summable
  set c := 2*(ν/g)/(1+(ν/g)^2)^2 with hc
  have c0 : 0 ≤ c := by positivity
  have H := hasSum_le (fun e => by
      have := mul_le_mul_of_nonneg_left (tangent ha (div_pos n0 (hΔ e)).le) (hw e)
      rw [← flip (hΔ e), ← flip hg, ← hc] at this
      show w e*(f ν g+c*(ν/g))-(c*ν)*(w e*(1/Δ e)) ≤ w e*f ν (Δ e)
      refine le_trans (le_of_eq ?_) this
      ring)
    ((prob.mul_right (f ν g+c*(ν/g))).sub (mean.mul_left (c*ν))) S.hasSum
  have : c*ν*m ≤ c*ν*(1/g) := mul_le_mul_of_nonneg_left hm (by positivity)
  have e : c*ν*(1/g) = c*(ν/g) := by ring
  linarith

/-- The one-variable inequality behind the variance bound W²/12. -/
theorem sinh_cube {z : ℝ} (hz : 0 ≤ z) : z^3*cosh z ≤ sinh z^3 := by
  have grow (F F' : ℝ → ℝ) (h : ∀ x, HasDerivAt F (F' x) x) (n : ∀ x, 0 ≤ x → 0 ≤ F' x)
      (z0 : F 0 = 0) : ∀ x, 0 ≤ x → 0 ≤ F x := by
    intro x hx
    have m : MonotoneOn F (Ici 0) := monotoneOn_of_deriv_nonneg (convex_Ici 0)
      (fun y _ => (h y).continuousAt.continuousWithinAt)
      (fun y _ => (h y).differentiableAt.differentiableWithinAt)
      (fun y hy => by rw [(h y).deriv]; exact n y (interior_subset hy))
    have := m self_mem_Ici hx hx
    rwa [z0] at this
  have s0 (x : ℝ) (hx : 0 ≤ x) : 0 ≤ sinh x := Real.sinh_nonneg_iff.mpr hx
  have A := grow (fun x => x*cosh x-sinh x) (fun x => x*sinh x)
    (fun x => (((hasDerivAt_id x).mul (Real.hasDerivAt_cosh x)).sub (Real.hasDerivAt_sinh x)).congr_deriv
      (by simp only [id]; ring)) (fun x hx => mul_nonneg hx (s0 x hx)) (by simp)
  have B := grow (fun x => x*(3+2*sinh x^2)-3*sinh x*cosh x) (fun x => 4*sinh x*(x*cosh x-sinh x))
    (fun x => (((hasDerivAt_id x).mul ((((Real.hasDerivAt_sinh x).pow 2).const_mul 2).const_add 3)).sub
      (((Real.hasDerivAt_sinh x).const_mul 3).mul (Real.hasDerivAt_cosh x))).congr_deriv
      (by simp only [id, Pi.pow_apply]; push_cast; linear_combination (-3)*cosh_sq x))
    (fun x hx => mul_nonneg (mul_nonneg (by norm_num) (s0 x hx)) (A x hx)) (by simp)
  rcases hz.eq_or_lt with rfl | hz
  · simp
  /- sinh³/(x³ cosh) increases from its limit 1 at zero. -/
  have q (x : ℝ) (hx : 0 < x) : HasDerivAt (fun x => sinh x^3/(x^3*cosh x))
      (sinh x^2*(x*(3+2*sinh x^2)-3*sinh x*cosh x)/(x^4*cosh x^2)) x := by
    have cp := cosh_pos x
    refine (((Real.hasDerivAt_sinh x).pow 3).div (((hasDerivAt_id x).pow 3).mul
      (Real.hasDerivAt_cosh x)) (by simp only [id, Pi.pow_apply, Pi.mul_apply]; positivity)).congr_deriv ?_
    simp only [id, Pi.pow_apply, Pi.mul_apply]
    rw [div_eq_div_iff (by positivity) (by positivity)]
    push_cast
    have := cosh_sq x
    generalize cosh x = C at *
    generalize sinh x = S at *
    linear_combination (exp := 1) (3*S^2*x^7*C^2)*this
  have m : MonotoneOn (fun x => sinh x^3/(x^3*cosh x)) (Ioi 0) :=
    monotoneOn_of_deriv_nonneg (convex_Ioi 0)
      (fun y hy => (q y hy).continuousAt.continuousWithinAt)
      (fun y hy => (q y (interior_subset hy)).differentiableAt.differentiableWithinAt)
      (fun y hy => by
        have hy : 0 < y := interior_subset hy
        rw [(q y hy).deriv]
        exact div_nonneg (mul_nonneg (sq_nonneg _) (B y hy.le)) (by positivity))
  have low (e : ℝ) (he : 0 < e) : 1/cosh e ≤ sinh e^3/(e^3*cosh e) := by
    have cp := cosh_pos e
    rw [div_le_div_iff₀ cp (by positivity)]
    have := pow_le_pow_left₀ he.le (self_le_sinh_iff.mpr he.le) 3
    nlinarith
  have lim : Tendsto (fun e => 1/cosh e) (𝓝[>] 0) (𝓝 1) := by
    have c : ContinuousAt (fun e : ℝ => 1/cosh e) 0 :=
      continuousAt_const.div continuous_cosh.continuousAt (cosh_pos 0).ne'
    have := c.tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    simpa using this
  have fin : 1 ≤ sinh z^3/(z^3*cosh z) := by
    refine le_of_tendsto lim ?_
    filter_upwards [Ioo_mem_nhdsGT hz] with e he
    exact (low e he.1).trans (m he.1 hz he.2.le)
  rwa [one_le_div (by have := cosh_pos z; positivity)] at fin


private theorem one_exception {ι : Type*} [DecidableEq ι] (p v : ι → ℝ)
    (ps : HasSum p 1) (hp : ∀ e, 0 ≤ p e)
    (hv : ∀ e, 0 ≤ v e ∧ v e ≤ 1) (e₀ : ι) (b : ℝ)
    (hg : ∀ e, e ≠ e₀ → b ≤ v e) :
    b - p e₀*(b-v e₀) ≤ ∑' e, p e*v e := by
  have hs : Summable (fun e => p e*v e) :=
    Summable.of_nonneg_of_le (fun e => mul_nonneg (hp e) (hv e).1)
      (fun e => mul_le_of_le_one_right (hp e) (hv e).2) ps.summable
  let w := fun e => p e*v e-p e*b
  have sw : Summable w := hs.sub (ps.summable.mul_right b)
  have le : ∑ e ∈ ({e₀} : Finset ι), w e ≤ ∑' e, w e := by
    apply sw.sum_le_tsum
    intro e he
    exact sub_nonneg.mpr (mul_le_mul_of_nonneg_left (hg e (by simpa using he)) (hp e))
  unfold w at le
  rw [Summable.tsum_sub hs (ps.summable.mul_right b), tsum_mul_right, ps.tsum_eq,
      Finset.sum_singleton, one_mul] at le
  linarith

/-- Only the (1,2) transition has gap below five in units of π²/D². -/
theorem two_gap {D ν : ℝ} (hD : 0 < D) (hn : 0 < ν) {ρ : ℕ → ℝ}
    (dec : Antitone ρ) (prob : HasSum ρ 1) :
    f ν (5*π^2/D^2) - 256/(27*π^2)*(ρ 0-ρ 1)*(f ν (5*π^2/D^2)-f ν (3*π^2/D^2)) ≤
      ∑' e, weight D e*(ρ (low e)-ρ (high e))*f ν (level D (high e)-level D (low e)) := by
  let p := fun e => weight D e*(ρ (low e)-ρ (high e))
  let gap := fun e => level D (high e)-level D (low e)
  let b := f ν (5*π^2/D^2)
  let e₀ : ℕ × ℕ := (0,0)
  have ps : HasSum p 1 := (interval hD hn dec prob).1
  have hp (e) : 0 ≤ p e := mul_nonneg (weight_nonneg e) (sub_nonneg.mpr
    (dec (by simp only [low, high]; omega)))
  have h₀ : p e₀ = 256/(27*π^2)*(ρ 0-ρ 1) := by
    unfold p
    rw [weight_eq hD]
    norm_num [low, high, e₀, term]
    left
    ring
  have hg (e : ℕ × ℕ) (he : e ≠ e₀) : 5*π^2/D^2 ≤ gap e := by
    have h : 5 ≤ (high e+1)^2 - (low e+1)^2 := by
      rcases e with ⟨i,j⟩
      simp only [e₀, ne_eq, Prod.mk.injEq] at he
      simp only [high, low]
      have h : 1 ≤ i+j := by omega
      have : 5+(i+1)^2 ≤ (i+2*j+1+1)^2 := by nlinarith
      omega
    have hh : (5:ℝ)+((low e:ℝ)+1)^2 ≤ ((high e:ℝ)+1)^2 := by
      exact_mod_cast (show 5+(low e+1)^2 ≤ (high e+1)^2 by omega)
    unfold gap level
    rw [← sub_div, ← mul_sub, mul_comm 5]
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (by linarith)
      (sq_nonneg π)) (sq_nonneg D)
  have hf (e) : 0 ≤ f ν (gap e) ∧ f ν (gap e) ≤ 1 := by
    unfold f
    exact ⟨by positivity, (div_le_one (by positivity)).mpr (by nlinarith)⟩
  have hb (e) (he : e ≠ e₀) : b ≤ f ν (gap e) :=
    increasing hn (by positivity) (hg e he)
  have bound := one_exception p (fun e => f ν (gap e)) ps hp hf e₀ b hb
  have g : gap e₀ = 3*π^2/D^2 := by norm_num [gap, low, high, e₀, level]; ring
  rw [h₀, g] at bound
  exact bound

/-! Rectangular boxes. An edge of the k-th coordinate changes only the k-th index. -/

/-- The other indices enter through a probability weight, which sums out. -/
theorem spectator {κ ι : Type*} {σ : κ → ℝ} {F : ι → ℝ} {R : ℝ} (hσ : ∀ a, 0 ≤ σ a)
    (prob : HasSum σ 1) (hF : ∀ e, 0 ≤ F e) (h : HasSum F R) :
    HasSum (fun q : κ × ι => σ q.1*F q.2) R := by
  have := prob.mul h (prob.summable.mul_of_nonneg h.summable hσ hF)
  rwa [one_mul] at this

/-- The edge sum of an interval of length D at time t. -/
noncomputable def response (D t ν : ℝ) : ℝ := ∑' e, weight D e*
  ((exp (-t*level D (low e))-exp (-t*level D (high e)))/∑' m, exp (-t*level D m))*
  f ν (level D (high e)-level D (low e))

/-- Two-gap bound for the Gibbs populations, uniform in the temperature. -/
theorem response_two {D t ν : ℝ} (hD : 0 < D) (ht : 0 < t) (hn : 0 < ν) :
    256/(27*π^2)*f ν (3*π^2/D^2)+(1-256/(27*π^2))*f ν (5*π^2/D^2) ≤ response D t ν := by
  have S := summable_level hD ht
  have Z : 0 < ∑' m, exp (-t*level D m) := S.tsum_pos (fun _ => (exp_pos _).le) 0 (exp_pos _)
  have mono : Monotone (level D) := fun i j h => by unfold level; gcongr
  have P := S.hasSum.div_const (∑' m, exp (-t*level D m))
  rw [div_self Z.ne'] at P
  have H := two_gap hD hn (ρ := fun m => exp (-t*level D m)/∑' m, exp (-t*level D m))
    (fun i j h => by
      simp only
      gcongr ?_/_
      exact exp_le_exp.mpr (by nlinarith [mono h])) P
  have r0 := le_hasSum P 0 fun j _ => by positivity
  have r1 : 0 ≤ exp (-t*level D 1)/∑' m, exp (-t*level D m) := by positivity
  have inc : f ν (3*π^2/D^2) ≤ f ν (5*π^2/D^2) := increasing hn (by positivity) (by gcongr; norm_num)
  have c0 : 0 ≤ 256/(27*π^2) := by positivity
  simp only [← sub_div] at H
  have k := mul_le_mul_of_nonneg_left (show
    (exp (-t*level D 0)-exp (-t*level D 1))/(∑' m, exp (-t*level D m)) ≤ 1 by
      rw [sub_div]; linarith) c0
  have := mul_le_mul_of_nonneg_right k (sub_nonneg.mpr inc)
  unfold response
  linarith

/-- On a box the longest side M bounds the response in every unit direction u. -/
theorem box {d : ℕ} {L u : Fin d → ℝ} {M t ν : ℝ} (hL : ∀ k, 0 < L k) (le : ∀ k, L k ≤ M)
    (unit : ∑ k, u k^2 = 1) (ht : 0 < t) (hn : 0 < ν) :
    256/(27*π^2)*f ν (3*π^2/M^2)+(1-256/(27*π^2))*f ν (5*π^2/M^2) ≤
      ∑ k, u k^2*response (L k) t ν := by
  have c1 : 0 ≤ 1-256/(27*π^2) := by
    rw [sub_nonneg, div_le_one (by positivity)]
    nlinarith [pi_gt_d2, sq_nonneg (π-3.14)]
  have m (k : Fin d) {j : ℝ} (hj : 0 ≤ j) : f ν (j*π^2/M^2) ≤ f ν (j*π^2/L k^2) := by
    refine increasing hn (by positivity) ?_
    have := hL k; have := le k
    gcongr
  have h (k : Fin d) := (add_le_add
    (mul_le_mul_of_nonneg_left (m k (j := 3) (by norm_num)) (by positivity : 0 ≤ 256/(27*π^2)))
    (mul_le_mul_of_nonneg_left (m k (j := 5) (by norm_num)) c1)).trans (response_two (hL k) ht hn)
  calc _ = ∑ k, u k^2*(256/(27*π^2)*f ν (3*π^2/M^2)+(1-256/(27*π^2))*f ν (5*π^2/M^2)) := by
        rw [← Finset.sum_mul, unit, one_mul]
    _ ≤ _ := Finset.sum_le_sum fun k _ => mul_le_mul_of_nonneg_left (h k) (sq_nonneg _)

end MovingCut
#print axioms MovingCut.box
#print axioms MovingCut.response_two
#print axioms MovingCut.spectator
#print axioms MovingCut.two_gap
#print axioms MovingCut.gibbs
#print axioms MovingCut.interval
#print axioms MovingCut.pos_eq
#print axioms MovingCut.hardest
#print axioms MovingCut.hot
#print axioms MovingCut.sinh_cube
#print axioms MovingCut.graph
#print axioms MovingCut.cut
