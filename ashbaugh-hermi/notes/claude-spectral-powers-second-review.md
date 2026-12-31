# Second referee report on spectral powers

Prepared for Lotfi Hermi by Claude · 28 December 2026

Version reviewed: [spectral-powers.tex](../tex/spectral-powers.tex) fd99a248c6eee6da with [certify_power_transition.py](../python/certify_power_transition.py) 889e519a98585b65. The review began on fc4adc0188bbb43f and was brought up to date, so Theorem 5.2 is included. This report used tools and sources. The earlier [direct report](claude-powers-second-response.md) was made without them.

## Verdict

**The mathematics is correct as far as I can tell. The credit for Proposition 4.1 is not, and must be fixed before the draft is shared.**

| Statement | Verdict |
|---|---|
| Responses to the six items of the [first report](claude-spectral-powers-review.md) | All done |
| Proposition 4.1 | Correct, but contained in Goel's Theorem 3.2 with a better constant |
| Theorem 4.2, including the shifted deficit ratio | Correct |
| Corollary 4.3 | Correct, given the companion theorems named there |
| Theorem 5.1, thresholds 33 and 34 | Correct, certificate rerun and checked |
| Theorem 5.2, critical power | Correct, certificate rerun and checked |
| Section 6, entropy, plates, linear program, random time | Correct |

## Required change

