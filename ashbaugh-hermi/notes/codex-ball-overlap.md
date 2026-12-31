# A direct bound on the Gaussian overlap of the ball

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate for review

This checks the small-time comparison in Claude's high-dimensional shifted Pólya calculation. It concerns the free Gaussian displacement of the ball. It makes no assumption about how a counting function is bounded by this overlap.

Let $B$ have volume one and radius $R$ in dimension $d\ge3$, put $\kappa=\pi e$, and let $G$ be standard Gaussian in $\mathbb R^d$. With $z=\kappa d^2/(2\tau)$ take $s^2=d/(4z)=\tau/(2\kappa d)$. Then for $0<\tau\le2$,
$$
 K_d(\tau):=\mathbb E|B\cap(B+sG)|
 <1-\frac{6}{25}\sqrt{\tau}
 <1-\frac{\tau}{6}
 \le \left(1-\frac{\tau}{3d}\right)^{d/2}.
$$
This retains a margin proportional to $\sqrt\tau$ all the way down to zero. The final expression is exactly $(1-\kappa d/(6z))^{d/2}$.

## Proof

Put $p=d/2$, $X=|G|$, $w=sX/(2R)$ and $c=\Gamma(p+1)/(\sqrt\pi\,\Gamma(p+1/2))$. Slice the ball along the displacement direction. The intersection consists of two equal caps, hence
$$
 1-K_d=2c\,\mathbb E\int_0^w(1-u^2)_+^{(d-1)/2}\,du .
$$
This expression includes disjoint translates. For every $u\ge0$ the integrand is at least $1-(d-1)u^2/2$ by Bernoulli's inequality. The radial Gaussian density gives
$$
 \mathbb E X=\sqrt2\,\frac{\Gamma(p+1/2)}{\Gamma(p)},\qquad
 \mathbb E X^3=(d+1)\mathbb E X .
$$
Thus $c\,\mathbb E X=d/\sqrt{2\pi}$ exactly. Integrating the quadratic lower bound now gives
$$
 1-K_d\ \ge\ \frac{ds}{\sqrt{2\pi}R}
 \left(1-\frac{(d^2-1)s^2}{24R^2}\right)
 =\sqrt{\frac{d\tau}{4\pi\kappa R^2}}\,
 \left(1-\frac{(d^2-1)\tau}{48\kappa dR^2}\right).
$$

The elementary radius bounds needed here are
$$
 \frac{d}{2\kappa}\le R^2=\frac{\Gamma(1+p)^{1/p}}{\pi}\le\frac{9d}{8\kappa}.
$$
For the lower bound integrate $x^p e^{-x}$ over $x\ge p$ and replace $x^p$ by $p^p$. For the upper bound start at $d=3,4$, using $\Gamma(5/2)=3\sqrt\pi/4$ and $\Gamma(3)=2$. In passing from $d$ to $d+2$, the proposed majorant $(9d/(8e))^{d/2}$ grows by a factor
$$
 \frac{9(d+2)}{8e}(1+2/d)^{d/2}\ge\frac{9(d+2)}{4e}>\frac{d+2}{2},
$$
which exceeds the gamma recurrence factor.

Consequently $1-K_d$ is at least $\sqrt{2\tau/(9\pi)}(1-\tau/24)$. For $\tau\le2$ the coefficient of $\sqrt\tau$ is at least $(11/12)\sqrt{2/(9\pi)}>6/25>\sqrt2/6$. A final application of Bernoulli's inequality proves the claim.

## Scope

The variance $d/(4z)$ is essential. For tests with a different variance the displayed bound in $s$ applies directly. If a separate spectral estimate puts additional factors or errors in front of $K_d$, those terms must still be checked. This calculation alone proves no inequality for the eigenvalue count.
