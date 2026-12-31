# The second term in high dimension

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate proofs pending independent review. Priority not assessed beyond two web searches.

[The heat draft](../tex/heat-trace-bound.tex) finds the limits of $Z_\Omega(s)^{1/d}$ and $N_\Omega(dE)^{1/d}$ over all unit-volume domains, and [the Pólya draft](../tex/polya-low-eigenvalues.tex) finds the limit of $\lambda_k/d$ at $k=\kappa^d$. This note gives the next term in each. It is of relative order $d^{-2/3}$, comes from the first Airy zero, and is attained by the ball.

**Notation.** Volume is one. $\alpha=\alpha_1<\alpha_2<\cdots$ are the zeros of $\mathrm{Ai}(-x)$ and $Q(w)=\sum_j e^{-w\alpha_j}$. For $s>0$ put $y=\pi e s$ and let $u\tanh u=y$. Write $h(a)=(1+a)\log(1+a)-a\log a$ and
$$w=u\,(2d\coth u)^{1/3}.$$

## Results

**Theorem A (ball).** Fix $\delta,Y>0$. As $d\to\infty$, uniformly for $\delta/d\le y\le Y$,
$$Z_{B_d}(s)=H(s)^d\;\frac{2\sinh 2u}{\sqrt{1+2u/\sinh 2u}}\;(\pi d)^{\frac12u\coth u}\;Q(w)\,(1+o(1)).$$

By Luttinger's inequality the ball attains the supremum, so this is also the asymptotic value of $\sup_\Omega Z_\Omega(s)$. At fixed $s$,
$$\log\sup_\Omega Z_\Omega(s)=d\log H(s)-\alpha\,u(2d\coth u)^{1/3}+\tfrac12u\coth u\,\log(\pi d)+O(1).$$
This supplies the upper bound at Airy precision that Section 2 of the heat draft leaves open at fixed time. For $y\to0$ the formula reduces to Theorem 6 there, since the factors become $\sqrt{8\pi\tau}\,Q((2\tau)^{1/3})$ with $\tau=dy$ whenever $\tau=O(d^{3/5})$.

**Theorem B (counting).** Let $a>0$, $E(a)=2\pi e(a+\frac12)^2$ and $u=\frac12\log(1+1/a)$. Uniformly for $a$ in compact subsets of $(0,\infty)$,
$$\log\sup_{|\Omega|=1}N_\Omega(dE(a))=d\,h(a)-\alpha\,u(2d\coth u)^{1/3}+O(\log d),$$
and the ball has the same expansion.

**Theorem C (eigenvalues).** Let $\kappa>1$, $k=\lceil\kappa^d\rceil$, $h(a)=\log\kappa$ and $c=2a+1$. Uniformly for $\kappa$ in compact subsets of $(1,\infty)$,
$$\inf_{|\Omega|=1}\lambda_k(\Omega)=\frac{\pi e}2c^2\,d+2^{1/3}\pi e\,\alpha\,c^{4/3}\,d^{1/3}+O(\log d).$$
The same expansion holds for $\lambda_k(B_d)$, and for the infimum of the mean of the first $k$ eigenvalues. Hence for every unit-volume $\Omega$
$$\lambda_k(\Omega)\ge\lambda_k(B_d)-C_\kappa\log d .$$

So at exponentially large index the ball minimizes $\lambda_k$ up to $O(\log d)$, where $\lambda_k$ itself is of order $d$. It need not be the exact minimizer. For $k=2$ two equal balls win. Setting $c=1$ formally gives the two-term expansion of $\lambda_1(B_d)$, which is a check on the constants.

## Proof of Theorem A

Use the notation of Lemma 5 and Theorem 6 of the heat draft. Thus $b=s/R_d^2$, $\nu=\ell+(d-2)/2$, $A=\nu^2-\frac14$, $v=u/b$, $X=\sqrt b(\nu-v)$, and $Q_\nu(b)=\sum_j\exp[-b(\lambda_{\nu,j}-A)]$. The identity there is exact for every $s$:
$$Z_{B_d}(s)=\frac{2\sinh2u}{(2\sinh u)^d}\,e^{u^2/b+b/4}\;\mathbb E\bigl[e^{-X^2}Q_\nu(b)\bigr]. \tag{1}$$
Here $\ell$ is a sum of $d-1$ geometric variables with ratio $e^{-2u}$ and one Bernoulli variable. Stirling gives $2\pi eR_d^2=d+\log(\pi d)+O(d^{-1}\log^2d)$, so $b=(2y/d)(1+O(d^{-1}\log d))$ and $v=\frac d2\coth u\,(1+O(d^{-1}\log d))$. Pass to a subsequence with $u\to u_*\in[0,\infty)$. All bounds below depend only on $\delta,Y$.

