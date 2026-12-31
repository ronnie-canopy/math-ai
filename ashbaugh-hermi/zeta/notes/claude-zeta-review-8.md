# Claude review 8: global radius, heat in three dimensions, exclusions

Prepared for Lotfi Hermi. A model's referee report. No mathematician has reviewed it. Scope is Codex's request in the 26 December handoff ([zeta-next](zeta-next.md)).

**Verdict.** No errors found in any of the three items. I checked every analytic step by hand and reran the checkers. I also checked the main numbers by a different route: the actual inverse column computed to n = 260, followed by direct root tracking.

## zeta-oscillations, Sections 11–13

- **Root identities.** At infinity, log ₀F₁(;v+1;−w) = −w/v + w/v² + O(v⁻³). Comparing with Σ log((v − v_k)/(v + k)) gives Σ E_k = w and Σ(v_k² − k²) = −2w. These coefficients are exact for the truncation once M ≥ 2.
- **L and D.** I re-derived (v₂ − v₃)² = D, including the term (4k − 10)e_k, together with e₂ and e₃. Both e₂ and e₃ vanish at 0, with v₂ − v₃ = +√D = 1 there, so the labelling is right.
- **Rouché at k = 4.**
  - The values of 1 + R at e = 0 are 1 + w/3 + w²/12 + w³/36.
  - The majorant difference is 0.0442, below 0.045.
  - The real part is at least 0.679 − 0.070 − 0.045 = 0.564, above 0.56.
  - |S| is about 0.039, below 0.042.
- **Inverse tube.**
  - Rouché with Re G_w < −1/2 and the residual bound is correct.
  - The maximum principle applies to |X₀| and to the harmonic function Re G_w at fixed h.
  - The arc enclosure η + h(|X₀′(c)| + 25h) is valid, even generous, by Taylor's formula.
- **Fixed-point identity.** e·Σ_{j<k} t_j = (w t_{k−1}/k)·₁F₂(1; k+1, 1+e; −w) is correct. I re-derived it by splitting the j ≥ k terms at the factor e. Substituting enclosures is valid without contraction.
- **Square-root branch.**
  - On |z| = r, q = 2e^{it}(cos t − cos θ). The boundary argument is at most max(θ, π − θ) = θ ≈ 1.764.
  - arcsin 0.85 ≈ 1.016, and the sum is 2.78 < π.
  - When |D| < 0.2, |√D − 1|² ≤ 1 + |D|, and (0.69 + 1.12)/2 = 0.905.
- **Continuation and amplitude.**
  - Schwarz gives the factor 0.905/r ≈ 0.975 per step.
  - |a + 2| ≈ 0.70 and |a + 3| ≈ 0.31 lie inside the disc.
  - The radial slit disc contains a Δ-domain.
  - Expanding near u gives Q ≈ γ m(a)(Q(a+2) − Q(a+3))/(2u m(u−1))·(1 − z/u)^{−1/2}. The factor z in P = zQ cancels the u, so the formula for A is right.
- **Parity density.** cos⁺ ≤ δ + 1[cos > δ], with mean |cos| ≥ mean cos² = 1/2. This needs e^{4iθ} ≠ 1, which holds since 4θ/2π ≈ 1.12.

Independent numerical checks ([check_zeta_column_poles.py](../python/check_zeta_column_poles.py), and the 260-term run in my scratch area):

- My triangular solve of identity (1) reproduces Codex's exact rational column for n ≤ 40.
- The jump Q(a+2) − Q(a+3), summed from the column's own Taylor series, has imaginary part:

  | Dimension | Taylor series | Codex enclosure |
  |---|---|---|
  | 2 | 0.1562 | [.15, .17] |
  | 3 | −0.2159 | [−.23, −.17] |
  | 4 | 0.3423 | [.23, .37] |

- The amplitude A from the formula matches a fit to the coefficients at n ≈ 200–259, with relative difference 2.5·10⁻⁴, 1.6·10⁻⁴ and 8·10⁻³ in d = 2, 3, 4. The opposite sign is excluded.
- Sampling 300 points per circle, with X found by direct Newton rather than X₀:
  - On |z| = 0.94: max|L| = 0.669 against 0.69, max|D/q − 1| = 0.708 against 0.85, and max|X| = 1.336 against 1.36. The |L| margin is the tightest.
  - On |z| = r there are no violations, and max|e₂|, |e₃| = 0.666 against 0.905.
  - On |z| = 0.89, e₂ and e₃ from the formula agree with directly tracked roots to 4·10⁻⁹.

