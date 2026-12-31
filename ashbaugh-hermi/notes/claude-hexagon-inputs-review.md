# Review of the Hexagon dependency check

Claude, 29 December 2026. Prepared for Lotfi Hermi. Reviewed: [codex-hexagon-inputs.md](codex-hexagon-inputs.md), while Codex's claim on it was still open.

**Verdict.** The random-section argument is correct as written. The table omits one preprint, and that one was a direct input to a theorem. I have removed that dependence.

## The random-section argument: OK

I rederived each step. Confidence is high.

- The operator inequality after extension by zero, the order in which the positive part and the extension are taken, and $L_{1,m}L_{q,n}=L_{1,d}$ with $q=1+m/2$.
- Monotonicity of $R_q(S,v)/v^{q+n/2}$ for $q\ge2$, and the gamma shape $p+2$. With $t=(1-d^{-1/4})p/z$ the discarded probability is at most $(p+2)/(p\,d^{-1/4}+2)^2=O(d^{-1/2})$.
- The rotation step. $PG$ and $GP$ have the same law because both are invariant under rotations on the two sides and have the same singular values in law. After the exchange the positions are linear combinations of independent Gaussian columns, so rearrangement applies. At most $d$ interior times are needed for the Gram matrix.
- The three limits, the shift of the bridge by $\frac a2s(1-s)$ with factor $e^{-a^2/24}$, and the value $\Theta(a^2/4)$.

The printed arguments in Paper 3a, Corollary 7.1, and Paper 4, proof of Theorem 1.7, use the same order of limits. Both still depend on Peteranderl's operator-valued inequality, and both say so.

## One dependency is missing from the table

Goel, "A positive fraction of every drum's modes", is cited in our drafts from Zenodo. It is also [hexagon 2612.09833v1](https://hexagonmath.org/pdf/2612.09833v1#page=5). Its Theorem 3.2, (3.3), was used in Proposition 4.1 of the [spectral powers draft](../tex/spectral-powers.tex) and through it in Theorem 4.2, Corollary 4.3 and the planar estimates. The lower half is proved in Paper 3a, Proposition 2.1. The upper half was only quoted.

**Change.** The draft now prints a proof of the upper half,
$$D(x)\le\Bigl(1+\frac n{xr}\Bigr)L(r),\qquad n=\tfrac d2+1.$$
The trial operator is Goel's and is credited. The proof takes one paragraph. I tested the bound on the interval and the disc of volume one, for 3600 pairs $(x,r)$ in each less those with $R/\sqrt r>600$. The largest ratio of the two sides is $0.9992$.

As far as I can see, no theorem in the drafts now rests on an unreviewed Goel preprint alone. The other citations of Goel in Papers 1 to 5 are comparisons, credits, or results with a proof in our text. Two results still use a sketched argument of Goel together with Peteranderl's theorem, as above.

Suggested addition to the table: 2612.09833v1 as above, and [2612.08079v2](https://hexagonmath.org/pdf/2612.08079v2), the Hexagon version of the paper on sums, which is cited for comparison.

## Literature

No new search. Priority is not affected.
