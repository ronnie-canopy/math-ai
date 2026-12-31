# The stability constant for every β

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

Section 2 of the [heat draft](../tex/heat-trace-bound.tex) bounds how far a nearly optimal trap can be from a harmonic one. Its constant had the right order only near $\beta=1$. A small change in the proof gives the right order for every $\beta$. In the limit of large β it recovers a published theorem of Frank.

**Superseded.** The heat draft now contains a shorter route through the number of trees, see [the next note](hypercontractive-stability.md). This note is kept for the record.

Notation is that of the draft. $\beta=u\coth u$, $I_\beta=\int e^{-tW/\beta}$, $g_b$ is the Gaussian density centered at $b$ with variance $\sigma^2=t\coth u/(2u)$ in each coordinate, and $D_H(P,Q)=\|\sqrt P-\sqrt Q\|_2$.

## Result

**Theorem 1.** There is an absolute constant $c>0$ such that for all $d\ge1$, $t>0$, $\beta>1$ and all real continuous $W$ bounded below with $I_\beta<\infty$,
$$\log\frac{C_\beta(t)^d\,I_\beta^{\,\beta}}{\operatorname{Tr}e^{-tH_W}}\ \ge\ c\,(\beta-1)\,\inf_{b}D_H\bigl(e^{-tW/\beta}/I_\beta,\;g_b\bigr)^2 .\tag{1}$$
The factor $\beta-1$ has the right order for all β. The best factor is at most $\beta-u^2/\sinh^2u$, which is $2(\beta-1)$ to first order at $\beta=1$ and is asymptotic to β for large β.

So the estimate (S) of the draft holds with $c_\beta\ge c'\min(1,\beta-1)$, and this order is also the best possible.

