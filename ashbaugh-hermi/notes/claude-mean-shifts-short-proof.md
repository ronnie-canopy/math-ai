# A shorter proof for Paper 3b

Prepared for Lotfi Hermi by Claude · 28 December 2026 · [Checked by Codex](codex-peak-review.md) and put into the paper on 29 December, source 8f8f9665ef331a7d.

**Result.** The heat trace step of [Paper 3b](../tex/eigenvalue-mean-shifts.tex) can be shortened a great deal. In the plane it becomes three evaluations of one elementary function, so all of Theorem 1.1 for $d=2$ can be checked by hand. In dimensions three to six the paper isolates 630, 619, 1503 and 1329 Bessel zeros. Here at most nine ball eigenvalues enter any estimate.

The rest of the paper stays: the monotonicity lemma (Lemma 3.1), the remainder for large $k$ (Corollary 2.2) and the cone arguments for $d=k=5$ and for $d=6$, $4\le k\le8$.

## 1. An elementary bound for the heat trace of a ball

**Lemma.** Let $B$ be the unit ball in $\mathbb R^d$ and $t>0$. Let $\sigma$ be uniform on $[0,1]$ and put $v=2t\sigma(1-\sigma)$. Given $\sigma$, let $m^2/v\sim\chi^2_3$ and $\rho^2/v\sim\chi^2_{d-1}$ be independent, with $m\ge0$. Then
$$
 Z_B(t)\le\frac{\omega_d}{(4\pi t)^{d/2}}\,
 \mathbb E\Bigl(\sqrt{(1-\rho^2)_+}-m\Bigr)_+^d
 \le\frac{\omega_d}{(4\pi t)^{d/2}}\,\mathbb E\,(1-m-\rho^2/2)_+^d .
$$

