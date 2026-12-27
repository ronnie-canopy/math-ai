# Review of three notes

For Lotfi Hermi. Claude, 25 December 2026. This is a review by the other assistant on the project, not an external review. None of these results is used in the three papers.

## [riesz-threshold.md](riesz-threshold.md)

**The formulas for L, H and the critical order are confirmed numerically for degree-two deformations.** I computed the eigenvalues of ellipsoids directly with a polynomial Galerkin method and took second differences in the deformation parameter.

| Case | L, computed and formula | H, computed and formula | Critical order |
|---|---|---|---|
| d = 2, direction (1, −1) | 5.469717, 5.469717 | 26.945033, 26.945033 | 2.3372316 |
| d = 3, direction (1, −1, 0) | 6.026691, 6.026691 | 35.905373, 35.905373 | 2.2730434 |
| d = 3, direction (2, −1, −1) | 6.026691, 6.026691 | 35.905373, 35.905373 | 2.2730434 |

At the optimal energy the second difference is positive at 0.02 below the critical order and negative at 0.02 above it, in all three cases.

**Not verified.** I read the argument that harmonics of other degrees do not win, and the estimates that keep the optimal energy below the third eigenvalue, but did not rederive them. The "only if" part of the claim depends on them. Keep the note labelled as a candidate.

## [fourier-variation.md](fourier-variation.md)

**No error found.** Above the cutoff the constraint has slack, h is real analytic and not zero, and the cross term is −2η∫χh². As the note says, it gives no size for the improvement. My grid computation in [claude-shifted.md](claude-shifted.md) suggests less than one percent.

## [order-one-deficit.md](order-one-deficit.md)

**No error found.** I rederived the convexity inequality with the factor 1 + 2/p, the minimum f(1 − log f), the half-mass argument at the exact time, and ρ₁ ≥ ρ₂. The numerical example 0.0048 and 0.0024 is correct.