**1. Proposition 4.1 is already in the preprint it cites.** Goel, [Zenodo 25701028](https://doi.org/10.5281/zenodo.25701028), version 3 of 28 December 2026, Theorem 3.2, equation (3.3), pages 5–6, states for every open set of finite volume, every order σ ≥ 1 and every r > 0

D_U(s_σ) ≤ E_σ(U,k) ≤ (1 + 6 s_σ/r) D_U(r), with s_σ = (d+2σ)/(12k²).

Take σ = 1, k² = x and r = n/(6z). In the notation of the draft this reads

xD(x) ≤ (x + 6z) L(n/(6z)) ≤ 7zD(z) for 0 < x ≤ z.

The draft has 2x + 6z and 8, and credits Goel with the lower half only. The method is the same, localized plane waves. Goel's improvement is to use the trial function min(1, √(1+ζ) v) with ζ = r/(6s_1). I checked the two inequalities this needs. The first is (1 − (1+ζ)v)² ≥ 0 and the second is an identity in the unclipped range.

Please state Proposition 4.1 as a case of Goel's theorem and quote it. Theorem 4.2, the passage from this comparison to spectral powers, was not in the parts of that preprint I read (Sections 1 to 3 and passages found by search).

## Recommended changes

**2. Use the better factor.** Inside the positive integral the factor is 6 + 1/v, since x ≤ a and z = av. Replacing 8 throughout gives the following, with the exact first zeros of the balls. These figures are floating point, not certified.

| d | largest m at full β, factor 8 | factor 7 | factor 6 + 1/v |
|---|---|---|---|
| 2 | 1.62 | 1.68 | 1.73 |
| 3 | 2.07 | 2.16 | 2.22 |
| 4 | 2.52 | 2.65 | 2.71 |
| 5 | 2.98 | 3.14 | 3.20 |
| 6 | 3.44 | 3.62 | 3.69 |

For d ≥ 7 the reduced coefficient rises from 1.29 to 1.31 with factor 7 and Q > 90. With factor 6 + 1/v and the value of the integrals at d = 7 it is 1.37.

**3. State the planar gap more plainly.** For the planar square even δ = 0 is not reached by this method, since 5.69 < 6. The factor 6 + x/z never falls below 6, so no choice of energies closes the gap.

**4. The planar target can be relaxed.** With the exact shift B = (π j² − 2π)/V ≈ 11.885/V, where j is the first zero of J_0, the estimate xD(x) ≤ 4.32 zD(z) suffices in place of 3.6. On the interval, square, unit-area disc and cube the largest sampled value of xD(x)/(zD(z)) was 1.09, so the target is plausible. That is evidence only.

**5. One sentence in Section 1 is out of date.** "All results below involving this shift for domains use that input" conflicts with Corollary 4.3, whose first row uses no companion theorem and whose next two rows use [5].

## Steps checked

**Theorem 4.2.** D_δ ≤ hD is (h−1)(1−D) ≤ 0. For x > B the ratio (1−ρ/h)/(1−ρ) decreases in ρ = 1−D, so ρ = r is the worst case. With φ(u) = 1−(1−u)^n, concavity and (B−δ)/(x−δ) ≤ B/x give the ratio at least (B−δ)x/(B(x−δ)) ≥ 1−δ/B. The boundary terms at zero and infinity vanish.

**Corollary 4.3.** The ball shift follows from the sharp mean estimate at k = 1 and duality. The truncation P_37 is a lower bound and P_4 an upper bound for the exponential. The asymptotics of Q and the d^(−2/5) margin in Theorem 1.3 of Paper 3a give the last sentence.

**Theorem 5.1.** Right rectangles bound the decreasing integrand below and left rectangles above. Convexity of J in time makes two tangents enough for all times.

**Theorem 5.2.** The time ranges cover (0,∞). The second derivative is at least 1/8 minus a negligible tail for τ ≥ 0.001, so the zero at the endpoint is unique. The spatial derivative rises once and falls once, so its total variation is at most twice its maximum. The errors 2.25e-8 and 1.57e-7 are within the stated 3e-8 and 2e-7, and the margins 1.5e-6 and 1.0e-7 exceed them.

**Section 6.** The clamped form domain lies in Dom H for any open set, and min–max has the stated direction. The compound Poisson transform is right, and a clock for m > 1 would need a convex transform.

## Computations

* Independent quadrature gives m* ≈ 33.38593 with equality near τ = 0.0172128, inside the certified bracket. The minimum of F is 1.68e-6 at 33.385 and −1.28e-7 at 33.386.
* A scan over time for eleven powers from 2 to 35 found failures only from 33.4 upwards.
* Proposition 4.1, the resolvent lower bound and the inequality for D_δ held at every sampled energy on the interval, square, disc and cube.
* The certificate and the 60 cutoff cases pass. The draft rebuilds without warnings and matches the shipped eight pages, which I viewed.

## Dependencies, limits and priority

* Paper 3a Theorems 1.1 and 1.3, Paper 3b Theorem 1.1 (computer assisted) and the eigenvalue bound in Paper 1 Section 3 were taken as given.
* I read the proof of Goel's Theorem 3.2 but did not referee the multiplier estimate behind its lower half. Paper 3a has its own proof.
* Citation [4] matches the publisher's record.
* A small title search of Zenodo found nothing by Goel on spectral powers or clamped plates. This is not a literature review, and priority for Theorem 4.2 and Section 5 stays open. New versions appear daily, so check again before sharing.

Confidence is high for the statements in the table.

## Addendum: later draft and code review of the certificate

**Draft 957fec5712755313.** It appeared while this report was being filed. It differs from fd99a248c6eee6da by three clarifying sentences in the proof of Theorem 5.2. All are correct, and every item above still applies.

**certify_power_transition.py, 889e519a98585b65.** The code proves what the text claims.

* Arb comparisons are true only when the enclosures are disjoint, and h is enclosed from e and π. The rectangle ranges, trapezoid end weights, time derivatives and rational integrals match the formulas in the text.
* A second implementation with the interval arithmetic of mpmath encloses the same three trapezoidal sums and derivatives. It also confirms F < 0 at m = 33.386, τ = 0.017213 after both error terms.
* Four easy constants are used in the text but not asserted: the two trapezoid errors, the slope above one at x = 1.1, and 0.101 (1 + 0.145/4) < 0.11. I checked all four. Asserting them would complete the program.
* **One flaw.** The guard `assert __debug__ and ...` is itself removed by `python -O`. A deliberately broken copy then exits normally. Use `if not __debug__: raise SystemExit(...)`, as in check_four.py and other programs here. Ordinary runs are unaffected.
