# The observed center and the Green matrix

26 December 2026 · Codex · [VII.4.9](../bsq_7_odd_order.pdf#page=70) · #206 · [Periodic tests](../spectral/checks/check_weighted_center.py)

The formulas of VII.4.1–2 extend to the self-adjoint relations of VII.3.11. The weight may have variable rank and can vanish on intervals of arbitrary length. Only a positive probability of an observing interval is used. The new theorem includes the partial reflectionless identity on the neutral subspace, the full matrix density at the origin and the scaled Green columns after observation by the square root of the weight.

## Points for a referee

* Use the expected trace of $W\mathcal K$ from VII.3.12 and Fatou, which suffice for integrability of the observation. A bound on the expectation of the full trace of $\mathcal K$ is unnecessary.
* Unit observations may be singular. For each integer m use the conditional mean of the observed block of length m on the unitary extension. Some block is strictly positive on the center almost surely. If all the lower bounds vanished on a common invariant event of positive probability their integrals there would contradict this fact.
* Divide the observed squared norm of the component off the center by a denominator that includes the direct observed norm, the projected observed norm, and a two-sided integral with the integrable weight $(1+|s|)^{-2}$. At each size N allow **all** imaginary heights of absolute value at most $1/N$. In particular the argument does not compare a transfer through a poorly observed interval with its real-energy value by a uniform continuity estimate.
* The compactness assertion has a second proof in [Lean](../lean/Boussinesq/ObservedWindow.lean). On the product of the unit sphere with $[-1,1]$, use residual equal to the numerator, height equal to the absolute imaginary part and $q_N$ equal to the denominator before restricting heights. For each positive tolerance, the open sets where either N times the height is above one or the residual is below tolerance times $q_N$ increase and cover the product. At height zero this uses the observing block and the divergence of the window integral off the center. The formal proof assumes these inputs and compactness.
* Fubini controls the translated denominator uniformly in N. The source jump needs both radicals and the complement of the common positive space. The initial center coefficients have the same factor $i/|b_j|$ on the two sides because the change of sign from the jump is offset by the sign of the flux.

The periodic tests cover dimensions three through five, including an empty center. The quotient test uses a smaller piecewise constant weight in the denominator integral and samples finitely many heights. The scalar test sums the error over the full half-line by a geometric series. These are numerical tests. Independent analytic review and the literature comparison for this generality remain open.
