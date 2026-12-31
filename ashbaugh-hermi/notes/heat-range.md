# Outer ranges for the sharp shift in dimensions three and four

Prepared for Lotfi Hermi · Codex · 25 December 2026 · computer-assisted proof for review

[Checker](../python/check_heat_range.py) · [Middle range project](three-dimensions.md)

Scale the open set to the volume $\omega_d$ of the unit ball $B$. Put $p=d/2$, $P_k=(2\pi)^2(k/\omega_d^2)^{1/p}$, $A=\lambda_1(B)-pP_1/(p+1)$ and $M_k=k^{-1}\sum_{i=1}^k\lambda_i$. The following ranges pass for the conjectured sharp bound
\[
 M_k\ge M_*(k):=pP_k/(p+1)+A .
\]

| Dimension | Lower range | Upper range | Outside this proof |
|---|---|---|---|
| 3 | 1–153 | 286 onward | 154–285 |
| 4 | 1–1361 | 2088 onward | 1362–2087 |

The ball fixes the constant at $k=1$. For other volumes multiply the right side by $(\omega_d/|\Omega|)^{2/d}$. The high range uses [Goel, Theorem 1.1, first inequality](https://doi.org/10.5281/zenodo.25628498), a recent preprint. This dependency and the numerical certificate merit independent review.

## A heat bound with two choices of time

Write $M=M_k$, $s=1+2/p$, $u=s-1$. For $Q(v)=\sum_i(v-\lambda_i/M)_+^2/k$, Jensen gives $Q(v)\ge(v-1)_+^2$. By [Harrell and Hermi](https://arxiv.org/abs/0712.4088), $Q(v)/v^{p+2}$ is nondecreasing. Use $Q(v)\ge u^2(v/s)^{p+2}$ above $s$. Integrating against $x^3e^{-xv}/2$ and applying Luttinger's heat trace inequality gives
\[
 Z_B(x/M)\ge k F(x),\quad
 F(x)=e^{-x}-e^{-sx}(1+xu+(xu)^2/2)
 +\frac{u^2\Gamma(p+3,sx)}{2x^p s^{p+2}} .
\]
Here $Z_B$ is the heat trace. The gamma function is upper incomplete. It suffices to show $Z_B(x/M_*(k))<k F(x)$, since the left side increases with the trial mean. The checker rounds the target up using the upper endpoint for $\lambda_1(B)$.

| Dimension | Interval | $x$ | Heat trace evaluations for interpolation |
|---|---|---|---|
| 3 | 3–12 | 12/5 | 6 |
| 3 | 12–153 | 11/10 | 14 |
| 4 | 5–30 | 3 | 5 |
| 4 | 30–1361 | 281/200 | 16 |

For $k=1$ use Faber–Krahn. For $2\le k<d$ use the [Hong–Krahn–Szegő bound](https://cvgmt.sns.it/media/doc/paper/520/HKSp_final_rev.pdf) $\lambda_2\ge2^{1/p}\lambda_1(B)$ together with Faber–Krahn.

**The exceptional index $d=k=4$.** Suppose $M\le M_*(4)$. Let $y=2^{1/p}\lambda_1(B)/M_*(4)>1$. The last three normalized eigenvalues average at least $y$. In the part of the integral below $s$, keep all four modes and apply Jensen to the last three. For any convex function $f$, $f(4-3y)+3f(y)$ increases with $y\ge1$. Thus we can use the four trial values $4-3y,y,y,y$ in place of four ones. They are all positive and below $s$. Extending the gain integral to infinity and subtracting the excess above $s$ gives an **exact** gain
\[
 e^{-x(4-3y)}+3e^{-xy}-4e^{-x}
 -\tfrac{x^2}{2}e^{-sx}\,12(y-1)^2 .
\]
For the tail we can also use $4Q(s)\ge4u^2+12(y-1)^2$. Its additional contribution dominates the subtracted term since $(v/s)^{p+2}\ge1$ for $v\ge s$. Hence adding just the first three exponential terms to $4F(x)$ is valid. At $x=333/100$ the gap exceeds $0.0035$. The checker uses a lower endpoint for $y$.

## Checking an interval at once

For a fixed $x$ allow real $k$ only in the scalar comparison. Write $t=x/M_*(k)$ with the rounded target, and $\bar A$ for its rounded shift. The function $\log Z_B(t)$ is convex by Hölder. Meanwhile
\[
 (\log(k F(x)))''=p(1/t^2-\bar A^2/(x-\bar A t)^2)\le p/t^2
\]
with derivatives in $t$. Hence on $[t_0,t_1]$ it suffices for both endpoint log gaps to exceed $p(t_1/t_0-1)^2/8$ by the linear interpolation error bound. The checker bisects in $k$ until this holds. The interpolation applies to the true trace, with upper bounds used only at the nodes.

The unit ball frequencies are the positive zeros of $J_{\ell+p-1}$ with multiplicities $2\ell+1$ or $(\ell+1)^2$. For $\nu=\ell+p-1\ge1/2$, $\sqrt r J_\nu(r)$ solves the normal equation with coefficient $1-(\nu^2-1/4)/r^2\le1$. Consecutive zeros are at least $\pi$ apart by Sturm comparison. The solution starts positive and increasing and cannot vanish before $\sqrt{\nu^2-1/4}$. This also excludes $\ell\ge72$ up to radius 72. A grid of step two with rigorous signs therefore finds all roots below 72. Each bracket is bisected 38 times. For the remaining modes the free heat bound gives
\[
 \sum_{\lambda\ge72^2}e^{-t\lambda}
 \le e^{-3t72^2/4} Z_B(t/4)
 \le e^{-3t72^2/4}\omega_d(\pi t)^{-p}.
\]
There are 630 and 619 brackets respectively, before multiplicity.

## Large indices by the resolvent

Goel's first bound and rearrangement for the radial decreasing resolvent kernel give
\[
 M_k\ge z-\frac{P_k}{p+1}(z/P_k)^{p+1}(1-L),\qquad
 L\ge\frac{d}{2m}\left(1-\frac{d^2-1}{8m^2}\right),\qquad m^2=12z/(d+2).
\]
Indeed $L$ is the expected fractional loss of overlap of two unit balls with displacement $X$ having density the kernel of $(1-m^{-2}\Delta)^{-1}$. For separation $r$ the loss is
\[
 \frac{\omega_{d-1}}{\omega_d}\int_0^r(1-v^2/4)_+^{(d-1)/2}dv
 \ge\frac{\omega_{d-1}}{\omega_d}\left(r-\frac{d-1}{24}r^3\right)
\]
by convexity for $d\ge3$. Conditional on a unit exponential time $T$, $X$ is centered Gaussian with covariance $2T I/m^2$. Thus $(\omega_{d-1}/\omega_d)\mathbb E|X|=d/(2m)$ and $\mathbb E|X|^3/\mathbb E|X|=3(d+1)/m^2$. Retaining this overlap estimate matters near the threshold.

Put $z=P_k+c\sqrt{P_k}$, $v=P_k^{-1/2}$. The loss contribution to the improvement over $pP_k/(p+1)$ is a positive constant times
\[
 v^{-1}(1+cv)^{p+1/2}
 \left(1-\frac{(d^2-1)(d+2)}{96}\frac{v^2}{1+cv}\right).
\]
Both factors increase as $v$ decreases once $(p-1/2)cv<1$ and the bracket is positive. The cost
\[
 \frac{(1+cv)^{p+1}-1-(p+1)cv}{(p+1)v^2}
 =pc^2\int_0^1(1-t)(1+cvt)^{p-1}dt
\]
decreases. Checking one index therefore suffices. At $(d,k,c)=(3,286,1/2)$ and $(4,2088,3/5)$ the respective margins over the target exceed $0.00289$ and $0.00026$.

Run `python3 python/check_heat_range.py` with python-flint. The default 180-bit run and a 240-bit replay both passed. Only comparisons on Arb enclosures determine acceptance. Floating-point numbers are printed for orientation.
