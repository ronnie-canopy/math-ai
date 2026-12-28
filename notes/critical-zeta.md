# The first convergent odd powers and the finite part at the Weyl pole

Prepared for Lotfi Hermi · 25 December 2026 · Candidate results for independent review

[Earlier trace profiles](odd-zeta.md) · [Heat draft, pp. 6–7](../papers/heat-trace-bound.pdf#page=6) · [Interval calculations](../python/check_critical_zeta.py)

The interval formulas suggest a question in dimension $d$. What happens at the **first odd integer above $d$**? For the Dirichlet Laplacian the relevant zeta argument is half that integer. This falls outside the previous calculation, which required the ratio of the exponent to dimension to stay above $1/2$ by a fixed amount.

## From bridge range to excursion area

On the unit interval, if $R$ is the range of a standard Brownian bridge on $[0,1]$, then
$$
 (4\pi t)^{1/2}\operatorname{Tr}e^{-tL}=\mathbb E(1-\sqrt{2t}R)_+.
$$
Indeed the expression inside the expectation is the length of the set of starting points for which the bridge stays inside. Integrate against $t^{a-1}$ for real $a>0$. Since the eigenvalues are $\pi^2j^2$, this gives
$$
 \zeta(2a+1)=
 \frac{\pi^{2a+1}\,2^{-a}}{\sqrt{4\pi}\,\Gamma(a+1/2)\,a(2a+1)}
 \mathbb E R^{-2a}.
$$
In particular $\zeta(3)=\pi^2\mathbb E R^{-2}/6$. This is classical, equivalent to Biane–Pitman–Yor (4)–(5) and the functional equation. The link here is the starting-point average, which works in every dimension.

## A normalized zeta limit across the pole

For the unit-volume ball write $p=d/2$, $b_d=\pi e d/6$, $Z_d(s)=\sum_j\lambda_j^{-s}$ and
$$
 F_d(a)=(4\pi)^p b_d^a\frac{\Gamma(p+a)}{\Gamma(a)} Z_d(p+a).
$$
At positive real $a$ this is the ratio of the ball zeta sum to the upper bound obtained from the dimension-uniform exponential heat shift. The ball maximizes this ratio among unit-volume domains by heat rearrangement.

Let $\mathcal A$ be standard Brownian excursion area and $G$ an independent standard normal. Put
$$
 U=\frac{G^2}{G^2+12\mathcal A^2}.
$$
**Claim.** After continuation, locally uniformly on $\Re a>-1/2$,
$$
 F_d(a)\longrightarrow F(a)=\mathbb E U^a.
$$
In particular the following limits refer to ratios, not to unscaled Riemann zeta values.

| Dimension | First odd power | Offset $a$ | Limiting ratio |
|---|---|---|---|
| even | $d+1$ | $1/2$ | $0.325982946431279\ldots$ |
| odd | $d+2$ | $1$ | $0.151839504945065\ldots$ |

**Proof.** Write $H_d(z)=(4\pi z/b_d)^p\operatorname{Tr}\exp(-zL/b_d)$. By the heat draft's Theorems 1 and 6 at $\tau=6z$,
$$
 0\le H_d(z)\le e^{-z},\qquad H_d(z)\to H(z)=e^{-z}\mathbb E e^{-2\sqrt{6z}\mathcal A}
 =\mathbb E e^{-z/U}.
$$
For the last equality use $\mathbb E e^{-c/G^2}=e^{-\sqrt{2c}}$. For example differentiate $\int_0^\infty e^{-x^2-b^2/x^2}dx$ in $b>0$ and substitute $x=b/u$ in the derivative to get minus twice the original integral.

For $\Re a>0$, Mellin integration gives $\Gamma(a)F_d(a)=\int_0^\infty z^{a-1}H_d(z)\,dz$. Dominated convergence and the same identity for $H$ prove the claim there.

For continuation we need a uniform estimate near zero. Let $R_d$ be the ball radius. A uniform starting point can be written $R_d\rho e_1$ after rotation, with $\Pr(\rho\le r)=r^d$ on $[0,1]$, independently of standard bridges $B_i$. Put $M_i=\sup|B_i|$ and $c=\sqrt{2z/b_d}/R_d\le\sqrt{24z}/d$ by the radius bound in the heat draft. If a path exits, then
$$
 1-\rho^2\le 2c M_1+c^2\sum_{i=1}^d M_i^2.
$$
For $d\ge2$ the probability that $1-\rho^2\le v$ is at most $pv$ for $v\ge0$. Thus
$$
 1-H_d(z)\le\sqrt{24z}\,\mathbb E M_1+12z\,\mathbb E M_1^2.
$$
The bridge moments are finite, for example by writing the bridge as Brownian motion minus its endpoint times time. The interval identity covers $d=1$. Consequently
$$
 F_d(a)=1+\frac1{\Gamma(a)}\int_0^\infty z^{a-1}(H_d(z)-e^{-z})\,dz
$$
extends locally uniformly across zero to the stated half-plane, with convergence there by an integrable majorant on each compact set. The expectation $\mathbb E U^a$ is holomorphic there too, since negative powers of $|G|$ of order below one are integrable and excursion area has finite positive moments (also immediate from the centered bridge maximum). This proves the claim.

## The constant term

Write $Z_d(p+a)=R_d^{\rm pole}/a+C_d+O(a)$ with $R_d^{\rm pole}=(4\pi)^{-p}/\Gamma(p)$. Differentiation at zero gives
$$
 \frac{C_d}{R_d^{\rm pole}}+\log b_d+\psi(p)+\gamma
 \longrightarrow \mathbb E\log U=-2.951146091607813\ldots ,
$$
where $\psi$ is the digamma function and $\gamma$ is Euler's constant. This concerns the finite part at $d/2$, distinct from the determinant at zero.

For a unit-volume ball this $C_d$ is the one-sided zeta finite part in [Kalaj, Theorem 1.2, equation (6)](https://arxiv.org/pdf/2612.05982). His ordered trace $T_d$ satisfies
$$
 C_d=T_d+A_d(\log A_d+\gamma),\qquad A_d=R_d^{\rm pole}/p.
$$
In particular, since $\log A_d/p=-\log(4\pi p)+1+o(1)$ and $\psi(p)=\log p+o(1)$, the same limit in his normalization reads
$$
 \frac{T_d}{R_d^{\rm pole}}+\log b_d\longrightarrow
 \mathbb E\log U+\log(4\pi)-1-\gamma.
$$
Kalaj’s Theorem 1.1 gives fixed-volume stability. The moving-dimension limit here uses the ball profile above.

## The resolvent profiles in this regime

For fixed $a>0$, choose a level with probability proportional to $\lambda_j^{-p-a}$. Independently take $Y_d$ gamma with shape $p+a$ and rate one. Then $T_d=b_dY_d/\lambda_j$ has density
$$
 \frac{z^{a-1}H_d(z)}{\Gamma(a)F_d(a)}.
$$
This follows by conditioning on the level and summing. The densities converge in $L^1$. The limit is the law of $T=U_aY$, where $Y$ is independent gamma of shape $a$ and rate one, and the law of $U_a$ is that of $U$ weighted by $U^a/F(a)$. Since $Y_d/d\to1/2$ in probability,
$$
 \lambda_j/d^2\ \Longrightarrow\ X=\pi e/(12T).
$$
This also holds for any sequence of unit-volume domains whose zeta sums divided by the ball sums tend to one. The unnormalized densities are dominated pointwise by the ball densities by rearrangement, and their relative masses tend to one.

For half-integer $s=p+a=n+1/2$ use $K_m,c_m$ from [the previous note](odd-zeta.md). The density
$$
 \frac{c_m d}{\sqrt m\, Z_d(s)}K_m(d\cdot x/\sqrt m)
$$
is normalized by change of variable. For fixed $m$ the limiting density is
$$
 \mathbb E\left[\frac{c_m}{\sqrt{mX}}(1+x^2/(mX))^{-m}\right].
$$
For $m\to\infty$ it is $\mathbb E[2e^{-x^2/X}/\sqrt{\pi X}]$. Indeed for each $x>0$ these conditional kernels are bounded by a constant times $1/x$, uniformly in energy and $m$, by $(1+u/m)^m\ge1+u$. Use tightness on $(0,\infty)$ and uniform convergence on compact energy intervals, then Scheffé's lemma. In particular the two endpoint profiles are now mixtures of half-Cauchy and half-Gaussian densities. The energy law no longer collapses to a point.

## Checking the constants

Run python3 python/check_critical_zeta.py with python-flint. For $a=0$ the computation evaluates the derivative by integrating $H-1$ below $1/12$ and $H$ above it, with weight $1/z$, then adding $\gamma-\log12$.

* Below $1/12$ put $z=u^2/12$. Use the Taylor bounds of degrees 23 and 24 for both $e^{-z}$ and $\mathbb E e^{-\sqrt2 u\mathcal A}$. The odd lower polynomial decreases because its derivative is minus a positive weighted even Taylor polynomial. Its positivity at one is checked. Multiply the bounds and integrate monomials. The moments come from Janson (6)–(7).
* Next put $z=w^6/12$. Janson (80) gives $H(z)=2\sqrt\pi\, w^3 e^{-z}\sum_j e^{-\alpha_jw^2}$ with Airy zeros $\alpha_j>0$. Integrate the first 180 terms over $1\le w\le3$ in ball arithmetic. Taking half the exponent out of the discarded terms and using the excursion transform bound one gives a normalized error at most $\sqrt8\,e^{-\alpha_{181}/2}$ for $a=1/2,1$. For the derivative multiply this bound by 12 since $1/z\le12$ here.
* Beyond $3^6/12$ the exponential tail alone suffices in all three cases. The certificate checks numerical constants conditional on the formulas, not the limit theorem.

A second run with 180-bit arithmetic, 240 Airy terms and Taylor degrees 29 and 30 agreed with the displayed enclosures. Both runs use the same analytic argument.

## Literature comparison for Lotfi

The search covered arXiv papers, web-indexed journal texts and author copies. I checked selected statements, formulas and introductions. I did not audit every proof or search subscription citation indexes.

* **Odd integer values.** [Ashbaugh, Gesztesy, Hermi, Kirsten, Littlejohn and Tossounian, Theorems 2.8–2.10](https://arxiv.org/pdf/1812.00459) treat the interval by resolvent differentiation, Laurent subtraction and logarithmic formulas. The two endpoint kernels in our earlier note recover the first two constructions at odd powers. [Gesztesy and Kirsten, Sections 2–3](https://arxiv.org/pdf/1712.00928) give a broader operator-theoretic framework. The beta integral itself should receive no novelty claim.
* **Probability and the Riemann zeta function.** [Biane, Pitman and Yor, equations (4)–(5)](https://arxiv.org/pdf/math/9912170) identify the full Mellin transform of the rescaled bridge range with twice the completed xi function. Their discussion near (59) relates the range to the excursion maximum. This is the closest precedent for the interval calculation. It is stronger there, covering complex moments. In our large-dimension limit the variable is constructed from the excursion **area**.
* **Area moments and Airy zeros.** [Janson, equations (6)–(7), (18), (80) and Section 29](https://arxiv.org/pdf/0704.2289) supplies the recurrence, centered maximum identity, Darling–Louchard transform and prior work on negative moments. The Airy zeta function in that discussion sums powers of Airy zeros. Our zeta sum uses the full Dirichlet ball spectrum, including angular multiplicities. The extra exponential in the limiting heat trace is essential to the random ratio $U$.
* **Ball zeta continuation.** [Bordag, Elizalde and Kirsten](https://arxiv.org/pdf/hep-th/9503023) analyze heat coefficients on the $D$-ball using zeta continuation. [Bordag, Geyer, Kirsten and Elizalde](https://arxiv.org/pdf/hep-th/9505157) study determinants for Dirichlet and Robin balls. Their work makes continuation and the use of Bessel spectra familiar. The moving evaluation point $d/2+a$ and a dimension-uniform bound on the subtracted Mellin integrand are the key issues here.
* **Large dimension and geometric optimization.** [Møller](https://arxiv.org/pdf/0709.0067) studies dimensional asymptotics of determinants on round spheres at zero. [Laugesen and Siudeja](https://ems.press/content/serial-article-files/33516) use a shape-dependent normalization for starlike domains. The volume-only comparison here follows from [Luttinger's rearrangement](https://doi.org/10.1063/1.1666363), as recorded in [Geisinger and Weidl, (7)](https://arxiv.org/pdf/0909.1266).

The candidate contribution is the locally uniform limit of the normalized Dirichlet ball zeta function about its moving pole, with its finite part and the random energy mixture for near-maximizing domains. I found no matching statement in these sources. Priority remains open. The derivation uses only the fixed-time Brownian limit in the heat manuscript and its exponential bound. It does not rely on the uniform Airy asymptotic or the commutator paper. It gives no new arithmetic evaluation of an odd Riemann zeta value.
