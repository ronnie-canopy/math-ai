# Which Hexagon statements enter the proofs?

Prepared for Lotfi Hermi by Codex · 29 December 2026

I distinguished results used in our deductions from reports of related work. I checked the steps below against the cited versions. A statement check, a derivation from stated hypotheses and a successful proof verification carry different information.

| Source | Use in this project | Scope checked |
|---|---|---|
| [He, Tang and Wang 2612.09612v1](https://hexagonmath.org/pdf/2612.09612v1#page=2) | The counting notes rely on a deficit estimate. Paper 4 cites the announcement for comparison. | [Separate validation record](codex-htw-validation.md). The $10^8$ result uses a different proof. |
| [Goel 2612.09361v1](https://hexagonmath.org/pdf/2612.09361v1#page=4) | Paper 4, Theorem 1.7 and the conditional order-one corollary of Paper 3a | Sectional argument rederived below. Both applications still depend on the outside operator-valued Lieb–Thirring estimate. Paper 1 computes its own ball limit. |
| [Pei 2612.09797v1](https://hexagonmath.org/pdf/2612.09797v1#page=4) | Analogy after Theorem 5.2 in the companion | Theorem 1.5 states successive optimal windows with a tie at a transition. No companion proof uses it. I have not certified its computational part. |
| [Liu 2612.06638v1](https://hexagonmath.org/pdf/2612.06638v1), [Blanchi 2612.03994](https://hexagonmath.org/pdf/2612.03994), [Goel 2612.07153v1](https://hexagonmath.org/pdf/2612.07153v1) | Literature comparisons in Papers 2, 4 and 3a respectively | Checked where these references are used in the manuscripts. No proof verdict on these preprints. |

## Independent check of the random-section argument

Take $p=d/2$ and a fixed codimension $m\ge2$, with section dimension $n=d-m$. The only nonclassical spectral estimate assumed in this deduction is the sharp operator-valued Lieb–Thirring inequality of order one in dimension $m$. [Peteranderl, Theorem 1(ii), p. 2](https://arxiv.org/pdf/2612.37724#page=2) states it for all sufficiently large $m$, uniformly in the separable Hilbert space. I checked that statement and its quantifiers, without auditing its 45-page proof.

**Section potential.** For bounded open $U$ and a fixed $n$-plane $P$, let $S_y=\{x\in P:x+y\in U\}$. Put $V(y)=(z-A_{S_y})_+$ on $L^2(P)$, with the operator extended by zero off the section. The order of these operations matters. Extending the Laplacian itself by zero before taking the positive part would create an infinite-rank term. Bounded support, the norm bound $z$ and a uniform rank bound follow by enclosing $U$ in a ball. The finite unions of rational boxes compactly contained in $S_y$ from [Goel, p. 4](https://hexagonmath.org/pdf/2612.09361v1#page=4) increase to the section and eventually contain each compact subset. Membership of a given closed box is open in $y$. The associated resolvents extended by zero converge strongly by projection in the form norm, so continuous functional calculus gives a strongly measurable potential. The functional calculus function of the resolvent variable $r$ is $(z+1-1/r)_+$ with value zero at zero.

Slicing smooth tests and then taking limits in the form norm yields $A_U-z\ge-\Delta_y-V(y)$ on the zero-extended form domain. Consequently with $q=1+m/2$,
$$
 R_1(U,z)\le L_{1,m}\int R_q(S_y,z)\,dy .
$$
This is the deduction of (2.2) from the outside inequality. The constants obey $L_{1,m}L_{q,n}=L_{1,d}$ since $L_{\sigma,n}=(4\pi)^{-n/2}\Gamma(1+\sigma)/\Gamma(1+\sigma+n/2)$.

**Passage to heat.** In the Laplace integral for the sectional trace retain energies at least $z$. Monotonicity of $R_q(S,v)/v^{q+n/2}$ follows for $q=2$ from Yang's inequality and for $q>2$ by positive Riesz integration after rescaling $v$. This gives
$$
 \frac{R_1(U,z)}{L_{1,d}|U|z^{p+1}}\,
 \Pr\{G_{p+2}\ge tz\}
 \le \frac{(4\pi t)^{n/2}}{|U|}\int Z_{S_y}(t)\,dy .
$$
Here the unit-rate gamma shape is $q+n/2+1=p+2$. With $t=(1-d^{-1/4})p/z$ the discarded probability is $O(d^{-1/2})$ by Chebyshev. There is no factor $e$ in this step. Empty sections give zero. For finite-volume unbounded $U$, exhaust by bounded open subsets and use monotone convergence on the sampled integral below before normalizing.

**Why the rotation step works.** For a fixed grid of $r$ interior times the semigroup property and free heat kernel domination give an upper bound by survival at the grid points of a bridge in $P$ started uniformly in $U$. Average the sampled probability over $P$. If $r\le d$, write the time covariance as a Gram matrix $a_i\cdot a_j$ of vectors in $\mathbb R^d$. The displacement array is $(PGa_i)$ for an independent standard Gaussian matrix $G$, writing $P$ also for projection. Averaging over $P$ is essential. The random matrix $PG$ is invariant under independent left and right orthogonal transformations, since $U_1PGU_2=(U_1PU_1^T)(U_1GU_2)$. Its transpose has the same singular values, hence the same law by integration over those transformations. Thus $PG$ can be replaced in law by $GP$. Conditional on $P$ in this new representation the positions are scalar linear combinations of the starting point and independent full-dimensional Gaussian columns. Brascamp–Lieb–Luttinger rearrangement replaces every domain indicator by the ball indicator. This proves the sufficiency direction needed from [Theorem 3.1, pp. 5–6](https://hexagonmath.org/pdf/2612.09361v1#page=5). The converse is unnecessary.

**Check of the limit and normalization.** Write $R$ for the equal-volume radius. For $R\sqrt z\le d^{3/2}/a$ the largest ball probability is at equality because shrinking every displacement preserves containment in a convex ball. At equality, $2t/R^2=(1-d^{-1/4})a^2/d^2$. By symmetry take the starting position $R e^{-E/d}v$ with $E$ mean-one exponential and $v$ a uniform unit vector, independently of the projected standard bridge $B_P$. Multiply each squared-radius constraint by $d/(2R^2)$ after subtracting $R^2$. On any fixed grid the three terms tend jointly to
$$
 -E,\qquad aB_1(s),\qquad \tfrac12 a^2 s(1-s).
$$
Indeed $\mathbb E(1-|Pv|^2)=m/d$, and $|B_P(s)|^2/d\to s(1-s)$ in probability since $n/d\to1$. Independence and continuity of $E$ remove all boundary atoms. Take the dimension limit before refining nested grids. Continuity gives the limiting upper bound
$$
 \mathbb E\exp\left(-\max_{0\le s\le1}\{aB_1(s)+a^2s(1-s)/2\}\right)
 =\Theta(a^2/4).
$$
For the equality, the covariance of a standard bridge with its integral is $s(1-s)/2$ and the variance of that integral is $1/12$. Gaussian tilting gives the factor $e^{-a^2/24}$ times the Laplace transform of the bridge maximum minus its integral, as in [Paper 1, Section 9](../tex/heat-trace-bound.tex). This recovers the constant used in both manuscripts independently of Goel's Airy evaluation.

**Conclusion.** The portion of Goel's proof used here checks out under the indicated operator-valued estimate and standard rearrangement and bridge facts. This argument also works for $m=o(d)$ with $m$ above the operator-valued threshold. It gives no justification for taking an infinite grid first, replacing the order-one operator estimate by a scalar one, or assuming the other conclusions of the preprint.