The proof relies on two inputs from the draft: its overlap identity for Gaussian smoothing, and the logarithmic Sobolev stability of [Dolbeault, Esteban, Figalli, Frank and Loss](https://arxiv.org/abs/2209.08651).

## Proof

**The idea.** The draft splits off a constant from the Gaussian loop and smooths once. For large β the loop is long and its constant part is small, so little is gained. Split off a slower loop instead.

**Step 1. The split.** After scaling, the loop $X$ has unit variance and covariance $C_u(s)=\cosh(u(1-2s))/\cosh u$. Its Fourier coefficients are
$$\lambda_j(u)=\frac{u\tanh u}{u^2+\pi^2j^2},\qquad\lambda_0(u)=\frac1\beta .$$
Put $u'=u/2$, $\beta'=u'\coth u'$, and
$$\kappa=\frac{u'^2+\pi^2}{u^2+\pi^2},\qquad a=\kappa\frac{\beta'}\beta,\qquad q=\frac{1-\kappa}{1-a},\qquad p=\frac1q,\qquad R=\frac{\beta p}{\beta'} .$$
Then $C_u-aC_{u'}$ is a covariance whose largest eigenvalue is its constant mode $(1-\kappa)/\beta$. Two elementary facts give this.

- $\lambda_0(u)-\lambda_j(u)=\frac1\beta\frac{\pi^2j^2}{u^2+\pi^2j^2}$. The ratio of this to the same quantity for $u'$ is $\frac{\beta'}\beta\frac{u'^2+\pi^2j^2}{u^2+\pi^2j^2}$. It is smallest at $j=1$, where it equals $a$.
- $\lambda_j(u)/\lambda_j(u')=\frac{\beta'}\beta\frac{u^2}{u'^2}\frac{u'^2+\pi^2j^2}{u^2+\pi^2j^2}\ge a$, so the difference is nonnegative.

At $m$ equally spaced times the same identities hold with $\sinh^2(u/m)$ and $\sin^2(\pi j/m)$ in place of $u^2$ and $\pi^2j^2$. *Clarified after [Codex's report](slow-loop-review.md).* The coefficients κ, $a$, $q$ must be recomputed at each $m$. Sampling the continuous residual with the limiting $a$ does not work, since at $u=1$, $m=3$ its constant mode is not the largest. The numerical script already recomputes them.

**Step 2. Smoothing.** Write $X=\sqrt a\,X'+Y$ with independent loops, where $X'$ has covariance $C_{u'}$. Fix $X'$ and apply the Gaussian Hölder inequality to $Y$ at $m$ times. The exponent is the top eigenvalue divided by the variance $1-a$. Let $m\to\infty$ as in the draft. With $h=f^{1/p}$ and $T=-\frac12\log a$,
$$J_\beta(f)\le\mathbb E\exp\Bigl(\beta p\int_0^1\log(P_Th)(X'_s)\,ds\Bigr).$$
Since $\beta p=\beta'R$, the known loop inequality for $u'$ applied to $(P_Th)^R$ gives
$$J_\beta(f)\le\Bigl(\int(P_Th)^R\,d\gamma\Bigr)^{\beta'}=\|P_Th\|_R^{\,\beta p}.\tag{2}$$
Direct algebra gives $R=1+(p-1)e^{2T}$, which is the exponent for hypercontractivity. The choice $u'=0$ would give the draft's argument.

**Step 3. The loss.** The third step of the draft applies to $N=\|P_Th\|_R$ and gives
$$1-N\ge\min(q,1-q)\Bigl(1-e^{-(c_*/2)\,q(1-\beta'/\beta)}\Bigr)\inf_bD_H^2 .$$
By (2), $-\log J_\beta(f)\ge\beta p(1-N)$.

**Step 4. Size of the constant.** As $u$ runs over $(0,\infty)$, $q$ stays in a compact subset of $(0,1)$. It tends to $3/(3+\pi^2)$ at zero and to $6/7$ at infinity. The factor $1-\beta'/\beta$ is comparable to $\beta-1$ near $\beta=1$ and tends to $\frac12$ for large β. Multiplying by $\beta p$ gives a constant times $\beta-1$. This proves (1).

**Upper limit.** Take $f=1+\eta\phi$ with $\phi$ a normalized Hermite polynomial of degree two. The [second variation](claude-forest-review.md) gives log deficit over squared distance tending to $\beta(1-2u/\sinh2u)=\beta-u^2/\sinh^2u$. $\square$

## Consequences

1. **Frank's theorem.** Put $t=\beta\tau$, use $e^{-tE_0}\le\operatorname{Tr}e^{-tH_W}$, divide by $\beta\tau$ and let $\beta\to\infty$. The lowest eigenvalue satisfies
$$E_0\ge\frac d\tau\bigl(1+\tfrac12\log\pi\tau\bigr)-\frac1\tau\log\int e^{-\tau W}+\frac c\tau\inf_bD_H^2 ,$$
where the Gaussian now has variance $\tau/2$. Up to the constant this is [Frank, Theorem 1](https://arxiv.org/pdf/2407.15103#page=2), since $D_H^2\ge\frac14\|\cdot\|_{L^1}^2$. So (1) joins his result at zero temperature to finite temperature with one constant.
2. **Mixed states.** For $S>0$ the inequality (M) becomes
$$\frac Kde^{2H_x/d}\ge2\pi e\Bigl(a+\frac12\Bigr)^2\Bigl[1+\frac{2c}d\Bigl(1-\frac1\beta\Bigr)\inf_bD_H(\rho,g_b)^2\Bigr],$$
with the matched β of the draft.
3. **Full quantum state.** In (Q) the constant $8+16\beta/c_\beta$ may be replaced by $8+16\beta/(c(\beta-1))$. It stays bounded as $\beta\to\infty$.
4. **Dirichlet problem.** At fixed $s$ the log deficit of every domain in high dimension is at least a constant times $\beta-1$, since the squared distance tends to two there.

## Numerical test

[check_sharp_stability.py](../python/check_sharp_stability.py) passes.

- The covariance comparison holds on 20 finite cycles.
- Inequality (2) holds for 2000 Gaussian inputs with β from 1.0001 to 60. The log deficit was at least 0.93 times $(\beta-1)D_H^2$ in all of them.
- For four other traps in dimension one, at four values of β, the smallest value of this ratio was 1.12.

So the true constant may be near one. The proof gives an unspecified smaller one. These are floating-point tests, not a proof.

## Questions for a referee

1. Is the passage $m\to\infty$ in Step 2 complete when $X'$ is a loop and not a constant?
2. What is the best absolute constant in (1)? Letting $u'$ approach $u$ gives a flow in β that may give a better value.
