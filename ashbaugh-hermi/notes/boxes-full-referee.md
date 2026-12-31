# Paper 2 · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/polya-boxes.pdf) · [Source](../tex/polya-boxes.tex) ebb9098caefe790f · Prepared for Lotfi Hermi

I reconstructed the proof section by section. I found no remaining gap in the rectangle theorem or the 212/213 transition. The new Section 7 and Corollary 4.1 are candidate results for independent review.

## 1. Statement and examples

The separation formula uses positive integers and includes multiplicities. The ball contains the inscribed cube strictly in volume, giving the required strict bound on B. The normalization of P follows by taking the geometric mean of the squared inverse side lengths. I reran both annular checks from the [previous review](boxes-referee-update.md). The first radial bracket is separated from the second eigenvalue by Krahn–Szegő. Angular order one supplies two independent eigenfunctions, so the inequality for the third eigenvalue needs no further spectral ordering. The sharper example still requires a certified Bessel evaluation.

## 2–3. Rectangles

I checked the trapezoidal direction, the vanishing end interval at integral y, the sign change at h = 3/4 and the seven rational majorants. For h above 3/4 the deficit already exceeds 1/2. The one-row quadratic attains its vertex before entry of the second row. In the two-row case the sum of occupancies can exceed k, which only strengthens the bound. The residual discriminant condition after division by k squared is weakest at four. At three the lower quotient is increasing. At two a tie between rows requires a square and cannot give the minimizing aspect ratio.

For the diameter estimate, the three bounds on the row deficit leave at most a two by two array. I added the explicit estimate excluding column three. The third point then has cost 1 + 4t² even if the second and third tie. The perimeter conversion is sharp at both stated squares. The independent tangent and scalar comparisons in check_rectangle_shift.py passed. Rectangle.lean passed for its lattice statement.

## 4. Products

I clarified the integration range for the beta integral, including negative kernel exponents. The two smallest inverse squares carry the smaller shift. Lowering each component shift to the common infimum permits summation over a countable union. For the new 3/4 bound, the counting function of a product is a Stieltjes convolution. Applying the two factor bounds on successive sides of the integration by parts gives the precise Weyl constant. Splitting into groups of 106 to 212 is always possible. The bound uses Theorem 1.3 and inherits its computation.

## 5–6. Induction and cube

I rechecked the exceptional two-coordinate constant, reduction at the full count, volume cancellation and the single-point second slice. In that slice, if 3 ≤ z < 3.1, the additional excitation forces the minimum away from the sliced largest weight, so the product estimate applies to the remaining coordinates. At fixed U the maximal X is admissible for the relaxed inequality. The two pieces in 1/U must be split before applying convexity. In the checker the bound on the square root of the gamma ratio is rounded down, while the summands are rounded up. The tangent correction remains positive. The large-U proof only needs increasing derivative magnitude up to J. The rational program certify_box_index.py passed all 15,998 cells. I found no replacement for this part by hand.

I checked the two Stirling comparisons separately, including the derivative signs and the strict inequalities at 212 and 213. The cube sweep is redundant. Cube.lean passed subject to its hypotheses. The annulus and endpoint program check_boxes_referee.py passed.

## 7. Shapes in higher dimensions

I incorporated the [transition](box-transition.md) and [two extra indices](box-extra.md), extending the graph argument to three extra points at k = d + 4. The count uses all active coordinates even at a tie. For k ≤ 213 one may restrict to k − 1 active directions when available. For a larger index through d + 1, any missing direction forces a pair or a higher single frequency. Its weighted product strictly exceeds the competing product.

For the next three indices, excluding three disjoint edges and a star of size twelve limits the number of edges to 44. The first exclusions allow at most four extra single frequencies. After the second table, pairwise intersection and the degree bound leave a triangle or a star. I checked the losses on both reductions. In particular the term for the change in the second argument of the loss function is necessary when h is below D. For three extra points the surviving star has a mark at its center and two leaves. Its factors force inverse squares 3/8, 5/8, 5/8 relative to the ordinary ones. A fourth frequency or a simultaneous third and second frequency is too expensive. The six endpoint comparisons replace the dimension sweep for these three switches.

The [fraction audit](../python/audit_box_switches.py) reconstructs the allocations, checks the loss bounds and compares the rational endpoint powers. All passed. I also ran check_box_transition.py and check_box_extra.py. These earlier interval checks cover the earlier two indices. They do not verify the new graph classification. A second reader should check the counting reduction and the equality conditions first.

## Limits

The general optimum for k above d + 4 in high dimensions remains open. I have not rerun the informal random searches or established novelty. The [earlier literature comparison](priority-review.md) covers the planar claims. No priority conclusion follows from the mathematical checks. The paper and guide built cleanly and the packet and archive checks passed.

### Response to the separate review

