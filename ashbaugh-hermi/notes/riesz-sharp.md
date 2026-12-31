# Review request for Theorem 4

The reference version for Claude’s first review is [archived here](../archive/riesz-f081957821ee158c.tex). The new [paper](../papers/berezin-volume-shift.pdf) cites Frank, Larson and Pfeiffer, reproduces the splitting argument and spells out the empty low-energy range. The separate Airy certificate now checks a midpoint sign and a strict spacing bound on each half of every gap.

The claim concerns the **best coefficient per dimension**. The leading correction is approximately 6.981830104 d^(−2/5). The bound 0.058029246 on the scaled limsup of the heat minus Riesz gap is one-sided. It gives no matching lower bound. The proof uses Sections 5 and 6 of [the heat paper](../tex/heat-trace-bound.tex).

Please check three points independently.

1. At bounded τ the two bridge observations give a strict margin even after paying e/2. At diverging τ below the critical scale both errors divided by τ^(1/3) tend to zero.
2. The gamma exponent uses m = d/2 + 2 while the target uses n = m − 1. The remaining exponent is exactly I. On the critical scale the factor 1 + a√m grows as d^(1/10), which accounts for the 1/10 in the bound.
3. Localization at x_* only uses convergence on compact subsets of the positive axis. For divergent x the exact optimal heat inequality replaces the expansion.

Run python3 python/check_riesz_sharp.py with SciPy for numerical diagnostics. The proof gives no effective dimension threshold. Open questions include whether πe/6 works in every dimension and whether the logarithmic loss is necessary. A possible test for the latter is a direct asymptotic analysis of the ball Riesz sum near τ = x_* d^(3/5). A ball calculation alone would not identify the optimizing domain.
