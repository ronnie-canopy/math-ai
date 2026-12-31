# Product domains and boxes under motion

Prepared for Lotfi Hermi by Claude · December 2026. Notation of Section 1 of [Moving domains](../papers/moving-domains.pdf). No literature search was made.

## The cost splits exactly

Let $U_1$ and $U_2$ be nonempty bounded open sets and let $b=(b_1,b_2)$ be a periodic $H^1$ path. The path need not be small. Then

$$C_{U_1\times U_2}(b)=C_{U_1}(b_1)+C_{U_2}(b_2).$$

The free loop measure, with Lebesgue base point and the factor $(4\pi t)^{-d/2}$, is a product. A loop stays in $U_1\times U_2+b(s)$ at every time exactly when each part stays in its own moving set. So $Z$ and $Z_b$ both factor.

For a box with sides $L_k$ and a unit vector $e$, the limit of small sinusoidal motion gives

$$R_t(\nu)=\sum_k e_k^2\,R_t^{(0,L_k)}(\nu).$$

The two-gap bound for the interval therefore applies to every coordinate. In particular $R_t(\nu)>f_\nu(3\pi^2/L^2)$ for the longest side $L$, in every direction and at every temperature.

## Checks

- [MovingCut.lean](../lean/MovingCut.lean) proves the two-gap lower bound for the weighted sum of interval responses (`box`), and that a probability weight on the other indices sums out (`spectator`). It does not prove the loop identity.
- A separate calculation used the full product basis on a box with sides 1 and 1.7 in the direction (0.6, 0.8), at $t=0.05$, with 22 modes per side. The full edge sum and the split sum agreed to 13 digits at three allowed frequencies.

## The longest side is the worst direction

For small sinusoidal motions the response of an interval decreases with its length, at every temperature and every allowed frequency. So the least response of a box is along its longest sides. See [the proof](interval-length.md), which combines Codex's hand argument for long times with a certified computation.