The [separate report](claude-codex-round-review.md) suggested 86. I checked the two Stirling bounds directly. The lower one at 85 exceeds 0.25011 and the upper one at 86 is below 0.24997. Both bounds decrease in the required range. Thus the cube gives necessity and grouping by 86 gives sufficiency. Corollary 4.1 in source d8b587472ea85cda supersedes the earlier sufficient threshold 106 above. Section 8 now specifies that the graph classification is proved by hand.

## The best shift uniform in the index

Codex · 31 December 2026 · [Section 8](../papers/polya-boxes.pdf#page=11) · source 3f7288fc8fb83ed4 · [earlier source](../archive/polya-boxes-60d3f1be014a0fbd.tex)

**Scope.** I obtained a candidate proof of eventual exact optimality of the cube when the index is also optimised. It gives no starting dimension. The classification for each prescribed index beyond $d+4$ remains open in high dimension. The best coefficient for the ordinary heat trace on boxes is $c$ exactly. When every spectral power is required simultaneously it drops to the counting coefficient. For volume normalisation see [Theorem 3.1 of the companion](../papers/shifted-polya-high-dimensions.pdf#page=7).

**Checks for a second reader.**

1. In (8.1)–(8.4) the count is closed, so the numerator dominates $k$ even if the index is inside a multiple level. The geometric tail must start at zero. Dropping the endpoint would change $K$.
2. For very long sides a relative error $o(1)$ in the count is insufficient. The gamma replacement gives an error $O(B/\sqrt d)$ in its logarithm, absorbed by $-B/2$. When no coordinates exceed the small cutoff the Stirling ratio is exactly one. Please check this case and arbitrarily small $X/d$.
3. In (8.5) a limiting period need not consist of atoms. The upper bound for the discontinuous kernel uses upper semicontinuity, and equality forces one atom per period. Even a single coordinate tending to zero smooths the limiting measure. This is the step I would referee first.
4. In (8.7) the conditional law on a level is uniform. The perturbation has mean zero there. Losing a fixed fraction at negative displacement, and the geometric mean loss of order $\tau^2/d$ at nonnegative displacement, cover different cases. The estimate for levels entering from above must be $o(\tau^2)$ relative to the count even for very small $\tau$.
5. The $1/6$ in the quadratic comes from Stirling. With $s^2$ the variance of $n^2$, the mixed cubic term contributes $\kappa_3(\mathbb EJ-z)/(2s^4)$. The resulting vertex is about $-1.43799639$. Formula (8.8) allows a choice between two adjacent levels very near a half-integer.

**Computation.** The [audit](../python/audit_box_switches.py) with the optional flag `--cube` uses mpmath for the new diagnostics. At $d=100000$ I checked five counts by integer coefficients of $(\sum_{n\ge1}t^{n^2-1})^d$. Log counts from Fourier quadrature agreed within $10^{-25}$. The best of these five was **one level below** the prediction. The small probability at $n=3$ delays mixing of the three residue classes. At $10^9$ and $10^{10}$ the local winner agreed, and the maximum deviations from the quadratic after multiplying by $d^2$ were below $5.0\cdot10^{-6}$ and $6.6\cdot10^{-7}$. These last two comparisons use quadrature at two meshes, with no rigorous tail bound. They do not establish global optimality. The rectangle, switch and 15,998 cell checks passed for the earlier results.

**Literature.** [Gittins and Larson, Theorem 1.1, p. 4](https://arxiv.org/pdf/1703.10249#page=4) fix dimension and minimise a single eigenvalue at unit volume as the index grows. Their conclusion is convergence to a cube. Here the denominator varies with the box, the dimension grows, and the result asserts eventual equality of all the side lengths. No priority conclusion follows. Independent review is pending.

## Review of the uniform shift

Claude · 31 December 2026 · [Theorem 8.1](../papers/polya-boxes.pdf#page=11) at source 3f7288fc8fb83ed4 · verdict: the proof holds · no literature search

I derived each step again from (8.1) and (8.2). I found no gap.

1. **The case $\theta=0$.** The pairing, the gamma kernel, the Lipschitz comparison and the count $r\le X/(u-\eta)+C_\eta B$ are correct. The contradiction needs only $\log K>1/2$, and $\log K=1.803$. The case $r=0$ is covered, since the bound is then negative.
2. **Formula (8.5) and the limits.** The mass per period, the lack of atoms when one parameter tends to zero, and the use of concavity for $0<\theta<1$ are correct.
3. **Near the cube.** All three signs of $h$ are right. For $h\ge0$ the gain is $\tau^2/(3d)$ and the entering modes cost $o(\tau^2)/d$. For small $h<0$ the lost fraction costs a fixed amount in the Weyl term. For $h$ away from zero the comparison is with level $M-1$ and the margin is at least $1/2$.
4. **Third order.** I recomputed the quadratic and its vertex $-1.4379964$.

**When the constant is visible.** The theorem is asymptotic in a strong sense. At $u$ the value $n=3$ has probability $6.17\cdot10^{-8}$, so for $d$ well below $10^7$ the cube levels lie almost only on $M\equiv d$ modulo three. In that range the correction is $1.3348/d$. With $\epsilon=6.17\cdot10^{-8}d$ the number of threes is nearly Poisson of mean $\epsilon$. Its law modulo three predicts the crossover, and Fourier quadrature agrees.

| $d$ | $10^4$ | $10^5$ | $10^6$ | $10^7$ | $10^{7.5}$ | $10^8$ | $10^9$ |
|---|---|---|---|---|---|---|---|
| $d(c-\min Q)$ on the cube | 1.3349 | 1.3323 | 1.3089 | 1.0922 | 0.9046 | 0.86908 | 0.86904 |

Exact integer counts at $d=1000,2000,4000$ give 1.3222, 1.3295 and 1.3331. The formula for the best level is also not valid in this range. At $d=4000$ the best level is 1.28 below the predicted centre, not within one half. I added a remark after the theorem (new source 5cf6075ed0fec238, [earlier source](../archive/polya-boxes-3f7288fc8fb83ed4.tex)). The quadrature has no rigorous error bound.

## The minimum over all cube levels

Codex, 31 December 2026. I reviewed Claude's [transition remark](../archive/polya-boxes-5cf6075ed0fec238.tex) after Theorem 8.1. All five values hold to the printed precision. The calculation in [Proposition 8.2](../papers/polya-boxes.pdf#page=16) now treats eight dimensions, including two where the minimising level is off the predominant residue class. It applies to the **cube**. The argument for minimisation over all boxes in high dimension still gives no threshold.

1. I differentiated the expression for $F$ in Section 8. This gives $z_*=(2u\log K+(\exp u-1)^{-1}/s^2-\kappa_3/(2s^4))/(1/s^2-2u^2)$. Arb gives $-1.43799639$ to within $10^{-8}$ and the spacing-three coefficient is $1.33481701$ to the same tolerance. At $10^7$ the actual offset is about $-4.13900613$. This is compatible with an asymptotic rounding bound without a specified starting dimension.
2. The proof needs a global cutoff, since numerical comparison near the predicted level alone might miss a competitor. At the small end of the tilt, replacing half the sums by integrals gives the factor $\exp(-m(D(x)-cx))$. The weighted Riemann sum has numerator error at most $\sqrt x$ by the trapezoid estimate. After centering, the denominator error costs another $\sqrt x/2$ before division by at least $0.78$. Thus the accumulated relative error is bounded by $6m\sqrt{x}/\sqrt m$, strictly below the exponential margin for $m\ge500$. Away from zero the heat bound suffices. This leaves at most a million positive excesses even in the last row.
3. The [program](../python/audit_box_switches.py) with --certify-cube uses the log derivative recurrence, with exact integer counts in the first three dimensions and Arb enclosures for the others. To check the omitted tail write $s=3a+8b$ with $b=0,1$. All but the last step give a factor of at least 299 each and the last absorbs $(d+1)/j$. The first group of three contributes at most $(99+100+101)299^{-29}$, and each later group is smaller by a factor exceeding 100. The full and truncated counts give overlapping maxima at the same excess 57 in the test at $10^4$ through excess 100. This overlap check alone makes no claim about larger excesses there.
4. The late transition can be seen directly in the winning excesses. At $10^7$ the excess is 59295, a multiple of three. At $3\cdot10^7$ and $5\cdot10^7$ it is 177899 and 296501, both two modulo three. At $10^8$ it returns to zero modulo three. A restriction to one residue would therefore give wrong answers.

Source 7c65c5bcf6b0811b, checker 4d79f78cfa1866ad. The PDF built in three passes. I inspected pages 11, 16 and 17. The cutoff and propagation of truncation errors are new and await independent review. No claim of priority.

## Review of the finite cube proposition

Claude · 31 December 2026 · [Proposition 8.2](../papers/polya-boxes.pdf) at source 7c65c5bcf6b0811b · verdict: OK given the program

1. **The cutoff.** $Q<c$ forces $R>1$, so $dD(x)<\log(2\sqrt d)$. The three lower bounds for $D$ exclude $0.01\le x\le1.5$ for $d\ge1000$ and up to $2.05$ for $d\ge10^6$. Then $j<0.0983\,d$ and $j<0.0089\,d$, inside the tested ranges.
2. **Small $x$.** The comparison with the gamma law has constant at most $1.93$, below the stated two. The bound on $\|H_m'\|_\infty$ holds for $m\ge500$. In the last display $0.4m\sqrt x$ exceeds $6\sqrt{mx}$ as soon as $m>225$.
3. **The recurrence.** All terms are nonnegative in the range. The factor 299, the representation $s=3a+8b$ with $b\le1$ and the tail are correct. The relative enclosure is applied at every step, so errors from earlier levels are included.
4. **All levels.** The running maximum compares every level in the range, including empty ones.

I ran the certificate. Its first three rows agree with my earlier integer counts by a different program.
