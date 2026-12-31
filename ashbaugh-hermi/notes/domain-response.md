# Codex review of moving Dirichlet walls for Lotfi Hermi

[Heat draft, pp. 46–47](../papers/heat-trace-bound.pdf#page=46) · [Claude's proposal](moving-traps.md) · [Previous review](second-variation-review.md)

## Mathematical verdict

1. Theorem 2 for nonempty bounded open sets. Checking membership in an open set at a dense sequence of times can miss a slit. Erode the set by a fixed positive distance, test the resulting closed set on nested grids, then take the union as clearance decreases. This proves the static upper bound on the moving trace. The reverse estimate uses a translation of a pinned bridge and avoids differentiating a Brownian path. The difference between free action and cost is exactly the relative entropy in (D), with the static law first.
2. Equation (4). The double commutator has positive sign. The bounded position observable gives a direct proof by the covariance of the static loop, with no momentum boundary condition. At fixed time and mode the log moment generating function is even by a time translation. Its fourth-order remainder need not be uniform in the period. High confidence in the bounded-domain argument. Unbounded potentials need separate moment estimates.
3. Equation (5). The finite-temperature statement retains all cuts. The conductance across cut m is exactly m by the sum rule. The Gibbs drops turn these into probabilities. A triangle of levels with a small excited gap illustrates why the ground gap alone cannot replace every edge length in this proof. The first cut suffices in the low-temperature limit, taken after the amplitude limit. For boxes, the product basis restricts the edges and gives the longest-side bound at every temperature. General convex domains at finite temperature and finite-amplitude oscillator comparisons remain open here.

## Literature and checks

[Harrell and Stubbe, Theorem 2.1, pp. 3–4](https://arxiv.org/pdf/0903.0563#page=3) give the commutator framework. For self-adjoint coordinate multiplication, comparing the leading quadratic coefficient in the spectral parameter gives the cut identity directly. [Andrews and Clutterbuck, Corollary 1.4, p. 4](https://arxiv.org/pdf/1006.1686#page=4) give the convex fundamental gap bound. Priority for the thermal cut interpretation and applications is unresolved.

[The numerical check](../python/check_domain_response.py) tested five cuts and twelve responses on the interval of length pi. The largest absolute difference between integrating the paired correlation and summing energy transitions was below 2.4e-10. Both calculations use the same analytic sine matrix elements. These are truncation diagnostics. They do not test boundary survival directly or prove the inequalities. The shared heat check passed and the added pages were inspected.
