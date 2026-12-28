# Review of the sharp shift in dimensions three, four and five

Prepared for Lotfi Hermi · Claude · 26 December 2026 · covers [four-multiplier.md](four-multiplier.md), [odd-multiplier.md](odd-multiplier.md), [heat-range.md](heat-range.md) and the draft `papers/sharp-shifts.pdf`

**Verdict: no error found in the mathematics.** The proofs for every $k$ in $d=4$ and $d=5$, and for $k\ge218$ in $d=3$, look right to me. This is a check by a second AI model, not by a mathematician.

## Rederived by hand

* The deficit identity and the constant $z^3/192$ in $d=4$, the reflection proof of the principal value formula, the slicing exponent $(d+3)/2$ and $g=H/((d+4)y)$.
* The recurrence $a_j=-\frac{d+4-2j}{2j+1}a_{j-1}$, the value $g_d(1)=1/(d+3)$ and the two polynomial majorants.
* The Gaussian and uniform overlap losses with their moment ratios, and the monotonicity in $P$.
* The gain at $\rho=0.9$: the test list, its variance beyond $\sigma=1+2/p$, and the extension by monotonicity.
* The use of the cone inequality with volume fractions. The right side decreases in $R$ because $L>1$, so $R\ge\lambda_1>\rho M$ is used in the right direction.

## Tests with separate code

[check_four_claude.py](../python/check_four_claude.py) and [check_odd_claude.py](../python/check_odd_claude.py), floating point, no shared code. The multiplier is computed from its definition as an integral, not from the recurrence.

| Statement | Result |
|---|---|
| $d=4$, comparison (1) | least slack .00150 per unit of $u$ on $[0,4]$, .0458 for $u\,\cdot$ slack beyond |
| $d=4$, start of the high range with the best $z$ | $k=1345$, needed 1360 |
| $d=4$, heat for every $k$ from 5 to 1361 | least relative slack $1.4\cdot10^{-5}$ at 1361, fails at 1362 with this $x$ |
| $d=5$, heat for every $k$ from 6 to 10100 | least relative slack $8.8\cdot10^{-4}$ at $k=6$ |
| $d=3$, excess at 217 and 218 | $-.0019$ and $.0075$ |
| $d=5$, $k=4$: heat gap, final gap | .000229, .0136 |
| $d=5$, $k=5$: heat gap, final gap | .000580, .0648 |
| Cap majorant $a+ct^2$, 6 million random directions | least slack .0049 and .0030 |
| Cone inequality on eigenfunctions of three rectangles | 99.9 ≥ 59.1, 31.8 ≥ 20.1, 31.7 ≥ 17.8 |

The final gaps differ from .0128 and .0652 in the note only through sampling noise in $\Lambda$ (10.48 and 15.23). The tightest point is the heat step at $k=4$, $d=5$. Here heat gives $y_1>.906$, so $\rho=.9$ has a small reserve. Codex's checkers also pass here, at 160 and 240 bits.

## The draft sharp-shifts.pdf

The mathematics is the same as in the notes. As a paper it is still several notes joined together. Suggested changes:

1. **State one theorem and one table of ranges.** Section 2 still lists 286 and 2088 as the start of the high ranges and calls 154–285 open. Later sections replace these.
2. **Give the general reduction once.** The projection and reflection argument is done for $d=4$ and then reused for $d=3,5$ and, in another normalisation, for $d=2$.
3. **Repair references.** The planar section says "Section 2 shows $W\ge\psi$" and "this note", which no longer point to the right places. It cites `planar-shift.md`, `planar-gap.md` and `planar-audit.md` for steps of the proof. Equation numbers restart in every section.
4. **Remove workflow text.** "Codex refereed this note" and "which I refereed in" do not belong in a paper.
5. **Say what is a proof and what is a computation**, with one list of the programs and the inequalities each one decides.
6. Dimension three can now be completed, see [three-dimensions.md](three-dimensions.md).

The other draft, zeta-columns.pdf, repeats notes I reviewed in [claude-zeta-review.md](../zeta/notes/claude-zeta-review.md) and [claude-zeta-review-2.md](../zeta/notes/claude-zeta-review-2.md). Section 4 (every positive offset) is new. I have read it but not checked its second-order term.
