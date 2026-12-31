import Mathlib

/-! Scalar steps for the matched-word argument in #235. -/
namespace Boussinesq.Disorder

/-- A stationary law gives positive probability to the good set if a
word of probability p takes every bad direction into the good set. -/
theorem entrance {p good : ℝ} (hp : 0 < p)
    (step : p*(1-good) ≤ good) : p/(1+p) ≤ good := by
  rw [div_le_iff₀ (by positivity)]
  linarith

/-- Apply to the absolute values of the mixed and contracting entries
after dividing the transfer by its expanding eigenvalue. -/
theorem contracted (x : ℕ → ℝ) {r err : ℝ} (hr : 0 ≤ r) (hlt : r < 1)
    (he : 0 ≤ err) (n : ℕ)
    (step : ∀ i < n, x (i+1) ≤ r*x i + err) :
    x n ≤ r^n*x 0 + err/(1-r) := by
  have hd : 0 < 1-r := by linarith
  induction n with
  | zero =>
    simp only [pow_zero, one_mul]
    exact le_add_of_nonneg_right (by positivity)
  | succ n ih =>
    have h := mul_le_mul_of_nonneg_left
      (ih (fun i hi => step i (Nat.lt_succ_of_lt hi))) hr
    have e : err/(1-r)*(1-r) = err := div_mul_cancel₀ _ hd.ne'
    rw [pow_succ]
    linarith [step n (Nat.lt_succ_self n)]

/-- Tail kernel dominated by a fixed-height integrable kernel. -/
theorem outside {h t D : ℝ} (hh : 0 < h) (hd : 0 < D)
    (small : h*D ≤ 1) (far : (h*D)^2 ≤ t^2) :
    h^2/(t^2+h^2) ≤ (2/D^2) * (1/(1+t^2)) := by
  rw [div_mul_div_comm, div_le_div_iff₀ (by positivity) (by positivity)]
  have h1 : (h*D)^2 ≤ 1 := by nlinarith [mul_pos hh hd]
  nlinarith [mul_le_mul_of_nonneg_right h1 (sq_nonneg t), sq_nonneg h]

end Boussinesq.Disorder

namespace Boussinesq.Disorder

/-- The shift of the log ratio has the opposite sign to the
correction in the additive walk of #237. -/
theorem centeredStep (r d y b e : ℝ) (flip : Bool) :
    (if flip then -(r+2*d*y+e) else r+2*d*y+e) + d*b =
    (if flip then -((r+d*b)+2*d*(y-b)+e) else (r+d*b)+2*d*y+e) := by
  cases flip <;> simp <;> ring

/-- Absorb the mean boundary error once L dominates its coefficient. -/
theorem meanBound {L C u k : ℝ} (hl : 0 < L) (hc : 2*C ≤ L)
    (hu : 0 ≤ u) (h : |L*u-k| ≤ C*u) : u ≤ 2*k/L := by
  rw [le_div_iff₀ hl]
  nlinarith [(abs_le.mp h).2, mul_le_mul_of_nonneg_right hc hu]

