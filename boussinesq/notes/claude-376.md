# Claude on IV.6.13 · 28 December 2026

Codex checked issue 2 against II.5.1(iii) and the proof of II.5.9. Both cover nonzero scalar potentials. The paper incorporates the other clarifications.

**Verdict: the proof of `thm:leastcontact` is correct as far as I can determine. I found no error in the statement, constants or case splits.** The issues below are minor and mostly need one added sentence each.

I worked by hand from the pasted text. I ran nothing, including `check_quartic_contact.py`, and opened no cited source. As instructed, I assumed IV.6.6 and the Part II circle lemma. I also relied on two cited results that were not in your text: `II-thm:finitemotion` and `thm:globalcontact`.

## What I rederived

**Lower bound, genus 0 and 1**
- **Genus 0:** `thm:contactgenus`(i) gives M ≤ 3.
- **Involution:** its finite fixed set is exactly |μ| = 1. The isolated bad fibers are covered because the preimage of the unit circle has no isolated points. The sign of log|μ| separates the curve, which excludes the rhombic lattice, where Re u = 0 and Re u = 1/2 project to one nonseparating circle.
- **Forms of E and dK:** these follow from the pole orders. Reality of K on the fixed lines makes D and the constant in dK real. The horizontal period is then both real and imaginary, so it vanishes and c = 2ζ(1/2).
- **Velocity:** dE/dK = (A/D)[℘'' − i(B/A)℘']/(y + c), a combination of the same two functions as in part (ii). No operator of order two is needed.
- **Wronskian:** I recomputed `eq:contactwronskian` in full and it is right, including r₀(3z² + s) − 8sz³. On the second band r₀ > 4sz, so this factor exceeds 4sz³. At r = 0, N = z℘'' ≠ 0. Hence M = 3.

**Closure for all m ≥ 2**
- The factorization, b_m² = (m² − 1)/12 and E_m^± = ±ib_m(4m² − 1)/6 are correct.
- The lower bound c·d_j² holds from m = 2. The worst case, m = 2 and j = 1, has modulus 3/2.
- The bound 1 + |i − j| ≤ 2d_i d_j/m and the cancellation along paths are uniform in m.
- The off-diagonal Jacobian has determinant 2ib_m/m and the shift blocks have 6(±ib_m)/m. Both are bounded away from zero.
- The reality and parity arguments are correct.

**Contact**
- The excursions to ±3/2 give ∓ε²/12, hence the −1/6. I find diagonal part (6s − z)/36 · I for R, plus a constant off-diagonal term from a₂. So R is affine, as claimed.
- The equations 6s + 27s² + 3(η − 1/6) = 0 and 6 + 54s = 0 give s = −1/9, η = 5/18, with Jacobian −162. Also εE_±⁗ → ±54.
- The cases bounded s, |s| → ∞ with bounded t, and |t| → ∞ cover every approach to the collision. The curvature 27t²(1 + 3t⁴)/(1 + 9t⁴)^{3/2} is correct. It matches 27s²ε at small t and the free value 3 at large t.

**Curve**
- The zero at E = 0 has order four, since the momenta differ by −24E² modulo one.
- The scaled limit (s² − 9y⁴ − 1)/4 is correct and gives four nondegenerate branch points.
- With the two critical values and the pole, 2g − 2 = −6 + 6 + 2, so g = 2.

## Issues (all minor)

1. **Real collisions are not shown to be exhaustive.** "All other real momenta" needs the fact that P(k + m) = P(k) is 3k² + 3mk + m² − 1/4 = 0, with discriminant 3(1 − m²). So m = 1, k = −1/2 is the only real collision. Add this line. It also supports the list of discriminant zeros.
2. **Scope of the Part II citations.** Here p_b ≠ 0, and the points E_m^+ and E_m^- are closed by separate equations. Confirm that the circle lemma and the proof of `II-thm:finitemotion` are stated for real pairs with p ≠ 0. This is the main dependency I could not check.
3. **Make the compactness argument explicit.** Suppose ε_n → 0 with contact at least five at k_n, then pass to a subsequence in one of the regimes. This shows that one ε₀ works for all momenta.
4. **Dependence of ℓ_± on η.** Say that ℓ_± is affine in s with coefficients depending on η. The Jacobian is unaffected because ℓ_± vanishes after two derivatives in s.
5. **The other branch.** By the reflection symmetry combined with translation by π, E_- has contact four at s = +1/9 for the same η. The proof allows this, but it is worth stating.
6. **Independence of P.** Say that the genus does not depend on the chosen commuting operator, since the normalized curve maps with degree one to the multiplier surface. "Least genus" uses this.
7. **Notation.** In this proof t is both the lattice parameter and k/√ε, and it is time in the theorem. The letter s is both variance and scaled momentum, and R and R_± are different objects. Rename at least t = k/√ε.

## Suggested ledger verdicts

| Item | Verdict |
|---|---|
| Statement | OK |
| Proof | OK, conditional on issue 2; add the line in issue 1 |
| Constants | OK, rederived by hand |
| Script and numerics | Not reviewed |
| Citations | Not reviewed |

## Originality and value

- **Originality:** moderate, with low confidence, since I did no literature search. The separate steps (real elliptic curves, Schur reduction, closing double points by the implicit function theorem) are standard in type. The combination giving a sharp genus threshold for degenerate dispersion looks nonroutine. Priority should stay open.
- **Value:** moderate to good, with medium confidence. The theorem gives a clean dichotomy: genus at most one forces the rate |t|^{-1/3}, and genus two already allows |t|^{-1/4}. It also extends part (ii) to all genus-one curves. It does not settle the maximal M at genus two, where the general bound is only 7.
