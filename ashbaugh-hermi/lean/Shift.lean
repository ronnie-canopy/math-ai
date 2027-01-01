import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.SmoothSeries
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.Gamma.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.MeasureTheory.Integral.Gamma
import Mathlib.Tactic
import Mathlib.Topology.Algebra.InfiniteSum.ENNReal

/-!
Research notes for Lotfi Hermi. Sharp shifts for eigenvalue means, all four dimensions.

The theorems `Bessel.two`, `Bessel.three`, `Bessel.four` and `Bessel.five` prove
M_k ≥ λ₁(B) + p/(p+1) P₁ (k^{1/p}-1) for every k ≥ 1 in dimensions two to five. Here p = d/2 and
P₁ is the Weyl constant at the volume of the unit ball. The structures `Domain` and `Known` list
everything assumed about the domain. These are the theorems of Luttinger, Harrell-Hermi,
Faber-Krahn and Hong-Krahn-Szegő, and inequality (2.1) of tex/eigenvalue-mean-shifts.tex. Dimension five also assumes
the cone inequality at k = 5. The Dirichlet Laplacian is not defined here.

The ball is represented by its known spectrum. In dimension d the angular order l contributes the
squares of the zeros of J_{l+d/2-1}, with the multiplicity of the spherical harmonics. The zeros
are defined from the power series and every bracket is checked by the kernel in rational
arithmetic. The number lists below only propose brackets.

The last part of `Shift` belongs to Proposition 2.1 of tex/berezin-volume-shift.tex. Compiling takes about two minutes.
-/

section
open Real Finset
namespace Shift

/-- The relative deficit in inequality (2.1). -/
noncomputable def D (d z : ℝ) : ℝ := 2*d/(d+√(d^2+48*z/(d+2)))

theorem mul_D {d z : ℝ} (hd : 0 < d) (hz : 0 ≤ z) :
    z*D d z = d*(d+2)/24*(√(d^2+48*z/(d+2))-d) := by
  have h : 0 ≤ d^2+48*z/(d+2) := by positivity
  have hs := sq_sqrt h
  have hp : 0 < d+√(d^2+48*z/(d+2)) := by positivity
  unfold D
  set r := √(d^2+48*z/(d+2))
  have hz' : (r^2-d^2)*(d+2) = 48*z := by rw [hs]; field_simp; ring
  rw [mul_div_assoc', div_eq_iff hp.ne']
  linear_combination (-d/24)*hz'

theorem mul_D_mono {d z w : ℝ} (hd : 0 < d) (hz : 0 ≤ z) (h : z ≤ w) : z*D d z ≤ w*D d w := by
  rw [mul_D hd hz, mul_D hd (hz.trans h)]
  have : √(d^2+48*z/(d+2)) ≤ √(d^2+48*w/(d+2)) := by gcongr
  gcongr

