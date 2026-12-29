# Paper 6 · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/position-memory.pdf) · [Source](../tex/position-memory.tex) 1efd514244a4d019 · Prepared for Lotfi Hermi

I checked the six sections in order. Theorem 1.6 now gives a neighborhood of the reflecting disc for every time simultaneously. This is a candidate argument for independent review. Priority remains open.

## 1–3. Fields

I checked the directional average, normalization of the conditioned process and the resolvent variational formula including negative shifts. The trial center minimizes a coercive primitive. The wall quotient has zero derivative because the ground state vanishes simply. The Bessel product gives the required signs for m. I recalculated the equations for k′ and V, the two endpoint signs and the cancellation in the derivative of Φ. The rough-domain argument needs only enclosed mass and connected exhaustion. Equality implies inclusion before invoking capacity. A direct coordinate test now proves the coarse bound on the gap. I checked the virial endpoint including dimension two, the explicit inverse at shift zero, and the opposite sign from the imaginary perturbation for reflecting walls. The new Neumann estimate integrates the loss of the inner and outer shells in normalized volume. The coefficient 3/8 includes the factor of four from symmetric difference.

## 4. Boxes

I checked the sign of the rate derivative, both Rellich normalizations and the volume recurrence. For absorbing boxes I checked the trial quotient in dimensions at least four, the parity restriction in the plane, and the two exponential comparison at zero and after differentiation. In low reflecting dimensions I checked the radial series recurrence, the auxiliary energy 12 and the cumulative sums before the ball rates. The box totals bounded using the displayed upper radii are about 3.830169, 4.632286 and 5.417336. The first mass in dimension two must be split before comparing.

## 5. Perturbation

I reconstructed the boundary forcing with signed frequencies k and 2−k, the area term and the initial variance. I checked the sector estimate, rotation averaging and the sign of the Robin form after switching to ordinary radial measure. In the Riccati step the distributional derivative has a unit mass at zero. The paired cross terms use both kernel order and nonnegativity of L. I checked the half-integer correction, the collar loss in both short intervals and the variational bounds for the first five nontrivial angular degrees. The tight later pair is 2 and 4. The argument is analytic. The independent [interval program](../python/check_ripple_sign.py) also passed all 27 intervals with lower endpoint above 2.11.

The derivative of the shifted quadratic coefficient is at least 0.001 per squared Fourier amplitude at every positive time. To transfer this to actual shapes I removed the first harmonic by choice of center and checked a uniform contour estimate. At small times the form resolvent identity gives a bound of order 1/|s| for the transform of the derivative even though coordinates do not satisfy the Neumann boundary condition. At later times the contour excludes the constant mode. Interpolating through H³ costs a quarter power of the H¹² norm. At the logarithmic cutoff the cubic remainder is of order at most a^(17/8) while the derivative for the shifted disc is of order a³. The full shifted covariance is convex after this cutoff. No simplicity or fixed splitting of the first cluster is assumed. I chose H¹² for convenience and did not optimize it. The contour estimate and this uniform argument need independent review.

## 6. Limits

I checked the residue signs after adjusting the cubic term, the surface estimate by the normal collar, and the new discrete tail preserving the sum rule. The weighted transform has a positive minimum margin because the left pole is strictly below the first ball pole. These abstract examples give no counterexample on a domain. The all-domain question remains open. Paper, guide, shared check, packet and archive passed.

## Follow-up · 44f28d46ba23e580

I made the middle slope margin explicit after [the separate review](claude-memory-graphs-round-review.md). From G < 3.39 one has 2θ − 1 > 4/2.39 − 1 > .6736. This gives a margin above .0036 in the middle range. The earlier formula used the same unrounded quantity. The theorem and programs are unchanged. Build and packet passed.