/-- Bound the remainder for the averaged growth. -/
theorem growthError {L C u k : ℝ} (hl : 0 < L) (hc : 2*C ≤ L)
    (hc0 : 0 ≤ C) (hu : 0 ≤ u) (h : |L*u-k| ≤ C*u) :
    |u-k/L| ≤ 2*C*k/L^2 := by
  have hu' := meanBound hl hc hu h
  rw [show u-k/L = (L*u-k)/L by field_simp, abs_div, abs_of_pos hl]
  rw [div_le_div_iff₀ hl (by positivity)]
  have h₁ := mul_le_mul_of_nonneg_right h (sq_nonneg L)
  have h₂ := mul_le_mul_of_nonneg_left ((le_div_iff₀ hl).mp hu') (mul_nonneg hc0 hl.le)
  nlinarith only [h₁,h₂]

end Boussinesq.Disorder

namespace Boussinesq.Disorder

/-- Expected confirmations J for a bounded martingale with expected total
quadratic variation V. Inputs are the two reset identities and overshoot bounds. -/
theorem resetBounds {a B V J D D₂ K K₂ T T₂ : ℝ}
    (hB : 0 ≤ B) (hd : D ≤ a) (hd₂ : 0 ≤ D₂) (hda : D₂ ≤ a^2)
    (hk : K = D + T) (hk₂ : 0 ≤ K₂) (hkb : K₂ ≤ B*K)
    (ht : T ≤ (a+B)*J) (hlo : a^2*J ≤ T₂) (hhi : T₂ ≤ (a+B)^2*J)
    (hv : V = D₂ + K₂ + T₂) :
    a^2*J ≤ V ∧ V ≤ a*(a+B) + (a+B)*(a+2*B)*J := by
  constructor
  · linarith
  · have bound : K ≤ a + (a+B)*J := by linarith
    linarith only [hv, hda, hkb, hhi, mul_le_mul_of_nonneg_left bound hB]

/-- One signed edge of the corrected Markov walk. -/
theorem correctedEdge (x y c c' s : ℝ) (flip : Bool) :
    x + s*y + (if flip then -s else s)*c' - (x + s*c) =
    s*(y + (if flip then -c' else c') - c) := by
  cases flip <;> simp <;> ring

end Boussinesq.Disorder

namespace Boussinesq.Disorder

/-- Split off one unseen bit b. Relative to the uniform law the density is
2q on odd tails and 2(1-q) otherwise. Every observable of the other bits
has the same sum under either weighting. -/
theorem parityMarginal {α : Type*} [Fintype α] (oddRest : α → Bool)
    (f : α → ℝ) (q : ℝ) :
    (∑ x : α, ∑ b : Bool, (if b = oddRest x then 2*(1-q) else 2*q)*f x) =
    ∑ x : α, ∑ _b : Bool, f x := by
  apply Finset.sum_congr rfl
  intro x _
  cases oddRest x <;> simp <;> ring

/-- At the renewal vertex the single random increment is centered and its
second moment per unit length equals the proposed variance. -/
theorem parityVariance (k q length : ℝ) (hq : 0 < q) (hl : 0 < length) :
    let c := k / (2*q)
    q*(k-2*c) + (1-q)*k = 0 ∧
    (q*(k-2*c)^2 + (1-q)*k^2)/length = k^2*(1-q)/(q*length) := by
  dsimp
  constructor <;> field_simp <;> ring

end Boussinesq.Disorder

namespace Boussinesq.Disorder

/-- The same probe evaluated at n consecutive stretch cells detects every
mode if its one-cell responses are nonzero and the multipliers are distinct. -/
theorem probeDetects {n : ℕ} {node response coeff : Fin n → ℂ}
    (hd : Function.Injective node) (hr : ∀ j, response j ≠ 0)
    (obs : ∀ i : Fin n, (∑ j : Fin n, coeff j * response j * node j ^ (i : ℕ)) = 0) :
    coeff = 0 := by
  have h : (fun j => coeff j * response j) = 0 :=
    Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero hd obs
  funext j
  exact (mul_eq_zero.mp (show coeff j * response j = 0 from congrFun h j)).resolve_right (hr j)

/-- The trace error in the one-probe estimate is absorbed as soon as
the local mass dominates twice that error. -/
theorem probeLower {mass probe C err : ℝ} (hc : 0 < C)
    (h : mass ≤ C*probe + err) (small : 2*err ≤ mass) :
    mass/(2*C) ≤ probe := by
  rw [div_le_iff₀ (by positivity)]
  linarith

end Boussinesq.Disorder

namespace Boussinesq.Disorder

/-- Left and right Cauchy estimates give the sharp Dirichlet evaluation bound.
Here a,b are the two distances and u,v the two gradient energies. -/
theorem intervalEvaluation {a b u v y δ : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hd : 0 < δ) (hl : y ≤ a*u) (hr : y ≤ b*v) (he : δ*(u+v) ≤ 1) :
    y ≤ (a+b)/(4*δ) := by
  have h : (a+b)*y ≤ a*b*(u+v) := by
    linarith only [mul_le_mul_of_nonneg_left hl hb.le, mul_le_mul_of_nonneg_left hr ha.le]
  rw [le_div_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ (show 0 < a+b by positivity)
  linarith only [mul_le_mul_of_nonneg_left h hd.le,
    mul_le_mul_of_nonneg_left he (mul_pos ha hb).le, sq_nonneg (a-b)]

/-- A bounded count error before division by the length A/h. -/
theorem slopeSqueeze {A s x c n : ℝ} (hA : 0 < A)
    (hc : |2*A*x-n| ≤ c) (hr : |n-2*A*s| ≤ 1) :
    |x-s| ≤ (c+1)/(2*A) := by
  rw [le_div_iff₀ (by positivity)]
  rw [abs_le] at hc hr
  rcases hc with ⟨a,b⟩
  rcases hr with ⟨d,e⟩
  rw [← abs_of_pos (show 0 < 2*A by positivity), ← abs_mul, abs_le]
  constructor <;> linarith

end Boussinesq.Disorder

namespace Boussinesq.Disorder

/-- Positivity of the weight after splitting the two propagating directions. -/
theorem splitWeight {a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    (ha' : a ≤ 1/2) (hb' : b ≤ 1/2) (c : ℝ) (hc : 0 ≤ c) :
    0 < a*b+c*(1-a-b) :=
  add_pos_of_pos_of_nonneg (mul_pos ha hb) (mul_nonneg hc (by linarith))

/-- Absorption after solving the central scalar equation first. -/
theorem gapContraction {x y h C : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hh : 0 ≤ h) (hC : 0 ≤ C) (small : h*C*(1+C) < 1)
    (fast : x ≤ h*C*(x+y)) (slow : y ≤ C*x) : x = 0 ∧ y = 0 := by
  have bound := mul_le_mul_of_nonneg_left (add_le_add_right slow x) (mul_nonneg hh hC)
  have hzero : x = 0 := by
    by_contra hne
    have hpos : 0 < x := lt_of_le_of_ne hx (Ne.symm hne)
    linarith only [bound, fast, mul_lt_mul_of_pos_right small hpos]
  exact ⟨hzero, by rw [hzero, mul_zero] at slow; exact le_antisymm slow hy⟩

/-- The Markov exceptional-set estimate in VII.4.17. -/
theorem windowReciprocal {L k a I J : ℝ} (hl : 0 < L) (hk : 0 < k) (ha : 0 < a)
    (hj : 0 ≤ J) (cs : (L/k)^2 ≤ I*J) (mass : I ≤ L*a) :
    L/(k^2*a) ≤ J := by
  rw [div_pow, div_le_iff₀ (by positivity)] at cs
  rw [div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ hl
  linarith only [cs, mul_le_mul_of_nonneg_right mass (mul_nonneg hj (sq_nonneg k))]

/-- Fourier numerator after clearing the three frequency denominators in #240. -/
theorem triangleNumerator (x y p q r : ℝ) (hx : x ≠ 0) (hy : y ≠ 0)
    (hd : x-y ≠ 0) (hp : p ≠ 0) (hq : q ≠ 0) (hr : r ≠ 0) :
    -1/(p*q*x*y)+1/(q*r*y*(x-y))-1/(p*r*x*(x-y)) =
    ((x*p-y*q)/(x-y)-r)/(x*y*p*q*r) := by
  field_simp
  ring

/-- Sum of the two oriented cycles, in centered edge variables. -/
theorem triangleCycle (a b d : ℝ) :
    (1/2-d)*(1/2-b)*(1/2+a)+(1/2+d)*(1/2-a)*(1/2+b)
    = 1/4-a*b-d*(a-b) := by ring

/-- Positivity from the coefficient recursion for sin(q arcsin u). -/
theorem sineCoefficients (g : ℕ → ℝ) (q : ℝ) (hq : 0 ≤ q) (hu : q ≤ 1)
    (zero : g 0 = 0) (one : g 1 = q)
    (recurrence : ∀ n : ℕ, ((n : ℝ)+2)*(n+1)*g (n+2) = ((n : ℝ)^2-q^2)*g n)
    (n : ℕ) : 0 ≤ g n := by
  suffices h : ∀ m : ℕ, 0 ≤ g m ∧ 0 ≤ g (m+1) from (h n).1
  intro m
  induction m with
  | zero => exact ⟨le_of_eq zero.symm, by simpa only [Nat.zero_add, one] using hq⟩
  | succ m ih =>
    refine ⟨ih.2, ?_⟩
    apply nonneg_of_mul_nonneg_right _ (show 0 < ((m : ℝ)+2)*(m+1) by positivity)
    rw [recurrence]
    by_cases hm : m = 0
    · simp [hm, zero]
    have hm' : (1 : ℝ) ≤ m := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr hm
    exact mul_nonneg (sub_nonneg.mpr (pow_le_pow_left₀ hq (hu.trans hm') 2)) ih.1

/-- Fraction of isolated successes after discarding slow drops (#241). -/
theorem isolatedDrops (n : ℕ) {u loss : ℝ} (hu : 0 ≤ u) (h1 : u ≤ 1)
    (rare : (n : ℝ)*u ≤ 1/2) (slow : loss ≤ u/2) :
    u/4 ≤ (u-loss)*(1-u)^n := by
  have bern : ∀ j : ℕ, 1-(j : ℝ)*u ≤ (1-u)^j := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      rw [pow_succ, Nat.cast_succ]
      apply le_trans _ (mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr h1))
      nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) j) (sq_nonneg u)]
  have h : (1:ℝ)/2 ≤ (1-u)^n := by linarith [bern n]
  calc
    u/4 = (u/2)*(1/2) := by ring
    _ ≤ (u-loss)*(1-u)^n := mul_le_mul (by linarith) h (by norm_num) (by linarith)

/-- The tail and truncated second moment at the intermediate scale.
Here x = R^D, t = rho^D and h² x² = 1/R ≤ rho. -/
theorem middleScale {x t h rho : ℝ} (ht : 0 ≤ t)
    (scale : h^2*x^2 ≤ rho) :
    t*rho + h^2*(x^2*t) ≤ 2*t*rho := by
  linarith only [mul_le_mul_of_nonneg_right scale ht]

/-- Oppositely moving root branches cannot repeat a gap. -/
theorem distinctGaps {a b c d : ℝ} (h : (a-c)*(b-d) < 0) : b-a ≠ d-c := by
  intro he
  have eq : b-d = a-c := by linarith
  rw [eq] at h
  exact (not_lt_of_ge (mul_self_nonneg _)) h

/-- Below the independent-sign root, the moment is strictly below one. -/
theorem signMoment {t R : ℝ} (ht : 1 < t) (hr : t < R) :
    (R/t+t)/(R+1) < 1 := by
  have h : 0 < t := by linarith
  rw [div_lt_iff₀ (by linarith : 0 < R+1)]
  rw [← lt_sub_iff_add_lt, div_lt_iff₀ h]
  nlinarith [mul_pos (sub_pos.mpr ht) (sub_pos.mpr hr)]

/-- Tune the exponential moment without changing any shared linear statistic. -/
theorem momentMixture {a b : ℝ} (ha : a < 1) (hb : 1 < b) :
    ∃ s : ℝ, 0 < s ∧ s < 1 ∧ (1-s)*a+s*b = 1 ∧ ∀ x : ℝ, (1-s)*x+s*x = x := by
  have h : 0 < b-a := by linarith
  refine ⟨(1-a)/(b-a), div_pos (by linarith) h, (div_lt_iff₀ h).mpr (by linarith), ?_, ?_⟩
  · field_simp
    ring
  · intro x
    ring

/-- Two oppositely paired half-line powers realize a specified pair. -/
theorem halfPowers {u v : ℝ} (h : 0 ≤ u+v) :
    max u (-v) = u ∧ max (-u) v = v :=
  ⟨max_eq_left (by linarith), max_eq_right (by linarith)⟩

/-- Splitting the source into two parts: the scalar completion of squares. -/
theorem splitCost (p q x y : ℝ) :
    (p+q)*(p*x^2 + q*y^2) - p*q*(x+y)^2 = (p*x-q*y)^2 := by ring

/-- The weights in the frame product preserve the triangle inequality. -/
theorem gapWeight {c : ℝ} (hc : 0 ≤ c) (a b d : ℝ) :
    Real.exp (c*|a-d|) ≤ Real.exp (c*|a-b|)*Real.exp (c*|b-d|) := by
  rw [← Real.exp_add, ← mul_add]
  exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left (abs_sub_le a b d) hc)

/-- Bound the limiting dimension of the nonpositive intersection in odd order. -/
theorem neutralCount (k a b s : ℕ) (ha : a ≤ k) (hb : b ≤ k) :
    s+1 ≤ 2*k+1+s-(a+b) := by omega

/-- The limiting real-part operator on the radical in #244 forces even dimension. -/
theorem radicalEven {V : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    (A : Module.End ℂ V) (hsq : A * A = (-1/4 : ℂ) • (1 : Module.End ℂ V))
    (htr : (LinearMap.trace ℂ V A).im = 0) : Even (Module.finrank ℂ V) := by
  let P : Module.End ℂ V := (1/2 : ℂ) • (1 : Module.End ℂ V) + Complex.I • A
  have hp : IsIdempotentElem P := by
    change P * P = P
    dsimp [P]
    rw [add_mul, mul_add, mul_add]
    simp only [smul_mul_assoc, mul_smul_comm, one_mul, mul_one, hsq, smul_smul]
    rw [← mul_assoc Complex.I Complex.I, Complex.I_mul_I]
    module
  have h := congrArg Complex.re ((LinearMap.isProj_range_iff_isIdempotentElem P).mpr hp).trace
  simp [P, LinearMap.trace_one, Complex.mul_re, htr] at h
  have h' : (Module.finrank ℂ V : ℝ) =
      (Module.finrank ℂ (LinearMap.range P) : ℝ) + Module.finrank ℂ (LinearMap.range P) := by
    dsimp [P]
    linarith
  exact ⟨Module.finrank ℂ (LinearMap.range P), by exact_mod_cast h'⟩

/-- Removing paired positive and negative directions does not change
the signed excess. The residual space has at least its absolute value. -/
theorem signatureExcess (p q a b c d e f : ℕ)
    (pos : p = a+c) (neg : q = b+c)
    (posLimit : a+d = e+f) (negLimit : b+d = f) :
    p = q+e := by omega

/-- A nonzero eigenvector with real eigenvalue cannot meet the
radical nontrivially when the square on the radical is minus one quarter. -/
theorem noRealRadicalEigenvector {V : Type*} [AddCommGroup V] [Module ℂ V]
    (A : Module.End ℂ V) (v : V) (t : ℝ)
    (hsq : A (A v) = (-1/4 : ℂ) • v) (he : A v = (t : ℂ) • v) :
    v = 0 := by
  have h : ((t : ℂ) * t + 1/4) • v = 0 := by
    rw [he, map_smul, he, smul_smul] at hsq
    rw [add_smul, hsq, ← add_smul]
    norm_num
  have hpos : t*t + 1/4 ≠ 0 := by nlinarith [sq_nonneg t]
  have hc : ((t : ℂ) * t + 1/4) ≠ 0 := by
    simpa only [Complex.ofReal_add, Complex.ofReal_mul, Complex.ofReal_div,
      Complex.ofReal_one, Complex.ofReal_ofNat] using Complex.ofReal_ne_zero.mpr hpos
  exact (smul_eq_zero.mp h).resolve_left hc

end Boussinesq.Disorder
