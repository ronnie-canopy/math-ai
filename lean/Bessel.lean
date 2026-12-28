import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.SmoothSeries
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.NumberTheory.LSeries.HurwitzZetaValues
import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.Tactic
import Mathlib.Topology.Algebra.InfiniteSum.Real

/-!
Research notes for Lotfi Hermi. Rayleigh sums over Bessel zeros, and zeta values from ball traces.

For a natural number N put ν = (N-1)/2. `Φ N r` is Γ(ν+1)(2/r)^ν J_ν(r), defined by its power
series. Its positive zeros are those of J_ν. For the unit ball in dimension d and angular order l
take N = 2l+d-1. The squares of the zeros are the Dirichlet eigenvalues.

Main results, with no hypotheses.
* `rayleigh_four`, `rayleigh_six`: the sums of 1/j⁴ and 1/j⁶ over the zeros.
* `disc`: ζ(2) = 5/4 + 8 T₂ and ζ(3) = 5/12 + 12 T₂ + 32 T₃ for the traces of the unit disc.
* `three_ball`: ζ(2) = 16/9 - (8/3) T₂ and ζ(3) = 142/105 - (20/7) T₂ - (32/7) T₃.

The sums need no Hadamard product and no compact operators. A function orthogonal to all modes
with zeros below X has Rayleigh quotient at least X² (`above`). The proof corrects the function by
those modes so that it vanishes at the zeros of Φ(Xr), and then uses Jacobi's identity. Applied to
1-r² this gives both sums with explicit errors.

The first part, up to the spacing of the zeros, is the same as in Shift.lean. The shared checker
compiles each file alone.
-/

section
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
/-! ### The Rayleigh sums of fourth and sixth powers -/
open Real Set Filter Topology MeasureTheory intervalIntegral
namespace Bessel

/-- Positive zeros. -/
def zeros (N : ℕ) : Set ℝ := {r | 0 < r ∧ Φ N r = 0}

noncomputable def u (N : ℕ) (l r : ℝ) : ℝ := Φ N (l*r)
noncomputable def du (N : ℕ) (l r : ℝ) : ℝ := l*Ψ N (l*r)

theorem contΨ (N : ℕ) : Continuous (Ψ N) := by
  have := contφ₁ N; unfold Ψ; fun_prop
theorem cont_u (N : ℕ) (l : ℝ) : Continuous (u N l) := (contΦ N).comp (by fun_prop)
theorem cont_du (N : ℕ) (l : ℝ) : Continuous (du N l) :=
  continuous_const.mul ((contΨ N).comp (by fun_prop))
theorem deriv_u (N : ℕ) (l r : ℝ) : HasDerivAt (u N l) (du N l r) r := by
  have := (hasDerivΦ N (l*r)).comp r ((hasDerivAt_id r).const_mul l)
  exact this.congr_deriv (by simp [du, mul_comm])
