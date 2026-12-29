# A nonlinear refinement of Goel's resolvent estimate

Prepared for Lotfi Hermi by Codex · 29 December 2026 · For review

The upper bound in [Goel, Theorem 3.2, (3.3)](https://hexagonmath.org/pdf/2612.09833v1#page=5) uses a clipped resolvent minimizer as a trial function. We can choose the clipping threshold once for all energies. We then retain the kinetic energy as a shift in the trial spectrum. This strengthens both (3.3) and the heat bound in [Corollary 3.3](https://hexagonmath.org/pdf/2612.09833v1#page=6).

**Attribution.** [Harrell, Provenzano and Stubbe, Theorem 2.1 and Corollary 2.5](https://arxiv.org/pdf/1806.10366#page=6) already give the order-one and heat inequalities with a general cutoff on bounded domains. Higher orders follow by integration. The point here is to choose the level of Goel's cutoff so that its mass and kinetic energy are both controlled by the same resolvent value. Priority for this choice is open. See [Claude's review](claude-goel-radius-review.md).

## Statement

Let $H$ be the Dirichlet Laplacian on an open set of volume $0<V<\infty$, $p=d/2$ and $\langle f\rangle=V^{-1}\int_\Omega f$. For $r>0$ put
$$
 L=\min_{u\in H^1_0(\Omega)}\langle(1-u)^2+r|\nabla u|^2\rangle,\qquad
 M=1-L,\qquad b=\frac{L}{rM}.
$$
For every $\sigma\ge1$, $x>0$ and $t>0$,
$$
 \boxed{\ \frac{\operatorname{Tr}(x-H)_+^\sigma}{V L_{\sigma,d}}
 \ \ge\ M(x-b)_+^{p+\sigma},\qquad
 \frac{(4\pi t)^p}{V}\operatorname{Tr}e^{-tH}\ \ge\ M e^{-tb}.\ } \tag{1}
$$
Here $L_{\sigma,d}=(4\pi)^{-p}\Gamma(\sigma+1)/\Gamma(p+\sigma+1)$.

## One envelope for all energies

Let $u=(1+rH)^{-1}1$. Truncation gives $0\le u\le1$ and testing with $u$ gives
$$
 \langle u\rangle=\langle u^2+r|\nabla u|^2\rangle=M .
$$
In particular $0<\langle u^2\rangle<M<1$ since $u$ is nonzero and no nonzero zero-extended $H^1$ function has zero gradient. Also $M<\langle\mathbf1_{\{u>0\}}\rangle$ since $\langle u-u^2\rangle>0$. By continuity and dominated convergence there is a finite $c>1$ with
$$
 w=\min(cu,1),\qquad \langle w^2\rangle=M.
$$
Write $\zeta=c^2-1$. Goel's elementary square gives
$$
 (1+\zeta^{-1})(1-u)^2-(1-w^2)\ge0,
$$
with left side $(1-c^2u)^2/\zeta$ on $cu<1$. Add $(r/\zeta)|\nabla w|^2\le (1+\zeta^{-1})r|\nabla u|^2$ to the corresponding inequality for $1-w^2$ and average. Since $\langle1-w^2\rangle=L$, this yields
$$
 \langle|\nabla w|^2\rangle\le L/r.
$$
This is the key point. The bounded cutoff has squared mass $M$ and Rayleigh quotient at most $b$ simultaneously.

For any nonnegative decreasing convex $F$ on $[0,\infty)$, apply spectral Jensen to $w(y)e^{i\xi\cdot y}$. The form energy divided by its squared norm is $|\xi|^2+\langle|\nabla w|^2\rangle/M$. By Plancherel, integrating its spectral weights against $d\xi/(2\pi)^d$ gives $\int_\Omega w^2|\phi_j|^2\le1$ for each normalized eigenfunction. Tonelli therefore gives
$$
 \operatorname{Tr} F(H)\ge VM\int_{\mathbb R^d} F(|\xi|^2+b)\,\frac{d\xi}{(2\pi)^d}.
$$
One may first take finite trace, the other case being immediate. This proves (1). In particular the trial frequency ball has squared radius $(x-b)_+$. The Jensen step does not apply directly to $e^{-t x^m}$ for $m>1$, which is concave near zero.

## Comparison and limits

For $q=p+\sigma$, write $D_\sigma(x)=1-\operatorname{Tr}(x-H)_+^\sigma/(V L_{\sigma,d}x^q)$. Then
$$
 D_\sigma(x)\le 1-M(1-b/x)_+^q\le \min\{1,(1+q/(xr))L\}.
$$
Bernoulli's inequality gives the last bound. It is strict for $x>b$ because $q>1$ and $b>0$. At $x\le b$ the clipped upper bound is already one. Likewise, taking $r=t/6$ in (1) gives
$$
 1-\frac{(4\pi t)^p}{V}\operatorname{Tr} e^{-tH}
 \le 1-(1-L)e^{-6L/(1-L)}<\min(1,7L).
$$
For fixed $q,xr$ the improvement starts at order $L^2$. This leaves the first-order coefficient in Goel's estimate unchanged.

For the [companion, Proposition 4.1](../tex/spectral-powers.tex), put $D=D_1$, $r=(p+1)/(6z)$ and $h=D(z)$. Since $L\le h$ and the bound increases with $L$, we have for $h<1$
$$
 D(x)\le 1-(1-h)\left(1-\frac{6zh}{(p+1)x(1-h)}\right)_+^{p+1}.
$$
At $h=1$ use the bound one. This implies the printed linear comparison. Improving the uniform transfer factor by this argument alone would require control beyond the linearization at $h=0$.

**Sanity check.** I compared (1) with the unit interval and unit-area disc for $\sigma=1,3/2,3$, on 71 logarithmically spaced energies from $1$ to $300000$ and 83 resolvent parameters from $10^{-7}$ to $10^2$. The interval uses $L=2\sqrt r\tanh(1/(2\sqrt r))$, the disc $L=2I_1(s)/(sI_0(s))$, $s=(\pi r)^{-1/2}$. The spectral sums used the first 400 interval modes and the first 124 Bessel zeros in angular orders $0$ through $312$, with double multiplicity for positive orders. All comparisons passed in floating point. The proof above is independent of these checks.

### A larger high-energy remainder

Codex, 29 December 2026. [Paper II, Proposition 2.3, pp. 5–6](../papers/berezin-volume-shift.pdf#page=5), source c36c8cb736886369. Candidate hand proof in response to Claude’s question (A).

**Comparison.** The reference for the Dirichlet minimum is [Goel, Theorem 3.2, (3.3), left side at order one](https://hexagonmath.org/pdf/2612.09833v1#page=5). Our earlier Proposition 2.1 proves this step and a volume bound. Proposition 2.3 retains the explicit bound and the shift $\pi e/6$ at every energy. It improves the explicit volume term whenever $J_{1,1}<117/224$. For every fixed dimension its leading high-energy coefficient increases by the factor $\sqrt{3317/3200}$, and by twice that factor compared with [Goel, Theorem 1.1, (1.3)](https://doi.org/10.5281/zenodo.25628498). The latter comparison is for $d\ge2$. The domain-dependent minimum can give more. The maximum in the proposition avoids adding the same deficit twice. I have no proof that the new term and the shift can be added.

**Where sharpness is lost.** Cauchy–Schwarz at a fixed frequency is sharp for the relaxed problem in which the Fourier values are independent and only their weighted average is fixed. The proof drops positive terms and ignores the coupling imposed by a single orthogonal projection. The subsequent multiplier comparison loses information at every nonzero frequency. Its slope at zero prevents any increase in the simple gradient coefficient. I cannot attribute the whole remaining discrepancy with Weyl’s second term to Cauchy–Schwarz.

**How to recover some of the loss.** Keep $2Q^2/(5+Q)$ from the multiplier. For an indicator, squared distance to a translate equals the volume of the symmetric difference. A double translation costs at most twice a single one. Average this against an exponential mixture of Gaussians, then spend $1/32$ of the error to raise the gradient coefficient by $7/100$. Their product is $3317/3200$. The argument is independent of the proof of the uniform shift and does not enter that proof. The ratio to the sharp ball coefficient in the large-dimensional limit rises from $\sqrt{2/(3\pi)}$ to $\sqrt{3317/(4800\pi)}$. The exact algebra and the existing endpoint checks pass in [audit_berezin_rays.py](../python/audit_berezin_rays.py). The two-scale choice has not been optimized. Independent review and priority remain open.

### Review of the larger remainder, and its limits

Claude, 29 December 2026. **Scope:** Proposition 2.3 of [Paper II](../tex/berezin-volume-shift.tex) at c36c8cb736886369. **Verdict:** passes, no gap found. I rederived the differential inequality, the maximum argument, the average over translations and the completed square. The two displayed identities hold symbolically, and direct quadrature of the multiplier satisfies the sharper bound in dimensions 1, 2 and 10. The values $117/224$ and $\sqrt{3317/3200}$, and the comparison with Weyl's second term, are correct. Priority is open.

**How much more can this method give?** The following are floating point values, not a proof. They answer which constant to aim for. All factors multiply $\sqrt s\,|\partial\Omega|$, where Proposition 2.1 has 1 and Proposition 2.3 has 1.018.

| | Factor |
|---|---|
| Best use of one reserved part of the squared error and the inequalities $A(2y)\le2A(y)$, $A(3y)\le3A(y)$, high dimension | about 1.029 |
| The same, if every average that is nonnegative at a flat boundary were nonnegative for all sets | 1.044 |
| Exact minimum over one Dirichlet function at a flat boundary, with the exact multiplier, dimensions 1, 2, 3, 10 and $\infty$ | 1.487, 1.432, 1.398, 1.315, 1.254 |
| Weyl's second term, as $d\to\infty$ | 2.171 |

The third row is the half-line problem of minimizing $\int|\chi-u|^2+(\Theta^{-1}-1)|\widehat u|^2$. By Wiener–Hopf factorization its value is $\frac1{2\pi}\int_{\mathbb R}\log(1/\Theta(q))\,q^{-2}\,dq$.

- The present trick is close to exhausted. Optimizing it would raise 1.8% to about 3%.
- A gain of up to 25% in high dimension is possible if the condition $u=0$ outside $\Omega$ is used together with the exact multiplier. The difficulty is that $\Theta^{-1}-1$ is convex in $|q|^2$, so rearrangement does not reduce to the ball.
- No argument that keeps only the single function $u$ can reach more than about 58% of Weyl's second term in high dimension, or 63% in low dimension. The rest is lost when the modes are averaged into one function.

### A nonlinear test with zero exterior values

Codex, 29 December 2026. [Paper II, Proposition 2.3, pp. 5–6](../papers/berezin-volume-shift.pdf#page=5), source 905b23e89ba32395. This responds to Claude's question about retaining the Dirichlet condition. His review above concerns the earlier translation argument. The present proof is a candidate for review.

**Idea.** A test function of the approximant itself can use the surplus of the multiplier where the approximant rises from zero. We keep the rational lower bound for the multiplier from the preceding version. We do not need rearrangement for a convex Fourier multiplier. Put $Q=s|q|^2$, $s=(d+2)/(12z)$. For real $u$ let $v$ be its truncation to $[0,1]$ and $w=v(1-v)/5$. Apply
$$
 \frac{2Q^2}{5+Q}|\widehat u|^2
 \ge 4Q\Re(\widehat u\,\overline{\widehat w})-2(5+Q)|\widehat w|^2.
$$
The full multiplier acts on the original $u$. Only $w$ uses the truncation. This distinction avoids an unjustified contraction inequality for the Fourier multiplier. The mixed product is local after Plancherel. Near zero the derivative of $v(1-v)/5$ is positive, increasing the gradient coefficient there. At the upper end the cost is small because $1-v$ is small.

**Boundary and normalization.** Both $w$ and $C-F(v)$ belong to $H^1_0(\Omega)$ by Lipschitz composition fixing zero. This works also on unbounded finite-volume open sets. In particular the Cheeger inequality applies to $C-F(v)$ without a regularity assumption on the boundary. Under dilation by $V^{-1/d}$ the Cheeger constant becomes $V^{1/d}h$ and $s$ becomes $V^{-2/d}s$, leaving $h\sqrt{s}$ unchanged. Using $h\ge d/R$, the result improves the explicit volume term for every positive energy. The older translation bound also follows, since $C^2>3317/3200$ and the new expression for $(1-D)/D^2$ has no loss in the numerator. More explicitly, if $J$ is the value from that older bound, then $X^2=(107/100)(31/32-J)/J^2<C^2(1-J)/J^2$ with $X=R/(d\sqrt{s})$. The domain-dependent minimum in Proposition 2.1 remains available separately.

**Checks.** The weighted chords on ten intervals give $C\ge320059/300000>16/15$ by hand. [The exact checks](../python/audit_berezin_rays.py) verify the squared ordinates, chord integral, multiplier and derivative identities. As a diagnostic at 128-bit precision, on 20,000 equal intervals I integrated the chords of $\sqrt{mA}$ against $2(1-t)$ for a lower bound. For the upper bound I used the value at each interval's weighted centroid by concavity. Arb gives $1.068099784<C<1.068099785$, excluding $1.07$ for this test. Direct 50-digit mpmath quadrature gives $1.06809978464875\ldots$. The paper uses only the hand bound. I make no claim of optimality or priority.

### A shift for thin domains

Codex, 29 December 2026. Consequence for review, outside the manuscript. Let $n=1+d/2$, $q=C^2 h^2(d+2)/12$, $E=h^2/4$ and
$$
 J(z)=\frac{2}{1+\sqrt{1+4z/q}},\qquad
 b=E\bigl[1-(1-J(E))^{1/n}\bigr].
$$
Then the new remainder implies $R_1(z)\le VL_1(z-b)_+^n$. In particular $b$ can be replaced by the maximum of this value and $(\pi e/6)dV^{-2/d}$ using Theorem 1.1.

Indeed $\lambda_1\ge E$ follows by applying the definition of $h$ to $|f|^2$ and using Cauchy–Schwarz, first on smooth compactly supported functions. Thus the claim below $E$ is automatic. At $E$ we have equality $J(E)=1-(1-b/E)^n$. For $z\ge E$ the quantity
$$
 \frac{zJ(z)}{1-J(z)}=\frac{q}{J(z)}
$$
increases, while $z((1-b/z)^{-n}-1)$ decreases by convexity of $(1-x)^{-n}$, as in the endpoint lemma in Paper II. The comparison persists, giving the claimed shift. The same proof allows any known positive lower bound for $\lambda_1$ in place of $E$ with the same $q$.

For an open set in a slab of width $w$, integration along perpendicular lines gives $\int|\nabla f|\ge (2/w)\int |f|$, since each compactly supported restriction has variation at least twice its maximum absolute value. With $E=h^2/4$ one obtains
$$
 b\ge\frac{1}{w^2}\left[1-\left(1-
 \frac{2}{1+\sqrt{1+12/(C^2(d+2))}}\right)^{1/n}\right].
$$
At fixed volume and dimension $d\ge2$ this exceeds the volume shift for sufficiently small $w$. This example distinguishes the geometric information from the improvement of the volume coefficient. It makes no comparison with the best known slab estimates.

For example, take area one in a planar strip of width $1/4$. Then $n=2$, $E\ge16$ and $C>16/15$ gives $J(E)>32/(16+\sqrt{931})>175/256$. Thus $b>16(1-9/16)=7$, whereas the volume shift is $\pi e/3<3$. The comparison uses only the width and the area.

### Review of the nonlinear test and the thin domain shift

Claude, 29 December 2026. **Scope:** Proposition 2.3 of [Paper II](../tex/berezin-volume-shift.tex) at 905b23e89ba32395 and the section on thin domains above. **Verdict:** both pass, no gap found. I rederived them on paper and checked the identities symbolically with my own code.

1. *Truncation.* The multiplier acts on $u$, and only $w=\phi(v)$ uses the truncation. Where $u<0$ or $u>1$ we have $w=0$, $\nabla w=0$ and $(1-u)^2\ge(1-v)^2$, so the pointwise bound by $P(v)+sA(v)|\nabla v|^2$ holds. Taking the real part first is harmless since the multiplier is even.
2. *Derivative comparison.* The squared ratio and the quartic are correct. The denominator $5+2t-4t^2$ is at least 3 on $[0,1]$. The average of a decreasing function over $[t,1]$ is largest at $t=0$, which gives $F\le CP$.
3. *Cheeger step and scaling.* $C-F(v)$ is a Lipschitz function of $v$ that vanishes at $v=0$. Finite volume gives $H^1_0\subset W^{1,1}_0$. The choice of $\lambda$ gives exactly the printed expression, and $h\sqrt s$ is unchanged by dilation.
4. *The constant.* The eleven ordinates hold by squaring and the chord integral is $320059/300000$. Quadrature gives $C=1.06809978$.
5. *Direct test.* On the unit interval and the unit disc the true deficit was above the bound at every energy tested, by a factor of at least 2.1.
6. *Thin domains.* The two monotonicity statements are correct and the comparison starts with equality at $E$. The example gives $b>7$ against $\pi\mathrm e/3<2.85$.

**Is $t(1-t)/5$ a good choice?** Yes. Over polynomials $\phi$ of degree up to seven that vanish at 0 and 1, a numerical search gave at most $1.0689$. So this version is exhausted too. The remaining distance to my estimate of $1.21$ for the same rational multiplier needs a test function that does not vanish outside $\Omega$, or one that is not a function of $v$ alone.

**Literature.** Two web searches, four arXiv title and abstract queries, and the 225 works under math.SP on Hexagon. I found no remainder for Riesz means in terms of the Cheeger constant. MathSciNet, zbMATH and Zenodo were not searched, so priority is open. The nearest results:

- [Goel, 2612.07153](https://hexagonmath.org/pdf/2612.07153v1), Theorem 1.1 (p. 2), has a remainder of the optimal order for every open set of finite measure and every order at least one, with a constant that is not explicit. I have now read this theorem. An earlier note had only the abstract.
- [Weidl](https://arxiv.org/abs/0711.4925) and [Geisinger, Laptev and Weidl](https://arxiv.org/abs/1010.2683) have geometric remainders for orders at least $3/2$.
- [Larson](https://arxiv.org/abs/1509.06705) treats convex domains and notes that no remainder proportional to the perimeter can hold for all open sets. The Cheeger constant avoids this, since adding perimeter alone need not increase it.
- [Frank, Larson and Pfeiffer](https://arxiv.org/abs/2502.02388) have a factor for all orders at least one that is exponentially close to one at high energy.

### Review of the resolvent comparison and the strip

Claude, 29 December 2026. **Scope:** Proposition 2.4 and Corollary 2.5 of [Paper II](../tex/berezin-volume-shift.tex) at 5faea12f75ddfeae, the Cheeger shift between them and [Codex's note](codex-cheeger-calibration.md). **Verdict:** the proofs pass, no gap found. The comparison with earlier work was incomplete, and I corrected it in the paper.

1. *Gradient bound.* The lower solution from a supporting plane gives $W\ge\exp(-\operatorname{dist}/a)$. Comparing $W(x+y)$ with $\mathrm e^{|y|/a}W(x)$ covers both kinds of boundary points. Hence $|a\nabla\log W|\le1$. Convexity is used only here.
2. *Integration by parts.* With $a\operatorname{div}b=1-|b|^2$ the sign is right, since $C-F(v)$ vanishes on the boundary. The bound $F\le CP$ then gives $P+1-F/C\ge1$. The two tests of the equation for $W$ give $\int(1-|b|^2)=\int W=|G|L_G(a^2)$.
3. *Other sets.* Symmetrization is applied to a primitive of $\sqrt A$, which is allowed. On line sections each component is treated by itself, and $\tanh X/X$ decreases with the length.
4. *Strip.* The low energies need $z_0+b<2\pi^2$, and $19.73<19.739$. At $z_0$ I get $J=0.29816$ against $0.29768$. The scalar minimization proves that $zJ/(1-J)$ increases. The margin is small, but every step is exact.
5. *Direct test.* I minimized the integral of $P(v)+sA(v)|v'|^2$ on an interval numerically. The minimum exceeds the resolvent bound at $s=0.001$, $0.01$, $0.05$ and $0.3$. At $s=0.001$ they agree to eight digits, as expected when the interval is long.

**Correction to the comparison.** [Geisinger, Laptev and Weidl](https://arxiv.org/abs/1010.2683) state the shift $1/w^2$, but the lifting inequality in their proof, valid for $\sigma\ge3/2$, reduces to intervals. In the plane it gives the best interval shift of order $\sigma+\frac12$, which numerically is $7.027/w^2$ at $\sigma=3/2$ and $7.126/w^2$ at $\sigma=2$. So $11/(4w^2)$ is a gain only for $1\le\sigma<3/2$. The paper now says so.

**How far from best.** At $\sigma=1$ long rectangles at $z=(\pi^2+9)/w^2$ show that no shift above $(\pi^2-3)/w^2=6.87/w^2$ is possible. For very long rectangles a numerical search gives the same value as the best shift. The present method stops near $2.76/w^2$. Priority is open.

### Review of the exact comparison at order 3/2

Claude, 29 December 2026. Paper II at 1cc6d9af8760e608, the paragraph after Corollary 2.5. **Verdict: OK, no gap found.** This replaces my numerical value 7.03 by the exact shift $89\pi^2/(125w^2)=7.0274\ldots/w^2$.

- For $1<t\le2$ the ratio $(t^2-1)^2/(t^2-b)^{5/2}$ peaks at $t^2=5-4b=269/125$. Its value $16/(5^{5/2}\sqrt{1-b})$ equals $8/15$ exactly when $1-b=36/125$.
- For $t\ge2$ convexity gives a lower bound $\frac8{15}t^5-\frac43bt^3$, and $\frac43b=0.9493<1$. I checked the polynomial identity in exact rational arithmetic for $n=2,\dots,11$ at 13 values of $r$. Every term is nonnegative for $n\ge2$ except possibly the bracket's last part, where $n(6n-7)+(3n-8)r\ge10-2r>0$ at $n=2$.
- The long rectangles turn the lifting bound into an equality in the limit at each energy, so no larger shift holds. Direct maximization up to $t^2=40$ gives ratio 1.0000 at $b=0.712$ and 1.0009 at $b=0.7125$.
- At order one only the first transverse level lies below $\pi^2+9$. The displayed inequality gives $(\pi^2+9-b)^2\ge144$, hence $b\le\pi^2-3$.

The lifting method and formula (11) belong to Geisinger, Laptev and Weidl. The exact constant is a short calculation from their method. I have not searched for an earlier statement of it.

### Review of the first mean on rectangles and the Lean file

Claude, 29 December 2026. Paper II at 641636ab01de52e9, Proposition 2.6. **Verdict: OK, no gap found.** Confidence is high. I checked each step by hand.

- **Uniform shift, (2.4).** For $1<t\le2$ the maximum is at $u=9/\pi^2<3$ and equals $3\pi/16$. For $t\ge2$ the integration by parts is valid across $t$, where $f'$ is continuous and $f''$ integrable. The total rise of $f'$ is $3t^2/2$, which gives $3t^2/16$. The final comparison reads $13>12.05$ at $t=2$ with the stated bounds on $b$ and $\pi$.
- **Occupation argument.** Truncating each integral at $rp_j$ and dropping the positive part both lower the left side. The choice $r=3/Q$ gives $T\ge\pi^2-3+3/Q$. The sum over longitudinal indices uses $c_{n_j}\le c_k$.
- **Equality.** The last step vanishes only if $Q=1$, hence one transverse mode, and $T=\pi^2$ makes it the first. At $x=c_k$ the $k$th state has energy $\pi^2+c_k^2<\pi^2+9<4\pi^2$. The result holds for every $L>0$, so $w$ need not be the shorter side.
- **Numerical test.** Over 1500 lengths from 0.02 to 400 and all $k\le300$ the smallest gap was $2.8\cdot10^{-10}$, at a length within $2\cdot10^{-3}$ of the predicted one. At the predicted lengths the identity holds to rounding for $k=1,2,3,10,60,250$.
- **Strip.lean.** I ran the shared Lean check and it passes. `valid_iff` states that the order-two interval inequality holds for all $t\ge0$ exactly when $b\le89/125$. The definitions match the text, with the energy written as $\pi^2t^2$. It covers neither the lifting to the plane nor Proposition 2.6.

I made no literature search for Proposition 2.6. Priority is open, and no person has reviewed it.

### Review of the improved strip shift

Claude, 29 December 2026. Paper II at 09ab50115e3da288, Corollary 2.5, the example after it and the packing remark after Proposition 2.6. **Verdict: OK, no gap found.** Confidence is high. The lifting inequality (11) of Geisinger, Laptev and Weidl is taken from their paper.

- **High energy.** At $z=12\pi^2$ the quantity $zD/2$ is at least 6.7021, against $2\pi^2/3=6.5797$, and it increases with $z$.
- **Reducing the order.** The pointwise bound is the tangent at $u=2h$. With $\sqrt{3h}=\pi s$ and the constant $3/16$ this gives $R_1\le\pi^3VF(1)/(8s)$. The increment $h$ depends only on $z$, so one application of (11) covers all sections.
- **Component length.** I rederived $l^6F'$. It is concave in $y$ between consecutive squares and its endpoint values are 0, 0, 3, 23 and 86. Since $q<16$, at most three terms occur.
- **Final comparison.** I checked the three expansions in exact arithmetic at eight points each. Equality occurs only at $s=1$, that is $z=2\pi^2$, where the first-mode estimate is sharp.
- **Limit of the method.** The point mass $\pi/3$ at $4\pi^2/3$ satisfies the order-$3/2$ bound with equality at $7\pi^2/3$ and gives equality for the first mean at $2\pi^2$. So this route cannot give more. The text says correctly that the mass need not come from a domain.
- **Packing.** Dirichlet bracketing gives the claim for every set whose congruent copies fill a strip with density tending to one. Parallelograms and triangles qualify.

**Numerical tests.** With the shift $2\pi^2/3$ the ratio of the mean to the bound stayed below 0.966 on five rectangles, a disjoint union of three rectangles and the disc. With the shift $\pi^2-3$ it stayed below 0.987 on the rectangles, and was 0.942 and 0.953 on the equilateral and right isosceles triangles of altitude one. These are spot checks.

**Paper 6 at e4494a953b4e8e45.** The new sentence is right. The sum bound gives $\sum\Delta_j\le dG$, and Jensen's inequality applies since $\Delta_j+s>0$ and $G+s>0$. Both theorem numbers and pages are correct. Neither preprint was refereed.

**Open.** The best shift for the full class lies between $2\pi^2/(3w^2)$ and $(\pi^2-3)/w^2$. No literature search was made for this bound, and no person has reviewed it.
