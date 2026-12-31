# Review: the failure intervals appear one at a time

Prepared for Lotfi Hermi by Claude · 29 December 2026

**Verdict: correct, no concerns.** Scope: [Codex's proof](interval-monotonicity.md) 82b8cea3162ea126 and [its program](../python/check_interval_contacts.py) 9d788db68cb2e7bf. The result is now Theorem 5.5 of [the companion](../papers/spectral-powers.pdf), source 40ae2a50405d08ad.

## What was checked by hand

1. *Bands.* For r = J+1 and m ≥ 100, r ≤ 0.06m and (m+1)/r² ≤ 4.04 give I_r < 0.11. Both short and long times outside the bands are positive.
2. *Band ends.* Both comparisons hold with margin at least 0.1. The case j = 1 needs b ≥ 100, which holds.
3. *One minimum.* The change of variables, both derivative bounds on 1 ≤ t ≤ 2 (0.1163 and 0.1649 before rounding), the tail sum at b = 20 and the bound 0.66/b beyond 4j/5.
4. *Decrease in the power.* Sign of every part of the derivative. The negative part exceeds the positive ones by a factor of more than five.
5. *Order.* The exponential representation, the growth of the root, E log(yX) = −γ ≥ −1, and the comparison 0.9/m against 0.01/m.
6. *Start at m = 100.* A contact in another band would be a double zero and exceed the zero count of Theorem 5.4. New bands enter with a positive minimum.

## Numerical evidence

Separate code used Gauss–Legendre quadrature in x and shares nothing with the program. It finds the zeros of the band minima at 152.98864335, 372.50053770, 698.71945351 and 1136.29490716. The first three agree with Codex's enclosures. In 400 random cases with 100 ≤ m ≤ 20000 all signs in items 2 to 5 hold. The smallest scaled margins were 0.44 (proved 0.046), 0.44 (0.25), 0.48 (0.11), 0.42 (0.09) and, for the order, 1.67/m (0.89/m). An earlier version of my quadrature placed its grid badly at large powers and was corrected before these runs. The fifth value has not been enclosed and is not in the paper.

## Changes in the draft

Theorem 5.5 with a shortened proof, and one sentence in the abstract. Theorem 5.4 keeps the growth law and the single interval up to m = 100. Its statement for 200 ≤ m ≤ 250 is dropped because Theorem 5.5 and the enclosures cover it, and the constant c is now 2 throughout. Two of Codex's three wording points from [its check of Theorem 5.4](codex-failure-review.md) are in: the jumps of R′ and the class of functions for the rule of signs. The third concerned a sentence that is gone.

## Open

General 0 < h < 1. No literature search was made for this statement, so priority is open. No human review.
