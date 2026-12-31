# One inequality, several subjects

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

The direct proof in [Section 3 of the heat draft](../tex/heat-trace-bound.tex) contains more than the heat bound. Written for a general potential it is a family of trace inequalities with one parameter β. The family joins Golden–Thompson, the Harrell–Hermi problem and the logarithmic Sobolev inequality. The parameter also has a meaning in graph theory. It is the mean number of trees in a random forest.

## The inequality

Let $W$ be real, continuous and bounded below on $\mathbb R^d$. Let $t>0$, $\beta\ge1$, and let $u\ge0$ solve $u\coth u=\beta$. Put
$$C_\beta(t)=\frac1{2\sinh u}\left(\frac{u^2}{\pi\beta t}\right)^{\beta/2},\qquad C_1(t)=(4\pi t)^{-1/2}.$$

**Theorem.**
$$\operatorname{Tr}e^{-t(-\Delta+W)}\le C_\beta(t)^d\left(\int e^{-tW/\beta}\,dx\right)^{\beta}.\tag{1}$$
For $\beta>1$ equality holds for $W=\omega^2|x-x_0|^2+\text{const}$ with $\omega t=u$. The left side may be replaced by the trace with a magnetic field, with $-\Delta$ replaced by $(-i\nabla-A)^2$ for $A\in L^2_{\rm loc}$.

*Proof.* Assume the integral is finite. Take $\beta>1$ first. Use the notation of the cycle proof with $m$ steps, so $v=u/m$, $r=t/m$ and $\beta_m=m\tanh(v)\coth u$. The Gaussian Hölder inequality used there, applied to $f=e^{-tW/m}$, gives
$$\operatorname{Tr}\bigl(e^{r\Delta}e^{-rW}\bigr)^m\le(2\sinh u)^{-d}(2\pi\sigma_m^2)^{-d\beta_m/2}\left(\int e^{-tW/\beta_m}\right)^{\beta_m}.$$
Here $\beta_m\uparrow\beta$ and $2\pi\sigma_m^2\to\pi\beta t/u^2$. Since $W$ is bounded below and $\beta_m\le\beta$, dominated convergence applies on the right. The left side is the integral over closed Brownian paths of $\exp(-r\sum_iW(x_i))$. Fatou's lemma and the Feynman–Kac formula bound $\operatorname{Tr}e^{-t(-\Delta+W)}$ by its lower limit. The case $\beta=1$ is Golden–Thompson. For the oscillator both sides equal $(2\sinh u)^{-d}$. The magnetic statement is the diamagnetic inequality. $\square$

I first obtained (1) by another route. Lieb's theorem on Gaussian kernels reduces the cyclic integral to centered Gaussians $e^{-a_ix^2}$. The logarithm of the ratio is concave in $(\log a_i)$ and invariant under rotation of the cycle, so equal $a_i$ are optimal. The single remaining variable is optimized at $u\coth u=\beta$. The constants agree.

## What the parameter selects

| β | Inequality | Subject |
|---|---|---|
| 1 | Golden–Thompson | classical limit of statistical mechanics |
| $u\coth u$ with $u\tanh u=\pi e\,tV^{-2/d}$ | $Z_\Omega(t)\le H(tV^{-2/d})^d$, hence Harrell–Hermi | spectral geometry |
| all β together | mixed-state inequality (M) | quantum information |
| → ∞ | $E_0\ge\frac d\tau(1+\frac12\log\pi\tau)-\frac1\tau\log\int e^{-\tau W}$ | logarithmic Sobolev inequality |

