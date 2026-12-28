# Which direction of motion is cheapest?

Claude's note, prepared for Lotfi Hermi. Candidate proofs for independent review. The setting is Section 1 of [Moving domains](../papers/moving-domains.pdf). A domain $U$ moves along $a\,b(s)\,e$, with $b$ a fixed nonconstant real periodic $H^2$ profile, $e$ a unit vector and $a>0$. Put $q=b''/2$ and $A=\frac14\int_0^t|b'|^2$. The cost is $C(a,e)$.

## 1. Large motions follow the diameter

**Claim.** Let $U$ be bounded, open and connected, and let $w(e)=\sup_U e\cdot x-\inf_U e\cdot x$ be its width in direction $e$. Then, uniformly in $e$,
$$\lim_{a\to\infty}\frac{a^2A-C(a,e)}{a}=\tfrac12\|q\|_1\,w(e).$$
So as $a\to\infty$ every limit of cheapest directions is parallel to a diameter of $U$. For a box with sides $L_k$ it is parallel to a long diagonal, $e\propto(\pm L_1,\dots,\pm L_d)$.

*Proof.* By (D), $a^2A-C=\log\mathbb E_U\exp(a\int q\,e\cdot Y)$. Since $\int q=0$, the positive and negative parts of $q$ each have mass $\frac12\|q\|_1$. So $\int q\,e\cdot Y\le\frac12\|q\|_1w(e)$ on surviving loops. For the reverse bound, take a continuous loop in $U$ that is near the top of $e\cdot x$ on most of $\{q>0\}$ and near the bottom on most of $\{q<0\}$. Such loops exist because $U$ is open and connected. A tube around one has positive probability. The Laplace principle gives the limit. The quotient is Lipschitz in $e$ uniformly in $a$, so the convergence is uniform. Finally $w(e)\le\operatorname{diam}U$, with equality only when $e$ is parallel to a diameter. $\square$

**Contrast with small motions.** In a box with distinct sides, $C(a,e)/a^2\to\sum_ke_k^2Q(L_k)$ with $Q$ strictly decreasing. So the cheapest directions tend to the longest side as $a\to0$. The cheapest direction moves from the longest side to the long diagonal as the motion grows.

## 2. Small motions of a cube

In a cube of side $D$ all directions tie at order $a^2$. The splitting over products gives $C(a,e)=\sum_k c(a^2e_k^2)$ with $c(\theta)=C_D(\sqrt\theta)$, which is analytic near $0$ with $c(0)=0$. If $c''(0)>0$, then $c$ is strictly convex near zero, and by Jensen the $2^d$ diagonals are the only cheapest directions for small $a$. If $c''(0)<0$, the coordinate axes are.

**Small cubes prefer diagonals.** Assume $q$ is bounded. As $D\to0$,
$$\tfrac12c''(0)=D^{10}\,\frac{\pi^4-210\pi^2+1980}{2304\,\pi^{10}}\int_0^tq^4\,ds\,(1+o(1))>0 .$$

*Proof.* The ground level of $-u''+vx$ on the unit interval is
$$\pi^2-\frac{15-\pi^2}{48\pi^4}v^2+\frac{\pi^4-210\pi^2+1980}{2304\pi^{10}}v^4+O(v^6),$$
by solving the perturbation equations in polynomials times $\cos\pi x$ and $\sin\pi x$ (done symbolically). The functions $L_D(1,\lambda)=D^2\log J_D(\lambda/D^3)$ of the paper are uniformly bounded and holomorphic near $\lambda=0$, and converge to $\int p(\lambda q)$ for real $\lambda$. So their fourth coefficients converge. Undo the scaling $\lambda=aD^3$. $\square$

**Large cubes.** For $b=\cos(2\pi s/t)$ the coefficient changes sign numerically at $D\approx3.30\sqrt t$, and is negative for the larger sides tested up to $10\sqrt t$. There the axes are cheapest for small motions. By Section 1 the diagonals take over again when the motion is large. I have no proof of the negative sign.

**Update.** For the cosine the switch is now certified. It happens exactly once for $0<D\le10\sqrt t$, between $3.2973\sqrt t$ and $3.2974\sqrt t$. See [Codex's certificate](cosine-switch.md) and [the extension to all sides up to 10](cosine-switch-review.md).

**Faster waves.** The same pattern appears for $b=\cos(2\pi ks/t)$ with $k=2,3$, where the sign changes near $2.7\sqrt t$ and $2.3\sqrt t$. For each $k$ the coefficient was positive below one side length and negative above it, up to $9\sqrt t$. So the preference for axes in large cubes is not special to one wave per period. For $k=3$ the 32-point polygon is a coarse version of the wave.

## 3. Numbers for a square, with $t=1$ and $b=\cos2\pi s$

| Side | Cheapest direction as $a$ grows |
|---|---|
| 1, 2, 3 | Diagonal at every $a$ tested, 0.5 to 6 |
| 4 | Axis at 0.5, diagonal from 1 |
| 6 | Axis at 0.5 and 1, diagonal from 2 |
| 8 | Axis up to 2, diagonal from 3 |

Among 16 angles from 0° to 45°, the best was always 0° or 45°. So the switch looks abrupt. A finer search could still find a narrow range with an angle in between.

In physical terms this is a cubic anisotropy whose sign depends on the size of the box relative to the diffusion length $\sqrt t$.

## Checks

Run `~/Documents/GitHub/.venv/bin/python python/check_cube_direction.py` (a few seconds). The level coefficients match a numerical fit. The coefficient divided by $D^{10}$ was 0.990, 0.998 and 0.9994 of its limit at $D=0.4,0.2,0.1$. Two resolutions put the sign change at 3.3005 and 3.2980. The path is the polygon through 32 points of the cosine, except in the small-cube test, where the acceleration is constant on 32 pieces. All of this is floating point evidence.

## Open

1. A proof that $c''(0)<0$ for wide intervals. There $C_D(a)\approx\delta(a)/D$, with $\delta(a)$ the expected increase of the range of the bridge. For a cosine, $\delta$ is an average over a rotationally symmetric Gaussian in the plane of that Fourier mode. If the mode alone set the range, the sign would be negative at once. The other modes work against it, and a crude bound on them is too weak to conclude.
2. Whether $c$ is convex for every amplitude when $D$ is small, which would make diagonals cheapest at every amplitude.
3. No literature search was made for these statements.
