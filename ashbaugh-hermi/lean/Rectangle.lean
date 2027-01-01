import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic

/-!
Research notes for Lotfi Hermi. Theorem 1.1 of tex/polya-boxes.tex.

Scale the rectangle to sides 1 and 1/t with t ≥ 1. Its eigenvalues are π²(i²+t²j²) with i, j ≥ 1.
If at least k pairs satisfy i²+t²j² ≤ r², then r² ≥ 4kt/π + c_k(1+t²). This is
λ_k ≥ 4πk/V + c_k λ₁. `sharp` shows that equality occurs for every k. Nothing is assumed.
-/
open Real Finset intervalIntegral
namespace Rectangle

noncomputable def c (k : ℝ) : ℝ := (k^2+1-√((k^2-1)^2+16*k^2/π^2))/2

theorem c_root (k : ℝ) : (k^2-c k)*(1-c k) = 4*k^2/π^2 := by
  have h := sq_sqrt (show 0 ≤ (k^2-1)^2+16*k^2/π^2 by positivity)
  unfold c
  set X := √((k^2-1)^2+16*k^2/π^2)
  linear_combination h/4

theorem inv_pi : 0.3183 < 1/π ∧ 1/π < 0.31831 := by
  constructor
  · rw [lt_div_iff₀ pi_pos]; linarith [pi_lt_d6]
  · rw [div_lt_iff₀ pi_pos]; linarith [pi_gt_d6]

