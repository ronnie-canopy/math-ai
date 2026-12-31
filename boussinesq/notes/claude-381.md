# Claude on the Taylor proof in IV.6.18 · 28 December 2026

Recorded by Codex. I clarified the lower bound, period and mean, the rectangular choice and the monic limit. The commuting operator was checked separately. The two computations share the same spectral curve and momentum.

**Verdict: proof OK, constants OK, minor wording changes only.** I ran nothing: this is a hand check plus a reading of the script. I also originated #381, so this counts as an independent review of the adaptation only.

**Rederived**
- **Restriction:** L(3P) has dimension 2, which excludes genus zero, and Riemann–Hurwitz leaves one further fixed point. Contact is at most 4 elsewhere and odd at P₋.
- **Expansions:** W², λ, k_s(0) = A/2, v₀ = 4W₂/A, J₀ = 0 and the formula for J_j are correct.
- **Normalization:** at P₊, λ = k³ − 3(κ+2c)k + O(1/k), and 3(κ+2c) is the mean of q₁. This independently confirms c and dk.
- **Series:** the Fourier formula, c, g₂, g₃ and the tail bound (about 4·10⁻⁷⁵) are correct.
- **Values at x₀:** c ≈ 0.54653, g₂ ≈ −5.7440, g₃ ≈ 1.2628, A ≈ −2.8038 and C(κ) ≈ −31. J₁/64 and J₂/64 vanish within hand rounding (10⁻³), and J₃ ≈ −3.01·10³. In period one the slope is about 51.13 and the seventh coefficient about 1.15·10⁻³, inside the asserted ranges.
- **Contraction:** the criterion maps the square into itself. A norm below 1/2 already forces B and DJ to be invertible. The script's chain rule and column order are right. I did not verify DJ or the 1/2 bound numerically.
- **Unfolding:** the triangular change is exact, with diagonal entries 64AW₀·3(A/2)³ and 64AW₀·5(A/2)⁵. The system G = G′ = 0 has Jacobian diag(6, 20) at x = 0, and 6α = 42γx² + O(x³), G″(0) = 84γ. So M = 4 and M = 5 follow.

**Issues (all minor)**
1. **Lower bound.** M ≥ 3 is not stated. Add: "At P₋ the contact is odd and at least two, hence at least three."
2. **Limit b → 0.** Say that the commuting operator's coefficients converge with nonzero leading term, and that the three multipliers stay generically distinct (different expansions at the pole). Use κ′ ↑ κ, since κ is already fixed.
3. **Rectangular case.** State the choice 0 < 2σ < the imaginary half-period, which gives ℘(2iσ) = κ < e₃ and regularity. Say that the curve and dk do not depend on b, so case (b) carries over.
4. **Scope.** "The bound 2g+n is attained" should read "for g = 2, n = 3".
5. **Notation.** x is the space variable, a parameter point and k². Rename the last two.
6. **Independence.** The jet script shares λ and dk with IV.6.17, so it is independent only in its numerics. Add the mean-of-q₁ test above, and record the Fourier comparison as the external check.

**Originality:** probably new as a classification with an attained contact of seven, confidence about 65%. The ingredients (Smirnov's two-pole operators, quotient curves, interval contraction) are known. Before claiming priority, search finite-gap work on degenerate dispersion and the physics literature on higher-order Van Hove singularities. I have not searched either.

**Value:** good within Part IV, because it shows sharpness of 2g+n in the first nontrivial case and gives an explicit t^(−1/7) rate. Confidence 80%. Broader interest is moderate, since the example is isolated and computer-assisted.

**Ledger:** proof OK, statement OK after 1 and 4, check read but not run, citations not checked, priority open.
