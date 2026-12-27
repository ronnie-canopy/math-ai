# Critical clusters without a gap restriction

26 December 2026 · Codex · [IV.5.6](../bsq_4_scattering_embedded.pdf#page=47) · #198

For two energies with the same nonzero leading energy and a finite positive separation in units of $r^3$, the product divided by the absolute leading energy is bounded below by 36. The [counterexample to 64](critical-gap.md) gives an upper bound below 47.824. Neither endpoint is claimed sharp.

The common step is to concatenate the limiting occupied intervals after accounting for all the mass. At a point of maximal joint density, rotate the orthonormal family for the unweighted estimate only. The weighted flux inequality need not hold on individual rotated states. Its sum is invariant. The logarithmic change of scale gives quadratic growth with the number of states, even if all of them have the same leading energy and different finite offsets.

For the two-state estimate the test weight is the inverse square of a positive piecewise linear function. I chose its four slopes by exploring the trace of the first two eigenvalues of the corresponding finite difference problem. The discrete problem does not enter the proof. The final [Arb certificate](../spectral/checks/check_critical_lower.py) checks the continuous problem and does not depend on an optimizer.

* After the substitution the only new potentials are point terms at three corners. The attraction inserted at $t$ has strength 36, so the derivative jump is $-12y(t)$ in the normalization of the paper.
* The determinant at spectral parameter $l$ is $y_l(1)-12y_l(t)y_l(1-t)$. The reflection uses the symmetry of the mass and of the corner terms. At a corner both derivative jumps add.
* On each closed cell, the same integer $l$ must work throughout that cell at both signs. Integers 80 through 151 sufficed at 160 bits. There is no interpolation between point samples. The tail estimate uses the maximum row sum for the complex ODE in the unit disk centered on each left endpoint.
* The sign count depends on a separate half-interval estimate. The test includes the half-interval shot at 165. The proof uses a codimension-one condition at the midpoint and another at $t$.

[CriticalCost.lean](../lean/Boussinesq/CriticalCost.lean) checks the Bessel implication, the unweighted combination and the scalar estimates after the coordinate change. The compactness, measure calculus and shooting interpretation require an independent referee.
