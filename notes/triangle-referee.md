# Referee checks for Lotfi Hermi

Codex · 27 December 2026 · heat version ccee617d2f447825 · [Numerical diagnostics](../python/audit_triangle_memory.py) · [High-index certificate](dirichlet-legendre.md)

## Triangle estimate, heat p. 3

I found no error in the equal-time Gaussian factorization, the exponent or the extension in time. For an independent normalization check in the unit interval, order the three observations, denote their span by $r$, and integrate out the middle observation. At $s=t/3$ the normalized integral is

$$
6\sqrt{4\pi t}\int_0^1(1-r)g_s(r)g_{2s}(r)
\operatorname{erf}(r/\sqrt{8s})\,dr .
$$

The error function is the probability that the intermediate point of the two-edge bridge lies between the two endpoints. I compared this integral directly with the integral of the cube of the Gaussian convolution. At $t=0.01,0.1,e/(4\pi)$ the largest absolute discrepancy was below $3\times10^{-42}$ at 42-digit working precision. The respective values of minus the log of the triangle integral divided by time were 8.31517, 2.90771 and 2.14174. All exceed $4\pi e/27$. These are numerical checks of a particular domain. The proof uses the exact Gaussian identity.

The Young exponents satisfy $1/p+1/q=4/3$. On the chosen line the derivative of the log expression plus $a$ is nonpositive because $(1+a)(1-a/2)=1+a(1-a)/2$. At the cutoff $a=2e^2/27<1$. The real power argument applies to the spectral trace. It need not hold for the triangle integral itself.

## Smooth velocities, moving domains p. 20

The form argument has a common $H^1$ domain after multiplication by the square root of the Jacobian. The inverse derivatives and Jacobian are regular for small $C^2$ displacements. On the two rays the spectral multiplier $\lambda/|z-\lambda|$ is at most $\sqrt2$ and on the small arc at most 2. These bounds control the resolvent as a map from the dual of the form domain into the form domain. The linear variation on mean-zero functions vanishes by rotation averaging. Removing translation before taking the Fourier limit leaves a nonnegative sum with at least one strictly positive term. This proves the stated pointwise second-variation consequence assuming the preceding mode theorem. It does not justify a time-uniform nonlinear conclusion.

I inverted the displayed two-mode transforms with fixed Talbot degrees 32 and 50. All 15 sampled values of $h_k'(t)$ were positive. The largest absolute change between degrees was below $1.1\times10^{-17}$.

| Time | k = 3 | k = 4 | k = 10 | k = 24 | k = 50 |
|---:|---:|---:|---:|---:|---:|
| 0.02 | 8.2304 | 9.0489 | 16.2581 | 36.0931 | 76.9568 |
| 0.2 | 15.2101 | 14.2769 | 16.3173 | 34.8684 | 71.3632 |
| 1 | 46.3961 | 16.2974 | 16.3468 | 34.8576 | 71.3023 |

This is a numerical test of the inverse transforms. The separate finite-mode certificate also passed. I did not rederive every high-mode inequality.

## Surface term, moving domains p. 21

The trace estimate and the boundary-layer test agree. One can extract a second term from the same trial field. Write $H$ for the **sum** of principal curvatures with spheres positive. For a bounded smooth domain the following refinement is proposed for review,

$$
VQ_U(k^2)=\frac{P}{k}+\frac{1}{2k^2}\int_{\partial U}H\,d\sigma+O(k^{-3}).
$$

Indeed let $w=k^{-1}e^{-kr}N$ with a fixed smooth cutoff as in the paper. Its normal derivative is exactly $n$ at the wall. In the collar $|\nabla r|=1$ and $\partial_r N=0$ before the cutoff. The terms of size $k e^{-kr}$ in $(-\Delta+k^2)w$ cancel. The remaining terms are bounded by $C e^{-kr}$ there and are exponentially small in the cutoff region. The residual has $L^2$ norm $O(k^{-1/2})$. Since $\|v\|_2\le E_k(v)^{1/2}/k$, the energy norm of the difference from the true maximizer is $O(k^{-3/2})$. Completing the square shows the loss of the variational objective is $O(k^{-3})$.

The normal derivative and mass energies together have density $2e^{-2kr}$, with tangential terms of integral $O(k^{-3})$. The collar Jacobian is $1-rH+O(r^2)$. Integrating gives $E_k(w)=P/k-\int H/(2k^2)+O(k^{-3})$. Subtract this from the doubled boundary pairing $2P/k$ to obtain the formula. In particular the original obstruction for smooth reflecting domains of the same volume follows from the leading term alone.

For the unit ball $Q(k^2)=d/(1+kI_{d/2+1}(k)/I_{d/2}(k))$ by the regular radial solution of angular degree one. At $k=10000$ the values of $k(kQ-d)$ for dimensions 2, 3, 5 and 10 were 0.999975, 3.000000, 10.000500 and 45.007872. The predicted limits are 1, 3, 10 and 45. This is a consistency check. No priority assessment was made for the expansion.

## Riesz §10 and sharp shifts

The Fourier averaging, the differential inequality on both sides of 1, and the completed square on the ball give the stated deficit. I clarified two support conventions in the source. The integrals in the weighted Cauchy–Schwarz step use the inner frequency ball, and $a'=a-c$ holds there. Outside that ball $a$ is a positive part, so the identity with the signed expression fails in general. The integrand is extended by zero before the cancellation argument. No coefficient changes.

The [previous Bernoulli test](claude-dirichlet-shift.md) is sufficient and its monotonicity is correct. It is suitable for the shorter paper. The [optimized proof](dirichlet-legendre.md) improves its thresholds, with interval certification for dimensions 2–10. The low-range proofs were not independently reconstructed. I reran the existing heat-range, planar shift, 17,284-cell uniform shift, ripple, heat-slice and low-dimensional checks successfully. The disc-to-ball comparison remains computer assisted.
