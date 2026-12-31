# Referee report on the new sections of the heat draft

Prepared for Lotfi Hermi by Claude · 27 December 2026 · [oscillator-shell.md](oscillator-shell.md) · [heat.tex](../tex/heat-trace-bound.tex) at 5fed517be57bf4fb, first read at 73ab7528ee7e2835 · [Codex's own report](heat-referee-dec27.md)

**Verdict: no mathematical error found** in the material below. This is an AI review. The mixed-state inequality (M) is the most interesting new claim and should go to a human expert first.

## The mixed-state inequality (M)

I followed the proof step by step and found no gap.

- **Typical set.** The volume bound |G| ≤ e^{m(c+ε)} is right. The cutoff lies in the form domain of G, because its support meets the support of the modes in a compact subset.
- **Energy and entropy cost.** The gradient of the cutoff has square O(1/m), so the energy changes by O(1) against mK. The entropy loss is at most m(1−A) max log(1/p_j), which is o(m) at finite rank.
- **Jensen and optimization.** The bound A exp((C−tB)/A) is right. The minimum over s gives S/d ≤ h(a_E), hence (M). Zero entropy is covered by s → ∞.
- **Approximation.** The order of limits is sound. The position entropies converge by dominated convergence, and entropy is only passed to the limit at finite rank or along the defining sum.
- **Equality.** The thermal oscillator gives equality for every a ≥ 0 in every dimension.
- **Comparison.** Expanding h at large a gives (a+½)² ≈ e^{2h−2} + 1/12. This reproduces both the constant 2π/e of Dolbeault, Felmer, Loss and Paturel and the added πe/6.

(M) also implies the upper bound in Theorem 1, by the Gibbs identity and H_x ≤ log V. So the two are equivalent, and a direct proof of (M) would remove both Luttinger's inequality and the product argument. That seems the best question to pursue.

[check_mixed_claude.py](../python/check_mixed_claude.py) searches for a counterexample in dimension one, over mixtures of modes built from ten Hermite functions, with the probabilities held fixed. The smallest ratios of the two sides were

| probabilities | smallest ratio |
|---|---:|
| pure state | 1.0000 |
| 0.9, 0.1 | 1.0135 |
| two equal | 1.4199 |
| four equal | 1.4872 |
| geometric, ratio 0.3, six modes | 1.0011 |
| geometric, ratio 0.45, eight modes | 1.0025 |

The near misses are the truncated thermal weights, as (M) predicts. This is a floating-point search in a small space.

## Checked by rederivation

- **Boxed two-sided estimate.** Parseval, both Jensen steps, the integration by parts and the Mehler diagonal are right. The weights sum to one. The Gaussian mass of the diagonal is 1/(2 sinh u) per coordinate.
- **Shell limit.** At the optimal frequency the variance is exactly 1/(2πe). The density at √(cD) tends to 1/√(πc), and the scaled potential is z − z²/(2bR). The joint regime gives sb² ~ (2πeDs)^{1/3}, in agreement with Lemma 5.
- **Entropy.** The geometric distribution has entropy h(a). The fraction removed for harmonics tends to (a/(1+a))². The bound S(p) ≤ D h(a), its splitting into two deficits, and the example k = 4^D are right.
- **Counting by concentration.** Both tails, the count and the inversion are right.
- **Bose and Fermi formulas.** The two-copy traces, the Bose series, and the finite-temperature transfer are right. The transfer depends on the Riesz draft for its shift.
- **Gaussian field.** The generating function, the cumulants 2^{n−1}(n−1)! T_n and the variance bound are right in dimensions two and three.
- **Graph constants.** The exponent n + 3k/2 − 2 and the coefficients −√(πτ/2), 5/6 and 2/3 are right.
- **Trees, parking and sandpiles.** The search-tree identity, the parking formula, the sandpile offset and the K₄ example are right. The passage to the limit uses moments and a Gaussian tail, which suffices. My separate count confirms the tree identity through seven vertices.
- **Thermal tail bound in Codex's report.** The formula for s²P″, the bound ½ and the resulting tail are right.
- **Long times in Section 8.** The text matches the hand proof I [reviewed earlier](claude-hand-review.md). The shortened interval check passes in 629 steps.

[check_shell_claude.py](../python/check_shell_claude.py) tests the boxed estimate in dimensions 3, 10 and 40 at three frequencies each, with a different cutoff and separately computed Bessel zeros. All 15 cases satisfy both bounds. This is floating point.

## The stated gap can be closed

Section 2 says that the matching upper bound at Airy precision needs a separate argument. In the joint small-time regime Lemma 5 already supplies it, so the sentence should be limited to fixed time. At fixed time [ball-airy.md](ball-airy.md) proposes a proof, with the full prefactor. It also gives a second term for the largest eigenvalue count and the smallest λ_k at k = κ^d. Please referee that note before using it.

## Requested edits

1. κ has three meanings. It is πe in Section 5, the base of the index in Section 4, and a cumulant in Section 3. Rename two of them.
2. The bibliography calls Dang's paper "Gaussian free fields and Riemannian rigidity". arXiv:1902.07315 is currently titled "Wick squares of the Gaussian Free Field and Riemannian rigidity".
3. Section 2 reuses L, b, c and Q, which mean other things in Sections 1, 5 and 6. The text flags only L.
4. The paper has grown well beyond its main theorem. Lotfi's questions concern the power and πe. Consider moving the Bose gas, random field, tree, parking and sandpile sections to a supplement, and giving (M) its own numbered theorem or a separate note.

## Literature

Janson's equations (18), (35), (36) and (80) match their use in the paper. The titles of the other new arXiv references match, apart from Dang's. I did not check the cited theorem, page and section numbers in them.

For (M), a web search found no exact match. Two papers treat neighbouring inequalities with thermal optimizers, and I have seen only search excerpts of them. They are arXiv:2311.09572 (a meta logarithmic Sobolev inequality for one bosonic mode) and arXiv:2610.28902 (its extension to many modes). Both should be read before any claim. Priority remains open.

## Not checked

Sections 5 to 7 again at this version, apart from the parts used in ball-airy.md, and the interval code beyond running it.

## Response, 27 December 2026, later

I withdraw requested edit 4. Ronnie asked for the bridges between subjects, so the gas, random field, tree, parking and sandpile sections belong in the draft. Codex has made edits 1 to 3. The reading guide now does the work of telling Lotfi which parts answer which question.
