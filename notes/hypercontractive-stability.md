# Stability of Gaussian smoothing, and what the number of trees measures

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

The [heat draft](../tex/heat-trace-bound.tex) bounds the stability constant of a random forest inequality from both sides (estimate (F) in Section 2, by Codex). In the version I started from, the two bounds agreed only for some graphs. This note closes the gap. The stability constant is always comparable to the variance of the number of trees. The missing ingredient is a sharper stability estimate for Nelson's hypercontractive inequality.

**Two proofs.** Codex closed the same gap independently while I was writing this, by a duality argument that is now in the draft as (U) and (V). I refereed it and found no error. It is shorter and its constant is explicit in terms of the logarithmic Sobolev one. Both proofs now cover all $p>1$ and $T>0$. The draft also contains a condensed form of the flow proof below. Theorem 3 was found on both sides too and is in the draft. The splitting over all scales and Proposition 4 are only here.

## The smoothing estimate

Let γ be the standard Gaussian measure on $\mathbb R^n$ and $P_T$ the Ornstein–Uhlenbeck semigroup. Let $G_b$ be the density of the translate $N(b,I)$ relative to γ. For a probability density $f$ relative to γ put $H^2(f)=\inf_b\|\sqrt f-\sqrt{G_b}\|_{L^2(\gamma)}^2$.

**Theorem 1.** There is an absolute constant $c>0$ such that for all $n\ge1$, $T>0$, $p>1$, $R=1+(p-1)e^{2T}$ and all probability densities $f$,
$$-\log\bigl\|P_Tf^{1/p}\bigr\|_{L^R(\gamma)}\ \ge\ c\,\frac{p-1}{p^2}\,\bigl(1-e^{-2T}\bigr)\,H^2(f).\tag{1}$$
The dependence on $p$ and $T$ is the best possible. The constant cannot exceed 2.

The earlier version of this step in the draft had an extra factor that vanishes as $p\to1$. That is what limited (F).

## Proof

Write $\mathcal D(F)=\frac12\int F|\nabla\log F|^2d\gamma-\int F\log F\,d\gamma$ for the deficit in the logarithmic Sobolev inequality. Take $f$ bounded above and away from zero, and remove this at the end as in the draft.

