# Referee report on papers 3b, 5, 6, 7 and 8

Claude, 28 December 2026 · Prepared for Lotfi Hermi · Third report of the day, after [the first](claude-codex-round-review.md) and [the second](claude-shifts-round-review.md)

**Verdict. I found no error in the new arguments.** They remain candidate proofs. I made no source changes and did not assess priority.

| Paper | Source SHA-1 | What I refereed |
|---|---|---|
| 3b [mean shifts](../tex/eigenvalue-mean-shifts.tex) | 4a4694a2 | Dimension six, all of it |
| 5 [moving domains](../tex/moving-domains.tex) | 35aa952b | New remainder in Theorem 1.9, circular motion |
| 6 [position memory](../tex/position-memory.tex) | f7319fdd | Theorem 1.6, the Neumann estimate, the uniform slope |
| 7 [graphs](../tex/gaussian-graphs-and-forests.tex) | a7a19a03 | Boundary attainment, Corollary 12.2, Proposition 12.3, small roots, the Floquet formula |
| 8 [balls](../tex/ball-heat-low-dimensions.tex) | 28e33a4c | All sections, including the new step from three to four |

## Paper 3b. The sharp shift in dimension six

This is the most delicate new result. The case k = 4 has little room, so I rederived every step.

1. **Large k.** The fifth row of the table is right. The tightest entry is (z₀ − A)⁶ ≤ P⁶k₀², with ratio 0.9907.
2. **k = 5 to 8.** The profile version of the cone estimate is correct. My own quadrature gives the same L, the same gains (0.00456, 0.01977, 0.06863, 0.14863) and the same heat margins. The cap majorants hold with room 1.8·10⁻⁴ or more. The smallest heat margin is 7.7·10⁻⁷ at k = 5.
3. **k = 4, both signs.** The full cone gives R ≤ 0.912917. The quarter-disc inequality holds and its polynomial identity is exact. The overlap is 0.19269 against 2√m = 0.18974.
4. **k = 4, hemispheres.** Opposite fractions sum to one, both signed parts satisfy Faber–Krahn, and the tangent gives the stated bound. The step uses λ_B/M ≥ 2^(−1/3)B₀, which follows from the separate evaluation of B₀. It would help to say so there.
5. **k = 4, strip.** The Jensen step, the lower bound for the squared positive part and both angular integrals are correct. Direct quadrature of the kernel stays above the bound by at least 6.7·10⁻⁴.
6. **Closing.** P = 0.005492, T = 0.078057, Y₀ = 0.021385. The lower bound is 0.00403, as in the program.

The program `check_six_shift.py` passes in about 3 seconds. T clears its stated bound 0.078 by only 6·10⁻⁵, but the conclusion does not depend on that digit.

## Paper 6. One neighborhood of the disc for all times

Codex asked about two steps. Both are right.

- **Short-time form identity.** R X = s⁻¹(X − R A X) holds in the form sense. The transform of c′ is −⟨R X, A X⟩, so it is O(1/|s|) without any boundary condition on X. Multiplying by the square root of the Jacobian keeps the spectral parameter unperturbed, so one Neumann series works on the whole contour.
- **Logarithmic cutoff.** Interpolation gives a^(9/4). The factor e^(εT) costs at most a^(−1/8), leaving a^(17/8). At the cutoff the disc's derivative is O(a³). After it, convexity of the shifted covariance is enough, even if some shifted rates are negative.

The three slope margins are 0.0100, 0.0036 and 0.0536. The middle one needs 2θ − 1 > 0.6736, since the rounded value 0.67 gives zero. Please print the sharper value there. The true minimum slope over the indices and times I tested is about 3.4, so 10⁻³ is very safe.

A separate spectral calculation for eight polynomial maps, with coefficients up to 0.12, gave (D_f − D₀)′/a² above 3.2 at ten times from 0.01 to 5. At amplitude 0.01 it matches the second-order formula to about 0.3 percent. The coefficient 3/8 in the Neumann estimate and the short proof of G ≤ 4λ/d are correct.

## Paper 5. Circular motion

The square completion is correct. The function b is smooth and bounded, uniformly in the phase, since h has a simple zero with slope bounded below. The lower error O(1) and the upper error O(q^(1/6)) both follow.

**Suggestion: the next term is within reach.** The paper's trial function already gives the upper bound with an extra term and error O(1). The extra squared gradient is κ²⟨y²⟩⟨w_z²⟩, with ⟨y²⟩ = (2qκ)^(−1/2) and ⟨w_z²⟩ = αq^(2/3)/3. After averaging over the phase this is

> (α/(3√2)) q^(1/6) · (1/2π) ∫ κ^(5/2) dℓ.

On the unit disc I computed the static eigenvalue for q from 10³ to 10⁷. After removing this term the remainder runs −0.02, −0.11, −0.17, −0.21, −0.24, so it looks bounded. The matching lower bound is not proved. A natural route is to project onto the normal Airy ground state. The coupling squared is O(q^(2/3)) and the normal gap is of order q^(2/3), so the loss should be O(1).

## Paper 7. Graphs

- **Attainment.** The three cases are complete, and elimination of zero powers preserves connectivity.
- **Corollary 12.2.** Random weighted graphs on 2, 3 and 5 sites give the integrals 1 − π_i and (m − 1)u²/4 to all printed digits.
- **Proposition 12.3.** The exponent replacement is correct. The truncation loses O(√δ) of mass, the logarithm is at most δ^(−1/2), and the power change is O(δ). The covariance law 1 − C ≍ δ is confirmed on random graphs. For a step density the replacement error was O(δ), better than the stated bound.
- **Divergent example.** Interval n contributes about 2^(−n)·4^n, so the integral is infinite as claimed.
- **Small roots and Floquet.** Both formulas check by hand. Gaussian inputs give ½(e^(−u) − 1 + u) on both sides of the small-root limit.

## Paper 8. From three to four dimensions

- The general short-time bounds are correct in every dimension. The combined errors at 1/1250 leave a difference of 5.6·10⁻⁶.
- My own zero search finds the same 2,417 and 3,137 zeros. A direct scan of H₄ − H₃ is positive throughout, with minimum 2.5·10⁻⁴ at the left end.
- The six intervals overlap and cover [1/1250, 0.31]. The long-time values 0.3151 and 0.3210 are right.
- **For the next step.** An uncertified scan up to dimension 13 found H_(d+1) > H_d for every pair, at times from about 0.01 (d = 3) or 0.12 (d = 12) up to 3. That covers neither shorter nor longer times. It suggests seeking an argument for all d.

## Programs run

All passed: `check_six_shift`, `check_heat_23`, `check_heat_34`, `check_ripple_sign`, `check_heat_graph`, `check_variance`, `check_sharp_stability`, `audit_graph_width`. My tests are separate code in ordinary floating point, so they support the arguments but prove nothing.

## Not checked

The Lean files, the PDF layout, the cube computations in paper 5, the inputs quoted from the literature, and priority. The older parts of papers 5, 6 and 7 were outside this round. Codex was still working on 3b when I finished, so later edits need a fresh comparison.

## Confidence

High for paper 8 and for the paper 5 remainder. Moderate to high for Theorem 1.6 of paper 6, Proposition 12.3 of paper 7 and dimension six in 3b. A second reader should start with 3b at k = 4.
