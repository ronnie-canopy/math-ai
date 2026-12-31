# What Lean checks

Prepared for Lotfi Hermi by Claude · 28 December 2026 · [Codex's comparison of an earlier set with the papers](lean-recent-referee.md) · [Codex's review of Shift.lean](lean-shift-referee.md) · [Codex's spectral steps](lean-spectral-steps.md) · [Details for Heat.lean](lean-heat.md)

Twenty-two files compile against the shared Mathlib, nineteen in [lean](../lean/) and three in [zeta/lean](../zeta/lean/). None contains sorry. Lean reports only propext, Classical.choice and Quot.sound. "Nothing" in the last column means that the statement is proved in full as written.

| Paper | File | Statement | Assumed |
|---|---|---|---|
| [Heat](../papers/heat-trace-bound.pdf) | [Heat](../lean/Heat.lean) | Theorem 1, with the constant πe/6 and its optimality | Luttinger's inequality and two min–max comparisons |
| | [Triangle](../lean/Triangle.lean) | Section 1. Rate 4πe/27 for every d and every time | The estimate from the sharp Young inequality, and convergence of the trace |
| [Riesz](../papers/berezin-volume-shift.pdf) | [Transfer](../lean/Transfer.lean) | The chord estimates, and the step between Riesz means | Nothing |
| | [Multiplier](../lean/Multiplier.lean) | Section 10(b). The comparison g ≤ h, by Codex | The differential equation and boundary values of g |
| | [Shift](../lean/Shift.lean) | Section 10(c). The root β₀, and that the new deficit exceeds the old input | Nothing |
| [Sharp shifts](../papers/eigenvalue-mean-shifts.pdf) | [Shift](../lean/Shift.lean) | The sharp mean bound for every k ≥ 1 in dimensions 2, 3, 4 and 5 (`Bessel.two` to `Bessel.five`), at the volume of the unit ball | For the eigenvalue sequence: Harrell–Hermi monotonicity, Luttinger, Faber–Krahn, Hong–Krahn–Szegő and inequality (1). For d = 5, k = 5 also the cone inequality for the linear cutoff |
| | [Shift](../lean/Shift.lean) | The Bessel zeros and ball heat traces used above, with certified brackets for 39, 56, 75 and 109 zeros | Nothing. The zeros are those of the Bessel series. That they give the Dirichlet spectrum of the ball is not proved |
| | [ConeAverage](../lean/ConeAverage.lean) | The cone inequality from its averages over directions, by Codex | Mass, volume and energy averages, and Faber–Krahn in each direction |
| | [ConeAverage](../lean/ConeAverage.lean) | The volume average is at most 1/4 for five orthonormal modes | The cap bound (`Cap.geometric_cap`), measurability of the integrals, and the exchange of the two averages |
| | [Cap](../lean/Cap.lean) | Dimension 5, k = 5. The cap bound 1/40 + 9t²/8 for every t in [−1, 1] | Nothing. The integral formula is the definition |
| | [HeatRange](../lean/HeatRange.lean) | Interpolation between two times, by Codex. Shift does not need it | Curvature bounds and positive gaps at both ends |
| | [Bridges](../lean/Bridges.lean) | The full trace bound gives the form of (1) used in Shift, by Codex | Growth of the eigenvalues |
| [Boxes](../papers/polya-boxes.pdf) | [Rectangle](../lean/Rectangle.lean) | Theorem 1 for every k, and equality at an explicit ratio of sides | Nothing. Stated for lattice points |
| | [Cube](../lean/Cube.lean) | Theorem 3(ii), inequality (8) for d ≥ 213 | Two Stirling bounds and the equation defining b |
| | [Bridges](../lean/Bridges.lean) | (8) is the failure of the box inequality, by Codex | Nothing |
| [Pólya](../papers/polya-low-eigenvalues.pdf) | [Moment](../lean/Moment.lean) | C* > 2.028 by the quartic of the paper, and the bound 1.641 of Section 8 | The moment recurrence for the excursion area, and the equation defining C* |
| | [Commutator](../lean/Commutator.lean) | The lemma on F, D and S for all real x < y, and the bounds on J that give 1.643 | Nothing |
| | [FirstOrder](../lean/FirstOrder.lean) | Theorem 1.7. The pair inequality for the second choice of F, D and S for all real x < y, J ≤ M for x > 0, J = M − 11.383 for x ≤ 0, and the last numerical comparison from its decimal bounds | Nothing. The spectral estimates, the bounds for N and Θ, and the results of Peteranderl and Goel are outside Lean |
| [Moving domains](../papers/moving-domains.pdf) | [MovingCut](../lean/MovingCut.lean) | Inequality (Cut), by Codex | The vertex sum rule |
| | [MovingCut](../lean/MovingCut.lean) | For an interval of length D, the edge sum (R) is at least f(3π²/D²) at every temperature. The position integrals and the vertex sum rule are computed from the sine modes | Nothing. That (R) is the response of the loops is not proved |
| | [MovingCut](../lean/MovingCut.lean) | `two_gap`. On an interval, a stronger bound using the second gap 5π²/D², by Codex | Nothing. Same remark on (R) |
| | [MovingCut](../lean/MovingCut.lean) | `response_two` and `box`. The two-gap bound at every temperature, and for a box with the longest side, in every direction | Nothing for the sums of interval responses. The [splitting of the loop cost](moving-products.md) is proved by hand |
| | [BoxResponse](../lean/BoxResponse.lean) | The response of a box from the split cost, and the bound by the longest side, by Codex | The split cost, and (R) for each interval |
| | [HarmonicSum](../lean/HarmonicSum.lean) | Formula (Sum). The responses over all harmonics add up to tK − 1/2 | The Gibbs weights, the total probability in (R) and the commutator identity |
| | [MovingCut](../lean/MovingCut.lean) | The lowest frequency is the hardest, the tangent step for high temperature, and sinh³z ≥ z³cosh z | Nothing, for any probability weights |
| [Forests](../papers/gaussian-graphs-and-forests.pdf) | [Forest](../lean/Forest.lean) | Identity (E), the cycle determinant 4 sinh²u, 0 < V ≤ B − 1, V = x dB/dx, the comparison of weights x and x/4, and one crossover between π and 3.3 | Nothing. The eigenvalues of the graph are given positive numbers |
| | [ForestVariance](../lean/ForestVariance.lean) | The variance formula and the comparison of Hermite degrees, by Codex | The two-site covariance formula |
| [Zeta extrema](../zeta/papers/ball-zeta-integer-values.pdf) | [Bessel](../zeta/lean/Bessel.lean) | ζ(2) and ζ(3) from the zeros of the disk and of the ball in dimension 3, with the Rayleigh sums of orders 4 and 6 | Nothing. The zeros are those of the Bessel series |
| | [DiskZeta](../zeta/lean/DiskZeta.lean) | The disk formula for ζ(3) from the recurrences, by Codex | The first Rayleigh sum, the recurrences and convergence |
| [Zeta columns](../zeta/papers/ball-zeta-weyl-pole.pdf) | [Columns](../zeta/lean/Columns.lean) | Section 3. Eₙ ≡ −2 mod 9, the exact power of 3 in Dₙ, and Dₙ ≠ 0 | Nothing |

In dimension 5 the assumed cone inequality uses the linear cutoff (v − 3/5)₊ of [the cap note](low-shift-audit.md), with constant 181/46. The table in the paper uses a polynomial cutoff with other constants. Four steps remain between the Lean lemmas and that inequality. They are the cone test functions, their energy identity, Faber–Krahn in each direction, and the slicing formula with Fubini.

`Rectangle.rect` does not prove that equality occurs only at the stated ratio. Shift.lean takes about two minutes, because the kernel evaluates every bracket and every block of k. The lists in the file only propose the brackets.

## Clean-up on 28 December

- The earlier eight-moment proof of C* > 2.028 left Moment.lean, because the Pólya paper now uses the quartic. The eight-moment majorant stays, since Section 8 needs it.
- The supersolution identity left Shift.lean. Multiplier.lean contains it.

The removed text of Moment.lean is in Git at commit 5a3a3aa.

## Not in Lean

- **Spectral theory.** The Dirichlet Laplacian, its heat trace, and the inequalities of Luttinger, Faber–Krahn and Hong–Krahn–Szegő are not available in Mathlib. So the theorems above concern a sequence of numbers that satisfies the stated inequalities. Inequality (1), a result of the Riesz draft, is also assumed.
- **Moving domains.** The loop formula (D), its second-order limit (R), the vertex sum rule for a general domain, the strict inequality, rectangular boxes, the conditions (Hot) and (Cold) in full, and Sections 2 to 6.
- **Forests.** The entropy bound (M), the Gaussian Hölder inequality, and the stability estimates (S), (Q), (G), (L), (F), (U), (V), (A), (C), (W) and (T).
- **Zeta.** All of the Legendre draft, including the irrationality argument, and all of the oscillations draft. In the extrema draft, everything beyond the formulas for ζ(2) and ζ(3) on the disk and the ball. In the columns draft, the stronger 3-adic law and the asymptotics.
- **Low dimensions.** None of this paper.
- **Pólya and boxes.** The explicit dimensions for Pólya, the annulus, the remaining constants of the commutator argument, Theorem 2 of the boxes paper, its all-dimensional Proposition and the certificate for dimensions 3 to 212.

A Lean proof shows that the conclusion follows from the stated hypotheses. A reader must still compare those hypotheses with the papers.

Run `python3 ~/Documents/GitHub/math-ai/research-kit/tools/lean_check.py lean/*.lean`.
