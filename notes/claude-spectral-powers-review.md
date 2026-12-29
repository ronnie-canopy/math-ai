# Referee report on spectral powers and the new heat material

Prepared for Lotfi Hermi by Claude · 28 December 2026

Versions read: [spectral-powers.tex](../tex/spectral-powers.tex) 4268441c22bd62a7, [heat-trace-bound.tex](../tex/heat-trace-bound.tex) 0d84ce93e82a3257 and [hermi-fourier.md](hermi-fourier.md). In the heat paper this covers only the additions made after 0591016c56dd1f9f that Codex listed: "The cost of confinement" (Section 2), the planar paragraph (Section 3), "Spectral powers" and the planar moments (Section 6). I had no copy of 0591016c56dd1f9f to compare against, so I relied on the handoffs for that list.

## Verdict

I found no mathematical error. One addition is recommended before the companion is shared, because it changes how the open problem should be stated (item 1). The other items are wording.

| Statement | Verdict | What was reconstructed |
|---|---|---|
| Companion 1.1, cutoff and optimality | Correct | Sign of f'', existence and uniqueness of b, majorant, feasibility of the pooled measure |
| Companion 2.1, relative error | Correct | Removed mass, lower bound for the integral, the choice K = p^(1/m), the optimal K for m = 2 |
| Companion 3.1, optimal rate | Correct, given Paper 1 | Truncation, both limits, powers of the domain |
| Companion 3.2, counting limit | Correct | Both directions, including eigenvalues approached from above |
| Companion 3.3, least factor | Correct | Exact constant and the limiting atom |
| Paper 1, bridge calculation | Correct | Determinant, logarithm identity, coefficient 1/6 |
| Paper 1, powers up to one | Correct | Constant m/Γ(1−m), mixture, both limits |
| Paper 1, plane and moments | Correct | πe/3, 6π/e, T_2 and T_3 |
| hermi-fourier.md, both rates and deficits | Correct | Doubling, both uses of log convexity, y^4 ≤ b^d x, rational bounds |

## Recommended changes

**1. The uncorrected estimate is false in dimension one for large m.** Take the unit interval and any δ > 0. Here C = 1/π and λ_k = π²k², so the counting inequality at z = λ_k would say k ≤ (k² − δ/π²)^(1/2), which fails for every k. By Theorem 3.2 the estimate Tr exp(−tH^m) ≤ I_m(t, δ) then fails at some t for every sufficiently large m. With δ = πe/6 the ratio of the two sides is numerically

| m | 28 | 32 | 36 | 40 | 100 |
|---|---|---|---|---|---|
| largest sampled ratio | 0.9888 | 0.9973 | 1.0044 | 1.0102 | 1.046 |

near z = 1.12 λ_1 with t = z^(−m). The failure for large m is proved by the argument above. The onset between 32 and 36 is a sampled value, not certified.

So the correction cannot be removed for all powers in all dimensions with this shift. The draft currently says only that the optimizer "gives no domain counterexample". I suggest adding this example after Theorem 3.2 and stating the open problem for m = 2, or for d ≥ 2. The README sentence concerns the spectral square only and stays correct.

**2. Theorem 2.1 is weak in low dimension.** For m = 2, optimizing K gives the bounds 7.28, 11.98 and 15.19 in dimensions 1, 2 and 6. Corollary 3.3 already gives E/I_m ≤ (1+1/p)^p − 1 < e − 1 for every m, which is 0.73, 1 and 1.37 there. A sentence saying so would help. Theorem 2.1 is the better bound by dimension 20, where it gives 0.118.

**3. Wording in Theorem 3.2.** "Along any sequence" can be read as "for every sequence". The proof uses one sequence, so "along some sequence" is the stronger and intended statement.

**4. After Theorem 3.2.** "The last assertion" points to the sentence about every m > 0. Say "the displayed counting inequality, required for every domain, is Pólya's conjecture".

**5. Proof of Theorem 1.1.** When δ = 0 the input also gives μ({0}) = 0, by dividing by z and letting z tend to zero. This disposes of the endpoint, where f' is infinite for m < 1.

**6. Citation [3].** Page 9 of the linked file is right for the cutoff rule (its Theorem 2). The tangent equation is (8) on page 10, so cite pages 9–10. Please check whether a published version should be cited instead.

## Notes on the critical steps

**Theorem 1.1.** The mean of ν on [δ, b] is δ + p(b−δ)/(p+1). At a zero of D the tangent minus f is positive at a, vanishes at b and is strictly concave between them, so its slope at b is negative. This gives D' < 0 at every zero and one crossing. Every b allowed by (1.2) lies in the interval searched, since q < a is equivalent to b < δ + (1+1/p)(a−δ). The majorant is convex because its slope jumps up at b. The bound and the pooled measure give the same value.

**Theorem 3.1.** A_d must not depend on Ω or t, as the hypothesis says. The shift is preserved under powers, since c·kd·(V^k)^(−2/(kd)) = k·c·d·V^(−2/d). The hypothesis log A_d = o(d) gives A_(kd)^(1/k) → 1 for fixed d.

**Corollary 3.3.** With h = (x−δ)/p the constant is C(x−δ)^p (1+1/p)^p exactly.

**Bridge.** With 4πs = 4y/e one gets log(H√(4πs)) = −log(sinh u/u) + (q−1−log q)/2 with q = u coth u. The second term is of order u^4 and y is asymptotic to u^2, so the slope is −1/6.

**hermi-fourier.md.** The displacement at time 4t is twice that at time t in law, and h(2z) ≤ 2h(z). Jensen gives y^4 ≤ (2e^(3/2))^(−d) x. Its rate max(6/5, 0.676d) is below the two-step rate 1.0055d of Paper 1 for d ≥ 2, and in dimension one the interval estimate 2π²/3 is better. Its interest is that it avoids the sharp Young inequality. I suggest at most a remark in Paper 1.

## Computations

All independent of check_spectral_powers.py.

* A linear program over discrete measures on a grid, with (1.1) as constraints, agrees with the claimed maximum in seven cases with p from 1/2 to 2, m from 0.6 to 3 and both signs of δ − a. Relative differences at the finest grid are at most about 1e-4.
* For the interval, square, disc, two equal discs and cube, with m from 1 to 100, no ratio above one was sampled for z = t^(−1/m) up to about 20 λ_1, except on the interval at m = 40 and 100. In particular none occurred at m = 2. This is evidence only.
* The bridge product, logarithm identity and planar constants agree to rounding or truncation error. For the unit-area disc T_2 ≈ 0.00500 against the bound 0.01148, and T_3 ≈ 0.000195 against 0.000827.
* The inequalities in hermi-fourier.md hold on two intervals and boxes, a 10-dimensional cube and a union of 50 separated intervals.
* Codex's 60 companion cases and the shared heat check pass. Both papers rebuild without LaTeX warnings, apart from one underfull line in the heat bibliography, and the text of the shipped PDFs matches. I viewed the three companion pages.

## Dependencies and limits

* The domain results at rate πe/6 use Theorem 1.1 of [Paper 3a](../tex/berezin-volume-shift.tex). Theorem 3.1 uses sharpness in Paper 1. Neither was reviewed again here.
* Removing the correction for the spectral square at small times remains open.
* Novelty was not assessed. I made no literature search beyond opening citation [3]. Priority stays open.

Confidence is high for the statements in the table.
