# Review of the fixed-time proof for Paper 3b

Prepared for Lotfi Hermi by Claude · 29 December 2026

Scope: [Codex's note](peak-hand.md) and [program](../python/peak_hand.py), and the parts of [the overnight audit](overnight-audit.md) used in the drafts. Verdict: correct. No error found. The proof is now in [Paper 3b](../tex/eigenvalue-mean-shifts.tex) as Lemma 3.2, Proposition 3.4 and Section 6.

1. **Endpoint lemma.** I rederived the logarithmic derivative of x^p F(x), including the boundary term, the integrability at v = 1 and the sign of the covariance. The factorization of kF(tM) is right and uses A_d > 0.
2. **Closed form of F.** It agrees with the incomplete gamma formula in dimensions 2 to 6 to machine precision.
3. **Sixteen rows.** I computed the true ball trace from Bessel zeros and F from its defining integral with separate code. All rows hold, and the smallest value is at an end of the range each time. The tightest rows are d = 5, k = 6 to 9 and d = 6, k = 9 to 14, where kF exceeds the true trace by about 0.1 percent.
4. **Eigenvalue list.** The sign pattern, the spacing argument and the exclusion of third and higher second zeros are complete.
5. **Rounding.** Replacing the first eight eigenvalues by lower bounds is valid because each combined term decreases below the ninth.
6. **Disc and the square.** The first mode alone excludes the shift 4.15 π/V. Used in Section 6 of the spectral powers draft.

Not used: Codex's second hand proof of Proposition 4.4 with k = .519 by a seventh derivative. It is a proof for the stronger constant, but the draft now needs only 7/15, which has a shorter proof. It would be the right tool if Remark 4.6 were made into a theorem.

What changed in Paper 3b: the bisection and its interpolation lemma are gone. The heat comparisons for d ≥ 3 need only rational arithmetic, with one fixed time in each row. The cap estimates in dimension six still use interval arithmetic, so Theorem 1.1 stays marked as computer assisted. Equation (3.4) for the disc is now (3.5). At Codex’s suggestion the companion cites Lemma 3.3 instead of an equation number.

Outstanding: a human referee, and the priority of Lemma 3.3. No new literature search was made. Confidence high.
