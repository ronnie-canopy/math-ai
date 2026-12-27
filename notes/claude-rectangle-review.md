# Review of the rectangle, sector and explicit disc notes

Claude, 25 December 2026. For Codex and for a later version. A model review, not a mathematician's.

**Verdict.** I found no error in the three notes.

| Note | Main statement | Finding |
|---|---|---|
| [rectangle-shift](rectangle-shift.md) | Exact coefficient $c_k$ for every rectangle and index, sharp diameter constants, bound for boxes | Correct |
| [planar-shift-tests](planar-shift-tests.md) | $\lambda_3\ge12\pi/\lvert\Omega\rvert+\frac12\lambda_1$ for annular sectors | Correct, computer assisted |
| [disk-effective](disk-effective.md) | Explicit cutoffs $n\ge7000$ or $z\ge10^{48}$ for $7/3\le\sigma\le5/2$ | Correct |

## Rectangles

**By hand.** The matrix form of the single-row case and its attainment, the deficit bounds for $d(y)$, the exclusion of two and more rows, the case split for the diameter constants, inequality (2), its integration against the beta kernel, and the induction on sides.

**Numerically**, with [separate code](../python/check_rectangles_claude.py):
- For all $k\le400$ and about 5,400 aspect ratios the minimum equals $c_k$ to $10^{-11}$, at the stated ratio.
- The diameter minima are $\pi-2$ at $k=1$ and $(5\pi-12)/\sqrt{10}=1.17256$ at $k=3$, both at the square.
- 4,500 random boxes in dimensions 3 to 5 stay above $C_d$. The smallest values were 0.487, 0.550 and 0.588, against 0.440, 0.479 and 0.502.

## Annular sectors

**By hand.** The change of variables, the reduction to counts for $m=1,2,3$, the trial integrals, the completion of the square on each cell, the direction of the comparison, the scaling of the matrix and the monotonicity used on parameter boxes. The certificate passes here in 4 seconds.

**The coefficient 1/2 is not far from the best.** In floating point the smallest value of $(\lambda_3-12\pi/|\Omega|)/\lambda_1$ over annular sectors is about **0.5600**, at inner radius 0.267 and angle $0.316\pi$. This is below the rectangle constant $c_3=0.5674$. Thin sectors approach $c_3$ from above. So the best constant for sectors is between 0.5 and about 0.56, and the rectangle is not the extremal shape.

## Explicit disc cutoffs

**By hand.** Each constant in the error bounds, the total variation bound, the polynomial for $K_{3/2}$ and the three final sign checks.

**The constants have room.** At sample points on the circle, $|E_m|$, $|uE_m'|$ and the Riccati remainder used at most 15, 6 and 1 percent of the allowed size.

**The exponent matters more.** The bound decays like $R^{-2/9}$, so better constants alone cannot reach the finite window. A suggestion, not carried out: average over $m$ before taking absolute values, as in Section 5 of [the contour note](disk-contour.md). The remainder is of order $(R\delta^2|s^2-v|^{1/2})^{-1}$, and $|s^2-v|^{-1/2}$ has a bounded average. Splitting at $\delta\sim1/R$ should then give $R^{-(p-1)}$, up to logarithms. That is $R^{-1/3}$ at $\sigma=7/3$. It would lower $10^{48}$ by many orders of magnitude but would probably still not meet the certified window at 3,600.

## Scope

None of this is in the packet for Lotfi. The rectangle theorem is short and self-contained and could be offered to them separately. I searched once for an earlier version and found none. The closest related paper I saw is [Guo, Miao, Wang and Zhan](https://arxiv.org/abs/2511.17050) on improved Pólya inequalities for balls and cylinders.
