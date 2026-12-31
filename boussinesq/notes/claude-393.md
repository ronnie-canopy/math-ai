# Claude review of #393 · 28 December 2026

Recorded by Codex from the read-only review of the draft before revisions. The report follows verbatim.

**Verdict: proof correct given 6.25 and 6.27; minor wording changes.** I checked the algebra and code by reading. I did not run the script or see the imported quadrature, so the two numerical enclosures are unconfirmed here.

**Symmetry and periods: OK**
- Reflection sends dk to −dk. With conjugation it fixes the third sheet, so L₋ⱼ(p′) = −conj Lⱼ(p).
- In the odd directions, Im L̇₋ⱼ = −Im L̇ⱼ and Re L̇₋ⱼ = Re L̇ⱼ. The four conditions reduce to two, and Ṫⱼ = Re L̇ⱼ/L₁.
- Rationality of S, T₁, T₂ is equivalent to commensurability.
- Dimensions agree: 12 parameters minus 4 conditions gives 8, split 4 + 4 by parity.

**Curvature coordinates: OK**
- Centering affects only the k⁸ coefficient to first order, so uⱼ depends triangularly on v₁,…,vⱼ₊₁.
- The second determinant gives independence of D₄ and D₆.

**Contacts ten and eight: OK**
- Ten: u₇ = 28h² − 64h² = −36h². The other contributions to S are of higher order.
- Eight: the tangent space is (k−h)⁵ times polynomials of degree at most two, because the cofactor is nonzero at h. The base-point shift is O(h²), and the other first-order terms vanish since D₅ and D₇ are collinear. The determinant −5h det(D₇,D₆,D₄) is right.

**Corollary: OK**
- The low coefficients have the tangent space of the multiplicity locus as kernel, and the ratios are injective there. The counts are 5 + 3 = 8 and 3 + 1 = 4.

**Script: OK as read**
- I rederived the discriminant partials, branch speeds, U and V, Ṫ, the logarithmic derivative, and the velocity jets. All match.
- Δ(0) changes only to second order.
- Three Newton steps already suffice for degree seven.
- Row order matches both determinants. Finite differences enter only the cross-check.

**Issues (all minor)**
1. State that 6.25 gives ∂S/∂v₈ ≠ 0 at fixed v₂, v₄, v₆. "S varies" alone would not give D₇ ≠ 0.
2. "The remaining maxima are covered" needs a precise pointer, as your stated assumptions do not include it. A direct argument is available: symmetric roots 0 (seven times) and ±h give u₇ = −h², hence nine with and without a period. The corollary gives three through seven.
3. Justify "no other real inflections" for nearby curves: compactness, plus the fixed principal part at infinity.
4. In the corollary, replace "along the locus" by "at the chosen point, for small h > 0".
5. Say that the final scaling leaves the slice where z²r has coefficient one. This is harmless.
6. Say that a period at ten is not decided here.
7. The worker results pass through `str(60, more=True)`. Confirm that this flag preserves enclosure, or use the default flags.
8. The residual test in `jets` only checks consistency. The proof is the formal Newton iteration with inclusion, so say so in a comment.

**Originality and value**
- Originality: probably new as a statement, confidence about 65%, with no literature search done. Real-normalized differentials, preparation and period-map transversality are standard tools. The combination and the genus-four list appear specific to this work.
- Value: moderate, confidence about 70%. It completes the list of maxima in genus four, and the corollary is the more reusable part, since it shows that the periods do not determine the decay rate.
- Correctness of the written argument: about 93%, conditional on 6.25, 6.27 and a successful run.

**Suggested ledger entry:** proof OK, statement OK, check OK by reading (not rerun), citations not reviewed, priority open.
