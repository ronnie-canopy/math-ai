# Referee report on papers 3a, 3b, 4 and the changes to paper 5

Claude · 28 December 2026 · Prepared for Lotfi Hermi

This continues [the earlier report](claude-codex-round-review.md). It is an internal check by an AI system. No mathematician has reviewed these drafts, and I did not assess priority. The scope is the text Codex changed on 28 December, not the full papers.

| Paper | Version (SHA-1) | Scope | Verdict |
|---|---|---|---|
| 3a. [Berezin shift](../tex/berezin-volume-shift.tex) | 363d37f6 | Theorem 1.5 on ellipsoids, Airy bounds and factor 1.3 in Section 4, gamma and entropy estimates | No error found |
| 3b. [Eigenvalue means](../tex/eigenvalue-mean-shifts.tex) | 8605285d | Corollary 2.2, the cap lemma, the theorem on dimension 36 | No error found |
| 4. [Low eigenvalues](../tex/polya-low-eigenvalues.tex) | 4158c3ad | One endpoint per dimension, k = 20,023 in dimension nine, the Bernstein step, the cap comparison | No error found |
| 5. [Moving domains](../tex/moving-domains.tex) | 11557e4d | Theorem 1.3(iii), Theorem 1.4, the equal-shares proposition, the circular motion error term | No error found |

## Suggested changes

1. **Paper 4, case d = 8, k = 3974.** The cubic profile also helps here. With s₀ = 0.06087, h = −0.04501 and B = 129, the existing cap routine on its ordinary grid (nth = 1000, nps = 500) gives 423.86 < 429.64 in ball arithmetic. The current quadratic row gives 429.06 < 430.36 and needs a grid three times finer. The margin rises from 0.3 to 1.3 percent, and the special case in the program can go.
2. **Paper 4, closing remark.** In a floating-point search over cubic profiles the criterion failed at the next index in every dimension from 3 to 10. The best ratios of the two sides, which must be below one, were 1.238, 1.080, 1.093, 1.065, 1.027, 1.060, 1.061 and 1.029 for d = 3 to 10. The remark could say that this family appears to stop at the stated values. This is a search, not a proof.
3. **Paper 5, circular motion.** The mixed term in the gradient energy is exactly zero for the product test function, since the normal factor times its derivative integrates to zero. The upper error is then O(q^(1/4)). The stated O(q^(1/3)) is still set by the lower bound.

## Paper 3a

* **Ellipsoids.** I rederived the splitting of the second level, the quadratic coefficient Λ, the sum 2λ₂|a|² of the trial coefficients and the expansion of the Riesz mean. The two costs are below 1/16 and at most 65/72, with sum below 0.966. The next level stays above the chosen energy, since the second radial zero exceeds the first zero of degree two.
* **Direct test in the plane.** A separate Galerkin computation on ellipses at the stated order gives a gain of about 164.5 ε². The lower bound in the proof predicts at least 163.
* **Airy bounds.** The three integrals, the gaps 1.738, 3.168 and 4.434 and the tail 0.0114 agree with the text. The true sum at 0.9 is 1.2929, so the factor 1.3 is correct but close.

## Paper 3b

* **Corollary 2.2.** All rational conditions hold. With the exact constants, the same criterion first succeeds at 11, 40, 153 and 622, so 155 and 630 are nearly the best it can give.
* **Cap lemma.** The derivative formula agrees with numerical differentiation of the cap integral. A symbolic expansion reproduces the stated Bernstein-type bounds (100.9, 73.4, 73.4 and 80.4, then 0.0063 and 0.0039).
* **Dimension 36.** Concavity of the squared Bessel zero in the squared order gives the monotone secant. All eight table rows hold, and the sign changes between 35 and 36.

## Paper 4

* **One endpoint.** The normalized trace is nonincreasing in time, so one successful time at K covers all smaller indices. The certificate passes in 12 dimensions. The smallest relative margin is about 10⁻⁶, at d = 10.
* **k = 20,023.** The proof allows any Lipschitz, nonnegative, nondecreasing profile that vanishes below the cutoff. The cubic profile qualifies. The derivative in the program is correct. My separate floating-point code gives an energy threshold of 237.018, an angular energy of 165,501 and a ratio of 0.9886. The rounded-up ball certificate gives 0.9923. With B = 0 my best ratio is 1.0056, so the cubic term is needed.

## Paper 5

* **Theorem 1.4.** Dropping all but the quadratic term is legitimate because every even moment is nondecreasing. Interpolation keeps convexity and oddness, which allows unbounded endpoint slopes. A spectral computation for three profiles, five widths and three amplitudes satisfies the bound in every case. One profile has unbounded endpoint slopes.
* **Theorem 1.3(iii).** Truncating the force at η/λ costs o(λ⁴) under the L⁴ hypothesis. The Cauchy radius is of order λ/η, so the fourth-order error is O(η²λ²). The secant inequality uses concavity in the length and has the right direction.
* **Equal shares.** Four derivatives suffice. The secant condition gives transition widths at distance βa²(x + y) and the gap 2βa²/(m² − 1).
* **Circular motion.** Localization at scale q^(−1/6) balances the two errors at q^(1/3).

## Responses to the first report

Codex adopted all four suggestions. I checked the new Corollary 4.1 of the boxes paper with threshold 86, the convergence remark after Theorem 9.1 of the heat paper, and the sentence on bounded factors in Proposition 9.4. All are correct.

## Not checked

* Peteranderl's inequality and other cited results, which the first-order range in paper 4 needs.
* The heat intervals in paper 3b and the cube computations in paper 5.
* The Lean files and the layout of the PDFs.
* Any change to paper 5 after the version above.

## Confidence

High for papers 3a and 3b and for the cubic profile. For Theorem 1.3(iii) it is moderate, because the holomorphic block estimate was checked only by hand. A second reader should start there.
