# How fast can the Pólya heat test approach its limiting constant?

Research note for Lotfi Hermi. Candidate result for [the Pólya draft](../tex/polya-low-eigenvalues.tex), Section 7. Independent review and priority checks pending.

## Claim

Let $p=d/2$. For real $C>0$ put $K=(Cd)^p$, $t=\omega p/P_K$, and
$$T_d(C,\omega)=(4\pi t)^p Z_B(t).$$
Define $C_d^{\rm test}$ as the supremum of the $C$ for which some $\omega>0$ gives $T_d(C,\omega)<\psi_d(\omega p)$. This is the single-time criterion in the paper. It is downward closed in $C$ since the normalized trace decreases in time. With $h_d=\sqrt{2\log d/d}$,

$$\boxed{ C_d^{\rm test}=C_*(1-h_d+o(h_d)). }$$

Thus for each $\epsilon>0$ the criterion gives Pólya up to $[C_*d(1-(1+\epsilon)h_d)]^p$ for all sufficiently large $d$, using the argument below. The converse only limits this particular test. The number of indices gained over any fixed $C<C_*$ grows exponentially in $d$.

## A quantitative ball estimate

We need the following uniform refinement at fixed positive scale. Set $b=\beta/d^2$, $t=bR_d^2$, where $\beta$ ranges in a compact subinterval of $(0,\infty)$. Then
$$(4\pi t)^p Z_B(t)=\Theta(\beta/2)+O(d^{-1/2}). \tag{1}$$
Here $\Theta(x)=e^{-x/6}\mathbb E e^{-2\sqrt{x}A}$ for excursion area $A$. The qualitative estimate from the heat paper alone would not control the moving endpoint.

**Angular sum.** Use the radial notation of Proposition 10. Write $X=2b\nu^2/d$, $A_\nu=\nu^2-1/4$, and $Q_\nu=\sum_j e^{-b(j_{\nu,j}^2-A_\nu)}$. Let $f$ be the probability density proportional to $v^{d-2}e^{-bv^2}$ on the positive half-line. The exact multiplicity product and the same duplication calculation as in Proposition 10 give
$$T=2\sqrt{\pi\beta}\,e^{b/4}\sum_{\nu=d/2-1,d/2,\dots} f(\nu)
\prod_{i>0}(1-i^2/\nu^2)\,Q_\nu,$$
where the positive offsets $i$ in the multiplicity product are taken once. Under $f$, $bv^2$ has Gamma shape $(d-1)/2$ and unit scale. Hence $\mathbb E|X-1|=O(d^{-1/2})$ and the mass outside $[1/2,2]$ is exponentially small by Chernoff.

These estimates apply to the unit mesh as well. The density has maximum $O(\sqrt b)=O(1/d)$ by the maximum-to-integral estimate of Proposition 10. For a function of bounded variation the error between its unit mesh sum and integral is at most its total variation, by integration on successive unit cells. Apply this to $f$ and to $f|X-1|$ restricted to the central interval, with zero extension. Both have variation $O(1/d)$ by unimodality and the bounded variation of the central weight. The central interval lies above the initial mesh point for large $d$. On the two tails use monotonicity toward the mode to bound the sum by the integral with endpoints extended one unit. Those enlarged tails are still exponentially small by Chernoff. Since $Q_\nu\le\sum_{j\ge1}e^{-b\pi^2j^2}=O(d)$ and the product is at most one, both tails are negligible.

In the central interval $\nu\asymp d^{3/2}$. The sum of $i^2$ is $d^3/24+O(d^2)$ and $\sum i^4=O(d^5)$. Expanding the logarithm gives the product as $\exp[-\beta/(12X)+O(1/d)]$.

**Radial sum.** Write $L=(2A_\nu)^{1/3}\asymp d$, $w=bL^2$ and $u=L(1-r)$. Subtract $A_\nu$ and divide by $L^2$. The resulting potential is
$$V(u)=\tfrac L2[(1-u/L)^{-2}-1]\ge u,$$
and $V(u)\le (1+O(d^{-1/2}))u$ for $0\le u\le2\sqrt d$. Let $\mu_j$ denote these scaled eigenvalues. Then $\mu_j\ge\alpha_j$ by extension by zero. To bound them above, take any unit vector $g$ in the span of the first $j$ half-line Airy modes. Cut it off with $\chi=1$ up to $\sqrt d$, linear to zero at $2\sqrt d$, and zero beyond. Its squared norm after cutting is at least $1-\alpha_j/\sqrt d$ since $\int u|g|^2\le\alpha_j$. For the half-line Airy operator $H$,
$$\langle\chi g,H\chi g\rangle_{\rm form}
=\operatorname{Re}\langle\chi^2g,Hg\rangle+\|\chi'g\|^2\le\alpha_j+1/d.$$
The potential change adds $O(\alpha_j/\sqrt d)$. For $\alpha_j\le\sqrt d/2$ the cut is injective and min–max gives
$$0\le\mu_j-\alpha_j\le O((1+\alpha_j^2)/\sqrt d).$$
Since $w$ stays in a positive compact interval, the weighted errors sum to $O(d^{-1/2})$ by finiteness of the Airy trace at half the minimum $w$. The remaining terms are exponentially small in $\sqrt d$ by the same comparison. Thus $Q_\nu=Q(w)+O(d^{-1/2})$, with $Q(w)=\sum_j e^{-w\alpha_j}$.

