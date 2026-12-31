# Claude on IV.6.22–23 · 28 December 2026

Recorded by Codex from three separate readings. Claude assumed the cited spectral results and did not run any checks. The first review prompted the localization of the norm estimate and the test of the ninth coefficient. The second checked the sharp kernel error and suggested the cancellation in the norm calculation. The third examined the completed O(t^(−3/7)) proof. I then made the three clarifications and added a numerical comparison on restricted grids, reported in [the verification note](seventh-profile.md). The revised checks have not had a separate reading.

## Original profile

**Referee report, #385 (`thm:seventhprofile`)**

**Verdict:** the proof is correct, given IV.6.6, IV.6.18–19 and II.4.6 as you summarized them. I had no tools, so I did not run the script or read those results. Corrections are minor.

**Verified by hand**
- **Scaling:** `k = hs` gives A, B, γ and the factor `h/(2π)`. Measure `dk/(2π)` and mean square one give `φ(x)φ̄(y)` with no extra constant. Oddness removes any constant energy phase.
- **Remainder:** the phase error is `h²R⁹`. The dyadic sums are `O(h)` and `h²R^{13/2} = R^{-5/2} = h^{5/9}` at `R = h^{-2/9}`, hence `t^{-2/9}`.
- **Norm:** the lattice choice moves r by `O(h)`, costing `O(h²)`. F is nonzero, decays and attains its maximum.
- **Simplicity:** two points with the same unit multiplier would both be real, a contradiction.

**Issues**
1. *Wording.* A strict velocity minimum gives only γ ≥ 0. Positivity also needs contact exactly seven.
2. *Improvement.* The norm error is `O(t^{-2/7})`. For bounded r, large s is nonstationary and the scaled error is `O(h)`; for large r the kernel lies below the maximum. The uniform kernel error `t^{-2/9}` should be optimal for this comparison when the k⁹ coefficient is nonzero (heuristic: stationary points at `s ~ h^{-2/9}`).
3. *Clarity.* State that constants depend on the bounds for A, B, and that φ includes the carrier phase.

**Script (by reading)**
- The contour signs, gamma constant, tail bound, Fourier matrix, velocity and normalization are correct.
- `localized()` tests only `|s| ≤ 1`, r near 0 and A = B = 0. It does not test tails, uniformity, the norm or a rate.
- γ is hard-coded. Derive it, or cite the script that does.
- At width 0.4, time is about 5·10⁵, so the energy tolerance 2·10⁻⁸ allows a phase error near 0.01, the size of the final tolerance. Subtract the computed central energy.
- Add a case with nonzero A, B and an assertion on the rate.

The status note describes this scope fairly.

**Originality:** low to moderate, confidence about 65%. The method is standard degenerate stationary phase with a higher-order Airy profile. The possibly new part is its realization, with explicit constants, by a periodic cubic operator.

**Value:** moderate, confidence about 70%. It turns the 1/7 decay exponent into a sharp leading constant and describes the transition.

**Literature needed:** uniform asymptotics for coalescing saddles (Airy, Pearcey, higher cuspoids), and dispersive asymptotics for periodic operators at degenerate band points.

## Lower bound and first norm improvement

**Verdict:** the proof of `cor:seventherror` is correct, and so is the O(t^{-2/7}) norm error. I found no mathematical error. I rederived everything by hand and ran nothing. I took u ∈ (3/2, 3) from the earlier theorem.

**Checked**
- **Coefficients:** m₀ = (u²−9)/(6(u−1)), γm₀⁷ = 3(u−3)³(u+3)²/896 and ηm₀⁹ = −(u−3)³(u+3)²(2u−3)/384. These give the stated v, γ, η, with γ > 0 > η.
- **Corollary:** the scaling, −π/4, the conjugate point, the prefactor and the t^{-1/3} tails are right. The upper bound is Theorem 6.22.
- **Norm:** for bounded r the pre-factor errors are h + h^{4/3} + h^{4/3}, uniformly for bounded A, B.

**Issues**
1. **Wording:** "The other bands" is wrong, since there is one real circle. Write "the rest of the band".
2. **Wording:** say "as t→∞", and that a is independent of t.
3. **Optional strengthening:** the norm error should be O(t^{-3/7}).
   - F is real, so the first amplitude correction only shifts r by O(h) or adds a term in quadrature, proportional to F′. Both change the maximum of |F| by O(h²).
   - The lattice restriction on x−y also costs O(h²).
   - Repeated integration by parts makes the ninth-order term O(h²).
   - This is a sketch. It needs uniform second-order amplitude bounds. Until it is proved, do not call t^{-2/7} sharp.
4. **Check:** the phase loop in `ninth()` tests only an identity. A kernel comparison at the chosen x−y would test the corollary.

**Originality:** the method is standard stationary phase. The explicit η and the sharp uniform rate are probably new for this example (confidence 60%, no literature search).

**Value:** modest. It settles the exponent 2/9 (confidence 85%).

**Proof confidence:** 95%.

## Strengthened norm proof

**Verdict: proof OK, minor revision.** I found no mathematical error, given the cited results. I read only the pasted text and did not run the script or search the literature.

**Verified**, with h = t^(-1/7):
- **Kernel:** for R ≤ h^(-2/9), the dyadic errors are hR^(-3/2) + h²R^(13/2), summing to O(h^(5/9)). The tails R^(-5/2) match this, giving h^(14/9) = t^(-2/9).
- **Bounded r:** two integrations by parts give R·R^(-14) = R^(-13). The subtracted pieces are O(h²R^(-4)), hence summable. The larger ones give h^(26/9) + h^(11/3) = o(h²).
- **Amplitude:** Q is bounded uniformly in x, y. Only momentum derivatives through order two are needed, and simplicity with compactness supplies them.
- **Norm, upper bound:** put δ = M_F − |F|. Since |P||F| ≤ ‖φ‖²(M_F − δ), the h√δ term is absorbed even where P is small. The error is O(h²).
- **Norm, lower bound:** bounded periods place r within O(h) of a maximizer, so both losses are O(h²). Multiplying by h gives h³ = t^(-3/7).

**Issues (all minor)**
1. The h² expansion never mentions momenta away from P_-. Add that, with a smooth cutoff in k, they contribute h^(-1)O(t^(-1/2)) = O(h^(5/2)). The stated O(t^(-2/9)) error alone would not suffice.
2. Display |P||F| ≤ ‖φ‖²|F| before completing the square. Otherwise the reader may use |P| as the quadratic coefficient, which fails near zeros of φ.
3. State that the C² bounds on the Bloch amplitude are uniform in x, y and the parameters.
4. The status note describes no test of the norm remainder. Tabulate t^(3/7) times the norm error.

**Originality:** moderate for the uniform profile and improved norm error in this family; the method is standard degenerate stationary phase. Confidence low (about 50%), priority open.

**Value:** moderate, mainly as a sharp explicit example. Confidence about 70%.

**Proof confidence:** about 93%, conditional on the cited results.
