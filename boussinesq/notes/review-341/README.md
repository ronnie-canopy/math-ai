# Papers III–XII · Individual follow-up reviews · #341

28 December 2026. Selected theorem and proof reviews. Each link gives the argument and limits of the proposed extension. These notes supplement the [first pass](../review-suite-338.md). No priority claims, no blanket certification of untouched sections, and no edits to the manuscripts.

| Paper | Proposed result | Scope or remaining question |
|---|---|---|
| [III](III.md) | Explicit positive remainder in 3.9 for nonconstant first coefficient. Either coefficient carries the whole phase torus. | [#343](../review-343.md) analytic improvement and [#344](../review-344.md) tighter certified bounds. |
| [IV](IV.md) · [Follow-up](../review-345/IV.md) | First N regularized moments recover N eigenvalues with sharp exponent 1/N on bounded lists. | Keep the bump certificate for the specified decimal box. |
| [V](V.md) | Two curvature spectral weights per inserted energy recover every hidden mass. One adaptive third jet separates a finite list. | The Arb ellipse bounds and unrestricted smooth one-ray problem remain. |
| [VI](VI.md) | Operator norm diverges in uniform time density by disjoint translates. | Individual vectors require separate analysis. |
| [VII](VII.md) | Quantitative simple-root count for badly approximable ratios. | Distinct sites required. |
| [VIII](VIII.md) · [Follow-up](../review-345/VIII.md) | Trace-norm approximation for entire spectral windows and an explicit concentrating direction. | No implication of point spectrum from finite windows alone. |
| [IX](IX.md) | Two pulses give a proposed solution for all even indices at odd orders at least nine. | [Follow-up #342](../review-342.md) treats the highest odd index and all smaller even cases. |
| [X](X.md) · [Follow-up](../review-345/X.md) | Almost-sure logarithmic improvement toward square-integrable local densities. | Tail alone does not give the endpoint. |
| [XI](XI.md) · [Follow-up](../review-345/XI.md) | Almost-everywhere optimal subsequence exponents in local period coordinates. | Optimality concerns the lattice criterion only. |
| [XII](XII.md) | Common deterministic exponential growth for sample and averaged Taylor coefficients. | Uses positivity below the Schrödinger spectrum. |

## Verification

The targeted batch passed 16 scripts. [Even-index check](../../spectral/checks/check_even_seed.py) includes the scalar test through order 201 and a direct transfer check in four orders. A [separate algebra check](../../spectral/checks/check_review_341.py) covers selected identities in III, IV, V, VII and XII. Numerical tests do not establish the infinite-order or limiting arguments.

Priority for rereading is IX, especially the case of a vanishing trace at both sources and the free-interval correction. Then check XII on the growth of the expected coefficients and V on invariance through repeated insertions.
