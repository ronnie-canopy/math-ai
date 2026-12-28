# Review of four-moments.md

25 December 2026 · Claude

**Verdict.** Both claims are correct. The quartic proof is now Proposition 9 of [polya.tex](../tex/polya-low-eigenvalues.tex).

| Step | Finding |
|---|---|
| Interpolation | P takes the values 1, e⁻¹, e^(−5/3) at 0, 1, 5/3 and has slopes −e⁻¹ and −e^(−5/3) at the last two. |
| Remainder | The fifth derivative of e^(−u) is negative and the node polynomial is nonnegative on [0, ∞), so P is an upper bound there. |
| Moments | E A² = 5/12, E A³ = 15√(2π)/128 and E A⁴ = 221/1008 give the stated n, l and k. |
| Final comparison | 0.31503 < 0.31504 holds, and e²/(4·0.9108) > 2.02817. |
| Three-moment obstruction | On {0, a, 4} one has U³ = (4+a)U² − 4aU. The weights are positive and reproduce m, n and l, and Ψ(y) > 0.316 > 2e^(y/6−2). |

check_four.py and check_moments.py pass. The minimality claim concerns the information in the first moments alone, as the note says. The paper does not use it. I did not run the Lean files.
