# A smaller truncation error in the He–Tang–Wang argument

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate for independent review

In [He, Tang and Wang, §2.4, p. 7](https://hexagonmath.org/pdf/2612.09612v1#page=7) the last Cauchy–Schwarz estimate costs a square root. Keeping the two differences at the **same displacement** improves the loss in (2.5) from $O(\Lambda^{-1/2})$ to $O(\Lambda^{-1})$. The improvement below is analytic. It uses the moment bounds proved below and no local counting theorem. Converting it to a counting result also requires the authors' local count and dilation estimates.

## Truncation lemma

Work at energy $d/2$. Write $d\bar\xi=(2\pi)^{-d}d\xi$, $w=\int_{|\xi|^2\le d/2}d\bar\xi$, $W=w|\Omega|$, $\chi=1_\Omega$, and $H=\alpha_{d/2}W$. The Fourier projection $P$ onto the transforms of functions supported on $\Omega$ has kernel $\widehat\chi(\xi-\eta)$ with this measure. Thus
$$
 H=w\int(1-e^{-|v|^2/4})|\widehat\chi(v)|^2\,d\bar v .
$$
Set $f(x)=e^{x/4}/(1+16e^{-x})$, $g(\xi)=f(d/2-|\xi|^2)$, $M=PgP$ on $\operatorname{ran}P$. For $\Lambda\ge4$ let $\ell(0)=\ell'(0)=0$, $0\le\ell''\le4$, with $\ell''=0$ on $[4/\Lambda,\Lambda/2]$. Then for all sufficiently large $d$,
$$
 0\le\operatorname{Tr}(P\ell(g)P-\ell(M))\le C\Lambda^{-1}H. \tag{A}
$$
Here $C$ is absolute. In (2.5) take $\ell(y)=y^2-\int_0^y h(u)\,du$.

### The trace identity

Put $b=\ell'(g)$. For a normalized eigenvector $Mu=xu$, Jensen gives the lower bound on its diagonal entry. The tangent at $g$ gives the upper bound $\langle gu,bu\rangle-x\langle u,bu\rangle$. Summing this **before estimating it** gives
$$
 \operatorname{Tr}(PgbP-MPbP)
 =\frac12\int |\widehat\chi(v)|^2
 \int (g(\xi+v)-g(\xi))(b(\xi+v)-b(\xi))\,d\bar\xi\,d\bar v . \tag{B}
$$
Indeed the two diagonal terms use $\int|\widehat\chi|^2=|\Omega|$ and the two cross terms are the kernel formula for the product of the compressions. The symbols are bounded for fixed $d$, $0\le b\le4g$, $0\le\ell(g)\le2g^2$, and $g,g^2$ are integrable. This justifies the traces and the symmetry operation.

### Uniform moment bounds

For any unit vector $e$, with $\mu=d\bar\xi/w$,
$$
 \int (1+|e\cdot\xi|^4)(g+g^3)\,d\mu\le C . \tag{C}
$$
In $s=|\xi|^2-d/2$ the radial density is $(1+2s/d)_+^{d/2-1}\le e^{(1-2/d)s}$ on its support. For $s\ge0$ use $g\le e^{-5s/4}$, and for $s<0$ use $g\le e^{-s/4}$. The products decay exponentially on both sides for $d\ge16$. The conditional fourth moment is $3(d/2+s)^2/(d(d+2))$, bounded by $C(1+s^2)$. This proves (C).

### Two displacement ranges

For $|v|\ge1$ the product in (B) is at most the sum of the two diagonal terms because $g,b\ge0$. Since
$$
 0\le \ell'(y)\le 16/\Lambda+4y\,\mathbf1_{\{y>\Lambda/2\}}
 \le (16+8y^2)/\Lambda ,
$$
its inner integral is at most $Cw/\Lambda$ by (C).

For $0<|v|\le1$ set $e=v/|v|$. As $0<(\log f)'\le5/4$,
$$
 |\partial_e g|\le 3|e\cdot\xi|g,\qquad
 |\partial_e b|\le \frac{C}{\Lambda}|e\cdot\xi|(1+g^2).
$$
For the second estimate use $y\ell''(y)\le(16+8y^2)/\Lambda$ on the two tails and zero in the middle. Integrate each directional derivative along the segment from $\xi$ to $\xi+v$. After translating the first integration point to $\xi$, the other has the form $\xi+u$ with $|u|\le1$. We need only
$$
 \int(1+|e\cdot\xi|^2)g(\xi)(1+g(\xi+u)^2)\,d\mu\le C .
$$
This follows from $ab^2\le(a^3+2b^3)/3$ for $a,b\ge0$, translation invariance, $|e\cdot u|\le1$ and (C). The inner integral in (B) is thus at most $Cw|v|^2/\Lambda$. Combining the two ranges with $\min(1,|v|^2)\le C(1-e^{-|v|^2/4})$ proves (A).

## From (A) to a counting exponent

Write $G=W-N$, $J=w^{-1}\int g^2\,d\bar\xi$ and $J_h=\int_I h_0(\lambda)m_d(\lambda)\,d\lambda$ in the notation of [pp. 5–6](https://hexagonmath.org/pdf/2612.09612v1#page=5). Here $h_0$ is the tent before smoothing. We have $J\asymp1$ by (C) and the shell $-1\le s\le0$, and $0<J_h\le J$ since $h_0(\lambda)\le2\lambda$. The full square defect is at least $JH$ by the radial overlap argument of §2.4, rechecked in the [audit](codex-htw-validation.md). With a nonnegative smoothing kernel of mass one and width $\rho\le1/(2\Lambda)$ the tent has the required slope on the middle interval.

Suppose the local estimate for $D_t(k_\lambda)$ has error $aH$ above $G$, and the estimate comparing $m_d(\lambda)D_t(k_\lambda)$ with $D_0(k_\lambda)$ has absolute error $bH$. Integrating against the tent gives
$$
 (J-C/\Lambda)H\le J_hG+(aJ_h+b\Lambda^2)H .
$$
If the errors tend to zero this first gives $G\ge0$ and then
$$
 G\ge [1-O(\Lambda^{-1}+a+b\Lambda^2)]H .
$$
The choice of scales matters.

* **At the Lean project's fixed scales** $\Lambda=d^{1/512}$ and $\rho=1/\lceil d^{1/16}\rceil$, the pre-absorption errors in [Closing.lean](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/blob/2857b039df94825cf760d3dccd3d2057c88242b9/HighDimPolya/Quantitative/Closing.lean#L32-L41) have orders $a=O((1+\log d)^{116}\Lambda^{25}\rho)$ and $b\Lambda^2=O(\Lambda^{32}d^{-1/2}\rho^{-3})$. Their powers of $d$ are $-7/512$ and $-1/4$. Both are $o(d^{-1/512})$. Thus **$\gamma=1/512$** follows from those intermediate estimates and (A). The published final theorem with $\gamma=1/1024$ alone does not imply this. The original Lean code does not formalize (A).
* **With the [modified parameters](codex-htw-validation.md)** $\Lambda=d^{1/432}$ and the same width, we have $\rho\asymp\Lambda^{-27}$. The two costs are $O((1+\log d)^{116}\Lambda^{-2})$ and $O(\Lambda^{32-216+81})$. Thus (A) together with the modified intermediate estimates gives **$\gamma=1/432$** by hand. The original square-root truncation at this scale only gives $1/864$. The difference between $-103$ here and $-100$ in the scale check is the harmless bound $\lceil\Lambda^{27}\rceil\le\Lambda^{28}$ there.
* **Assuming the uniform powers stated in Remark 3(3)** on [p. 3](https://hexagonmath.org/pdf/2612.09612v1#page=3) for (2.3) and (2.4), use the paper's $\rho=d^{-1/13}$ and $\Lambda=d^\eta$. The errors up to logarithmic factors are $d^{25\eta-1/13}$ and $d^{31\eta-1/2+3/13}$. Here $\|k_\lambda\|_{C^2}=O(\rho^{-3})$, and only the dilation term pays the unweighted tent area. Each error is $o(d^{-\eta})$ for $0<\eta<1/338$. This gives, for example, **$\gamma=1/340$**. This version requires the power bounds for varying cutoffs. The fixed-scale formalization does not by itself verify them.

The gain concerns the asymptotic rate of the coefficient of heat loss. None of these arguments supplies a numerical starting dimension or strengthens the limiting coefficient beyond one.

## Checking exactly which estimates are used

In the formal project the profile is `profile16`, and the tent is $2\min((y-l)_+,(r-y)_+)$ with $l=2/\Lambda$ and $r=\Lambda-1/\Lambda$. The midpoint is $\Lambda/2+1/(2\Lambda)$. Thus, for $\rho\le1/(2\Lambda)$, convolution with the probability kernel preserves the slope $2$ on the whole interval in (A). All slopes have absolute value at most $2$ and the tent vanishes near zero. The primitive of the smoothed tent therefore yields precisely the admissible loss above. Integrating the layer deficit against that tent gives the difference of the two primitive traces by the spectral theorem and Tonelli applied to each nonnegative term. This identifies the term to which (A) applies.

I wrote the following extraction of the two estimates **before** any bound by the final rate. It is a separate Lean file to run with `lake env lean` in the built HTW project. Lean checked it against both the original and the [modified project](codex-htw-validation.md#a-parameter-change-in-the-formal-proof) with only `propext`, `Classical.choice` and `Quot.sound`. The power $116$ comes from $10+104+2$. This certifies the input to the integration step. The new trace inequality (A) remains a hand proof.

```lean
import HighDimPolya.Quantitative.Deficit
import HighDimPolya.Quantitative.CoordinateLimit
import Mathlib.Tactic
open MeasureTheory Filter
open scoped ENNReal
namespace HighDimPolya.Quantitative

theorem costs_before_truncation {φ : ℝ → ℝ} (hφ : SmoothingKernel 1 φ) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ᶠ d : ℕ in atTop,
      ∀ Ω : Set (Ambient d), ∀ ho : IsOpen Ω, 0 < volume Ω → volume Ω < ⊤ →
      ∀ x ∈ levelInterval d, ∀ hc : 0 < centerFactor d x,
      (∀ y : ℝ, |y-x| ≤ width d →
        layerDeficit ho.measurableSet hc y ≤ gap Ω +
          B * ((1 + Real.log d)^116 * scale d ^ 25 * width d) * quantumHeatScale Ω) ∧
      (let h := fun y => levelKernel φ d (y-x)
       |centerFactor d x ^ ((d:ℝ)/2) * traceDeficit ho.measurableSet hc h -
          traceDeficit ho.measurableSet zero_lt_one h| ≤
          B * (scale d ^ 30 * (d:ℝ)^(-(1:ℝ)/2) * (width d)⁻¹ ^ 3) * quantumHeatScale Ω) := by
  obtain ⟨A, ha, hp⟩ := gridPieceEstimate16
  obtain ⟨C, _, hc⟩ := costEstimate16_of_piece ha hp
  obtain ⟨K, _, hk⟩ := individualEstimate16
  obtain ⟨B₀, hB₀, hd⟩ := dilation16 hφ
  let B := max (7*|K| + 2*|C|) B₀
  have h₀ : B₀ ≤ B := le_max_right _ _
  have hl := localization_of_variation (le_max_left _ B₀) (variationEstimate16 hk hc)
  refine ⟨B, hB₀.trans h₀, ?_⟩
  filter_upwards [hl, hd B h₀] with d h₁ h₂
  intro Ω ho hv hf x hx h
  exact ⟨h₁ Ω ho hv hf x hx h, h₂ Ω ho hv hf x hx h⟩

#print axioms costs_before_truncation
end HighDimPolya.Quantitative
```