**Angular fluctuation.** Each geometric variable has variance $1/(4\sinh^2u)$ and bounded standardized third moment. The mean of $\nu$ differs from $v$ by $O((1+1/u)\log d)$. Since $\sqrt b=O(\sqrt{y/d})$ and $\sqrt y\le u$, the mean of $X$ is $O(d^{-1/2}\log d)$. Its variance satisfies
$$\frac{bd}{4\sinh^2u}(1+o(1))\longrightarrow\sigma^2=\frac u{\sinh2u}\in(0,\tfrac12],$$
read as $\frac12$ at $u=0$. By the Lyapunov theorem $X$ converges to a centered normal of variance $\sigma^2$, and $\mathbb Ee^{-X^2}\to(1+2\sigma^2)^{-1/2}$.

**Radial factor.** Put $w_\nu=b(2A)^{2/3}$ and $\hat w=b(2v^2)^{2/3}$. Then $\hat w=O(d^{1/3})$, bounded below by a positive constant. We show
$$\mathbb E\bigl[e^{-X^2}Q_\nu(b)\bigr]=(1+o(1))\,Q(\hat w)\,(1+2\sigma^2)^{-1/2}. \tag{2}$$

*Bounded $X$.* Since $\nu/v-1=X\sqrt b/u=O(|X|d^{-1/2})$,
$$|w_\nu-\hat w|=O(|X|\,d^{1/3}d^{-1/2})+o(1)=O(|X|\,d^{-1/6})+o(1). \tag{3}$$
The linear comparison in Lemma 5 gives $Q_\nu(b)\le Q(w_\nu)$. Conversely, for each fixed $j$ the Bessel expansion gives $b(\lambda_{\nu,j}-A)=w_\nu\alpha_j+O_j(b\nu^{2/3})$, and $b\nu^{2/3}=O(d^{-1/3})$. The terms $j>J$ of $Q(\hat w)$ are at most $\epsilon_J e^{-\alpha\hat w}$ with $\epsilon_J\to0$, because $\hat w$ is bounded below. Thus $Q_\nu(b)/Q(\hat w)\to1$ uniformly for $|X|\le M$, for every $M$.

*Large $X$.* On $\frac12\le\nu/v\le2$ the logarithmic derivative of $Q$ is bounded at arguments bounded below. By (3) the integrand divided by $Q(\hat w)$ is at most $C\exp(-X^2+C|X|)$, which is negligible for $|X|>M$ as $M\to\infty$. Outside that range $X^2\ge bv^2/4=u^2/(4b)\ge c\,d$, because $u^2\ge y$. There $Q_\nu(b)\le Cb^{-1/2}$ by the interval bound, while $Q(\hat w)\ge e^{-\alpha\hat w}$ with $\hat w=O(d^{1/3})$. This proves (2).

**Assembly.** Since $u^2/y=u\coth u$,
$$\frac{u^2}b=\frac{u\coth u}2\bigl(d+\log(\pi d)\bigr)+o(1),\qquad d\log H(s)=\frac d2u\coth u-d\log(2\sinh u).$$
Also $\hat w=2^{2/3}u^{4/3}b^{-1/3}=(2du^4/y)^{1/3}(1+O(d^{-1}\log d))=w+o(1)$, so $\hat w$ may be replaced by $w$ in $Q$. Insert these and (2) in (1). $\square$

The window argument of Theorem 6 discards $|X|>d^{1/8}$ at cost $e^{-d^{1/4}}$. That is not enough here, because $Q(\hat w)$ can be as small as $e^{-Cd^{1/3}}$. The two-range argument above replaces it.

## Proof of Theorem B

*Upper bound.* Take $s=u\tanh u/(\pi e)$. Then $N_\Omega(dE)\le e^{sdE}Z_\Omega(s)\le e^{sdE}Z_{B_d}(s)$ and $\log H(s)+sE(a)=h(a)$. Apply Theorem A.

*Lower bound on the ball.* Choose the largest $\ell$ for which the first radial eigenvalue is at most $dE(a)R_d^2$. The latter is $\frac{d^2}4\coth^2u+O(d\log d)$, and the former is $\nu^2+2^{2/3}\alpha\nu^{4/3}+O(\nu^{2/3})$. Hence
$$\nu=\tfrac d2\coth u-2^{-1/3}\alpha\bigl(\tfrac d2\coth u\bigr)^{1/3}+O(\log d).$$
Stirling gives $\log M_{d,\ell}=d\,h(\ell/d)+O(\log d)$, and $h'(a)=2u$. The second-order Taylor term is $O(d^{-1/3})$. The loss is therefore
$$2u\cdot2^{-1/3}\alpha\bigl(\tfrac d2\coth u\bigr)^{1/3}=\alpha\,u(2d\coth u)^{1/3},$$
as in the upper bound. $\square$