Now $w=\beta^{1/3}X^{2/3}(1+O(d^{-3}))$. Both the limiting product and $Q$ are Lipschitz on the central ranges, so replacing $X$ by 1 costs $O(d^{-1/2})$ after summation. This gives $2\sqrt{\pi\beta}e^{-\beta/12}Q(\beta^{1/3})$, which is (1) by the excursion formula.

## Optimizing the test

For $C$ near $C_*$ and $\omega$ in any positive compact interval, $\beta=\omega e^2/(2CG_d^2)$, $G_d=1+O(\log d/d)$. Thus
$$T_d(C,\omega)=\Theta(X_*\,\omega C_*/C)+O(d^{-1/2}). \tag{2}$$
The derivative of $\Theta$ at $X_*$ is strictly negative, directly from its Laplace representation.

Set $H_0=2e^{-2}=\Theta(X_*)$, $q=p+3$. The exact split in Section 6 yields
$$\psi_d(\omega p)=A_d\,\mathbb P(\Gamma_q>\omega(p+2))+B_d(\omega),$$
where $A_d=H_0+O(1/d)$ and
$$0\le B_d(\omega)\le (\omega p)^p e^{-\omega p}/\Gamma(p+1)
\le (2\pi p)^{-1/2}e^{-pI(\omega)},\qquad I(v)=v-1-\log v.$$

**Sufficiency.** Fix $0<\epsilon<1$, $C=C_*(1-(1+\epsilon)h_d)$ and $\omega=1-h_d$. Chernoff bounds the omitted lower gamma tail by $\exp[-q I(\omega)]\le d^{-1/2}$. Equation (2) gives $T_d=H_0+\Theta'(X_*) X_*\epsilon h_d+o(h_d)$. This proves strict success.

**Necessity.** Take $C=C_*(1-(1-\epsilon)h_d)$. We first restrict possible successful times. For $\omega\le1/2$, monotonicity and (2) at $1/2$ put $T_d$ strictly above $H_0$ by a fixed margin. For $\omega\ge2$ the upper gamma tail is at most $e^{-q I(\omega(p+2)/q)}\le e^{1-pI(\omega)}$ for large $d$. Indeed $qI(\omega(p+2)/q)-pI(\omega)=2\omega-3-3\log\omega-q\log(1-1/q)>-1$ there. Hence $\psi_d=O(e^{-pI(\omega)})$. To bound the trace from below use convexity of $\log Z_B$ in $\omega$. With $a=5/4$, $b_0=3/2$ and $L=\log(b_0/a)/(b_0-a)<0.73$, extrapolate the secant through $a,b_0$. Equation (2) bounds the two log normalized traces there by constants in absolute value. Therefore
$$\log T_d(C,\omega)\ge p[\log(\omega/b_0)-L(\omega-b_0)]-O(1+\omega).$$
Adding $p I(\omega)$ gives a lower bound with leading bracket $\omega-1-\log b_0-L(\omega-b_0)$, positive at 2 and increasing linearly. This excludes all $\omega\ge2$ uniformly.

Within $[1/2,2]$ success requires $\omega\to1$ by (2), the strict decrease of $\Theta$, and gamma concentration above any fixed $\omega>1$. Also $\omega\ge1$ is impossible along a successful subsequence since the omitted lower tail at $p+2=q-1$ tends to $1/2$ by the central limit theorem. From (2) and $\psi_d\le H_0+O(d^{-1/2})$ any successful $\omega$ must satisfy
$$1>\omega\ge C/C_*-O(d^{-1/2})\ge1-(1-\epsilon/2)h_d.$$
On this window (2) gives $T_d\ge H_0-O(h_d)$. But the omitted gamma mass is much larger than $h_d$. Indeed put $v=(1-(1-\epsilon/2)h_d)(1-1/q)$. Integrate the gamma density on $[qv-1/h_d,qv]$. Its log derivative is $O(h_d)$ there, and Stirling gives density at the right endpoint comparable to $q^{-1/2}e^{-qI(v)}$. Thus the omitted mass is at least a constant times
$$\frac{e^{-qI(v)}}{\sqrt q\,h_d}
=\frac{d^{-(1-\epsilon/2)^2/2+o(1)}}{\sqrt q\,h_d}\gg h_d,$$
where the ratio to $h_d$ diverges. This contradicts success and proves the claim.

## Explicit applications

[verify_edge.py](../python/verify_edge.py) checks finite thresholds using Proposition 10 and the paper's gamma bound, independently of the moving-endpoint proof. For each row use $J=45$, $\omega=1-m/\sqrt D$ fixed throughout $d\ge D$. These are sufficient dimensions. The calculation reuses the existing Airy scan and trace bound.

| C | D | m |
|---|---:|---:|
| 2.01 | $10^6$ | 6 |
| 2.02 | $10^7$ | 6 |
| 2.025 | $10^8$ | 6 |
| 2.028 | $10^9$ | 6 |
| 2.0288 | $10^{11}$ | 7 |
| 2.02885 | $10^{13}$ | 7 |
| 2.028858 | $10^{15}$ | 8 |
| 2.0288589 | $10^{20}$ | 9 |
