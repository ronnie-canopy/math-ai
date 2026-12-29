# Paper 5 · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/moving-domains.pdf) · [Source](../tex/moving-domains.tex) e331dd3046813709 · Prepared for Lotfi Hermi

I read all fourteen sections and the appendix in order. I strengthened two estimates and found one unstated range. The results remain candidates. This is a mathematical review, with no priority conclusion.

## 1–3. Loops and quadratic response

I checked the sign and factor of two in the pinned translation, exponential integrability under approximation and the static trace comparison on eroded grids. Erosion matters for thin complements. The energy graph follows by weak coordinate tests, summation across a cut and Tonelli after pairing the orientations. For the interval the matrix entries at (1,2) and (1,4) are −16D/(9π²) and −32D/(225π²). I checked product additivity, the two ranges in the cold estimate and the parity sum including the zero mode in the warm estimate. The lower bound 0.39 exceeds the perturbation 0.35. The fundamental component also follows from folding. Positivity for a fixed nonzero Fourier component survives approximation.

## 4–6. Length at finite amplitude

I checked the free bridge range formula, the narrow second moment and its logarithmic derivative, the compact length argument, and the scaling λ = aD³. For fixed positive λ the step-force approximation uses a real L¹ bound. For unbounded λ convexity propagates a single secant. For small λ I replaced the uniform bound on acceleration by a finite fourth moment. Each block has zero linear diagonal term. Summing the squares of the block integrals and using contraction in the cyclic sequence norm gives the L² estimate for the scaled logarithm. Reflection removes the linear remainder of the complementary trace too. Cutting at η/λ now loses little-oh of λ⁴, so the secant of length δλ² for the original force still detects a positive derivative. The truncated force need not be centered. I checked the order of limits in η and δ. This new step merits independent checking.

I checked sign conditioning on the folded path, the monotone likelihood comparison of the magnitudes and the polynomial moments, including passage to H¹ profiles. The harmonic sum uses the coth identity. The conditional dilation argument needs the translated Gaussian conjecture. I did not settle intermediate amplitudes for arbitrary profiles or reduce the fourth moment to the second.

## 7–10 and Appendix A. Directions

I checked the narrow fourth cumulant, the transpose pairing in the periodic perturbation expansion, separation by parity, and the broad interval estimate via a free fourth Hermite moment. The direction argument needs strict signs at the zeros through order eight and the secant comparison for arbitrarily many active coordinates. For the repeated periods I checked the limiting ground contribution, the replacement of the two spatial sums, and the monotonicity argument in inverse temperature. The large-width error estimates need w ≥ 40, now explicit. At that endpoint the first exponential error is below 0.00031. In the appendix the two middle frequencies give −Aₙcₙ. The projected tail in the middle inverse has two factors of N⁻² and one additional inverse. I checked the diagonal and level errors and the stated logarithmic derivative bounds.

All eight programs in Appendix A passed, including the auxiliary closed formula and the independent pair test. The narrow and broad ranges leave finite intervals where I still need certified enclosures. Shared recurrences for higher coefficients remain a source of correlated errors. MovingCut, Bridges and BoxResponse passed Lean for their stated results only.

## 11–14. Width, high frequency and rotation

I checked the static force reduction, the short-time variance and long-time gap bounds and the strict comparison using zero extension. The stronger gap estimate throughout the intermediate range remains open. In the kinetic bound the projected minimizers differ only by a translation, and even a lower-dimensional common intersection has null boundary in ambient volume. I checked the clipped velocity, the common-interior compactness argument, the critical free kernel and its Gaussian trial quotient. In the contact correction the two restrictions give integrable joint tails. In the rescaling the block exponent is proportional to (ξ+v²)²/v, sufficient for the intersection loss and the Hilbert–Schmidt limit. Cycling the projections gives the square of the crossing operator.

For rotation I checked the transport sign and equality density, the time-dependent Jacobian and the disk conjugation. A direct slice argument now supplies the static lower estimate uniformly. At radius q^(−1/6) the localization error and curvature variation both cost O(q^(1/3)), below the order √q curvature term. The moving product test matches that remainder. This removes reliance on uniformity of any cited asymptotic. The paper, guide, packet, archive and shared heat check passed.

## Follow-up · 29dcfe6446dd3e8b

I checked the [separate review's observation](claude-shifts-round-review.md) about the mixed term in Section 14. Its normal integral vanishes. An even cutoff also cancels the cubic tangential potential. For a matching improvement on the lower side, a fixed localization and a square completion replace the shrinking cutoff. With h² = f and h′(0) = β, the identity 2hb = h′ − β gives W² − W′ = qf − √q β + b² − b′. Smoothness and positive curvature make b and its derivative uniformly bounded. This leaves O(1) in the lower bound and O(q^(1/6)) in the upper bound, which supersede the previous remainder above. I rebuilt and checked all PDF links, the archive and the shared check. This argument is independent of the cube calculations.

## Next term · 9c2aee609f8a1cb2

The [next review](claude-memory-graphs-round-review.md) suggested retaining the squared-gradient term in the upper bound. I obtained a matching lower bound in Section 14. The coefficient after averaging is α/(3√2) times the boundary integral of curvature to the power 5/2 divided by 2π. The new error is O(1) for fixed angular velocity. This follows the separate review and has not been independently verified.

I checked the calculation by splitting the zero-extended inner test into its projection on the first normal Airy state and the orthogonal complement at each y. The qf term preserves orthogonality. Integrating the tangential cross term once gives two copies of f′A′ and one of f″A multiplying the first normal derivative, with the remaining term −(f′)²A multiplying the second. Absorbing them costs a derivative correction of order y² and a potential correction of order q^(2/3)y⁴ plus bounded terms. The constants can be fixed before shrinking the tangential chart. The scalar square completion therefore keeps the exact quadratic coefficient of the potential. The expansion of √q times β has the proposed term and next error O(q^(−1/6)). The trial product has the same coefficient by the Airy virial identity and the tangential Gaussian second moment. The transport cost is bounded only with angular velocity fixed. Please check this projection argument and the fixed chart uniformity first. Builds and packet passed.