/-- Proposition 2.1. One energy z₀ settles every index k with P_k ≥ z₀ - A. -/
theorem sharp_shift {ι : Type*} (eig : ι → ℝ) {d A P₁ z₀ : ℝ} (hd : 0 < d) (hA : 0 < A)
    (hP : 0 < P₁) (hz₀ : A < z₀) (test : (d/2+1)*A ≤ z₀*D d z₀)
    (berezin : ∀ z : ℝ, 0 < z → ∀ s : Finset ι, ∑ i ∈ s, max (z-eig i) 0 ≤
      z/(d/2+1)*(z/P₁)^(d/2)*(1-D d z))
    (s : Finset ι) (hs : 0 < s.card) (hk : z₀-A ≤ P₁*(s.card:ℝ)^(1/(d/2))) :
    (s.card:ℝ)*(A+d/2/(d/2+1)*(P₁*(s.card:ℝ)^(1/(d/2)))) ≤ ∑ i ∈ s, eig i := by
  have hk0 : (0:ℝ) < s.card := by exact_mod_cast hs
  set k : ℝ := ((s.card : ℕ) : ℝ)
  set p := d/2 with hp'
  have hp : 0 < p := by positivity
  set P := P₁*k^(1/p) with hPk
  have hP0 : 0 < P := by positivity
  set z := A+P with hz'
  have hz : 0 < z := by positivity
  have h1 : (p+1)*A ≤ z*D d z := test.trans (mul_D_mono hd (by linarith) (by linarith))
  have h2 : 1-D d z ≤ (P/z)^(p+1) := by
    have hb := one_add_mul_self_le_rpow_one_add (s := -(A/z)) (p := p+1)
      (by rw [neg_le_neg_iff, div_le_one hz]; linarith) (by linarith)
    have e : 1+-(A/z) = P/z := by field_simp; linarith
    rw [e] at hb
    have : (p+1)*(A/z) ≤ D d z := by
      rw [mul_div_assoc', div_le_iff₀ hz]; linarith
    linarith
  have h3 : z/(p+1)*(z/P₁)^p*(P/z)^(p+1) = k*P/(p+1) := by
    have a : (z/P₁)^p*(P/z)^p = k := by
      rw [← mul_rpow (by positivity) (by positivity)]
      have : z/P₁*(P/z) = k^(1/p) := by rw [hPk]; field_simp
      rw [this, ← rpow_mul hk0.le, one_div_mul_cancel hp.ne', rpow_one]
    rw [rpow_add_one (by positivity)]
    calc _ = z/(p+1)*((z/P₁)^p*(P/z)^p)*(P/z) := by ring
      _ = _ := by rw [a]; field_simp
  have h4 := berezin z hz s
  have h5 : k*z-∑ i ∈ s, eig i ≤ ∑ i ∈ s, max (z-eig i) 0 := by
    calc _ = ∑ i ∈ s, (z-eig i) := by rw [sum_sub_distrib, sum_const, nsmul_eq_mul]
      _ ≤ _ := sum_le_sum fun i _ => le_max_left _ _
  have h6 : z/(p+1)*(z/P₁)^p*(1-D d z) ≤ k*P/(p+1) := by
    rw [← h3]; gcongr
  have h7 : k*(A+p/(p+1)*P) = k*z-k*P/(p+1) := by rw [hz']; field_simp; ring
  linarith

/-- Two fifth-power bounds. -/
theorem two_rpow : (1.319:ℝ) < 2^((2:ℝ)/5) := by
  refine lt_of_pow_lt_pow_left₀ 5 (by positivity) ?_
  rw [← rpow_natCast ((2:ℝ)^((2:ℝ)/5)), ← rpow_mul (by norm_num)]
  norm_num

theorem four_rpow : (4:ℝ)^((2:ℝ)/5) < 1.742 := by
  refine lt_of_pow_lt_pow_left₀ 5 (by norm_num) ?_
  rw [← rpow_natCast ((4:ℝ)^((2:ℝ)/5)), ← rpow_mul (by norm_num)]
  norm_num

theorem four_rpow_lower : (1.741:ℝ) < 4^((2:ℝ)/5) := by
  refine lt_of_pow_lt_pow_left₀ 5 (by positivity) ?_
  rw [← rpow_natCast ((4:ℝ)^((2:ℝ)/5)), ← rpow_mul (by norm_num)]
  norm_num

theorem five_rpow : (5:ℝ)^((2:ℝ)/5) < 1.904 := by
  refine lt_of_pow_lt_pow_left₀ 5 (by norm_num) ?_
  rw [← rpow_natCast ((5:ℝ)^((2:ℝ)/5)), ← rpow_mul (by norm_num)]
  norm_num

theorem fiveP {P₁ : ℝ} (h : P₁^5 = 4^5*(15/8)^4*π^2) : P₁ < 10.46 := by
  by_contra c
  have : (10.46:ℝ)^5 ≤ P₁^5 := pow_le_pow_left₀ (by norm_num) (not_lt.mp c) 5
  nlinarith [pi_lt_d6, pi_gt_d6]

/-- Dimension five, k = 4. The heat test gives `heat` and Hong-Krahn-Szegő gives `hks`. -/
theorem five_four {l₁ l₂ l₃ l₄ lB P₁ : ℝ} (hB : 20.19 < lB)
    (hP : P₁^5 = 4^5*(15/8)^4*π^2) (h23 : l₂ ≤ l₃) (h34 : l₃ ≤ l₄)
    (hks : 2^((2:ℝ)/5)*lB ≤ l₂)
    (heat : (l₁+l₂+l₃+l₄)/4 ≤ lB+5/7*P₁*(4^((2:ℝ)/5)-1) → 9/10*((l₁+l₂+l₃+l₄)/4) < l₁) :
    lB+5/7*P₁*(4^((2:ℝ)/5)-1) < (l₁+l₂+l₃+l₄)/4 := by
  by_contra c
  have h := heat (not_lt.mp c)
  have a : 1.319*lB ≤ l₂ := le_trans (by nlinarith [two_rpow]) hks
  have b : P₁*(4^((2:ℝ)/5)-1) ≤ 10.46*0.742 := by
    have := fiveP hP
    have := four_rpow
    have := four_rpow_lower
    apply mul_le_mul <;> linarith
  have := not_lt.mp c
  nlinarith

/-- Dimension five, k = 5. Faber-Krahn averaged over cones gives `cone`. The volume fraction 1/4
comes from the rational cap certificate, which is not repeated here. -/
theorem five_five {M R lB P₁ : ℝ} (hB : 20.19 < lB)
    (hP : P₁^5 = 4^5*(15/8)^4*π^2)
    (heat : M ≤ lB+5/7*P₁*(5^((2:ℝ)/5)-1) → 9/10*M < R)
    (cone : lB*4^((2:ℝ)/5) ≤ R+181/46*(M-R)) :
    lB+5/7*P₁*(5^((2:ℝ)/5)-1) < M := by
  by_contra c
  have c := not_lt.mp c
  have h := heat c
  have b : P₁*(5^((2:ℝ)/5)-1) ≤ 10.46*0.904 := by
    have := fiveP hP
    have := five_rpow
    have : (1:ℝ) ≤ 5^((2:ℝ)/5) := one_le_rpow (by norm_num) (by norm_num)
    apply mul_le_mul <;> linarith
  have : 1.741*lB ≤ lB*4^((2:ℝ)/5) := by nlinarith [four_rpow_lower]
  nlinarith

/-- Part (c) of the proof in the Riesz paper. The positive root β₀ gives the stated bound. -/
theorem root {d R s b : ℝ} (hd : 0 < d) (hs : 0 < s) (hb : 0 < b)
    (h : R^2*b^2+d*√s*b = 1) : d*√s*b = 2*d/(d+√(d^2+4*R^2/s)) := by
  have hq := sq_sqrt hs.le
  have hr : 0 < √s := sqrt_pos.mpr hs
  have e : √(d^2+4*R^2/s) = 2/(√s*b)-d := by
    have hpos : 0 ≤ 2/(√s*b)-d := by
      rw [sub_nonneg, le_div_iff₀ (by positivity)]
      nlinarith [sq_nonneg (R*b)]
    rw [← sqrt_sq hpos]
    congr 1
    have : 4*R^2/s = 4*R^2/(√s)^2 := by rw [hq]
    rw [this]
    field_simp
    linear_combination 4*h
  rw [e]
  field_simp
  ring

/-- This deficit is larger than d/√((d+1)²+X), which an earlier version used. -/
theorem improves {d X : ℝ} (hd : 0 < d) (hX : 0 ≤ X) :
    d/√((d+1)^2+X) < 2*d/(d+√(d^2+X)) := by
  have a : √(d^2+X) < √((d+1)^2+X) := sqrt_lt_sqrt (by positivity) (by nlinarith)
  have b : d < √((d+1)^2+X) := lt_sqrt_of_sq_lt (by nlinarith)
  rw [div_lt_div_iff₀ (by linarith) (by positivity)]
  nlinarith

end Shift
end

section
/-!
Research notes for Lotfi Hermi. Zeros of Bessel functions from the power series.

For a natural number N put ν = (N-1)/2. `Φ N r` is Γ(ν+1)(2/r)^ν J_ν(r). Its positive zeros are
those of J_ν. For the unit ball in dimension d and angular order ℓ take N = 2ℓ+d-1.
The file proves the differential equation, that zeros are simple and more than 3 apart, two lower
bounds for the first zero, and a bound for the error of a partial sum.
-/
open Real Set Filter Topology
namespace Bessel

/-! ### Entire series -/

noncomputable def E (c : ℕ → ℝ) (z : ℝ) : ℝ := ∑' m, c m*z^m
def sh (c : ℕ → ℝ) (m : ℕ) : ℝ := (m+1)*c (m+1)
def Small (c : ℕ → ℝ) : Prop := ∀ m, |c m| ≤ 1/(m.factorial : ℝ)

theorem Small.shift {c : ℕ → ℝ} (h : Small c) : Small (sh c) := by
  intro m
  have := h (m+1)
  unfold sh
  rw [abs_mul, abs_of_nonneg (by positivity : (0:ℝ) ≤ m+1)]
  rw [Nat.factorial_succ] at this
  push_cast at this
  calc _ ≤ ((m:ℝ)+1)*(1/((m+1)*(m.factorial : ℝ))) := by gcongr
    _ = _ := by field_simp

theorem Small.summable {c : ℕ → ℝ} (h : Small c) (z : ℝ) : Summable fun m => c m*z^m := by
  refine Summable.of_norm_bounded (Real.summable_pow_div_factorial |z|) fun m => ?_
  rw [norm_mul, norm_pow, Real.norm_eq_abs, Real.norm_eq_abs]
  calc _ ≤ 1/(m.factorial : ℝ)*|z|^m := by gcongr; exact h m
    _ = _ := by ring

theorem Small.hasDerivAt {c : ℕ → ℝ} (h : Small c) (z : ℝ) : HasDerivAt (E c) (E (sh c) z) z := by
  set R := |z|+1
  have hR : 0 < R := by positivity
  let u : ℕ → ℝ := fun m => (m:ℝ)*(1/(m.factorial : ℝ))*R^(m-1)
  have hu : Summable u := by
    rw [← summable_nat_add_iff 1]
    refine (Real.summable_pow_div_factorial R).congr fun m => ?_
    simp only [u, Nat.factorial_succ, Nat.add_sub_cancel]
    push_cast; field_simp
  have key := hasDerivAt_tsum_of_isPreconnected (g := fun m y => c m*y^m)
    (g' := fun m y => c m*((m:ℝ)*y^(m-1))) (t := Metric.ball 0 R) (y₀ := 0) (y := z) hu
    Metric.isOpen_ball (convex_ball 0 R).isPreconnected
    (fun m y _ => (hasDerivAt_pow m y).const_mul (c m))
    (fun m y hy => by
      have hy' : |y| ≤ R := by
        rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at hy; exact hy.le
      rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_pow, Nat.abs_cast]
      calc _ ≤ 1/(m.factorial : ℝ)*((m:ℝ)*R^(m-1)) := by gcongr; exact h m
        _ = u m := by simp only [u]; ring)
    (Metric.mem_ball_self hR) (h.summable 0)
    (by rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs]; simp [R])
  refine key.congr_deriv ?_
  have hs : Summable fun m => c m*((m:ℝ)*z^(m-1)) := by
    rw [← summable_nat_add_iff 1]
    refine (h.shift.summable z).congr fun m => ?_
    simp only [sh, Nat.add_sub_cancel]; push_cast; ring
  rw [hs.tsum_eq_zero_add]
  simp only [Nat.cast_zero, zero_mul, mul_zero, zero_add, E, sh, Nat.add_sub_cancel]
  exact tsum_congr fun m => by push_cast; ring

/-! ### The normalized Bessel function -/

/-- Coefficients, by recursion. -/
def co {K : Type*} [Field K] (N : ℕ) : ℕ → K
  | 0 => 1
  | m+1 => -co N m/((2*m+2)*(N+1+2*m))

theorem co_small (N : ℕ) : Small (co N) := by
  intro m
  induction m with
  | zero => simp [co]
  | succ m ih =>
    rw [co, abs_div, abs_neg, abs_of_pos (by positivity : (0:ℝ) < (2*m+2)*(N+1+2*m)),
      Nat.factorial_succ]
    push_cast
    rw [div_le_iff₀ (by positivity)]
    refine ih.trans ?_
    rw [div_mul_eq_mul_div, one_mul, div_le_div_iff₀ (by positivity) (by positivity), one_mul]
    have : (0:ℝ) < m.factorial := by positivity
    have : (m:ℝ)+1 ≤ (2*m+2)*(N+1+2*m) := by nlinarith [Nat.cast_nonneg (α := ℝ) m, Nat.cast_nonneg (α := ℝ) N, mul_nonneg (Nat.cast_nonneg (α := ℝ) m) (Nat.cast_nonneg (α := ℝ) N)]
    nlinarith

noncomputable def φ (N : ℕ) : ℝ → ℝ := E (co N)
noncomputable def φ₁ (N : ℕ) : ℝ → ℝ := E (sh (co N))
noncomputable def φ₂ (N : ℕ) : ℝ → ℝ := E (sh (sh (co N)))

theorem ode_z (N : ℕ) (z : ℝ) : z*φ₂ N z+((N:ℝ)+1)/2*φ₁ N z+φ N z/4 = 0 := by
  have s0 := (co_small N).summable z
  have s1 := (co_small N).shift.summable z
  have s2 := (co_small N).shift.shift.summable z
  have e2 : z*φ₂ N z = ∑' m : ℕ, (m:ℝ)*((m+1)*co N (m+1))*z^m := by
    have h : Summable fun m : ℕ => (m:ℝ)*((m+1)*co N (m+1))*z^m := by
      rw [← summable_nat_add_iff 1]
      refine (s2.mul_left z).congr fun m => ?_
      simp only [sh]; push_cast; ring
    rw [h.tsum_eq_zero_add, φ₂, E, ← tsum_mul_left]
    simp only [Nat.cast_zero, zero_mul, zero_add]
    exact tsum_congr fun m => by simp only [sh]; push_cast; ring
  have h2 : Summable fun m : ℕ => (m:ℝ)*((m+1)*co N (m+1))*z^m := by
    rw [← summable_nat_add_iff 1]
    refine (s2.mul_left z).congr fun m => ?_
    simp only [sh]; push_cast; ring
  rw [e2, φ₁, φ, E, E, ← tsum_mul_left, ← tsum_div_const,
    ← h2.tsum_add (s1.mul_left _), ← (h2.add (s1.mul_left _)).tsum_add (s0.div_const 4)]
  convert tsum_zero with m
  simp only [sh]
  rw [co]
  have : (2*(m:ℝ)+2)*(N+1+2*m) ≠ 0 := by positivity
  field_simp
  ring

noncomputable def Φ (N : ℕ) (r : ℝ) : ℝ := φ N (r^2)
noncomputable def Ψ (N : ℕ) (r : ℝ) : ℝ := 2*r*φ₁ N (r^2)

theorem hasDerivΦ (N : ℕ) (r : ℝ) : HasDerivAt (Φ N) (Ψ N r) r := by
  have := ((co_small N).hasDerivAt (r^2)).comp r (hasDerivAt_pow 2 r)
  refine this.congr_deriv ?_
  simp only [Ψ, φ₁]; push_cast; ring

theorem hasDerivΨ (N : ℕ) {r : ℝ} (hr : r ≠ 0) :
    HasDerivAt (Ψ N) (-(N/r)*Ψ N r-Φ N r) r := by
  have h := ((co_small N).shift.hasDerivAt (r^2)).comp r (hasDerivAt_pow 2 r)
  have := ((hasDerivAt_id r).const_mul 2).mul h
  refine this.congr_deriv ?_
  have o := ode_z N (r^2)
  simp only [Ψ, Φ, id, φ₁, φ₂, Function.comp] at *
  field_simp
  push_cast
  linear_combination 4*o

theorem contΦ (N : ℕ) : Continuous (Φ N) :=
  continuous_iff_continuousAt.mpr fun r => (hasDerivΦ N r).continuousAt
theorem contφ₁ (N : ℕ) : Continuous (φ₁ N) :=
  continuous_iff_continuousAt.mpr fun r => ((co_small N).shift.hasDerivAt r).continuousAt

theorem Φ_zero (N : ℕ) : Φ N 0 = 1 := by
  unfold Φ φ E
  rw [tsum_eq_single 0 fun m hm => by simp [hm]]
  simp [co]

/-! ### Simple zeros -/

theorem simple (N : ℕ) {r : ℝ} (hr : 0 < r) (h : Φ N r = 0) : Ψ N r ≠ 0 := by
  intro h'
  have hd : ∀ x ∈ Ioi (0:ℝ), HasDerivAt (fun x => x^(2*N)*(Ψ N x^2+Φ N x^2))
      (2*N*x^(2*N-1)*Φ N x^2) x := by
    intro x hx
    have hx0 : x ≠ 0 := ne_of_gt hx
    refine ((hasDerivAt_pow (2*N) x).mul (((hasDerivΨ N hx0).pow 2).add
      ((hasDerivΦ N x).pow 2))).congr_deriv ?_
    simp only [Pi.add_apply, Pi.pow_apply]
    rcases Nat.eq_zero_or_pos N with hN | hN
    · subst hN; simp; ring
    · obtain ⟨n, hn⟩ : ∃ n, 2*N = n+1 := ⟨2*N-1, by omega⟩
      have hn' : 2*(N:ℝ) = n+1 := by exact_mod_cast hn
      rw [hn]
      push_cast
      rw [← hn', pow_succ]
      field_simp
      ring
  have mono : MonotoneOn (fun x => x^(2*N)*(Ψ N x^2+Φ N x^2)) (Ioi 0) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioi 0)
      (fun x hx => (hd x hx).continuousAt.continuousWithinAt)
      (fun x hx => (hd x (interior_subset hx)).differentiableAt.differentiableWithinAt) ?_
    intro x hx
    have hx := interior_subset hx
    rw [(hd x hx).deriv]
    have : 0 < x := hx
    positivity
  have zero : ∀ x ∈ Ioo 0 r, Φ N x = 0 := by
    intro x hx
    have := mono hx.1 hr hx.2.le
    simp only [h, h'] at this
    norm_num at this
    have p : 0 < x^(2*N) := pow_pos hx.1 _
    have : Ψ N x^2+Φ N x^2 ≤ 0 := by
      by_contra! c; exact absurd this (not_le.mpr (mul_pos p c))
    nlinarith [sq_nonneg (Ψ N x), sq_nonneg (Φ N x)]
  have lim : Tendsto (Φ N) (𝓝[>] 0) (𝓝 1) := by
    rw [← Φ_zero N]; exact (contΦ N).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
  have lim0 : Tendsto (Φ N) (𝓝[>] 0) (𝓝 0) := by
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [Ioo_mem_nhdsGT hr] with x hx using (zero x hx).symm
  exact one_ne_zero (tendsto_nhds_unique lim lim0)

/-! ### Partial sums -/

def part {K : Type*} [Field K] (N : ℕ) (z : K) (M : ℕ) : K := ∑ m ∈ Finset.range M, co N m*z^m

theorem remainder (N : ℕ) {z : ℝ} (hz : 0 ≤ z) (M : ℕ) (hM : z ≤ (M+1)*(N+1+2*M)) :
    |φ N z-part N z M| ≤ 2*(|co N M| * z^M) := by
  have s := (co_small N).summable z
  have step (i : ℕ) : |co N (M+i)| * z^(M+i) ≤ |co N M| * z^M*(1/2)^i := by
    induction i with
    | zero => simp
    | succ i ih =>
      rw [← add_assoc, co, abs_div, abs_neg,
        abs_of_pos (by positivity : (0:ℝ) < (2*((M+i:ℕ):ℝ)+2)*(N+1+2*((M+i:ℕ):ℝ)))]
      have r : z/((2*((M+i:ℕ):ℝ)+2)*(N+1+2*((M+i:ℕ):ℝ))) ≤ 1/2 := by
        rw [div_le_iff₀ (by positivity)]
        push_cast
        have : ((M:ℝ)+1)*(N+1+2*M) ≤ ((M:ℝ)+i+1)*(N+1+2*(M+i)) := by
          gcongr <;> linarith [Nat.cast_nonneg (α := ℝ) i]
        linarith
      calc _ = |co N (M+i)| * z^(M+i)*(z/((2*((M+i:ℕ):ℝ)+2)*(N+1+2*((M+i:ℕ):ℝ)))) := by
            rw [pow_succ]; ring
        _ ≤ |co N M| * z^M*(1/2)^i*(1/2) := by gcongr
        _ = _ := by rw [pow_succ]; ring
  have g : Summable fun i : ℕ => |co N M| * z^M*(1/2:ℝ)^i :=
    (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _
  have e : φ N z-part N z M = ∑' i, co N (i+M)*z^(i+M) := by
    rw [φ, E, part, ← s.sum_add_tsum_nat_add M]; ring
  rw [e, ← Real.norm_eq_abs]
  refine (tsum_of_norm_bounded (g.hasSum) fun i => ?_).trans (le_of_eq ?_)
  · rw [norm_mul, norm_pow, Real.norm_eq_abs, Real.norm_of_nonneg hz, add_comm i M]
    exact step i
  · rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
    norm_num; ring

/-! ### Lower bounds for zeros -/

theorem two_le {N : ℕ} (hN : 1 ≤ N) {r : ℝ} (hr : 0 < r) (h : Φ N r = 0) : 2 ≤ r := by
  by_contra! c
  set z := r^2 with hz
  have z0 : 0 < z := by positivity
  have z4 : z < 4 := by nlinarith
  have n1 : (1:ℝ) ≤ N := by exact_mod_cast hN
  have R := remainder N z0.le 3 (by push_cast; nlinarith)
  have h : φ N z = 0 := h
  rw [h] at R
  have R := (abs_le.mp R).1
  have e : part N z 3 = 1-z/(2*(N+1))+z^2/(8*(N+1)*(N+3)) := by
    simp only [part, Finset.sum_range_succ, Finset.sum_range_zero, co]
    push_cast; field_simp; ring
  have e3 : |(co N 3 : ℝ)| = 1/(48*(N+1)*(N+3)*(N+5)) := by
    have : (co N 3 : ℝ) = -(1/(48*(N+1)*(N+3)*(N+5))) := by
      simp only [co]; push_cast; field_simp; ring
    rw [this, abs_neg, abs_of_pos (by positivity)]
  rw [e, e3] at R
  have a : z/(2*((N:ℝ)+1)) < 1 := by rw [div_lt_one (by positivity)]; linarith
  have b : 2*(1/(48*((N:ℝ)+1)*(N+3)*(N+5))*z^3) ≤ z^2/(8*(N+1)*(N+3)) := by
    rw [show 2*(1/(48*((N:ℝ)+1)*(N+3)*(N+5))*z^3) = z^2/(8*(N+1)*(N+3))*(z/(3*(N+5))) by
      field_simp; ring]
    refine mul_le_of_le_one_right (by positivity) ?_
    rw [div_le_one (by positivity)]; linarith
  linarith

/-- The derivative identity behind both comparisons. -/
theorem picone (N : ℕ) (y : ℝ → ℝ) (y' : ℝ) {r : ℝ} (hr : 0 < r) (hy : HasDerivAt y y' r) :
    HasDerivAt (fun r => r^N*(Φ N r*Ψ N r+N/2*Φ N r^2/r-y r*Φ N r^2))
      (r^N*((Ψ N r+N/2*Φ N r/r-y r*Φ N r)^2+(N*(N-2)/(4*r^2)-1-y'-y r^2)*Φ N r^2)) r := by
  have hr0 := hr.ne'
  have a := hasDerivΦ N r
  have b := hasDerivΨ N hr0
  have h := (hasDerivAt_pow N r).mul (((a.mul b).add
    (((a.pow 2).const_mul ((N:ℝ)/2)).div (hasDerivAt_id r) hr0)).sub (hy.mul (a.pow 2)))
  refine h.congr_deriv ?_
  simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.div_apply, Pi.pow_apply, id]
  rcases Nat.eq_zero_or_pos N with hN | hN
  · subst hN; simp; ring
  · obtain ⟨n, rfl⟩ : ∃ n, N = n+1 := ⟨N-1, by omega⟩
    rw [Nat.add_sub_cancel, pow_succ]
    push_cast
    field_simp
    ring

theorem order_le {N : ℕ} (hN : 1 ≤ N) {r : ℝ} (hr : 0 < r) (h : Φ N r = 0) :
    (N:ℝ)*(N-2) ≤ 4*r^2 := by
  by_contra! c
  set g := fun r => r^N*(Φ N r*Ψ N r+N/2*Φ N r^2/r-0*Φ N r^2) with hg
  have hd (x : ℝ) (hx : 0 < x) := picone N (fun _ => 0) 0 hx (hasDerivAt_const x 0)
  have mono : MonotoneOn g (Ioc 0 r) := by
    refine monotoneOn_of_deriv_nonneg (convex_Ioc 0 r)
      (fun x hx => (hd x hx.1).continuousAt.continuousWithinAt)
      (fun x hx => (hd x (interior_subset hx).1).differentiableAt.differentiableWithinAt) ?_
    intro x hx
    have hx := interior_subset hx
    rw [(hd x hx.1).deriv]
    have x0 := hx.1
    have : 0 ≤ (N:ℝ)*(N-2)/(4*x^2)-1-0-0^2 := by
      have : 1 ≤ (N:ℝ)*(N-2)/(4*x^2) := by
        rw [le_div_iff₀ (by positivity)]
        nlinarith [hx.2]
      linarith
    positivity
  have n1 : (1:ℝ) ≤ N := by exact_mod_cast hN
  have pos : ∀ᶠ x in 𝓝[>] (0:ℝ), 0 < Φ N x*(2*x^2*φ₁ N (x^2)+N/2*Φ N x) := by
    have hc : Continuous fun x => Φ N x*(2*x^2*φ₁ N (x^2)+N/2*Φ N x) := by
      have := contΦ N; have := contφ₁ N; fun_prop
    refine (hc.continuousAt.eventually (lt_mem_nhds ?_)).filter_mono nhdsWithin_le_nhds
    simp only [Φ_zero]; norm_num; linarith
  obtain ⟨x, hx1, hx2⟩ := (pos.and (Ioo_mem_nhdsGT hr)).exists
  have m := mono ⟨hx2.1, hx2.2.le⟩ ⟨hr, le_rfl⟩ hx2.2.le
  have gr : g r = 0 := by simp [hg, h]
  have gx : g x = x^N/x*(Φ N x*(2*x^2*φ₁ N (x^2)+N/2*Φ N x)) := by
    have := hx2.1.ne'
    simp only [hg, Ψ]; field_simp; ring
  rw [gr, gx] at m
  have := mul_pos (div_pos (pow_pos hx2.1 N) hx2.1) hx1
  linarith

/-! ### Spacing -/

theorem gap {N : ℕ} (hN : 1 ≤ N) {a b : ℝ} (ha : 0 < a) (hab : a < b) (h3 : b-a ≤ 3)
    (za : Φ N a = 0) (zb : Φ N b = 0) : False := by
  have a2 := two_le hN ha za
  have p := pi_gt_d6
  set θ := fun r : ℝ => 1.04*(r-a)+0.01 with hθ
  have θ0 (r : ℝ) (hr : r ∈ Icc a b) : 0 < sin (θ r) :=
    sin_pos_of_pos_of_lt_pi (by simp only [hθ]; nlinarith [hr.1])
      (by simp only [hθ]; nlinarith [hr.2])
  have hy (r : ℝ) (hr : r ∈ Icc a b) :
      HasDerivAt (fun r => 1.04*cos (θ r)/sin (θ r)) (-1.04^2-(1.04*cos (θ r)/sin (θ r))^2) r := by
    have t : HasDerivAt θ 1.04 r := by
      exact ((((hasDerivAt_id r).sub_const a).const_mul 1.04).add_const 0.01).congr_deriv (by norm_num)
    have s0 := (θ0 r hr).ne'
    refine ((t.cos.const_mul 1.04).div t.sin s0).congr_deriv ?_
    field_simp
    try ring
  set y := fun r => 1.04*cos (θ r)/sin (θ r)
  set g := fun r => r^N*(Φ N r*Ψ N r+N/2*Φ N r^2/r-y r*Φ N r^2) with hg
  have hd (r : ℝ) (hr : r ∈ Icc a b) := picone N y _ (by linarith [hr.1] : 0 < r) (hy r hr)
  have n1 : (1:ℝ) ≤ N := by exact_mod_cast hN
  have coef (r : ℝ) (hr : r ∈ Icc a b) :
      0 < (N:ℝ)*(N-2)/(4*r^2)-1-(-1.04^2-(1.04*cos (θ r)/sin (θ r))^2)-y r^2 := by
    have r2 : 2 ≤ r := a2.trans hr.1
    have : -1/16 ≤ (N:ℝ)*(N-2)/(4*r^2) := by
      rw [div_le_div_iff₀ (by norm_num) (by positivity)]
      nlinarith [sq_nonneg ((N:ℝ)-1)]
    simp only [y]
    norm_num at this ⊢
    linarith
  have mono : MonotoneOn g (Icc a b) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc a b)
      (fun x hx => (hd x hx).continuousAt.continuousWithinAt)
      (fun x hx => (hd x (interior_subset hx)).differentiableAt.differentiableWithinAt) ?_
    intro x hx
    have hx := interior_subset hx
    rw [(hd x hx).deriv]
    have := (coef x hx).le
    have : 0 < x := by linarith [hx.1]
    positivity
  have ga : g a = 0 := by simp [hg, za]
  have gb : g b = 0 := by simp [hg, zb]
  have g0 : ∀ x ∈ Icc a b, g x = 0 := fun x hx => le_antisymm
    (gb ▸ mono hx ⟨hab.le, le_rfl⟩ hx.2) (ga ▸ mono ⟨le_rfl, hab.le⟩ hx hx.1)
  have Φ0 : ∀ x ∈ Ioo a b, Φ N x = 0 := by
    intro x hx
    have hx' := Ioo_subset_Icc_self hx
    have e : g =ᶠ[𝓝 x] fun _ => 0 := by
      filter_upwards [Ioo_mem_nhds hx.1 hx.2] with w hw using g0 w (Ioo_subset_Icc_self hw)
    have u := (hd x hx').unique ((hasDerivAt_const x (0:ℝ)).congr_of_eventuallyEq e)
    have x0 : 0 < x := by linarith [hx.1]
    have c := coef x hx'
    have p := pow_pos x0 N
    have := (mul_eq_zero.mp u).resolve_left p.ne'
    have s := sq_nonneg (Ψ N x+N/2*Φ N x/x-y x*Φ N x)
    have : Φ N x^2 = 0 := by
      have q := mul_nonneg c.le (sq_nonneg (Φ N x))
      have : ((N:ℝ)*(N-2)/(4*x^2)-1-(-1.04^2-(1.04*cos (θ x)/sin (θ x))^2)-y x^2)*Φ N x^2 = 0 := by
        linarith
      exact (mul_eq_zero.mp this).resolve_left c.ne'
    exact pow_eq_zero_iff two_ne_zero |>.mp this
  have hm : (a+b)/2 ∈ Ioo a b := ⟨by linarith, by linarith⟩
  have e : Φ N =ᶠ[𝓝 ((a+b)/2)] fun _ => 0 := by
    filter_upwards [Ioo_mem_nhds hm.1 hm.2] with w hw using Φ0 w hw
  exact simple N (by linarith) (Φ0 _ hm)
    ((hasDerivΦ N _).unique ((hasDerivAt_const _ (0:ℝ)).congr_of_eventuallyEq e))

/-- Equal signs at the ends of an interval of length at most 3 exclude zeros inside. -/
theorem no_zero {N : ℕ} (hN : 1 ≤ N) {a b r : ℝ} (ha : 0 < a) (h3 : b-a ≤ 3)
    (sgn : 0 < Φ N a*Φ N b) (hr : r ∈ Icc a b) : Φ N r ≠ 0 := by
  intro z
  have r0 : 0 < r := by linarith [hr.1]
  have hra : a < r := lt_of_le_of_ne hr.1 (by rintro rfl; rw [z] at sgn; simp at sgn)
  have hrb : r < b := lt_of_le_of_ne hr.2 (by rintro rfl; rw [z] at sgn; simp at sgn)
  have only : ∀ x ∈ Icc a b, Φ N x = 0 → x = r := by
    intro x hx hz
    rcases lt_trichotomy x r with h | h | h
    · exact (gap hN (by linarith [hx.1]) h (by linarith [hx.1, hr.2]) hz z).elim
    · exact h
    · exact (gap hN r0 h (by linarith [hx.2, hr.1]) z hz).elim
  -- the sign is constant on each side
  have side : ∀ (u v : ℝ), u ≤ v → Icc u v ⊆ Icc a b → r ∉ Icc u v → 0 < Φ N u*Φ N v := by
    intro u v huv hs hrn
    by_contra! c
    have iv := intermediate_value_uIcc (a := u) (b := v) (contΦ N).continuousOn
    have : (0:ℝ) ∈ uIcc (Φ N u) (Φ N v) := by
      rw [mem_uIcc]
      rcases le_total (Φ N u) 0 with h | h
      · rcases le_total 0 (Φ N v) with h' | h'
        · exact Or.inl ⟨h, h'⟩
        · rcases mul_nonneg_of_nonpos_of_nonpos h h' |>.antisymm c |> fun e =>
            mul_eq_zero.mp e.symm with e | e
          · exact Or.inr ⟨h', e.ge⟩
          · exact Or.inl ⟨h, e.ge⟩
      · rcases le_total (Φ N v) 0 with h' | h'
        · exact Or.inr ⟨h', h⟩
        · rcases mul_nonneg h h' |>.antisymm c |> fun e => mul_eq_zero.mp e.symm with e | e
          · exact Or.inl ⟨e.le, h'⟩
          · exact Or.inr ⟨e.le, h⟩
    obtain ⟨x, hx, hx0⟩ := iv this
    rw [uIcc_of_le huv] at hx
    exact hrn (only x (hs hx) hx0 ▸ hx)
  have near : ∀ᶠ x in 𝓝 r, 0 ≤ Φ N a*Φ N x := by
    filter_upwards [Ioo_mem_nhds hra hrb] with x hx
    rcases lt_trichotomy x r with h | h | h
    · exact (side a x hx.1.le (Icc_subset_Icc le_rfl hx.2.le) fun q => by linarith [q.2]).le
    · rw [h, z, mul_zero]
    · have q := side x b hx.2.le (Icc_subset_Icc hx.1.le le_rfl) fun q => by linarith [q.1]
      have : 0 < (Φ N a*Φ N b)*(Φ N x*Φ N b) := mul_pos sgn q
      have b0 : 0 < Φ N b^2 := by
        have : Φ N b ≠ 0 := by rintro e; rw [e] at sgn; simp at sgn
        positivity
      nlinarith
  have lm : IsLocalMin (fun x => Φ N a*Φ N x) r := by
    filter_upwards [near] with x hx
    simpa [z] using hx
  have := lm.hasDerivAt_eq_zero ((hasDerivΦ N r).const_mul (Φ N a))
  rcases mul_eq_zero.mp this with h | h
  · rw [h] at sgn; simp at sgn
  · exact simple N r0 z h

end Bessel
end

section
/-! ### Sums over zeros -/
open Real Set Filter Topology
open scoped ENNReal
namespace Bessel

/-- Positive zeros at or beyond x. -/
def Z (N : ℕ) (x : ℝ) : Set ℝ := {r | 0 < r ∧ x ≤ r ∧ Φ N r = 0}
noncomputable def g (t r : ℝ) : ℝ≥0∞ := ENNReal.ofReal (exp (-t*r^2))
/-- Partial heat trace of one angular order. -/
noncomputable def S (N : ℕ) (t x : ℝ) : ℝ≥0∞ := ∑' r : Z N x, g t r

theorem g_anti {t : ℝ} (ht : 0 ≤ t) {a b : ℝ} (ha : 0 ≤ a) (h : a ≤ b) : g t b ≤ g t a := by
  unfold g; gcongr ENNReal.ofReal (exp ?_); nlinarith [mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ha h 2) ht]

theorem S_mono (N : ℕ) (t : ℝ) {a b : ℝ} (h : Z N a ⊆ Z N b) : S N t a ≤ S N t b :=
  ENNReal.tsum_mono_subtype (g t) h

theorem S_same {N : ℕ} (hN : 1 ≤ N) (t : ℝ) {a b : ℝ} (ha : 0 < a) (h3 : b-a ≤ 3)
    (sgn : 0 < Φ N a*Φ N b) : S N t a ≤ S N t b := by
  refine S_mono N t fun r hr => ⟨hr.1, ?_, hr.2.2⟩
  by_contra! c
  exact no_zero hN ha h3 sgn ⟨hr.2.1, c.le⟩ hr.2.2

theorem S_change {N : ℕ} (hN : 1 ≤ N) {t : ℝ} (ht : 0 ≤ t) {a b : ℝ} (ha : 0 < a)
    (h3 : b-a ≤ 3) : S N t a ≤ g t a+S N t b := by
  by_cases h : ∃ r ∈ Z N a, r < b
  · obtain ⟨r, hr, hrb⟩ := h
    have sub : Z N a ⊆ {r} ∪ Z N b := by
      intro x hx
      by_cases c : b ≤ x
      · exact Or.inr ⟨hx.1, c, hx.2.2⟩
      · push Not at c
        left
        rcases lt_trichotomy x r with u | u | u
        · exact (gap hN hx.1 u (by linarith [hx.2.1]) hx.2.2 hr.2.2).elim
        · exact u
        · exact (gap hN hr.1 u (by linarith [hr.2.1]) hr.2.2 hx.2.2).elim
    calc S N t a ≤ ∑' x : ({r} ∪ Z N b : Set ℝ), g t x := ENNReal.tsum_mono_subtype (g t) sub
      _ ≤ ∑' x : ({r} : Set ℝ), g t x+∑' x : Z N b, g t x := ENNReal.tsum_union_le (g t) _ _
      _ ≤ _ := by
        rw [tsum_singleton]
        exact add_le_add (g_anti ht ha.le hr.2.1) le_rfl
  · push Not at h
    refine (S_mono N t fun r hr => ⟨hr.1, h r hr, hr.2.2⟩).trans ?_
    exact le_add_self

theorem S_tail {N : ℕ} (hN : 1 ≤ N) {t : ℝ} {x : ℝ} (hx : 0 < x) (h : 1 ≤ 6*t*x) :
    S N t x ≤ 2*g t x := by
  have ht : 0 ≤ t := by by_contra! c; nlinarith
  let i : Z N x → ℕ := fun r => ⌊((r:ℝ)-x)/3⌋₊
  have low (r : Z N x) : x+3*(i r) ≤ r := by
    have := Nat.floor_le (div_nonneg (sub_nonneg.mpr r.2.2.1) (by norm_num : (0:ℝ) ≤ 3))
    simp only [i]; linarith
  have up (r : Z N x) : (r:ℝ) < x+3*(i r)+3 := by
    have := Nat.lt_floor_add_one (((r:ℝ)-x)/3)
    simp only [i]; linarith
  have inj : Function.Injective i := by
    intro r s hrs
    have a := low r; have b := up r; have c := low s; have d := up s
    rw [hrs] at a b
    rcases lt_trichotomy (r:ℝ) s with u | u | u
    · exact (gap hN r.2.1 u (by linarith) r.2.2.2 s.2.2.2).elim
    · exact Subtype.ext u
    · exact (gap hN s.2.1 u (by linarith) s.2.2.2 r.2.2.2).elim
  have e1 : exp (-1) ≤ 1/2 := by
    rw [exp_neg, one_div, inv_le_inv₀ (exp_pos 1) (by norm_num)]; linarith [exp_one_gt_d9]
  have term (n : ℕ) : g t (x+3*n) ≤ g t x*(2⁻¹)^n := by
    unfold g
    have two : (2⁻¹ : ℝ≥0∞) = ENNReal.ofReal (1/2) := by
      rw [one_div, ENNReal.ofReal_inv_of_pos (by norm_num)]; norm_num
    rw [two, ← ENNReal.ofReal_pow (by norm_num), ← ENNReal.ofReal_mul (exp_pos _).le]
    apply ENNReal.ofReal_le_ofReal
    calc exp (-t*(x+3*n)^2) ≤ exp (-t*x^2+n*(-1)) := by
          apply exp_le_exp.mpr
          have : (n:ℝ)*1 ≤ n*(6*t*x) := by gcongr
          nlinarith [mul_nonneg ht (sq_nonneg (3*(n:ℝ)))]
      _ = exp (-t*x^2)*exp (-1)^n := by rw [exp_add, exp_nat_mul]
      _ ≤ _ := by gcongr
  calc S N t x ≤ ∑' r : Z N x, g t (x+3*(i r)) :=
        ENNReal.tsum_le_tsum fun r => g_anti ht (by positivity) (low r)
    _ ≤ ∑' n : ℕ, g t (x+3*n) := ENNReal.tsum_comp_le_tsum_of_injective inj fun n => g t (x+3*n)
    _ ≤ ∑' n : ℕ, g t x*(2⁻¹)^n := ENNReal.tsum_le_tsum term
    _ = 2*g t x := by
      rw [ENNReal.tsum_mul_left, ENNReal.tsum_geometric, ENNReal.one_sub_inv_two, inv_inv, mul_comm]

theorem S_start {N : ℕ} (hN : 1 ≤ N) (t : ℝ) {x : ℝ}
    (hx : x ≤ 2 ∨ (0 ≤ x ∧ 4*x^2 ≤ N*(N-2))) : S N t 0 ≤ S N t x := by
  refine S_mono N t fun r hr => ⟨hr.1, ?_, hr.2.2⟩
  rcases hx with h | ⟨h0, h⟩
  · exact h.trans (two_le hN hr.1 hr.2.2)
  · exact le_of_pow_le_pow_left₀ two_ne_zero hr.1.le (by linarith [order_le hN hr.1 hr.2.2])

/-! ### Certified signs -/

/-- State after m steps: (term m, sum of the terms before m). -/
def run (N : ℕ) (z : ℚ) : ℕ → ℕ → ℚ → ℚ → ℚ×ℚ
  | 0, _, a, s => (a, s)
  | n+1, m, a, s => run N z n (m+1) (-a*z/((2*m+2)*(N+1+2*m))) (s+a)

theorem run_eq (N : ℕ) (z : ℚ) (n m : ℕ) :
    run N z n m (co N m*z^m) (part N z m) = (co N (m+n)*z^(m+n), part N z (m+n)) := by
  induction n generalizing m with
  | zero => rfl
  | succ n ih =>
    rw [run]
    have h1 : -(co N m*z^m)*z/((2*m+2)*(N+1+2*m)) = co N (m+1)*z^(m+1) := by
      rw [co, pow_succ]; ring
    have h2 : part N z m+co N m*z^m = part N z (m+1) := by
      rw [part, part, Finset.sum_range_succ]
    rw [h1, h2, ih (m+1), show m+1+n = m+(n+1) by ring]

/-- 1 or -1 if the sign of Φ N x is certified with M terms, else 0. -/
def sg (N : ℕ) (M : ℕ) (x : ℚ) : ℤ :=
  if x^2 ≤ (M+1)*(N+1+2*M) then
    let p := run N (x^2) M 0 1 0
    if 2*|p.1| < p.2 then 1 else if p.2 < -(2*|p.1|) then -1 else 0
  else 0

theorem co_cast (N m : ℕ) : ((co N m : ℚ) : ℝ) = co N m := by
  induction m with
  | zero => simp [co]
  | succ m ih => simp only [co]; push_cast; rw [ih]

theorem sg_spec (N M : ℕ) (x : ℚ) :
    (sg N M x = 1 → 0 < Φ N x) ∧ (sg N M x = -1 → Φ N x < 0) := by
  have r0 := run_eq N (x^2) M 0
  simp only [co, pow_zero, mul_one, part, Finset.range_zero, Finset.sum_empty, zero_add] at r0
  unfold sg
  split_ifs with h
  swap; · constructor <;> intro h <;> simp at h
  rw [r0]
  have hz : ((x:ℝ))^2 ≤ (M+1)*(N+1+2*M) := by exact_mod_cast h
  have R := remainder N (sq_nonneg (x:ℝ)) M hz
  have c1 : ((part N (x^2) M : ℚ) : ℝ) = part N ((x:ℝ)^2) M := by
    simp only [part]; push_cast; exact Finset.sum_congr rfl fun m _ => by rw [co_cast]
  have c2 : ((|co N M*(x^2)^M| : ℚ) : ℝ) = |(co N M : ℝ)| * ((x:ℝ)^2)^M := by
    push_cast; rw [co_cast, abs_mul, abs_of_nonneg (by positivity : 0 ≤ ((x:ℝ)^2)^M)]
  have R' := abs_le.mp R
  change φ N ((x:ℝ)^2)-_ ≥ _ ∧ _ at R'
  rw [← c1, ← c2] at R'
  change (_ → 0 < φ N ((x:ℝ)^2)) ∧ (_ → φ N ((x:ℝ)^2) < 0)
  simp only [part] at R' ⊢
  split_ifs with u v
  · refine ⟨fun _ => ?_, fun h => by simp at h⟩
    have u' := (Rat.cast_lt (K := ℝ)).mpr u
    rw [Rat.cast_mul, Rat.cast_ofNat] at u'
    linarith [R'.1]
  · refine ⟨fun h => by simp at h, fun _ => ?_⟩
    have v' := (Rat.cast_lt (K := ℝ)).mpr v
    rw [Rat.cast_neg, Rat.cast_mul, Rat.cast_ofNat] at v'
    linarith [R'.2]
  · constructor <;> intro h <;> simp at h

/-- Walk along nodes. The result lists the left ends of the cells that may contain a zero. -/
def walk (N M : ℕ) : ℚ → ℤ → List ℚ → List ℚ
  | _, _, [] => []
  | a, s, b :: l =>
    let s' := sg N M b
    if s*s' = 1 then walk N M b s' l else a :: walk N M b s' l

def steps : ℚ → List ℚ → Bool
  | _, [] => true
  | a, b :: l => decide (a ≤ b ∧ b-a ≤ 3) && steps b l

noncomputable def sum (t : ℝ) (l : List ℚ) : ℝ≥0∞ := (l.map (fun x : ℚ => g t ((x : ℚ) : ℝ))).sum

theorem walk_spec {N : ℕ} (hN : 1 ≤ N) (M : ℕ) {t : ℝ} (ht : 0 ≤ t) (l : List ℚ) :
    ∀ (a : ℚ) (s : ℤ), 0 < a → s = sg N M a → steps a l = true →
      S N t a ≤ sum t (walk N M a s l)+S N t ((l.getLast?.getD a : ℚ) : ℝ) := by
  induction l with
  | nil => intro a s _ _ _; simp [walk, sum]
  | cons b l ih =>
    intro a s ha hs hst
    simp only [steps, Bool.and_eq_true, decide_eq_true_eq] at hst
    obtain ⟨⟨h1, h2⟩, h3⟩ := hst
    have hb : 0 < b := lt_of_lt_of_le ha h1
    have ih := ih b (sg N M b) hb rfl h3
    have ha' : (0:ℝ) < a := by exact_mod_cast ha
    have h2' : (b:ℝ)-a ≤ 3 := by exact_mod_cast h2
    have last : ((b :: l).getLast?.getD a) = l.getLast?.getD b := by
      rw [List.getLast?_cons]; rfl
    rw [last]
    simp only [walk]
    split_ifs with c
    · refine le_trans (S_same hN t ha' h2' ?_) ih
      obtain ⟨p1, p2⟩ := sg_spec N M a
      obtain ⟨q1, q2⟩ := sg_spec N M b
      rw [hs] at c
      rcases Int.eq_one_or_neg_one_of_mul_eq_one' c with ⟨u, v⟩ | ⟨u, v⟩
      · exact mul_pos (p1 u) (q1 v)
      · exact mul_pos_of_neg_of_neg (p2 u) (q2 v)
    · refine (S_change hN ht ha' h2').trans ?_
      simp only [sum, List.map_cons, List.sum_cons, add_assoc] at ih ⊢
      gcongr

end Bessel
end

section
/-! ### A lower bound for the heat trace from the monotonicity of the second Riesz mean -/
open Real Set Filter Topology MeasureTheory
open scoped ENNReal
namespace HeatTest

theorem integral_exp {x : ℝ} (hx : 0 < x) (a : ℝ) {i : ℕ} (hi : 1 ≤ i) :
    ∫⁻ v, ENNReal.ofReal (exp (-x*v)*(max (v-a) 0)^i) =
      ENNReal.ofReal (exp (-x*a)*(i.factorial/x^(i+1))) := by
  have e : (fun v => ENNReal.ofReal (exp (-x*v)*(max (v-a) 0)^i)) =
      fun v => (fun w => ENNReal.ofReal (exp (-x*a)*(exp (-x*w)*(max w 0)^i))) (v-a) := by
    ext v; congr 1
    rw [← mul_assoc, ← exp_add]; congr 2; ring
  rw [e, lintegral_sub_right_eq_self (fun w => ENNReal.ofReal (exp (-x*a)*(exp (-x*w)*(max w 0)^i))) a]
  have m : Measurable fun w : ℝ => ENNReal.ofReal (exp (-x*w)*(max w 0)^i) := by fun_prop
  simp_rw [ENNReal.ofReal_mul (exp_pos (-x*a)).le]
  rw [lintegral_const_mul _ m]
  congr 1
  have s : ∫⁻ w : ℝ, ENNReal.ofReal (exp (-x*w)*(max w 0)^i) =
      ∫⁻ w in Ioi (0:ℝ), ENNReal.ofReal (w^((i:ℝ)+1-1)*exp (-(x*w))) := by
    rw [← lintegral_indicator measurableSet_Ioi]
    apply lintegral_congr
    intro w
    by_cases h : 0 < w
    · rw [indicator_of_mem (mem_Ioi.mpr h), max_eq_left h.le, add_sub_cancel_right, rpow_natCast,
        neg_mul, mul_comm]
    · rw [indicator_of_notMem (by simpa using h), max_eq_right (not_lt.mp h), zero_pow (by omega)]
      simp
  rw [s, ← ofReal_integral_eq_lintegral_ofReal]
  · rw [Real.integral_rpow_mul_exp_neg_mul_Ioi (by positivity) hx, Real.Gamma_nat_eq_factorial]
    congr 1
    rw [show ((i:ℝ)+1) = ((i+1:ℕ):ℝ) by push_cast; ring, rpow_natCast, one_div, inv_pow]
    ring
  · have := Real.GammaIntegral_convergent (s := (i:ℝ)+1) (by positivity)
    have h := (integrableOn_Ioi_comp_mul_left_iff (fun u => exp (-u)*u^((i:ℝ)+1-1)) 0 hx).mpr
      (by simpa using this)
    refine (h.const_mul (1/x^(i:ℝ))).congr ?_
    filter_upwards [ae_restrict_mem measurableSet_Ioi] with w hw
    have hw : 0 < w := hw
    simp only [add_sub_cancel_right]
    rw [mul_rpow hx.le hw.le]
    have : x^(i:ℝ) ≠ 0 := (rpow_pos_of_pos hx _).ne'
    field_simp
  · filter_upwards [ae_restrict_mem measurableSet_Ioi] with w hw
    have hw : 0 < w := hw
    positivity

noncomputable def R₂ (eig : ℕ → ℝ) (z : ℝ) : ℝ := ∑' i, (max (z-eig i) 0)^2

theorem fin_supp {eig : ℕ → ℝ} (growth : Tendsto eig atTop atTop) (z : ℝ) :
    Summable fun i => (max (z-eig i) 0)^2 := by
  obtain ⟨N, hN⟩ := eventually_atTop.1 (growth.eventually (eventually_ge_atTop z))
  apply summable_of_ne_finset_zero (s := Finset.range N)
  intro i hi
  rw [Finset.mem_range, not_lt] at hi
  rw [max_eq_right (sub_nonpos.mpr (hN i hi))]; norm_num

theorem jensen (eig : ℕ → ℝ) (s : Finset ℕ) (hs : 0 < s.card) {M : ℝ}
    (hM : ∑ i ∈ s, eig i = s.card*M) (z : ℝ) :
    s.card*(max (z-M) 0)^2 ≤ ∑ i ∈ s, (max (z-eig i) 0)^2 := by
  have k : (0:ℝ) < s.card := by exact_mod_cast hs
  have a : s.card*(z-M) ≤ ∑ i ∈ s, max (z-eig i) 0 := by
    calc _ = ∑ i ∈ s, (z-eig i) := by
          rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, hM]; ring
      _ ≤ _ := Finset.sum_le_sum fun i _ => le_max_left _ _
  have b : 0 ≤ ∑ i ∈ s, max (z-eig i) 0 := Finset.sum_nonneg fun i _ => le_max_right _ _
  have c := sq_sum_le_card_mul_sum_sq (s := s) (f := fun i => max (z-eig i) 0)
  have d : s.card*max (z-M) 0 ≤ ∑ i ∈ s, max (z-eig i) 0 := by
    rcases le_total 0 (z-M) with h | h
    · rwa [max_eq_left h]
    · rwa [max_eq_right h, mul_zero]
  have e := pow_le_pow_left₀ (by positivity) d 2
  have := e.trans c
  rw [mul_pow, pow_two (s.card:ℝ), mul_assoc] at this
  exact le_of_mul_le_mul_left this k

/-- The scalar function of the heat test, for the list with one entry k-(k-1)y and k-1 entries y.
For y = 1 it is k times the function F(x) of the paper, with the incomplete gamma function
bounded below by finitely many terms. -/
noncomputable def F (k y s x : ℝ) (n : ℕ) (c : ℕ → ℝ) : ℝ :=
  exp (-x*(k-(k-1)*y))+(k-1)*exp (-x*y)+
    k*(exp (-x*s)*∑ i ∈ Finset.Icc 2 n, c i*(i.factorial/(2*x^(i-2))))

noncomputable def G (k y v : ℝ) : ℝ := (max (v-(k-(k-1)*y)) 0)^2+(k-1)*(max (v-y) 0)^2

theorem lintegral_G {k y s x : ℝ} (hk : 1 ≤ k) (hx : 0 < x) (n : ℕ) {c : ℕ → ℝ} (hc : ∀ i, 0 ≤ c i) :
    ∫⁻ v, ENNReal.ofReal (exp (-x*v)*(G k y v+k*∑ i ∈ Finset.Icc 2 n, c i*(max (v-s) 0)^i)) =
      ENNReal.ofReal (F k y s x n c*(2/x^3)) := by
  have k1 : 0 ≤ k-1 := by linarith
  have k0 : 0 ≤ k := by linarith
  have e : ∀ v, ENNReal.ofReal (exp (-x*v)*(G k y v+k*∑ i ∈ Finset.Icc 2 n, c i*(max (v-s) 0)^i)) =
      ENNReal.ofReal (exp (-x*v)*(max (v-(k-(k-1)*y)) 0)^2)+
      (ENNReal.ofReal (k-1)*ENNReal.ofReal (exp (-x*v)*(max (v-y) 0)^2)+
        ∑ i ∈ Finset.Icc 2 n, ENNReal.ofReal (k*c i)*ENNReal.ofReal (exp (-x*v)*(max (v-s) 0)^i)) := by
    intro v
    have : ∀ i ∈ Finset.Icc 2 n, ENNReal.ofReal (k*c i)*ENNReal.ofReal (exp (-x*v)*(max (v-s) 0)^i) =
        ENNReal.ofReal (k*c i*(exp (-x*v)*(max (v-s) 0)^i)) := fun i _ =>
      (ENNReal.ofReal_mul (mul_nonneg k0 (hc i))).symm
    have nn : ∀ i ∈ Finset.Icc 2 n, 0 ≤ k*c i*(exp (-x*v)*(max (v-s) 0)^i) := fun i _ =>
      mul_nonneg (mul_nonneg k0 (hc i)) (by positivity)
    rw [Finset.sum_congr rfl this, ← ENNReal.ofReal_sum_of_nonneg nn, ← ENNReal.ofReal_mul k1,
      ← ENNReal.ofReal_add (by positivity) (Finset.sum_nonneg nn),
      ← ENNReal.ofReal_add (by positivity) (add_nonneg (by positivity) (Finset.sum_nonneg nn))]
    congr 1
    rw [G, Finset.mul_sum, mul_add, mul_add, Finset.mul_sum, add_assoc]
    congr 2
    · ring
    · exact Finset.sum_congr rfl fun i _ => by ring
  simp_rw [e]
  rw [lintegral_add_left (by fun_prop), lintegral_add_left (by fun_prop),
    lintegral_const_mul _ (by fun_prop), lintegral_finsetSum _ (fun i _ => by fun_prop),
    integral_exp hx _ (by norm_num), integral_exp hx _ (by norm_num)]
  have : ∀ i ∈ Finset.Icc 2 n, ∫⁻ v, ENNReal.ofReal (k*c i)*ENNReal.ofReal
      (exp (-x*v)*(max (v-s) 0)^i) = ENNReal.ofReal (k*c i*(exp (-x*s)*(i.factorial/x^(i+1)))) := by
    intro i hi
    rw [lintegral_const_mul _ (by fun_prop), integral_exp hx s
      (by have := (Finset.mem_Icc.mp hi).1; omega), ← ENNReal.ofReal_mul (mul_nonneg k0 (hc i))]
  have nn : ∀ i ∈ Finset.Icc 2 n, 0 ≤ k*c i*(exp (-x*s)*(i.factorial/x^(i+1))) := fun i _ =>
    mul_nonneg (mul_nonneg k0 (hc i)) (by positivity)
  rw [Finset.sum_congr rfl this, ← ENNReal.ofReal_sum_of_nonneg nn, ← ENNReal.ofReal_mul k1,
    ← ENNReal.ofReal_add (by positivity) (Finset.sum_nonneg nn),
    ← ENNReal.ofReal_add (by positivity) (add_nonneg (by positivity) (Finset.sum_nonneg nn))]
  congr 1
  rw [F, add_mul, add_mul, add_assoc]
  congr 1
  congr 1
  · norm_num [Nat.factorial]; ring
  · rw [Finset.mul_sum, Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i hi => ?_
    obtain ⟨j, rfl⟩ : ∃ j, i = j+2 := ⟨i-2, by have := (Finset.mem_Icc.mp hi).1; omega⟩
    rw [Nat.add_sub_cancel]
    field_simp
    ring

/-- Heat test. `mono` is the Harrell-Hermi monotonicity, q = d/2+2, s = 1+4/d. The list with one
entry k-(k-1)y and k-1 entries y is below the normalized eigenvalues in the sense of `maj`. -/
theorem lower {eig : ℕ → ℝ} (growth : Tendsto eig atTop atTop) {q : ℝ}
    (hq : 0 ≤ q) (mono : ∀ a b : ℝ, 0 < a → a ≤ b → R₂ eig a/a^q ≤ R₂ eig b/b^q)
    {s : ℝ} (hs : 1 < s) {n : ℕ} {c : ℕ → ℝ} (hc : ∀ i, 0 ≤ c i)
    (poly : ∀ w : ℝ, 0 ≤ w → (s-1+w)^2+∑ i ∈ Finset.Icc 2 n, c i*w^i ≤ (s-1)^2*((s+w)/s)^q)
    (I : Finset ℕ) {k y M : ℝ} (hk : 1 ≤ k) (M0 : 0 < M) (y1 : 1 ≤ y) (ys : y ≤ s)
    (maj : ∀ v, v ≤ s → G k y v ≤ ∑ i ∈ I, (max (v-eig i/M) 0)^2) {x : ℝ} (hx : 0 < x) :
    ENNReal.ofReal (F k y s x n c) ≤ ∑' i, ENNReal.ofReal (exp (-(x/M)*eig i)) := by
  have k1 : 0 ≤ k-1 := by linarith
  have k0 : 0 < k := by linarith
  have s0 : 0 < s := by linarith
  have summ (v : ℝ) : Summable fun i => (max (v-eig i/M) 0)^2 :=
    fin_supp (growth.atTop_div_const M0) v
  have J (v : ℝ) (hv : v ≤ s) : G k y v ≤ ∑' i, (max (v-eig i/M) 0)^2 :=
    (maj v hv).trans ((summ v).sum_le_tsum I fun i _ => sq_nonneg _)
  have big (v : ℝ) (hv : s ≤ v) : G k y v = k*(v-1)^2+((k-1)*(y-1))^2+(k-1)*(y-1)^2 := by
    have a : 0 ≤ v-(k-(k-1)*y) := by nlinarith [mul_nonneg k1 (sub_nonneg.mpr y1)]
    rw [G, max_eq_left a, max_eq_left (by linarith)]; ring
  -- the pointwise lower bound
  have key (v : ℝ) : G k y v+k*∑ i ∈ Finset.Icc 2 n, c i*(max (v-s) 0)^i ≤
      ∑' i, (max (v-eig i/M) 0)^2 := by
    have R (v : ℝ) : R₂ eig (v*M) = M^2*∑' i, (max (v-eig i/M) 0)^2 := by
      rw [R₂, ← tsum_mul_left]
      refine tsum_congr fun i => ?_
      rw [← mul_pow, mul_max_of_nonneg _ _ M0.le, mul_zero]
      congr 2; field_simp
    have M2 : 0 < M^2 := by positivity
    rcases le_total v s with h | h
    · have z : ∑ i ∈ Finset.Icc 2 n, c i*(max (v-s) 0)^i = 0 := by
        apply Finset.sum_eq_zero
        intro i hi
        rw [max_eq_right (sub_nonpos.mpr h), zero_pow (by have := (Finset.mem_Icc.mp hi).1; omega),
          mul_zero]
      rw [z, mul_zero, add_zero]
      exact J v h
    · have w0 : 0 ≤ v-s := sub_nonneg.mpr h
      have p := poly (v-s) w0
      have v0 : 0 < v := by linarith
      have m := mono (s*M) (v*M) (by positivity) (by gcongr)
      have js := J s le_rfl
      rw [mul_rpow s0.le M0.le, mul_rpow v0.le M0.le, div_le_div_iff₀ (by positivity) (by positivity),
        R, R] at m
      have mq : 0 < M^q := rpow_pos_of_pos M0 q
      have sq0 : 0 < s^q := rpow_pos_of_pos s0 q
      have vq0 : 0 < v^q := rpow_pos_of_pos v0 q
      have m' : (∑' i, (max (s-eig i/M) 0)^2)*v^q ≤ (∑' i, (max (v-eig i/M) 0)^2)*s^q :=
        le_of_mul_le_mul_right (by linarith [m]) (mul_pos M2 mq)
      have e : (s+(v-s))/s = v/s := by ring
      have r1 : 1 ≤ (v/s)^q := one_le_rpow (by rwa [one_le_div s0]) hq
      have r2 : (v/s)^q = v^q/s^q := div_rpow v0.le s0.le q
      rw [e] at p
      rw [max_eq_left w0, big v h]
      rw [show s-1+(v-s) = v-1 by ring] at p
      rw [big s le_rfl] at js
      set g := ((k-1)*(y-1))^2+(k-1)*(y-1)^2 with hg
      have g0 : 0 ≤ g := by positivity
      have t1 : (k*(s-1)^2+g)*(v/s)^q ≤ ∑' i, (max (v-eig i/M) 0)^2 := by
        rw [r2, mul_div_assoc', div_le_iff₀ sq0]
        refine le_trans ?_ m'
        gcongr
        linarith
      have t2 := mul_le_mul_of_nonneg_left p k0.le
      have t3 := mul_le_mul_of_nonneg_left r1 g0
      linarith
  have right : ∫⁻ v, ENNReal.ofReal (exp (-x*v)*∑' i, (max (v-eig i/M) 0)^2) =
      (∑' i, ENNReal.ofReal (exp (-(x/M)*eig i)))*ENNReal.ofReal (2/x^3) := by
    have e : ∀ v, ENNReal.ofReal (exp (-x*v)*∑' i, (max (v-eig i/M) 0)^2) =
        ∑' i, ENNReal.ofReal (exp (-x*v)*(max (v-eig i/M) 0)^2) := by
      intro v
      rw [← tsum_mul_left, ENNReal.ofReal_tsum_of_nonneg (fun i => by positivity)
        ((summ v).mul_left _)]
    simp_rw [e]
    rw [lintegral_tsum (fun i => by fun_prop), ← ENNReal.tsum_mul_right]
    refine tsum_congr fun i => ?_
    rw [integral_exp hx _ (by norm_num), ← ENNReal.ofReal_mul (exp_pos _).le]
    congr 2
    · congr 1; ring
  have m := lintegral_mono (μ := volume) fun v => ENNReal.ofReal_le_ofReal
    (mul_le_mul_of_nonneg_left (key v) (exp_pos (-x*v)).le)
  rw [lintegral_G hk hx n hc, right, ENNReal.ofReal_mul' (by positivity)] at m
  have p : ENNReal.ofReal (2/x^3) ≠ 0 := by
    rw [Ne, ENNReal.ofReal_eq_zero, not_le]; positivity
  exact (ENNReal.mul_le_mul_iff_left p ENNReal.ofReal_ne_top).mp m

/-- The list of equal entries is always admissible. -/
theorem maj_one {eig : ℕ → ℝ} (I : Finset ℕ) (hI : 0 < I.card) {M : ℝ} (M0 : 0 < M)
    (hM : ∑ i ∈ I, eig i = I.card*M) (v : ℝ) : G I.card 1 v ≤ ∑ i ∈ I, (max (v-eig i/M) 0)^2 := by
  have := jensen (fun i => eig i/M) I hI (M := 1) (by rw [← Finset.sum_div, hM]; field_simp) v
  have e : (I.card:ℝ)-(I.card-1)*1 = 1 := by ring
  rw [G, e]; linarith

/-- If all entries except i₀ average at least yM, the list with y is admissible. -/
theorem maj_two {eig : ℕ → ℝ} (I : Finset ℕ) {i₀ : ℕ} (hi : i₀ ∈ I) (hI : 2 ≤ I.card) {M y : ℝ}
    (M0 : 0 < M) (y1 : 1 ≤ y) (hM : ∑ i ∈ I, eig i = I.card*M)
    (h : eig i₀ ≤ (I.card-(I.card-1)*y)*M) (v : ℝ) :
    G I.card y v ≤ ∑ i ∈ I, (max (v-eig i/M) 0)^2 := by
  have hc : ((I.erase i₀).card : ℝ) = I.card-1 := by
    rw [Finset.card_erase_of_mem hi, Nat.cast_sub (by omega)]; norm_num
  have hk : (2:ℝ) ≤ I.card := by exact_mod_cast hI
  set k : ℝ := (I.card : ℝ)
  have k1 : 0 < k-1 := by linarith
  set l := eig i₀/M with hl
  have l1 : l ≤ k-(k-1)*y := by rw [hl, div_le_iff₀ M0]; exact h
  set a := (k-l)/(k-1) with ha
  have ha' : (k-1)*a = k-l := by rw [ha]; field_simp
  have rest : ∑ i ∈ I.erase i₀, eig i/M = (I.erase i₀).card*a := by
    rw [hc, ha', ← Finset.sum_div, ← Finset.sum_erase_add _ _ hi] at *
    rw [hl]; field_simp; linarith
  have jj := jensen (fun i => eig i/M) (I.erase i₀) (by
    rw [Finset.card_erase_of_mem hi]; omega) rest v
  rw [hc] at jj
  rw [← Finset.add_sum_erase _ _ hi]
  refine le_trans ?_ (add_le_add le_rfl jj)
  rw [← hl, G]
  have ya : y ≤ a := by rw [ha, le_div_iff₀ k1]; linarith
  -- convexity of the square of the positive part, by cases
  have tang (p r : ℝ) : (max (v-r) 0)^2-2*(max (v-r) 0)*(p-r) ≤ (max (v-p) 0)^2 := by
    rcases le_total 0 (v-r) with u | u <;> rcases le_total 0 (v-p) with w | w
    · rw [max_eq_left u, max_eq_left w]; nlinarith [sq_nonneg (p-r)]
    · rw [max_eq_left u, max_eq_right w]; nlinarith
    · rw [max_eq_right u, max_eq_left w]; nlinarith [sq_nonneg (v-p)]
    · rw [max_eq_right u, max_eq_right w]; norm_num
  have t1 := tang l (k-(k-1)*y)
  have t2 := mul_le_mul_of_nonneg_left (tang a y) k1.le
  have ord : max (v-y) 0 ≤ max (v-(k-(k-1)*y)) 0 := by
    apply max_le_max_right
    nlinarith [mul_nonneg k1.le (sub_nonneg.mpr y1)]
  have shift : (k-(k-1)*y)-l = (k-1)*(a-y) := by rw [mul_sub, ha']; ring
  have pos : 0 ≤ (k-1)*(a-y) := mul_nonneg k1.le (by linarith)
  have := mul_le_mul_of_nonneg_right ord pos
  rw [show l-(k-(k-1)*y) = -((k-1)*(a-y)) by linarith] at t1
  linarith

end HeatTest
end

section
/-! ### Rational bounds for exp(-y) and for the heat trace of the unit ball -/
open Real Set Filter Topology
open scoped ENNReal
namespace Bessel

def up (x : ℚ) : ℚ := ((⌊x*2^60⌋+1 : ℤ) : ℚ)/2^60
def dn (x : ℚ) : ℚ := ((⌊x*2^60⌋ : ℤ) : ℚ)/2^60
theorem le_up (x : ℚ) : x ≤ up x := by
  unfold up; rw [le_div_iff₀ (by positivity)]; push_cast; exact (Int.lt_floor_add_one _).le
theorem dn_le (x : ℚ) : dn x ≤ x := by
  unfold dn; rw [div_le_iff₀ (by positivity)]; exact Int.floor_le _
theorem dn_nonneg {x : ℚ} (h : 0 ≤ x) : 0 ≤ dn x := by
  unfold dn; have : (0:ℤ) ≤ ⌊x*2^60⌋ := Int.floor_nonneg.mpr (by positivity)
  have : (0:ℚ) ≤ ((⌊x*2^60⌋ : ℤ) : ℚ) := by exact_mod_cast this
  positivity

def sqU : ℕ → ℚ → ℚ
  | 0, x => x
  | n+1, x => sqU n (up (x*x))
def sqD : ℕ → ℚ → ℚ
  | 0, x => x
  | n+1, x => sqD n (dn (x*x))

theorem sqU_spec (n : ℕ) : ∀ (x : ℚ) (a : ℝ), 0 ≤ a → a ≤ x → a^(2^n) ≤ sqU n x := by
  induction n with
  | zero => intro x a _ h; simpa [sqU] using h
  | succ n ih =>
    intro x a ha h
    rw [pow_succ', pow_mul, sqU]
    refine ih _ _ (by positivity) ?_
    calc a^2 ≤ (x:ℝ)*x := by rw [pow_two]; exact mul_le_mul h h ha (ha.trans h)
      _ = ((x*x : ℚ) : ℝ) := by push_cast; rfl
      _ ≤ _ := by exact_mod_cast le_up _

theorem sqD_spec (n : ℕ) : ∀ (x : ℚ) (a : ℝ), 0 ≤ x → (x:ℝ) ≤ a → (sqD n x : ℝ) ≤ a^(2^n) := by
  induction n with
  | zero => intro x a _ h; simpa [sqD] using h
  | succ n ih =>
    intro x a hx h
    rw [pow_succ', pow_mul, sqD]
    refine ih _ _ (dn_nonneg (by positivity)) ?_
    have hx' : (0:ℝ) ≤ x := by exact_mod_cast hx
    calc ((dn (x*x) : ℚ) : ℝ) ≤ ((x*x : ℚ) : ℝ) := by exact_mod_cast dn_le _
      _ = (x:ℝ)*x := by push_cast; rfl
      _ ≤ _ := by rw [pow_two]; exact mul_le_mul h h hx' (hx'.trans h)

def eU₀ (w : ℚ) : ℚ := sqU 8 (up (1/(1+w*(1+w*(1/2+w*(1/6+w*(1/24+w/120)))))))
def eD₀ (w : ℚ) : ℚ := sqD 8 (dn (1/(1+w*(1+w*(1/2+w*(1/6+w*(1/24+w/100)))))))
/-- Upper bound for exp(-y), y nonnegative. -/
def eU (y : ℚ) : ℚ := eU₀ (dn (y/256))
/-- Lower bound for exp(-y), y between 0 and 255. -/
def eD (y : ℚ) : ℚ := eD₀ (up (y/256))

theorem eU₀_spec {w : ℚ} (hw : 0 ≤ w) : exp (-(256*w:ℝ)) ≤ eU₀ w := by
  have e : exp (-(256*w:ℝ)) = (exp (-(w:ℝ)))^(2^8) := by rw [← exp_nat_mul]; congr 1; push_cast; ring
  have hw' : (0:ℝ) ≤ w := by exact_mod_cast hw
  rw [e, eU₀]
  refine sqU_spec 8 _ _ (exp_pos _).le (le_trans ?_ (by exact_mod_cast le_up _ :
    ((1/(1+w*(1+w*(1/2+w*(1/6+w*(1/24+w/120))))) : ℚ) : ℝ) ≤ _))
  push_cast
  rw [exp_neg, ← one_div]
  apply one_div_le_one_div_of_le (by positivity)
  have := Real.sum_le_exp_of_nonneg hw' 6
  norm_num [Finset.sum_range_succ, Nat.factorial] at this
  linarith

theorem eD₀_spec {w : ℚ} (hw : 0 ≤ w) (h1 : w ≤ 1) : (eD₀ w : ℝ) ≤ exp (-(256*w:ℝ)) := by
  have e : exp (-(256*w:ℝ)) = (exp (-(w:ℝ)))^(2^8) := by rw [← exp_nat_mul]; congr 1; push_cast; ring
  have hw' : (0:ℝ) ≤ w := by exact_mod_cast hw
  have hw1 : (w:ℝ) ≤ 1 := by exact_mod_cast h1
  rw [e, eD₀]
  refine sqD_spec 8 _ _ (dn_nonneg (by positivity)) (le_trans (by exact_mod_cast dn_le _ :
    _ ≤ ((1/(1+w*(1+w*(1/2+w*(1/6+w*(1/24+w/100))))) : ℚ) : ℝ)) ?_)
  push_cast
  rw [exp_neg, ← one_div]
  apply one_div_le_one_div_of_le (exp_pos _)
  have := Real.exp_bound' hw' hw1 (n := 5) (by norm_num)
  norm_num [Finset.sum_range_succ, Nat.factorial] at this
  linarith

theorem eU_spec {y : ℚ} (hy : 0 ≤ y) : exp (-(y:ℝ)) ≤ eU y := by
  refine le_trans (exp_le_exp.mpr ?_) (eU₀_spec (dn_nonneg (by positivity : 0 ≤ y/256)))
  have : ((dn (y/256) : ℚ) : ℝ) ≤ ((y/256 : ℚ) : ℝ) := by exact_mod_cast dn_le _
  push_cast at this; linarith

theorem eD_spec {y : ℚ} (hy : 0 ≤ y) (h1 : y ≤ 255) : (eD y : ℝ) ≤ exp (-(y:ℝ)) := by
  have a := le_up (y/256)
  have b : up (y/256) ≤ 1 := by
    have : ((⌊y/256*2^60⌋ : ℤ) : ℚ) ≤ y/256*2^60 := Int.floor_le _
    unfold up; rw [div_le_iff₀ (by positivity)]; push_cast; linarith
  refine le_trans (eD₀_spec (le_trans (by positivity) a) b) (exp_le_exp.mpr ?_)
  have : ((y/256 : ℚ) : ℝ) ≤ ((up (y/256) : ℚ) : ℝ) := by exact_mod_cast a
  push_cast at this; linarith

/-! ### The ball -/

/-- Heat trace of the unit ball in dimension c+1. The angular order l has multiplicity m l, and
its eigenvalues are the squares of the positive zeros of Φ (2l+c). -/
noncomputable def ball (c : ℕ) (m : ℕ → ℕ) (t : ℝ) : ℝ≥0∞ := ∑' l, (m l : ℝ≥0∞)*S (2*l+c) t 0

theorem S_anti (N : ℕ) {s t : ℝ} (h : s ≤ t) (x : ℝ) : S N t x ≤ S N s x := by
  refine ENNReal.tsum_le_tsum fun r => ENNReal.ofReal_le_ofReal (exp_le_exp.mpr ?_)
  nlinarith [sq_nonneg (r:ℝ)]
theorem ball_anti (c : ℕ) (m : ℕ → ℕ) {s t : ℝ} (h : s ≤ t) : ball c m t ≤ ball c m s :=
  ENNReal.tsum_le_tsum fun _ => mul_le_mul_right (S_anti _ h 0) _

/-- Node lists are given in units of 1/16384. -/
def nd (n : ℕ) : ℚ := n/16384

/-- One order: the nodes certify the list z of left ends of cells and pass the cutoff R. -/
def good (N M : ℕ) (R : ℚ) : List ℕ → List ℕ → Bool
  | [], _ => false
  | a :: l, z =>
    decide (0 < nd a ∧ (nd a ≤ 2 ∨ 4*(nd a)^2 ≤ N*(N-2)) ∧ R ≤ (l.map nd).getLast?.getD (nd a)) &&
    steps (nd a) (l.map nd) && decide (walk N M (nd a) (sg N M (nd a)) (l.map nd) = z.map nd)

theorem good_spec {N M : ℕ} (hN : 1 ≤ N) {R : ℚ} (hR : 0 < R) {l z : List ℕ}
    (h : good N M R l z = true) {t : ℝ} (ht : 1 ≤ 6*t*R) : S N t 0 ≤ sum t (z.map nd)+2*g t R := by
  cases l with
  | nil => simp [good] at h
  | cons a l =>
    simp only [good, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨⟨h0, h1, h2⟩, h3⟩, h4⟩ := h
    have hR' : (0:ℝ) < R := by exact_mod_cast hR
    have t0 : 0 ≤ t := by by_contra! c; nlinarith
    have b := S_start hN t (x := nd a) (by
      rcases h1 with h | h
      · left; exact_mod_cast h
      · right; exact ⟨by exact_mod_cast h0.le, by exact_mod_cast h⟩)
    have w := walk_spec hN M t0 (l.map nd) (nd a) _ h0 rfl h3
    rw [h4] at w
    refine (b.trans w).trans ?_
    gcongr
    set e := (l.map nd).getLast?.getD (nd a)
    have h2' : (R:ℝ) ≤ e := by exact_mod_cast h2
    refine (S_tail hN (hR'.trans_le h2') (ht.trans ?_)).trans ?_
    · gcongr
    · gcongr; exact g_anti t0 hR'.le h2'

def goods (c M : ℕ) (R : ℚ) : ℕ → List (List ℕ) → List (List ℕ) → Bool
  | _, [], [] => true
  | l, n :: ns, z :: zs => good (2*l+c) M R n z && goods c M R (l+1) ns zs
  | _, _, _ => false

def cell (t : ℚ) (z : List ℕ) : ℚ := (z.map fun a => eU (t*(nd a)^2)).sum
def tot (m : ℕ → ℕ) (t e : ℚ) : ℕ → List (List ℕ) → ℚ
  | _, [] => 0
  | l, z :: zs => m l*(cell t z+e)+tot m t e (l+1) zs

theorem eU_nonneg {y : ℚ} (hy : 0 ≤ y) : 0 ≤ eU y := by
  exact_mod_cast (exp_pos _).le.trans (eU_spec hy)
theorem g_le {t a : ℚ} (ht : 0 ≤ t) : g t a ≤ ENNReal.ofReal ((eU (t*a^2) : ℚ) : ℝ) := by
  refine ENNReal.ofReal_le_ofReal (le_of_eq_of_le ?_ (eU_spec (by positivity)))
  congr 1; push_cast; ring
theorem cell_nonneg {t : ℚ} (ht : 0 ≤ t) (z : List ℕ) : 0 ≤ cell t z := by
  refine List.sum_nonneg fun x hx => ?_
  obtain ⟨a, _, rfl⟩ := List.mem_map.mp hx
  exact eU_nonneg (by positivity)
theorem sum_le {t : ℚ} (ht : 0 ≤ t) (z : List ℕ) :
    sum t (z.map nd) ≤ ENNReal.ofReal ((cell t z : ℚ) : ℝ) := by
  induction z with
  | nil => simp [sum]
  | cons a z ih =>
    have e : cell t (a :: z) = eU (t*(nd a)^2)+cell t z := by simp [cell]
    rw [e, Rat.cast_add, ENNReal.ofReal_add (by exact_mod_cast eU_nonneg (by positivity))
      (by exact_mod_cast cell_nonneg ht z)]
    simp only [sum, List.map_cons, List.sum_cons] at ih ⊢
    exact add_le_add (g_le ht) ih

theorem tot_nonneg (m : ℕ → ℕ) {t e : ℚ} (ht : 0 ≤ t) (he : 0 ≤ e) (zs : List (List ℕ)) :
    ∀ l, 0 ≤ tot m t e l zs := by
  induction zs with
  | nil => intro l; simp [tot]
  | cons z zs ih => intro l; rw [tot]; have := ih (l+1); have := cell_nonneg ht z; positivity

theorem goods_spec {c M : ℕ} (hc : 1 ≤ c) {R : ℚ} (hR : 0 < R) (m : ℕ → ℕ) {t : ℚ}
    (ht : 1 ≤ 6*t*R) (ns : List (List ℕ)) : ∀ (zs : List (List ℕ)) (l : ℕ),
      goods c M R l ns zs = true →
      ∑ i ∈ Finset.range zs.length, (m (l+i) : ℝ≥0∞)*S (2*(l+i)+c) t 0 ≤
        ENNReal.ofReal ((tot m t (2*eU (t*R^2)) l zs : ℚ) : ℝ) := by
  have t0 : 0 ≤ t := by by_contra! c; nlinarith
  have e0 : 0 ≤ eU (t*R^2) := eU_nonneg (by positivity)
  have ht' : (1:ℝ) ≤ 6*t*R := by exact_mod_cast ht
  induction ns with
  | nil =>
    intro zs l h
    cases zs with
    | nil => simp
    | cons _ _ => simp [goods] at h
  | cons n ns ih =>
    intro zs l h
    cases zs with
    | nil => simp [goods] at h
    | cons z zs =>
      simp only [goods, Bool.and_eq_true] at h
      have a := good_spec (by omega) hR h.1 ht'
      have b := ih zs (l+1) h.2
      rw [List.length_cons, Finset.sum_range_succ', add_comm, tot, Rat.cast_add,
        ENNReal.ofReal_add
          (by exact_mod_cast (by have := cell_nonneg t0 z; positivity : (0:ℚ) ≤ m l*(cell t z+2*eU (t*R^2))))
          (by exact_mod_cast tot_nonneg m t0 (by positivity) zs (l+1))]
      refine add_le_add ?_ ?_
      · push_cast
        rw [ENNReal.ofReal_mul (by positivity), ENNReal.ofReal_natCast, add_zero]
        gcongr
        rw [ENNReal.ofReal_add (by exact_mod_cast cell_nonneg t0 z)
          (by have : (0:ℝ) ≤ eU (t*R^2) := by exact_mod_cast e0
              positivity), ENNReal.ofReal_mul (by norm_num), ENNReal.ofReal_ofNat]
        refine a.trans (add_le_add (sum_le t0 z) ?_)
        gcongr; exact g_le t0
      · refine le_of_eq_of_le (Finset.sum_congr rfl fun i _ => ?_) b
        rw [show l+(i+1) = l+1+i by ring]

/-- Orders l ≥ L. -/
theorem high {c L : ℕ} (hc : 1 ≤ c) (h2 : 2 ≤ 2*L+c) (m : ℕ → ℕ)
    (grow : ∀ l, L ≤ l → 5*m (l+1) ≤ 6*m l) {t : ℝ} (ht : 1 ≤ 2*t*(2*L+c-1)) :
    ∑' i, (m (L+i) : ℝ≥0∞)*S (2*(L+i)+c) t 0 ≤
      ENNReal.ofReal (8*m L*exp (-t*((2*L+c-2)/2)^2)) := by
  have h2' : (2:ℝ) ≤ 2*L+c := by exact_mod_cast h2
  have t0 : 0 < t := by by_contra! c; nlinarith
  have eh : exp (-1/2) ≤ 5/8 := by
    have h : (exp (-1/2))^2 ≤ (5/8:ℝ)^2 := by
      rw [← exp_nat_mul]
      have := exp_one_gt_d9
      rw [show ((2:ℕ):ℝ)*(-1/2) = -1 by norm_num, exp_neg, inv_le_comm₀ (exp_pos _) (by norm_num)]
      norm_num; linarith
    exact le_of_pow_le_pow_left₀ two_ne_zero (by norm_num) h
  set X : ℕ → ℝ := fun i => (2*(L+i:ℕ)+c-2)/2 with hX
  have Xpos (i : ℕ) : 0 ≤ X i := by
    simp only [hX]; push_cast
    have : (0:ℝ) ≤ i := by positivity
    linarith
  have key (i : ℕ) : (m (L+i) : ℝ)*exp (-t*(X i)^2) ≤ m L*exp (-t*(X 0)^2)*(3/4)^i := by
    induction i with
    | zero => simp
    | succ i ih =>
      have g1 : (m (L+(i+1)) : ℝ) ≤ 6/5*m (L+i) := by
        have : (5:ℝ)*m (L+i+1) ≤ 6*m (L+i) := by exact_mod_cast grow (L+i) (by omega)
        rw [← add_assoc]; linarith
      have g2 : exp (-t*(X (i+1))^2) ≤ exp (-t*(X i)^2)*(5/8) := by
        have : -t*(X (i+1))^2 ≤ -t*(X i)^2+(-1/2) := by
          have e : X (i+1) = X i+1 := by simp only [hX]; push_cast; ring
          have f : (2*L+c-1:ℝ) ≤ 2*X i+1 := by
            simp only [hX]; push_cast
            have : (0:ℝ) ≤ i := by positivity
            linarith
          rw [e]
          have := mul_le_mul_of_nonneg_left f t0.le
          nlinarith
        refine (exp_le_exp.mpr this).trans ?_
        rw [exp_add]; gcongr
      calc _ ≤ (6/5*m (L+i))*(exp (-t*(X i)^2)*(5/8)) := by gcongr
        _ = (m (L+i)*exp (-t*(X i)^2))*(3/4) := by ring
        _ ≤ (m L*exp (-t*(X 0)^2)*(3/4)^i)*(3/4) := by gcongr
        _ = _ := by ring
  have term (i : ℕ) : (m (L+i) : ℝ≥0∞)*S (2*(L+i)+c) t 0 ≤
      ENNReal.ofReal (2*(m L*exp (-t*(X 0)^2))*(3/4)^i) := by
    have hN : 1 ≤ 2*(L+i)+c := by omega
    have s1 : S (2*(L+i)+c) t 0 ≤ 2*g t (X i) := by
      rcases le_total (X i) 2 with h | h
      · -- small start: X i ≤ 2, use the cutoff 2 when needed
        have a := S_start hN t (x := 2) (Or.inl le_rfl)
        have hh : 1 ≤ 6*t*2 ∨ ¬ 1 ≤ 6*t*2 := em _
        rcases hh with hh | hh
        · exact (a.trans (S_tail hN (by norm_num) hh)).trans (by gcongr; exact g_anti t0.le (Xpos i) h)
        · exfalso
          simp only [hX] at h; push_cast at h
          have : (0:ℝ) ≤ i := by positivity
          nlinarith
      · have a := S_start hN t (x := X i) (Or.inr ⟨Xpos i, by
          simp only [hX] at h ⊢; push_cast at h ⊢; nlinarith⟩)
        refine a.trans (S_tail hN (by linarith) ?_)
        have : (2*L+c-1:ℝ) ≤ 3*X i := by
          simp only [hX] at h ⊢; push_cast at h ⊢
          have : (0:ℝ) ≤ i := by positivity
          linarith
        nlinarith [mul_le_mul_of_nonneg_left this t0.le]
    calc _ ≤ (m (L+i) : ℝ≥0∞)*(2*g t (X i)) := by gcongr
      _ = ENNReal.ofReal (2*(m (L+i)*exp (-t*(X i)^2))) := by
        rw [g, ENNReal.ofReal_mul (by norm_num), ENNReal.ofReal_mul (by positivity),
          ENNReal.ofReal_natCast, ENNReal.ofReal_ofNat]; ring
      _ ≤ _ := by
        apply ENNReal.ofReal_le_ofReal
        have := key i
        nlinarith
  calc _ ≤ ∑' i : ℕ, ENNReal.ofReal (2*(m L*exp (-t*(X 0)^2))*(3/4)^i) := ENNReal.tsum_le_tsum term
    _ = ENNReal.ofReal (∑' i : ℕ, 2*(m L*exp (-t*(X 0)^2))*(3/4:ℝ)^i) :=
      (ENNReal.ofReal_tsum_of_nonneg (fun i => by positivity)
        ((summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _)).symm
    _ = _ := by
      rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
      congr 1; simp only [hX]; push_cast; rw [add_zero]; ring

/-- Rational upper bound for the trace. -/
def zU (c : ℕ) (m : ℕ → ℕ) (R : ℚ) (zs : List (List ℕ)) (t : ℚ) : ℚ :=
  tot m t (2*eU (t*R^2)) 0 zs+8*m zs.length*eU (t*((2*zs.length+c-2)/2)^2)

theorem ball_split {c M : ℕ} (hc : 1 ≤ c) {R : ℚ} (hR : 0 < R) (m : ℕ → ℕ) {ns zs : List (List ℕ)}
    (h : goods c M R 0 ns zs = true) (h2 : 2 ≤ 2*zs.length+c)
    (grow : ∀ l, zs.length ≤ l → 5*m (l+1) ≤ 6*m l) {t : ℚ}
    (ht : 1 ≤ 6*t*R) (ht' : 1 ≤ 2*(t:ℝ)*(2*zs.length+c-1)) :
    ball c m t ≤ ENNReal.ofReal ((tot m t (2*eU (t*R^2)) 0 zs : ℚ) : ℝ)+
      ENNReal.ofReal (8*m zs.length*exp (-t*((2*zs.length+c-2)/2)^2)) := by
  have a := goods_spec hc hR m ht ns zs 0 h
  have b := high hc h2 m grow ht'
  simp only [zero_add] at a
  generalize ENNReal.ofReal ((tot m t (2*eU (t*R^2)) 0 zs : ℚ) : ℝ) = A at *
  generalize ENNReal.ofReal (8*m zs.length*exp (-t*((2*zs.length+c-2)/2)^2)) = B at *
  generalize zs.length = L at *
  have e : ball c m t = ∑ i ∈ Finset.range L, (m i : ℝ≥0∞)*S (2*i+c) t 0+
      ∑' i, (m (L+i) : ℝ≥0∞)*S (2*(L+i)+c) t 0 := by
    rw [ball, ← Summable.sum_add_tsum_nat_add' (k := L) ENNReal.summable]
    congr 1
    exact tsum_congr fun i => by rw [add_comm i L]
  rw [e]
  exact add_le_add a b

theorem ball_le {c M : ℕ} (hc : 1 ≤ c) {R : ℚ} (hR : 0 < R) (m : ℕ → ℕ) {ns zs : List (List ℕ)}
    (h : goods c M R 0 ns zs = true) (h2 : 2 ≤ 2*zs.length+c)
    (grow : ∀ l, zs.length ≤ l → 5*m (l+1) ≤ 6*m l) {t : ℚ}
    (ht : 1 ≤ 6*t*R) (ht' : 1 ≤ 2*t*(2*zs.length+c-1)) :
    ball c m t ≤ ENNReal.ofReal ((zU c m R zs t : ℚ) : ℝ) := by
  have t0 : 0 ≤ t := by by_contra! c; nlinarith
  have q := ball_split hc hR m h h2 grow ht (by exact_mod_cast ht')
  have p1 : 0 ≤ tot m t (2*eU (t*R^2)) 0 zs :=
    tot_nonneg m t0 (mul_nonneg (by norm_num) (eU_nonneg (mul_nonneg t0 (sq_nonneg R)))) zs 0
  have y0 : 0 ≤ t*((2*zs.length+c-2)/2)^2 := mul_nonneg t0 (sq_nonneg _)
  have p2 := eU_nonneg y0
  have p3 := eU_spec y0
  refine q.trans ?_
  rw [zU]
  generalize tot m t (2*eU (t*R^2)) 0 zs = A at *
  generalize eU (t*((2*zs.length+c-2)/2)^2) = B at *
  have p2' : (0:ℝ) ≤ B := by exact_mod_cast p2
  rw [Rat.cast_add, ENNReal.ofReal_add (Rat.cast_nonneg.mpr p1) (by push_cast; positivity)]
  refine add_le_add le_rfl (ENNReal.ofReal_le_ofReal ?_)
  push_cast at p3 ⊢
  gcongr
  refine le_of_eq_of_le ?_ p3
  congr 1; ring

end Bessel
end

section
/-! ### Finite ranges of k -/
open Real Set Filter Topology
open scoped ENNReal
namespace Bessel

/-- First positive zero. The first eigenvalue of the unit ball in dimension c+1 is (j c)^2. -/
noncomputable def j (N : ℕ) : ℝ := sInf (Z N 0)

theorem j_le {N : ℕ} {r : ℝ} (hr : 0 < r) (h : Φ N r = 0) : j N ≤ r :=
  csInf_le ⟨0, fun _ hx => hx.1.le⟩ ⟨hr, hr.le, h⟩

theorem exists_zero (N : ℕ) {a b : ℝ} (hab : a ≤ b) (ha : 0 < Φ N a) (hb : Φ N b < 0) :
    ∃ r ∈ Icc a b, Φ N r = 0 :=
  intermediate_value_Icc' hab (contΦ N).continuousOn ⟨hb.le, ha.le⟩

/-- Certified bracket for the first zero. -/
theorem j_mem {N M : ℕ} (hN : 1 ≤ N) {a b : ℚ} (h : 2 ≤ a ∧ a ≤ b ∧ b ≤ a+3 ∧ a ≤ 5 ∧
    sg N M 2 = 1 ∧ sg N M a = 1 ∧ sg N M b = -1) :
    (a:ℝ) ≤ j N ∧ j N ≤ b ∧ 0 < j N ∧ Φ N (j N) = 0 := by
  obtain ⟨h2, hab, hw, h5, s2, sa, sb⟩ := h
  have pa := (sg_spec N M a).1 sa
  have p2 := (sg_spec N M 2).1 s2
  have nb := (sg_spec N M b).2 sb
  have hab' : (a:ℝ) ≤ b := by exact_mod_cast hab
  have h2' : (2:ℝ) ≤ a := by exact_mod_cast h2
  have h5' : (a:ℝ) ≤ 5 := by exact_mod_cast h5
  have hw' : (b:ℝ) ≤ a+3 := by exact_mod_cast hw
  push_cast at p2
  obtain ⟨r, hr, h0⟩ := exists_zero N hab' pa nb
  have r0 : 0 < r := by linarith [hr.1]
  have low : ∀ y ∈ Z N 0, (a:ℝ) ≤ y := by
    intro y hy
    by_contra! c
    exact no_zero hN (by norm_num : (0:ℝ) < 2) (by linarith) (mul_pos p2 pa)
      ⟨two_le hN hy.1 hy.2.2, c.le⟩ hy.2.2
  have ne : (Z N 0).Nonempty := ⟨r, r0, r0.le, h0⟩
  have ge : (a:ℝ) ≤ j N := le_csInf ne low
  -- the first zero is attained: any two zeros below r+3 agree
  have least : ∀ y ∈ Z N 0, r ≤ y := by
    intro y hy
    by_contra! c
    have : r-y ≤ 3 := by linarith [low y hy, hr.2]
    exact gap hN hy.1 c this hy.2.2 h0
  have e : j N = r := le_antisymm (j_le r0 h0) (le_csInf ne least)
  exact ⟨ge, e ▸ hr.2, e ▸ r0, e ▸ h0⟩

/-- Common tail term of the heat test. -/
def tl (s x : ℚ) (n : ℕ) (q : ℕ → ℚ) : ℚ :=
  eD (s*x)*∑ i ∈ Finset.Icc 2 n, q i*(i.factorial/(2*x^(i-2)))
/-- Rational lower bound for F(x) of the paper. -/
def FL (s x : ℚ) (n : ℕ) (q : ℕ → ℚ) : ℚ := eD x+tl s x n q
/-- The same for the list with one entry k-(k-1)y and k-1 entries y. -/
def FL₂ (k : ℕ) (y s x : ℚ) (n : ℕ) (q : ℕ → ℚ) : ℚ :=
  eD (x*(k-(k-1)*y))+(k-1)*eD (x*y)+k*tl s x n q

theorem sum_nonneg {x : ℚ} (hx : 0 < x) (n : ℕ) {q : ℕ → ℚ} (hq : ∀ i, 0 ≤ q i) :
    (0:ℝ) ≤ ∑ i ∈ Finset.Icc 2 n, (q i:ℝ)*(i.factorial/(2*(x:ℝ)^(i-2))) := by
  have hx' : (0:ℝ) < x := by exact_mod_cast hx
  refine Finset.sum_nonneg fun i _ => ?_
  have : (0:ℝ) ≤ q i := by exact_mod_cast hq i
  positivity

theorem tl_le {s x : ℚ} (hs : 0 ≤ s) (hx : 0 < x) (h2 : s*x ≤ 255) (n : ℕ)
    {q : ℕ → ℚ} (hq : ∀ i, 0 ≤ q i) : (tl s x n q : ℝ) ≤
      exp (-x*s)*∑ i ∈ Finset.Icc 2 n, (q i:ℝ)*(i.factorial/(2*(x:ℝ)^(i-2))) := by
  have b := eD_spec (mul_nonneg hs hx.le) h2
  unfold tl
  generalize eD (s*x) = B at *
  have c0 := sum_nonneg hx n hq
  push_cast at b ⊢
  rw [show -(x:ℝ)*s = -(s*x) by ring]
  gcongr

theorem FL_le {s x : ℚ} (hs : 0 ≤ s) (hx : 0 < x) (h1 : x ≤ 255) (h2 : s*x ≤ 255) (n : ℕ)
    {q : ℕ → ℚ} (hq : ∀ i, 0 ≤ q i) {k : ℝ} (hk : 0 ≤ k) :
    k*(FL s x n q : ℝ) ≤ HeatTest.F k 1 s x n (fun i => q i) := by
  have a := mul_le_mul_of_nonneg_left (eD_spec hx.le h1) hk
  have b := mul_le_mul_of_nonneg_left (tl_le hs hx h2 n hq) hk
  unfold FL HeatTest.F
  rw [show k-(k-1)*1 = 1 by ring, mul_one]
  push_cast
  linarith

theorem FL₂_le {y s x : ℚ} {k : ℕ} (hk : 1 ≤ k) (hs : 0 ≤ s) (hx : 0 < x) (h2 : s*x ≤ 255)
    (y0 : 0 ≤ k-(k-1)*y) (y1 : k-(k-1)*y ≤ s) (z0 : 0 ≤ y) (z1 : y ≤ s) (n : ℕ)
    {q : ℕ → ℚ} (hq : ∀ i, 0 ≤ q i) :
    (FL₂ k y s x n q : ℝ) ≤ HeatTest.F k y s x n (fun i => q i) := by
  have hk' : (0:ℝ) ≤ (k:ℝ)-1 := by rw [sub_nonneg]; exact_mod_cast hk
  have a := eD_spec (mul_nonneg hx.le y0) (by nlinarith)
  have c := mul_le_mul_of_nonneg_left (eD_spec (mul_nonneg hx.le z0) (by nlinarith)) hk'
  have b := mul_le_mul_of_nonneg_left (tl_le hs hx h2 n hq) (Nat.cast_nonneg (α := ℝ) k)
  unfold FL₂ HeatTest.F
  push_cast at a c ⊢
  rw [neg_mul, neg_mul]
  linarith

theorem F_pos {k y s x : ℝ} (hk : 1 ≤ k) (hx : 0 < x) (n : ℕ) {q : ℕ → ℝ} (hq : ∀ i, 0 ≤ q i) :
    0 < HeatTest.F k y s x n q := by
  have k1 : 0 ≤ k-1 := by linarith
  have : 0 ≤ ∑ i ∈ Finset.Icc 2 n, q i*(i.factorial/(2*x^(i-2))) :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hq i) (by positivity)
  unfold HeatTest.F
  positivity

/-- What is assumed about the domain, normalized to the volume of the unit ball in dimension
c+1. Here p = (c+1)/2. -/
structure Domain (c : ℕ) (m : ℕ → ℕ) (eig : ℕ → ℝ) : Prop where
  pos : ∀ i, 0 < eig i
  growth : Tendsto eig atTop atTop
  /-- Harrell and Hermi. -/
  mono : ∀ a b : ℝ, 0 < a → a ≤ b →
    HeatTest.R₂ eig a/a^(((c:ℝ)+1)/2+2) ≤ HeatTest.R₂ eig b/b^(((c:ℝ)+1)/2+2)
  /-- Luttinger. -/
  heat : ∀ t : ℝ, 0 < t → ∑' i, ENNReal.ofReal (exp (-t*eig i)) ≤ ball c m t

theorem Domain.mean_pos {c : ℕ} {m : ℕ → ℕ} {eig : ℕ → ℝ} (O : Domain c m eig) (I : Finset ℕ)
    (hI : 0 < I.card) {M : ℝ} (hM : ∑ i ∈ I, eig i = I.card*M) : 0 < M := by
  have : 0 < ∑ i ∈ I, eig i := Finset.sum_pos (fun i _ => O.pos i) (Finset.card_pos.mp hI)
  rw [hM] at this; exact pos_of_mul_pos_right this (Nat.cast_nonneg _)

/-- Fixed data in one dimension. -/
structure Data where
  c : ℕ
  m : ℕ → ℕ
  M : ℕ
  R : ℚ
  ns : List (List ℕ)
  zs : List (List ℕ)
  s : ℚ
  n : ℕ
  q : ℕ → ℚ

structure Data.Valid (D : Data) : Prop where
  hc : 1 ≤ D.c
  hR : 0 < D.R
  hs : 1 < D.s
  hq : ∀ i, 0 ≤ D.q i
  h2 : 2 ≤ 2*D.zs.length+D.c
  grow : ∀ l, D.zs.length ≤ l → 5*D.m (l+1) ≤ 6*D.m l
  table : goods D.c D.M D.R 0 D.ns D.zs = true
  poly : ∀ w : ℝ, 0 ≤ w → ((D.s:ℝ)-1+w)^2+∑ i ∈ Finset.Icc 2 D.n, (D.q i:ℝ)*w^i ≤
    ((D.s:ℝ)-1)^2*(((D.s:ℝ)+w)/D.s)^(((D.c:ℝ)+1)/2+2)

/-- One comparison at the smallest index of a block. -/
def Data.test (D : Data) (k : ℕ) (x t : ℚ) : Bool :=
  decide (0 < x ∧ x ≤ 255 ∧ D.s*x ≤ 255 ∧ 1 ≤ 6*t*D.R ∧ 1 ≤ 2*t*(2*D.zs.length+D.c-1) ∧
    zU D.c D.m D.R D.zs t < k*FL D.s x D.n D.q)

theorem Data.block {D : Data} (V : D.Valid) {k : ℕ} {x t : ℚ} (h : D.test k x t = true)
    {eig : ℕ → ℝ} (O : Domain D.c D.m eig) (I : Finset ℕ) (hk : k ≤ I.card) (hI : 0 < I.card)
    {M : ℝ} (hM : ∑ i ∈ I, eig i = I.card*M) : (x:ℝ) < t*M := by
  simp only [Data.test, decide_eq_true_eq] at h
  obtain ⟨x0, x1, x2, r1, r2, cmp⟩ := h
  have t0 : 0 < t := by have := V.hR; by_contra! c; nlinarith
  have x0' : (0:ℝ) < x := by exact_mod_cast x0
  have t0' : (0:ℝ) < t := by exact_mod_cast t0
  have s0 : 0 < D.s := by linarith [V.hs]
  have k0 : (1:ℝ) ≤ I.card := by exact_mod_cast hI
  have M0 := O.mean_pos I hI hM
  have qn : ∀ i, (0:ℝ) ≤ D.q i := fun i => by exact_mod_cast V.hq i
  have low := HeatTest.lower O.growth (by positivity) O.mono (s := D.s) (by exact_mod_cast V.hs)
    (c := fun i => (D.q i:ℝ)) qn V.poly I k0 M0 le_rfl (by exact_mod_cast V.hs.le)
    (fun v _ => HeatTest.maj_one I hI M0 hM v) x0'
  have fl := FL_le s0.le x0 x1 x2 D.n V.hq (zero_le_one.trans k0)
  have zu := ball_le V.hc V.hR D.m V.table V.h2 V.grow r1 r2
  by_contra! c
  have le : (t:ℝ) ≤ x/M := by rwa [le_div_iff₀ M0]
  have up := (low.trans (O.heat (x/M) (by positivity))).trans ((ball_anti D.c D.m le).trans zu)
  have F0 := F_pos (y := 1) (s := D.s) k0 x0' D.n qn
  generalize HeatTest.F I.card 1 D.s x D.n (fun i => (D.q i:ℝ)) = F at *
  generalize FL D.s x D.n D.q = f at *
  generalize zU D.c D.m D.R D.zs t = z at *
  have cmp' : (z:ℝ) < k*f := by exact_mod_cast cmp
  have k1 : (k:ℝ) ≤ I.card := by exact_mod_cast hk
  have := (ENNReal.ofReal_le_ofReal_iff').mp up
  rcases this with a | a
  · rcases le_total (0:ℝ) f with u | u
    · nlinarith
    · nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) k) (neg_nonneg.mpr u)]
  · linarith

/-- The comparison for the list with the entry y. -/
def Data.test₂ (D : Data) (k : ℕ) (y x t : ℚ) : Bool :=
  decide (0 < x ∧ D.s*x ≤ 255 ∧ 1 ≤ 6*t*D.R ∧ 1 ≤ 2*t*(2*D.zs.length+D.c-1) ∧
    1 ≤ y ∧ y ≤ D.s ∧ 0 ≤ k-(k-1)*y ∧ k-(k-1)*y ≤ D.s ∧
    zU D.c D.m D.R D.zs t < FL₂ k y D.s x D.n D.q)

/-- If one eigenvalue is so small that the others average at least yM, then x < tM. -/
theorem Data.block₂ {D : Data} (V : D.Valid) {k : ℕ} {y x t : ℚ} (h : D.test₂ k y x t = true)
    {eig : ℕ → ℝ} (O : Domain D.c D.m eig) (I : Finset ℕ) (hk : I.card = k) (h2 : 2 ≤ k)
    {M : ℝ} (hM : ∑ i ∈ I, eig i = I.card*M) {i₀ : ℕ} (hi : i₀ ∈ I)
    (hy : eig i₀ ≤ (k-(k-1)*y)*M) : (x:ℝ) < t*M := by
  simp only [Data.test₂, decide_eq_true_eq] at h
  obtain ⟨x0, x2, r1, r2, y1, y2, y3, y4, cmp⟩ := h
  have t0 : 0 < t := by have := V.hR; by_contra! c; nlinarith
  have x0' : (0:ℝ) < x := by exact_mod_cast x0
  have t0' : (0:ℝ) < t := by exact_mod_cast t0
  have s0 : 0 < D.s := by linarith [V.hs]
  have k0 : (1:ℝ) ≤ k := by exact_mod_cast (by omega : 1 ≤ k)
  have M0 := O.mean_pos I (by omega) hM
  have qn : ∀ i, (0:ℝ) ≤ D.q i := fun i => by exact_mod_cast V.hq i
  have maj := HeatTest.maj_two I hi (by omega) M0 (y := y) (by exact_mod_cast y1) hM (by rw [hk]; exact hy)
  rw [hk] at maj
  have low := HeatTest.lower O.growth (by positivity) O.mono (s := D.s) (by exact_mod_cast V.hs)
    (c := fun i => (D.q i:ℝ)) qn V.poly I k0 M0 (y := y) (by exact_mod_cast y1) (by exact_mod_cast y2)
    (fun v _ => maj v) x0'
  have fl := FL₂_le (by omega : 1 ≤ k) s0.le x0 x2 y3 y4 (by linarith) y2 D.n V.hq
  have zu := ball_le V.hc V.hR D.m V.table V.h2 V.grow r1 r2
  by_contra! c
  have le : (t:ℝ) ≤ x/M := by rwa [le_div_iff₀ M0]
  have up := (low.trans (O.heat (x/M) (by positivity))).trans ((ball_anti D.c D.m le).trans zu)
  have F0 := F_pos (y := y) (s := D.s) k0 x0' D.n qn
  generalize HeatTest.F k y D.s x D.n (fun i => (D.q i:ℝ)) = F at *
  generalize FL₂ k y D.s x D.n D.q = f at *
  generalize zU D.c D.m D.R D.zs t = z at *
  have cmp' : (z:ℝ) < f := by exact_mod_cast cmp
  rcases (ENNReal.ofReal_le_ofReal_iff').mp up with a | a <;> linarith

/-- A block covers k₀ ≤ k ≤ k₁. The number r satisfies k₁² ≤ r^(c+1). -/
structure Blk where
  k₀ : ℕ
  k₁ : ℕ
  x : ℚ
  t : ℚ
  r : ℚ

/-- B bounds the first zero and P the constant P₁ from above. -/
def Data.good (D : Data) (B P : ℚ) (b : Blk) : Bool :=
  D.test b.k₀ b.x b.t && decide (1 ≤ b.r ∧ (b.k₁:ℚ)^2 ≤ b.r^(D.c+1) ∧
    b.t*(B^2+(D.c+1)/(D.c+3)*(P*(b.r-1))) ≤ b.x)

def covers : ℕ → ℕ → List Blk → Bool
  | a, e, [] => decide (e < a)
  | a, e, b :: l => decide (b.k₀ ≤ a) && covers (b.k₁+1) e l

theorem covers_spec (e : ℕ) (l : List Blk) : ∀ a, covers a e l = true → ∀ k, a ≤ k → k ≤ e →
    ∃ b ∈ l, b.k₀ ≤ k ∧ k ≤ b.k₁ := by
  induction l with
  | nil => intro a h k h1 h2; simp [covers] at h; omega
  | cons b l ih =>
    intro a h k h1 h2
    simp only [covers, Bool.and_eq_true, decide_eq_true_eq] at h
    by_cases c : k ≤ b.k₁
    · exact ⟨b, by simp, by omega, c⟩
    · obtain ⟨b', m, h'⟩ := ih _ h.2 k (by omega) h2
      exact ⟨b', by simp [m], h'⟩

/-- The sharp bound on a finite range of k. -/
theorem Data.range {D : Data} (V : D.Valid) {B P : ℚ} {bl : List Blk} {a e : ℕ} (ha : 0 < a)
    (cov : covers a e bl = true) (ok : bl.all (D.good B P) = true)
    (hB : j D.c ≤ B) (hB0 : 0 ≤ j D.c) {P₁ : ℝ} (hP0 : 0 ≤ P₁) (hP : P₁ ≤ P)
    {eig : ℕ → ℝ} (O : Domain D.c D.m eig) (I : Finset ℕ) (h1 : a ≤ I.card) (h2 : I.card ≤ e) :
    (I.card:ℝ)*((j D.c)^2+((D.c:ℝ)+1)/(D.c+3)*(P₁*((I.card:ℝ)^((2:ℝ)/(D.c+1))-1))) <
      ∑ i ∈ I, eig i := by
  obtain ⟨b, hb, k0, k1⟩ := covers_spec e bl a cov I.card h1 h2
  have g := List.all_eq_true.mp ok b hb
  simp only [Data.good, Bool.and_eq_true, decide_eq_true_eq] at g
  obtain ⟨g1, r1, r2, r3⟩ := g
  have hI : 0 < I.card := by omega
  have kpos : (0:ℝ) < I.card := by exact_mod_cast hI
  set M := (∑ i ∈ I, eig i)/I.card with hMd
  have hM : ∑ i ∈ I, eig i = I.card*M := by rw [hMd]; field_simp
  have main := D.block V g1 O I k0 hI hM
  have t0 : (0:ℚ) < b.t := by
    simp only [Data.test, decide_eq_true_eq] at g1
    have := V.hR; have := g1.2.2.2.1
    by_contra! c; nlinarith
  have t0' : (0:ℝ) < b.t := by exact_mod_cast t0
  have r1' : (1:ℝ) ≤ b.r := by exact_mod_cast r1
  have kr : (I.card:ℝ)^((2:ℝ)/(D.c+1)) ≤ b.r := by
    refine le_of_pow_le_pow_left₀ (n := D.c+1) (by omega) (by linarith) ?_
    have e : ((I.card:ℝ)^((2:ℝ)/(D.c+1)))^(D.c+1) = (I.card:ℝ)^2 := by
      rw [← rpow_natCast, ← rpow_mul kpos.le, ← rpow_natCast (I.card:ℝ) 2]
      congr 1; push_cast; field_simp
    rw [e]
    have : (b.k₁:ℝ)^2 ≤ (b.r:ℝ)^(D.c+1) := by exact_mod_cast r2
    have k1' : (I.card:ℝ) ≤ b.k₁ := by exact_mod_cast k1
    exact (pow_le_pow_left₀ kpos.le k1' 2).trans this
  have r3' : (b.t:ℝ)*(B^2+((D.c:ℝ)+1)/(D.c+3)*(P*(b.r-1))) ≤ b.x := by
    have := (Rat.cast_le (K := ℝ)).mpr r3
    push_cast at this
    exact this
  have k1r : (1:ℝ) ≤ (I.card:ℝ)^((2:ℝ)/(D.c+1)) :=
    one_le_rpow (by exact_mod_cast hI) (by positivity)
  have cmp : (j D.c)^2+((D.c:ℝ)+1)/(D.c+3)*(P₁*((I.card:ℝ)^((2:ℝ)/(D.c+1))-1)) ≤
      B^2+((D.c:ℝ)+1)/(D.c+3)*(P*(b.r-1)) := by
    have : (0:ℝ) ≤ (I.card:ℝ)^((2:ℝ)/(D.c+1))-1 := by linarith
    have : (0:ℝ) ≤ P := hP0.trans hP
    gcongr
  have := lt_of_mul_lt_mul_left (r3'.trans_lt main) t0'.le
  rw [hM]
  exact mul_lt_mul_of_pos_left (cmp.trans_lt this) kpos

end Bessel
end

section
/-! ### Dimension three. The first zero is π -/
open Real Set
namespace Bessel

theorem co_two (m : ℕ) : (co 2 m : ℝ) = (-1)^m/((2*m+1).factorial : ℝ) := by
  induction m with
  | zero => simp [co]
  | succ m ih =>
    have f : ((2*(m+1)+1).factorial : ℝ) = (2*m+3)*((2*m+2)*(2*m+1).factorial) := by
      rw [show 2*(m+1)+1 = (2*m+1)+1+1 by ring, Nat.factorial_succ, Nat.factorial_succ]
      push_cast; ring
    have p : ((2*m+1).factorial : ℝ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero _
    rw [co, ih, f, pow_succ]
    generalize ((2*m+1).factorial : ℝ) = a at *
    push_cast; field_simp; ring

theorem mul_Φ_two (r : ℝ) : r*Φ 2 r = sin r := by
  have h := (hasSum_sin r).tsum_eq
  rw [← h, Φ, φ, E, ← tsum_mul_left]
  refine tsum_congr fun m => ?_
  rw [co_two, ← pow_mul, pow_succ]; ring

theorem j_two : j 2 = π := by
  have zero : Φ 2 π = 0 := by
    have := mul_Φ_two π
    rw [sin_pi] at this
    exact (mul_eq_zero.mp this).resolve_left pi_pos.ne'
  refine le_antisymm (j_le pi_pos zero) (le_csInf ⟨π, pi_pos, pi_pos.le, zero⟩ ?_)
  intro y hy
  by_contra! c
  have := mul_Φ_two y
  rw [hy.2.2, mul_zero] at this
  exact (sin_pos_of_pos_of_lt_pi hy.1 c).ne this

end Bessel
end

section
open Real
namespace Bessel
set_option maxRecDepth 100000

/-! ### Dimension 2 -/
def n2 : List (List ℕ) :=
  [[32768,39399,39402,64921,90439,90442,116112,141781,141784,167488,193191,193194,218906,244617,244640,293792,294912],
   [32768,62777,62780,88862,114942,114945,140814,166681,166684,192485,218284,218307,244076,269843,269866,294912],
   [32768,58455,84141,84144,111026,137907,137910,164145,190378,190381,216394,242405,242428,268336,294242,294265,294912],
   [48463,76498,104531,104534,132229,159923,159926,186579,213230,213253,239524,265794,265817,294912],
   [65020,94674,124326,124329,152807,181283,181286,208378,235468,235491,262050,288608,288631,294912],
   [81508,112610,143710,143713,172929,202144,202167,229694,257220,257243,294912],
   [97961,130377,162792,162795,192716,222635,222658,250619,278579,278602,294912],
   [114394,148017,181638,181641,212231,242820,242843,291995,294912],
   [130814,165550,200284,200307,231530,262751,262774,294912],
   [147227,183007,218785,218808,250639,282469,282492,294912],
   [163634,200395,237155,237178,286330,294912],
   [180036,217725,255413,255436,294912],
   [196436,235005,273573,273596,294912],
   [212833,252241,291647,291670,294912]]
def z2 : List (List ℕ) :=
  [[39399,90439,141781,193191,244617],
   [62777,114942,166681,218284,269843],
   [84141,137907,190378,242405,294242],
   [104531,159923,213230,265794],
   [124326,181283,235468,288608],
   [143710,202144,257220],
   [162792,222635,278579],
   [181638,242820],
   [200284,262751],
   [218785,282469],
   [237155],
   [255413],
   [273573],
   [291647]]
def m2 (l : ℕ) : ℕ := if l = 0 then 1 else 2
def q2 (i : ℕ) : ℚ := if i = 2 then 1/3 else if i = 3 then 4/27 else 0
def D2 : Data := ⟨1, m2, 36, 18, n2, z2, 3, 3, q2⟩
theorem table2 : goods 1 36 18 0 n2 z2 = true := by decide +kernel
def b2_0 : List Blk := [
  ⟨2, 2, 173/100, 44454791/200000000, 2⟩,
  ⟨3, 3, 36/25, 73595641/500000000, 3⟩,
  ⟨4, 4, 129/100, 109478011/1000000000, 4⟩]
theorem ok2_0 : b2_0.all (D2.good (1202413/500000) (4)) = true := by decide +kernel
def b2_1 : List Blk := [
  ⟨5, 5, 6/5, 43531293/500000000, 5⟩,
  ⟨6, 6, 113/100, 71595167/1000000000, 6⟩,
  ⟨7, 7, 27/25, 60731517/1000000000, 7⟩]
theorem ok2_1 : b2_1.all (D2.good (1202413/500000) (4)) = true := by decide +kernel
def b2_2 : List Blk := [
  ⟨8, 8, 26/25, 1642809/31250000, 8⟩,
  ⟨9, 9, 101/100, 2897877/62500000, 9⟩,
  ⟨10, 10, 99/100, 20813021/500000000, 10⟩]
theorem ok2_2 : b2_2.all (D2.good (1202413/500000) (4)) = true := by decide +kernel
def b2_3 : List Blk := [
  ⟨11, 11, 99/100, 38397113/1000000000, 11⟩]
theorem ok2_3 : b2_3.all (D2.good (1202413/500000) (4)) = true := by decide +kernel
def b2 : List Blk := b2_0 ++ b2_1 ++ b2_2 ++ b2_3
theorem cov2 : covers 2 11 b2 = true := by decide +kernel
theorem ok2 : b2.all (D2.good (1202413/500000) (4)) = true := by
  simp only [b2, List.all_append, Bool.and_eq_true]
  exact ⟨⟨⟨ok2_0, ok2_1⟩, ok2_2⟩, ok2_3⟩
theorem first2 : (96193/40000 : ℚ) ≤ j 1 ∧ j 1 ≤ (1202413/500000 : ℚ) ∧ 0 < j 1 ∧ Φ 1 (j 1) = 0 :=
  j_mem (M := 30) (by norm_num) (by decide +kernel)
end Bessel
end

section
open Real
namespace Bessel
set_option maxRecDepth 100000

/-! ### Dimension 3 -/
def n3 : List (List ℕ) :=
  [[32768,51470,51473,77208,102942,102945,128680,154414,154417,180147,205876,205899,231624,257348,257371,283096,308820,308843,334568,360291,360314,360448],
   [32768,73619,73622,100096,126569,126572,152613,178652,178655,204553,230449,230472,256303,282133,282156,307955,333752,333775,360448],
   [40131,67280,94427,94430,121721,149011,149014,175452,201888,201911,228046,254180,254203,280197,306190,306213,332128,358042,358065,360448],
   [56754,85622,114489,114492,142583,170673,170676,197547,224417,224440,250853,277265,277288,303477,329664,329687,360448],
   [73270,103667,134062,134065,162919,191772,191775,219087,246398,246421,273129,299836,299859,326261,352661,352684,360448],
   [89737,121511,153284,153287,182860,212432,212455,240200,267944,267967,294977,321986,322009,360448],
   [106179,139211,172241,172244,202504,232762,232785,260960,289133,289156,316470,343782,343805,360448],
   [122605,156797,190987,190990,221903,252815,252838,281431,310023,310046,359198,360448],
   [139021,174288,209553,209576,241106,272635,272658,301659,330658,330681,360448],
   [155431,191709,227985,228008,260133,292257,292280,321677,351073,351096,360448],
   [171835,209067,246297,246320,279015,311708,311731,360448],
   [188236,226371,264504,264527,297769,331010,331033,360448],
   [204635,243628,282620,282643,316412,350180,350203,360448],
   [221031,260844,300656,300679,349831,360448],
   [237425,278023,318620,318643,360448],
   [253818,295170,336520,336543,360448],
   [270210,312287,354362,354385,360448],
   [286601,335753,360448]]
def z3 : List (List ℕ) :=
  [[51470,102942,154414,205876,257348,308820,360291],
   [73619,126569,178652,230449,282133,333752],
   [94427,149011,201888,254180,306190,358042],
   [114489,170673,224417,277265,329664],
   [134062,191772,246398,299836,352661],
   [153284,212432,267944,321986],
   [172241,232762,289133,343782],
   [190987,252815,310023],
   [209553,272635,330658],
   [227985,292257,351073],
   [246297,311708],
   [264504,331010],
   [282620,350180],
   [300656],
   [318620],
   [336520],
   [354362],
   []]
def m3 (l : ℕ) : ℕ := 2*l+1
def q3 (i : ℕ) : ℚ := if i = 2 then 3/7 else if i = 3 then 15/49 else 0
def D3 : Data := ⟨2, m3, 42, 22, n3, z3, 7/3, 3, q3⟩
theorem table3 : goods 2 42 22 0 n3 z3 = true := by decide +kernel
def b3_0 : List Blk := [
  ⟨3, 3, 5/2, 91517811/500000000, 520021/250000⟩,
  ⟨4, 4, 229/100, 75322907/500000000, 2519843/1000000⟩,
  ⟨5, 5, 54/25, 64985603/500000000, 1462009/500000⟩]
theorem ok3_0 : b3_0.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_1 : List Blk := [
  ⟨6, 6, 103/50, 114796649/1000000000, 412741/125000⟩,
  ⟨7, 7, 199/100, 103654161/1000000000, 1829653/500000⟩,
  ⟨8, 8, 193/100, 47318737/500000000, 4⟩]
theorem ok3_1 : b3_1.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_2 : List Blk := [
  ⟨9, 9, 47/25, 87280093/1000000000, 4326749/1000000⟩,
  ⟨10, 10, 46/25, 40628311/500000000, 4641589/1000000⟩,
  ⟨11, 11, 181/100, 76331077/1000000000, 618261/125000⟩]
theorem ok3_2 : b3_2.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_3 : List Blk := [
  ⟨12, 12, 89/50, 3596143/50000000, 5241483/1000000⟩,
  ⟨13, 13, 7/4, 3397193/50000000, 221151/40000⟩,
  ⟨14, 14, 173/100, 12939979/200000000, 2904393/500000⟩]
theorem ok3_3 : b3_3.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_4 : List Blk := [
  ⟨15, 15, 17/10, 61376313/1000000000, 3041101/500000⟩,
  ⟨16, 16, 42/25, 29333673/500000000, 1269921/200000⟩,
  ⟨17, 17, 167/100, 56505347/1000000000, 661149/100000⟩]
theorem ok3_4 : b3_4.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_5 : List Blk := [
  ⟨18, 19, 41/25, 52329509/1000000000, 445023/62500⟩,
  ⟨20, 21, 161/100, 6086803/125000000, 7611663/1000000⟩,
  ⟨22, 23, 79/50, 22745037/500000000, 404379/50000⟩]
theorem ok3_5 : b3_5.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_6 : List Blk := [
  ⟨24, 25, 39/25, 21455331/500000000, 213747/25000⟩,
  ⟨26, 27, 31/20, 2553803/62500000, 9⟩,
  ⟨28, 29, 153/100, 9689899/250000000, 9439131/1000000⟩]
theorem ok3_6 : b3_6.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_7 : List Blk := [
  ⟨30, 31, 38/25, 37091693/1000000000, 9868273/1000000⟩,
  ⟨32, 33, 151/100, 35568829/1000000000, 10288277/1000000⟩,
  ⟨34, 35, 3/2, 6834213/200000000, 85599/8000⟩]
theorem ok3_7 : b3_7.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_8 : List Blk := [
  ⟨36, 37, 149/100, 32882093/1000000000, 11103703/1000000⟩,
  ⟨38, 39, 37/25, 6337687/200000000, 2875079/250000⟩,
  ⟨40, 41, 147/100, 15289419/500000000, 11890203/1000000⟩]
theorem ok3_8 : b3_8.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_9 : List Blk := [
  ⟨42, 43, 147/100, 14873089/500000000, 6136899/500000⟩,
  ⟨44, 45, 147/100, 724237/25000000, 1265149/100000⟩,
  ⟨46, 47, 147/100, 28242883/1000000000, 6511813/500000⟩]
theorem ok3_9 : b3_9.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3_10 : List Blk := [
  ⟨48, 48, 73/50, 5541399/200000000, 13207709/1000000⟩]
theorem ok3_10 : b3_10.all (D3.good (3141593/1000000) (584667/100000)) = true := by decide +kernel
def b3 : List Blk := b3_0 ++ b3_1 ++ b3_2 ++ b3_3 ++ b3_4 ++ b3_5 ++ b3_6 ++ b3_7 ++ b3_8 ++ b3_9 ++ b3_10
theorem cov3 : covers 3 48 b3 = true := by decide +kernel
theorem ok3 : b3.all (D3.good (3141593/1000000) (584667/100000)) = true := by
  simp only [b3, List.all_append, Bool.and_eq_true]
  exact ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨ok3_0, ok3_1⟩, ok3_2⟩, ok3_3⟩, ok3_4⟩, ok3_5⟩, ok3_6⟩, ok3_7⟩, ok3_8⟩, ok3_9⟩, ok3_10⟩
theorem first3 : (392699/125000 : ℚ) ≤ j 2 ∧ j 2 ≤ (3141593/1000000 : ℚ) ∧ 0 < j 2 ∧ Φ 2 (j 2) = 0 :=
  j_mem (M := 30) (by norm_num) (by decide +kernel)
end Bessel
end

section
open Real
namespace Bessel
set_option maxRecDepth 100000

/-! ### Dimension 4 -/
def n4 : List (List ℕ) :=
  [[32768,62777,62780,88862,114942,114945,140814,166681,166684,192485,218284,218307,244076,269843,269866,295621,321375,321398,347145,372890,372913,398654,424394,424417,425984],
   [32768,58455,84141,84144,111026,137907,137910,164145,190378,190381,216394,242405,242428,268336,294242,294265,320118,345969,345992,371812,397630,397653,425984],
   [48463,76498,104531,104534,132229,159923,159926,186579,213230,213253,239524,265794,265817,291905,317992,318015,344000,369984,370007,395927,421846,421869,425984],
   [65020,94674,124326,124329,152807,181283,181286,208378,235468,235491,262050,288608,288631,314925,341217,341240,367379,393516,393539,425984],
   [81508,112610,143710,143713,172929,202144,202167,229694,257220,257243,284102,310959,310982,337494,364005,364028,390334,416639,416662,425984],
   [97961,130377,162792,162795,192716,222635,222658,250619,278579,278602,305764,332924,332947,359686,386423,386446,425984],
   [114394,148017,181638,181641,212231,242820,242843,271228,299612,299635,327100,354564,354587,381555,408522,408545,425984],
   [130814,165550,200284,200307,231530,262751,262774,291573,320370,320393,348158,375922,375945,425097,425984],
   [147227,183007,218785,218808,250639,282469,282492,311692,340891,340914,368976,397036,397059,425984],
   [163634,200395,237155,237178,269591,302002,302025,331616,361206,361229,389583,417935,417958,425984],
   [180036,217725,255413,255436,288407,321377,321400,351371,381340,381363,425984],
   [196436,235005,273573,273596,307104,340610,340633,370974,401313,401336,425984],
   [212833,252241,291647,291670,325696,359720,359743,390443,421141,421164,425984],
   [229228,269438,309646,309669,344194,378717,378740,425984],
   [245622,286600,327577,327600,362608,397615,397638,425984],
   [262014,303732,345448,345471,380947,416421,416444,425984],
   [278406,320835,363263,363286,412438,425984],
   [294797,337913,381028,381051,425984],
   [311187,354967,398746,398769,425984],
   [327576,372000,416423,416446,425984],
   [343965,393117,425984],
   [360353,409505,425984],
   [376741,425893,425984],
   [393129,425984]]
def z4 : List (List ℕ) :=
  [[62777,114942,166681,218284,269843,321375,372890,424394],
   [84141,137907,190378,242405,294242,345969,397630],
   [104531,159923,213230,265794,317992,369984,421846],
   [124326,181283,235468,288608,341217,393516],
   [143710,202144,257220,310959,364005,416639],
   [162792,222635,278579,332924,386423],
   [181638,242820,299612,354564,408522],
   [200284,262751,320370,375922],
   [218785,282469,340891,397036],
   [237155,302002,361206,417935],
   [255413,321377,381340],
   [273573,340610,401313],
   [291647,359720,421141],
   [309646,378717],
   [327577,397615],
   [345448,416421],
   [363263],
   [381028],
   [398746],
   [416423],
   [],
   [],
   [],
   []]
def m4 (l : ℕ) : ℕ := (l+1)^2
def q4 (i : ℕ) : ℚ := if i = 2 then 1/2 else if i = 3 then 1/2 else if i = 4 then 1/16 else 0
def D4 : Data := ⟨3, m4, 48, 26, n4, z4, 2, 4, q4⟩
theorem table4 : goods 3 48 26 0 n4 z4 = true := by decide +kernel
def b4_0 : List Blk := [
  ⟨5, 5, 63/20, 74032871/500000000, 559017/250000⟩,
  ⟨6, 6, 151/50, 134745729/1000000000, 244949/100000⟩,
  ⟨7, 7, 73/25, 124470813/1000000000, 330719/125000⟩]
theorem ok4_0 : b4_0.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_1 : List Blk := [
  ⟨8, 8, 57/20, 58321359/500000000, 707107/250000⟩,
  ⟨9, 9, 139/50, 27417647/250000000, 3⟩,
  ⟨10, 10, 68/25, 103760873/1000000000, 1581139/500000⟩]
theorem ok4_1 : b4_1.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_2 : List Blk := [
  ⟨11, 11, 67/25, 24780577/250000000, 26533/8000⟩,
  ⟨12, 12, 263/100, 94523229/1000000000, 1732051/500000⟩,
  ⟨13, 13, 259/100, 5664273/62500000, 225347/62500⟩]
theorem ok4_2 : b4_2.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_3 : List Blk := [
  ⟨14, 15, 253/100, 42160269/500000000, 484123/125000⟩,
  ⟨16, 17, 62/25, 15827159/200000000, 2061553/500000⟩,
  ⟨18, 19, 243/100, 37274399/500000000, 4358899/1000000⟩]
theorem ok4_3 : b4_3.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_4 : List Blk := [
  ⟨20, 21, 239/100, 70732989/1000000000, 286411/62500⟩,
  ⟨22, 23, 59/25, 67570647/1000000000, 599479/125000⟩,
  ⟨24, 26, 231/100, 6321249/100000000, 254951/50000⟩]
theorem ok4_4 : b4_4.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_5 : List Blk := [
  ⟨27, 29, 227/100, 29813879/500000000, 1077033/200000⟩,
  ⟨30, 32, 56/25, 56682269/1000000000, 1131371/200000⟩,
  ⟨33, 36, 11/5, 26603053/500000000, 6⟩]
theorem ok4_5 : b4_5.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_6 : List Blk := [
  ⟨37, 40, 54/25, 50139737/1000000000, 1581139/250000⟩,
  ⟨41, 44, 213/100, 47623337/1000000000, 26533/4000⟩,
  ⟨45, 49, 21/10, 44985247/1000000000, 7⟩]
theorem ok4_6 : b4_6.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_7 : List Blk := [
  ⟨50, 54, 207/100, 42644821/1000000000, 734847/100000⟩,
  ⟨55, 59, 41/20, 40743519/1000000000, 3840573/500000⟩,
  ⟨60, 65, 101/50, 38588393/1000000000, 4031129/500000⟩]
theorem ok4_7 : b4_7.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_8 : List Blk := [
  ⟨66, 71, 199/100, 916407/25000000, 168523/20000⟩,
  ⟨72, 78, 197/100, 34897297/1000000000, 8831761/1000000⟩,
  ⟨79, 85, 39/20, 166611/5000000, 1843909/200000⟩]
theorem ok4_8 : b4_8.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_9 : List Blk := [
  ⟨86, 93, 48/25, 7897147/250000000, 9643651/1000000⟩,
  ⟨94, 101, 19/10, 6036731/200000000, 2512469/250000⟩,
  ⟨102, 110, 47/25, 7199191/250000000, 10488089/1000000⟩]
theorem ok4_9 : b4_9.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_10 : List Blk := [
  ⟨111, 119, 93/50, 550879/20000000, 10908713/1000000⟩,
  ⟨120, 129, 46/25, 26314411/1000000000, 11357817/1000000⟩,
  ⟨130, 139, 183/100, 12668267/500000000, 11789827/1000000⟩]
theorem ok4_10 : b4_10.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_11 : List Blk := [
  ⟨140, 150, 181/100, 24240519/1000000000, 12247449/1000000⟩,
  ⟨151, 161, 9/5, 23370233/1000000000, 6344289/500000⟩,
  ⟨162, 172, 89/50, 22447919/1000000000, 6557439/500000⟩]
theorem ok4_11 : b4_11.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_12 : List Blk := [
  ⟨173, 184, 177/100, 1354147/62500000, 678233/50000⟩,
  ⟨185, 196, 44/25, 5237141/250000000, 14⟩,
  ⟨197, 209, 44/25, 20358177/1000000000, 14456833/1000000⟩]
theorem ok4_12 : b4_12.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4_13 : List Blk := [
  ⟨210, 213, 7/4, 5018003/250000000, 364863/25000⟩]
theorem ok4_13 : b4_13.all (D4.good (1915853/500000) (8)) = true := by decide +kernel
def b4 : List Blk := b4_0 ++ b4_1 ++ b4_2 ++ b4_3 ++ b4_4 ++ b4_5 ++ b4_6 ++ b4_7 ++ b4_8 ++ b4_9 ++ b4_10 ++ b4_11 ++ b4_12 ++ b4_13
theorem cov4 : covers 5 213 b4 = true := by decide +kernel
theorem ok4 : b4.all (D4.good (1915853/500000) (8)) = true := by
  simp only [b4, List.all_append, Bool.and_eq_true]
  exact ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨ok4_0, ok4_1⟩, ok4_2⟩, ok4_3⟩, ok4_4⟩, ok4_5⟩, ok4_6⟩, ok4_7⟩, ok4_8⟩, ok4_9⟩, ok4_10⟩, ok4_11⟩, ok4_12⟩, ok4_13⟩
theorem special4_4 : D4.test₂ 4 (16209/15625) (333/100) (166372689/1000000000) = true := by decide +kernel
theorem first4 : (766341/200000 : ℚ) ≤ j 3 ∧ j 3 ≤ (1915853/500000 : ℚ) ∧ 0 < j 3 ∧ Φ 3 (j 3) = 0 :=
  j_mem (M := 30) (by norm_num) (by decide +kernel)
end Bessel
end

section
open Real
namespace Bessel
set_option maxRecDepth 100000

/-! ### Dimension 5 -/
def n5 : List (List ℕ) :=
  [[32768,73619,73622,100096,126569,126572,152613,178652,178655,204553,230449,230472,256303,282133,282156,307955,333752,333775,359554,385331,385354,411120,436885,436908,462666,488422,488445,524288],
   [40131,67280,94427,94430,121721,149011,149014,175452,201888,201911,228046,254180,254203,280197,306190,306213,332128,358042,358065,383932,409798,409821,435656,461490,461513,487326,513138,513161,524288],
   [56754,85622,114489,114492,142583,170673,170676,197547,224417,224440,250853,277265,277288,303477,329664,329687,355747,381805,381828,407807,433784,433807,459731,485653,485676,524288],
   [73270,103667,134062,134065,162919,191772,191775,219087,246398,246421,273129,299836,299859,326261,352661,352684,378905,405125,405148,431253,457357,457380,483407,509432,509455,524288],
   [89737,121511,153284,153287,182860,212432,212455,240200,267944,267967,294977,321986,322009,348634,375257,375280,401674,428066,428089,454332,480573,480596,524288],
   [106179,139211,172241,172244,202504,232762,232785,260960,289133,289156,316470,343782,343805,370658,397510,397533,424106,450677,450700,477088,503475,503498,524288],
   [122605,156797,190987,190990,221903,252815,252838,281431,310023,310046,337661,365275,365298,392383,419466,419489,446246,473001,473024,522176,524288],
   [139021,174288,209553,209576,241106,272635,272658,301659,330658,330681,358595,386508,386531,413847,441161,441184,468127,495068,495091,524288],
   [155431,191709,227985,228008,260133,292257,292280,321677,351073,351096,379304,407511,407534,435081,462626,462649,489779,516907,516930,524288],
   [171835,209067,246297,246320,279015,311708,311731,341514,371295,371318,399816,428312,428335,456110,483884,483907,524288],
   [188236,226371,264504,264527,297769,331010,331033,361190,391345,391368,420150,448931,448954,476956,504956,504979,524288],
   [204635,243628,282620,282643,316412,350180,350203,380724,411244,411267,440328,469387,469410,518562,524288],
   [221031,260844,300656,300679,334956,369232,369255,400131,431005,431028,460362,489695,489718,524288],
   [237425,278023,318620,318643,353411,388178,388201,419423,450643,450666,480268,509869,509892,524288],
   [253818,295170,336520,336543,371787,407029,407052,438610,470167,470190,519342,524288],
   [270210,312287,354362,354385,390089,425792,425815,457702,489588,489611,524288],
   [286601,329377,372151,372174,408326,444477,444500,476708,508914,508937,524288],
   [302992,346443,389892,389915,426502,463088,463111,512263,524288],
   [319381,363486,407590,407613,444623,481631,481654,524288],
   [335771,380509,425246,425269,462692,500113,500136,524288],
   [352159,397513,442865,442888,480713,518536,518559,524288],
   [368547,414499,460450,460473,509625,524288],
   [384935,431469,478001,478024,524288],
   [401323,448423,495522,495545,524288],
   [417710,465363,513015,513038,524288],
   [434097,483249,524288],
   [450484,499636,524288],
   [466871,516023,524288],
   [483257,524288],
   [499643,524288]]
def z5 : List (List ℕ) :=
  [[73619,126569,178652,230449,282133,333752,385331,436885,488422],
   [94427,149011,201888,254180,306190,358042,409798,461490,513138],
   [114489,170673,224417,277265,329664,381805,433784,485653],
   [134062,191772,246398,299836,352661,405125,457357,509432],
   [153284,212432,267944,321986,375257,428066,480573],
   [172241,232762,289133,343782,397510,450677,503475],
   [190987,252815,310023,365275,419466,473001],
   [209553,272635,330658,386508,441161,495068],
   [227985,292257,351073,407511,462626,516907],
   [246297,311708,371295,428312,483884],
   [264504,331010,391345,448931,504956],
   [282620,350180,411244,469387],
   [300656,369232,431005,489695],
   [318620,388178,450643,509869],
   [336520,407029,470167],
   [354362,425792,489588],
   [372151,444477,508914],
   [389892,463088],
   [407590,481631],
   [425246,500113],
   [442865,518536],
   [460450],
   [478001],
   [495522],
   [513015],
   [],
   [],
   [],
   [],
   []]
def m5 (l : ℕ) : ℕ := (l+1)*(l+2)*(2*l+3)/6
def q5 (i : ℕ) : ℚ := if i = 2 then 5/9 else if i = 3 then 175/243 else if i = 4 then 875/5832 else 0
def D5 : Data := ⟨4, m5, 56, 32, n5, z5, 9/5, 4, q5⟩
theorem table5 : goods 4 56 32 0 n5 z5 = true := by decide +kernel
def b5_0 : List Blk := [
  ⟨6, 6, 203/50, 28984937/200000000, 2047673/1000000⟩,
  ⟨7, 7, 197/50, 135922469/1000000000, 2177907/1000000⟩,
  ⟨8, 8, 96/25, 128516459/1000000000, 2297397/1000000⟩]
theorem ok5_0 : b5_0.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_1 : List Blk := [
  ⟨9, 9, 94/25, 61223659/500000000, 96329/40000⟩,
  ⟨10, 10, 369/100, 29303193/250000000, 2511887/1000000⟩,
  ⟨11, 11, 91/25, 113007827/1000000000, 2609499/1000000⟩]
theorem ok5_1 : b5_1.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_2 : List Blk := [
  ⟨12, 12, 179/50, 170021/1562500, 2701921/1000000⟩,
  ⟨13, 13, 177/50, 105492713/1000000000, 697457/250000⟩,
  ⟨14, 14, 7/2, 6399259/62500000, 574753/200000⟩]
theorem ok5_2 : b5_2.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_3 : List Blk := [
  ⟨15, 16, 343/100, 48499641/500000000, 1515717/500000⟩,
  ⟨17, 18, 337/100, 18489479/200000000, 397209/125000⟩,
  ⟨19, 20, 83/25, 5537079/62500000, 662891/200000⟩]
theorem ok5_3 : b5_3.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_4 : List Blk := [
  ⟨21, 22, 327/100, 10634427/125000000, 688651/200000⟩,
  ⟨23, 25, 321/100, 80682661/1000000000, 3623899/1000000⟩,
  ⟨26, 28, 79/25, 76997081/1000000000, 947989/250000⟩]
theorem ok5_4 : b5_4.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_5 : List Blk := [
  ⟨29, 31, 78/25, 73903521/1000000000, 987381/250000⟩,
  ⟨32, 35, 307/100, 35138477/500000000, 4145981/1000000⟩,
  ⟨36, 39, 303/100, 33626383/500000000, 2164691/500000⟩]
theorem ok5_5 : b5_5.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_6 : List Blk := [
  ⟨40, 44, 149/50, 63876987/1000000000, 2271701/500000⟩,
  ⟨45, 49, 147/50, 61065789/1000000000, 4743277/1000000⟩,
  ⟨50, 55, 29/10, 29104853/500000000, 4967583/1000000⟩]
theorem ok5_6 : b5_6.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_7 : List Blk := [
  ⟨56, 62, 143/50, 11076501/200000000, 1302857/250000⟩,
  ⟨63, 70, 141/50, 10526963/200000000, 2735327/500000⟩,
  ⟨71, 79, 139/50, 24999169/500000000, 5741837/1000000⟩]
theorem ok5_7 : b5_7.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_8 : List Blk := [
  ⟨80, 89, 137/50, 9498119/200000000, 1505553/250000⟩,
  ⟨90, 100, 271/100, 2830389/62500000, 3154787/500000⟩,
  ⟨101, 112, 67/25, 8641439/200000000, 3301089/500000⟩]
theorem ok5_8 : b5_8.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_9 : List Blk := [
  ⟨113, 126, 66/25, 20495253/500000000, 216271/31250⟩,
  ⟨127, 141, 261/100, 39081507/1000000000, 452447/62500⟩,
  ⟨142, 158, 129/50, 37228363/1000000000, 7576399/1000000⟩]
theorem ok5_9 : b5_9.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_10 : List Blk := [
  ⟨159, 177, 51/20, 35450547/1000000000, 7928469/1000000⟩,
  ⟨178, 198, 63/25, 33758919/1000000000, 829213/100000⟩,
  ⟨199, 221, 249/100, 32158191/1000000000, 135387/15625⟩]
theorem ok5_10 : b5_10.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_11 : List Blk := [
  ⟨222, 246, 247/100, 30773503/1000000000, 9044281/1000000⟩,
  ⟨247, 274, 61/25, 2931289/100000000, 2360697/250000⟩,
  ⟨275, 304, 121/50, 5612749/200000000, 4921749/500000⟩]
theorem ok5_11 : b5_11.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_12 : List Blk := [
  ⟨305, 337, 12/5, 13433971/500000000, 10257747/1000000⟩,
  ⟨338, 373, 237/100, 25621701/1000000000, 5341381/500000⟩,
  ⟨374, 411, 47/20, 12283551/500000000, 2221093/200000⟩]
theorem ok5_12 : b5_12.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_13 : List Blk := [
  ⟨412, 452, 233/100, 2945741/125000000, 2884001/250000⟩,
  ⟨453, 496, 231/100, 22617603/1000000000, 2993179/250000⟩,
  ⟨497, 543, 23/10, 21815419/1000000000, 2482847/200000⟩]
theorem ok5_13 : b5_13.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_14 : List Blk := [
  ⟨544, 594, 57/25, 20952141/1000000000, 2573621/200000⟩,
  ⟨595, 648, 113/50, 2013849/100000000, 13323859/1000000⟩,
  ⟨649, 705, 9/4, 4864421/250000000, 13780839/1000000⟩]
theorem ok5_14 : b5_14.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_15 : List Blk := [
  ⟨706, 765, 223/100, 18731097/1000000000, 14238511/1000000⟩,
  ⟨766, 829, 111/50, 283103/15625000, 14703537/1000000⟩,
  ⟨830, 896, 11/5, 13969/800000, 7583911/500000⟩]
theorem ok5_15 : b5_15.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5_16 : List Blk := [
  ⟨897, 966, 219/100, 8458649/500000000, 3907787/250000⟩,
  ⟨967, 1031, 109/50, 8224313/500000000, 16043661/1000000⟩]
theorem ok5_16 : b5_16.all (D5.good (449341/100000) (10454927/1000000)) = true := by decide +kernel
def b5 : List Blk := b5_0 ++ b5_1 ++ b5_2 ++ b5_3 ++ b5_4 ++ b5_5 ++ b5_6 ++ b5_7 ++ b5_8 ++ b5_9 ++ b5_10 ++ b5_11 ++ b5_12 ++ b5_13 ++ b5_14 ++ b5_15 ++ b5_16
theorem cov5 : covers 6 1031 b5 = true := by decide +kernel
theorem ok5 : b5.all (D5.good (449341/100000) (10454927/1000000)) = true := by
  simp only [b5, List.all_append, Bool.and_eq_true]
  exact ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨ok5_0, ok5_1⟩, ok5_2⟩, ok5_3⟩, ok5_4⟩, ok5_5⟩, ok5_6⟩, ok5_7⟩, ok5_8⟩, ok5_9⟩, ok5_10⟩, ok5_11⟩, ok5_12⟩, ok5_13⟩, ok5_14⟩, ok5_15⟩, ok5_16⟩
theorem special5_4 : D5.test₂ 4 (31/30) (9/2) (17492617/100000000) = true := by decide +kernel
theorem special5_5 : D5.test₂ 5 (41/40) (9/2) (167043781/1000000000) = true := by decide +kernel
theorem first5 : (4493409/1000000 : ℚ) ≤ j 4 ∧ j 4 ≤ (449341/100000 : ℚ) ∧ 0 < j 4 ∧ Φ 4 (j 4) = 0 :=
  j_mem (M := 30) (by norm_num) (by decide +kernel)
end Bessel
end

section
/-! ### The sharp shift bound for every k in dimensions two to five -/
open Real Set Filter Topology
open scoped ENNReal
namespace Bessel

theorem q2_nonneg (i : ℕ) : 0 ≤ q2 i := by unfold q2; split_ifs <;> norm_num
theorem q3_nonneg (i : ℕ) : 0 ≤ q3 i := by unfold q3; split_ifs <;> norm_num
theorem q4_nonneg (i : ℕ) : 0 ≤ q4 i := by unfold q4; split_ifs <;> norm_num
theorem q5_nonneg (i : ℕ) : 0 ≤ q5 i := by unfold q5; split_ifs <;> norm_num

theorem half_power {X a : ℝ} (hX : 0 ≤ X) (n : ℕ) (h : a^2 ≤ X^n) : a ≤ X^((n:ℝ)/2) := by
  refine (le_abs_self a).trans (abs_le_of_sq_le_sq ?_ (by positivity))
  rwa [← rpow_natCast (X^((n:ℝ)/2)), ← rpow_mul hX, show (n:ℝ)/2*((2:ℕ):ℝ) = n by push_cast; ring,
    rpow_natCast]

theorem valid2 : D2.Valid where
  hc := by decide
  hR := by norm_num [D2]
  hs := by norm_num [D2]
  hq := q2_nonneg
  h2 := by decide
  grow := by
    intro l hl
    have : 14 ≤ l := hl
    simp only [D2, m2]; split_ifs <;> omega
  table := table2
  poly := by
    intro w hw
    have e : (((1:ℕ):ℝ)+1)/2+2 = (3:ℕ) := by norm_num
    have i : Finset.Icc 2 3 = {2, 3} := by decide
    simp only [D2]
    rw [e, rpow_natCast, i]
    norm_num [q2]
    nlinarith

theorem valid3 : D3.Valid where
  hc := by decide
  hR := by norm_num [D3]
  hs := by norm_num [D3]
  hq := q3_nonneg
  h2 := by decide
  grow := by
    intro l hl
    have : 18 ≤ l := hl
    simp only [D3, m3]; omega
  table := table3
  poly := by
    intro w hw
    have e : (((2:ℕ):ℝ)+1)/2+2 = ((7:ℕ):ℝ)/2 := by norm_num
    have i : Finset.Icc 2 3 = {2, 3} := by decide
    simp only [D3]
    rw [e, i]
    norm_num [q3]
    set y := 3*w/7 with hy
    have y0 : 0 ≤ y := by positivity
    have hw' : w = 7*y/3 := by rw [hy]; ring
    have b := half_power (X := 1+y) (a := 1+7/2*y+35/8*y^2+35/16*y^3) (by positivity) 7 (by
      have : 0 ≤ (1+y)^7-(1+7/2*y+35/8*y^2+35/16*y^3)^2 := by
        ring_nf; positivity
      linarith)
    have e2 : (7/3+w)/(7/3) = 1+y := by rw [hw']; ring
    rw [e2]
    push_cast at b
    rw [hw']
    nlinarith

theorem valid4 : D4.Valid where
  hc := by decide
  hR := by norm_num [D4]
  hs := by norm_num [D4]
  hq := q4_nonneg
  h2 := by decide
  grow := by
    intro l hl
    have : 24 ≤ l := hl
    simp only [D4, m4]; nlinarith
  table := table4
  poly := by
    intro w hw
    have e : (((3:ℕ):ℝ)+1)/2+2 = (4:ℕ) := by norm_num
    have i : Finset.Icc 2 4 = {2, 3, 4} := by decide
    simp only [D4]
    rw [e, rpow_natCast, i]
    norm_num [q4]
    nlinarith

theorem valid5 : D5.Valid where
  hc := by decide
  hR := by norm_num [D5]
  hs := by norm_num [D5]
  hq := q5_nonneg
  h2 := by decide
  grow := by
    intro l hl
    have h30 : 30 ≤ l := hl
    simp only [D5, m5]
    have a : 6 ∣ (l+1)*(l+2)*(2*l+3) := by
      have : ∀ n, 6 ∣ (n+1)*(n+2)*(2*n+3) := by
        intro n
        induction n with
        | zero => decide
        | succ n ih =>
          have : (n+1+1)*(n+1+2)*(2*(n+1)+3) = (n+1)*(n+2)*(2*n+3)+6*(n+2)^2 := by ring
          rw [this]; exact dvd_add ih (dvd_mul_right _ _)
      exact this l
    have b : 6 ∣ (l+1+1)*(l+1+2)*(2*(l+1)+3) := by
      have : (l+1+1)*(l+1+2)*(2*(l+1)+3) = (l+1)*(l+2)*(2*l+3)+6*(l+2)^2 := by ring
      rw [this]; exact dvd_add a (dvd_mul_right _ _)
    obtain ⟨u, hu⟩ := a
    obtain ⟨v, hv⟩ := b
    rw [hu, hv, Nat.mul_div_cancel_left _ (by norm_num), Nat.mul_div_cancel_left _ (by norm_num)]
    nlinarith
  table := table5
  poly := by
    intro w hw
    have e : (((4:ℕ):ℝ)+1)/2+2 = ((9:ℕ):ℝ)/2 := by norm_num
    have i : Finset.Icc 2 4 = {2, 3, 4} := by decide
    simp only [D5]
    rw [e, i]
    norm_num [q5]
    set y := 5*w/9 with hy
    have y0 : 0 ≤ y := by positivity
    have hw' : w = 9*y/5 := by rw [hy]; ring
    have b := half_power (X := 1+y) (a := 1+9/2*y+63/8*y^2+105/16*y^3+315/128*y^4) (by positivity) 9 (by
      have : 0 ≤ (1+y)^9-(1+9/2*y+63/8*y^2+105/16*y^3+315/128*y^4)^2 := by
        ring_nf; positivity
      linarith)
    have e2 : (9/5+w)/(9/5) = 1+y := by rw [hw']; ring
    rw [e2]
    push_cast at b
    rw [hw']
    nlinarith

/-- What the theorems assume about a domain with the volume of the unit ball in dimension c+1. -/
structure Known (c : ℕ) (m : ℕ → ℕ) (P₁ : ℝ) (eig : ℕ → ℝ) : Prop extends Domain c m eig where
  ordered : Monotone eig
  /-- Faber and Krahn. -/
  fk : (j c)^2 ≤ eig 0
  /-- Hong, Krahn and Szegő. -/
  hks : 2^((2:ℝ)/(c+1))*(j c)^2 ≤ eig 1
  /-- Inequality (2.1). -/
  berezin : ∀ z : ℝ, 0 < z → ∀ s : Finset ℕ, ∑ i ∈ s, max (z-eig i) 0 ≤
    z/(((c:ℝ)+1)/2+1)*(z/P₁)^(((c:ℝ)+1)/2)*(1-Shift.D (c+1) z)

/-- M_*(k) = λ₁(B) + p/(p+1) P₁ (k^{1/p}-1). -/
noncomputable def Mstar (c : ℕ) (P₁ k : ℝ) : ℝ :=
  (j c)^2+((c:ℝ)+1)/(c+3)*(P₁*(k^((2:ℝ)/(c+1))-1))

/-- The high range from one energy z₀. -/
theorem high_range {c : ℕ} {P₁ z₀ : ℝ} {eig : ℕ → ℝ} (P0 : 0 < P₁)
    (berezin : ∀ z : ℝ, 0 < z → ∀ s : Finset ℕ, ∑ i ∈ s, max (z-eig i) 0 ≤
      z/(((c:ℝ)+1)/2+1)*(z/P₁)^(((c:ℝ)+1)/2)*(1-Shift.D (c+1) z))
    (hA : 0 < (j c)^2-((c:ℝ)+1)/(c+3)*P₁) (hz : (j c)^2-((c:ℝ)+1)/(c+3)*P₁ < z₀)
    (test : (((c:ℝ)+1)/2+1)*((j c)^2-((c:ℝ)+1)/(c+3)*P₁) ≤ z₀*Shift.D (c+1) z₀)
    (I : Finset ℕ) (hI : 0 < I.card)
    (hk : z₀-((j c)^2-((c:ℝ)+1)/(c+3)*P₁) ≤ P₁*(I.card:ℝ)^((2:ℝ)/(c+1))) :
    (I.card:ℝ)*Mstar c P₁ I.card ≤ ∑ i ∈ I, eig i := by
  have e : (1:ℝ)/(((c:ℝ)+1)/2) = 2/(c+1) := by field_simp
  have := Shift.sharp_shift eig (d := (c:ℝ)+1) (by positivity) hA P0 hz test berezin I hI (by rwa [e])
  rw [e] at this
  refine le_of_eq_of_le ?_ this
  rw [Mstar]; congr 1
  have : ((c:ℝ)+1)/2/(((c:ℝ)+1)/2+1) = ((c:ℝ)+1)/(c+3) := by field_simp; ring
  rw [this]; ring

/-! Lower and upper bounds for roots of k. -/
theorem root_le {k r : ℝ} (hk : 0 ≤ k) (hr : 0 ≤ r) (n : ℕ) (hn : n ≠ 0) (h : k^2 ≤ r^n) :
    k^((2:ℝ)/n) ≤ r := by
  refine le_of_pow_le_pow_left₀ hn hr ?_
  rwa [← rpow_natCast (k^((2:ℝ)/n)), ← rpow_mul hk, div_mul_cancel₀ _ (by exact_mod_cast hn), rpow_ofNat]
theorem le_root {k r : ℝ} (hk : 0 ≤ k) (n : ℕ) (hn : n ≠ 0) (h : r^n ≤ k^2) :
    r ≤ k^((2:ℝ)/n) := by
  refine le_of_pow_le_pow_left₀ hn (by positivity) ?_
  rwa [← rpow_natCast (k^((2:ℝ)/n)), ← rpow_mul hk, div_mul_cancel₀ _ (by exact_mod_cast hn), rpow_ofNat]

/-- The bound for the first k eigenvalues. -/
def Sharp (c : ℕ) (P₁ : ℝ) (eig : ℕ → ℝ) (k : ℕ) : Prop :=
  k*Mstar c P₁ k ≤ ∑ i ∈ Finset.range k, eig i

theorem one {c : ℕ} {P₁ : ℝ} {eig : ℕ → ℝ} (h : (j c)^2 ≤ eig 0) : Sharp c P₁ eig 1 := by
  simp [Sharp, Mstar, h]

theorem mid {D : Data} (V : D.Valid) {B P : ℚ} {bl : List Blk} {a e k : ℕ} (ha : 0 < a)
    (cov : covers a e bl = true) (ok : bl.all (D.good B P) = true)
    (hB : j D.c ≤ B) (hB0 : 0 ≤ j D.c) {P₁ : ℝ} (hP0 : 0 ≤ P₁) (hP : P₁ ≤ P)
    {eig : ℕ → ℝ} (O : Domain D.c D.m eig) (h1 : a ≤ k) (h2 : k ≤ e) : Sharp D.c P₁ eig k := by
  have := D.range V ha cov ok hB hB0 hP0 hP O (Finset.range k) (by simpa) (by simpa)
  rw [Finset.card_range] at this
  exact this.le

theorem large {c : ℕ} {P₁ : ℝ} (z₀ : ℝ) {eig : ℕ → ℝ} {m : ℕ → ℕ} (K : Known c m P₁ eig) (P0 : 0 < P₁)
    (hA : 0 < (j c)^2-((c:ℝ)+1)/(c+3)*P₁) (hz : (j c)^2-((c:ℝ)+1)/(c+3)*P₁ < z₀)
    (r : ℝ) (hr : √(((c:ℝ)+1)^2+48*z₀/((c:ℝ)+1+2)) ≤ r)
    (test : (((c:ℝ)+1)/2+1)*((j c)^2-((c:ℝ)+1)/(c+3)*P₁) ≤ z₀*(2*(c+1)/(c+1+r)))
    {k : ℕ} (hk0 : 0 < k)
    (hk : z₀-((j c)^2-((c:ℝ)+1)/(c+3)*P₁) ≤ P₁*(k:ℝ)^((2:ℝ)/(c+1))) : Sharp c P₁ eig k := by
  have := high_range (z₀ := z₀) P0 K.berezin hA hz (test.trans ?_) (Finset.range k) (by simpa)
    (by rwa [Finset.card_range])
  · rwa [Finset.card_range] at this
  · unfold Shift.D
    have : 0 < z₀ := hA.trans hz
    gcongr

/-- Dimension two. P₁ = 4, and the bound is λ₁(B) + 2(k-1). -/
theorem two {eig : ℕ → ℝ} (K : Known 1 m2 4 eig) {k : ℕ} (hk : 1 ≤ k) :
    k*((j 1)^2+2*((k:ℝ)-1)) ≤ ∑ i ∈ Finset.range k, eig i := by
  obtain ⟨a, b, j0, _⟩ := first2
  push_cast at a b
  have a2 := pow_le_pow_left₀ (by norm_num) a 2
  have b2 := pow_le_pow_left₀ j0.le b 2
  have S : Sharp 1 4 eig k := by
    rcases lt_or_ge k 2 with h | h
    · obtain rfl : k = 1 := by omega
      exact one K.fk
    rcases lt_or_ge k 12 with h' | h'
    · exact mid valid2 (by norm_num) cov2 ok2 first2.2.1 j0.le (by norm_num) (by norm_num)
        K.toDomain h (by omega)
    · have hk' : (12:ℝ) ≤ k := by exact_mod_cast h'
      refine large 51.78 K (by norm_num) ?_ ?_ 25.01 ?_ ?_ (by omega) ?_
      · norm_num at a2 ⊢; linarith
      · norm_num at b2 ⊢; linarith
      · rw [sqrt_le_left (by norm_num)]; norm_num
      · norm_num at b2 ⊢; linarith
      · norm_num at a2 ⊢; linarith
  unfold Sharp Mstar at S
  norm_num at S
  linarith

/-- Dimension three, with P₁³ = 81π²/4. -/
theorem three {eig : ℕ → ℝ} {P₁ : ℝ} (P0 : 0 < P₁) (hP : P₁^3 = 81*π^2/4)
    (K : Known 2 m3 P₁ eig) {k : ℕ} (hk : 1 ≤ k) : Sharp 2 P₁ eig k := by
  obtain ⟨a, b, j0, _⟩ := first3
  push_cast at a b
  have a2 := pow_le_pow_left₀ (by norm_num) a 2
  have b2 := pow_le_pow_left₀ j0.le b 2
  have p1 := pi_gt_d6
  have p2 := pi_lt_d6
  have lo : 5.84666 ≤ P₁ := by
    refine le_of_pow_le_pow_left₀ (n := 3) (by norm_num) P0.le ?_
    rw [hP]; nlinarith
  have up : P₁ ≤ 5.84667 := by
    refine le_of_pow_le_pow_left₀ (n := 3) (by norm_num) (by norm_num) ?_
    rw [hP]; nlinarith
  have ex : ((2:ℝ)/(((2:ℕ):ℝ)+1)) = 2/(3:ℕ) := by norm_num
  rcases lt_or_ge k 3 with h | h
  · have : k = 1 ∨ k = 2 := by omega
    rcases this with rfl | rfl
    · exact one K.fk
    · have h2 := K.hks
      have h1 := K.fk
      have r1 := le_root (k := 2) (r := 1.58) (by norm_num) 3 (by norm_num) (by norm_num)
      have r2 := root_le (k := 2) (r := 1.59) (by norm_num) (by norm_num) 3 (by norm_num) (by norm_num)
      unfold Sharp Mstar
      rw [Finset.sum_range_succ, Finset.sum_range_one]
      push_cast at *
      norm_num at h2 r1 r2 a2 b2 ⊢
      nlinarith
  rcases lt_or_ge k 49 with h' | h'
  · exact mid valid3 (by norm_num) cov3 ok3 first3.2.1 j0.le P0.le (by norm_num at up ⊢; linarith)
      K.toDomain h (by omega)
  · have hk' : (49:ℝ) ≤ k := by exact_mod_cast h'
    have r1 := le_root (k := k) (r := 13.39) (by positivity) 3 (by norm_num) (by nlinarith)
    refine large 84 K P0 ?_ ?_ 28.56 ?_ ?_ (by omega) ?_
    · norm_num at a2 up ⊢; linarith
    · norm_num at b2 lo ⊢; linarith
    · rw [sqrt_le_left (by norm_num)]; norm_num
    · norm_num at b2 lo ⊢; linarith
    · rw [ex]; norm_num at a2 r1 lo up ⊢; nlinarith

/-- Dimension four. P₁ = 8. -/
theorem four {eig : ℕ → ℝ} (K : Known 3 m4 8 eig) {k : ℕ} (hk : 1 ≤ k) : Sharp 3 8 eig k := by
  obtain ⟨a, b, j0, _⟩ := first4
  push_cast at a b
  have a2 := pow_le_pow_left₀ (by norm_num) a 2
  have b2 := pow_le_pow_left₀ j0.le b 2
  have ex : ((2:ℝ)/(((3:ℕ):ℝ)+1)) = 2/(4:ℕ) := by norm_num
  have h2 := K.hks
  have h1 := K.fk
  have r1 := le_root (k := 2) (r := 1.414213) (by norm_num) 4 (by norm_num) (by norm_num)
  have r2 := root_le (k := 2) (r := 1.41422) (by norm_num) (by norm_num) 4 (by norm_num) (by norm_num)
  have r3 := root_le (k := 3) (r := 1.7321) (by norm_num) (by norm_num) 4 (by norm_num) (by norm_num)
  have r4 := root_le (k := 4) (r := 2) (by norm_num) (by norm_num) 4 (by norm_num) (by norm_num)
  have m2 : 1.414213*(j 3)^2 ≤ eig 1 := by
    refine le_trans ?_ h2
    rw [ex]; gcongr
  have o2 : eig 1 ≤ eig 2 := K.ordered (by norm_num)
  have o3 : eig 2 ≤ eig 3 := K.ordered (by norm_num)
  rcases lt_or_ge k 5 with h | h
  · have : k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 := by omega
    rcases this with rfl | rfl | rfl | rfl
    · exact one K.fk
    · unfold Sharp Mstar
      rw [ex]
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]
      push_cast at *
      norm_num at m2 r1 r2 r3 r4 a2 b2 ⊢
      linarith
    · unfold Sharp Mstar
      rw [ex]
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]
      push_cast at *
      norm_num at m2 r1 r2 r3 r4 a2 b2 ⊢
      linarith
    · by_contra c
      unfold Sharp Mstar at c
      rw [ex] at c
      set M := (∑ i ∈ Finset.range 4, eig i)/4 with hM
      have hM' : ∑ i ∈ Finset.range 4, eig i = 4*M := by rw [hM]; ring
      have cM : M < (j 3)^2+16/3 := by
        rw [hM'] at c
        push_cast at c r4
        norm_num at c r4
        linarith
      have := D4.block₂ valid4 special4_4 K.toDomain (Finset.range 4) (by simp) (by norm_num)
        (M := M) (by rw [hM']; simp) (i₀ := 0) (by simp) (by
          simp only [Finset.sum_range_succ, Finset.sum_range_zero] at hM'
          push_cast
          norm_num at m2 a2 b2 ⊢
          linarith)
      push_cast at this
      norm_num at this b2
      linarith
  rcases lt_or_ge k 214 with h' | h'
  · exact mid valid4 (by norm_num) cov4 ok4 first4.2.1 j0.le (by norm_num) (by norm_num)
      K.toDomain h (by omega)
  · have hk' : (214:ℝ) ≤ k := by exact_mod_cast h'
    have r1 := le_root (k := k) (r := 14.62873) (by positivity) 4 (by norm_num) (by nlinarith)
    refine large 126.378 K (by norm_num) ?_ ?_ 32.0473 ?_ ?_ (by omega) ?_
    · norm_num at a2 ⊢; linarith
    · norm_num at b2 ⊢; linarith
    · rw [sqrt_le_left (by norm_num)]; norm_num
    · norm_num at b2 ⊢; linarith
    · rw [ex]; norm_num at a2 r1 ⊢; linarith

/-- Dimension five, with P₁⁵ = 4⁵(15/8)⁴π². The hypothesis `cone` is needed for k = 5 only. It is
the averaged Faber-Krahn inequality on cones, with R the energy of the length of the vector of the
first five eigenfunctions. -/
theorem five {eig : ℕ → ℝ} {P₁ : ℝ} (P0 : 0 < P₁) (hP : P₁^5 = 4^5*(15/8)^4*π^2)
    (K : Known 4 m5 P₁ eig)
    (cone : ∃ R, eig 0 ≤ R ∧ (j 4)^2*4^((2:ℝ)/5) ≤
      R+181/46*((∑ i ∈ Finset.range 5, eig i)/5-R)) {k : ℕ} (hk : 1 ≤ k) : Sharp 4 P₁ eig k := by
  obtain ⟨a, b, j0, _⟩ := first5
  push_cast at a b
  have a2 := pow_le_pow_left₀ (by norm_num) a 2
  have b2 := pow_le_pow_left₀ j0.le b 2
  have p1 := pi_gt_d6
  have p2 := pi_lt_d6
  have lo : 10.454924 ≤ P₁ := by
    refine le_of_pow_le_pow_left₀ (n := 5) (by norm_num) P0.le ?_
    rw [hP]; nlinarith
  have up : P₁ ≤ 10.454927 := by
    refine le_of_pow_le_pow_left₀ (n := 5) (by norm_num) (by norm_num) ?_
    rw [hP]; nlinarith
  have ex : ((2:ℝ)/(((4:ℕ):ℝ)+1)) = 2/(5:ℕ) := by norm_num
  have ex' : ((2:ℝ)/((5:ℕ):ℝ)) = 2/5 := by norm_num
  have h2 := K.hks
  have h1 := K.fk
  have r1 := le_root (k := 2) (r := 1.3195) (by norm_num) 5 (by norm_num) (by norm_num)
  have r2 := root_le (k := 2) (r := 1.3196) (by norm_num) (by norm_num) 5 (by norm_num) (by norm_num)
  have r3 := root_le (k := 3) (r := 1.5519) (by norm_num) (by norm_num) 5 (by norm_num) (by norm_num)
  have r4 := root_le (k := 4) (r := 1.741102) (by norm_num) (by norm_num) 5 (by norm_num) (by norm_num)
  have r5 := root_le (k := 5) (r := 1.903654) (by norm_num) (by norm_num) 5 (by norm_num) (by norm_num)
  have r41 := le_root (k := 4) (r := 1) (by norm_num) 5 (by norm_num) (by norm_num)
  have r51 := le_root (k := 5) (r := 1) (by norm_num) 5 (by norm_num) (by norm_num)
  have hB : 20.19 < (j 4)^2 := by norm_num at a2 ⊢; linarith
  have m2 : 1.3195*(j 4)^2 ≤ eig 1 := by
    refine le_trans ?_ h2
    rw [ex]; gcongr
  have o2 : eig 1 ≤ eig 2 := K.ordered (by norm_num)
  have o3 : eig 2 ≤ eig 3 := K.ordered (by norm_num)
  rcases lt_or_ge k 6 with h | h
  · have : k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 ∨ k = 5 := by omega
    rcases this with rfl | rfl | rfl | rfl | rfl
    · exact one K.fk
    · unfold Sharp Mstar
      rw [ex]
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]
      push_cast at *
      norm_num at m2 r1 r2 r3 r4 a2 b2 ⊢
      nlinarith
    · unfold Sharp Mstar
      rw [ex]
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]
      push_cast at *
      norm_num at m2 r1 r2 r3 r4 a2 b2 ⊢
      nlinarith
    · -- k = 4
      have step (M : ℝ) (hM : ∑ i ∈ Finset.range 4, eig i = 4*M)
          (le : M ≤ (j 4)^2+5/7*P₁*(4^((2:ℝ)/5)-1)) : 9/10*M < eig 0 := by
        by_contra! c
        have := D5.block₂ valid5 special5_4 K.toDomain (Finset.range 4) (by simp) (by norm_num)
          (M := M) (by rw [hM]; simp) (i₀ := 0) (by simp) (by push_cast; linarith)
        rw [ex'] at r4 r41
        have q : P₁*(4^((2:ℝ)/5)-1) ≤ 10.454927*0.741102 := by
          apply mul_le_mul up <;> linarith
        push_cast at this
        norm_num at this b2 q
        linarith
      have := Shift.five_four hB hP o2 o3 (l₁ := eig 0) (by
        rw [ex, ex'] at h2; exact h2) (by
        intro le
        refine step _ ?_ le
        simp only [Finset.sum_range_succ, Finset.sum_range_zero]; ring)
      unfold Sharp Mstar
      rw [ex, ex']
      simp only [Finset.sum_range_succ, Finset.sum_range_zero]
      push_cast
      norm_num at this ⊢
      linarith
    · -- k = 5
      obtain ⟨R, hR, hc⟩ := cone
      set M := (∑ i ∈ Finset.range 5, eig i)/5 with hMd
      have hM : ∑ i ∈ Finset.range 5, eig i = 5*M := by rw [hMd]; ring
      have := Shift.five_five hB hP (M := M) (R := R) (by
        intro le
        refine lt_of_lt_of_le ?_ hR
        by_contra! c
        have := D5.block₂ valid5 special5_5 K.toDomain (Finset.range 5) (by simp) (by norm_num)
          (M := M) (by rw [hM]; simp) (i₀ := 0) (by simp) (by push_cast; linarith)
        rw [ex'] at r5 r51
        have q : P₁*(5^((2:ℝ)/5)-1) ≤ 10.454927*0.903654 := by
          apply mul_le_mul up <;> linarith
        push_cast at this
        norm_num at this b2 q
        linarith) hc
      unfold Sharp Mstar
      rw [ex, ex', hM]
      push_cast
      norm_num at this ⊢
      linarith
  rcases lt_or_ge k 1032 with h' | h'
  · exact mid valid5 (by norm_num) cov5 ok5 first5.2.1 j0.le P0.le (by norm_num at up ⊢; linarith)
      K.toDomain h (by omega)
  · have hk' : (1032:ℝ) ≤ k := by exact_mod_cast h'
    have r1 := le_root (k := k) (r := 16.04988) (by positivity) 5 (by norm_num) (by nlinarith)
    refine large 180.522 K P0 ?_ ?_ 35.5369 ?_ ?_ (by omega) ?_
    · norm_num at a2 up ⊢; linarith
    · norm_num at b2 lo ⊢; linarith
    · rw [sqrt_le_left (by norm_num)]; norm_num
    · norm_num at b2 lo ⊢; linarith
    · rw [ex]; norm_num at a2 r1 lo up ⊢; nlinarith

end Bessel
end

#print axioms Shift.sharp_shift
#print axioms Shift.five_four
#print axioms Shift.five_five
#print axioms Shift.root
#print axioms Shift.improves
#print axioms HeatTest.lower
#print axioms Bessel.ball_le
#print axioms Bessel.j_two
#print axioms Bessel.high_range
#print axioms Bessel.two
#print axioms Bessel.three
#print axioms Bessel.four
#print axioms Bessel.five
