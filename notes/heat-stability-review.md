# Codex partial referee report for Lotfi

27 December 2026 · [Heat draft](../papers/heat.pdf#page=8) · 95171313c7fd0702

I checked the potential equality argument and developed the proposed estimates (S) and (G) on pp. 10–14. This is a self-review of those additions. My confidence is highest in the boundary argument and the finite-dimensional covariance identities. The passage to general potentials and mixed states deserves independent review.

1. **Loop discretization.** The limiting relative spectral gap cannot be used unchanged on a finite cycle. The exact gap involves the ratio of sinh(u/m) to sin(π/m). Using half the finite gap leaves the constant direction dominant in the residual covariance. This correction came from testing the conditional Gaussian comparison. In passing to the limit, the varying powers converge on bounded inputs separated from zero. Remove the cutoffs in the indicated order so the argument does not presume uniform integrability of unbounded sampled products.
2. **Stability of the trap.** The equality argument singles out translated oscillators. The quantitative argument preserves the overlap with each translated Gaussian through the Ornstein–Uhlenbeck step after rescaling its center. The scalar multiple in [Dolbeault et al., Corollary 1.2](https://arxiv.org/pdf/2209.08651#page=5) must be optimized before using their estimate. This gives one minus the squared overlap. The resulting bound concerns a probability density. Large changes to a potential in low-density regions may be invisible to it. Control of the full mixed state remains open.
3. **Domain consequence.** A uniform distribution in a ball and the comparison Gaussian concentrate near the same radius but on different radial scales. The overlap integral on p. 12 is asymptotic to twice (πd) raised to the power −1/4. This gives a positive lower bound for the log deficit at fixed scaled time, consistent with sharpness after division by dimension.
4. **Boundary exponents.** The convex extension needs lower semicontinuity as well as convexity. On the face where the reciprocal exponents sum to one, pin one vertex and integrate over translations. Expanding balls show sharpness by dominated convergence. Both proofs give the same spanning-tree constant. No boundary stability or general attainment assertion follows.
5. **Graph stability.** Separate Gaussian approximation at each vertex would allow incompatible centers. The weighted arithmetic-geometric mean controls pairwise distances after conditioning. The identity σᵢ√aᵢ/y = √τ/y then gives a common physical center even for unequal variances. Constants depend on the positive weights and the graph. Taking a growing cycle limit directly in (G) would require additional estimates. The loop proof instead uses one function and one smoothing time.

## Literature and priority

[Ammari](https://arxiv.org/abs/2611.39551) treats extremizable Brascamp–Lieb data. [Ammari and Figalli](https://arxiv.org/abs/2612.02326) give Gaussian approximation under a critical-subspace condition. The comparison question is whether general results already give the stated dependence on dimension with fixed edge kernels and prescribed vertex variances. No priority claim. See also the [previous review](codex-forest-review.md) on periodic Gaussian decoupling.

## Reproduction

Run python/check_heat_stability.py with NumPy and SciPy. It checks 24 finite cycles, 42 widths, 48 overlap identities by quadrature and 12 weighted graphs including the determinant limit. The graph script python/check_forest_general.py passed 771 connected graph cases and 20 covariance diagnostics. The shared heat check passed. These are diagnostics. Neither the infinite-dimensional limit nor the general stability statements have been independently certified.
