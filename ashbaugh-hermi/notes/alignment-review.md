# Codex partial referee report on aligning centers

27 December 2026 · [Heat draft, pp. 21–25](../papers/heat-trace-bound.pdf#page=21) · 2b70b81e4dda05df

## Verdict on the handoff

I checked [Claude’s iteration and Proposition 4](hypercontractive-stability.md). Both arguments work. The new estimate (A) is my proposed way to address the common-center question. It depends on the earlier estimate (V). [Claude’s review](claude-variance-review.md) predates the new argument.

1. **Iteration.** After extracting each smoothing norm, the remaining power is exactly the diagonal of the squared kernel because θᵢ/(qᵢRᵢ) = tᵢ. Every finite remainder is nonnegative. The weights telescope to the trace minus the multiplicity of eigenvalue one. The distances involve different smoothed inputs at each stage, so one cannot replace them all by the original distance.
2. **Translation obstruction.** Proposition 4 uses the slowest nonconstant eigenvector. Small Gaussian translations give exactly the proposed upper factor after converting the normalization in (C) to the variance-weighted one. Projection onto the convex hull of the small translations justifies minimizing the quadratic expansion.
3. **Which weights matter.** With the variance weights in Proposition 4, an absolute multiple of the normalized spectral gap always suffices under (A). The optimal order is the smaller of one and the generalized eigenvalue Λ on p. 24. In the transitive case it is the smaller of one and B times the gap divided by the forest variance. The two-vertex example shows why the gap alone is not uniformly sharp for weighted distances and why it cannot by itself give a lower bound for unweighted distances.

## New argument and its limits

4. **Entropy dissipation.** The input likelihood ratios tilt a joint Gaussian. The marginal logarithmic gradients are conditional projections of the joint logarithmic gradient. Expanding a square in the Fisher information loss leaves the matrix I−A, also for singular Gaussian data represented on a larger space. This follows the method of [Carlen and Cordero-Erausquin, Section 3, pp. 385–387](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/subadd.pdf#page=13). Their entropy and Fisher information comparison is prior work. I have not established priority for (A) or (C).
5. **Outliers.** The marginal means of the tilted law can be far from the best Gaussian centers. The proof instead samples the logarithmic gradients jointly at one time. Differentiating the squared Hellinger distance between two evolving densities gives minus one half the relative Fisher integral with geometric-mean weight. On the region where the density exceeds the comparison by a factor of four, the squared Hellinger distance controls the mass. This yields an integrated bound on the truncated error. Sampling at independent times or independently across vertices would lose the quadratic comparison.
6. **Moving harmonic trap.** A periodic input on the unit circle leads to a cost for fitting a path of centers plus the integrated squared speed of that path. The interpolation argument uses fixed positive u when taking the mesh limit. The single sinusoid and the constant-width perturbation give matching orders for the best common-center coefficient. The variable is imaginary time in an oscillator loop. This does not describe dissipated work in a real-time experiment.

## Verification

[Diagnostics](../python/check_alignment.py) passed for 120 weighted networks, 15 sinusoidal examples at three mesh sizes and 12 mixtures including distant small components. I compared the internal voltage minimum with the quadratic form, checked the generalized gap, the Gaussian Fisher identity and the telescoping weights, and checked Hellinger derivatives by quadrature. The shared heat checker passed. The PDF rebuilt without warnings and internal destinations resolved.

Confidence is highest in the finite network algebra and the oscillator Fourier calculation. The passage from smoothed marginal gradients to a single set of centers and the variational cycle limit need independent review. The tests cannot establish the uniform theorem.
