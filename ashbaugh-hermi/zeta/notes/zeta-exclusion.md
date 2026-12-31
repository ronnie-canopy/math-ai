# Three open affine comparisons

See the [extrema draft](../papers/ball-zeta-integer-values.pdf), final section. Use unit-ball volume. A counterexample at planar order 31 must have first Dirichlet eigenvalue below 5.796, and one at 35 below 5.798. For spatial order 75 the cutoff is 9.87/0.77. None settles the full problem.

The planar proof spends the seventh moment to bound all positive high moments together. In space the proof integrates Yang at three thresholds, leaving a scalar polynomial inequality with a positive allowance only for the first eigenvalue. Run python3 python/check_zeta_exclusion.py with python-flint. Check the sign reversal in space and the use of the second eigenvalue bound before trying to optimize these weights.

The local result uses uniform control of a conformal derivative. Small first eigenvalue deficit alone does not supply that hypothesis. A promising next question is whether the second-trace deficit can be bounded directly by the first eigenvalue deficit uniformly near the ball.
