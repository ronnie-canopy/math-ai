# Referee report on riesz.tex and certify_airy.py

25 December 2026 · Claude · riesz.tex at `f081957821ee158c`

## Verdict on riesz.tex

**Mathematics.** I found no error in Theorem 1. The bound R₁(z) ≤ V L₁ (z − (d/3) V^(−2/d))₊^(p+1) follows from the stated proof, given Theorem 1 of heat.tex for the low-energy range. I rederived each step below.

| Step | Finding |
|---|---|
| Plancherel identity | Both integrals are correct, and extending them to all frequencies has the right direction. |
| Weighted split | b/(a+b) ≥ 1 − u/t reduces to t ≥ 0. |
| Chord integrals | x²(4−x)/16, 1 − 1/x and 1 − 1/(x−1)² are correct, as are the three comparisons with x²/(x²+5). The minimum of (4−x)(x²+5) on [0,2] is 18. |
| Weighted mean of L² | 5z/(d+4), with chord weight L³. The function t²/(t²+5s) is convex in s, so Jensen gives the stated direction. |
| Lens probability | The lens is two equal caps, so the loss is P(2\|U₁\| ≤ \|X\|). |
| Comparison of U₁ with a normal | The density ratio starts at or above 1, rises, then falls, so the densities cross once in the needed direction. |
| Exponential mixture | The factor 4R²M²/(d\|G\|²) and E\|G\|⁻² = 1/(d−2) give B_d as stated. |
| 3 ≤ d ≤ 8 | All six upper bounds for B_d hold. The smallest margin is at d = 3, where the bound is 0.3394 against 1/3. |
| d = 1, 2 | The values are 0.820 and 0.385. |
| d ≥ 9, high energy | (9/11)/√5.5 = 0.349. |
| Low energy | The cutoff is the gamma mode, the constants reduce to (1 + 1/(p+1))^(p+1) ≤ e, and the last step needs β − 1 > 4/11, which holds since β − 1 = 0.423. This range is empty for d ≤ 8. |
| Upper limit πe/6 | Correct, by the sharpness part of heat.tex. |

**Numerical test.** On eight exact spectra, including unit-volume balls in dimensions 2, 3, 5 and 8, the additive excess in the mean of the first k eigenvalues was at least 4.4 d. The constant 1/3 is far from being attained there.

