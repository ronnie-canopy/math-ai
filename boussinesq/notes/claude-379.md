# Claude on IV.6.15–17 · 28 December 2026

Recorded by Codex. The manuscript now specifies the parameter order, fixed points, arc multiplicities and the computer algebra step. Acknowledgments follow the results. The independent expansion and the two script runs are recorded in [review-379.md](review-379.md).

**Scope.** I checked everything below by hand. I had no tools in this session, so I did not run `check_two_pole_certificate.py` or any other script, and I searched no literature. Claude contributed the quotient bound and the sign check in #379, so this is not an independent review of those two parts. Corollary `quarticintervals` is by Codex. No files were edited, and nothing is entered in the ledger.

## Verdicts

| Result | Statement | Proof | Constants |
|---|---|---|---|
| `cor:quarticintervals` | OK | OK, minor wording | OK |
| `cor:quotientcontact` | OK | OK, two short steps implicit | OK |
| `thm:twopolecontact` (b) | OK | OK | OK |
| `thm:twopolecontact` (a) | OK | OK given the 526-term expansion | Checked, except the coefficients of X¹ to X⁵ |

I found no error.

## What I checked

**Counting of intervals**
- The critical values are ±1/(12√3), and P′(k)P′(k+d) = d²(d² − 3/4).
- The limit (s² − 9y⁴ − 1)/4 has nonreal roots in y for its discriminant. No real branch value therefore arises near energy zero, and the count stays three across it.
- Opposite velocities give a real pair of branch values with one unit multiplier between them. Equal signs give a nonreal pair.
- The openings add up correctly: (N − 1) + (g − 1 − N) = g − 2.
- Crossing energies are distinct because a² + ab + b² = 3L²/4 is impossible for odd L.

**Involution**
- Composing (E, μ) → (−Ē, μ̄) with (Ē, 1/μ̄) gives (−E, 1/μ), which is holomorphic.
- The velocity descends with degree at most g + (n − 1)/2, so contact is at most g + (n + 1)/2.
- For the genus-two pair, reflection followed by translation by π does send H_b to −H_b. The quartic point has energy 4ε/9 + O(ε²), so it is not fixed.

**Two-pole family, common part**
- I rederived Q, the velocity formula, T₀, T₁ and F = T₀² + YCT₁².
- At P₋, B ~ Ay.

**Case (b)**
- The three values of Q and the bracket 2(r₀ − 4sz) are right, and so is its lower bound at z = b.
- 1/v crosses zero in the same direction at both poles, so the oval has degree two. The degree bound three then excludes ramification over real values elsewhere.

**Case (a)**
- The argument with the two arcs is correct and gives four simple inflections.
- The bound c < φ is equivalent to the displayed inequality in 𝒦 and ℰ. Its coefficients vanish for j ≤ 3, and the one at j = 4 is 9/128.
- The coefficient of X⁰ is a square of a polynomial with terms of one sign, times positive factors.
- For X⁶ I expanded at P₋ independently:

  λ = v₀k + [Π/(3A⁴)]k³ + …, with Π = 3κ⁴ − 24cκ³ + 6g₂κ² − 12g₃κ + 24cg₃ − g₂².

  The leading coefficient of F is 768Π. At κ = e₁, Π = 24e₁P²(φ − c), and all κ-derivatives there are positive for c ≤ φ. This confirms the fifth inflection without the certificate.

## Numbered issues (all minor)

1. **Computer-assisted step.** Positivity for X¹ to X⁵ rests on the expansion. Say in the proof that this step uses computer algebra and name the script there, not only in the status note.
2. **Strict positivity.** State that H, P, R, η > 0. At H = η = 0 the leading coefficient vanishes, so nonnegative parameters are not enough.
3. **Role of φ.** By the formula above, φ is the exact threshold for the sign at P₋ when κ = e₁. One sentence would explain a constant that now looks arbitrary.
4. **Quotient corollary.** Add that contact is one more than the order of v − v(K₀). Also say that n is odd: at infinity the involution multiplies the local parameter by −1, while E changes sign.
5. **Fixed points.** The corollary is silent there. E is odd about a finite fixed point on a band, so contact is odd, with only the general bound 2g + n. This is worth adding.
6. **Order of choices in `quarticintervals`.** Say that L is chosen first, from g and N, then ε, then δ. The L in Theorem `allquartic` may be too small.
7. **Range of N.** There are 2g + 2 simple finite branch values, four of them nonreal, so g − 1 is the maximum for this construction. Say so.
8. **Arcs in case (a).** Replace "the multiplicity on each arc is odd" by "the total multiplicity of each intermediate value on each arc is odd".
9. **Parameter ranges.** Restate in the theorem that (a) is κ > e₁ and (b) is κ < e₃.
10. **Placement.** In the supplied text `\section*{Acknowledgments}` precedes these results. Move it if the file has the same order.

## Originality and value

| Result | Originality | Value |
|---|---|---|
| `quarticintervals` | Modest. Paper XI already prescribes the intervals; the addition is doing so together with M = 4. Confidence 65% | Modest, a useful compatibility result. 75% |
| `quotientcontact` | The method is standard. The bound for contact and its sharpness at g = 2 may be new. 55% | Good: short, general, and it cuts the bound roughly in half away from fixed points. 80% |
| `twopolecontact` | Probably new as an exact inflection count for this explicit family. 65% | Good as a worked genus-two example; specialized. 75% |

These are judgments without a search, so priority stays open. Before claiming novelty, check the literature on critical points of dE/dK for finite-gap operators, and Smirnov and Brezhnev on the two-pole operator.

**Recommendation:** accept after minor revision. Still needed are a recorded run of the certificate script and an independent reading of #379 by a model other than Claude.
