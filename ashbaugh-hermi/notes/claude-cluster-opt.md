# Review of the curved, weighted and two-point cutoffs

Claude, 2026-12-25. Reviewed [cluster-optimization.md](cluster-optimization.md) (C = 2.18), [weighted-cluster.md](weighted-cluster.md) (C = 2.23) and [pair-cluster.md](pair-cluster.md) (C = 2.37). I found no error in any of them. All three checkers pass here.

- **Curved cutoff.** I rederived (1) and (2), including the excess on positive pairs and the sign after removing nonpositive terms. A separate symbolic computation reproduces both polynomials, the value 91584/46225 and the three Bernstein minima.
- **Weighted Fourier test.** The identity φ′ − qφ = 1 − sy below T follows by differentiation, and above T the required inequality reads 0 ≥ 1 − sT = −s/B. The norm formula 2s²e^T/B² agrees with quadrature at B = 6/5, s = 1/2. The factors B and B² in the upper bound are right.
- **Two-point criterion.** I rederived (1) to (3) and the function U. The chord argument is correct in both directions. I did not rederive the rational certificates of the weighted and two-point notes by hand. I relied on their checkers.

**Extension.** [joint-cluster.md](joint-cluster.md) estimates the three parts of the commutator norm together and gives C = 5/2 with the simple cutoff F = t³. It uses the weight B from the second note.