theorem deriv_du (N : ℕ) {l r : ℝ} (hl : 0 < l) (hr : 0 < r) :
    HasDerivAt (du N l) (-(N/r)*du N l r-l^2*u N l r) r := by
  have := ((hasDerivΨ N (mul_pos hl hr).ne').comp r ((hasDerivAt_id r).const_mul l)).const_mul l
  refine this.congr_deriv ?_
  simp only [du, u]; field_simp

/-- The equation in divergence form. -/
theorem deriv_flux {N : ℕ} (hN : 1 ≤ N) {l r : ℝ} (hl : 0 < l) (hr : 0 < r) :
    HasDerivAt (fun r => r^N*du N l r) (-(l^2*(r^N*u N l r))) r := by
  refine ((hasDerivAt_pow N r).mul (deriv_du N hl hr)).congr_deriv ?_
  obtain ⟨n, rfl⟩ : ∃ n, N = n+1 := ⟨N-1, by omega⟩
  rw [Nat.add_sub_cancel, pow_succ]
  field_simp
  push_cast; ring

/-- Admissible functions with their derivatives. -/
structure Adm (f df : ℝ → ℝ) : Prop where
  c : Continuous f
  dc : Continuous df
  d : ∀ r, HasDerivAt f (df r) r
  one : f 1 = 0

noncomputable def ip (N : ℕ) (f g : ℝ → ℝ) : ℝ := ∫ r in (0:ℝ)..1, r^N*(f r*g r)

theorem adm_u {N : ℕ} {l : ℝ} (h : Φ N l = 0) : Adm (u N l) (du N l) :=
  ⟨cont_u N l, cont_du N l, deriv_u N l, by simp [u, h]⟩

/-- Fundamental theorem on [0,1] with derivative inside. -/
theorem ftc {F f : ℝ → ℝ} (hF : Continuous F) (hf : Continuous f)
    (h : ∀ r, 0 < r → r < 1 → HasDerivAt F (f r) r) : ∫ r in (0:ℝ)..1, f r = F 1-F 0 :=
  integral_eq_sub_of_hasDerivAt_of_le zero_le_one hF.continuousOn (fun r hr => h r hr.1 hr.2)
    (hf.intervalIntegrable 0 1)

theorem green {N : ℕ} (hN : 1 ≤ N) {l : ℝ} (hl : 0 < l) {f df : ℝ → ℝ} (h : Adm f df) :
    ip N (du N l) df = l^2*ip N (u N l) f := by
  have a := cont_u N l; have b := cont_du N l; have c := h.c; have d := h.dc
  have k := ftc (F := fun r => r^N*du N l r*f r)
    (f := fun r => -(l^2*(r^N*u N l r))*f r+r^N*du N l r*df r) (by fun_prop) (by fun_prop)
    (fun r hr _ => (deriv_flux hN hl hr).mul (h.d r))
  rw [h.one, zero_pow (by omega), intervalIntegral.integral_add
    (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _)] at k
  have e1 : ∫ r in (0:ℝ)..1, -(l^2*(r^N*u N l r))*f r = -(l^2*ip N (u N l) f) := by
    rw [ip, ← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_neg]
    congr 1; ext r; ring
  have e2 : ∫ r in (0:ℝ)..1, r^N*du N l r*df r = ip N (du N l) df := by
    rw [ip]; congr 1; ext r; ring
  rw [e1, e2] at k
  linarith

theorem ip_comm (N : ℕ) (f g : ℝ → ℝ) : ip N f g = ip N g f := by
  unfold ip; congr 1; ext r; ring

theorem orth {N : ℕ} (hN : 1 ≤ N) {i j : ℝ} (hi : i ∈ zeros N) (hj : j ∈ zeros N) (h : i ≠ j) :
    ip N (u N i) (u N j) = 0 := by
  have a := green hN hi.1 (adm_u hj.2)
  have b := green hN hj.1 (adm_u hi.2)
  rw [ip_comm, a, ip_comm N (u N j)] at b
  have : i^2-j^2 ≠ 0 := by
    intro c
    have : (i-j)*(i+j) = 0 := by linarith
    rcases mul_eq_zero.mp this with c | c
    · exact h (by linarith)
    · linarith [hi.1, hj.1]
  exact (mul_eq_zero.mp (by linarith : (i^2-j^2)*ip N (u N i) (u N j) = 0)).resolve_left this

theorem norm_sq {N : ℕ} (hN : 1 ≤ N) {l : ℝ} (h : l ∈ zeros N) :
    2*l^2*ip N (u N l) (u N l) = (du N l 1)^2 := by
  have a := cont_u N l; have b := cont_du N l
  have k := ftc (F := fun r => r*(r^N*(du N l r^2+l^2*u N l r^2))+(N-1)*(r^N*du N l r*u N l r))
    (f := fun r => 2*l^2*(r^N*(u N l r*u N l r))) (by fun_prop) (by fun_prop) (by
      intro r hr _
      have p := (hasDerivAt_pow N r).mul (((deriv_du N h.1 hr).pow 2).add
        (((deriv_u N l r).pow 2).const_mul (l^2)))
      have q := ((deriv_flux hN h.1 hr).mul (deriv_u N l r)).const_mul ((N:ℝ)-1)
      refine (((hasDerivAt_id r).mul p).add q).congr_deriv ?_
      obtain ⟨n, rfl⟩ : ∃ n, N = n+1 := ⟨N-1, by omega⟩
      simp only [Pi.add_apply, Pi.mul_apply, Pi.pow_apply, id, Nat.add_sub_cancel]
      rw [pow_succ]; push_cast; field_simp; ring)
  rw [intervalIntegral.integral_const_mul, zero_pow (by omega)] at k
  have u1 : u N l 1 = 0 := by simp [u, h.2]
  rw [u1] at k
  rw [ip, k]; simp

theorem du_ne {N : ℕ} {l : ℝ} (h : l ∈ zeros N) : du N l 1 ≠ 0 := by
  rw [du, mul_one]; exact mul_ne_zero h.1.ne' (simple N h.1 h.2)

theorem norm_pos {N : ℕ} (hN : 1 ≤ N) {l : ℝ} (h : l ∈ zeros N) : 0 < ip N (u N l) (u N l) := by
  have a := norm_sq hN h
  have b := pow_pos h.1 2
  have : 0 < (du N l 1)^2 := by have := du_ne h; positivity
  by_contra! c
  nlinarith

/-! #### The Jacobi comparison -/

/-- If g vanishes at the zeros of u, then g²v/u is differentiable there. -/
theorem jacobi {N : ℕ} (hN : 1 ≤ N) {X : ℝ} (hX : 0 < X) {g dg : ℝ → ℝ} (h : Adm g dg)
    (hz : ∀ a, 0 < a → a < 1 → u N X a = 0 → g a = 0) : X^2*ip N g g ≤ ip N dg dg := by
  have cu := cont_u N X; have cv := cont_du N X; have cg := h.c; have cd := h.dc
  set H := fun r => r^N*du N X r*(g r^2/u N X r) with hH
  -- behaviour at a zero of u
  have atz (a : ℝ) (ha : 0 < a) (h0 : u N X a = 0) (g0 : g a = 0) :
      HasDerivAt H (a^N*dg a^2) a := by
    have v0 : du N X a ≠ 0 := by
      rw [du]; exact mul_ne_zero hX.ne' (simple N (mul_pos hX ha) h0)
    have su := hasDerivAt_iff_tendsto_slope.mp (deriv_u N X a)
    have sg := hasDerivAt_iff_tendsto_slope.mp (h.d a)
    rw [hasDerivAt_iff_tendsto_slope]
    have c : Tendsto (fun r => r^N*du N X r) (𝓝[≠] a) (𝓝 (a^N*du N X a)) :=
      ((by fun_prop : Continuous fun r => r^N*du N X r).tendsto a).mono_left nhdsWithin_le_nhds
    have := c.mul ((sg.pow 2).div su v0)
    have e : a^N*du N X a*(dg a^2/du N X a) = a^N*dg a^2 := by field_simp
    rw [e] at this
    refine this.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with r hr
    have hr : r-a ≠ 0 := sub_ne_zero.mpr hr
    simp only [slope, vsub_eq_sub, smul_eq_mul, h0, g0, sub_zero, Pi.div_apply, hH]
    norm_num
    by_cases q : u N X r = 0
    · simp [q]
    · field_simp
  have der (a : ℝ) (ha : 0 < a) (h0 : u N X a ≠ 0) :
      HasDerivAt H (a^N*(dg a^2-X^2*g a^2-(dg a-g a*du N X a/u N X a)^2)) a := by
    refine ((deriv_flux hN hX ha).mul (((h.d a).pow 2).div (deriv_u N X a) h0)).congr_deriv ?_
    simp only [Pi.pow_apply, Pi.div_apply]
    push_cast; field_simp; ring
  have cont : ContinuousOn H (Icc 0 1) := by
    intro r hr
    by_cases q : u N X r = 0
    · have r0 : 0 < r := lt_of_le_of_ne hr.1 (by
        rintro rfl; simp [u, Φ_zero] at q)
      have : g r = 0 := by
        rcases hr.2.lt_or_eq with c | c
        · exact hz r r0 c q
        · rw [c, h.one]
      exact (atz r r0 q this).continuousAt.continuousWithinAt
    · have : ContinuousAt H r := by
        refine ContinuousAt.mul (by fun_prop) (ContinuousAt.div (by fun_prop) (by fun_prop) q)
      exact this.continuousWithinAt
  classical
  have main := sub_le_integral_of_hasDeriv_right_of_le (a := 0) (b := 1) zero_le_one cont
    (g' := fun a => if u N X a = 0 then a^N*dg a^2 else
      a^N*(dg a^2-X^2*g a^2-(dg a-g a*du N X a/u N X a)^2))
    (φ := fun r => r^N*(dg r^2-X^2*g r^2)) (by
      intro r hr
      by_cases q : u N X r = 0
      · simp only [q, if_true]
        exact (atz r hr.1 q (hz r hr.1 hr.2 q)).hasDerivWithinAt
      · simp only [q, if_false]
        exact (der r hr.1 q).hasDerivWithinAt)
    ((by fun_prop : Continuous fun r => r^N*(dg r^2-X^2*g r^2)).integrableOn_Icc) (by
      intro r hr
      have p : 0 ≤ r^N := pow_nonneg hr.1.le N
      by_cases q : u N X r = 0
      · simp only [q, if_true, hz r hr.1 hr.2 q]; simp
      · simp only [q, if_false]
        exact mul_le_mul_of_nonneg_left (by linarith [sq_nonneg (dg r-g r*du N X r/u N X r)]) p)
  have h1 : H 1 = 0 := by simp [hH, h.one]
  have h2 : H 0 = 0 := by simp [hH, zero_pow (by omega : N ≠ 0)]
  rw [h1, h2, sub_zero] at main
  have e : ∫ r in (0:ℝ)..1, r^N*(dg r^2-X^2*g r^2) = ip N dg dg-X^2*ip N g g := by
    rw [ip, ip, ← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_sub
      (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _)]
    congr 1; ext r; ring
  rw [e] at main
  linarith

/-! #### Finitely many modes -/

theorem finite_below {N : ℕ} (hN : 1 ≤ N) (X : ℝ) : {r | r ∈ zeros N ∧ r < X}.Finite := by
  let i : {r | r ∈ zeros N ∧ r < X} → Finset.range (⌊X/3⌋₊+1) := fun r => ⟨⌊(r:ℝ)/3⌋₊, by
    rw [Finset.mem_range, Nat.lt_succ_iff]
    exact Nat.floor_le_floor (by have := r.2.2; gcongr)⟩
  refine Set.finite_coe_iff.mp (Finite.of_injective i fun r s h => ?_)
  have h : ⌊(r:ℝ)/3⌋₊ = ⌊(s:ℝ)/3⌋₊ := congrArg Subtype.val h
  have r1 := Nat.floor_le (div_nonneg r.2.1.1.le (by norm_num : (0:ℝ) ≤ 3))
  have r2 := Nat.lt_floor_add_one ((r:ℝ)/3)
  have s1 := Nat.floor_le (div_nonneg s.2.1.1.le (by norm_num : (0:ℝ) ≤ 3))
  have s2 := Nat.lt_floor_add_one ((s:ℝ)/3)
  rw [h] at r1 r2
  rcases lt_trichotomy (r:ℝ) s with c | c | c
  · exact (gap hN r.2.1.1 c (by linarith) r.2.1.2 s.2.1.2).elim
  · exact Subtype.ext c
  · exact (gap hN s.2.1.1 c (by linarith) s.2.1.2 r.2.1.2).elim

noncomputable def comb (N : ℕ) (J : Finset ℝ) (c : ℝ → ℝ) (r : ℝ) : ℝ := ∑ j ∈ J, c j*u N j r
noncomputable def dcomb (N : ℕ) (J : Finset ℝ) (c : ℝ → ℝ) (r : ℝ) : ℝ := ∑ j ∈ J, c j*du N j r

theorem adm_comb {N : ℕ} {J : Finset ℝ} (hJ : ∀ j ∈ J, j ∈ zeros N) (c : ℝ → ℝ) :
    Adm (comb N J c) (dcomb N J c) where
  c := by have := cont_u N; unfold comb; fun_prop
  dc := by have := cont_du N; unfold dcomb; fun_prop
  d := fun r => HasDerivAt.fun_sum fun j _ => (deriv_u N j r).const_mul (c j)
  one := Finset.sum_eq_zero fun j hj => by simp [u, (hJ j hj).2]

theorem ip_sum {N : ℕ} {J : Finset ℝ} {v : ℝ → ℝ → ℝ} (hv : ∀ j, Continuous (v j)) (c : ℝ → ℝ)
    {f : ℝ → ℝ} (hf : Continuous f) :
    ip N (fun r => ∑ j ∈ J, c j*v j r) f = ∑ j ∈ J, c j*ip N (v j) f := by
  simp only [ip]
  rw [← Finset.sum_congr rfl fun j _ => intervalIntegral.integral_const_mul (c j) _,
    ← intervalIntegral.integral_finsetSum fun j _ =>
      Continuous.intervalIntegrable (by have := hv j; fun_prop) _ _]
  congr 1; ext r
  rw [Finset.sum_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by ring

theorem comb_ip {N : ℕ} {J : Finset ℝ} (c : ℝ → ℝ) {f : ℝ → ℝ} (hf : Continuous f) :
    ip N (comb N J c) f = ∑ j ∈ J, c j*ip N (u N j) f := ip_sum (cont_u N) c hf

theorem ip_comb {N : ℕ} (hN : 1 ≤ N) {J : Finset ℝ} (hJ : ∀ j ∈ J, j ∈ zeros N) (c : ℝ → ℝ) :
    ip N (comb N J c) (comb N J c) = ∑ j ∈ J, c j^2*ip N (u N j) (u N j) := by
  have k := adm_comb hJ c
  rw [comb_ip c k.c]
  refine Finset.sum_congr rfl fun j hj => ?_
  rw [ip_comm, comb_ip c (cont_u N j), Finset.sum_eq_single j]
  · ring
  · intro i hi hij; rw [orth hN (hJ i hi) (hJ j hj) hij, mul_zero]
  · intro h; exact (h hj).elim

theorem E_comb {N : ℕ} (hN : 1 ≤ N) {J : Finset ℝ} (hJ : ∀ j ∈ J, j ∈ zeros N) (c : ℝ → ℝ)
    {f df : ℝ → ℝ} (h : Adm f df) :
    ip N (dcomb N J c) df = ∑ j ∈ J, c j*(j^2*ip N (u N j) f) := by
  rw [show dcomb N J c = fun r => ∑ j ∈ J, c j*du N j r from rfl, ip_sum (cont_du N) c h.dc]
  exact Finset.sum_congr rfl fun j hj => by rw [green hN (hJ j hj).1 h]

theorem E_comb_self {N : ℕ} (hN : 1 ≤ N) {J : Finset ℝ} (hJ : ∀ j ∈ J, j ∈ zeros N) (c : ℝ → ℝ) :
    ip N (dcomb N J c) (dcomb N J c) = ∑ j ∈ J, c j^2*(j^2*ip N (u N j) (u N j)) := by
  rw [E_comb hN hJ c (adm_comb hJ c)]
  refine Finset.sum_congr rfl fun j hj => ?_
  rw [ip_comm, comb_ip c (cont_u N j), Finset.sum_eq_single j]
  · ring
  · intro i hi hij; rw [orth hN (hJ i hi) (hJ j hj) hij, mul_zero]
  · intro h; exact (h hj).elim

theorem ip_sub {N : ℕ} {f g : ℝ → ℝ} (hf : Continuous f) (hg : Continuous g) :
    ip N (fun r => f r-g r) (fun r => f r-g r) = ip N f f-2*ip N g f+ip N g g := by
  simp only [ip]
  rw [← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_sub
    (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _),
    ← intervalIntegral.integral_add
    (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _)]
  congr 1; ext r; ring

theorem Adm.sub {f df g dg : ℝ → ℝ} (h : Adm f df) (k : Adm g dg) :
    Adm (fun r => f r-g r) (fun r => df r-dg r) :=
  ⟨h.c.sub k.c, h.dc.sub k.dc, fun r => (h.d r).sub (k.d r), by simp [h.one, k.one]⟩

/-- A function orthogonal to all modes with zeros below X has Rayleigh quotient at least X². -/
theorem above {N : ℕ} (hN : 1 ≤ N) {X : ℝ} (hX : 0 < X) {J : Finset ℝ}
    (hJ : ∀ j, j ∈ J ↔ j ∈ zeros N ∧ j < X) {f df : ℝ → ℝ} (h : Adm f df)
    (o : ∀ j ∈ J, ip N (u N j) f = 0) : X^2*ip N f f ≤ ip N df df := by
  classical
  have hJ' : ∀ j ∈ J, j ∈ zeros N := fun j hj => ((hJ j).mp hj).1
  -- g vanishes at the zeros of the comparison function as soon as it vanishes at j/X
  have pts {g : ℝ → ℝ} (hg : ∀ j ∈ J, g (j/X) = 0) (a : ℝ) (a0 : 0 < a) (a1 : a < 1)
      (ha : u N X a = 0) : g a = 0 := by
    have m : X*a ∈ J := (hJ _).mpr ⟨⟨by positivity, ha⟩, by nlinarith⟩
    have := hg _ m
    rwa [mul_div_cancel_left₀ _ hX.ne'] at this
  let ext (c : J → ℝ) : ℝ → ℝ := fun j => if hj : j ∈ J then c ⟨j, hj⟩ else 0
  let T : (J → ℝ) →ₗ[ℝ] (J → ℝ) :=
    { toFun := fun c i => ∑ j : J, c j*u N j (i/X)
      map_add' := fun c d => by
        ext i; simp only [Pi.add_apply, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring
      map_smul' := fun a c => by
        ext i; simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
        exact Finset.sum_congr rfl fun j _ => by ring }
  have Tc (c : J → ℝ) (i : J) : T c i = comb N J (ext c) (i/X) := by
    change ∑ j : J, c j*u N j (i/X) = _
    rw [comb, ← Finset.sum_coe_sort J]
    exact Finset.sum_congr rfl fun j _ => by simp [ext]
  have inj : Function.Injective T := by
    rw [injective_iff_map_eq_zero]
    intro c hc
    have k := adm_comb hJ' (ext c)
    have q := jacobi hN hX k (pts fun j hj => by rw [← Tc c ⟨j, hj⟩, hc]; rfl)
    rw [ip_comb hN hJ', E_comb_self hN hJ', Finset.mul_sum, ← sub_nonneg, ← Finset.sum_sub_distrib] at q
    have t : ∀ j ∈ J, ext c j^2*(j^2*ip N (u N j) (u N j))-X^2*(ext c j^2*ip N (u N j) (u N j)) ≤ 0 := by
      intro j hj
      have a := norm_pos hN (hJ' j hj)
      have b : j^2 ≤ X^2 := pow_le_pow_left₀ (hJ' j hj).1.le ((hJ j).mp hj).2.le 2
      have := mul_nonneg (sub_nonneg.mpr b) (mul_nonneg (sq_nonneg (ext c j)) a.le)
      linarith
    have z := (Finset.sum_eq_zero_iff_of_nonpos t).mp (le_antisymm (Finset.sum_nonpos t) q)
    ext ⟨j, hj⟩
    have e := z j hj
    have a := norm_pos hN (hJ' j hj)
    have b : j^2 < X^2 := pow_lt_pow_left₀ ((hJ j).mp hj).2 (hJ' j hj).1.le two_ne_zero
    have e' : ext c j^2*((X^2-j^2)*ip N (u N j) (u N j)) = 0 := by linarith
    have := (mul_eq_zero.mp e').resolve_right (mul_pos (by linarith) a).ne'
    have := pow_eq_zero_iff two_ne_zero |>.mp this
    simpa [ext, hj] using this
  obtain ⟨c, hc⟩ := LinearMap.injective_iff_surjective.mp inj (fun i => f (i/X))
  have k := adm_comb hJ' (ext c)
  have z1 : ∑ j ∈ J, ext c j*ip N (u N j) f = 0 :=
    Finset.sum_eq_zero fun j hj => by rw [o j hj, mul_zero]
  have z2 : ∑ j ∈ J, ext c j*(j^2*ip N (u N j) f) = 0 :=
    Finset.sum_eq_zero fun j hj => by rw [o j hj, mul_zero, mul_zero]
  have q := jacobi hN hX (h.sub k) (pts fun j hj => by
    rw [← Tc c ⟨j, hj⟩, hc]; simp)
  rw [ip_sub h.c k.c, ip_sub h.dc k.dc, ip_comb hN hJ', E_comb_self hN hJ', E_comb hN hJ' _ h,
    comb_ip _ h.c, z1, z2] at q
  have t : 0 ≤ ∑ j ∈ J, (X^2*(ext c j^2*ip N (u N j) (u N j))-ext c j^2*(j^2*ip N (u N j) (u N j))) := by
    refine Finset.sum_nonneg fun j hj => ?_
    have a := norm_pos hN (hJ' j hj)
    have b : j^2 ≤ X^2 := pow_le_pow_left₀ (hJ' j hj).1.le ((hJ j).mp hj).2.le 2
    have := mul_nonneg (sub_nonneg.mpr b) (mul_nonneg (sq_nonneg (ext c j)) a.le)
    linarith
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum] at t
  linarith

/-! #### The expansion of 1-r² -/

theorem adm_quad : Adm (fun r => 1-r^2) (fun r => -2*r) where
  c := by fun_prop
  dc := by fun_prop
  d := fun r => by
    refine ((hasDerivAt_pow 2 r).const_sub 1).congr_deriv ?_
    norm_num
  one := by norm_num

/-- Energy of 1-r² against an admissible function. -/
theorem quad_energy {N : ℕ} (hN : 1 ≤ N) {f df : ℝ → ℝ} (h : Adm f df) :
    ip N (fun r => -2*r) df = 2*(N+1)*∫ r in (0:ℝ)..1, r^N*f r := by
  have c := h.c; have d := h.dc
  have k := ftc (F := fun r => r^N*(-2*r)*f r)
    (f := fun r => -(2*(N+1)*(r^N*f r))+r^N*((-2*r)*df r)) (by fun_prop) (by fun_prop) (by
      intro r hr _
      refine (((hasDerivAt_pow N r).mul ((hasDerivAt_id r).const_mul (-2))).mul (h.d r)).congr_deriv ?_
      obtain ⟨n, rfl⟩ : ∃ n, N = n+1 := ⟨N-1, by omega⟩
      simp only [Pi.mul_apply, id, Nat.add_sub_cancel]
      rw [pow_succ]; push_cast; ring)
  rw [h.one, zero_pow (by omega), intervalIntegral.integral_add
    (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _),
    intervalIntegral.integral_neg, intervalIntegral.integral_const_mul] at k
  rw [ip]; linarith

theorem mean_u {N : ℕ} (hN : 1 ≤ N) {l : ℝ} (h : l ∈ zeros N) :
    l^2*∫ r in (0:ℝ)..1, r^N*u N l r = -du N l 1 := by
  have a := cont_u N l; have b := cont_du N l
  have k := ftc (F := fun r => r^N*du N l r) (f := fun r => -(l^2*(r^N*u N l r)))
    (by fun_prop) (by fun_prop) (fun r hr _ => deriv_flux hN h.1 hr)
  rw [zero_pow (by omega), intervalIntegral.integral_neg, intervalIntegral.integral_const_mul] at k
  simp at k; linarith

/-- The squared coefficient of 1-r². -/
theorem coeff {N : ℕ} (hN : 1 ≤ N) {l : ℝ} (h : l ∈ zeros N) :
    ip N (u N l) (fun r => 1-r^2)^2/ip N (u N l) (u N l) = 8*(N+1)^2/l^6 := by
  have a := norm_sq hN h
  have b := mean_u hN h
  have c := green hN h.1 adm_quad
  rw [ip_comm, quad_energy hN (adm_u h.2)] at c
  have p := (norm_pos hN h).ne'
  have l0 := h.1.ne'
  have v := du_ne h
  generalize ip N (u N l) (u N l) = A at *
  generalize ip N (u N l) (fun r => 1-r^2) = B at *
  generalize ∫ r in (0:ℝ)..1, r^N*u N l r = C at *
  generalize du N l 1 = V at *
  have hA : A = V^2/(2*l^2) := by field_simp; linarith
  have hC : C = -V/l^2 := by field_simp; linarith
  have hB : B = 2*(N+1)*C/l^2 := by field_simp; linarith
  rw [hA, hB, hC]; field_simp; ring

theorem quad_norm (N : ℕ) : ip N (fun r => 1-r^2) (fun r => 1-r^2) = 8/((N+1)*(N+3)*(N+5)) := by
  have e : ∀ r : ℝ, r^N*((1-r^2)*(1-r^2)) = r^N-2*r^(N+2)+r^(N+4) := fun r => by ring
  simp only [ip, e]
  rw [intervalIntegral.integral_add (Continuous.intervalIntegrable (by fun_prop) _ _)
    (Continuous.intervalIntegrable (by fun_prop) _ _), intervalIntegral.integral_sub
    (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _),
    intervalIntegral.integral_const_mul, integral_pow, integral_pow, integral_pow]
  push_cast; simp; field_simp; ring

theorem quad_E (N : ℕ) : ip N (fun r => -2*r) (fun r => -2*r) = 4/(N+3) := by
  have e : ∀ r : ℝ, r^N*(-2*r*(-2*r)) = 4*r^(N+2) := fun r => by ring
  simp only [ip, e]
  rw [intervalIntegral.integral_const_mul, integral_pow]
  push_cast; simp; field_simp; ring

/-- Both truncated sums with explicit errors. -/
theorem truncated {N : ℕ} (hN : 1 ≤ N) {X : ℝ} (hX : 0 < X) {J : Finset ℝ}
    (hJ : ∀ j, j ∈ J ↔ j ∈ zeros N ∧ j < X) :
    (0 ≤ 8/((N+1)*(N+3)*(N+5):ℝ)-8*(N+1)^2*∑ j ∈ J, 1/j^6 ∧
      8/((N+1)*(N+3)*(N+5):ℝ)-8*(N+1)^2*∑ j ∈ J, 1/j^6 ≤ 4/(N+3)/X^2) ∧
    0 ≤ 4/(N+3:ℝ)-8*(N+1)^2*∑ j ∈ J, 1/j^4 ∧
      4/(N+3:ℝ)-8*(N+1)^2*∑ j ∈ J, 1/j^4 ≤ (N+1)*(4/(N+3))/X+1/X := by
  have hJ' : ∀ j ∈ J, j ∈ zeros N := fun j hj => ((hJ j).mp hj).1
  set c : ℝ → ℝ := fun j => ip N (u N j) (fun r => 1-r^2)/ip N (u N j) (u N j) with hc
  have k := adm_comb hJ' c
  have a := adm_quad.sub k
  have s1 : ∑ j ∈ J, c j*ip N (u N j) (fun r => 1-r^2) = 8*(N+1)^2*∑ j ∈ J, 1/j^6 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j hj => ?_
    have := coeff hN (hJ' j hj)
    simp only [hc]; rw [div_mul_eq_mul_div, ← pow_two, this]; ring
  have s1' : ∑ j ∈ J, c j^2*ip N (u N j) (u N j) = 8*(N+1)^2*∑ j ∈ J, 1/j^6 := by
    rw [← s1]
    refine Finset.sum_congr rfl fun j hj => ?_
    have := (norm_pos hN (hJ' j hj)).ne'
    simp only [hc]; field_simp
  have s2 : ∑ j ∈ J, c j*(j^2*ip N (u N j) (fun r => 1-r^2)) = 8*(N+1)^2*∑ j ∈ J, 1/j^4 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j hj => ?_
    have := coeff hN (hJ' j hj)
    have j0 := (hJ' j hj).1.ne'
    simp only [hc]
    rw [show ∀ x y z : ℝ, x/y*(z*x) = z*(x^2/y) by intros; ring, this]; field_simp
  have s2' : ∑ j ∈ J, c j^2*(j^2*ip N (u N j) (u N j)) = 8*(N+1)^2*∑ j ∈ J, 1/j^4 := by
    rw [← s2]
    refine Finset.sum_congr rfl fun j hj => ?_
    have := (norm_pos hN (hJ' j hj)).ne'
    simp only [hc]; field_simp
  have n1 : ip N (fun r => 1-r^2-comb N J c r) (fun r => 1-r^2-comb N J c r) =
      8/((N+1)*(N+3)*(N+5))-8*(N+1)^2*∑ j ∈ J, 1/j^6 := by
    rw [ip_sub adm_quad.c k.c, ip_comb hN hJ', quad_norm, s1',
      comb_ip _ adm_quad.c, s1]
    ring
  have n2 : ip N (fun r => -2*r-dcomb N J c r) (fun r => -2*r-dcomb N J c r) =
      4/(N+3)-8*(N+1)^2*∑ j ∈ J, 1/j^4 := by
    rw [ip_sub adm_quad.dc k.dc, E_comb_self hN hJ', quad_E, s2', E_comb hN hJ' _ adm_quad, s2]
    ring
  have o : ∀ j ∈ J, ip N (u N j) (fun r => 1-r^2-comb N J c r) = 0 := by
    intro j hj
    have e : ip N (u N j) (fun r => 1-r^2-comb N J c r) =
        ip N (u N j) (fun r => 1-r^2)-ip N (u N j) (comb N J c) := by
      have := cont_u N j; have := k.c
      simp only [ip]
      rw [← intervalIntegral.integral_sub
        (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _)]
      congr 1; ext r; ring
    rw [e, ip_comm N (u N j) (comb N J c), comb_ip c (cont_u N j), Finset.sum_eq_single j]
    · have := (norm_pos hN (hJ' j hj)).ne'
      simp only [hc]; field_simp; ring
    · intro i hi hij; rw [orth hN (hJ' i hi) (hJ' j hj) hij, mul_zero]
    · intro h; exact (h hj).elim
  have m := above hN hX hJ a o
  have nn {f : ℝ → ℝ} : 0 ≤ ip N f f :=
    integral_nonneg zero_le_one fun r hr => mul_nonneg (pow_nonneg hr.1 N) (mul_self_nonneg _)
  have p1 := nn (f := fun r => 1-r^2-comb N J c r)
  have p2 := nn (f := fun r => -2*r-dcomb N J c r)
  have low : 0 ≤ 8*((N:ℝ)+1)^2*∑ j ∈ J, 1/j^4 :=
    mul_nonneg (by positivity) (Finset.sum_nonneg fun j hj => by have := (hJ' j hj).1; positivity)
  -- the energy of the remainder through its mean
  have w : ip N (fun r => -2*r-dcomb N J c r) (fun r => -2*r-dcomb N J c r) =
      2*(N+1)*∫ r in (0:ℝ)..1, r^N*(1-r^2-comb N J c r) := by
    rw [← quad_energy hN a]
    have z := E_comb hN hJ' c a
    rw [Finset.sum_eq_zero fun j hj => by rw [o j hj, mul_zero, mul_zero]] at z
    have := k.dc
    have e : ip N (fun r => -2*r-dcomb N J c r) (fun r => -2*r-dcomb N J c r) =
        ip N (fun r => -2*r) (fun r => -2*r-dcomb N J c r)-
          ip N (dcomb N J c) (fun r => -2*r-dcomb N J c r) := by
      simp only [ip]
      rw [← intervalIntegral.integral_sub
        (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _)]
      congr 1; ext r; ring
    rw [e, z, sub_zero]
  have w2 : 2*∫ r in (0:ℝ)..1, r^N*(1-r^2-comb N J c r) ≤
      X*ip N (fun r => 1-r^2-comb N J c r) (fun r => 1-r^2-comb N J c r)+1/X*(1/(N+1)) := by
    have := k.c
    have i0 : ∫ r in (0:ℝ)..1, r^N = 1/(N+1) := by rw [integral_pow]; simp
    rw [← i0, ip, ← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_const_mul,
      ← intervalIntegral.integral_const_mul, ← intervalIntegral.integral_add
      (Continuous.intervalIntegrable (by fun_prop) _ _) (Continuous.intervalIntegrable (by fun_prop) _ _)]
    refine integral_mono_on zero_le_one (Continuous.intervalIntegrable (by fun_prop) _ _)
      (Continuous.intervalIntegrable (by fun_prop) _ _) fun r hr => ?_
    have p := pow_nonneg hr.1 N
    set y := 1-r^2-comb N J c r
    have : 2*y ≤ X*(y*y)+1/X := by
      have : 0 ≤ (X*y-1)^2/X := by positivity
      have e : (X*y-1)^2/X = X*(y*y)-2*y+1/X := by field_simp; ring
      linarith
    nlinarith [mul_le_mul_of_nonneg_left this p]
  rw [n1] at p1 m w2
  rw [n2] at p2 m w
  have X2 : 0 < X^2 := by positivity
  refine ⟨⟨p1, ?_⟩, p2, ?_⟩
  · rw [le_div_iff₀ X2]; linarith
  · generalize 8/((N+1)*(N+3)*(N+5):ℝ)-8*(N+1)^2*∑ j ∈ J, 1/j^6 = R at *
    have b1 : X*R ≤ 4/(N+3)/X := by rw [le_div_iff₀ hX]; nlinarith
    have n0 : (0:ℝ) < N+1 := by positivity
    rw [w]
    calc 2*((N:ℝ)+1)*∫ r in (0:ℝ)..1, r^N*(1-r^2-comb N J c r) =
          (N+1)*(2*∫ r in (0:ℝ)..1, r^N*(1-r^2-comb N J c r)) := by ring
      _ ≤ (N+1)*(4/(N+3)/X+1/X*(1/(N+1))) := by gcongr; linarith
      _ = _ := by field_simp

/-- A nonnegative sum over the zeros from truncated sums. -/
theorem sum_zeros {N : ℕ} (hN : 1 ≤ N) {s : ℕ} {S C : ℝ}
    (h : ∀ X : ℝ, 1 ≤ X → ∀ J : Finset ℝ, (∀ j, j ∈ J ↔ j ∈ zeros N ∧ j < X) →
      ∑ j ∈ J, 1/j^s ≤ S ∧ S-C/X ≤ ∑ j ∈ J, 1/j^s) :
    HasSum (fun r : zeros N => 1/(r:ℝ)^s) S := by
  classical
  have ex (X : ℝ) : ∃ J : Finset ℝ, ∀ j, j ∈ J ↔ j ∈ zeros N ∧ j < X :=
    ⟨(finite_below hN X).toFinset, by simp⟩
  have pos (r : zeros N) : 0 ≤ 1/(r:ℝ)^s := by have := r.2.1; positivity
  refine hasSum_of_isLUB_of_nonneg _ pos ⟨?_, ?_⟩
  · rintro _ ⟨I, rfl⟩
    set X := (∑ r ∈ I, (r:ℝ))+1
    have X0 : 1 ≤ X := by
      have : 0 ≤ ∑ r ∈ I, (r:ℝ) := Finset.sum_nonneg fun r _ => r.2.1.le
      linarith
    obtain ⟨J, hJ⟩ := ex X
    refine le_trans ?_ (h X X0 J hJ).1
    change ∑ r ∈ I, 1/(r:ℝ)^s ≤ _
    rw [← Finset.sum_image (f := fun x : ℝ => 1/x^s) (g := Subtype.val)
      (fun _ _ _ _ h => Subtype.ext h)]
    refine Finset.sum_le_sum_of_subset_of_nonneg ?_ fun j hj _ => by
      have := ((hJ j).mp hj).1.1; positivity
    intro j hj
    obtain ⟨r, hr, rfl⟩ := Finset.mem_image.mp hj
    refine (hJ _).mpr ⟨r.2, ?_⟩
    have := Finset.single_le_sum (f := fun r : zeros N => (r:ℝ)) (fun r _ => r.2.1.le) hr
    simp only [X]; linarith
  · intro B hB
    by_contra! c
    set X := |C|/(S-B)+1
    have d : 0 < S-B := by linarith
    have X0 : 0 < X := by positivity
    have X1 : 1 ≤ X := by
      have : 0 ≤ |C|/(S-B) := by positivity
      linarith
    obtain ⟨J, hJ⟩ := ex X
    have a := (h X X1 J hJ).2
    have b : C/X < S-B := by
      rw [div_lt_iff₀ X0]
      have : (S-B)*X = |C|+(S-B) := by simp only [X]; field_simp
      rw [this]; linarith [le_abs_self C]
    set I : Finset (zeros N) := J.attach.image (fun j : J => (⟨j.1, ((hJ j.1).mp j.2).1⟩ : zeros N))
    have e : ∑ j ∈ J, 1/j^s = ∑ r ∈ I, 1/(r:ℝ)^s := by
      rw [Finset.sum_image (by
        intro a _ b _ h
        exact Subtype.ext (by simpa using congrArg (fun r : zeros N => (r:ℝ)) h))]
      exact (Finset.sum_attach J fun j => 1/j^s).symm
    have q : ∑ r ∈ I, 1/(r:ℝ)^s ≤ B := hB (mem_range_self I)
    rw [← e] at q
    linarith

/-- Rayleigh's sum of fourth powers. With N = 2ν+1 it equals 1/(16(ν+1)²(ν+2)). -/
theorem rayleigh_four {N : ℕ} (hN : 1 ≤ N) :
    HasSum (fun r : zeros N => 1/(r:ℝ)^4) (1/(2*((N:ℝ)+1)^2*(N+3))) := by
  refine sum_zeros hN (C := (((N:ℝ)+1)*(4/(N+3))+1)/(8*(N+1)^2)) fun X hX J hJ => ?_
  have hX : 0 < X := by linarith
  obtain ⟨-, a, b⟩ := truncated hN hX hJ
  generalize ∑ j ∈ J, 1/j^4 = R at *
  have n0 : (0:ℝ) < 8*(N+1)^2 := by positivity
  have e : 4/((N:ℝ)+3) = 8*(N+1)^2*(1/(2*(N+1)^2*(N+3))) := by field_simp; ring
  constructor
  · rw [e] at a; exact le_of_mul_le_mul_left (by linarith) n0
  · have f : 8*((N:ℝ)+1)^2*(((N+1)*(4/(N+3))+1)/(8*(N+1)^2)/X) = (N+1)*(4/(N+3))/X+1/X := by
      field_simp
    refine le_of_mul_le_mul_left ?_ n0
    rw [mul_sub, f, ← e]; linarith

/-- Rayleigh's sum of sixth powers. With N = 2ν+1 it equals 1/(32(ν+1)³(ν+2)(ν+3)). -/
theorem rayleigh_six {N : ℕ} (hN : 1 ≤ N) :
    HasSum (fun r : zeros N => 1/(r:ℝ)^6) (1/(((N:ℝ)+1)^3*(N+3)*(N+5))) := by
  refine sum_zeros hN (C := (4/((N:ℝ)+3))/(8*(N+1)^2)) fun X hX J hJ => ?_
  have X0 : 0 < X := by linarith
  obtain ⟨⟨a, b⟩, -⟩ := truncated hN X0 hJ
  generalize ∑ j ∈ J, 1/j^6 = R at *
  have n0 : (0:ℝ) < 8*(N+1)^2 := by positivity
  have e : 8/(((N:ℝ)+1)*(N+3)*(N+5)) = 8*(N+1)^2*(1/((N+1)^3*(N+3)*(N+5))) := by field_simp
  constructor
  · rw [e] at a; exact le_of_mul_le_mul_left (by linarith) n0
  · have f : 8*((N:ℝ)+1)^2*((4/((N:ℝ)+3))/(8*(N+1)^2)/X) = 4/(N+3)/X := by field_simp
    have g : 4/((N:ℝ)+3)/X^2 ≤ 4/(N+3)/X := by
      apply div_le_div_of_nonneg_left (by positivity) X0
      nlinarith
    refine le_of_mul_le_mul_left ?_ n0
    rw [mul_sub, f, ← e]; linarith

end Bessel
end

section
/-! ### Values of zeta from the traces of the disc and the three-ball -/
open Real Set Filter Topology
namespace Bessel

/-- Trace of the inverse sth power of the Dirichlet Laplacian on the unit ball in dimension c+1.
The angular order l has multiplicity m l and eigenvalues r² for the zeros r of J_{l+(c-1)/2}. -/
noncomputable def ballTrace (c : ℕ) (m : ℕ → ℝ) (s : ℕ) : ℝ :=
  ∑' l : ℕ, m l*∑' r : zeros (2*l+c), 1/(r:ℝ)^(2*s)

theorem inner_two (c : ℕ) (hc : 1 ≤ c) (l : ℕ) :
    ∑' r : zeros (2*l+c), 1/(r:ℝ)^(2*2) = 1/(2*(2*(l:ℝ)+c+1)^2*(2*l+c+3)) := by
  have := (rayleigh_four (N := 2*l+c) (by omega)).tsum_eq
  push_cast at this; exact this
theorem inner_three (c : ℕ) (hc : 1 ≤ c) (l : ℕ) :
    ∑' r : zeros (2*l+c), 1/(r:ℝ)^(2*3) = 1/((2*(l:ℝ)+c+1)^3*(2*l+c+3)*(2*l+c+5)) := by
  have := (rayleigh_six (N := 2*l+c) (by omega)).tsum_eq
  push_cast at this; exact this

theorem telescope {f : ℕ → ℝ} (h : Antitone f) (h0 : Tendsto f atTop (𝓝 0)) :
    HasSum (fun l => f l-f (l+1)) (f 0) := by
  rw [hasSum_iff_tendsto_nat_of_nonneg (fun l => sub_nonneg.mpr (h (Nat.le_succ l)))]
  simp_rw [Finset.sum_range_sub']
  simpa using (tendsto_const_nhds (x := f 0)).sub h0

theorem recip (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    HasSum (fun l : ℕ => 1/(a*l+b)-1/(a*(l+1)+b)) (1/b) := by
  have := telescope (f := fun l : ℕ => 1/(a*l+b)) (by
    intro i j h
    have : (i:ℝ) ≤ j := by exact_mod_cast h
    simp only; gcongr) (by
    have t : Tendsto (fun l : ℕ => a*(l:ℝ)+b) atTop atTop :=
      tendsto_atTop_add_const_right _ _ (tendsto_natCast_atTop_atTop.const_mul_atTop ha)
    exact t.inv_tendsto_atTop.congr fun l => by simp [one_div])
  simpa using this

/-- Sum over all integers and over odd integers, without the first term. -/
theorem full (s : ℕ) (hs : 1 < s) : ∃ z : ℝ, (z:ℂ) = riemannZeta s ∧
    HasSum (fun l : ℕ => 1/((l:ℝ)+1)^s) z ∧
    HasSum (fun l : ℕ => 1/(2*(l:ℝ)+3)^s) ((1-1/2^s)*z-1) := by
  have S : Summable (fun n : ℕ => 1/(n:ℝ)^s) := Real.summable_one_div_nat_pow.mpr hs
  set z := ∑' n : ℕ, 1/(n:ℝ)^s with hz
  have H : HasSum (fun n : ℕ => 1/(n:ℝ)^s) z := S.hasSum
  have z0 : (1:ℝ)/((0:ℕ):ℝ)^s = 0 := by simp [show s ≠ 0 by omega]
  refine ⟨z, ?_, ?_, ?_⟩
  · rw [zeta_nat_eq_tsum_of_gt_one hs, hz, Complex.ofReal_tsum]
    exact tsum_congr fun n => by push_cast; rfl
  · have := (hasSum_nat_add_iff' 1).mpr H
    simp only [Finset.sum_range_one, z0, sub_zero] at this
    simpa using this
  · have ev : HasSum (fun n : ℕ => 1/((2*n:ℕ):ℝ)^s) (1/2^s*z) := by
      refine (H.mul_left (1/2^s)).congr_fun fun n => ?_
      push_cast; rw [mul_pow]; field_simp
    have od : Summable fun n : ℕ => 1/((2*n+1:ℕ):ℝ)^s :=
      (S.comp_injective (i := fun n : ℕ => 2*n+1) (fun a b h => by
        have : 2*a+1 = 2*b+1 := h
        omega)).congr fun n => by rw [Function.comp_apply]
    have tot := (HasSum.even_add_odd (f := fun n : ℕ => 1/(n:ℝ)^s) ev od.hasSum).unique H
    have o1 := (hasSum_nat_add_iff' 1).mpr od.hasSum
    simp only [Finset.sum_range_one] at o1
    have e : ∑' n : ℕ, 1/((2*n+1:ℕ):ℝ)^s-1/((2*0+1:ℕ):ℝ)^s = (1-1/2^s)*z-1 := by
      norm_num at tot ⊢; linarith
    rw [e] at o1
    refine o1.congr_fun fun n => ?_
    push_cast; ring_nf

/-- Multiplicities on the disc. -/
def md (l : ℕ) : ℝ := if l = 0 then 1 else 2

theorem disc_mult {f : ℕ → ℝ} {S : ℝ} (h : HasSum f S) : HasSum (fun l => md l*f l) (2*S-f 0) := by
  have := (h.mul_left 2).sub (hasSum_ite_eq (0:ℕ) (f 0))
  refine this.congr_fun fun l => ?_
  unfold md; split_ifs with q
  · subst q; ring
  · ring

/-- ζ(2) = 5/4 + 8 T₂ and ζ(3) = 5/12 + 12 T₂ + 32 T₃ on the unit disc. -/
theorem disc : riemannZeta 2 = ((5/4+8*ballTrace 1 md 2 : ℝ) : ℂ) ∧
    riemannZeta 3 = ((5/12+12*ballTrace 1 md 2+32*ballTrace 1 md 3 : ℝ) : ℂ) := by
  obtain ⟨z2, e2, h2, -⟩ := full 2 (by norm_num)
  obtain ⟨z3, e3, h3, -⟩ := full 3 (by norm_num)
  have r1 := recip 1 1 one_pos one_pos
  have r2 := recip 1 2 one_pos two_pos
  have t2 : ballTrace 1 md 2 = z2/8-5/32 := by
    have := disc_mult ((h2.sub r1).mul_left (1/16))
    rw [ballTrace, tsum_congr fun l => by rw [inner_two 1 le_rfl l]]
    rw [show z2/8-5/32 = 2*(1/16*(z2-1/1))-1/16*(1/(((0:ℕ):ℝ)+1)^2-(1/(1*((0:ℕ):ℝ)+1)-1/(1*(((0:ℕ):ℝ)+1)+1))) by
      norm_num; ring, ← this.tsum_eq]
    refine tsum_congr fun l => ?_
    congr 1; push_cast; field_simp; ring
  have t3 : ballTrace 1 md 3 = 2*(1/32*(1/2*z3-3/4*z2+(7/8*(1/1)-1/8*(1/2))))-1/192 := by
    have := disc_mult ((((h3.mul_left (1/2)).sub (h2.mul_left (3/4))).add
      ((r1.mul_left (7/8)).sub (r2.mul_left (1/8)))).mul_left (1/32))
    rw [ballTrace, tsum_congr fun l => by rw [inner_three 1 le_rfl l]]
    refine Eq.trans (tsum_congr fun l => ?_) (this.tsum_eq.trans (by norm_num))
    congr 1; push_cast; field_simp; ring
  constructor
  · rw [show (2:ℂ) = ((2:ℕ):ℂ) by norm_num, ← e2, t2]; congr 1; ring
  · rw [show (3:ℂ) = ((3:ℕ):ℂ) by norm_num, ← e3, t2, t3]; congr 1; ring

/-- ζ(2) = 16/9 - (8/3) T₂ and ζ(3) = 142/105 - (20/7) T₂ - (32/7) T₃ on the unit three-ball. -/
theorem three_ball : riemannZeta 2 = ((16/9-8/3*ballTrace 2 (fun l => 2*l+1) 2 : ℝ) : ℂ) ∧
    riemannZeta 3 = ((142/105-20/7*ballTrace 2 (fun l => 2*l+1) 2-
      32/7*ballTrace 2 (fun l => 2*l+1) 3 : ℝ) : ℂ) := by
  obtain ⟨z2, e2, -, h2⟩ := full 2 (by norm_num)
  obtain ⟨z3, e3, -, h3⟩ := full 3 (by norm_num)
  have r1 := recip 2 3 two_pos (by norm_num)
  have r2 := recip 2 5 two_pos (by norm_num)
  have t2 : ballTrace 2 (fun l => 2*l+1) 2 = 1/2*(1/3-((1-1/2^2)*z2-1)) := by
    rw [ballTrace, tsum_congr fun l => by rw [inner_two 2 (by norm_num) l]]
    rw [← ((r1.sub h2).mul_left (1/2)).tsum_eq]
    refine tsum_congr fun l => ?_
    push_cast; field_simp; ring
  have t3 : ballTrace 2 (fun l => 2*l+1) 3 =
      -(1/4)*((1-1/2^3)*z3-1)+5/16*((1-1/2^2)*z2-1)+(-(13/64)*(1/3)+3/64*(1/5)) := by
    rw [ballTrace, tsum_congr fun l => by rw [inner_three 2 (by norm_num) l]]
    rw [← (((h3.mul_left (-(1/4))).add (h2.mul_left (5/16))).add
      ((r1.mul_left (-(13/64))).add (r2.mul_left (3/64)))).tsum_eq]
    refine tsum_congr fun l => ?_
    push_cast; field_simp; ring
  constructor
  · rw [show (2:ℂ) = ((2:ℕ):ℂ) by norm_num, ← e2, t2]; congr 1; ring
  · rw [show (3:ℂ) = ((3:ℕ):ℂ) by norm_num, ← e3, t2, t3]; congr 1; ring

end Bessel
end

#print axioms Bessel.simple
#print axioms Bessel.gap
#print axioms Bessel.remainder
#print axioms Bessel.order_le
#print axioms Bessel.jacobi
#print axioms Bessel.above
#print axioms Bessel.rayleigh_four
#print axioms Bessel.rayleigh_six
#print axioms Bessel.disc
#print axioms Bessel.three_ball