theorem c_bounds {k : ℝ} (hk : 1 ≤ k) : 0 < c k ∧ c k < 1-4/π^2 := by
  have k2 : 1 ≤ k^2 := by nlinarith
  have p2 : 9 < π^2 := by nlinarith [pi_gt_three]
  have h0 : c k < 1 := by
    have : k^2-1 < √((k^2-1)^2+16*k^2/π^2) := by
      apply lt_sqrt_of_sq_lt
      have : 0 < 16*k^2/π^2 := by positivity
      linarith
    unfold c; linarith
  have h1 : 0 < c k := by
    have : √((k^2-1)^2+16*k^2/π^2) < k^2+1 := by
      rw [sqrt_lt' (by positivity)]
      have : 16*k^2/π^2 < 4*k^2 := by rw [div_lt_iff₀ (by positivity)]; nlinarith
      nlinarith
    unfold c; linarith
  refine ⟨h1, ?_⟩
  have r := c_root k
  have e : 4*k^2/π^2 = 4/π^2*k^2 := by ring
  rw [e] at r
  have q : 0 < 4/π^2 := by positivity
  by_contra! b
  have : (k^2-c k)*(1-c k) ≤ (k^2-c k)*(4/π^2) :=
    mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  nlinarith

/-- One occupied row. -/
theorem one_row {k t r : ℝ} (hk : 1 ≤ k) (h : k^2+t^2 ≤ r^2) :
    4*k*t/π+c k*(1+t^2) ≤ r^2 := by
  have hc := (c_bounds hk).2
  have : 0 < 4/π^2 := by positivity
  have h1 : 0 < 1-c k := by linarith
  have r := c_root k
  have e : k^2+t^2-4*k*t/π-c k*(1+t^2) = (1-c k)*(t-2*k/(π*(1-c k)))^2 := by
    have : (1-c k)*(t-2*k/(π*(1-c k)))^2 = (1-c k)*t^2-4*k*t/π+(4*k^2/π^2)/(1-c k) := by
      field_simp; ring
    rw [this, ← r]; field_simp; ring
  have := mul_nonneg h1.le (sq_nonneg (t-2*k/(π*(1-c k))))
  linarith

noncomputable def f (y s : ℝ) : ℝ := √(1-s^2/y^2)

theorem f_cont (y : ℝ) : Continuous (f y) := by unfold f; fun_prop

theorem f_chord {y p q a b : ℝ} (hy : 0 < y) (hp : 0 ≤ p) (hpy : p ≤ y) (hq : 0 ≤ q) (hqy : q ≤ y)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b = 1) : a*f y p+b*f y q ≤ f y (a*p+b*q) := by
  have hp' : 0 ≤ 1-p^2/y^2 := by rw [sub_nonneg, div_le_one (by positivity)]; nlinarith
  have hq' : 0 ≤ 1-q^2/y^2 := by rw [sub_nonneg, div_le_one (by positivity)]; nlinarith
  unfold f
  have sp := sq_sqrt hp'
  have sq := sq_sqrt hq'
  apply le_sqrt_of_sq_le
  set P := √(1-p^2/y^2)
  set Q := √(1-q^2/y^2)
  have b' : b = 1-a := by linarith
  have h1 : (a*P+b*Q)^2 ≤ a*P^2+b*Q^2 := by
    have : a*P^2+b*Q^2-(a*P+b*Q)^2 = a*b*(P-Q)^2 := by rw [b']; ring
    have : 0 ≤ a*b*(P-Q)^2 := by positivity
    linarith
  have h2 : (a*p+b*q)^2/y^2 ≤ a*(p^2/y^2)+b*(q^2/y^2) := by
    rw [show a*(p^2/y^2)+b*(q^2/y^2) = (a*p^2+b*q^2)/y^2 by ring]
    gcongr
    have : a*p^2+b*q^2-(a*p+b*q)^2 = a*b*(p-q)^2 := by rw [b']; ring
    have : 0 ≤ a*b*(p-q)^2 := by positivity
    linarith
  rw [sp, sq] at h1
  nlinarith

/-- A concave function lies above its chord, so the integral beats the trapezium. -/
theorem trapezium {y p q : ℝ} (hy : 0 < y) (hp : 0 ≤ p) (hpq : p ≤ q) (hqy : q ≤ y) :
    (q-p)*(f y p+f y q)/2 ≤ ∫ s in p..q, f y s := by
  rcases hpq.eq_or_lt with h | h
  · simp [h]
  have d : 0 < q-p := by linarith
  have i1 : (∫ s in p..q, (f y p+(f y q-f y p)/(q-p)*(s-p))) = (q-p)*(f y p+f y q)/2 := by
    rw [integral_add (by simp) (Continuous.intervalIntegrable (by fun_prop) _ _),
      integral_const_mul, integral_sub (by simp) (by simp)]
    simp
    field_simp
    ring
  rw [← i1]
  apply integral_mono_on h.le (Continuous.intervalIntegrable (by fun_prop) _ _)
    ((f_cont y).intervalIntegrable _ _)
  intro s hs
  have := f_chord hy hp (by linarith) (hp.trans hpq) hqy (a := (q-s)/(q-p)) (b := (s-p)/(q-p))
    (div_nonneg (by linarith [hs.2]) d.le) (div_nonneg (by linarith [hs.1]) d.le)
    (by field_simp; ring)
  have e : (q-s)/(q-p)*p+(s-p)/(q-p)*q = s := by field_simp; ring
  rw [e] at this
  refine le_trans (le_of_eq ?_) this
  field_simp
  ring

theorem quarter (y : ℝ) (hy : 0 < y) : ∫ s in (0:ℝ)..y, f y s = π*y/4 := by
  have h1 : ∫ s in (0:ℝ)..1, √(1-s^2) = π/4 := by
    have c : Continuous fun s : ℝ => √(1-s^2) := by fun_prop
    have h := integral_add_adjacent_intervals (c.intervalIntegrable (μ := MeasureTheory.volume) (-1) 0)
      (c.intervalIntegrable 0 1)
    have n : ∫ s in (-1:ℝ)..0, √(1-s^2) = ∫ s in (0:ℝ)..1, √(1-s^2) := by
      have := integral_comp_neg (a := 0) (b := 1) (fun s : ℝ => √(1-s^2))
      simpa using this.symm
    rw [integral_sqrt_one_sub_sq, n] at h
    linarith
  have h2 := integral_comp_div (a := 0) (b := y) (fun s : ℝ => √(1-s^2)) hy.ne'
  rw [zero_div, div_self hy.ne', h1] at h2
  have e : (fun s => f y s) = fun s => √(1-(s/y)^2) := by ext s; unfold f; rw [div_pow]
  rw [e, h2, smul_eq_mul]
  ring

/-- The sum over rows. -/
theorem rows {y : ℝ} (hy : 0 < y) (n : ℕ) (hn : (n:ℝ) ≤ y) :
    ∑ j ∈ range n, f y (j+1) ≤ (∫ s in (0:ℝ)..n, f y s)-1/2+f y n/2 := by
  induction n with
  | zero => simp [f]
  | succ n ih =>
    push_cast at hn ⊢
    have i := ih (by linarith)
    have t := trapezium hy (p := n) (q := n+1) (by positivity) (by linarith) hn
    rw [← integral_add_adjacent_intervals ((f_cont y).intervalIntegrable 0 n)
      ((f_cont y).intervalIntegrable n (n+1)), sum_range_succ]
    have e : ((n:ℝ)+1-n)*(f y n+f y (n+1))/2 = (f y n+f y (n+1))/2 := by ring
    rw [e] at t
    linarith

/-- The deficit is at least 0.3428 when y ≥ 3. -/
theorem deficit {y : ℝ} (hy : 3 ≤ y) :
    ∑ j ∈ range ⌊y⌋₊, f y (j+1) ≤ π*y/4-0.3428 := by
  have y0 : 0 < y := by linarith
  have m1 := Nat.floor_le y0.le
  have m2 := Nat.lt_floor_add_one y
  set m := ⌊y⌋₊
  have r := rows y0 m m1
  have t := trapezium y0 (p := m) (q := y) (by positivity) m1 le_rfl
  have fy : f y y = 0 := by unfold f; rw [div_self (by positivity)]; simp
  have s := integral_add_adjacent_intervals ((f_cont y).intervalIntegrable (μ := MeasureTheory.volume) 0 m)
    ((f_cont y).intervalIntegrable m y)
  rw [quarter y y0] at s
  rw [fy, add_zero] at t
  have key : (1-(y-m))*f y m ≤ 0.3143 := by
    refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero (by norm_num) ?_
    have hm : (m:ℝ)^2/y^2 ≤ 1 := by
      rw [div_le_one (by positivity)]; exact pow_le_pow_left₀ (by positivity) m1 2
    rw [mul_pow, f, sq_sqrt (by linarith)]
    set h := y-m with hh
    have h0 : 0 ≤ h := by linarith
    have h1 : h ≤ 1 := by linarith
    have e : (m:ℝ) = y-h := by rw [hh]; ring
    have b : 1-(m:ℝ)^2/y^2 ≤ 2*h/3 := by
      rw [e, sub_le_comm, le_div_iff₀ (by positivity)]
      nlinarith [mul_nonneg h0 (sub_nonneg.mpr hy), sq_nonneg h, mul_nonneg y0.le (mul_nonneg h0 (sub_nonneg.mpr hy))]
    have : (1-h)^2*(1-(m:ℝ)^2/y^2) ≤ (1-h)^2*(2*h/3) := mul_le_mul_of_nonneg_left b (sq_nonneg _)
    nlinarith [mul_nonneg (show (0:ℝ) ≤ 4/3-h by linarith) (sq_nonneg (h-1/3))]
  nlinarith

theorem card_le {T : Finset ℕ} {R : ℝ} (hR : 0 ≤ R) (h : ∀ i ∈ T, 1 ≤ i ∧ (i:ℝ) ≤ R) :
    (T.card : ℝ) ≤ R := by
  have : T ⊆ Icc 1 ⌊R⌋₊ := fun i hi => mem_Icc.mpr ⟨(h i hi).1, Nat.le_floor (h i hi).2⟩
  have := card_le_card this
  rw [Nat.card_Icc, Nat.add_sub_cancel] at this
  exact (Nat.cast_le.mpr this).trans (Nat.floor_le hR)

theorem exists_large {T : Finset ℕ} (h : ∀ i ∈ T, 1 ≤ i) {n : ℕ} (hn : 1 ≤ n) (hT : n ≤ T.card) :
    ∃ i ∈ T, n ≤ i := by
  by_contra! b
  have : T ⊆ Icc 1 (n-1) := fun i hi => mem_Icc.mpr ⟨h i hi, by have := b i hi; omega⟩
  have := card_le_card this
  rw [Nat.card_Icc] at this
  omega

def row (S : Finset (ℕ×ℕ)) (j : ℕ) : Finset ℕ := (S.filter fun p => p.2 = j).image Prod.fst

theorem mem_row {S : Finset (ℕ×ℕ)} {i j : ℕ} : i ∈ row S j ↔ (i, j) ∈ S := by
  simp [row]

theorem card_row (S : Finset (ℕ×ℕ)) (j : ℕ) :
    (row S j).card = (S.filter fun p => p.2 = j).card := by
  apply card_image_of_injOn
  intro p hp q hq h
  simp only [coe_filter, Set.mem_ofPred_eq] at hp hq
  exact Prod.ext h (hp.2.trans hq.2.symm)

set_option maxHeartbeats 1600000 in
/-- Theorem 1.1 of the paper, as a statement on lattice points. -/
theorem rect {k : ℕ} (hk : 1 ≤ k) {t r : ℝ} (ht : 1 ≤ t) (hr : 0 < r) (S : Finset (ℕ×ℕ))
    (hS : ∀ p ∈ S, 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ (p.1:ℝ)^2+t^2*(p.2:ℝ)^2 ≤ r^2) (hcard : k ≤ S.card) :
    4*k*t/π+c k*(1+t^2) ≤ r^2 := by
  have k1 : (1:ℝ) ≤ k := by exact_mod_cast hk
  have t0 : 0 < t := by linarith
  obtain ⟨c0, c1⟩ := c_bounds k1
  obtain ⟨i1, i2⟩ := inv_pi
  have ipi : 4*k*t/π = 4*k*t*(1/π) := by ring
  have c2 : c k < 0.59475 := by
    have : 4/π^2 = 4*(1/π)^2 := by ring
    have : 0.3183^2 ≤ (1/π)^2 := pow_le_pow_left₀ (by norm_num) i1.le 2
    linarith
  have R (j : ℕ) : ∀ i ∈ row S j, 1 ≤ i := fun i hi => (hS _ (mem_row.mp hi)).1
  by_cases A : ∀ p ∈ S, p.2 = 1
  · have : (row S 1).card = S.card := by rw [card_row, filter_true_of_mem A]
    obtain ⟨i, hi, hki⟩ := exists_large (R 1) hk (by omega)
    have := (hS _ (mem_row.mp hi)).2.2
    have hki' : (k:ℝ) ≤ i := by exact_mod_cast hki
    push_cast at this
    exact one_row k1 (by nlinarith)
  push Not at A
  obtain ⟨p, hp, hp1⟩ := A
  obtain ⟨a1, a2, a3⟩ := hS p hp
  have b1 : (1:ℝ) ≤ p.1 := by exact_mod_cast a1
  have b2 : (2:ℝ) ≤ p.2 := by exact_mod_cast (show 2 ≤ p.2 by omega)
  have r4 : 1+4*t^2 ≤ r^2 := by
    have : t^2*4 ≤ t^2*(p.2:ℝ)^2 := mul_le_mul_of_nonneg_left (by nlinarith) (sq_nonneg t)
    nlinarith
  rcases le_or_gt (3*t) r with B | B
  · -- at least three rows fit
    set y := r/t with hy
    have y3 : 3 ≤ y := by rw [hy, le_div_iff₀ t0]; exact B
    have yt : y*t = r := by rw [hy]; field_simp
    have maps : ∀ p ∈ S, p.2-1 ∈ range ⌊y⌋₊ := by
      intro p hp
      obtain ⟨u1, u2, u3⟩ := hS p hp
      have : (p.2:ℝ) ≤ y := by
        rw [hy, le_div_iff₀ t0]
        refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero hr.le ?_
        nlinarith [sq_nonneg (p.1:ℝ)]
      have := Nat.le_floor this
      rw [mem_range]; omega
    have cnt : (S.card:ℝ) ≤ ∑ j ∈ range ⌊y⌋₊, r*f y (j+1) := by
      rw [card_eq_sum_card_fiberwise maps]
      push_cast
      apply sum_le_sum
      intro j _
      have e : (S.filter fun p => p.2-1 = j) = S.filter fun p => p.2 = j+1 := by
        apply filter_congr
        intro p hp
        have := (hS p hp).2.1
        omega
      rw [e, ← card_row]
      apply card_le (by unfold f; positivity)
      intro i hi
      obtain ⟨u1, -, u3⟩ := hS _ (mem_row.mp hi)
      refine ⟨u1, ?_⟩
      push_cast at u3
      have hh : r^2*(1-((j:ℝ)+1)^2/y^2) = r^2-t^2*((j:ℝ)+1)^2 := by rw [hy]; field_simp
      have : r*f y (j+1) = √(r^2*(1-((j:ℝ)+1)^2/y^2)) := by
        rw [sqrt_mul (sq_nonneg r), sqrt_sq hr.le, f]
      rw [this, hh]
      exact le_sqrt_of_sq_le (by linarith)
    rw [← mul_sum] at cnt
    have d := mul_le_mul_of_nonneg_left (deficit y3) hr.le
    have k2 : (k:ℝ) ≤ r*(π*y/4-0.3428) := by
      have : (k:ℝ) ≤ S.card := by exact_mod_cast hcard
      linarith
    have : 4*k*t/π ≤ r^2-1.3712*(r*t)*(1/π) := by
      have m := mul_le_mul_of_nonneg_left k2 (show 0 ≤ 4*t/π by positivity)
      have e : 4*t/π*(r*(π*y/4-0.3428)) = r*(y*t)-1.3712*(r*t)*(1/π) := by field_simp; ring
      rw [e, yt] at m
      have e2 : 4*t/π*k = 4*k*t/π := by ring
      rw [e2] at m
      linarith
    have rt : 3*t^2 ≤ r*t := by nlinarith
    have : 0.3183*(3*t^2) ≤ (r*t)*(1/π) := by
      have := mul_le_mul rt i1.le (by norm_num) (by positivity)
      linarith
    have : c k*(1+t^2) ≤ 0.59475*(2*t^2) := by
      apply mul_le_mul c2.le _ (by positivity) (by norm_num); nlinarith
    nlinarith
  · -- two rows
    have two : ∀ p ∈ S, ¬ p.2 = 1 → p.2 = 2 := by
      intro p hp h
      obtain ⟨u1, u2, u3⟩ := hS p hp
      by_contra h2
      have : (3:ℝ) ≤ p.2 := by exact_mod_cast (show 3 ≤ p.2 by omega)
      have : t^2*9 ≤ t^2*(p.2:ℝ)^2 := mul_le_mul_of_nonneg_left (by nlinarith) (sq_nonneg t)
      nlinarith [sq_nonneg (p.1:ℝ)]
    have cards : S.card = (row S 1).card+(row S 2).card := by
      rw [card_row, card_row, ← card_filter_add_card_filter_not (s := S) (fun p => p.2 = 1)]
      congr 2
      apply filter_congr
      intro p hp
      exact ⟨two p hp, fun h => by omega⟩
    have bound (j : ℕ) (hj : t^2*(j:ℝ)^2 ≤ r^2) :
        ((row S j).card:ℝ)^2+t^2*(j:ℝ)^2 ≤ r^2 := by
      rcases Nat.eq_zero_or_pos (row S j).card with h | h
      · rw [h]; simpa using hj
      · obtain ⟨i, hi, hni⟩ := exists_large (R j) h le_rfl
        have := (hS _ (mem_row.mp hi)).2.2
        have hni' : ((row S j).card:ℝ) ≤ i := by exact_mod_cast hni
        push_cast at this
        nlinarith [Nat.cast_nonneg (α := ℝ) (row S j).card]
    have m := bound 1 (by norm_num; nlinarith)
    have n := bound 2 (by norm_num; nlinarith)
    have mn : (k:ℝ) ≤ (row S 1).card+(row S 2).card := by exact_mod_cast cards ▸ hcard
    push_cast at m n
    set M : ℝ := ((row S 1).card : ℝ)
    set N : ℝ := ((row S 2).card : ℝ)
    rcases (show k ≤ 2 ∨ k = 3 ∨ 4 ≤ k by omega) with h | h | h
    · have : (k:ℝ) ≤ 2 := by exact_mod_cast h
      exact one_row k1 (by nlinarith)
    · have k3 : (k:ℝ) = 3 := by exact_mod_cast h
      have c3 : c k ≤ 0.5675 := by
        have : 8.865 ≤ √(((k:ℝ)^2-1)^2+16*(k:ℝ)^2/π^2) := by
          apply le_sqrt_of_sq_le
          rw [k3]
          have : 14.59 ≤ 16*(3:ℝ)^2/π^2 := by
            rw [le_div_iff₀ (by positivity)]; nlinarith [pi_lt_d6, pi_pos]
          linarith
        unfold c; rw [k3] at this ⊢; linarith
      rw [ipi]
      have : 4*(k:ℝ)*t*(1/π) ≤ 4*3*t*0.31831 := by rw [k3]; gcongr
      have : c k*(1+t^2) ≤ 0.5675*(1+t^2) := by gcongr
      nlinarith
    · have k4 : (4:ℝ) ≤ k := by exact_mod_cast h
      have q : (k:ℝ)^2/4+5/2*t^2 ≤ r^2 := by nlinarith [sq_nonneg (M-N)]
      have kt : 0 ≤ (k:ℝ)*t := by positivity
      have c4 : c k < 0.594726 := by
        have : 4/π^2 = 4*(1/π)^2 := by ring
        have : (0.318307:ℝ) < 1/π := by rw [lt_div_iff₀ pi_pos]; linarith [pi_lt_d6]
        have : 0.318307^2 ≤ (1/π)^2 := pow_le_pow_left₀ (by norm_num) this.le 2
        linarith
      rw [ipi]
      have : 4*(k:ℝ)*t*(1/π) ≤ 4*k*t*0.31831 := by gcongr
      have : c k*(1+t^2) ≤ 0.594726*((k:ℝ)^2/16+t^2) := by
        apply mul_le_mul c4.le _ (by positivity) (by norm_num); nlinarith
      nlinarith [sq_nonneg ((k:ℝ)-2.9913*t)]

/-- Equality occurs for every k, at one explicit ratio of the sides. -/
theorem sharp {k : ℕ} (hk : 1 ≤ k) : ∃ t : ℝ, 1 ≤ t ∧ 4*k*t/π+c k*(1+t^2) = (k:ℝ)^2+t^2 ∧
    ∀ i j : ℕ, 1 ≤ i → 1 ≤ j →
      ((i:ℝ)^2+t^2*(j:ℝ)^2 ≤ (k:ℝ)^2+t^2 ↔ j = 1 ∧ i ≤ k) := by
  have k1 : (1:ℝ) ≤ k := by exact_mod_cast hk
  obtain ⟨c0, c1⟩ := c_bounds k1
  have q : 0 < 4/π^2 := by positivity
  have h1 : 0 < 1-c k := by linarith
  have root := c_root (k:ℝ)
  have u : (1-c k)*π ≤ 2 := by
    have a : (k:ℝ)^2*(1-c k) ≤ (k:ℝ)^2-c k := by
      nlinarith [mul_nonneg c0.le (show (0:ℝ) ≤ (k:ℝ)^2-1 by nlinarith)]
    have b : (k:ℝ)^2*(1-c k)^2 ≤ 4*(k:ℝ)^2/π^2 := by rw [← root]; nlinarith
    have d : (1-c k)^2 ≤ 4/π^2 := by
      have : 4*(k:ℝ)^2/π^2 = (k:ℝ)^2*(4/π^2) := by ring
      rw [this] at b
      exact le_of_mul_le_mul_left b (by positivity)
    refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero (by norm_num) ?_
    rw [mul_pow]
    rw [le_div_iff₀ (by positivity)] at d
    linarith
  set t := 2*k/(π*(1-c k)) with ht
  have tk : (k:ℝ) ≤ t := by rw [ht, le_div_iff₀ (by positivity)]; nlinarith
  refine ⟨t, by linarith, ?_, ?_⟩
  · have e1 : t*(π*(1-c k)) = 2*k := by rw [ht]; field_simp
    have e2 : 4*k*t/π = 2*(1-c k)*t^2 := by
      have : 4*(k:ℝ)*t = 2*(t*(π*(1-c k)))*t := by rw [e1]; ring
      rw [this]; field_simp
    have e3 : (1-c k)*t^2 = (k:ℝ)^2-c k := by
      have : ((1-c k)*t^2)*(1-c k) = ((k:ℝ)^2-c k)*(1-c k) := by
        rw [root, ht]; field_simp; ring
      exact mul_right_cancel₀ h1.ne' this
    rw [e2]; linarith
  · intro i j hi hj
    have i0 : (1:ℝ) ≤ i := by exact_mod_cast hi
    constructor
    · intro h
      have hj1 : j = 1 := by
        by_contra b
        have : (2:ℝ) ≤ j := by exact_mod_cast (show 2 ≤ j by omega)
        have : t^2*4 ≤ t^2*(j:ℝ)^2 := mul_le_mul_of_nonneg_left (by nlinarith) (sq_nonneg t)
        nlinarith
      refine ⟨hj1, ?_⟩
      rw [hj1] at h
      have : (i:ℝ) ≤ k := by
        refine le_of_pow_le_pow_left₀ (n := 2) two_ne_zero (by positivity) ?_
        push_cast at h; linarith
      exact_mod_cast this
    · rintro ⟨rfl, h⟩
      have : (i:ℝ) ≤ k := by exact_mod_cast h
      push_cast
      nlinarith

end Rectangle
#print axioms Rectangle.rect
#print axioms Rectangle.sharp
