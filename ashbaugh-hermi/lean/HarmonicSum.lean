import Mathlib.Analysis.SpecialFunctions.Trigonometric.Cotangent
import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
import Mathlib.Tactic

/-! The responses of a moving domain, summed over all allowed harmonics.
Prepared for Lotfi Hermi. Formula (1.2) of tex/moving-domains.tex. -/

namespace HarmonicSum
open Real

lemma recast {α : Type*} {f g : α → ℝ} {a b : ℝ} (h : HasSum f a)
    (e : ∀ x, g x = f x) (e' : b = a) : HasSum g b := by
  rw [e', show g = f from funext e]; exact h

/-- The partial fraction series of the hyperbolic cotangent. -/
theorem coth_series {y : ℝ} (hy : y ≠ 0) :
    HasSum (fun k : ℕ => y^2/(y^2 + (2*π*(k+1))^2))
      ((y/2*(cosh (y/2)/sinh (y/2)) - 1)/2) := by
  have hpi : (π:ℂ) ≠ 0 := by exact_mod_cast pi_ne_zero
  have hyc : (y:ℂ) ≠ 0 := by exact_mod_cast hy
  have hI := Complex.I_ne_zero
  set x : ℂ := ((y/(2*π) : ℝ):ℂ)*Complex.I with hx
  have him : x.im = y/(2*π) := by rw [hx, Complex.im_ofReal_mul, Complex.I_im, mul_one]
  have hz : x ∈ Complex.integerComplement := by
    rw [Complex.mem_integerComplement_iff]
    rintro ⟨n, hn⟩
    have h := congrArg Complex.im hn
    rw [him, Complex.intCast_im] at h
    exact (div_ne_zero hy (by positivity)) h.symm
  have hx0 : x ≠ 0 := Complex.integerComplement.ne_zero hz
  have hsq : x^2 = -((y:ℂ)/(2*π))^2 := by
    rw [hx, mul_pow, Complex.I_sq]; push_cast; ring
  have hs := ((summable_cotTerm hz).hasSum.mul_left (x/4))
  rw [← cot_series_rep' hz] at hs
  have hden (k : ℕ) : (y:ℂ)^2 + (2*π*(k+1))^2 ≠ 0 := by
    have : (0:ℝ) < y^2 + (2*π*(k+1))^2 := by positivity
    exact_mod_cast this.ne'
  have term (k : ℕ) : x/4*cotTerm x k
      = ((y^2/(y^2 + (2*π*(k+1))^2) : ℝ):ℂ)/2 := by
    rw [cotTerm_identity hz]
    have e : (x+(k+1))*(x-(k+1)) = -((y:ℂ)^2+(2*π*(k+1))^2)/(2*π)^2 := by
      have : (x+(k+1))*(x-(k+1)) = x^2-(k+1)^2 := by ring
      rw [this, hsq]; field_simp; ring
    rw [e]
    have : x/4*(2*x*(1/(-((y:ℂ)^2+(2*π*(k+1))^2)/(2*π)^2)))
        = x^2/2*(1/(-((y:ℂ)^2+(2*π*(k+1))^2)/(2*π)^2)) := by ring
    rw [this, hsq]
    push_cast
    have := hden k
    field_simp
  have value : x/4*(π*Complex.cot (π*x) - 1/x)
      = (((y/2*(cosh (y/2)/sinh (y/2)) - 1)/2 : ℝ):ℂ)/2 := by
    have hpx : (π:ℂ)*x = ((y/2 : ℝ):ℂ)*Complex.I := by
      rw [hx]; push_cast; field_simp
    have hsinh : (Complex.sinh (y/2)) ≠ 0 := by
      have : sinh (y/2) ≠ 0 := by rw [Ne, sinh_eq_zero]; simpa using hy
      have h2 : ((sinh (y/2) : ℝ):ℂ) ≠ 0 := by exact_mod_cast this
      simpa using h2
    have : x/4*(π*Complex.cot (π*x) - 1/x) = (π*x*Complex.cot (π*x) - 1)/4 := by
      field_simp
    rw [this, hpx, Complex.cot, Complex.cos_mul_I, Complex.sin_mul_I]
    push_cast
    field_simp
    ring
  rw [value] at hs
  have h2 := hs.mul_left 2
  have h3 : HasSum (fun k : ℕ => ((y^2/(y^2 + (2*π*(k+1))^2) : ℝ):ℂ))
      (((y/2*(cosh (y/2)/sinh (y/2)) - 1)/2 : ℝ):ℂ) := by
    have e : (fun k : ℕ => ((y^2/(y^2 + (2*π*(k+1))^2) : ℝ):ℂ))
        = fun k => 2*(x/4*cotTerm x k) := by
      funext k; rw [term]; ring
    rw [e, show (((y/2*(cosh (y/2)/sinh (y/2)) - 1)/2 : ℝ):ℂ)
      = 2*((((y/2*(cosh (y/2)/sinh (y/2)) - 1)/2 : ℝ):ℂ)/2) by ring]
    exact h2
  exact Complex.hasSum_ofReal.1 h3

variable {ι : Type*}

/-- One pair of levels. `r` and `s` are its Gibbs weights and `v` the energy step. -/
theorem pair {t v r s : ℝ} (ht : 0 < t) (gibbs : s = r*exp (-(t*v))) (m : ℝ) :
    HasSum (fun k : ℕ => (r-s)*v*m*(v^2/(v^2+(2*π*(k+1)/t)^2)))
      (t/4*((r+s)*(v^2*m)) - (r-s)*v*m/2) := by
  rcases eq_or_ne v 0 with rfl | hv
  · simp
  have hy : t*v ≠ 0 := mul_ne_zero ht.ne' hv
  have h := (coth_series hy).mul_left ((r-s)*v*m)
  have hsinh : sinh (t*v/2) ≠ 0 := by
    rw [Ne, sinh_eq_zero]; exact div_ne_zero hy two_ne_zero
  have key : (r-s)*cosh (t*v/2) = (r+s)*sinh (t*v/2) := by
    have e : exp (-(t*v)) = exp (-(t*v/2))*exp (-(t*v/2)) := by
      rw [← exp_add]; ring_nf
    have e1 : exp (t*v/2)*exp (-(t*v/2)) = 1 := by rw [← exp_add]; simp
    rw [gibbs, e, cosh_eq, sinh_eq]
    linear_combination (-r*exp (-(t*v/2)))*e1
  refine recast h (fun k => ?_) ?_
  · have : (0:ℝ) < v^2+(2*π*(k+1)/t)^2 := by positivity
    have h3 : (0:ℝ) < (t*v)^2+(2*π*(k+1))^2 := by positivity
    congr 1
    rw [div_eq_div_iff this.ne' h3.ne']
    field_simp
  · field_simp
    linear_combination (-4*t*v*m)*key

/-- **The sum rule.** Levels `E`, squared position elements `m i j`, Gibbs weights
`ρ`. Each unordered pair is counted twice, whence the factors one half and two.
`unit` is the total probability in (1.1) and `comm` the commutator identity. -/
theorem sum_rule {t K : ℝ} (ht : 0 < t) (E ρ κ : ι → ℝ) (m : ι → ι → ℝ)
    (hm : ∀ i j, 0 ≤ m i j) (sym : ∀ i j, m i j = m j i) (hρ : ∀ i, 0 ≤ ρ i)
    (gibbs : ∀ i j, ρ j = ρ i*exp (-(t*(E j-E i))))
    (unit : HasSum (fun p : ι × ι => (ρ p.1-ρ p.2)*(E p.2-E p.1)*m p.1 p.2) 2)
    (comm : ∀ i, HasSum (fun j => (E j-E i)^2*m i j) (4*κ i))
    (energy : HasSum (fun i => ρ i*κ i) K) :
    HasSum (fun k : ℕ => 1/2*∑' p : ι × ι, (ρ p.1-ρ p.2)*(E p.2-E p.1)*m p.1 p.2*
      ((E p.2-E p.1)^2/((E p.2-E p.1)^2+(2*π*(k+1)/t)^2))) (t*K-1/2) := by
  set w : ι × ι → ℝ := fun p => (ρ p.1-ρ p.2)*(E p.2-E p.1)*m p.1 p.2 with hw
  have wpos (p) : 0 ≤ w p := by
    refine mul_nonneg ?_ (hm _ _)
    rw [gibbs p.1 p.2]
    have : ρ p.1-ρ p.1*exp (-(t*(E p.2-E p.1))) = ρ p.1*(1-exp (-(t*(E p.2-E p.1)))) := by ring
    rw [this, mul_assoc]
    refine mul_nonneg (hρ _) ?_
    rcases le_total 0 (E p.2-E p.1) with h | h
    · exact mul_nonneg (sub_nonneg.2 (exp_le_one_iff.2 (by nlinarith))) h
    · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.2 (one_le_exp (by nlinarith))) h
  have left : HasSum (fun p : ι × ι => ρ p.1*((E p.2-E p.1)^2*m p.1 p.2)) (4*K) := by
    have row (i) := (comm i).mul_left (ρ i)
    have hs : Summable (fun p : ι × ι => ρ p.1*((E p.2-E p.1)^2*m p.1 p.2)) := by
      refine (summable_prod_of_nonneg fun p =>
        mul_nonneg (hρ _) (mul_nonneg (sq_nonneg _) (hm _ _))).2
        ⟨fun i => (row i).summable, ?_⟩
      refine (energy.summable.mul_left 4).congr fun i => ?_
      rw [(row i).tsum_eq]; ring
    have h1 := hs.hasSum.prod_fiberwise row
    have h2 := energy.mul_left 4
    have : (∑' p : ι × ι, ρ p.1*((E p.2-E p.1)^2*m p.1 p.2)) = 4*K := by
      exact h1.unique (recast h2 (fun i => by ring) rfl)
    rw [← this]; exact hs.hasSum
  have right : HasSum (fun p : ι × ι => ρ p.2*((E p.2-E p.1)^2*m p.1 p.2)) (4*K) := by
    refine recast ((Equiv.prodComm ι ι).hasSum_iff.2 left) (fun p => ?_) rfl
    simp only [Function.comp, Equiv.prodComm_apply, Prod.fst_swap, Prod.snd_swap]
    rw [sym p.1 p.2]; ring
  let g : ι × ι → ℝ := fun p => t/4*((ρ p.1+ρ p.2)*((E p.2-E p.1)^2*m p.1 p.2)) - w p/2
  have hg : HasSum g (t/4*(4*K+4*K)-2/2) := by
    refine recast (((left.add right).mul_left (t/4)).sub (unit.div_const 2)) (fun p => ?_) rfl
    simp only [g, hw]; ring
  let F : (ι × ι) × ℕ → ℝ := fun q => w q.1*
      ((E q.1.2-E q.1.1)^2/((E q.1.2-E q.1.1)^2+(2*π*(q.2+1)/t)^2))
  have rows (p) : HasSum (fun k => F (p, k)) (g p) := pair ht (gibbs p.1 p.2) (m p.1 p.2)
  have Fpos (q) : 0 ≤ F q := mul_nonneg (wpos _) (by positivity)
  have hF : Summable F := (summable_prod_of_nonneg Fpos).2
    ⟨fun p => (rows p).summable, hg.summable.congr fun p => (rows p).tsum_eq.symm⟩
  have total : ∑' q, F q = t/4*(4*K+4*K)-2/2 := (hF.hasSum.prod_fiberwise rows).unique hg
  have hF' : HasSum F (t/4*(4*K+4*K)-2/2) := by rw [← total]; exact hF.hasSum
  have swap : HasSum (fun q : ℕ × (ι × ι) => F (q.2, q.1)) (t/4*(4*K+4*K)-2/2) :=
    recast ((Equiv.prodComm ℕ (ι × ι)).hasSum_iff.2 hF') (fun _ => rfl) rfl
  have cols : HasSum (fun k : ℕ => ∑' p : ι × ι, F (p, k)) (t/4*(4*K+4*K)-2/2) :=
    swap.prod_fiberwise fun k => (swap.summable.prod_factor k).hasSum
  have done := cols.mul_left (1/2)
  exact recast done (fun _ => rfl) (by ring)

end HarmonicSum

#print axioms HarmonicSum.coth_series
#print axioms HarmonicSum.sum_rule
