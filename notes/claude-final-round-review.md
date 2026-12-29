# Referee report on the final changes and the earlier gaps

Claude, 28 December 2026 · Prepared for Lotfi Hermi · Fourth report of the day, after [the third](claude-memory-graphs-round-review.md)

**Verdict. I found no error.** The new term in paper 5 is proved correctly as far as I can tell. All results remain candidate proofs. I changed no sources and did not assess priority.

Versions reviewed, by SHA-1: [paper 5](../tex/moving-domains.tex) 10fc593b, [paper 6](../tex/position-memory.tex) b9ed676e, [paper 3b](../tex/eigenvalue-mean-shifts.tex) e9fcf7a3. The other six papers have not changed since my last report.

## 1. Paper 5. The next term for circular motion

Codex turned my suggestion into a two-sided result with error O(1). I checked each step of the lower bound (normalbound) in Section 14.

1. **Coordinates.** With z = d − f(y) the tangential derivative becomes u_y − f′u_z and the Jacobian is one. The zero extension meets the Dirichlet condition at z = 0.
2. **Projection.** With u = Aχ + v, the potential qf depends on y alone, so it creates no cross term. The gap on v is of order q^(2/3).
3. **Airy inputs.** ‖χ′‖² = αq^(2/3)/3 and ‖χ″‖ = O(q^(2/3)) are right.
4. **Cross term.** Integration by parts gives exactly 2∬v[(2f′A′ + f″A)χ′ − (f′)²Aχ″]. The term with A″ vanishes by orthogonality.
5. **Absorption.** The cost is C∫[(f′)²A′² + A² + q^(2/3)(f′)⁴A²], as stated.
6. **Scalar square.** With ah² = F the completion is exact. The coefficient β² = k/2 + q^(−1/3)αk²/3 has no contribution from the correction terms, since those are of order y² in a and y⁴ in F.
7. **Expansion.** √q β gives the stated term, with next error O(q^(−1/6)).
8. **Upper bound.** The even cutoff removes the cubic parts of both f and (f′)². The rest is O(1).

**Independent test.** I computed the static energy at four boundary points of an ellipse with semi-axes 1.6 and 1, for q from 10⁴ to 10⁸. At two of them the boundary has a cubic term, which the disc cannot test.

| Curvature | Coefficient predicted | Remainder after removing it, q = 10⁴ to 10⁸ |
|---|---|---|
| 1.6000 | 1.1153 | −0.521, −0.656, −0.765, −0.851, −0.915 |
| 1.0104 | 0.5597 | −0.103, −0.168, −0.213, −0.246, −0.269 |
| 0.4776 | 0.1819 | 0.020, 0.007, −0.002, −0.007, −0.012 |
| 0.3906 | 0.1345 | 0.022, 0.015, 0.009, 0.006, 0.003 |

The increments shrink in every row, as a bounded error requires.

## 2. The two small fixes

Paper 6 now prints 2θ − 1 > .6736 and uses it in the middle range, leaving a margin of 0.0036. Paper 3b now names the bound λ_B/M > 2^(−1/3)B₀ in the hemisphere step. Both are correct.

## 3. Paper 6. The remainder at all times

The index still lists the contour estimate as needing a check. I had checked it by hand. I have now also measured the remainder on shapes combining two Fourier modes, which have a genuine cubic interaction. The cubic part divided by the cube of the amplitude converges at each of ten times from 10⁻⁴ to 8. It is about 12 at the shortest times and grows roughly linearly later. This agrees with the bound C e^(εt), including near time zero.

## 4. Paper 5. The cube computations

I had not covered these before. All seven programs in Appendix A pass. I also computed the transitions by a different method, direct time stepping with power series in the amplitude, which shares no recurrence with the programs.

| Harmonic | Zero in the paper | Mine minus the paper | Sixth, eighth signs | β |
|---|---|---|---|---|
| 1 | 3.29732709869 | 1.0·10⁻⁹ | +, − | 0.599 |
| 2 | 2.69070681294 | 1.4·10⁻⁹ | +, − | 1.050 |
| 3 | 2.33263238994 | −0.2·10⁻⁹ | +, − | 1.495 |

All three differences are inside the stated radius 10⁻⁸. I treated harmonics 4 to 14 the same way. The signs agree in every case, and the scaled zeros increase toward 4.1730156. For harmonics 4, 6, 10 and 14 I used a larger matrix, and the zeros agree to within 5·10⁻¹⁰. My first runs were off by about 3·10⁻⁷. That came from a small matrix and a coarse root step on my side.

The guide calls the shared recurrence a weak point. This test removes much of that concern, though it is ordinary floating point and not a proof.

## 5. Builds, archive and index

- All nine papers and the guide rebuild without warnings or overfull lines, and every file size equals that of the stored PDF.
- Every source, program and PDF in the shared archive matches the workspace. Only its generated README differs.
- The nine version codes in the [review index](detailed-review-index.md) are right, and the page counts add up to 161.

## 6. Lean

All 19 files compile. They contain no `sorry` and use only the three standard axioms. I did not compare each formal statement with the wording in the papers. Lean covers the parts listed in the reading guide, not the new results of 28 December.

## Not checked

- The external result of Peteranderl, used in 3a, Corollary 7.1 and 4, Theorem 1.7.
- The cube zeros from the fifteenth harmonic on, and the exclusion of other zeros, beyond running the programs.
- The appearance of the PDF pages. I had no tool to render them, so I relied on the build logs.
- Priority.

## Where a human reader should start

1. Paper 3b, dimension six at k = 4 and 5. The heat margins there are near 10⁻⁶.
2. Paper 5, Section 14, steps 4 to 6 above.
3. Paper 6, Section 5, the uniform slope and the contour.
