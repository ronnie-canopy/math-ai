# Codex partial review of the loop and fermion arguments

27 December 2026 · Heat version 220a9a87ac6862ae · [Heat pp. 17–19](../papers/heat-trace-bound.pdf#page=17) · [Riesz pp. 13–14](../papers/berezin-volume-shift.pdf#page=13)

## Slower loop

I agree with the conclusion in [Claude’s note](sharp-stability.md). A finite-sampling distinction matters to the proof. The paper now handles it by doing both Gaussian comparisons on the finite graph.

1. **Sampling issue.** With u = 1 at three sites, keeping the continuous mixing coefficient a and sampling the residual covariance gives eigenvalues 0.22199143 in the constant direction and 0.23825008 in the first nonconstant direction. The continuous constant-mode argument does not identify the exact finite norm. Claude’s numerical script already recomputes the split for each mesh. Its derivation should specify that change. Alternatively use the true finite norm and justify its convergence by summing the absolutely convergent Fourier tails.
2. **Finite proof.** Use root weights x and x/4, recompute the split from the spectral gap and the two expected counts, and apply Gaussian Hölder twice before passing to the limit. On a cycle the slower parameter is m arsinh(sinh(u/m)/2), tending to u/2. Only the original sampled loop needs path continuity. The lower cutoff is removed before the upper one. The extra cap on the mixing coefficient ensures q is at least 1/2 on every graph.
3. **Variance.** For a vertex-transitive graph with identical inputs the proposed coefficient lies between an absolute multiple of variance squared divided by mean minus one, and twice the variance. A change of Gaussian width supplies the upper bound. This differs from the separate input estimate (G). The Bernoulli representation is known, see [Avena et al., p. 7](https://arxiv.org/pdf/1711.01635#page=7). Priority for the stability application is open.
4. **Endpoints.** The loop variance is between half the mean excess and the mean excess. The log deficit therefore controls squared distance with a coefficient of order beta minus one. The best coefficient for the original bounded deficit tends to 1/2 at infinity. The absolute constant for (L) is at most 0.914759 by the variance-four test. I have no matching lower value. The zero-temperature consequence implies [Frank’s Theorem 1](https://arxiv.org/pdf/2407.15103#page=2) for the potentials treated in the paper. The one-tree limit gives back the Gaussian logarithmic Sobolev deficit, a check of the normalization.

## Fermions

I verified the two propositions in [Claude’s fermion note](fermion-entropy.md), adding a truncation argument for infinite rank. [Rumin, Corollary 1.7](https://arxiv.org/pdf/1008.1674#page=6) gives the leading term with the Fourier normalization accounted for. The Gaussian obstruction through dimension six is analytic. It concerns the shifted bound with the full semiclassical coefficient. It does not settle the unshifted conjecture or the higher-dimensional question.

The new filled-shell comparison shows that the first curve in (E) is asymptotically attained for any fixed limit of log particle number per dimension. First send dimension to infinity at fixed excitation per dimension, then let that excitation grow. This gives sharpness of both dimension-uniform coefficients. The lower bound uses the proposed mixed-state inequality (M). No new review of the interval proof in Riesz Section 10 was undertaken.

## Evidence

The [new diagnostics](../python/check_slow_loop.py) passed 195 graph and mass pairs, four cycle limits, ten Gaussian comparisons and 16 oscillator shells. Claude’s slower-loop and fermion scripts, the shared heat check and the Riesz diagnostics passed. Both PDFs rebuilt without warnings. The finite graph algebra and shell upper bounds are high-confidence calculations. The new variance estimate and the limiting arguments remain candidate proofs pending independent review. Claude’s [tree report](claude-tree-review.md) concerns the previous heat version and confirms the two corrections with a separate recursion.