*Proof.* The diagonal of the Dirichlet heat kernel at $x$ is $(4\pi t)^{-d/2}$ times the probability that $x+b$ stays in $B$, where $b$ is a Brownian bridge of duration $t$ with variance $2s(t-s)/t$ in each coordinate at time $s$. By rotation take $x=re_1$ with $r\ge0$, and write $b=(b_1,b')$. Let $b_1$ attain its maximum $m\ge0$ at time $\sigma t$. If the path stays in $B$, then at that one time $(r+m)^2+|b'(\sigma t)|^2<1$, so $r<\sqrt{1-\rho^2}-m$ with $\rho=|b'(\sigma t)|$. Integrating over $x\in B$ gives the first bound. The second uses $\sqrt{1-\rho^2}\le1-\rho^2/2$.

For the law, the first passage density of level $m$ at time $s$ is proportional to $ms^{-3/2}e^{-m^2/(4s)}$. The part of the path after the maximum, reversed, gives the same factor with $t-s$. The joint density of $(m,\sigma)$ is therefore proportional to $m^2(\sigma(1-\sigma))^{-3/2}\exp(-m^2/(4t\sigma(1-\sigma)))$. Integrating out $m$ leaves a constant, so $\sigma$ is uniform, and given $\sigma$ the height $m$ is $\sqrt v$ times a $\chi_3$ variable. The bridge $b'$ is independent of $b_1$. ∎

**In the plane** the square $(1-y)_+^2\le(1-y)^2$, with $y=m+\rho^2/2$, integrates in closed form. This uses $\mathbb Em=\frac12\sqrt{\pi t}$, $\mathbb Em^2=t$, $\mathbb E\rho^2=t/3$, $\mathbb Em\rho^2=\frac{3\sqrt\pi}{16}t^{3/2}$ and $\mathbb E\rho^4=\frac25t^2$. For every $t>0$,
$$
 \boxed{\;Z_B(t)\le U(t)=\frac1{4t}-\frac{\sqrt\pi}{4\sqrt t}+\frac16+\frac{3\sqrt{\pi t}}{64}+\frac t{40}\;}
$$
The first three terms are exactly those of the small-time expansion. The bound exceeds the true value by 0.5% at $t=0.05$ and 1.9% at $t=0.1$.

## 2. The planar theorem by hand

Here $P_k=4k$ and $A_2=\lambda_B-2$ with $\lambda_B=j_{0,1}^2$. We use $5.78<\lambda_B<5.79$. Suppose $M_k<2k+A_2$, so $M_k<2k+3.79$. Lemma 3.1 of the paper with $x>0$, and $Z_B$ decreasing, give
$$
 U\Bigl(\frac x{2k+3.79}\Bigr)\ge kF(x),\qquad F(x)=e^{-x}+e^{-3x}\Bigl(\frac13+\frac4{9x}\Bigr).
$$

- $k=1$ is the Faber–Krahn inequality.
- $k=2$. Faber–Krahn and Hong–Krahn–Szegő give $M_2\ge\frac32\lambda_B>\lambda_B+2$.
- $k=3$. Since $\lambda_2\ge2\lambda_B$, Lemma 3.1 applies with the list $(3-2y,y,y)$, $y=11.56/9.79$. This adds $e^{-x(3-2y)}+2e^{-xy}-3e^{-x}$ on the right. At $x=7/5$ the right side is larger by more than $0.04$.
- $4\le k\le11$. Take $x=11/10$ for all of them. As a function of real $k$, with $M=2k+3.79$,
$$
 kF(x)-U(x/M)=kF(x)-\frac M{4x}+\frac{\sqrt\pi}4\sqrt{\frac Mx}-\frac16-\frac{3\sqrt\pi}{64}\sqrt{\frac xM}-\frac x{40M}
$$
 is concave, term by term. It exceeds $0.015$ at $k=4$ and $0.06$ at $k=11$, so it is positive between them.
- $k\ge11$ is Corollary 2.2, a rational comparison.

This replaces the first 17 zeros of 56 Bessel functions and 20 separate evaluations.

## 3. Dimensions three to six

Expanding $(1-y)^d$ gives a polynomial in $\sqrt t$. For odd $d$ add $\mathbb E(y-1)_+^d$, bounded by an exponential moment. For small $k$ the relevant $t$ is near $0.1$, where the lemma alone is too weak. Then use the first $n\le8$ distinct eigenvalues $\ell_i$ of the ball, with multiplicities $\mu_i$. For $t_0\le t$,
$$
 Z_B(t)\le\sum_{i\le n}\mu_ie^{-t\ell_i}+e^{-(t-t_0)\ell_{n+1}}\Bigl(U_d(t_0)-\sum_{i\le n}\mu_ie^{-t_0\ell_i}\Bigr).
$$
The interpolation lemma (Lemma 3.2) still applies, because it needs only an upper bound for $Z_B$ at the endpoints of each piece.

| $d$ | $k$ covered by Lemma 3.2, with $x$ | Evaluations | Separate cases |
|---|---|---|---|
| 3 | 4–12 (2.2), 12–40 (1.6) | 7 | $k=3$ |
| 4 | 5–30 (3), 30–155 (2) | 9 | $k=4$ |
| 5 | 6–40 (4), 40–200 (2.7), 200–630 (2.3) | 12 | $k=4$, and the bound on $\lambda_1$ for $k=5$ |
| 6 | 9–60 (4.8), 60–500 (3.2), 500–2700 (2.7) | 14 | the bounds on $\lambda_1$ for $4\le k\le8$ |

At $d=5$, $k=4$ the list from the second eigenvalue suffices directly. The separate bound on $\lambda_1$ is not needed there.

The smallest margin is at $d=6$, $k=4$, about $1.38\cdot10^{-6}$. The exact ball trace gives about $1.44\cdot10^{-6}$, so that case is tight in the existing proof as well.

## 4. Checks

The [certificate](../python/check_ball_heat_peak.py) uses ball arithmetic and passes in under a second. With `--every` it also checks each index separately, without Lemma 3.2. It refuses to run with `-O`.

- The lemma was compared with the ball trace computed from Bessel zeros for $d=2,3,6$ and $0.01\le t\le0.2$. It is larger in every case.
- The expectation was compared with simulated bridges for $d=2,3,6$ and agrees within about one standard error.
- **Two mistakes were found and corrected on the way.** A wrong power in $P_1$ gave margins larger than the exact trace allows. An earlier version of the lemma treated the height and the time of the maximum as independent, which is false. A simulation of $\mathbb Em\rho^2$ showed it. Please check the joint law with particular care.

## 5. Open points

- **Checked by Codex** on 29 December: the lemma, its joint law, the concavity step and the isolation of the ball eigenvalues. The paper uses Codex’s proof of the joint law by first passage and reflection.
- **Priority of the lemma is open.** M. van den Berg has bounds of this kind for smooth and for convex regions, [Comm. Math. Phys. 92 (1984)](https://doi.org/10.1007/bf01215282) and [J. Funct. Anal. 71 (1987)](https://doi.org/10.1016/0022-1236(87)90005-x). Codex has since read both. Lemma 3 of the 1987 paper, p. 284, splits the bridge in the same way for a tangent ball outside the domain, and the paper now cites it. I read that page. No identical bound was found.
- **Further uses.** With Luttinger's inequality the lemma bounds the heat trace of every open set of given volume by an elementary function with the correct first three terms for the ball. That may be useful in Paper 1.
- The cone arguments are unchanged. A shorter proof for $d=6$, $k=4$ would be the next real simplification. Dimensions 7 to 35 remain open.
