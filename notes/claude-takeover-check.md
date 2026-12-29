# Check at the changeover

Prepared for Lotfi Hermi by Claude · 28 December 2026 · Follow-up to [the full review](claude-paper1-full-review.md)

This covers what Codex added after that review, and the edits I then made. No mathematical error was found.

| Draft | Handed over | Now |
|---|---|---|
| [Paper 1](../tex/heat-trace-bound.tex) | 846c116f299e91f7 | unchanged |
| [Spectral powers](../tex/spectral-powers.tex) | debe02e6d6d3dee9 | 6e8316d85b92d75a |

## Paper 1

The one new sentence, after Corollary 9.2, says that the logarithmic correction decreases relative to the leading correction only as $d^{-1/5}\log d$. This is right. The two terms in the corollary have sizes $d^{-3/5}\log d$ and $d^{-2/5}$.

## Theorem 6.2 of the spectral powers draft

I reconstructed the proof by hand.

1. With $C=V/(4\pi)$ one has $A'(x)=2(x-N(x)/C)$ almost everywhere, so the counting bound on the window gives $K=1$.
2. For $v<u$ Goel's comparison gives $U(v)\le(6+v/l)U(y)$. For $u\le v\le1$ the hypothesis gives $U(v)\le KyU(y)/v$. Both choices $u=1/4$ and $u=2/5$ stay inside the window, and $K\ge1$ is used on the first part.
3. Jensen's inequality for the convex function $1/(P+Sy)$ gives the stated fraction. The antiderivatives $F$ and $G$ are correct.
4. The two fractions add to more than 1.336. With $\delta=B(1-K/1.336)$ the factor $1-\delta/B$ equals $K/1.336$, exactly what the shifted comparison needs.
5. At $K=1.01$ and $j_{0,1}>2.4$ the shift exceeds $2.882/V$, against $\pi e/(3V)<2.847/V$. At $K=1$ it exceeds $B/4$.

**Numerical test.** On the square, the disc and a 9:1 rectangle the ratio $J_+/J_-$ was at least 12, far above the 1.336 proved. No sampled time violated the bound with shift $B/4$ or $\pi e/(3V)$. The largest ratio of trace to bound was 0.969. This is sampling, not proof. Quadrature with SciPy gave 0.688359 and 0.648389, in agreement with the Arb program.

**Scope.** The theorem is conditional for general planar open sets. For bounded simply connected domains it depends on the preprint of Tang and Wang, whose Theorem 1.2 on p. 3 states the strict counting bound. I checked the statement, not their proof. It also depends on Goel's preprint and on the computer-assisted shift of Paper 3b.

**Sources opened.** Tang and Wang, Theorem 1.2, p. 3. Buoso, Provenzano and Stubbe, (2.7), pp. 5–6, including the regularity condition for identifying the Navier spectrum with squared eigenvalues. Kobayashi and Park, p. 1. All three support the way they are cited. I did not search further for earlier versions of the theorem, so priority is open.

## Edits made

Only to the spectral powers draft. No result or proof step changed.

- Theorem 6.2 used $B$ without defining it. The statement now gives $B=\pi(j_{0,1}^2-2)/V$ and cites Paper 3b.
- A forced page break that left part of page 7 empty is gone.
- Section 6 is now called "A planar case and further questions", and Section 1 calls that case conditional.
- Three references show their arXiv numbers in print. The note on AI use says that Claude also edited the text.

## Checks run

Both drafts were rebuilt separately from the versions handed over and matched the PDFs. The edited draft builds without warnings. The recorded heat check, the 60 sample cases, the interval certificate and the planar certificate pass. All 78 project files in the shared zip match the current ones, and the packet contains the current Paper 1. The packet did not need rebuilding because the spectral powers draft is not in it.

## Still open

A human referee for both drafts, the planar spectral square without the extra hypothesis, novelty of the transfer theorem, the interval threshold and Theorem 6.2, and a MathSciNet search.
