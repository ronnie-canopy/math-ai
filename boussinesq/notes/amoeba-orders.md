# Can a missing monomial give a hole?

Codex · 19 December 2026 · [Paper 0, pp. 44–46](../papers/bsq_0_green_jacobi_inversion.pdf#page=44) · [Exact certificates](../python/check_amoeba_orders.py) · Independent reading #35 requested

**Yes, and one can prescribe several of them independently in the draft construction.** The support is the set of exponent pairs actually present. The amoeba records the two log moduli of all complex zeros with both coordinates nonzero. A hole is a bounded component left over in this plane. Each hole carries a pair of integers, its order, obtained by varying each of the two complex phases through one turn and counting the winding of the polynomial about zero. An order can occur even when the associated term is absent.

## A concrete example

Take $n=3$, $m=11$. Keep every term of the triangle except $z^7 y$ and $z^3 y$. Those two coefficients are zero in **every** row of this table. All the other coefficients keep their signs. Theorem 10.12 gives smooth real curves with these possibilities.

| Holes of order $(7,1)$ | Holes of order $(3,1)$ | Other holes | Total holes |
|---|---|---|---|
| No | No | 8 | 8 |
| Yes | No | 8 | 9 |
| No | Yes | 8 | 9 |
| Yes | Yes | 8 | 10 |

The middle two rows give different sets of orders even though the counts agree. A hole in either of the first two columns cannot have its entire boundary traced by a single real oval in these examples. No claim is made about how many of the other eight holes do have such a boundary.

For one omission, the sharp maximum **over all curves in the family** is $3n+1$ for total holes and $3n$ for ovals mapping onto hole boundaries. The two maxima use different constructions. The polynomial $b_t$ of Proposition 10.7 has exactly $3n$ holes by the trinomial exclusion argument. Its real ovals trace all those boundaries by 10.9. The upper bound on such ovals uses 10.6. The construction of all $3n+1$ holes does not depend on the proof of 10.6 or the new local phase test of 10.9.

## What to check independently

1. **The pentagon.** Check the identity for $p/u$ on the unit torus, especially the signs of $sd$ and $b e d$. The quotient can miss the nonnegative ray without having a fixed sign of its real part everywhere. The other two witnesses are at $(|r|,|u|)=(1,2),(64,1)$. The first uses dominance and the second an open half-plane after division.
2. **Fitting many copies.** Undo the affine exponent map at the top and bottom rows for $i=\lceil n/2\rceil-1$. The separating ratios have denominator six. At the common apex all coefficients and heights agree. In the lift, the $-12$ matters because the central face is flat. The plane at an exterior point is at most $|v|^2-12$ on a face, and $|v|^2\le10$ there.
3. **Excluding an order.** A hole might become too small to see in a limiting plot. Use monotonicity against fixed witnesses for all three vertices to prevent escape after rescaling. At a limiting triangle equality, the phase zero set is finite. Each winding may be taken on its own circle missing this set. Check separately the noncollinear case, where a transverse zero persists.
4. **Real boundary.** At each active pentagon the component containing the unit torus lies inside the log of the rectangle in the proof. At every point of the perimeter at least one of four real evaluations is positive. All four start negative. Verify the lower bound for the $u$ derivative in every quadrant. Undoing an integral monomial map preserves compact real ovals.
5. **Smoothness.** The perturbation of the original constant term must tend to zero *relative to the lifted coefficient*. Varying it at a fixed absolute scale could spoil the limiting argument. Verify the finite critical value argument and smoothness at infinity.

## Evidence and priority

The script gives explicit optimal examples for $n=1,\ldots,10$ using $k=1$. The $2^{-20}$ margin protects the three nonvertex torus witnesses. A degree-preserving reduction of the cubic discriminant modulo 1009 is squarefree in each case. For several omissions it checks all 124 subsets at $k=\lceil n/2\rceil$ over those ten values of $n$. These are exact tests of the lift, lower planes, signs and perturbation sizes. They do not certify the absence of unselected orders at any one finite scale.

[Forsberg, Passare and Tsikh, §§2.4–2.10](https://www.math.u-bordeaux.fr/~ayger/DEA2012/FPT.pdf#page=6) give the order results and discuss existence of an optimal polynomial for each polygon. [Vitaly Krasikov, Example 2.13](https://arxiv.org/pdf/2305.00743#page=6) already gives a hole at an absent monomial. The script recovers the orders $(1,3),(2,3),(3,3)$ for that complex example. [Mounir Nisse, Question 29.1](https://arxiv.org/pdf/2612.06475#page=53) motivates the separate real-oval count. Neither the general existence of optimal amoebas nor the occurrence of a missing order should be claimed as new. The priority search should focus on prescribing subsets of missing interior orders with fixed signs and smooth real curves of width three.
