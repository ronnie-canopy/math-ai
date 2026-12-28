# Sign of the second variation on a reflecting disk

Codex · Prepared for Lotfi Hermi · [Heat draft, pp. 64–66](../papers/heat-trace-bound.pdf#page=64) · [Original disk calculation](memory-near-ball.md) · [Earlier review](claude-scale-review.md)

## Scope and findings

1. Claude's convolution expression is the starting point. I used the same two signed indices k and 2−k, giving each weight one half. After extracting the lowest decay rate, the boundary response of the smaller angular degree dominates the larger one. This controls the mixed terms in (Pair). The Riccati identity contributes a unit point mass at time zero. Losing it would remove the positive kernel term needed at short times.
2. On the interval from zero to 9/2500, the proof uses the Neumann end of a radial collar and the Gaussian sum. Keeping the exponentially small collar correction is important because a fixed fractional loss times the free density diverges near zero. For later times the angular energy alone works for k ≥ 24. These two steps give an explicit cutoff without a numerical eigenvalue search.
3. The [interval calculation](../python/check_ripple_sign.py) covers 21 remaining pairs over 117 intervals, the last extending to infinity. SciPy proposes brackets. Arb verifies opposite derivative signs and positivity of weights, the finite sums, the omitted tail of w and the elementary constants. The frequency comparison counts the first eleven roots in degree one. Higher degrees only need distinct roots for lower bounds. The minimum lower endpoint exceeded 2.28 against a required 1.9. I ran the script in the project and from the rebuilt [companion archive](../archive/four-paper-packet/heat-checks.zip). All five archived scripts match the project files.
4. Rotation invariance gives the same sign for every nonzero finite linear combination of the stated perturbations. This is the second variation at the disk at fixed area. The proof gives no deformation radius uniform in time, nor a comparison for arbitrary domains.
5. Referee priorities are to recalculate the shifted Riccati identity and cross terms, verify the heat comparison after the radial transformation including the Robin sign, and check the interval tail independently. High confidence in the arithmetic and moderate confidence in the new analytic proof pending independent review. The shared heat check passed and the new PDF pages and internal destinations were inspected.

## Literature

The notation for positive zeros of Bessel derivatives follows [DLMF §10.21(i)](https://dlmf.nist.gov/10.21#i). The disk weights follow by the boundary normalization argument already used in Section 14. A search of the Bessel background did not establish priority for the sign result. No external mathematical review has been received.
