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