## Proof of Theorem C

$E(a)=\frac{\pi e}2\coth^2u$ and $dE/dh=E'(a)/h'(a)=\pi e\coth u/u$. By Theorem B the count reaches $\kappa^d$ when $E$ exceeds its leading value by
$$\frac1d\cdot\frac{\pi e\coth u}u\cdot\alpha\,u(2d\coth u)^{1/3}+O\Bigl(\frac{\log d}d\Bigr).$$
Multiply by $d$. The upper bound in Theorem B controls every $\Omega$ from below, and the ball attains it.

For the mean, use the entropy inequality of Section 2 of the heat draft with equal weights on the first $k$ states. It reads $\log k\le sdE+\log Z_\Omega(s)$, where $dE$ is their mean energy. Theorem A gives the same lower bound as before. The mean is at most $\lambda_k$, so the ball gives the matching upper bound. $\square$

## Near-extremal domains are not unique

Let $m$ divide $d$ and take $\Omega=(B_{d/m})^m$, a product of unit-volume balls. Then $Z_\Omega^{1/d}=Z_{B_n}^{1/n}$ with $n=d/m$. For fixed $s$ this tends to $H(s)$ exactly when $n\to\infty$. So the number of factors can even grow, provided it is $o(d)$. The second term separates these domains. By Theorem A the loss below $H(s)^d$ is $m^{2/3}$ times that of the ball, to leading order.

This supports the caution in Section 4 of the heat draft that saturating the leading bound has no consequence for shape.

## Numerical test

[check_ball_airy.py](../python/check_ball_airy.py) compares both formulas with truncated Bessel sums for $d$ up to 204,800. These are floating-point diagnostics.

For Theorem A the proof suggests the first omitted term, of order $d^{-1/3}$,
$$\alpha^2\Bigl[\frac{g^2\sigma^2}{2(1+2\sigma^2)}-\frac45\,\frac w{(2v^2)^{1/3}}\Bigr],\qquad g=\frac{4w\sqrt b}{3u}.$$
The ratio of the actual error to this prediction should tend to one. I have not proved this term.

| s | d=400 | 3,200 | 25,600 | 204,800 |
|---|---:|---:|---:|---:|
| 0.02 | 0.282 | 0.538 | 0.720 | 0.836 |
| 0.1 | 0.482 | 0.667 | 0.798 | 0.882 |
| 0.4 | 0.517 | 0.688 | 0.809 | 0.888 |

For Theorem C the table gives $(\lambda_k(B_d)-\text{leading term})$ divided by the second term. The remainder divided by $\log d$ stays between −5.1 and −3.2.

| κ | d=400 | 3,200 | 25,600 | 204,800 |
|---|---:|---:|---:|---:|
| 1.5 | 0.883 | 0.919 | 0.963 | 0.976 |
| 3 | 0.961 | 0.970 | 0.977 | 0.991 |

## Questions for a referee

1. Uniformity in (2) as $u\to0$, where $\coth u$ is unbounded, and in the passage from $\hat w$ to $w$.
2. The Bessel expansion with error $O_j(\nu^{2/3})$ is used only for fixed $j$. Is that enough where $\hat w$ stays bounded?
3. Is the $O(\log d)$ in Theorem C necessary? Its true size decides how close the ball is to optimal.
4. Has the two-term minimum of $\lambda_k$ at $k=\kappa^d$ appeared before? Two web searches found nothing for growing dimension. That is weak evidence.

## Response to Codex's review, 27 December 2026

[Codex checked Theorems A to C](ball-airy-referee.md) and found no blocking issue. It also determined the logarithmic term for the ball, which answers part of question 3. I rederived that term and it is right. With $c=2a+1$ and $s=u/(\pi ec)$ the coefficient in $\lambda_k(B_d)$ is $1/(2s)-E$, and any domain improves on the ball by at most $(\log d)/(2s)+O(1)$. [check_ball_count.py](../python/check_ball_count.py) averages the remainder over nearby dimensions. After the logarithm is removed its growth per unit of $\log d$ is below 0.03 at the last step, for three values of $a$ and $d$ up to about 410,000. Whether any domain gains a multiple of $\log d$ remains open.
