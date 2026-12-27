# Sharp mean shift in dimension five and a shorter range in dimension three

Prepared for Lotfi Hermi · Codex · 25 December 2026 · candidate computer-assisted proof for review

[Checker](../python/check_odd_multiplier.py) · [Four-dimensional reduction](four-multiplier.md) · [Heat comparison](heat-range.md) · [Cone averages](cone-averages.md)

Scale the domain to the volume $\omega_d$ of the unit ball $B$. Let $p=d/2$, $P_k=(2\pi)^2(k/\omega_d^2)^{1/p}$, $\lambda_B=j_{p-1,1}^2$ and $M_k=k^{-1}\sum_{i\le k}\lambda_i$. The proposed result for every open set of this volume is
\[
 M_k\ge M_*(k):=\lambda_B+\frac{p}{p+1}(P_k-P_1)
\]
**for all $k$ in dimension five**. The additive shift is sharp by the ball at $k=1$. For volume $V$ multiply the bound by $(\omega_d/V)^{2/d}$. The same Fourier argument gives the bound in dimension three from $k=218$ onward, leaving $154$ through $217$ between this and the earlier heat argument.

| Dimension five | Argument |
|---|---|
| 1–3 | Faber–Krahn and Hong–Krahn–Szegő |
| 4–5 | heat forces a large first eigenvalue, cone averages exclude it |
| 6–10100 | three fixed heat parameters |
| 10100 onward | one Gaussian and an atom |

## 1. A Gaussian Fourier comparison in two odd dimensions

