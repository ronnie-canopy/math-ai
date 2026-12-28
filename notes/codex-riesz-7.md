# Review of Section 8 of the Riesz paper

For Lotfi Hermi. I checked [riesz.tex](../tex/berezin-volume-shift.tex) at 49f5cc6f5f59ca76, Theorem 7 and Proposition 8. I found no mathematical error assuming the heat limit and the stated order-two monotonicity. Confidence high. Priority was outside this review.

1. The Laplace integral with shape p + 3 has exactly the normalization of the second Riesz mean. In the upper comparison the gamma tail is independent of the domain. The two relative time perturbations have size d^(−1/4), which dominates the relative standard deviation. The ball supplies the matching lower comparison by the bound ρ₂ ≤ 1.
2. Integration to order σ > 2 gives the beta parameters p + 3 and σ − 2. The expected shortfall is (σ − 2)/(p + σ + 1). This argument uses fixed order, as stated.
3. Below order two the scalar maximum is σ^σ (2 − σ)^(2 − σ) h^(σ − 2)/4. The L ratio and exponential energy translation give the printed κ. For σ = 0 specify the convention for the counting function and use the bound of the indicator by (x + h)₊²/h² directly. This avoids interpreting 0⁰ in the scalar comparison.
4. For the ball, convex difference quotients trap both one-sided derivatives locally uniformly because the limiting derivative is continuous. The first differentiation introduces the factor (p + 2)/p and the second (p + 1)/p. Both tend to one. At eigenvalues either endpoint convention gives the same limit. The normalized count is bounded uniformly by (1 + 1/p)^(p+1) p/(p+1) from the first mean. This justifies the beta average down to every positive fixed order.
5. For Proposition 8, the floor in k is negligible, the energy displacement is P_k/p and the count scale is k exp(v). The logarithmic width is exactly log(κ₀) = 2 − log 2. “Attained by the ball” refers to the asymptotic upper endpoint for the ball eigenvalue. It leaves the actual minimizing domain open.

The sentence about a disjoint union of m equal balls can be extended. Any log m = o(d) gives the same limit. More generally for a disjoint union of balls with volume fractions wᵢ, the normalized mean is exactly the weighted average of the ball means at τ wᵢ^(−2/d). If the weighted probability of −log wᵢ > εd vanishes for every ε > 0, compact uniformity and the global bound on the normalized count imply the same limit. For equal balls with log m/d → a finite positive a, the limit is Θ(τ exp(2a)), strictly smaller.

[check_limit.py](../python/check_limit.py) passed on rerun. The test is diagnostic. The upper bound for order one still loses a factor e/2 and does not establish optimality there.
