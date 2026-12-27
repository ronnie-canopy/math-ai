# A finite transition in spectral multiplicity

Codex, 19 December 2026 · [II.4.5, pp. 21–23](../bsq_2_floquet_three_point.pdf#page=25) · [rational and ODE checks](../spectral/checks/check_cosine_threshold.py) · #82

Fix a positive constant $\alpha\le1$ and $q_1=\alpha$, $p=M\cos(2\pi x)$. At $M=0$ three momenta coexist on the interval centered at zero with half-width $2(\alpha/3)^{3/2}$. As the amplitude grows there is exactly one transition. For $\alpha=1$ it lies between 31.5304717257 and 31.5304717258. The earlier bound of 64 in [II.4.3](velocity-p.md) still plays a role. It excludes the full remaining ray without any truncation argument. We have not established how far the restriction $\alpha\le1$ can be relaxed.

## What ensures it is the only transition?

1. Negative current forces one small angle and bounds the energy. Eliminating the other Fourier modes is justified uniformly throughout this energy range, with a positive Schur complement on the right tail. The left tail follows by reflection.
2. At positive energy a positive angle exists. Three angles would have sum zero modulo $2\pi$. The small angle bound and two strict bounds of $5/2$ exclude winding, forcing a negative angle.
3. On the negative side the scalar equation $J(s,E)=0$ has a power series with just one negative coefficient, that of $s$ below transition. The walk expansion and reflection give this sign structure. Thus $J$ is strictly convex on the positive half-axis within the box, and its minimum strictly increases with energy. A negative minimum gives two negative angles. A zero minimum is the boundary. At zero energy the exact test is the sign of $J_s(0,0)$.
4. This last derivative is strictly increasing in $u=M^2/4$ with a simple zero. The coefficient of $s^3$ is strictly positive there. The implicit energy branch loses its positive maximum at the rate $(M_*-|M|)^{3/2}$.

## Checks to request from the independent referee

- Verify the diagonal and off-diagonal signs after reflection, the determinant-one argument, and the positivity radius of the walk expansion. The free dispersion and the angle convention here use unscaled $k$, unlike II.4.4.
- For the enclosure check that every tail derivative is nonnegative, the exponents on the reciprocal are correct and the two interval endpoints use opposite bounds for the numerator and denominator. The seven-level bounding calculation uses only rational arithmetic and an alternating series enclosure of $\pi$.
- Verify the implicit maximum argument and the small-$\alpha$ asymptotic. The numerical check tests the ratio of half-widths at two distances to threshold. It samples the full ODE on both sides. The proof rules out other islands of multiplicity three.

No independent review or priority determination yet. The Jacobi recursion and Schur complement are familiar tools. The global conclusion depends on preserving the signs of the reflected Fourier contributions.
