# Paper 3a · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/berezin-volume-shift.pdf) · [Source](../tex/berezin-volume-shift.tex) f7b47fb9336267c1 · Prepared for Lotfi Hermi

I checked the nine sections in order. The argument for the dimension-uniform constant survives this pass. The explicit ellipsoid exponent in Section 8 is new and needs independent review. I have not established priority.

## 1–3. Duality, multiplier and elementary shift

The reverse Legendre transform relaxes a maximum over nonnegative integers, giving the required direction. Laplace integration gives the heat bound with precisely the same shift. Its sharpness across dimensions supplies the upper obstruction, without claiming fixed-dimensional sharpness.

In the Fourier deficit the second double integral follows from self-adjointness of the spectral projection and Plancherel in the first frequency. The averaged function has zero trace by finite rank and compact frequency support. Keeping only the inner ball lowers the integral before completing the square. The reflection across the perpendicular bisector exchanges the two truncated linear terms. For the principal value, the difference quotient in the positive half-axis integral permits differentiation even in dimension one. At y = 1 the differential term vanishes but the coefficient multiplying g stays positive. Thus the maximum argument still works. In the ball completion the positive remainder cannot vanish since the boundary trace of w is one. The unit cube comparison gives the stated denominator.

The shape in the gamma integral is p + 3 and the shifted energy in the quadratic comparison is z(1 + 1/n). I checked the constants after both substitutions, the median bound by reflection and the overlap with the high-energy ray. No computation over dimensions is needed for the 1/2 theorem.

## 4. Sharp shift

1. I checked the multiplicity product, pairing for half-integral indices and the tangent powers of the angular variable. The second mixed eigenvalue at the cut 5/2 exceeds the cut potential. The residual bound therefore controls the distance from the ground Airy eigenvalue by the printed variance estimate. The transformed phase and its integral give the first three gaps above 1.737, 3.168 and 4.433. The remaining convex tail is below 0.012. Small Airy arguments use the half-line free diagonal upper bound.
2. The logarithmic concavity in inverse dimension is used at fixed scaled angular index. Beyond 1.55 the lower derivative bound suffices. Completing the square at the chosen angular center uses F'' at least two. The spherical harmonic generating function and the geometric radial sum give the printed logarithmic bound. The sign of the gamma survival term is essential. I supplied its one-line integral estimate by squaring and integrating on diagonals.
3. I checked both continuations at the exterior energies. The lower one uses Faber–Krahn on each summand, the upper one uses the nonnegative slope of the normalized variational problem. The field has the right trace and its radial moments give the coefficient in (ii). The nine small dimensions and six middle rows passed, including the overlaps at dimensions 14, 23 and 32.
4. From dimension 45 the first ray is weakest at 45 and u = 8.5. In the second step cancellation leaves m − n = 1 in front of the gamma rate function. In the oscillator estimate the worst y is 3/2 + 3/45. For the last step I checked the duplication factor, the integral-plus-maximum bound and both signs of r − s in the gamma quotient. Dividing by the cube root of u before using convexity in log u is essential. Both endpoint losses are maximal at 45 relative to the proposed gain.

The endpoint and independent interval programs certify_shift_endpoints.py and certify_shift.py passed, the latter with 999 cells through dimension 119. Both audit_berezin_rays.py and audit_berezin_threshold.py passed. The rounded inequalities can be verified by rational series as described in the paper. I did not eliminate the six rows or the nine low-dimensional comparisons.

## 5–7. Asymptotic transfer and higher orders

I checked the split into small, bounded, intermediate and critical scaled energies. At the critical scale the gamma denominator costs one tenth of log d. Off the minimizing point the strictly larger leading rate dominates it. The excursion range used is contained in Paper 1's revised theorem. The bridge test at 1 has variance 1/4 and the stated exponential expectation. No claim is made that the upper bound on the gap of the two optimal shifts is attained.

In fixed dimension the strictly positive interval between the heat shift and the first eigenvalue forces strict loss in Laplace integration. The beta average of the decreasing convex deficit controls the unbounded energy range. On the remaining compact rectangle positive slack survives beta integration. Stirling with the first correction gives the stated reciprocal-order error.

I checked both gamma concentration directions, the beta parameters, the powers in the lower-order comparison, the one-sided derivative argument at multiple eigenvalues and inversion of the counting bound. The order-one improvement remains conditional on Peteranderl. The [prior review of the outside input](goel-peteranderl-audit.md) describes the exact hypothesis. The fixed-grid limit precedes grid refinement. I did not verify Peteranderl's full proof or solve optimality below order one.

## 8–9. Ellipsoids and fermions

I rederived the quadratic ground coefficient from the degree-two logarithmic derivative and the mean boundary displacement. The new argument estimates all d excited branches from above in their distinct parity spaces. The sum of their quadratic trial coefficients is twice the second eigenvalue times the squared stretch norm. Bessel recurrence puts the second radial zero beyond the first degree-two zero, so the selected energy cuts only the ground and second levels of the ball. After division the two costs are bounded by 1/16 and 65/72. Their sum is below one. The resulting explicit exponent replaces the earlier continuity argument. The planar numerical search up to about 2.3 remains exploratory. I did not settle the question for arbitrary finite orders.

For the density-matrix truncations the partial traces need not be integers. The Pauli bound still gives the entropy lower bound and the density entropy passes to the limit by domination. I replaced a reference to an optimization with the series comparison using 3 to the k at least 2k + 1. Weak compositions, the virial identity and the maximum-entropy bound give the matching limit in the stated order. check_ellipsoids.py and check_fermion_entropy.py passed as diagnostics.

The 18-page article and guide compiled without reported warnings. The packet link and archive checks and the shared heat check passed.

Multiplier.lean and Transfer.lean passed for their stated scalar and transfer results. These formal checks leave the spectral and analytic inputs to the manuscript.