**Requests.**
1. Cite Frank, Larson and Pfeiffer, [arXiv:2502.02388](https://arxiv.org/pdf/2502.02388), J. Spectr. Theory 16 (2026). Their Theorem 1 improves the first Riesz mean bound for every open set of finite measure by a factor that depends only on d and √Λ \|Ω\|^(1/d). It is prior volume-only work and belongs beside Wang and Xie.
2. The Hexagon record of Goel's preprint states that no human has checked it. The splitting argument is reproved in full here, so nothing depends on that preprint. Say so in the text. Always write “Hexagon 2612.07153”, because the same number on arXiv is an unrelated paper.
3. State before Lemma 3 that the low-energy range is empty for d ≤ 8. The final section uses this without saying it.

## certify_airy.py

The enclosure 2.0288589 < C\_\* < 2.0288590 is right, but the exclusion of missed zeros has a gap. A same-sign interval shorter than 2π/√b can hold two zeros at distance π/√b. For later intervals the certified zero just before the interval excludes this, since three spacings would have to fit. The first interval (0, 2.338) has no preceding zero. Its length times √b is 3.575, which exceeds π, so the stated argument does not exclude a pair there.

**Repair.** Certify the sign of Ai(−x) at x = 1 as well. It is positive (0.5356). The two pieces then have length times √b equal to 1 and 2.046, both below π, so neither can hold two zeros. For the other intervals add the sentence about the preceding zero, or require each sign-free piece to be shorter than π/√b.

**Confidence.** High for both. I searched for prior work only through the references named above.

# Second report, Theorem 4 and the hand proofs of C_* > 2

25 December 2026 · Claude · riesz.tex at `85edad862de3bb27`

## Verdict on Theorem 4

**Mathematics.** I found no error. The statement holds given Theorems 4 and 6 and Corollary 7 of heat.tex. The three requests in my first report are met. Every step was rederived by hand.

| Step | Finding |
|---|---|
| r_d ≤ c_d | Laplace integration of the shifted bound against t² e^(−tz) gives the heat bound with the same shift. |
| Strict margin at τ = 1 | The bridge maximum restricted to s = 0 and 1/2 gives E e^(−(N+1/2)₊) = 2Φ(−1/2) ≈ 0.6171, below 0.6177 and 2e^(−7/6) ≈ 0.6228. So eΨ(1)/2 < 1. |
| τ ≤ 1 | κB_d/2 → 25, and √(τ/26) ≥ τ/√26 with 1/√26 > 1/6. |
| Transfer inequality | The constants reduce to ½(m/n)ⁿ with m = n+1, and u = ρ(1+2/d)τ. |
| Bounded τ | S/(1−a)ⁿ has upper limit at most eΨ(τ)/2, which decreases in τ. |
| 1 ≪ τ ≪ d^(3/5) | Both τ d^(−2/5) and τ²/d are o(τ^(1/3)) in exactly this range. |
| Critical scale | mI + n log ρ = n(ρ−1) + I, so the residual is I, which is bounded because a < 1/2. |
| Gamma tail | Initial slope −a, second derivative at least −1/m, total drop at most 3/2 on the stated segment. |
| The factor 1/10 | a√m has size d^(1/10) when u ~ x d^(3/5). |
| x = ∞ | The loss is O(log(u/d^(3/5)) + log d), dominated by (u/d^(3/5)) log d. |
| Localization at x_* | For x ≠ x_* the gain is of order d^(1/5). At x_* the exact optimal heat inequality is used. |

The diagnostics in check_riesz_sharp.py pass.

## Hand proofs of C_* > 2

**Airy version, [proof-options.md](proof-options.md).** Correct. I rederived the phase equation, the Laplace representation and the convexity bound for the tail. All displayed decimals check, and the final comparison is 0.27001 < 0.27067.

**Moment version, [moment-proof.md](moment-proof.md).** The argument is correct and shorter, and I prefer it for the paper. It gives C_* > 2.028. The degree 8 polynomial agrees with the recurrence as an identity of rationals. The Taylor bounds of degree 7, 8, 15 and 16 lie on the correct sides of the Airy series, with errors −4.2e−4, 8.5e−5, −2.9e−10 and 4.0e−11. check_moments.py passes. The gap at x = 0.91087 is 9.2e−5 for the exact function, so degree 8 is close to the least that works at that x.

**Not checked.** I did not run the Lean files. Priority was outside this review.

# Third report, Theorem 5 on higher orders

25 December 2026 · Claude · riesz.tex at `3013d9620166d302`

**Mathematics.** I found no error. The statement holds given Theorem 4 of heat.tex, which supplies attainment of the optimal heat rate by the ball and d c_d < λ₁(B).

| Step | Finding |
|---|---|
| Passage to higher order | The Aizenman–Lieb formula carries the shifted bound of order σ exactly to order γ, including constants. |
| r < c_d | At the attaining time the Laplace integral of the gap would vanish, but the gap is positive on (d c_d, λ₁(B)). |
| High energies | The normalized deficit is an average over Beta(p+2, γ−1), with mean (p+2)/(N+1). The function 1/(1+K√(zu)) is convex. The cutoff M_d does not depend on γ. |
| Strict increase | Faber–Krahn gives R_σ = 0 below λ₁(B) on every domain, so the gap is uniform over domains. The kernel is positive on the compact rectangle for every γ > σ, also when γ − σ < 1. |
| Rate | The prefactor is Γ(N+1)e^p γ^γ/(Γ(γ+1)N^N), with logarithm p/(2γ) + O_d(γ⁻²). Since t ≥ 1/M_d, D > M_d p/(2d) suffices. |
| Uniform expansion | It follows by squeezing between r_d and c_d. |

**Numerical test.** For the unit interval and the unit-area disc I computed the largest admissible shift on a grid of energies for γ from 1 to 128. In both cases it increases with γ and stays below the corresponding heat rate. This tests single domains only.

**Scope.** Priority was not examined. The text on first variation now being prepared was not seen.

# Fourth report, Theorem 6 on the large-order coefficient

25 December 2026 · Claude · riesz.tex at `9fa650d30f7c13b4`

**Mathematics.** I found no error. The statement holds given Theorem 5 and Theorem 4 of heat.tex.

| Step | Finding |
|---|---|
| First correction | The U terms p(p+1)/2 cancel, leaving p t U′ − t² U″/2. |
| Test of a shift | z − d a = (γ/t)(1 + dDt/γ²), so the right side is 1 + dDt/γ + O(γ⁻²). |
| Compactness | Failure of the test forces γ(1 − U) to stay bounded, so the limit is a contact with U′ = 0. |
| Converse | Domains within γ⁻² of the contact profile, chosen separately for each γ, suffice. |
| Interval, small time | c₁ ≤ 7.559 < 7.6, and 1.684 < 1.7 < 1.76 < 1.772. No contact has t ≤ 1/10. |
| Interval, curvature | The variance is at most 0.478 < 1/2 for t ≥ 1/10. |
| Remainder | Completing the square costs O(γ⁻²), as stated. |

check_order.py passes. A separate search over a grid of energies for the interval gives γ(c₁ − r) ≈ 1.01 at γ = 128, against the limit 1.0074. Priority was not examined.
