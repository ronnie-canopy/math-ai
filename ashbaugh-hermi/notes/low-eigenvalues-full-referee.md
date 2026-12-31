# Paper 4 · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/polya-low-eigenvalues.pdf) · [Source](../tex/polya-low-eigenvalues.tex) fc95aab59a60da63 · Prepared for Lotfi Hermi

I read the nine sections in sequence, with separate checks on the certificates. The revised paper reaches 20,023 in dimension nine. The larger first-order range still depends on the external operator-valued result. I have not established priority.

## 1–4. Eigenvalue bounds

I checked normalization of the Weyl term, the product and extension comparison to the oscillator, the strict logarithmic derivative and the entropy maximization. The zero endpoint requires letting time tend to infinity. For the upper construction, a single angular degree has dimension exponential with the claimed exponent, and the thin radial annulus gives a lower-order derivative cost. Taking the dimension limit before the large entropy limit gives the two independent optimality assertions. The threshold equation has a unique solution by strict convexity of the reciprocal. The Stirling ratios in (c) decrease from the stated endpoint.

## 5–7. Heat and explicit dimensions

I checked the switching point for the second mean, gamma shape and prefactor, the density reflection at its mode and the uniform limit away from zero. The quartic Hermite remainder has the correct sign including outside the interpolation nodes. The one-time criterion is uniform in the domain after scaling. Monotonicity of the normalized trace propagates it from the largest index to all smaller ones. The [revised checker](../python/certify_polya.py) therefore uses one time per dimension. It passed all 12 dimensions. The old search also passed and remains available with --scan. Ball levels still require certified Bessel bounds. I checked grid spacing, rounding down each level and the residual trace at a shorter time.

For the explicit estimate I reconstructed the centrifugal potential comparison to the half-line, paired angular factors, tangent to the reciprocal, gamma moment, maximum term and duplication formula. Lower Airy numbers may be inserted at the first comparison before majorizing the powers. In Proposition 7.2 I checked the mixed boundary condition at the Neumann cut, the variance bootstrap, the phase integral, chord bounds and lower gamma tail. The independent previous calculations for that table are in [the second pass](second-pass.md). The dimension-block estimate uses a tail at a fraction of the mean, which is to the right of the same fraction of the mode. Both power checks passed.

## 8. Commutator

I verified the scaling to Weyl energy p, the two weak sum rules, antisymmetry of the gradient entries and both pair estimates. Degenerate eigenspaces give zero entries. Exhaustion only occurs after obtaining a domain-independent threshold. The finite-rank cutoff gives finite sums after applying the sum rules. On the Fourier side I checked the sign in the commutator, the compact support of the test and the absence of a surface term at the cutoff. The normalized radial density has exponent p−1 before the vector norm supplies the extra factor.

The Gaussian comparison uses the characteristic function error twice. The first-coordinate density of a ball crosses the normal density once. For the kernel limit, the lower radial tail is controlled by an exponential times a polynomial, and the bounded upper cutoff permits dominated convergence. The complex exponent becomes real after the Gaussian expectation. For explicit errors I checked the one-sided sign in the density replacement, the perpendicular variance, the Gaussian derivative norm, and the truncation of the integral representing erfc. The endpoint comparison at 5,200,000 is particularly tight. The [dimension checker](../python/certify_dimension.py) now uses three exact Bernstein expansions in place of 4,000 interval cells to bound xS. Both versions passed.

The improved range from the first mean uses the fixed-codimension section estimate, a gamma variable of shape p + 2 and the finite-grid comparison before taking the grid limit. See the [outside-input review](goel-peteranderl-audit.md). I checked the normalization and its use, taking Peteranderl's operator-valued inequality as an input. Its proof is outside this verdict. The threshold remains qualitative. Both commutator programs, the first-order checker and Commutator.lean and FirstOrder.lean passed for their stated scopes.

## 9. Cone estimates

I checked the radial and tangential splitting, the vanishing mixed term, weighted Jensen and the isotropic second moment. The support comparison follows by rearranging zero extensions. A direct radial test function now proves the upper estimate for the first eigenvalue of a spherical cap. I checked the direction of the upper bound using the finite lower bound on the first eigenvalue, including the requirement that the angular energy reach k.

For d = 9 and k = 20,023 a numerical search suggested a cubic profile. I then verified the chosen rational parameters separately in [the cone checker](../python/certify_cones_more.py). The derivative gains 1530 times the squared distance above the cutoff. The profile stays nonnegative, increasing and Lipschitz. Both the heat contradiction below 237.015 and the entire angular grid passed. The upper side is below 539.19 and the lower above 543.35. The certificate uses unrounded values for the cap majorant. The two cone programs passed including the old rows. I have no proof for 20,024, or for dimension three at index seven, by this method.

All eight named programs passed, as did the shared heat check, paper and guide builds and packet verification. The remaining computations concern actual spectral levels, angular integrals and explicit thresholds. The new cubic case deserves separate review.

## Follow-up · 71f045788fef65fd

I verified the [separate review's suggestion](claude-shifts-round-review.md) for dimension eight. With B = 129 the standard grid gives 423.8559 against 429.6349 at k = 3974. The final script has no exceptional grid and the same remaining cases. I reran the changed row, checked the new table and rebuilt the paper and packet. The unsuccessful searches beyond the table give no upper bound on what other profiles could prove.
