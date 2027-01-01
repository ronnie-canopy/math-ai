# What Lean checks

Prepared for Lotfi Hermi by Claude · 31 December 2026 · [Codex's comparison of an earlier set with the papers](lean-recent-referee.md) · [Codex's review of Shift.lean](lean-shift-referee.md) · [Codex's spectral steps](lean-spectral-steps.md) · [Details for Heat.lean](lean-heat.md)

Twenty-six files compile against the shared Mathlib, twenty-three in [lean](../lean/) and three in [zeta/lean](../zeta/lean/). None contains sorry. Lean reports only propext, Classical.choice and Quot.sound. "Nothing" in the last column means that the statement is proved in full as written.

| Paper | File | Statement | Assumed |
|---|---|---|---|
| [Heat](../papers/heat-trace-bound.pdf) | [Heat](../lean/Heat.lean) | Theorem 1.1, with the constant πe/6 and its optimality | Luttinger's inequality and two min–max comparisons |
| | [Triangle](../lean/Triangle.lean) | Theorem 1.2. Rate 4πe/27 for every d and every time | The estimate from the sharp Young inequality, and convergence of the trace |
| [Riesz](../papers/berezin-volume-shift.pdf) | [Transfer](../lean/Transfer.lean) | The step between Riesz means in Section 3, and three chord estimates from an earlier version | Nothing |
| | [Strip](../lean/Strip.lean) | `valid_iff`, used after Corollary 8.2. The order-two interval inequality holds at every energy exactly for shifts up to 89/125, by Codex | Nothing for the interval. The lifting and the limit of long rectangles are on paper |
| | [Multiplier](../lean/Multiplier.lean) | Proposition 2.1, part (b) of the proof. The comparison g ≤ h, by Codex | The differential equation and boundary values of g |
| | [Shift](../lean/Shift.lean) | Proposition 2.1, part (c) of the proof. The formula with the root β₀ | Nothing |
| [Sharp shifts](../papers/eigenvalue-mean-shifts.pdf) | [Shift](../lean/Shift.lean) | The sharp mean bound for every k ≥ 1 in dimensions 2, 3, 4 and 5 (`Bessel.two` to `Bessel.five`), at the volume of the unit ball | For the eigenvalue sequence: Harrell–Hermi monotonicity, Luttinger, Faber–Krahn, Hong–Krahn–Szegő and inequality (2.1). For d = 5, k = 5 also the cone inequality for the linear cutoff |
| | [Shift](../lean/Shift.lean) | The Bessel zeros and ball heat traces used above, with certified brackets for 39, 56, 75 and 109 zeros | Nothing. The zeros are those of the Bessel series. That they give the Dirichlet spectrum of the ball is not proved |
| | [ConeAverage](../lean/ConeAverage.lean) | The cone inequality from its averages over directions, by Codex | Mass, volume and energy averages, and Faber–Krahn in each direction |
| | [ConeAverage](../lean/ConeAverage.lean) | The volume average is at most 1/4 for five orthonormal modes | The cap bound (`Cap.geometric_cap`), measurability of the integrals, and the exchange of the two averages |
| | [Cap](../lean/Cap.lean) | Lemma 4.3. The cap bound 1/40 + 9t²/8 for every t in [−1, 1] | Nothing. The integral formula is the definition |
| | [HeatRange](../lean/HeatRange.lean) | Interpolation between two times, by Codex. Shift does not need it | Curvature bounds and positive gaps at both ends |
| | [Bridges](../lean/Bridges.lean) | The full trace bound gives the form of (2.1) used in Shift, by Codex | Growth of the eigenvalues |
| [Boxes](../papers/polya-boxes.pdf) | [Rectangle](../lean/Rectangle.lean) | Theorem 1.1 for every k, and equality at an explicit ratio of sides | Nothing. Stated for lattice points |
| | [Cube](../lean/Cube.lean) | Theorem 1.3(ii), inequality (6.1) for d ≥ 213 | Two Stirling bounds and the equation defining b |
| | [Bridges](../lean/Bridges.lean) | (6.1) is the failure of the box inequality, by Codex | Nothing |
| [Pólya](../papers/polya-low-eigenvalues.pdf) | [Moment](../lean/Moment.lean) | Proposition 4.3, C* > 2.028, and the bound 1.641 in (7.2) | The moment recurrence for the excursion area, and the equation defining C* |
| | [Commutator](../lean/Commutator.lean) | Lemma 7.1 for all real x < y, and the bounds on J that give 1.643 in (7.2) | Nothing |
| | [FirstOrder](../lean/FirstOrder.lean) | Theorem 1.7. The pair inequality for the second choice of F, D and S for all real x < y, J ≤ M for x > 0, J = M − 11.383 for x ≤ 0, and the last numerical comparison from its decimal bounds | Nothing. The spectral estimates, the bounds for N and Θ, and the results of Peteranderl and Goel are outside Lean |
| [Moving domains](../papers/moving-domains.pdf) | [MovingCut](../lean/MovingCut.lean) | Inequality (2.2), by Codex | The vertex sum rule |
| | [MovingCut](../lean/MovingCut.lean) | For an interval of length D, the edge sum in (1.1) is at least f(3π²/D²) at every temperature. The position integrals and the vertex sum rule are computed from the sine modes | Nothing. That (1.1) is the response of the loops is not proved |
| | [MovingCut](../lean/MovingCut.lean) | `two_gap`. On an interval, a stronger bound using the second gap 5π²/D², by Codex | Nothing. Same remark on (1.1) |
| | [MovingCut](../lean/MovingCut.lean) | `response_two` and `box`. The two-gap bound at every temperature, and for a box with the longest side, in every direction | Nothing for the sums of interval responses. The [splitting of the loop cost](moving-products.md) is proved by hand |
| | [BoxResponse](../lean/BoxResponse.lean) | The response of a box from the split cost, and the bound by the longest side, by Codex | The split cost, and (1.1) for each interval |
| | [HarmonicSum](../lean/HarmonicSum.lean) | Formula (1.2). The responses over all harmonics add up to tK − 1/2 | The Gibbs weights, the total probability in (1.1) and the commutator identity |
| | [MovingCut](../lean/MovingCut.lean) | The lowest frequency is the hardest, the tangent step for high temperature, and sinh³z ≥ z³cosh z | Nothing, for any probability weights |
| [Forests](../papers/gaussian-graphs-and-forests.pdf) | [Forest](../lean/Forest.lean) | The entropy identity of Section 2, the cycle determinant 4 sinh²u, 0 < V ≤ B − 1, V = x dB/dx, the comparison of weights x and x/4, and one crossover between π and 3.3 | Nothing. The eigenvalues of the graph are given positive numbers |
| | [ForestVariance](../lean/ForestVariance.lean) | The variance formula and the comparison of Hermite degrees, by Codex | The two-site covariance formula |
| [Trees and graphs](../papers/tree-eigenvalue-ratios.pdf) | [TreePhase](../lean/TreePhase.lean) | Lemma 3.1 with its poles, the phase recursion for free edges, and the bounds of Theorems 1.1 and 1.4 for free trees, mostly by Codex | The counting formula (2.2) |
| | [TreeLeaves](../lean/TreeLeaves.lean) | The inequalities at the joins in Lemma 6.2 and the identity used along edges | The phase count and the comparison along edges |
| | [TreeLeaves](../lean/TreeLeaves.lean) | `loop_estimate`. Inequality (7.1) for every length of the cycle | Nothing |
| [Graphs with cycles](../papers/graph-ratio-growth.pdf) | [TreeLeaves](../lean/TreeLeaves.lean) | `length_bound`. The length bound (2.3) for Theorem 1.1 | The bound for each component, the eigenvalue count and the two counts of boundary points |
| | [TreeLeaves](../lean/TreeLeaves.lean) | `many_conclusion`. The constant of Theorem 1.1 | (2.2) and the integrals of (2.3) and (2.4) over the levels |
| [Notes on trees](tree-eigenvalue-ratios.md) | [TreeLeaves](../lean/TreeLeaves.lean) | `loop_budget`, `budget_superadd`. The loop estimate (L6) and the superadditivity used in (L7) | The smallness of K and qu stated there |
| | [TreeLeaves](../lean/TreeLeaves.lean) | `split_concave`, `balance`. Moving a leaf to a branch with fewer leaves raises the sum in [(C2)](ashbaugh-ratios.md#consecutive-indices) | The range of the phases |
| | [TreeLeaves](../lean/TreeLeaves.lean) | The algebra of [(C3)–(C5)](ashbaugh-ratios.md#consecutive-neumann-ratios-with-distinct-nodal-cuts), by Codex | The differential equation and the bounds on the loads |
| [Half-order shift](../papers/half-order-shift.pdf) | [PaperSteps](../lean/PaperSteps.lean) | Lemma 2.1, the last inequality on each side of w = 1 | The reduction to these inequalities |
| [Plate ratios](../papers/plate-ratios.pdf) | [PaperSteps](../lean/PaperSteps.lean) | Theorem 1.4, the elementary bound (d² + 8d + 20)/(d + 2)² for buckling, and the value 17/8 | The spectral bound in the same theorem |
| [Position memory](../papers/position-memory.pdf) | [PaperSteps](../lean/PaperSteps.lean) | Corollary 2.4, the values in dimensions 2 and 3 | The two identities for the integrals of the ball |
| [Powers of the heat kernel](../papers/power-heat.pdf) | [PaperSteps](../lean/PaperSteps.lean) | The finite sum inequality in Lemma 4.1 for every n ≥ 1, and the last inequality for small exponents | The elementary integral evaluation in [the comparison below](#comparison-of-papersteps-with-six-drafts) and the action bounds |
| [Every index](../papers/every-index.pdf) | [PaperSteps](../lean/PaperSteps.lean) | Theorem 4.2, R ≤ 8 + 3 log(ρ/7) at the root | The equation for the root |
| [Riesz mean heat loss](../papers/riesz-heat-loss.pdf) | [PaperSteps](../lean/PaperSteps.lean) | Lemma 3.3, the inequalities for the sums and for the count | The sequence and its density |
| [Zeta extrema](../zeta/papers/ball-zeta-integer-values.pdf) | [Bessel](../zeta/lean/Bessel.lean) | ζ(2) and ζ(3) from the zeros of the disk and of the ball in dimension 3, with the Rayleigh sums of orders 4 and 6 | Nothing. The zeros are those of the Bessel series |
| | [DiskZeta](../zeta/lean/DiskZeta.lean) | The disk formula for ζ(3) from the recurrences, by Codex | The first Rayleigh sum, the recurrences and convergence |
| [Zeta columns](../zeta/papers/ball-zeta-weyl-pole.pdf) | [Columns](../zeta/lean/Columns.lean) | Section 3. Eₙ ≡ −2 mod 9, the exact power of 3 in Dₙ, and Dₙ ≠ 0 | Nothing |

In dimension 5 the assumed cone inequality is Proposition 4.2 with the linear cutoff (v − 3/5)₊ and the constant L = 181/46 of Lemma 4.3. Four steps remain between the Lean lemmas and that inequality. They are the cone test functions, their energy identity, Faber–Krahn in each direction, and the slicing formula with Fubini.

`Rectangle.rect` does not prove that equality occurs only at the stated ratio. Shift.lean takes about two minutes, because the kernel evaluates every bracket and every block of k. The lists in the file only propose the brackets.

## Not in Lean

- **Spectral theory.** The Dirichlet Laplacian, its heat trace, and the inequalities of Luttinger, Faber–Krahn and Hong–Krahn–Szegő are not available in Mathlib. So the theorems above concern a sequence of numbers that satisfies the stated inequalities. Inequality (2.1) of the sharp shifts paper, a result of the Riesz paper, is also assumed.
- **Moving domains.** The cost formula (2.1), its second-order limit (1.1), the vertex sum rule for a general domain, and every theorem after Theorem 1.2.
- **Forests.** The entropy inequality (1.1), the Gaussian Hölder inequality, the trace bounds for potentials, and the stability estimates.
- **Zeta.** All of the Legendre draft, including the irrationality argument, and all of the oscillations draft. In the extrema draft, everything beyond the formulas for ζ(2) and ζ(3) on the disk and the ball. In the columns draft, the stronger 3-adic law and the asymptotics.
- **Trees and graphs.** The counting formula, potentials, sharpness, Theorem 1.6, Theorem 1.7 apart from (7.1), and the level coordinate and cutoff in Theorem 1.8.
- **Six papers with single steps only.** PaperSteps covers one scalar lemma each for half-order shifts, plate ratios, position memory, powers of the heat kernel, every index and the Riesz mean heat loss. Their main theorems are not in Lean.
- **Not started.** The papers on the hemisphere, sign domains, spectral powers and low dimensions.
- **Shifted Pólya.** [ExplicitHeat](../lean/htw/ExplicitHeat.lean) covers one lemma and needs the [separate project of He, Tang and Wang](codex-htw-validation.md). It is not among the files counted above.
- **Pólya and boxes.** The explicit dimensions for Pólya, the annulus, the remaining constants of the commutator argument, and for boxes Theorem 1.2, Theorem 1.3(i) in dimensions 3 to 212, Theorem 1.4, Proposition 1.5 and Section 8.

A Lean proof shows that the conclusion follows from the stated hypotheses. A reader must still compare those hypotheses with the papers.

Run `python3 ~/Documents/GitHub/math-ai/research-kit/tools/lean_check.py lean/*.lean`.

## Comparison of PaperSteps with six drafts

Prepared for Lotfi Hermi by Codex · 31 December 2026. **Pass for the 12 named conclusions in [PaperSteps.lean](../lean/PaperSteps.lean)** at SHA-256 prefix `6b444ab7d750c1f8`. I compared statements and hypotheses by hand, using Claude's existing build report. This review covers the scope of the formalizations only.

1. [Half-order shift](../tex/half-order-shift.tex#L68) `3242d6d15a567d66`. The five rational coefficients of the quartic agree. The tail covers equality at $w=1$ and gives the required weak inequality after adding $1/25$. The estimates reducing the integrals to these bounds are assumed.
2. [Plate ratios](../tex/plate-ratios.tex#L70) `602fb8375b1f615c`. The comparison between the two upper bounds holds for real $d>0$, covering every dimension used. The planar value $17/8$ is the first upper bound evaluated at two. The strict spectral inequality precedes this comparison.
3. [Position memory](../tex/position-memory.tex#L276) `e46af3d78ada21f9`. Both moment identities agree on substitution. In the plane identify $lR^2=j_{0,1}^2$. In space use the unit radius and $\lambda=\pi^2$. The radial eigenvalues and the moment identities are inputs.
4. [Power heat](../tex/power-heat.tex#L238) `3e3fd2f4d6fdcc32`. Set $a=2r/(2+r)$, $0<r\le2$, and $c=3/4$. The sum uses $1\le k<n$, including the empty sum at $n=1$. To recover the printed integral statement use $a c^{a-1}\int_0^n(1+x/c)^{a-1}\,dx=(n+c)^a-c^a$ and divide by the positive factors. Lean proves the resulting finite inequality. The separate small-exponent step uses $n\ge2$ and $0<a\le2/3$, including the endpoint.
5. [Every index](../tex/every-index.tex#L574) `43768174ad0fddd5`. For $d\ge15$, $r=(d-1)/2\ge7$. Given the printed equation and $t>6$, the bound is exactly the one for $R_d=\log r+t$. Existence and uniqueness of the root remain on paper.
6. [Riesz heat loss](../tex/riesz-heat-loss.tex#L279) `b5b8652dbf7c8953`. Each rounded sequence starts at or above its own $b$. The two threshold inequalities cover equality. In the count step take $K'=1-K$, $s=\sqrt{A/E}$ and $E\ge A>0$. For large dimension $0<K<1$ and $p\ge1$. Lemma 3.2 gives $0\le H\le H_+$, hence $pH\le K'A$ by the chosen threshold. The estimate of the count by the left side still uses the actual sequence.
