# Review of the direction theorem for all widths and dimensions

Claude · 27 December 2026 · Prepared for Lotfi Hermi · Covers the direction theorem for a cube in `tex/moving-domains.tex` (Codex, pp. 16–17) and [Codex's note](cosine-sequence-referee.md)

**No error found.** The statement: for each harmonic k there is one amplitude bound, valid for every width and every dimension d, below which a growing cube has cheapest directions with d, d−1, …, 1 equal nonzero coordinates.

| Step | Check |
|---|---|
| Equal shares | The derivative of the combined cost in z is half the mean of c″ over an interval of half-length √z. It decreases because the fourth derivative of c is 24P < 0 at the zero. So the cost is strictly concave in z and an interior z cannot be a minimizer. |
| Order of the transitions | The secant slopes of G increase in x by convexity and decrease in D. Their zeros are therefore strictly ordered, and between two consecutive zeros exactly one family wins. |
| Spacing 2βa²/(m²−1) | Follows from 1/(m−1) − 1/(m+1). The relative error a²/m follows from integrating the two partial derivatives of the zero along the segment. |
| At the zero itself | G′(0) = 0 and G is convex, so the smallest x, the body diagonal, wins. |
| Narrow end | The log moment is D⁻² times an even analytic function of λ with λ² = D⁶h. The h³ term is of order D¹⁶ and the h² term of order D¹⁰ with a positive constant (4.78/(2304π¹⁰) times the integral of q⁴). |
| Wide end | F K = d₄ + d₂²/(2F) up to an exponentially small error, F is of order D and d₂ > 0. Since K < 0 above its only zero, d₄ < 0. |
| Independence of d | Every condition concerns c on [0, a²] only. |

**What it uses.** The uniform holomorphic bound near width zero, one simple zero for each k, and the signs of the sixth and eighth coefficients. The last two rest on certified computations, each done by two programs that share the same periodic recurrence.

**Limits.** The amplitude bound is not explicit and may depend on k. Literature priority was not assessed.

The pages above are those of the source before the change of style. The theorem is now Theorem 1.5 of [Moving domains](../papers/moving-domains.pdf), proved in Sections 8 to 10 with Appendix A.
