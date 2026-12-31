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
