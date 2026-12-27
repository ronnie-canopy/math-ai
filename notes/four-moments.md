# Four moments suffice and three do not

Research note for Lotfi Hermi. Proposed short proof for the Pólya draft, pending review.

For a nonnegative random variable $A$ write $\Psi(x)=\mathbb E e^{-2\sqrt{x}A}$.
Define $X$ by $\Psi(X)=2e^{X/6-2}$ and $C=e^2/(4X)$. The root exists and is unique by continuity, monotonicity and comparison at 0 and 12. For standard excursion area these are $X_*,C_*$ of the paper.

**Claim.** Among probability laws on $[0,\infty)$, agreement with the first four moments of excursion area forces $C>2.02817$. Agreement through degree three does not even force $C>2.028$. Thus four is the minimum number of consecutive initial moments needed for this conclusion. This concerns the information in the moments alone. It places no limit on arguments using other properties of Brownian paths.

## The upper polynomial

With $U=2\sqrt{x}A$ and $r=\sqrt{2\pi x}$, the required moments of $U$ are
$$m=r/2,\qquad n=5x/3,\qquad l=15xr/16,\qquad k=221x^2/63.$$
These follow from [Janson, equations (6)–(7)](https://arxiv.org/pdf/0704.2289#page=5), or the first four coefficients in the [eight-moment proof](moment-proof.md).

Interpolate $e^{-u}$ at zero and match both value and derivative at $1$ and $5/3$. The resulting quartic is
$$P(u)=\frac{(u-1)^2(3u-5)^2}{25}
+e^{-1}\frac{u^2(3u-5)^2}{4}
+e^{-5/3}\frac{9u(u-1)^2(130-69u)}{100}.$$
The five conditions follow by substitution. For every $u\ge0$ the Hermite remainder gives
$$e^{-u}-P(u)=-\frac{e^{-\xi}}{120}u(u-1)^2(u-5/3)^2\le0.$$
Indeed away from the nodes subtract a multiple of the monic product from the error so it also vanishes at $u$. Five applications of Rolle's theorem counting multiplicities give the formula. At the nodes equality holds.

Take $x=.9108$. The three polynomial factors multiplying $1,e^{-1},e^{-5/3}$ have expectations
$$\frac{25-80m+94n-48l+9k}{25},\quad
\frac{25n-30l+9k}{4},\quad
\frac{1170m-2961n+2412l-621k}{100}.$$
Using $2.392221807<r<2.392221808$, they are positive and below $.005833,.715135,.244140$ respectively. Hence
$$\Psi(x)\le\mathbb E P(U)<.005833+.715135(.367880)+.244140(.188876)
<.315030<.315040<2e^{x/6-2}.$$
It follows that $X<x$ and $C>e^2/(4x)>2.02817$.

## Why three moments cannot suffice

Now take $y=.911$ and use the same $m,n,l$ formulas at $y$. Prescribe $U$ on $\{0,a,4\}$ with probabilities $1-p-q,p,q$, where
$$a=\frac{4n-l}{4m-n},\qquad p=\frac{4m-n}{a(4-a)},\qquad q=\frac{n-am}{4(4-a)}.$$
The first two moments are $m,n$ by substitution. On the support, $U^3=(4+a)U^2-4aU$, so the third moment is $l$. The bounds $2.39248<\sqrt{2\pi y}<2.39249$ give
$$1.2336<a<1.234,\quad .957<p<.958,\quad 0<q<.004.$$
Thus $A=U/(2\sqrt y)$ is a legitimate nonnegative law matching the first three moments. But
$$\Psi(y)>.038+.957e^{-1.234}>.316>2e^{y/6-2}.$$
Consequently $X>y$ and $C<e^2/(4y)<2.028$.

## Verification

All displayed decimals in the comparisons are rational bounds. Use $3.1415926535<\pi<3.1415926536$ and the Taylor polynomials of $e^{-z}$ at zero, even degree for upper and odd for lower, through degrees 13–15. For $e^2$ use degree 12 and at most $7/6$ times the first omitted term as the tail. [check_four.py](../python/check_four.py) reproduces these inequalities with fractions. Run from the project root with Python 3. This quartic proof has not been formalized in Lean.
