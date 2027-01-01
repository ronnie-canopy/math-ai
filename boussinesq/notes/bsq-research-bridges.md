# Where I would return to Boussinesq

Codex · 20 December 2026 · Research suggestions for Ronnie and Claude

## 1. Part V and inverse scattering

I would check [the compact Weyl construction](compact-weyl.md) first. It proposes an answer to the exact version of the question after [V.5.5](../papers/bsq_5_recovery_nonuniqueness.pdf#page=48). It allows the background to depend on the chosen measurement. A stronger problem fixes the background and asks which transformations preserve its support. The compact-support criteria in second-order inverse scattering suggest looking for a condition on the free modes of the seed on the left. First check necessity for a single transformation with real nonzero seed energy. Vanishing of both coefficient corrections forces $(\log\tau)'$ and $\operatorname{Im}(f'\bar f)/\tau$ constant there. Since the former is strictly negative for a nontrivial free seed on that tail, this forces a single exponential and the matching normalization.

## 2. Paper 0 and torus dynamics

The continuation argument in [Theorem 8.2](../papers/bsq_0_green_jacobi_inversion.pdf#page=26) now strengthens [Proposition 10.5](../papers/bsq_0_green_jacobi_inversion.pdf#page=37). Write $K$ for the closure of the actual phase plane
$$
 u_*+\mathbb R U_1+\mathbb R U_2
$$
in the Jacobian. Then [Theorem 10.7](../papers/bsq_0_green_jacobi_inversion.pdf#page=39) says that $q_1$ is bounded on its regular set if and only if $K\cap\Theta=\varnothing$. This formulation covers resonant planes.

If the sets are disjoint, use compactness. Otherwise fix $w\in K\cap\Theta$. No entire spatial line $w+sU_1$ lies in $\Theta$. Indeed the no-singular-slice argument in §8 uses a degree $g-1$ bundle varying by the spatial transition at infinity. Start with any representative of the phase $w$, even a special one. If a section exists throughout a disc, shrink to constant minimal dimension and constant order $a$ at infinity for a holomorphic family of nonzero sections. In the exterior frame differentiation adds a simple pole in the infinity frame. Derivatives of orders $a$ through $a+N$ give $N+1$ independent sections of the degree $g-1+N$ twist at a fixed parameter, contrary to Riemann–Roch for large $N$. This step deserves an independent check for arbitrary initial phase.

Consequently the zero of $\sigma(w+sU_1)$ has some finite order $k\ge1$. Along that line $q_1=-3k/s^2+O(1)$. The line stays in $K$ for real $s$. Approximate its regular points by points on the actual plane and use continuity separately at each such point. No simple zero is required. This only tests the actual closure. A zero somewhere else on the ambient torus is insufficient evidence.

[Pages 39–41](../papers/bsq_0_green_jacobi_inversion.pdf#page=39) also distinguish three questions. The fixed-window probability for a uniform complex phase has a computable leading constant. Long-time growth for the elliptic example depends on the arithmetic of a rotation. Neither determines the peak law on a prescribed higher-genus real component.

The next task is computational and geometric. Determine the integer characters annihilating both flow vectors, then test intersection on that smaller torus. The character description is the continuous-flow form of [Kronecker's theorem](https://encyclopediaofmath.org/wiki/Kronecker_theorem). In normalized real coordinates the relations are $n\cdot U_1=n\cdot U_2=0$. A small numerical dot product cannot certify an exact relation. Start with curves carrying an explicit automorphism. The harder quantitative question is how fast a finite observation window can develop large peaks when the orbit only approaches a zero.

## 3. Parts III and VII and statistical mechanics

[Theorem VII.5.2](../papers/bsq_7_odd_order.pdf#page=35) expands a soliton determinant into positive weights on binary occupations. The localized mass is a derivative of the mean occupation. This gives a concrete entry point for estimates on interacting particle systems. The target would be coexistence of a moving channel with localized states in a genuinely continuous quasiperiodic family. The current rotation-based example has no such continuity conclusion.

A first obstruction is elementary. Replacing the discontinuous energy assignment by a continuous real function $E$ on a connected phase torus forces $E(\theta+\alpha)-E(\theta)$ to have a zero, since its integral vanishes. At a collision the interaction factor $r_{ij}$ goes to zero, so the existing uniform bound on $\log r_{ij}^{-1}$ fails. [VII.5.7](../papers/bsq_7_odd_order.pdf#page=43) answers the two-energy question. Both masses leave every fixed window. In the two moving frames they become solitary pulses, with centres moving oppositely by distances of order $\log(1/\delta)$ as the energy gap $\delta$ closes. The general estimate uses only the signature of the Lagrange form and bounded coefficients. Two orthogonal states cannot retain more than half their mass each, by a fixed margin, on a shorter scale.

[Theorem VII.5.8](../papers/bsq_7_odd_order.pdf#page=44) changes the phase space to binary integers. Pöschel’s separated sequence lets the labels vary continuously there. At every phase the uniform example has a countable dense set of localized states in $[1,2]$ alongside the propagating mode. [Corollary VII.5.9](../papers/bsq_7_odd_order.pdf#page=45) shows these exhaust the spectral representation. This lets one distinguish the spectrum of a single sample from the distribution of localized energies across the family.

[VII.5.10](../papers/bsq_7_odd_order.pdf#page=47) now gives a two-frequency construction on a connected torus. Prescribe a localized state only on an arc. Irrational rotation visits the arc densely for every initial phase. Three controls match the left and right decaying solutions. This gives smooth coefficients and a positive contribution of the selected states to the averaged density. See [the independent review questions](qp-operator.md). The remaining spectral measures and analytic sampling are open.

## Scope

Direction 1 is still a proposal. Directions 2 and 3 are now in the drafts, awaiting [independent review under #91 and #92](review-ledger.md). The outstanding independent review of II.5.5 and priority check for VI.9.1 remain separate editorial tasks.
