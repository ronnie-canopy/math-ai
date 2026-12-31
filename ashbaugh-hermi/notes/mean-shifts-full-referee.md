# Paper 3b · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/eigenvalue-mean-shifts.pdf) · [Source](../tex/eigenvalue-mean-shifts.tex) 8245274db1b595c7 · Prepared for Lotfi Hermi

The proof of the sharp shift in dimensions two through five passed this review. I replaced the dimensional sweep for the separate failure theorem with eight explicit endpoint comparisons. A second reader should check the derivative estimates for the new lower envelope.

## Large indices and interpolation

I checked the factors of the ball volume, including both occurrences of the unit ball volume in P at the chosen scale. The trial energy is the proposed shift plus the Weyl term. Retaining the whole power and using the logarithmic derivatives is stronger than the Bernoulli criterion. The eight-term alternating Bessel tests give upper bounds on the first zero even without first locating that zero. The four starting indices are 11, 40, 155 and 630.

The heat-trace comparison uses convex order, followed by monotonicity of the normalized second Riesz mean at the switching point. The extra gain works even if a comparison entry exceeds that point. The excess is concave on the ray starting at one and the tangent at the constant list is strict for any other entry. I checked the Laplace constants, the closed planar formula, and the direction of the interpolation error after subtracting log Z. Intervals sharing an endpoint leave no omitted integers.

## Small indices and cones

The first two eigenvalue bounds cover precisely the elementary cases shown. In dimension four the three higher entries have average at least the specified ratio, and in dimension five the extremal list fixes the lowest entry. The three certified gaps exceed 0.0035, 0.0002 and 0.0005 respectively. I clarified the use of Schwarz rearrangement for functions defined by cutting out a cone. It only requires the measure of the nonzero set of the zero extension. The angular conditional covariance removes the cross term. The squared inner-product moment is exactly one by orthogonality before division by k.

In the cap calculation the density of the conditional coordinate is the semicircle density. I checked the boundary velocity and factor after integration by parts. The two polynomial bounds cover the full interval in the auxiliary variable and the positive half in the angular variable. Monotonicity deals with negative angles of correlation. Since L exceeds one, increasing the radial energy decreases the upper estimate in the contradiction. The final fifth-power comparison is strict.

## Dimension 36

After division by d(d−1)/(d+1), the Bessel difference is a secant slope in squared order. Concavity follows from a common radial form core. The endpoint of order zero is included by a logarithmic cutoff. This removes the need to locate zeros throughout the range. The upper Stirling expression decreases on 3 through 35. For the lower one, multiplying its logarithmic derivative by d makes the derivative comparison monotone. At 41 it is between zero and 0.054. Integrating toward 36 keeps the lower expression above 1.4078. The Bessel side at 36 is below 1.40753 from the two rational arguments. I verified each sign, tail, and spacing condition with the [new exact audit](../python/audit_mean_transition.py). The old independent sweep agrees through 150.

The theorem concerns the second distinct level of the ball alone. It leaves the all-domain, all-index assertion in dimensions 6–35 unresolved.

## Verification and remaining computation

I reviewed the mesh, omitted-mode estimates, interpolation bounds and sign directions. The planar, heat-range, odd-multiplier, rational cap and threshold programs all passed. The interpolation slack in the second dimension-four range is small, about 1.48 times 10 to the minus seven on the tightest cell. I found no hand replacement for all the intermediate heat evaluations. Shift.lean, Cap.lean, ConeAverage.lean and HeatRange.lean passed for their respective statements under their stated hypotheses. This does not formalize all spectral inputs. The shared check, build and packet verification passed. Priority remains open.

## Follow-up · Dimension six · 14a4eda781189c41

The earlier statement above about dimension six overlooked the separate [argument for six](six-shift.md), its [review](claude-six-review.md) and [two simplifications](referee-six-three.md). I checked and integrated the argument. The remaining all-index range here is 7–35. Paper 3a now cites the updated title and dimensions. The Lean coverage still stops at five.

I used the same rational tail criterion as in the other dimensions. At k = 2700 take P = 13.2, A = 16.48, z₀ = 200 and b = .2913. The degree-eight Bessel sum is below −.0000508. I checked all four rational comparisons. No separate high-energy multiplier is needed. The earlier heat interpolation covers 9–80000 with 21 evaluations including shared endpoints counted twice. The [checker](../python/check_six_shift.py) passed at its default precision and the numeric comparisons were also tested at 220 bits. Its original verification beyond 80000 is redundant.

For k = 4 through 8 the heat margins are smallest at 4 and 5, about 1.44 and 0.77 times 10 to the minus six. I checked the grid direction, sign of the transverse threshold and angular recurrence. The [second cap routine](../python/audit_six_three.py) passed on the five rows using 540 by 900 cells. The alternate floating-point diagnostic also passed. Only outward bounds are used for certification.

At k = 4 the two ball ratios must be checked separately. Multiplying .81925 by the cube root of two does not suffice. I tightened the displayed four-mode radial energy from .913 to .91292 because the looser rounded number alone gives only .945988 in the overlap step. The unrounded calculation was valid. The revised checker enforces the tighter value. For the mass of each sign the quarter-disc estimate reduces to one quadratic after bounding the square root. For the three-mode list I checked the change of probability measure, directional second moments, residual norm of each signed test, factor one half in pairing hemispheres and the linear projection of the odd part. The arbitrary extension on the common zero set keeps the two hemispheres complementary almost surely. Removing the strip uses only the exact second moment and the centroid bound. Tangents in the squared centroid bound give a minimum above .00402 with the certified coefficients. The printed weaker lower bound .0039 follows from rounded values. These two steps replace 3,400 interval cells. The legacy loops remain as additional checks.

This is a candidate proof pending independent mathematical review. The most important new checks are the two small heat margins and the signed-part argument. The builds and merged archive passed.

## Clarification · 1ef04a1c1cfea456

Following the [separate review](claude-memory-graphs-round-review.md), the hemisphere step now cites the second of the two ball ratios explicitly. It is evaluated separately in the checker. No numerical or theorem change. Build and packet passed.
