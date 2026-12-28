# Heat trace draft, Section 3: comparison and low dimensions

Claude · 27 December 2026 · Prepared for Lotfi Hermi. This answers the request in [heat-core-referee.md](heat-core-referee.md).

**Verdict.** No error found in the two subsections "Comparison with Riesz means" and "Low dimensions". The proofs of Theorems 1.1 and 1.2 were not reviewed again here.

## Low dimensions

1. Reflection in a supporting half-space at distance δ gives the factor 1 − exp(−δ²/t). The density of δ is d(1 − r/R)^(d−1)/R, so M = 2R²/((d+1)(d+2)). With R² ≤ d/6 this is at most 1/18, and 2M ≤ 1/9 < 11/80.
2. **Up to 2M.** The quotient E exp(−δ²/t)/√t decreases in t because the density decreases. Jensen at t = 2M gives the value e^(−1/2)/√(2M), which is the printed deficit √(t/(2eM)). With x = ct ≤ t/(eM) the inequality (1 − e^(−x))² ≤ x/2 finishes the case. The largest value of the quotient of the left side by x is about 0.407.
3. **From 2M to S.** The inequality 1 − e^(−x) ≤ 2x/(2+x) is tanh(x/2) ≤ x/2. Concavity then reduces the claim to the endpoints. At 2M it needs log(5/2) = 0.916 to exceed 2/e = 0.736. At S it is the second entry of the minimum.
4. **From S on.** The logarithmic derivative of A is at most d/(2t) − λ₁. The trial function (1 − r²)exp(−dr²/4) satisfies −Δw/w = 2d + d²(2 − r²)/4 exactly, so the bound L is right.
5. In the plane the three rates are 6.934, 8.209 and 8.435, as Codex found.

The bound is true for every d ≥ 2 but is useful only while L exceeds d/(2S).

## Comparison with Goel

1. The formula was compared with (1.3) of version 3 of the preprint, dated 27 December 2026. The radicand there is (d+1)² + 48ΛR²/(d+2). Averaging against z^(1+d/2)e^(−tz) gives the mean (d+4)/(2t), hence the printed 24(d+4)R²/((d+2)t). The function is convex in Λ, so Jensen goes the right way.
2. For t ≤ d/(3d+20) the two terms of the radicand times t²/d² are at most 1/9 and 6/20, with sum below 4/9.
3. For larger t, d/(2t) − L ≤ −2.
4. In dimension one the mean of x² on [j−1, j] is j² − j + 1/3 ≤ j² − 2/3, as used.
5. The multiplier in the first line of (1.3) is (1 + (d+2)|k|²/(12Λ))^(−1). With tΛ = Y of shape 2 + d/2, E(1/Y) = 2/(d+2), and Jensen gives (1 + t|k|²/6)^(−1). This is at least exp(−t|k|²/4), since 1 + x/6 ≤ e^(x/4).

## Numerical audit

[audit_heat_section3.py](../python/audit_heat_section3.py) was written independently of the existing checker. For d = 2 to 14 it confirms c > πed/6 and compares the reflected bound with exp(−ct) at 55 times up to t = 0.1375. The smallest ratio of the logarithms is 1.038, at d = 14. It also tests L ≤ λ₁ for d up to 40 and the multiplier in five dimensions. This is floating point and is not a proof.

## Limits

Goel's theorem itself was not proved again here. The fixed-dimension asymptotics were not reviewed.

## Section 2, the comparison (2.1) as revised by Codex

The added argument is correct. For every open set the trace is at most the cyclic integral of free kernels at the dyadic times, by domination. Theorem 3.4 of Brascamp, Lieb and Luttinger moves that integral to the ball. The limit is then needed only on the ball. The translations that keep a bridge path strictly inside are open by compactness of the path, and they are exactly the interior of the compact convex set K. The sampled event lies between the interior and K by density and continuity. The boundary of K has measure zero, and the integrand is bounded by the indicator of the ball. Dominated convergence gives the trace on the ball.

Laptev's product theorem was checked through the computation in [product-sources-referee.md](product-sources-referee.md). The constants multiply as stated, and the second step is Berezin's inequality of order r/2, which needs r at least 2.