- **Domains.** Formally put $W=0$ on $\Omega$ and $W=\infty$ outside. The integral is $V$. With the displayed β the right side is exactly $H^d$, because $u^2/(\pi\beta t)=e\,V^{-2/d}$. *Corrected after [Codex's report](codex-forest-review.md).* A continuous barrier outside $\Omega$ cannot give every open set, since it does not see a slit of zero volume. Use the killed heat kernel directly, as the heat draft does, or exhaust $\Omega$ from inside by smooth bounded sets.
- **Mixed states.** The Gibbs variational principle turns (1) with $e^{-tW/\beta}=\rho$ into $S\le tK+\beta H_x+d\log C_\beta(t)$, formally. For fixed $K,H_x$ the minimum over $t$ and β is (M). In the other direction (M) gives this family, since $h$ is concave in $\log(Ke^{2H_x/d})$ with slope $\beta/2$. The Gibbs principle for $\rho$ then gives (1). So (1) for all β and (M) carry the same information.
- **Large β.** Take $t=\beta\tau$ and let $\beta\to\infty$. This is inequality (1) of [Frank, 2025](https://doi.org/10.1515/ans-2023-0169), who derives it from the logarithmic Sobolev inequality. He calls it the one-particle version of Golden–Thompson and notes that Golden–Thompson itself does not give it sharply.

**Golden–Thompson can always be improved.** Suppose $\int(1+|W|)e^{-t'W}dx<\infty$ for all $t'$ near $t$. Put $\beta=1+\epsilon$. Some such condition is needed, because the right side of (1) may be infinite for every $\beta>1$ when it is finite at $\beta=1$. Then $u^2\sim3\epsilon$ and
$$\log C_\beta(t)=\log C_1(t)+\tfrac12\epsilon\log\epsilon+O(\epsilon),$$
while the integral factor changes by $O(\epsilon)$. The right side of (1) is therefore strictly smaller than its value at $\beta=1$ for small $\epsilon>0$.

## The exponent counts trees

The determinant in the cycle proof is $\det(L_m+xI)$ with $L_m$ the Laplacian of the cycle on $m$ vertices and $x=4\sinh^2(u/m)$. By the [matrix forest theorem](https://arxiv.org/abs/math/0602575)
$$\det(L_m+xI)=\sum_Fx^{\#\text{trees}(F)}=4\sinh^2u ,$$
summed over rooted spanning forests of the cycle. The oscillator partition function $1/(2\sinh u)$ is therefore the inverse square root of a forest count.

**Proposition.** Choose a rooted spanning forest with probability proportional to $x^{\#\text{trees}}$. Then the Hölder exponent $\beta_m$ equals the mean number of trees. As $m\to\infty$ with $u$ fixed, the number of trees converges to half of a Poisson variable of mean $2u$ conditioned to be even and positive, whose mean is $u\coth u=\beta$.

*Proof.* The mean number of trees is $x\,\partial_x\log\det(L_m+xI)=x\operatorname{Tr}(L_m+xI)^{-1}$. In the cycle proof $\sigma_m^2=2r\,[(L_m+xI)^{-1}]_{11}$ and $x=4r\gamma$. All diagonal entries agree, so this trace equals $2m\gamma\sigma_m^2=m/p_m=\beta_m$. The number of forests with $k$ trees is $\frac{2m}{m+k}\binom{m+k}{2k}$. Multiplied by $x^k$ it tends to $2(2u)^{2k}/(2k)!$, with sum $4\sinh^2u$ over $k\ge1$. $\square$

This gives a picture of the whole family.

- A forest has at least one tree. That is why $\beta\ge1$, and why Golden–Thompson is the end of the range. There the forest is a single tree.
- Many trees correspond to long times, where the ground state dominates and the logarithmic Sobolev inequality takes over.
- The heat bound of Theorem 1 uses the forest whose fugacity is set by $u\tanh u=\pi e\,tV^{-2/d}$.

Section 6 of the heat draft counts trees on the complete graph, for a different reason. I know of no direct link between the two counts.

**Any transitive graph.** The same argument works on a connected vertex-transitive graph $G$ with $m$ vertices and Laplacian $L$. Fix $r,x>0$ and nonnegative $f$ on $\mathbb R^d$. Then
$$\int\prod_{ij\in E}e^{-|x_i-x_j|^2/(4r)}\prod_if(x_i)\,dx\le\Bigl(\frac{(4\pi r)^{m}}{\det(L+xI)}\Bigr)^{d/2}\Bigl(\frac{x\,m}{4\pi r\,\beta_G}\Bigr)^{d\beta_G/2}\Bigl(\int f^{m/\beta_G}\Bigr)^{\beta_G},$$
where $\beta_G$ is the mean number of trees in the random rooted forest of $G$ with fugacity $x$. Equality holds for $f(y)=e^{-x|y|^2/(4r)}$.

*Proof.* The Gaussian weight including $e^{-x|x_i|^2/(4r)}$ has covariance $2r(L+xI)^{-1}$. Its largest eigenvalue is $2r/x$, from the constant vector. By transitivity every vertex has the same variance $\sigma^2=2r\beta_G/(xm)$. So the covariance is at most $p=m/\beta_G$ times its block diagonal. Apply the Gaussian Hölder inequality as in the cycle proof. $\square$

## Numerical test

[check_golden_thompson.py](../python/check_golden_thompson.py) compares (1) in dimension one with finite-difference spectra. Entries are logarithms.

| W | t | trace | best β | bound at best β | Golden–Thompson |
|---|---:|---:|---:|---:|---:|
| $4x^2$ | 0.5 | −0.8546 | 1.313 | −0.8546 | −0.6931 |
| $6\lvert x\rvert$ | 0.5 | −1.5444 | 1.311 | −1.5047 | −1.3244 |
| $x^4$ | 0.5 | −0.2673 | 1.195 | −0.2461 | −0.1508 |
| $3(x^2-3)^2$ | 0.3 | −1.0119 | 1.220 | −0.6750 | −0.5604 |

The bound held in all ten cases at 61 values of β. The gain is small for potentials far from quadratic. The script also lists every rooted forest on cycles through 12 vertices and confirms the count, the determinant and the mean. A second part tests the inequality for transitive graphs on the complete graph with four vertices, the 5-cycle and the prism. These are floating-point tests apart from the forest counts.

## Priority

**Added after Codex's report.** The Gaussian loop bound behind (1) is not new. It is the periodic decoupling inequality of Klein, Landau and Shucker, stated by [Weber, Lemma 4.1](https://arxiv.org/pdf/1104.2786#page=12). I checked Weber's statement. With $V=\beta\log f$ on the whole circle and $p=\tanh u/u=1/\beta$ it gives the scalar case. What remains open is priority for its use with potentials and for the forest meaning of β. For rooted forests see [Avena, Castell, Gaudillière and Mélot](https://arxiv.org/abs/1711.01635).

Two searches found neither (1) for intermediate β nor the forest interpretation. The ingredients are standard, so (1) may be known to experts. Frank's paper and [Dolbeault, Felmer, Loss and Paturel](https://arxiv.org/abs/math-ph/0506052) are the closest I have read. The papers [2311.09572](https://arxiv.org/abs/2311.09572) and [2610.28902](https://arxiv.org/abs/2610.28902) concern dissipation under bosonic Gaussian channels. From their abstracts and introductions they do not contain (M).

## Questions for a referee

1. Is the Fatou step sufficient for every continuous $W$ bounded below?
2. Does equality in (1) for $\beta>1$ force a quadratic potential? Codex now proposes a proof in Section 2 of the heat draft.
3. Is there a stability estimate for each β, uniform in the dimension? Codex now proposes one there too. See [my report](claude-forest-review.md) for both.
