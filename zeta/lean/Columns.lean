import Mathlib.NumberTheory.Padics.PadicNorm
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Nat.Choose.Central
import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.Tactic

/-!
Research notes for Lotfi Hermi. Section 3 of the note on the ball zeta function near the Weyl pole.
The forward differences D_n of the fixed columns never vanish, and v₃(D_n) = -v₃(binomial(2n,n)).
Everything is proved from the definitions. The proof compares with the case where every P_j is one,
modulo 9 in the 3-adic integers.
-/
open Finset
namespace Columns

/-! ### Definitions from the note -/

/-- s_j/s_{j-1} = -(6j-5)(6j-3)(6j-1)/(24j). -/
def s : ℕ → ℚ
  | 0 => 1
  | j+1 => -((6*(j+1)-5)*(6*(j+1)-3)*(6*(j+1)-1)/(24*(j+1)))*s j

/-- Coefficients of the inverse of a power series with constant term one. -/
def inv (a : ℕ → ℚ) : ℕ → ℚ
  | 0 => 1
  | n+1 => -∑ i : Fin (n+1), a (n+1-i)*inv a i
decreasing_by exact i.2

def b (j : ℕ) : ℚ := (1-6*j)*inv s j/s j
def D (n : ℕ) : ℚ := ∑ j ∈ range (n+1), (-1)^(n-j)*n.choose j*b j

theorem inv_succ (a : ℕ → ℚ) (n : ℕ) :
    inv a (n+1) = -∑ i ∈ range (n+1), a (n+1-i)*inv a i := by
  rw [inv, Finset.sum_range]

/-! ### Rescaling -/

/-- The factors 1+(36/5)k(k-1). -/
def P : ℕ → ℚ
  | 0 => 1
  | j+1 => (1+36/5*((j+1)*j))*P j
def a₀ (j : ℕ) : ℚ := j.centralBinom/2^j
def a (j : ℕ) : ℚ := a₀ j*P j
/-- Coefficients of the square root of 1-2x. -/
def c₀ (j : ℕ) : ℚ := -(j.centralBinom/(2^j*(2*j-1)))

theorem a₀_succ (j : ℕ) : a₀ (j+1) = (2*j+1)/(j+1)*a₀ j := by
  have h : ((j:ℚ)+1)*(j+1).centralBinom = 2*(2*j+1)*j.centralBinom := by
    exact_mod_cast Nat.succ_mul_centralBinom_succ j
  unfold a₀
  rw [pow_succ]
  field_simp
  linarith

theorem s_eq (j : ℕ) : s j = (-5/8)^j*a j := by
  induction j with
  | zero => simp [s, a, a₀, P]
  | succ j ih =>
    rw [s, ih, a, a, P, a₀_succ, pow_succ]
    field_simp
    ring

theorem inv_scale (a a' : ℕ → ℚ) (r : ℚ) (h : ∀ j, a j = r^j*a' j) (n : ℕ) :
    inv a n = r^n*inv a' n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    cases n with
    | zero => simp [inv]
    | succ n =>
      rw [inv_succ, inv_succ, mul_neg, mul_sum]
      congr 1
      refine sum_congr rfl fun i hi => ?_
      have hi := mem_range.mp hi
      rw [ih i hi, h, show n+1 = (n+1-i)+i by omega, Nat.add_sub_cancel, pow_add]; ring

theorem P_pos (j : ℕ) : 0 < P j := by
  induction j with
  | zero => norm_num [P]
  | succ j ih => rw [P]; positivity
theorem a₀_pos (j : ℕ) : 0 < a₀ j := by
  have : (0:ℚ) < j.centralBinom := by exact_mod_cast j.centralBinom_pos
  unfold a₀; positivity

theorem b_eq (j : ℕ) : b j = (1-6*j)*inv a j/(a₀ j*P j) := by
  have h1 := (P_pos j).ne'
  have h2 := (a₀_pos j).ne'
  have h3 : ((-5/8:ℚ))^j ≠ 0 := pow_ne_zero _ (by norm_num)
  rw [b, inv_scale s a (-5/8) s_eq, s_eq, a]
  field_simp

/-! ### The case P = 1 -/

