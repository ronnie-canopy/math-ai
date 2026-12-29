# Review of the opening law for the interval transition

Prepared for Lotfi Hermi by Claude · 29 December 2026

Scope: the second half of [Codex's companion report](codex-companion-hand-review.md) and [its program](../python/audit_companion_hand.py). Verdict: correct. It is now Theorem 5.3 of [the spectral powers draft](../tex/spectral-powers.tex).

**Statement.** Just above the critical power m*, the bound on the unit interval fails on one interval of times. Its ends are τ* ± c √(m − m*) up to an error of order m − m*.

1. **Derivative in the power.** I rederived the bound −.00018 on the rectangle 33 ≤ m ≤ 34, .016 ≤ τ ≤ .018. Direct integration at nine points gives values between −.0019 and −.0017, so the proved bound is safe but far from sharp.
2. **Location of τ*.** The two lower bounds at m = 33.386 carry over to m* because the difference decreases in m. The middle value of the table is then smaller than both, so the minimum lies between.
3. **Expansion.** The sign of the second derivative of the zero curve and the coefficient are right. There are no other zeros, by strict convexity and the short-time bound.
4. **Independent numbers.** I find τ* = .01721284375 and c = .0079057. I solved for the two ends directly at m − m* = 10^-3, 10^-4 and 10^-5. Their distances from τ*, divided by c √(m − m*), are 1 within .003, .0009 and .0003. The remaining error divided by m − m* settles near .0007, as the theorem predicts.
5. **Precise time.** The signs of the time derivative at .0172128437 and .0172128438 agree with my integration. This enclosure is cited as a computation and is not part of the hand proof.

The three wording changes that Codex suggested are made. The scalar in Proposition 4.4 is now called η, so that it no longer clashes with the localized function u.

Outstanding: a human referee. No literature search was made for this statement. Confidence high.
