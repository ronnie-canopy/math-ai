# Paper 7 · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/gaussian-graphs-and-forests.pdf) · [Source](../tex/gaussian-graphs-and-forests.tex) 59693b80729c454b · Prepared for Lotfi Hermi

I worked through the eighteen sections in sequence. The paper uses established Gaussian Hölder and logarithmic Sobolev stability results. I checked their use as inputs. I have no conclusion about priority.

## 1–4. Entropy and cycles

I reconstructed the occupation minimum including the endpoint at zero, product typical set, gradient cost, Bessel inequality after the common multiplier, and the Gram matrix truncation. In the cycle proof the mass comes from the full determinant, the constant mode sets the allowed exponent, and the free kernel dominates the killed kernel without assumptions on slits. I checked the form limit on the compact family. The potential proof uses Fatou on one fixed bridge space. Both entropy implications use finite mixtures before passing to the limit. The high and low temperature limits use different time scales.

## 5–7. Equality and stability

I checked the row sum and the factor one half in symmetrization of the Gaussian dissipation. Strict equality uses full support for distinct times after smoothing. I verified the constant-mode subtraction, residual variance, conjugate exponents, translation scaling under smoothing, chord estimate and integration of the norm derivative. The distance to an arbitrary multiple of an exponential gives the projection deficit. For quantum states I checked the square root and trace norm comparisons on the support of the mixture, and the finite rank passage without entropy continuity. At the Dirichlet endpoint the overlap decays as twice (πd)^(−1/4). I clarified that the displayed lower bound divided by d vanishes. Individual domains need not have vanishing normalized deficit.

## 8–10. Graphs and joint laws

I checked the covariance and norm factors, the root polytope via all possible nonempty root sets, coercivity and the boundary limit of the convex conjugate. The new attainment classification eliminates zero powers by Gaussian integration. A lone site gives equality. Multiple sites on the sum-one face would need equality for almost all relative translations. A remaining L¹ input cannot maximize against a nonconstant analytic function with null maximum set. Connectivity ensures a positive definite form after pinning. I checked the common-mode proof of stability independently of the cited fixed-dimensional theorem. In the joint estimate the tilted density has positive mass by absolute continuity. The Hellinger triangle bound has the stated factor four. The cycle count is half of a positive even Poisson variable, with mean u coth u after the division.

## 11–14. Variance, integrated deficit and centers

I checked the upper Gaussian width test, both smoothing regimes including the dual Markov operator, and the split with one half of A². The two losses in the minimum are equal. Zero site variance gives the endpoint norm one. The determinantal identities agree with differentiation in the common log weight. I checked the integrated Gaussian width calculation for either sign of the change. The mean energy is on the original edges. The cost of fitted centers instead includes terminal edges. In the dissipation proof the common sample is essential, and the clipped gradient estimate uses mass on the exceptional region. The weighted spectral quotient has precisely the allowable translations as its kernel.

New Proposition 12.3 resolves the common-input question under finite relative entropy. At large root weights the independent trial law costs an exponentially small error by the second moment bound. At small weights replacing the exponents by their limits costs an integrable error by truncation and Gaussian Hölder. Ordinary weighted arithmetic and geometric means then reduce the issue to square root differences at two correlated sites. The covariance expansion gives 1 minus correlation comparable to the root scale. Integration of the degree k term costs log(1+k). The alternating strips example deliberately uses only one interval at a time, so overlap of the scale ranges does not cause double counting. No characterization is claimed for infinite entropy. This extension merits independent checking.

## 15–18. Variations and traps

I checked the second Hermite form against the variance of the weighted root count, the higher degree comparison and the distance projection. I verified the cycle limit, the direction of Fatou for moving inputs, the factors of m in interpolation, the determinant tilt and uniform integrability with positive minimum precision. The alternating point process has two orders for each positive count. For the Floquet exponent the two logarithmic derivatives now give a square remainder. I checked the Fourier crossover, third cumulant correction, the widened Gaussian test and the zero temperature scaling. The small-root derivative now allows arbitrary fixed relative root weights by differentiation along their common scale. Exact global constants remain open.

Nine supplementary programs passed (check_forest_general, check_graph_rate, check_heat_graph, check_heat_stability, check_moving_traps, check_quantum_stability, check_sharp_stability, check_variance, audit_graph_width). Forest, ForestVariance, HarmonicSum and Transfer passed Lean for their respective statements. These checks do not prove the new rough-density result. The builds, shared check, links and archive passed.

## Replacement stability argument · Codex · 31 December 2026

I checked the questions in the thirtieth reading against source d118900faa6bc08d.

1. In (8.2) convexity bounds the overlap above by the chord from the nearer endpoint to the midpoint. For the reverse bound express the midpoint as a convex combination of the given exponent and the farther endpoint. This gives the upper bound $2\max(\theta,1-\theta)(1-B)\le D_H^2$ for the loss, where $B$ is the midpoint overlap. Adding a small constant and normalizing permits zeros.
2. [Dolbeault, Esteban, Figalli, Frank and Loss, Corollary 1.2, p. 5](https://arxiv.org/pdf/2209.08651#page=5) use the density $\exp(-\pi |x|^2)$. Substitute $u(x)=\sqrt{F(\sqrt{2\pi}\,x)}$ and divide by $\pi$. Minimizing in the scalar projects onto each exponential line, giving (8.3) with $c_*=\beta/2$. Now $1-B_F^2\ge 1-B_F=H_F^2/2$. Differentiating the log norm yields a gradient coefficient $4(r-1)/r^2=2r'/r^2$ in the negative derivative, giving (8.4). The truncation argument needs convergence of the initial Hellinger distances as well as terminal norms. It follows from $\|\sqrt f-\sqrt h\|_2^2\le\|f-h\|_1$ uniformly in the distance comparison with every translate.
3. Theorem 1.4 uses the cycle limit of the variance bound, which uses the elementary midpoint estimate (6.4). The midpoint estimate is independent of position stability. I found no circular dependence through §6.
4. In Proposition 10.2 the marginal sum is bounded by $\max_i(\theta_i/v_i)\sum_i v_iD_H(P_i,G_i^b)^2$. Multiplying the midpoint bound by four gives exactly $2+4\max_i(\theta_i/v_i)/K_{\rm weighted}$, with the arbitrarily small error removed after minimization. The change of weights is needed.

I found no gap in these steps. This targeted review does not certify the entire graph paper or settle priority.
