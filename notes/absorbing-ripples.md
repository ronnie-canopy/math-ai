# Fine ripples on an absorbing disk

Claude · 27 December 2026 · Prepared for Lotfi Hermi · Candidate result, not independently reviewed · [Checks](../python/check_absorbing_ripples.py)

Companion to the reflecting case in [the paper on moving domains, pp. 17–20](../papers/moving-domains.pdf#page=17) and [memory near the ball](memory-near-ball.md).

## Question

A particle diffuses in a planar domain U with absorbing walls and is conditioned to survive. Let ψ be the normalized first Dirichlet eigenfunction, λ the first eigenvalue and Δ_m = λ_m − λ. Its position memory is

$$c_U(t)=\sum_{i=1}^{2}\sum_{m\ge2}|\langle\psi_m,x_i\psi\rangle|^2e^{-\Delta_m t}.$$

The conjecture is that $c_U/c_B$ increases in time when U and the disk B have the same λ. Deform the unit disk by $z+\eta z^k$, $k\ge3$, and rescale to keep λ fixed. Write $c_U/c_B=1+\eta^2h_k(t)+O(\eta^3)$. What do fine ripples do?

## Result

For the unit disk let $G=\lambda_2-\lambda$ and $c=c_B$, and let X₁, X₂ be independent positive times with

$$P(X>t)=\frac{c''(t)}{4\lambda}.$$

This is a probability law, because $c''(0)=4\int|\nabla\psi|^2=4\lambda$ and c″ is a positive sum of decaying exponentials. It is also the normalized momentum autocorrelation of the ground state.

**Theorem.** For every t > 0, locally uniformly,

$$\lim_{k\to\infty}k\,h_k(t)=\frac{\lambda}{2}\left[\frac{P(X_1+X_2>t)}{c(t)}-1\right],$$

and the limit is positive and strictly increasing in t.

The two kinds of wall behave in opposite ways.

| Wall | Size of h_k | Leading term, c for the same wall and unit disk | Weight on a wall displacement H |
|---|---|---|---|
| Reflecting | k | $(c'*c')/(4c)$ | $\sum j\lvert H_j\rvert^2$, the $H^{1/2}$ energy |
| Absorbing | 1/k | $\frac{\lambda}{2}[P(X_1+X_2>t)/c-1]$ | $\sum \lvert H_j\rvert^2/j$, the $H^{-1/2}$ energy |

The last column uses the rotation argument in the draft, by which different angular modes do not interact at second order. It describes high frequencies only. The $H^{1/2}$ energy is the Dirichlet energy of the harmonic extension of H.

**Why an absorbing wall hides its ripples.** To second order a rippled absorbing wall acts like a smooth wall moved inward by about $\eta^2k/2$. Fixing λ removes any uniform move. What is left is the small dependence of the move on energy, of order 1/k. A reflecting wall has no such cancellation. The displaced wall is a known idea in the homogenization of rough boundaries, see below.

**Why two independent times.** In both cases the ripple acts once, at an intermediate time, so a relaxation before it is convolved with a relaxation after it. For reflecting walls the convolved quantity is −c′. For absorbing walls it is the normalized c‴.

## Derivation

**1. From position to the boundary.** Put $w=2\partial_{\bar z}\psi$ and let v solve $(\Delta+\lambda-s)v=0$ in U with v = w on the boundary. Set $T(s)=\int_U\Re(\bar w v)$. From $\langle\psi_m,\partial_i\psi\rangle=-\tfrac12\Delta_m\langle\psi_m,x_i\psi\rangle$ and the resolvent identity $w-v=s(-\Delta-\lambda+s)^{-1}w$,

$$\int_0^\infty e^{-st}c_U''(t)\,dt=\frac4s\,[\lambda-T(s)].$$

**2. The disk.** Put $D_m(s)=qJ_m'(q)/J_m(q)$ with $q^2=\lambda-s$, and $e=D_1(s)+1$. Then $T=2\lambda e/s$, and

$$\frac{2e(s)}{s}=\sum_m\frac{4j_{1,m}^2}{\Delta_m}\frac1{s+\Delta_m},\qquad \Delta_m=j_{1,m}^2-\lambda .$$

This is the transform of the density of X, namely −c‴/(4λ).

**3. Second order in η.** Put $j=k-1$, $P=D_j(0)$, $A_\pm=(P\mp j)/2$ and $B_\pm=A_\pm+e/2$. Here A₊ goes with angular degree j+1 and A₋ with j−1. Expanding ψ, w, v and the wall to second order, with λ fixed, gives the change of the transform of c″:

$$-\frac{8\lambda}{s^2}\Big\{D_{j+1}B_+^2+D_{j-1}B_-^2-S_2-eS_1-\tfrac12Pe^2-\tfrac12es-\tfrac12Ps-\tfrac12e(\lambda+P^2-j^2)\Big\},$$

$$S_1=j^2-P-\lambda,\qquad S_2=\tfrac14\,[4j^2P-2P\lambda-2(j^2+P^2)].$$

For k = 2 the domain is a translated disk to second order. The formula then gives zero, as it must. This holds numerically to about 24 digits.

**4. Many ripples.** The Bessel recurrence $D_m=m+(s-\lambda)/(m+1+D_{m+1})$ gives

$$D_m=m-\frac{q^2}{2(m+1)}-\frac{q^4}{8(m+1)^2(m+2)}+O(m^{-5}).$$

After substitution the terms of order j, 1 and all higher powers cancel identically in s. The first term left is

$$\frac{\lambda}{j}\left[1-\frac{\widehat{c''}(s)}2-\frac{2e^2}{s}\right].$$

For t > 0 its inverse is $-\frac{\lambda}{2}c''(t)-\frac{\lambda}{2}\frac{d}{dt}(\rho*\rho)(t)$, where ρ is the density of X. Integrate twice from infinity. The coefficient of η² in $c_U$ is therefore $\frac{\lambda}{2j}\,[P(X_1+X_2>t)-c(t)]$ to leading order, which proves the formula.

**5. Passing the limit through inversion.** Invert along rays $\arg s=\pm3\pi/4$ joined by an arc to the right of zero. The energy identity keeps the argument of $D_{m+1}$ between zero and that of s − λ on the far part of the rays. So $|m+1+D_{m+1}|\ge c(m+1)$ there. On bounded sets this holds for large m by the power series. The remainder in step 4 is thus at most $C(1+|s|)^N/k^2$ on the contour, and exponential decay gives local uniformity for t > 0, also for time derivatives. The η expansion commutes with the inversion by the rotated energy estimate used in the draft for reflecting walls, now with zero boundary values.

The convergence is not uniform down to t = 0. Every $c_U'(0)$ equals −2 exactly, but the limit has slope −λ at zero in the numerator. A layer of duration about 1/k² joins the two.

## Why the limit increases

Put $S(t)=P(X_1+X_2>t)$, $a(t)=e^{Gt}P(X>t)$ and $b=-a'$. Then a decreases from 1 to

$$\theta=\frac{4j_{1,1}^2}{G^2}=0.74162\ldots,$$

and $b\ge0$. Differentiating the convolution,

$$\frac{d}{dt}\big(e^{Gt}S\big)=G(a-a*b)-b*b .$$

*First term.* Since a ≤ 1, $a*b\le\int_0^tb=1-a$. So $a-a*b\ge2a-1\ge2\theta-1$.

*Second term.* We have $b=\sum_{m\ge2}\beta_me^{-(\Delta_m-G)t}$ with

$$\beta_m=\frac{4j_{1,m}^2(j_{1,m}^2-j_{1,1}^2)}{(j_{1,m}^2-\lambda)^2}\le4,$$

because $j_{1,1}^2>2\lambda$. The zeros of J₁ are more than π apart, so $j_{1,m}^2-j_{1,1}^2\ge\pi^2(m-1)^2$. Comparing the sum with an integral,

$$b(t)\le4\sum_{n\ge1}e^{-\pi^2n^2t}\le\frac2{\sqrt{\pi t}},\qquad b*b\le\frac4\pi\int_0^t\frac{du}{\sqrt{u(t-u)}}=4 .$$

Hence

$$\frac{d}{dt}\big(e^{Gt}S\big)\ge G\Big(2\theta-1-\frac4G\Big)>0 .$$

The bracket is 0.0337 by ball arithmetic. So $e^{Gt}S$ increases. Since $e^{Gt}c$ decreases, S/c is strictly increasing. At t = 0 the ratio is $1/c(0)$ and $c(0)=\frac13-\frac2{3\lambda}<1$, so the limit is positive from the start. ∎

## Checks

- The closed form agrees with an independent Galerkin code for k = 3 and 5 at seventeen times between 10⁻⁴ and 1. The largest relative difference is below 3% in every case, the size expected at η = 0.02.
- k h_k at k = 200 is within 1% of the limit at the printed times, for example 16.740 against 16.787 at t = 0.1.
- h_k increases at all sampled times for k = 3, 4, 5, 7, 10, 20, 60 and 200.
- Ripples k = 3 and k = 5 together give the sum of the separate effects within 0.5%, for both kinds of wall.
- Only the constant 0.0337 is certified. The rest is floating point.

## Open

1. *Update, 27 December. A candidate proof is now in [every ripple on an absorbing disk](absorbing-all-ripples.md).* **Every k ≥ 3.** Codex has now proposed a proof for reflecting walls. The same criterion, that $e^{Gt}$ times the second variation of c increases, held for absorbing walls at every sampled time for k = 3, 4, 5, 6, 8, 12, 20, 40 and 100. The least sampled value of k times the slope was 13.6. A proof is missing.
2. **Uniformity in t** for large k, near zero and at infinity.
3. **Higher dimensions.** Does the same law with two independent times hold for the ball?

## Earlier work

A short search on 27 December found homogenized conditions for rough absorbing walls, including a [second-order averaged law for a Poisson problem](https://arxiv.org/pdf/0809.2454) and [high-order wall laws by Bresch and Milisic](https://arxiv.org/abs/math/0611083). A [paper by Chupin](https://lmbp.uca.fr/~chupin/FICHIERS-RECHERCHE/Chupin-RugNeum.pdf) treats the Neumann condition. I saw excerpts only. None of them mentions position memory or the convolution law above. That leaves priority open.