Use the projection and reflection computation in [the four-dimensional proof](four-multiplier.md), following [Goel's multiplier argument](https://doi.org/10.5281/zenodo.25628498). With the same probability measure $\mu$ it gives
\[
 R_1(z)\le\frac{kz}{p+1}\left(\frac z{P_k}\right)^p
 \int g_d(|\xi|/(2\sqrt z))\,d\mu(\xi).
\]
The classical factor is the integral of $(z-|p'|^2)_+$ in momentum. Slicing the squared deficit transversely now gives
\[
 g_d(y)=\frac{H(y)}{(d+4)y},\qquad
 H(y)=\operatorname{PV}\mathbb E\frac1{y-T},\quad
 f_T(t)\propto (1-t^2)^{(d+3)/2}\ \ (-1<t<1).
\]
Indeed the ratio of the integrals of the squared and first deficit on the unit ball is $4/(d+4)$, and reflection contributes $1/(4y)$.

Put $u=4y^2$. The useful comparison is
\[
 g_d(\sqrt u/2)\le 1-w+w e^{-hu},\qquad
 (d,w,h)=(3,47/50,11/25),\quad (5,93/100,5/8). \tag{1}
\]
For the proof, integration by parts gives $(1-y^2)H'=d+4-(d+3)yH$. One can first take a nonreal argument and then take real boundary values. Here the density is polynomial, so division under the integral leaves just a polynomial and a polynomial times $\log|(1+y)/(1-y)|$. This also gives analyticity inside $(-1,1)$ and continuity at 1. Thus $g_d(0)=1$ and the coefficients $a_j$ in powers of $v=y^2$ satisfy
\[
 a_0=1,\qquad a_j=-\frac{d+4-2j}{2j+1}a_{j-1}.
\]
At $y=1$ direct integration gives $g_d(1)=1/(d+3)$. For $0\le v\le1$ use
\[
 g_3(\sqrt v)\le1-5v/3+v^2-v^3/7,\qquad
 g_5(\sqrt v)\le1-7v/3+7v^2/3-v^3+v^4/8 .
\]
In dimension three all later coefficients are negative. In five the coefficients from degree four onward are positive with sum $1/8$ by continuity and monotone convergence. For $u\ge4$, pairing $t,-t$ in the integral shows $yH(y)$ decreases, giving $g_d(\sqrt u/2)\le4/((d+3)u)$.

For a rational verification of (1), let $B(u)=1-w+w\sum_{j=0}^{21}(-hu)^j/j!$. This is a lower bound for the right side. Subtract the corresponding inner polynomial at $v=u/4$ and divide by $u$. All degree-20 Bernstein coefficients on $[0,4]$ exceed $1/500$. All degree-22 coefficients of $u B(u)-4/(d+3)$ on $[4,12]$ exceed $1/50$. Beyond 12 the atom alone suffices. The [exact checker](../python/check_odd_multiplier.py) uses the same change of basis as in dimension four.

## 2. The high range

The multiplier in (1) corresponds to zero displacement with probability $1-w$ and a centered Gaussian of covariance $2hI/z$ otherwise. Riesz rearrangement and the unit-ball overlap bound in [the outer ranges](heat-range.md) show that the multiplier average is at most $1-L(z)$, where
\[
 L(z)=wd\sqrt{\frac{h}{\pi z}}\left(1-\frac{(d^2-1)h}{12z}\right).
\]
Indeed the fractional overlap loss at separation $s$ is at least $(\omega_{d-1}/\omega_d)(s-(d-1)s^3/24)$. The Gaussian mean radius times $\omega_{d-1}/\omega_d$ is $d\sqrt{h/(\pi z)}$, and its third moment divided by the first is $2(d+1)h/z$.

Write $P=P_k$ and $z=P+0.7\sqrt P$. Then
\[
 M_k\ge z-\frac z{p+1}(z/P)^p(1-L(z)).
\]
The improvement over $pP/(p+1)$ increases once $\sqrt P>0.7(p-1/2)$ and $L>0$. The cost without the loss is $0.7^2 p\int_0^1(1-t)(1+0.7t/\sqrt P)^{p-1}dt$, decreasing in $P$. The gain is $\sqrt z L(z)$ times $\sqrt P(1+0.7/\sqrt P)^{p+1/2}/(p+1)$, both positive and increasing there. At the starting indices the excess over $M_*$ is about $0.00754$ in dimension three and $0.01645$ in dimension five.

## 3. Dimension five below the Fourier range

For $k=1$ use Faber–Krahn. For $k=2,3$ the bound $\lambda_B(1+(k-1)2^{1/p})/k$ from the first two eigenvalues suffices. For the rest use the [heat argument and interpolation proof](heat-range.md), which apply with $p=5/2$. In particular, if $M=M_k\le M_*(k)$, then with $s=1+2/p$, $b=s-1$,
\[
 Z_B(x/M_*)\ge kF(x),\quad
 F(x)=e^{-x}-e^{-sx}(1+bx+(bx)^2/2)+
 \frac{b^2\Gamma(p+3,sx)}{2x^p s^{p+2}}.
\]
This uses the [Harrell–Hermi monotonicity](https://arxiv.org/abs/0712.4088) and Luttinger's heat trace inequality. The checker excludes this inequality on the following entire intervals. The log interpolation only concerns the scalar comparison.

| Interval | $x$ | Nodes |
|---|---:|---:|
| 6–40 | 4 | 7 |
| 40–200 | 5/2 | 3 |
| 200–10100 | 33/20 | 8 |

The spectrum uses orders $\ell+3/2$ and multiplicities $(\ell+1)(\ell+2)(2\ell+3)/6$. The step-two Sturm grid finds 1503 root brackets below frequency 112. Frequencies above the cutoff contribute at most $\exp(-3t\,112^2/4)\omega_5/(\pi t)^p$. All comparisons use outward bounds, including the upper bracket endpoint in $M_*$.

## 4. Two small indices where dispersion is essential

Suppose $k=4$ or $5$ and $M\le M_*$. Put $\rho=9/10$, $y=(k-\rho)/(k-1)$. If $\lambda_1/M\le\rho$, convexity gives at least the contribution of the normalized list $(\rho,y,\ldots,y)$ to every second Riesz mean. Indeed at fixed mean the sum for that list decreases as its first entry increases toward one. All test entries are below $s$. The gain over $kF(x)$ is at least
\[
 e^{-\rho x}+(k-1)e^{-yx}-ke^{-x}.
\]
Above $s$ the gain in the second Riesz mean of the test list is constant, and monotonicity propagates at least this much from $s$ as in the exceptional case of [dimension four](heat-range.md). At $x=9/2$ the resulting lower bound exceeds the ball trace by about $0.000229$ and $0.000580$ respectively. Thus $\lambda_1>0.9M$.

Now apply steps 2–4 of [the cone argument](cone-averages.md), with support volumes taken as fractions of the total volume. For the first $k$ real orthonormal modes set $\Psi=(u_i)$, $R=k^{-1}\int|\nabla|\Psi||^2\ge\lambda_1$. Use $g(v)=(v-3/5)_+(v+2/5)$ on the direction sphere $S^{k-1}$. With $v$ its first coordinate put
\[
 \Lambda=\frac{\mathbb E[(1-v^2)g'(v)^2]}{\mathbb E[g(v)^2]},\qquad L=\Lambda/(k-1).
\]
If the normalized weighted cap intersection $\kappa(t)$ of that note is at most $a+c t^2$, orthonormality and averaged Faber–Krahn yield
\[
 \lambda_B(a+c/k)^{-1/p}\le R+L(M-R)
 \le M_*(\rho+(1-\rho)L)
\]
since $L>1$. The following bounds contradict this inequality. The last column is the left side minus the right side divided throughout by $M_*$, rounded for display.

| $k$ | $a$ | $c$ | $\Lambda$ | Gap |
|---|---:|---:|---:|---:|
| 4 | .016 | 1.154 | 10.50108 | .01284 |
| 5 | .009 | 1.113 | 15.21107 | .06519 |

**Cap verification.** Write the angle between cap centers as $\psi$. By reflection $\kappa(\cos\psi)$ decreases with $\psi$. The checker uses 300 equal intervals on $[0,\pi/2]$, bounding $\kappa$ at each left endpoint against the quadratic at the right endpoint. The endpoint $\pi/2$ covers negative inner products. At fixed polar angle $\theta$ about the first center, the second cap requires a transverse coordinate exceeding
\[
 q=\frac{3/5-\cos\theta\cos\psi}{\sin\theta\sin\psi}.
\]
For $-1<q<1$ the tail is $(1-q)/2$ in the $k=4$ case and $(\arccos q-q\sqrt{1-q^2})/\pi$ for $k=5$, by slicing $S^2$ and $S^3$. Split $[0,\arccos(3/5)]$ into 160 equal intervals. Lower-bound the numerator at the left endpoint. For a positive bound use the largest denominator, otherwise the smallest, allowing probability one at the pole. Integrate the weight $g(\cos\theta)^2\sin^{k-2}\theta$ exactly up to interval rounding, by reducing powers of cosine and integrating sine powers by parts. This also gives $\Lambda$. These checks use no fitted constants during verification.

## Status

Run `python3 python/check_odd_multiplier.py` with python-flint and the adjacent four-dimensional helper. The finer cap test uses elementary primitives. A separate run using the earlier cone integration and incomplete beta functions on an 80 by 150 grid gave the same verdict. The candidate needs independent review, especially the two small indices. No priority claim is made.
