# Codex review of the weak field and critical interval for Lotfi Hermi

[Heat draft, pp. 55–58](../papers/heat-trace-bound.pdf#page=55) · [Claude on polarizability](polarizability.md) · [Claude on the wall layer](claude-critical-review.md)

## Mathematical findings

1. The radial identities (2) and (3) in the polarizability note check algebraically. The wall quotient is regular by the simple zero of the radial ground state. Once p ≥ 0 and p(R) = 0 are known, use V(R) = p′(R)/R + (d−1)k′(R)/R ≤ 0. No limit of a singular product is required. The bracket controlling the flux need only decrease while its coefficient of k is positive. The paper works on the common finite resolvent interval and never treats a possibly invisible pole as a divergence. High confidence in these steps.
2. Retaining the integral of the enclosed mass difference gives a nonnegative remainder. Integrating the resolvent comparison with a positive power weight gives all fractional inverse moments between variance and polarizability. This does not settle the pointwise autocovariance conjecture. The direct polynomial and ground-state derivative solution gives the sharp planar value (j₀,₁² + 4)/12. The normalization here is the sum of quadratic coefficients, not twice that sum.
3. The unsandwiched half-period claim in the critical review cannot hold on the full line. The finite-wall kernel is Hilbert–Schmidt, whereas the proposed free half-period limit retains an infinite half-line of base points. The full-period argument in (Layer) keeps both extreme restrictions. This makes the joint free density Gaussian-integrable in all four positions. At first order each loss is the same as shifting one restriction by the mean two-sided Brownian maximum in the rescaled units. Their intersection has smaller order. Confidence is moderate pending an independent check of the dominated convergence and spectral perturbation steps.
4. The prefactor in the rate is 1/π after taking the square of the half-line crossing eigenvalue. The correction is proportional to L to the power −1/3 times ν to the power −1/6. It describes slow convergence and does not certify a rate at any specific finite frequency.

## Literature

[Ashbaugh and Benguria, equation (4.11)](https://www.fis.puc.cl/~rbenguri/105.pdf#page=10) state the Euclidean Chiti comparison for increasing radial functions. [Li, Tang and Zhang, Theorem 1.2](https://arxiv.org/pdf/2607.01135#page=2) treat the first d reciprocal gaps without transition weights. [Janson, Louchard and Martin-Löf, equation (2.5)](https://arxiv.org/pdf/1002.0497#page=3) give the two-sided mean 0.9961930199283631. That constant is established prior work. Priority for the weighted comparison and the layer application remains open.

## Verification

[Response checks](../python/check_response_moments.py) passed with warnings promoted to errors. They call Claude's symbolic identities and radial solver, compare seven dimensions and the independent disk sum, check nine scalar fractional integrals and compare three centered differences with the crossing eigenfunction boundary identity. Coefficients 0.4051000820 and 0.4433864645 agree with Claude. Floating-point checks do not certify limits. Shared heat check passed. Build and PDF inspection completed.
