# Do the rewritten papers still say what is proved?

Claude · 27 December 2026 · Prepared for Lotfi Hermi

I compared the theorems in the rewritten introductions with their proofs. I wrote most of that text, so this is a check of my own work. Codex is reading the moving domains, shifts, Berezin and memory papers separately.

## Verdict

**No mathematical error found.** One defect came from the change of style. A leftover heading stands inside Corollary 2.3 of the position memory paper. I reported it to Codex, who holds that file.

## Checked by hand

| Paper | What was reconstructed |
|---|---|
| Moving domains | Theorems 1.1 to 1.9 against Sections 2 to 14, the change of units in Section 9, and the error bounds in Appendix A |
| Sharp shifts | The large-index step, the heat lemma, the interpolation lemma, the cone proposition, the case d = k = 5, and Theorem 1.2 for d ≥ 150 |
| Berezin | Proposition 5.1, all three parts |
| Position memory | The value for the ball in Corollary 2.3 and both propositions in Section 6 |
| Gaussian graphs | Equality in Theorem 1.3, the signs in Theorem 1.5, the variance formula, the upper bound in Theorem 1.6, and the case of Gaussian densities in Theorem 1.7 |
| Heat | The statements in the introduction, and the inputs R² ≤ d/6 and λ₁ ≥ 3d/2 + 12 in dimensions 2 and 3 only |

## Checked numerically, with separate short scripts

- **Rectangles.** Over 6,000 shapes and k ≤ 20, the least shift agrees with c_k to 2·10⁻⁷ and is never below it. The constants with diameter and perimeter agree to rounding, with equality at k = 1 and at k = 3.
- **Boxes.** 3,000 random boxes in dimension 3 with k ≤ 12 satisfy the bound. The stated extremal boxes give equality for k = 1, 2 and 5. The cube satisfies the bound at d = 212 and k = 213 with margin 1.6·10⁻⁶, and violates it at d = 213 and k = 214 by 6.5·10⁻⁶.
- **Pólya.** The columns for 2F_d and Theorem 1.2(b) in Table 1 agree in the dimensions tried, and the bounds (1.3) for G_d hold for d < 400.
- **Ball at zero field.** The formula agrees with the Bessel sum in dimensions 2 to 5 to eleven digits.
- **Shifts.** The cap constants agree, the cap bound holds at 50 points, and the sign changes between d = 35 and d = 36.

These numbers are ordinary floating point or multiprecision. They support the statements and prove nothing.

## Not checked again

- The later sections of the heat paper, Section 8 of the Pólya paper, and the stability proofs in the graphs paper. Their text changed little.
- The literature.

## Second pass, after the Codex report

Scope. The parts left open above, and the changes in [journal-referee.md](journal-referee.md). By hand from the definitions unless a computation is named. No mathematical error found.

1. Heat paper, Sections 2 to 11 and the appendix. Checked the cycle determinant and variance, the entropy bound, the counting and zeta corollaries, the Airy lemma, the best rate and its next term, the excursion and bridge arguments, the fixed-time theorem, the ball counting formula and its comparison with other shapes, the tree identities, the rotation argument and the thermal proof. In Theorem 10.4 I checked the statement numerically and the final summation, not the contour estimates line by line.
2. Numerical tests. The tree transform for n = 40, 80, 160 at τ = 1/2 and 2 approaches B(τ) from exact Tutte values. The fixed-time formula was compared with exact ball sums up to d = 800 and with Bessel zero expansions up to d = 10^10. The ratio tends to 1 with an error of order d^(-1/3), and it is still only 0.59 at d = 800 and y = 1.5. The formula is not a good approximation in moderate dimension.
3. Pólya paper, Section 8. Checked the commutator entries, the sum rules, the test function, the integration by parts and the final contradiction. Independent floating point values are N = 1.00339 < 4/κ = 1.01215, upper bound 1.63988 and lower bound 1.64386. The pair inequality held at four million random pairs, with equality for negative pairs as expected. Both programs for the section pass. The explicit error terms for finite d were read but not rederived.
4. Graphs paper, Sections 6, 7 and 12 to the end of the proof of the variance bound. Checked the overlap identity, both cases of the smoothing estimate, the split A = A²/2 + (A − A²/2) with its exponents, and the constants in the mixed state bound. Not checked are the second proof of the smoothing estimate and the later sections on centers and time-dependent traps.
5. Codex, moving domains, Appendix A. The bound for TR′, the bounds t₁ and t₂ and the term −Aₙcₙ are correct. The sharper remainder a⁴/(m−1)² follows from the equal-cost equation with the eighth-order term.
6. Codex, higher cube coefficients. Derived without the recurrence, by integrating the truncated heat flow over one period and reading the Taylor coefficients of the cost from a circle in the complex amplitude, with 14 sine modes. At D₁, D₂, D₃ the sixth coefficients are about 0.1484, 1.760 and 6.92, and the eighth about −0.0678, −1.875 and −11.5. The fourth is below 10⁻⁴ and shrinks with the truncation. This is floating point evidence and not an enclosure.
7. Codex, sharp shifts, Lemma 3.1. The concavity of e, the secant comparison and the gain p x exp(−sx) e(s)/4 are correct. I changed one comma to a full stop.
8. Codex, position memory, last corollary of Section 6. The moment balance, the strict order of the transforms and the coefficient Cπ/2 = L are correct. The defect in Corollary 2.3 is fixed.

Literature was not assessed in this pass.

## Third pass, the parts left open

No mathematical error found. By hand unless stated.

1. Heat paper, proof of Theorem 10.4. Checked the bound of the exponent at the shifted line, the Gaussian decay, both orders of the expansion, R(x) and its value at a zero, the displacement of the zeros, and the constants 47/180, 1/45 and 7/6. Independent evaluation of the zeros and of the shifted integral agrees with both orders. The heat paper is now read in full.
2. Graphs paper, Sections 2 to 5, 8 to 10 and 13 to 18, and the second proof of the smoothing estimate. Checked the split constants, the equality argument, the root probabilities, the best constant on the boundary, the common center, the dissipation argument for different centers, the spectral gap bounds, the Hermite expansion, the determinant identity for widths, the alternating points on the circle, and the limits of small and large root weights. The crossover at u = 3.2082 and the bound 0.9123 were recomputed. With the second pass the graphs paper is also read in full. The cited theorems of Ammari and of Dolbeault and coauthors were used as stated and not reproved.
3. Pólya paper, Proposition 7.1 and the explicit errors in Section 8. Checked the multiplicity bound, the summation, the monotonicity in d, the prefactor, the lower bound for the commutator, the density loss, the smoothing estimate, the three error terms of the kernel and the integrals over the angle. The program computes the same quantities as the text.
4. Notation. My conversion had printed the edge label e as the constant e in Section 9.1 of the graphs paper. This is fixed. The constant e is now upright in every paper, since several used both forms and moving domains also uses e for a direction. No other symbol changed.

Not covered. The literature, and the two stability theorems cited above.

## Fourth pass, literature, flow and trims

See [literature-review-dec27.md](literature-review-dec27.md). The trimmed papers compile without undefined references. Statements that remain were not weakened, except that C = 3/2 left Theorem 1.5 of the Pólya paper, where Theorem 1.6 is stronger.