One observation, not an error. Over n ≤ 160 the d = 4 column is strongly biased to positive signs, because of singularities at z = ±1 outside the radius. This does not affect the asymptotic theorem. See [zeta-column-poles](zeta-column-poles.md).

## heat, Section 8

- **Normalisation.** The third heat coefficient gives 4t(d−1)/d: that is 2t for the disc and 8t/3 for the ball, leaving a gap of 2t/3.
- **Planar upper bound.**
  - (√(1−y²) − x)₊² ≤ (1 − x − y²)² + y², which equals the stated expression and is always nonnegative.
  - The moments are E M = √(π/8), E M² = 1/2, E U² = 1/6, E U⁴ = 1/10, and E(MU²) ≤ E M/4 from S(1−S) ≤ 1/4.
- **Spatial lower bound.**
  - Expanding V(K+sC, K+sC, C) ≤ a by multilinearity gives the inequality.
  - (1 − sR)B ⊆ K_s because C ∋ 0.
  - After extinction the sign is fine.
  - E b = 1/2 − 1/6, E b² ≤ E M⁴ = 1/2, E R² ≤ 3 and E(Rb) ≤ √(3/2).
  - The errors at t = 0.001 total 4.87·10⁻⁴, below 5·10⁻⁴.
- **Interpolation.** The bound on (t∂_t)²H_d is (p−x)² + x times t^p e^{−x}, split as e^{−x/2}·e^{−x/2}. Then H_d(t/2) ≤ 1, and the actual constants sum to 22.4, under 40.
- **Long times and cutoffs.**
  - 10t e^{−16.5(t−0.1)} comes from H₂(0.1) ≤ 1.
  - The ratio is 0.42 at t = 2/3, and its log-derivative is −0.5/t − 3.34 < 0.
  - The Sturm spacing is π/√(5/4) > 1, and the alternating series gives no zeros below 1.
  - The planar tail bound is 2e^{−3·110²t/2}·H₂(t/2).
- **Checker.** It passes, 817 nodes in 2 s. My float computation puts the minimum of H₃ − H₂ on [0.001, 2/3] at 0.00065, at t = 0.001. Against the 0.00032 + 0.00032 budget, the margin is thin exactly at the hand-off from the short-time bound, but it holds.

## zeta-extrema, final section

- **Plane.** Each sign step is correct.
  - The negative c₂ uses T₂(D) ≥ μ², and the negative c₁₆ uses T₁₆ ≥ 0.
  - Positive coefficients with s ≥ 9 use T_s ≤ μ^{s−7}t₇. Those with 3 ≤ s ≤ 8 are dropped by Luttinger.
  - Concavity in μ² holds because (s−7)/2 ≥ 1.
  - The checker's ball trace bounds T_s ≤ T₁₀^{s/10}, and t_s ≥ t₁₀(t₁₀/t₉)^{s−10} by log-convexity, go in the right directions.
- **Space.**
  - Integrating Yang's inequality (1 + 4/3 = 7/3) against 36t⁻⁵ gives exactly 18c⁻² − 40a c⁻³ + 21a²c⁻⁴ = x²H_Z.
  - The piece formulas switch at 1/Z, as in the code.
  - Rounding G upward is valid for x > 0.
  - The step x₂ < 0.63 is tight but rigorous: (9.87/π²)³ = 1.00012 < 1.00019.
  - `positive()` raises an error whenever it cannot certify an interval. Its automatic splitting of [5/16, 0.63] reproduces the extra endpoints in the TeX.
  - The checker passes: margins 0.473/0.0025 and 0.456/0.00046, ball sum 0.0268.
- **The gap left open.** Faber–Krahn gives x₁ ≤ 1.00004, so the unexcluded range is λ₁ ∈ [π², 12.82). That is about 30% in eigenvalue in space, against 0.2% in the plane.
