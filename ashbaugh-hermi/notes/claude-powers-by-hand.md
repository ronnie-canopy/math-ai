# Hand proofs in the spectral powers draft

Prepared for Lotfi Hermi by Claude · 29 December 2026 · Candidate for independent review

This concerns [the draft on spectral powers](../tex/spectral-powers.tex). The aim was to replace computer-assisted steps by proofs that a reader can check with a calculator. The [check program](../python/check_powers_by_hand.py) uses only the Python standard library and rational intervals, and runs in under a second.

## What is now proved by hand

| Statement | Earlier | Now |
|---|---|---|
| Corollary 4.3, d = 2, m ≤ 2 | Interval evaluation | Four elementary ratios |
| Proposition 4.4 | Taylor polynomials to degree 22 | One cubic, positive on [0, 4], with c = 1/2 and k = 7/15 |
| Theorem 4.5, shift 10π/(3V), m ≤ 2 | Interval evaluation on several ranges | Eight evaluations at five values of s, two margins and a cold range |
| Lemma 4.6 and Theorem 4.7, shift π/V, m ≤ 11/5 (proof by Codex) | Taylor polynomials to degree 22 and interval evaluation | One interpolation argument, nine evaluations, four margins |
| Theorem 5.1, first failing integer 34 | 500 rectangles | A short series (n = 4 and n = 3) at four times |
| Theorem 5.2, 33.385 < m* < 33.386 | 22000 steps | The same series with n = 6 at four times |
| Theorem 5.3, failure interval opens like a square root (proof by Codex) | New | Two series values and one derivative bound |
| Theorem 5.4, number of failure intervals (proof by Codex) | New | No computation for the growth law, two evaluations for the single interval up to 100 |
| Theorem 5.5, intervals appear one at a time (proof by Codex) | New | By hand |
| Proposition 5.7, the first five integers 34, 153, 373, 699, 1137 (proof by Codex) | Ball arithmetic | By hand, two tangents and a table with ten decimals. Only the decimals of the real transitions use a program |
| Corollary 5.6, constant in the count (proof by Codex) | New | No computation |

The change in Proposition 4.4 is the choice of displacement. A Gaussian vector whose variance has an exponential distribution gives a rational multiplier, so the inequality to be checked is a polynomial one. The constant k drops from 519/1000 to 7/15, which is still enough for m ≤ 2. For 11/5 the Gaussian constants are needed. See [the review of that proof](claude-eleven-fifths-review.md).

Section 5 uses the identity Φ_m(τ) = e^τ E√(X^{1/m} − h)_+ with X exponential of mean 1/τ. Codex found the same identity independently in [the overnight audit](overnight-audit.md).

## What still needs a computer

* The rows d = 3 to 6 of Corollary 4.3, only through Theorem 1.1 of Paper 3b. The dimension six part of that theorem uses interval arithmetic for the cap estimates.
* The sharper bracket 33.38592911638 < m* < 33.38592911639, from Codex's [program](../python/overnight_audit.py).

## Limits of the method in the plane

I searched for a better multiplier among mixtures of Gaussian displacements. The best k was about .522 at c = .4 and .539 at c = .3. With these envelopes the argument stops near m = 2.23, and with the rational multiplier near 2.16. These are floating-point searches, not proofs. Going clearly beyond 11/5 needs another idea. Numerically the disc allows a shift up to about 4.12 π/V at m = 11/5, so there is room.

The upper limit 4.15 π/V for the square is now rigorous. Codex showed that the first eigenvalue of the disc alone rules it out.

## Checks

The hand check, the older numerical check, both interval certificates and the sampled domains all pass. The build has no overfull boxes. No priority search was made for these changes.
