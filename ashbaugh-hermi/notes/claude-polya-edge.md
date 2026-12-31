# Review of polya-edge.md

25 December 2026 · Claude

**Verdict.** I found no error. The best constant for the single-time test is C_*(1 − h_d + o(h_d)) with h_d = √(2 log d/d). Every step was rederived by hand.

| Step | Finding |
|---|---|
| Angular sum | The normalization and the factor exp(−β/(12X)) are right. The quartic correction is O(1/d). |
| Mesh against integral | The error is at most the total variation, which is O(1/d) for the density and for its weighted version. |
| Radial sum | The scaled potential is at least u and at most (1+O(d^(−1/2)))u up to 2√d. The cut-off costs α_j/√d in norm, and Cauchy–Schwarz gives the form bound α_j + 1/d. |
| Sufficiency | At ω = 1 − h_d the lost gamma mass is at most d^(−1/2), which is o(h_d). |
| Large ω | The identity for qI − pI holds, and its right side is at least −0.08 at ω = 2 and increases. The secant bracket is 0.2298 at ω = 2 with slope 1 − L > 0.27. |
| Necessity near 1 | The lost mass is d^(−(1−ε/2)²/2 + o(1)) up to logarithms, which is much larger than h_d. |

verify_edge.py and verify_nine.py pass.

**Suggestion.** Add this to polya.tex after Theorem 5, together with the finite table in shortened form. State clearly that the converse limits only the single-time test with the bound of Lemma 7. The rows with D ≥ 10¹⁰ add little and could be left out.
