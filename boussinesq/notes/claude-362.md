# Claude’s review of the proposed IV.6.3 · 28 December 2026

**Verdict: accept, with minor clarifications.** I found no gap that affects the theorem. I checked the text as pasted, taking V.5.3 as you state it and assuming D = −i∂. I haven't seen the start of the section, Lemma (thresholds)(i), or the source of V.5.3.

**Issues**

1. **L^∞ meaning (needs stating).** L²∩L^∞ is not norm-dense in L^∞, so "no bounded extension" must mean that no estimate ‖W_±f‖_p ≤ C‖f‖_p holds on L²∩L^p. The proof shows exactly this, since the packets decay rapidly in n and lie in every L^p. If the section doesn't already define it, add it.

2. **Weyl ratios (small omission).** Agreement on an open set extends to the upper half-plane only if the ratios are analytic there.
   - The left-decaying space is one-dimensional for Im E > 0. No multiplier is unimodular off the real axis, so the count is constant.
   - Its solution satisfies J(x₀) = −2 Im E ∫_{−∞}^{x₀}|u|² < 0. If u(x₀) = 0, then J(x₀) = |u′(x₀)|² ≥ 0, a contradiction. So u(x₀) ≠ 0 and both ratios are analytic.

3. **Applicability of V.5.3 (small omission).** Formal symmetry forces v₁ real and Im v₀ = −v₁′/2. So H has the same form as H_b, with q = q₁ − v₁ and potential p − Re v₀. Both are real and smooth, and q′ is bounded, so the theorem applies. It gives V = 0 left of x₀, and V already vanishes to the right.

4. **End of the packet argument (small omission).** The lower bounds are for K_h, but the claim concerns W_−f_h = f_h + K_h on the left.
   - For p < 2, ‖f_h‖_p is independent of N, so the triangle inequality suffices.
   - For p > 2, ‖f_h‖_p → 0, while the norm of K_h left of the support tends to ‖K_χ‖_p > 0, because the cutoff recedes in the translated frame.

5. **Arc length (trivial).** "Fixed by Parseval" needs the k-arc shorter than 2π, not only the σ-arc. Shrink both.

6. **Notation (cosmetic).** Say explicitly that label 2 is the negative-flux line. The letter p is both a coefficient and the Lebesgue exponent.

**Points checked and correct**

- **Flux:** With J = −(u″ū + uū″ − |u′|² + q₁|u|²), the identity J′ = −2 Im E|u|², the formula k′J = ∫|u|² and the signature (2,1) all hold. The orthogonality argument for J ≠ 0 is sound.
- **Density:** Only multipliers that are themselves multiple need excluding, and these give countably many phases. Elsewhere k′ ≠ 0, countably many arcs suffice, and fibrewise completeness gives totality. Cook's argument covers the first-order term in V.
- **Floquet continuation:** Monodromy is harmless, since any path to a regular real endpoint carries the three branches onto all three multipliers. One must be unimodular, and real a_j ≠ 0 then makes all three unimodular. The trace is at most 3 in modulus on the real axis, by continuity at discriminant zeros. Order 1/3 is below the half-plane threshold of 1, so the trace is constant. The second symmetric function is its conjugate on the real axis, so it is constant too.
- **Reflection:** Vanishing of S₂₁ and S₂₃ gives |S₂₂| = 1, hence S₁₂ = S₃₂ = 0. Since k₂′ < 0, wave 2 decays at −∞ for Im E > 0.
- **Formula for W_−:** For t < 0, the terms nk′ and −t are both positive for every remaining wave, including the free packet that must be subtracted on the right tail. This gives the c(|n|+|t|) bound.
- **Exponents:** For p < 2, the stationary point satisfies n/N = 1/σ′(k), is unique because σ′ is monotone, and gives growth N^{1/p−1/2}. For p > 2, the phase nk + Nσ(k) has second derivative Nσ″, so the bound is uniform in n and r. Interpolation gives ‖f_h‖_p = O(N^{1/p−1/2}). Both endpoints, p = 1 and p = ∞, are covered.
- **W_+:** With P the reflection and H′ = −PHP, one has W_+(H,H_b) = P W_−(H′,H_b′) P. The class is preserved with q₁(x) → q₁(−x) and p(x) → −p(−x), and energies map E → −E.

**Essential fixes**

Only item 1 is needed for the statement to be precise, and only if it isn't defined earlier. I would also add one sentence each for items 2, 3 and 4:

> *(Theorem)* Here a bounded extension to L^p means a bound ‖W_±f‖_p ≤ C‖f‖_p on L²∩L^p.

> *(Reflection)* By formal symmetry H has the same form as H_b, with real smooth bounded coefficients. For Im E > 0 the left Weyl solution is unique up to scale and has negative flux, so it does not vanish at the point, and its ratios are analytic.

> *(Packets)* For p < 2 the norm of f_h is independent of N. For p > 2 it tends to zero, while the norm of K_h on the left of the support tends to ‖K_χ‖_p > 0. Thus ‖W_−f_h‖_p/‖f_h‖_p is unbounded in both cases.