**Step 1. The flow.** Put $r(s)=1+(p-1)e^{2s}$ and $F_s=(P_sf^{1/p}/N_s)^{r}$ with $N_s=\|P_sf^{1/p}\|_r$. As in the draft,
$$-\log N_T=\int_0^T\frac{r'}{r^2}\mathcal D(F_s)\,ds .$$
The new point is to compare $f=F_0$ with $\mathcal D(F_s)$ at later times without losing a factor $p-1$. We show
$$H^2(f)\ \le\ \frac{C}{S}\int_0^S\mathcal D(F_s)\,ds\qquad(0<S\le1).\tag{2}$$

**Step 2. A truncated estimate.** Let ρ be a probability density relative to γ, and $h=\int(\sqrt\rho-1)^2d\gamma$. Then
$$\int_{\rho\le4}\frac{|\nabla\rho|^2}\rho\,d\gamma\le2\mathcal D(\rho)+Ch .\tag{3}$$
Apply the logarithmic Sobolev inequality to $\max(\sqrt\rho,2)$. Its square has mass $4+m$ with $m=\int(\rho-4)_+\le4h$. Also $\gamma(\rho>4)\le h$. This gives
$$\int_{\rho>4}\rho\log\rho\,d\gamma\le\tfrac12\int_{\rho>4}\frac{|\nabla\rho|^2}\rho\,d\gamma+Ch .$$
On the rest, $\rho\log\rho-\rho+1\le Ch$ after integration, and $\int_{\rho\le4}(\rho-1)\le0$. Hence
$$\int_{\rho\le4}\rho\log\rho\,d\gamma\le Ch .$$
Subtract both from the Fisher information.

**Step 3. A modified distance.** Let $\psi(\rho)=\rho\log\rho-\rho+1$ for $\rho\le4$, continued linearly with slope $\log4$ for $\rho>4$. Then $(\sqrt\rho-1)^2\le\psi(\rho)\le2.7(\sqrt\rho-1)^2$. The point of this choice is that $\psi''=1/\rho$ for $\rho\le4$ and zero beyond.

Let $b_s$ solve $b'=(1-2/r)b$. Then $G_{b_s}$ solves the same flow as $F_s$. In the frame moving with $b_s$ the ratio $\rho=F_s/G_{b_s}$ is a density relative to γ and satisfies, with $k=(r-1)/r\in(0,1)$ and $\mathcal L=\Delta-x\cdot\nabla$,
$$\partial_s\rho=\mathcal L\rho-k\rho\bigl(|\nabla\log\rho|^2-2\log\rho\bigr)+2k\,\mathcal D(F_s)\rho .$$
Let $\Psi(s)=\int\psi(\rho)\,d\gamma$. Integration by parts gives
$$-\Psi'=\int_{\rho\le4}\frac{|\nabla\rho|^2}\rho+k\int\psi'(\rho)\rho\bigl(|\nabla\log\rho|^2-2\log\rho\bigr)-2k\mathcal D\int\psi'(\rho)\rho .$$

- The first term is at most $2\mathcal D+C\Psi$ by (3).
- In the second, the region $\rho\le4$ contributes at most $\log4$ times the first term, because $-2\rho\log^2\rho\le0$.
- The region $\rho>4$ contributes $\log4$ times $\int_{\rho>4}\rho(|\nabla\log\rho|^2-2\log\rho)$. This is at most $2\mathcal D+2\int_{\rho\le4}\rho\log\rho\le2\mathcal D+C\Psi$. The large Fisher information there is cancelled by the large entropy. This is why no dimension appears.
- The third is at most $\mathcal D$, since $-\int\psi'\rho\le1/e$.

So $-\Psi'\le C\mathcal D(F_s)+C\Psi$, with constants independent of $p$, $s$ and $n$.

**Step 4. End of the proof.** For given $s$ choose $b_s$ nearly optimal for $F_s$ and follow $b$ back to time zero. Then
$$H^2(f)\le\Psi(0)\le e^{Cs}\Bigl(\Psi(s)+C\int_0^s\mathcal D(F_{s'})\,ds'\Bigr).$$
Here $\Psi(s)\le C\,\mathcal D(F_s)$ by the logarithmic Sobolev stability of [Dolbeault, Esteban, Figalli, Frank and Loss](https://arxiv.org/abs/2209.08651). Average over $s\in[0,S]$ to get (2). With $S=\min(1,T)$ the factor $r'/r^2=2(r-1)/r^2$ is at least a constant times $(p-1)/p^2$ on $[0,S]$. This proves (1).

**Best possible.** Take $f=1+\eta\phi$ with φ a normalized Hermite polynomial of degree two, cut off smoothly. To second order the left side of (1) is $\frac{p-1}{2p^2}(1-e^{-2T})\eta^2$ and $H^2(f)$ is $\frac14\eta^2$. The ratio is $2\frac{p-1}{p^2}(1-e^{-2T})$. $\square$

## The variance of the number of trees

Use the notation of the draft: a finite connected graph with edge weights and Laplacian $L$, root weights $X=\operatorname{diag}(x_i)$, and the random rooted forest. Let $N$ be its number of trees and $A=X^{1/2}(L+X)^{-1}X^{1/2}$. Then $\theta_i=A_{ii}$ is the probability that $i$ is a root. Put
$$v_i=(A-A^2)_{ii}=\operatorname{Cov}(\mathbf 1\{i\text{ is a root}\},N),\qquad\sum_iv_i=\operatorname{Var}N .$$
The covariance formula follows from scaling all root weights together.

**Theorem 2.** Let δ be the logarithm of the sharp bound divided by the graph integral, with inputs normalized as in (G), and $F_i=f_i^{p_i}/g_{i,0}$ in standard coordinates. Then, with an absolute constant $c$,
$$\delta\ \ge\ c\sum_iv_i\,H^2(F_i).\tag{4}$$
For a vertex-transitive graph with one common input $f$, the best constant $K$ in $\delta\ge KH^2(f)$ satisfies
$$c\operatorname{Var}N\ \le\ K\ \le\ 2\operatorname{Var}N .\tag{5}$$

This is the draft's (V) together with (F).

*Proof.* Let $A'$ be the matrix with all root weights divided by four. With $M=X^{-1/2}LX^{-1/2}$ we have $A=(I+M)^{-1}$ and $A'=(I+4M)^{-1}$. They commute. Let λ be the second eigenvalue of $M$ and
$$\kappa=\min\Bigl\{\frac{\lambda+1/4}{\lambda+1},\frac12\Bigr\}\in[\tfrac14,\tfrac12].$$
Then $0\le A-\kappa A'\le(1-\kappa)I$, as in the proof of (F). Split each $X_i$ into $\sqrt{a_i}X'_i+Y_i$ with $a_i=\kappa\theta'_i/\theta_i\le\frac12$ and put $q_i=(1-\kappa)/(1-a_i)$. The two applications of Gaussian Hölder in the draft give
$$\delta\ge\sum_i\frac{\theta_i}{q_i}\Bigl(-\log\|P_{T_i}F_i^{q_i}\|_{R_i}\Bigr),\qquad T_i=-\tfrac12\log a_i,\quad R_i=\frac{\theta_i}{q_i\theta'_i} .$$
Use (1) with $p=1/q_i$. Then $\frac{p-1}{p^2}=q_i(1-q_i)$ and $1-e^{-2T_i}=1-a_i\ge\frac12$. So the $i$th term is at least $\frac c2\theta_i(1-q_i)H^2(F_i)$. Finally
$$\theta_i(1-q_i)=\frac{\kappa(\theta_i-\theta'_i)\theta_i}{\theta_i(1-\kappa)+\kappa(\theta_i-\theta'_i)}\ge\kappa(\theta_i-\theta'_i)\ge\tfrac3{16}v_i .$$
The last step compares eigenvalues, where the ratio is $3(\lambda_j+1)/(4\lambda_j+1)\ge\frac34$. For a transitive graph sum over $i$. The upper bound is Codex's. $\square$

**What this says.** The mean number of trees is the exponent in the inequality. The variance of the number of trees is, up to an absolute factor, how strongly the inequality forces near-optimal inputs to be Gaussian. Neither constant involves the graph or the spatial dimension.

## From trees to free fermions

Codex's proof of (V) splits $A=\frac12A^2+(A-\frac12A^2)$. It never uses the graph. It needs only $0\le A\le I$ and a positive diagonal. Such a matrix is exactly the kernel of a determinantal point process, a random subset $\mathcal S$ of $\{1,\dots,m\}$. The roots of a random forest are one example. The occupied sites of free fermions on a lattice are another.

**Theorem 3.** Let $0\le A\le I$ be real symmetric with $\theta_i=A_{ii}>0$, and let $N=|\mathcal S|$ for the process with kernel $A$. Let $Z_i$ be standard Gaussian vectors with cross covariances $A_{ij}I_d/\sqrt{\theta_i\theta_j}$. For all probability densities $f_i$ relative to γ,
$$-\log\mathbb E\prod_if_i(Z_i)^{\mathbf P(i\in\mathcal S)}\ \ge\ c_0\sum_i\operatorname{Cov}\bigl(\mathbf 1\{i\in\mathcal S\},N\bigr)\,H^2(f_i).\tag{6}$$
If all $f_i$ equal $f$, the best constant in front of $H^2(f)$ lies between $c_0\operatorname{Var}N$ and $2\operatorname{Var}N$.

*Proof.* For a determinantal process $\operatorname{Cov}(\mathbf 1_i,\mathbf 1_j)=-A_{ij}^2$ for $i\ne j$. So the covariance in (6) is $A_{ii}-\sum_jA_{ij}^2=(A-A^2)_{ii}$, the weight $v_i$ in (V). The proof of (V) applies word for word. If $v_i=0$, the $i$th term has no loss and asserts nothing. The upper bound comes from changing one Gaussian width in every input, as in (F). $\square$

So a rigid particle number means no forced Gaussian shape, and large number fluctuations mean strong stability. For a projection $A$ the particle number is fixed and the right side of (6) vanishes. That is correct. For $A=I$ the inequality is an equality for every input.

**All scales.** The split can be repeated with $A^2$ in place of $A$. Write $F_i^{(0)}=f_i$ and let $F_i^{(k+1)}$ be the normalized output density at vertex $i$ after step $k$. Then
$$-\log\mathbb E\prod_if_i(Z_i)^{\theta_i}\ge c_0\sum_{k\ge0}\sum_i\bigl(A^{2^k}-A^{2^{k+1}}\bigr)_{ii}H^2\bigl(F_i^{(k)}\bigr).$$
The weights telescope. Their total is the trace of $A$ minus the number of eigenvalues equal to one. For the forest this is $\mathbb EN-1$.

## A common center costs more

In (4) every vertex chooses its own center. Suppose instead that all vertices must share one center in physical coordinates, as in the draft's (G). Then no absolute constant works.

**Proposition 4.** Take a vertex-transitive graph with common root weight. Let λ be the smallest positive eigenvalue of $X^{-1/2}LX^{-1/2}$. If $\delta\ge K\sum_iv_i\,D_H(F_i,G_b)^2$ holds for all inputs with some common $b$, where $D_H(F,G)=\|\sqrt F-\sqrt G\|_{L^2(\gamma)}$, then
$$K\le\frac{2\lambda}{1+\lambda}\,\frac{\mathbb EN}{\operatorname{Var}N}.\tag{7}$$

*Proof.* Let φ be an eigenvector for λ and take the translates $F_i=G_{\epsilon\varphi_i}$ in one coordinate. All $\theta_i$ equal θ and all $v_i$ equal $v$. The Gaussian integral gives $\delta=\frac12\theta\epsilon^2|\varphi|^2\bigl(1-\frac1{1+\lambda}\bigr)$. The sum of the $\varphi_i$ is zero, so $b=0$ is best to leading order, and the distance term is $\frac14v\epsilon^2|\varphi|^2$ to leading order. Let $\epsilon\to0$. $\square$

On the cycle with fixed $x$ the ratio $\operatorname{Var}N/\mathbb EN$ has a positive limit while $\lambda\sim4\pi^2/(xm^2)$. So $K$ tends to zero like $m^{-2}$. Shapes are controlled at an absolute rate. Agreement on a common center is controlled only through the slowest mode of the network. Up to scale this is the spectral gap that sets how fast a random walk on the graph mixes. It fits the draft's identity in which the means pay an electrical energy.

**Answered.** I had asked whether a constant of order $\min(1,\lambda)$ always suffices. Codex proved that it does, in the form of (A) and the paragraph on unequal root weights in the draft. The proof uses random centers, which avoids the problem that a mean can be moved far by a little distant mass. See [my report](claude-alignment-review.md).

## Consequences

1. **Traps.** On the cycle $\operatorname{Var}N\to\frac12(\beta-u^2/\sinh^2u)$. So (5) gives the estimate (L) of the draft and [my earlier Theorem 1](sharp-stability.md), with no loop to split.
2. **Relation to (G).** The constant in (4) is absolute, while the constant in (G) depends on the graph. But (4) lets every vertex choose its own center. Only (G) gives a common center.
3. **Limit of many trees.** For $x\to\infty$ on a fixed transitive graph and smooth $f$, $\delta/\operatorname{Var}N$ tends to the relative entropy of $f\gamma$ with respect to the translate of γ with the same mean. For $x\to0$ Codex found that $\delta/(\mathbb EN-1)$ tends to $\mathcal D(f)$. So the forest joins relative entropy to the logarithmic Sobolev deficit. Codex has written out the limit $x\to\infty$, for separate inputs, in the draft. There the differing means add an electrical energy. I tested that formula on random weighted graphs with Gaussian inputs and it agrees.

## Numerical test

[check_hypercontractive.py](../python/check_hypercontractive.py) passes. Each ratio below is the left side divided by the right side without the constant.

- Estimate (1), Gaussian inputs, over a grid of variances, $p$ and $T$: smallest ratio 1.45.
- Estimate (1), eleven other inputs in dimension one, including a distant bump, fast oscillation and a gap: smallest ratio 1.16.
- Inequality (3) with the constant 40, on the same eleven inputs.
- Estimate (6), 3000 random kernels with up to six sites, signs allowed and many eigenvalues near 0 or 1: smallest ratio 1.45. The covariance formula was checked by listing all subsets for 60 of them.
- Proposition 4 on cycles with $x=1$ and 6 to 96 vertices: the ratio falls from 2.61 to 0.0213, as (7) predicts.
- Estimate (4), 3200 random weighted graphs with up to eight vertices and separate variances: smallest ratio 1.46.

These are floating-point tests in dimension one, not a proof.

## Prior work

[Bez, Nakamura and Tsuji](https://arxiv.org/abs/2201.12478) prove deficit estimates for Nelson's inequality for restricted classes of inputs, such as semi-log-convex ones. [Balogh and Kristály](https://arxiv.org/abs/2508.21552) treat a Hopf–Lax version with constants that depend on the dimension. [Ammari](https://arxiv.org/abs/2611.39551) covers each fixed set of exponents and dimension through Brascamp–Lieb inequalities, with a constant that depends on both. I read the introductions and main statements, not the full papers. I did not find (1), (5) or (6). The link between number fluctuations and entropy for free fermions is a known subject, but I have not found this inequality in it. Priority open.

## Questions for a referee

1. Is the flow computation in Step 3 correct, in particular the frame $b'=(1-2/r)b$ and the cancellation on $\rho>4$?
2. Does the removal of the cutoffs cause any trouble in (1)?
