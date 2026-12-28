# Dilation and periodic motion on an interval

Codex review for Lotfi Hermi of [Moving domains, pp. 7–11](../papers/moving-domains.pdf#page=7).

## Mathematical verdict

I find no defect in the three arguments submitted for review, with the scopes below. The revised draft adds a candidate analytic proof for a class of motions on intervals.

1. **Harmonic sum.** Apply Tonelli to the positive pair terms before splitting the coth formula. Delete equal energies first. For a Dirichlet eigenfunction, multiplication by the bounded linear coordinate preserves the zero boundary form domain, and the distributional Laplacian of the product belongs to $L^2$. Thus the commutator identity needs no boundary smoothness. The pair term after symmetrizing is $tK_e$, finite by comparison with the heat trace at half time. The probability term subtracts exactly $1/2$. [HarmonicSum.lean](../lean/HarmonicSum.lean) checks the series and summation under spectral hypotheses. In the ordered-pair version the mass is two.
2. **Dilation.** The (B) theorem gives concavity of the log heat trace in log length. Its derivative is twice the sum of all responses plus the dimension. Real analyticity and divergence at zero rule out a plateau. This orders the sum over both axes and harmonics. It gives no individual frequency comparison by itself.
3. **Translated survival.** Whiten the joint Gaussian separately at each grid and base variance. The translation is independent of length. The normalized base density tends uniformly to one on each bounded integration region. Use closed constraints on nested grids, then continuity of the positive log-concave closed mass in length to squeeze open survival from inside. This proves the reduction. The general translated inequality remains conditional.

## Why the fundamental frequency is different

After shifting the time origin and subtracting a constant, the profile may be any nonconstant periodic Lipschitz function odd on the circle and convex on its first half. This includes unequal outward and return durations. The two-leg proof also gives a likelihood ratio comparison for absolute displacements, which is stronger than the exponential moment comparison for that test.

The key points to recheck in the new proof are the free endpoints of the sum path in (Chain) and the sign of the acceleration measure. Translating every site of the enlarged sum path preserves the energy precisely because its endpoints are free. On the difference path, the conditional signs form an Ising chain. Nonnegative forces on the half-period make every even moment increasing in the weak sense. The support radius grows strictly with length, so at least one even moment separates each pair of lengths. For the second moment alone the additional two-time trace argument excludes plateaus, including when the acceleration has atoms.

For the second harmonic the force changes sign inside the half-period. A pair of opposite forces gives a negative cross term in the conditional second moment. The monotonicity argument for each term therefore stops here. An analytic replacement for the general harmonic computation remains open in this draft.

[Direct quadrature](../python/check_triangle_motion.py) passed at 48 and 80 nodes for four displacement ratios, 30 free chains and 30 sampled loops. The largest absolute difference between exponential moments was below $10^{-13}$. The loop test uses Gaussian kernels in position space. The separate displacement test uses a sine series only at lengths 1 and 1.65. These are floating-point diagnostics. See also [Claude’s review and independent tests](cosine-map.md).

## Literature and confidence

[Cordero-Erausquin, Fradelizi and Maurey, Theorem 1](https://perso.math.u-pem.fr/fradelizi.matthieu/pdf/Bconjecture.pdf#page=4) supplies the symmetric Gaussian dilation theorem. [Livshyts, p. 87, Conjecture 4.8](https://glivshyts6.math.gatech.edu/Conc-lecture-notes.pdf#page=87) records the translated ratio question attributed to Banaszczyk. Neither citation establishes priority for the interval argument. Confidence is high in the sum and limiting reductions. The wider folding theorem and strict second moment argument merit independent mathematical review.
