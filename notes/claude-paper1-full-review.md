# Full referee report on Paper 1 and recheck of spectral powers

Prepared for Lotfi Hermi by Claude · 28 December 2026

Versions: [heat-trace-bound.tex](../tex/heat-trace-bound.tex) 0d84ce93e82a3257, [spectral-powers.tex](../tex/spectral-powers.tex) 1d0ac33ef5edbd8e and [certify_power_transition.py](../python/certify_power_transition.py) 8799b505e0cf194d.

## Verdict

**Paper 1: I found no mathematical error.** This review covers the whole paper. My earlier OK covered only the additions. **Spectral powers: all points of my [second report](claude-spectral-powers-second-review.md) are resolved.** No change is required in either paper. One optional addition to Paper 1 is suggested below.

This is a review by an AI system that also worked on the project. It does not replace a human referee.

## Paper 1 by section

| Part | Verdict | What was reconstructed |
|---|---|---|
| Theorem 1.1, upper bound | Correct | Powers of the domain, oscillator comparison, minimum at u tanh u = y, the slope inequality at every time |
| Theorem 1.1, sharpness | Correct | Harmonic dimension, trial space, both limits, order of the limits in d and s |
| Theorem 1.2 and two-step bound | Correct | Both Young constants from scratch, the convexity steps, 1.0055 > 1 |
| Comparison with Goel, low dimensions | Correct | Averaging law, Barta function, the range 2 ≤ d ≤ 14 |
| Entropy bound | Correct | Relative entropy identity, limiting case a = 0 |
| Second proof on a cycle | Correct | Determinant, variance, Hölder exponent, passage to unbounded sets |
| Transforms, gases, Gaussian field | Correct | Constants, cumulants, determinant order |
| Counting and growing zeta exponents | Correct | Layer formula, both limits |
| Lemma 8.2 and Theorem 8.1, fixed dimension | Correct | See below |
| Theorem 9.1 and Corollary 9.2 | Correct | See below |
| Ball counting and products | Correct | Cutoff degree, shell bound, cancellation of volume terms |
| Trees, Tutte polynomial, operator K_q | Correct | Moments, Fredholm series, trace identity, size inequality |

## The two claims singled out

**Sharpness across dimensions.** For fixed s the upper bound H(s) holds for every domain in every dimension. The ball trace reaches H(s) from below as d grows, by one angular sector of degree aD. The rate then follows by letting s tend to zero after the dimension limit. The result concerns one constant for all dimensions and says nothing about a fixed dimension. The paper keeps these apart.

**Fixed dimension.** Luttinger reduces the best rate to a minimum over time for the ball. The point to attack was whether the minimizing time could be shorter than Lemma 8.2 allows. The argument is sound. Since F_d(y) ≥ F_D(y) for multiples D of d, one moves to a dimension where the lemma applies and gets an excess of order d^(−2/9), larger than the order d^(−2/5) already attained. The minimum of x/45 + 2^(1/3) α x^(−2/3) is x_*/18 at x_*.

**Theorem 9.1.** The angular expectation is an exact identity. Its normal limit has variance u/sinh(2u), the quotient of radial sums is controlled in three regions, and the critical factor exp(−(2^(4/3)α/9) z^(4/3)) follows from the change 2y/9 in the Airy argument.

## Suggested addition

**The limits in Sections 8 and 9 are approached slowly, and a reader testing them will notice.** At fixed y the logarithm of the ratio in (9.1), true value over formula, decays like d^(−1/3).

| y | d = 100 | 1000 | 10^4 | 10^5 |
|---|---|---|---|---|
| 0.3 | −0.069 | −0.078 | −0.052 | −0.029 |
| 1 | −0.387 | −0.299 | −0.180 | −0.096 |
| 3 | −1.663 | −1.211 | −0.714 | −0.377 |

For the best rate, the error of the three-term formula times d^(3/5) is 0.44, 0.34, 0.24, 0.16 and 0.11 for d = 100 to 10^6 in powers of ten. It tends to zero as claimed. The two-term formula is closer up to about d = 10^4, and the minimizing time is still seven percent below its limit at d = 10^6. One sentence after Corollary 9.2 would prevent misreading. These values are floating point.

## Spectral powers

* Proposition 4.1 now quotes Goel's Theorem 3.2, (3.3), in full. The conversion with s_1 = n/(6x) and r = n/(6z) is right.
* The weighted factor 6 + 1/v is used correctly, since x ≤ a and z = av. The condition W ≥ 1 with shift B(1 − 1/W) is what the proof gives.
* W > 27 at p = 7/2 is proved by a lower bound of 27.008. The true value is 28.01. Then β(1 − 1/27) = 1.3706 > 1.37, and W increases with p.
* The planar target 4.32 is right (4.3215 with 2.4 in place of the Bessel zero), and the proof that this zero exceeds 2.4 is complete.
* The guard now stops the program under `python -O`. The ordinary run passes. The eight pages rebuild without warnings and match the shipped text.

## Computations

* Theorems 1.1 and 1.2 on 400 random boxes in dimensions 1 to 8 at 300 times each: no violation.
* Ball traces from Bessel zeros for d = 20, 60, 160, and from Olver's uniform expansion up to d = 10^6. The fixed-τ limit agrees to five decimals at d = 10^5.
* The bounded errors in the ball count and in the shell estimate stayed bounded from d = 100 to 10^5.
* Trace identity for K_q at q = 0.4, n = 2 to 5, by recursion, by zeros and by sampling.
* The programs check_heat_slices.py, check_heat_graph.py, certify_gw.py and audit_heat_explicit.py pass.

## Sources and literature

Opened and matched: Harrell and Hermi (4.8) and Conjecture 4.2, both p. 1538; Janson (35), (36) and (80); Chen, Dafnis and Paouris, Theorem 1; Frank, Corollary 6. Not opened in this round: Klein, Landau and Shucker, Domanov, Dovgal et al., Wang and Zhang, Perrot and Pham, Miranda et al.

A limited screen of recent Zenodo and arXiv listings on heat traces found no other statement of the rate πe d/6 or its sharpness. The nearest preprint, Goel's high-dimensional one (version 3, already cited), treats counting ranges and sectional traces. MathSciNet was not searched. **Priority stays open.**

## Open

* A human referee for Paper 1, starting with Section 9 and the product comparison.
* The planar spectral square. The present method cannot reach it even at zero shift.
* Novelty of the transfer theorem and the interval threshold in the companion.

Confidence is high for Sections 2 to 8 and the trees, and fairly high for Section 9, whose estimates are longer.