theorem c₀_succ (j : ℕ) : (j+1)*c₀ (j+1) = (2*j-1)*c₀ j := by
  have h : ((j:ℚ)+1)*(j+1).centralBinom = 2*(2*j+1)*j.centralBinom := by
    exact_mod_cast Nat.succ_mul_centralBinom_succ j
  have o : (2*(j:ℚ)-1) ≠ 0 := by
    intro c
    have : (2*(j:ℤ)-1) = 0 := by exact_mod_cast c
    omega
  have h' : ((j+1).centralBinom:ℚ) = 2*(2*j+1)*j.centralBinom/(j+1) := by
    field_simp; linarith
  unfold c₀
  push_cast
  rw [pow_succ, h', show 2*((j:ℚ)+1)-1 = 2*j+1 by ring]
  have o2 : (j:ℚ)*2-1 ≠ 0 := by rwa [mul_comm]
  field_simp

open PowerSeries in
/-- The product of the two binomial series is one. -/
theorem conv (n : ℕ) : ∑ i ∈ range (n+2), a₀ (n+1-i)*c₀ i = 0 := by
  let A : PowerSeries ℚ := mk a₀
  let C : PowerSeries ℚ := mk c₀
  have hA : (1-2*X)*d⁄dX ℚ A = A := by
    ext m
    rw [sub_mul, one_mul, map_sub, mul_assoc, show (2:PowerSeries ℚ) = PowerSeries.C 2 from rfl,
      coeff_C_mul]
    cases m with
    | zero =>
      rw [coeff_zero_X_mul, coeff_derivative]
      simp [A, a₀_succ]
    | succ m =>
      rw [coeff_succ_X_mul, coeff_derivative, coeff_derivative]
      simp only [A, coeff_mk]
      rw [a₀_succ (m+1)]; push_cast; field_simp; ring
  have hC : (1-2*X)*d⁄dX ℚ C = -C := by
    ext m
    rw [sub_mul, one_mul, map_sub, mul_assoc, show (2:PowerSeries ℚ) = PowerSeries.C 2 from rfl,
      coeff_C_mul, map_neg]
    cases m with
    | zero =>
      rw [coeff_zero_X_mul, coeff_derivative]
      have := c₀_succ 0
      simp only [C, coeff_mk] at *
      push_cast at *; linarith
    | succ m =>
      rw [coeff_succ_X_mul, coeff_derivative, coeff_derivative]
      have := c₀_succ (m+1)
      simp only [C, coeff_mk] at *
      push_cast at *; linarith
  have hd : (1-2*X)*d⁄dX ℚ (A*C) = 0 := by
    rw [Derivation.leibniz, smul_eq_mul, smul_eq_mul]
    linear_combination A*hC+C*hA
  have h0 : d⁄dX ℚ (A*C) = 0 := by
    refine (mul_eq_zero.mp hd).resolve_left fun h => ?_
    have := congrArg (coeff 0) h
    simp at this
  have h1 := congrArg (coeff n) h0
  rw [coeff_derivative, map_zero, coeff_mul, Nat.sum_antidiagonal_eq_sum_range_succ_mk] at h1
  have h2 := (mul_eq_zero.mp h1).resolve_right (by positivity)
  rw [← h2, ← sum_range_reflect]
  refine sum_congr rfl fun i hi => ?_
  have := mem_range.mp hi
  simp only [A, C, coeff_mk]
  rw [show n+1-(n+2-1-i) = i by omega, show n+2-1-i = n+1-i by omega]

theorem inv_a₀ (n : ℕ) : inv a₀ n = c₀ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    cases n with
    | zero => simp [inv, c₀]
    | succ n =>
      have h := conv n
      rw [sum_range_succ, Nat.sub_self] at h
      rw [inv_succ, sum_congr rfl fun i hi => by rw [ih i (mem_range.mp hi)]]
      have : a₀ 0 = 1 := by simp [a₀]
      rw [this] at h; linarith

/-! ### Weights -/

/-- E_n = (2n-1)!!/((-2)^n n!) D_n, written with the central binomial coefficient. -/
def En (n : ℕ) : ℚ := (-1)^n*(n.centralBinom/4^n)*D n

/-- Coefficient of t^m in (1-t)^(-(j+1/2)). -/
def q (j m : ℕ) : ℚ := (j+m).centralBinom*(j+m).choose j/(j.centralBinom*4^m)

theorem weight (n : ℕ) : En n = ∑ j ∈ range (n+1), (-1/2)^j*q j (n-j)*((1-6*j)*inv a j/P j) := by
  rw [En, D, mul_sum]
  refine sum_congr rfl fun j hj => ?_
  have hj := Nat.lt_succ_iff.mp (mem_range.mp hj)
  have h1 := (P_pos j).ne'
  have h2 : (j.centralBinom:ℚ) ≠ 0 := by exact_mod_cast j.centralBinom_pos.ne'
  rw [b_eq, q, a₀, Nat.add_sub_cancel' hj]
  obtain ⟨m, rfl⟩ : ∃ m, n = j+m := ⟨n-j, by omega⟩
  rw [Nat.add_sub_cancel_left, pow_add, pow_add, div_pow]
  have : ((-1:ℚ)^m)*(-1)^m = 1 := by rw [← mul_pow]; norm_num
  have f : (4:ℚ)^j = 2^j*2^j := by rw [← mul_pow]; norm_num
  rw [f]
  field_simp
  linear_combination ((1-6*j)*inv a j*((j+m).centralBinom:ℚ)*((j+m).choose j))*this

/-! ### The exact value for P = 1 -/

theorem alt (f : ℕ → ℚ) (n : ℕ) : ∑ j ∈ range (n+2), (-1)^j*(n+1).choose j*f j =
    ∑ j ∈ range (n+1), (-1)^j*n.choose j*(f j-f (j+1)) := by
  rw [sum_range_succ']
  have e : ∀ j ∈ range (n+1), (-1:ℚ)^(j+1)*(n+1).choose (j+1)*f (j+1) =
      -((-1)^j*n.choose j*f (j+1))+(-1)^(j+1)*n.choose (j+1)*f (j+1) := by
    intro j _
    rw [Nat.choose_succ_succ]; push_cast; ring
  rw [sum_congr rfl e, sum_add_distrib, sum_range_succ (fun j => (-1:ℚ)^(j+1)*n.choose (j+1)*f (j+1))]
  have z := sum_range_succ' (fun j => (-1:ℚ)^j*n.choose j*f j) n
  simp only [Nat.choose_succ_self, Nat.choose_zero_right] at z ⊢
  simp only [mul_sub, sum_sub_distrib, sum_neg_distrib]
  rw [z]; push_cast; ring

theorem frac (n : ℕ) : ∀ x : ℚ, (∀ i : ℕ, x+i ≠ 0) → ∑ j ∈ range (n+1), (-1)^j*n.choose j*(1/(x+j)) =
    n.factorial/∏ i ∈ range (n+1), (x+i) := by
  induction n with
  | zero => intro x _; simp
  | succ n ih =>
    intro x hx
    have hx' : ∀ i : ℕ, x+1+i ≠ 0 := fun i => by have := hx (i+1); push_cast at this; rwa [add_assoc, add_comm 1]
    rw [alt (fun j => 1/(x+j))]
    simp only [mul_sub, sum_sub_distrib]
    have i2 := ih (x+1) hx'
    have e : ∀ j ∈ range (n+1), (-1:ℚ)^j*n.choose j*(1/(x+((j+1:ℕ):ℚ))) =
        (-1)^j*n.choose j*(1/(x+1+j)) := fun j _ => by push_cast; ring_nf
    rw [ih x hx, sum_congr rfl e, i2]
    have p1 := prod_range_succ (fun i : ℕ => x+(i:ℚ)) (n+1)
    have p2 := prod_range_succ' (fun i : ℕ => x+(i:ℚ)) (n+1)
    have e2 : ∏ i ∈ range (n+1), (x+((i+1:ℕ):ℚ)) = ∏ i ∈ range (n+1), (x+1+i) :=
      prod_congr rfl fun i _ => by push_cast; ring
    rw [e2] at p2
    have n1 : ∏ i ∈ range (n+1), (x+(i:ℚ)) ≠ 0 := prod_ne_zero_iff.mpr fun i _ => hx i
    have n2 : ∏ i ∈ range (n+1), (x+1+(i:ℚ)) ≠ 0 := prod_ne_zero_iff.mpr fun i _ => hx' i
    have x0 := hx 0
    have xn := hx (n+1)
    push_cast at p1 p2 x0 xn
    rw [p1, Nat.factorial_succ]
    generalize ∏ i ∈ range (n+1), (x+(i:ℚ)) = U at *
    generalize ∏ i ∈ range (n+1), (x+1+(i:ℚ)) = V at *
    rw [add_zero] at x0 p2
    have uv : U*(x+(n+1)) = V*x := p1.symm.trans p2
    have hV : V = U*(x+(n+1))/x := by field_simp; linarith
    rw [hV]; push_cast; field_simp; ring

theorem half (n : ℕ) : ∏ i ∈ range (n+1), ((-1/2:ℚ)+i) = -(1/2)*(n.factorial*n.centralBinom/4^n) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    have h : ((n:ℚ)+1)*(n+1).centralBinom = 2*(2*n+1)*n.centralBinom := by
      exact_mod_cast Nat.succ_mul_centralBinom_succ n
    rw [prod_range_succ, ih, Nat.factorial_succ, pow_succ]
    push_cast
    field_simp
    linear_combination (2:ℚ)*h

theorem half_ne (i : ℕ) : (-1/2:ℚ)+i ≠ 0 := by
  intro c
  have : (2*(i:ℚ)) = 1 := by linarith
  have : 2*i = 1 := by exact_mod_cast this
  omega

theorem model {n : ℕ} (hn : 1 ≤ n) :
    ∑ j ∈ range (n+1), (-1/2)^j*q j (n-j)*((1-6*j)*c₀ j) = -2 := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k+1 := ⟨n-1, by omega⟩
  have t : ∀ j ∈ range (k+1+1), (-1/2:ℚ)^j*q j (k+1-j)*((1-6*j)*c₀ j) =
      (k+1).centralBinom/4^(k+1)*(3*((-1)^j*(k+1).choose j*1)+(-1)^j*(k+1).choose j*(1/(-1/2+j))) := by
    intro j hj
    have hj := Nat.lt_succ_iff.mp (mem_range.mp hj)
    have h2 : (j.centralBinom:ℚ) ≠ 0 := by exact_mod_cast j.centralBinom_pos.ne'
    have h3 := half_ne j
    have h4 : 2*(j:ℚ)-1 ≠ 0 := fun c => h3 (by linarith)
    rw [q, c₀, Nat.add_sub_cancel' hj, show (-1/2:ℚ)+j = (2*j-1)/2 by ring, div_pow,
      show (4:ℚ)^(k+1) = 4^(k+1-j)*(2^j*2^j) by
        rw [← mul_pow]; norm_num; rw [← pow_add]; congr 1; omega]
    generalize (j:ℚ) = y at *
    obtain ⟨d, rfl⟩ : ∃ d, y = (d+1)/2 := ⟨2*y-1, by ring⟩
    have e : 2*((d+1)/2)-1 = d := by ring
    rw [e] at h4 ⊢
    field_simp; ring
  rw [sum_congr rfl t, ← mul_sum, sum_add_distrib, ← mul_sum, alt (fun _ => 1),
    frac (k+1) (-1/2) half_ne, half]
  have h2 : ((k+1).centralBinom:ℚ) ≠ 0 := by exact_mod_cast (k+1).centralBinom_pos.ne'
  have h3 : ((k+1).factorial:ℚ) ≠ 0 := by exact_mod_cast (k+1).factorial_ne_zero
  simp only [sub_self, mul_zero, sum_const_zero, zero_add]
  field_simp

/-! ### Sizes at the prime 3 -/

local notation "v" => padicNorm 3

theorem v_nat (n : ℕ) : v n ≤ 1 := padicNorm.of_nat n
theorem v_int (n : ℤ) : v n ≤ 1 := padicNorm.of_int n
theorem v_two : v 2 = 1 := by
  have := (padicNorm.nat_eq_one_iff (p := 3) 2).mpr (by norm_num)
  exact_mod_cast this
theorem v_five : v 5 = 1 := by
  have := (padicNorm.nat_eq_one_iff (p := 3) 5).mpr (by norm_num)
  exact_mod_cast this
theorem v_three : v 3 = 1/3 := by
  have := padicNorm.padicNorm_p_of_prime (p := 3)
  norm_num at this ⊢; exact this
theorem v_unit (x : ℚ) (n : ℕ) : v (x/2^n) = v x := by
  rw [padicNorm.div]
  have : v (2^n) = 1 := by
    induction n with
    | zero => simp
    | succ n ih => rw [pow_succ, padicNorm.mul, ih, v_two, one_mul]
  rw [this, div_one]
theorem v_step : v (36/5) = 1/9 := by
  rw [show (36/5:ℚ) = 3*3*(2*2)/5 by norm_num, padicNorm.div, padicNorm.mul, padicNorm.mul, padicNorm.mul,
    v_two, v_five, v_three]; norm_num
theorem v_add {x y c : ℚ} (hx : v x ≤ c) (hy : v y ≤ c) : v (x+y) ≤ c :=
  padicNorm.nonarchimedean.trans (max_le hx hy)
theorem v_mul {x y c : ℚ} (hx : v x ≤ 1) (hy : v y ≤ c) : v (x*y) ≤ c := by
  rw [padicNorm.mul]
  calc _ ≤ 1*v y := mul_le_mul_of_nonneg_right hx (padicNorm.nonneg _)
    _ ≤ c := by linarith

theorem P_near (j : ℕ) : v (P j-1) ≤ 1/9 ∧ v (P j) ≤ 1 := by
  induction j with
  | zero => simp [P]
  | succ j ih =>
    have e : P (j+1)-1 = (P j-1)+(((j+1)*j:ℕ):ℚ)*P j*(36/5) := by rw [P]; push_cast; ring
    have h : v (P (j+1)-1) ≤ 1/9 := by
      rw [e]; exact v_add ih.1 (v_mul (v_mul (v_nat _) ih.2) v_step.le)
    refine ⟨h, ?_⟩
    rw [show P (j+1) = (P (j+1)-1)+1 by ring]
    exact v_add (h.trans (by norm_num)) (by simp)
theorem P_unit (j : ℕ) : v (P j) = 1 := by
  refine le_antisymm (P_near j).2 ?_
  by_contra! c
  have h : v 1 ≤ max (v (P j)) (1/9) := by
    have := v_add (c := max (v (P j)) (1/9)) (le_max_left _ _) (show v (-(P j-1)) ≤ _ by
      rw [padicNorm.neg]; exact (P_near j).1.trans (le_max_right _ _))
    rwa [show P j+ -(P j-1) = 1 by ring] at this
  rw [padicNorm.one] at h
  rcases le_max_iff.mp h with h | h
  · linarith
  · norm_num at h

theorem a₀_int (j : ℕ) : v (a₀ j) ≤ 1 := by rw [a₀, v_unit]; exact v_nat _
theorem a_int (j : ℕ) : v (a j) ≤ 1 := v_mul (a₀_int j) (P_near j).2
theorem a_near (j : ℕ) : v (a j-a₀ j) ≤ 1/9 := by
  rw [show a j-a₀ j = a₀ j*(P j-1) by rw [a]; ring]; exact v_mul (a₀_int j) (P_near j).1

theorem inv_near (n : ℕ) : v (inv a n-c₀ n) ≤ 1/9 ∧ v (inv a n) ≤ 1 ∧ v (c₀ n) ≤ 1 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    cases n with
    | zero => simp [inv, c₀]
    | succ n =>
      have h1 : v (inv a (n+1)) ≤ 1 := by
        rw [inv_succ, padicNorm.neg]
        refine padicNorm.sum_le' (fun i hi => ?_) zero_le_one
        exact v_mul (a_int _) (ih i (mem_range.mp hi)).2.1
      have h2 : v (inv a (n+1)-c₀ (n+1)) ≤ 1/9 := by
        rw [← inv_a₀, inv_succ, inv_succ, ← neg_sub', padicNorm.neg, ← sum_sub_distrib]
        refine padicNorm.sum_le' (fun i hi => ?_) (by norm_num)
        have k := ih i (mem_range.mp hi)
        rw [inv_a₀, show ∀ x y z w : ℚ, x*y-z*w = x*(y-w)+w*(x-z) by intros; ring]
        exact v_add (v_mul (a_int _) k.1) (v_mul k.2.2 (a_near _))
      refine ⟨h2, h1, ?_⟩
      rw [show c₀ (n+1) = -(inv a (n+1)-c₀ (n+1))+inv a (n+1) by ring]
      exact v_add (by rw [padicNorm.neg]; exact h2.trans (by norm_num)) h1

theorem q_zero (j : ℕ) : q j 0 = 1 := by
  have h2 : (j.centralBinom:ℚ) ≠ 0 := by exact_mod_cast j.centralBinom_pos.ne'
  simp [q, h2]
theorem q_right (j m : ℕ) : q j (m+1) = (2*(j+m)+1)/(2*(m+1))*q j m := by
  have h : (((j+m:ℕ):ℚ)+1)*(j+m+1).centralBinom = 2*(2*(j+m:ℕ)+1)*(j+m).centralBinom := by
    exact_mod_cast Nat.succ_mul_centralBinom_succ (j+m)
  have k : ((j+m).choose j:ℚ)*((j+m:ℕ)+1) = (j+m+1).choose j*(m+1) := by
    have := Nat.choose_mul_succ_eq (j+m) j
    rw [show j+m+1-j = m+1 by omega] at this
    exact_mod_cast this
  have h2 : (j.centralBinom:ℚ) ≠ 0 := by exact_mod_cast j.centralBinom_pos.ne'
  push_cast at h k
  have n0 : ((j:ℚ)+m+1) ≠ 0 := by positivity
  have h' : ((j+m+1).centralBinom:ℚ) = 2*(2*(j+m)+1)*(j+m).centralBinom/(j+m+1) := by
    field_simp; linarith
  have k' : ((j+m+1).choose j:ℚ) = (j+m).choose j*(j+m+1)/(m+1) := by field_simp; linarith
  rw [q, q, ← add_assoc, h', k', pow_succ]
  field_simp; ring
theorem q_up (j m : ℕ) : q (j+1) m = (2*(j+m)+1)/(2*j+1)*q j m := by
  induction m with
  | zero => rw [q_zero, q_zero]; field_simp; simp
  | succ m ih =>
    rw [q_right, ih, q_right]; push_cast; field_simp; ring
theorem q_int (j : ℕ) : ∀ m, v (q j m) ≤ 1 := by
  induction j with
  | zero =>
    intro m
    have : q 0 m = m.centralBinom/2^(2*m) := by
      rw [pow_mul]; norm_num [q]
    rw [this, v_unit]; exact v_nat _
  | succ j ih =>
    intro m
    induction m with
    | zero => rw [q_zero]; simp
    | succ m im =>
      have : q (j+1) (m+1) = q (j+1) m+q j (m+1) := by
        rw [q_right (j+1), q_right j, q_up]; push_cast; field_simp; ring
      rw [this]; exact v_add im (ih (m+1))

/-! ### The theorem -/

/-- E_n is congruent to -2 modulo 9 in the 3-adic integers. -/
theorem congruence {n : ℕ} (hn : 1 ≤ n) : v (En n+2) ≤ 1/9 := by
  have e : En n+2 = ∑ j ∈ range (n+1), (-1/2)^j*q j (n-j)*
      ((1-6*j)*((inv a j-c₀ j)+c₀ j*(-(P j-1)))/P j) := by
    have : En n+2 = En n-∑ j ∈ range (n+1), (-1/2)^j*q j (n-j)*((1-6*j)*c₀ j) := by
      rw [model hn]; ring
    rw [this, weight, ← sum_sub_distrib]
    refine sum_congr rfl fun j _ => ?_
    have := (P_pos j).ne'
    field_simp; ring
  rw [e]
  refine padicNorm.sum_le' (fun j _ => ?_) (by norm_num)
  refine v_mul (v_mul ?_ (q_int _ _)) ?_
  · rw [div_pow, v_unit]
    have := v_int ((-1)^j); exact_mod_cast this
  · rw [padicNorm.div, P_unit, div_one]
    refine v_mul ?_ (v_add (inv_near j).1 (v_mul (inv_near j).2.2 ?_))
    · have := v_int (1-6*j); push_cast at this; exact this
    · rw [padicNorm.neg]; exact (P_near j).1

theorem En_unit {n : ℕ} (hn : 1 ≤ n) : v (En n) = 1 := by
  have h := congruence hn
  have t : v (-2) = 1 := by rw [padicNorm.neg, v_two]
  have ne : v (En n+2) ≠ v (-2) := by rw [t]; intro c; rw [c] at h; norm_num at h
  have := padicNorm.add_eq_max_of_ne ne
  rw [show En n+2+ -2 = En n by ring, t, max_eq_right (h.trans (by norm_num))] at this
  exact this

/-- The 3-adic size of D_n is the inverse of that of binomial(2n,n). -/
theorem size (n : ℕ) : v (D n)*v (n.centralBinom) = 1 := by
  rcases Nat.eq_zero_or_pos n with h | h
  · subst h; simp [D, b, inv, s]
  · have e := En_unit h
    rw [En, padicNorm.mul, padicNorm.mul, show (4:ℚ)^n = 2^(2*n) by rw [pow_mul]; norm_num, v_unit] at e
    have : v ((-1)^n) = 1 := by
      rcases neg_one_pow_eq_or ℚ n with h | h <;> simp [h]
    rw [this, one_mul] at e
    rw [mul_comm]; exact e

/-- The forward differences never vanish. -/
theorem D_ne_zero (n : ℕ) : D n ≠ 0 := by
  intro h
  have := size n
  simp [h] at this

example : D 1 = 4 ∧ D 2 = 32/21 := by
  constructor <;> norm_num [D, b, inv, s, sum_range_succ, Fin.sum_univ_succ, Nat.choose]

end Columns
#print axioms Columns.congruence
#print axioms Columns.size
#print axioms Columns.D_ne_zero
