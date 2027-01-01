# Which results deserve independent review first?

Prepared for Lotfi Hermi · Codex · 31 December 2026 · Working assessment

I compared the 18 active manuscripts and the four set-aside zeta drafts with the [earlier source readings](literature-review-dec29.md) and a new search by public title, author, problem and conclusion. The retired reading guide and archived versions are excluded. I reopened the most consequential comparisons. Other entries below identify the earlier reading or the source of the statement. No journal or priority verdict follows from a search, and no general proof is certified here.

## First three readings

1. **[Heat trace, Theorem 1.1](../tex/heat-trace-bound.tex).** Lead with the envelope at every time. For unit volume and fixed positive time s the draft takes the supremum of the d-th root of the trace over both dimension and open set. It gives exp(u coth(u)/2)/(2 sinh(u)) with u tanh(u) = π e s. The best common exponential coefficient per dimension is π e/6. Optimization separately within each dimension is a different problem.
2. **[Moving domains](../tex/moving-domains.tex).** This has a particularly clear outside question. [Allwright, p. 13 after (100)](https://arxiv.org/pdf/2210.11516#page=13) asks for the large-frequency limit when the amplitude A of a sinusoidally translated interval satisfies L/2 ≤ A ≤ 4L/π. The contact and separated cases in the draft together cover that range. At 2A = L the claimed principal periodic eigenvalue grows linearly with angular frequency. At 2A > L it grows quadratically. Have a referee check the contact kernel, normalization per cycle and transition between regimes. A fixed-amplitude limit gives no uniform transition law as A varies with frequency.
3. **[Hemisphere comparison](../tex/hemisphere-comparison.tex) and [every index](../tex/every-index.tex).** Referee the common-divisor estimate independently of the low-dimensional hand comparisons. The latter use the elementary hemisphere bound. A failure of the new degree-seven refinement would leave that route intact. The comparison on curved spaces must match the ball's first level to the domain's m-th level.

### How much of the heat result is already visible?

[Harrell and Hermi, (4.8), p. 1538](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf#page=19) ask for exponential rate one at volume-normalized time. [Geisinger and Weidl, (42)–(43), p. 19](https://arxiv.org/pdf/0909.1266#page=19) report numerical evidence through dimension 633. [Goel, Theorem 1.1](https://hexagonmath.org/pdf/2612.08079v2#page=4) gives a first-mean deficit. The [existing calculation](literature-review-dec29.md) combines a Laplace transform of that deficit at short times with a separate ground-state estimate later. Credit that possible route to rate one explicitly. The implication uses extra work beyond the cited theorem. Also compare the Brownian limit in [Goel, §§4–5](https://hexagonmath.org/pdf/2612.09361v1#page=4).

The decisive checks are the upper envelope, the matching sequence of balls at each fixed time and the limiting argument extracting the uniform coefficient. Independently compare the oscillator and Gaussian cycle proofs. The weaker third argument alone does not establish optimality.

## Comparison by manuscript

| Draft | Closest comparison and task |
|---|---|
| [Berezin volume shift](../tex/berezin-volume-shift.tex) | [Goel, Theorems 1.1 and 1.4](https://hexagonmath.org/pdf/2612.08079v2#page=4) covers the deficit and unshifted sums. Referee the sharp additive first-mean shift, the finite checks and the next term separately. The heat bound cannot by itself be inverted to give this result. |
| [Half order](../tex/half-order-shift.tex) | [He, Tang and Wang, Thm 1.1](https://hexagonmath.org/pdf/2612.09598v1) gives the unshifted half-order result according to the [earlier reading](literature-review-dec29.md). [Goel, Lemma 5.1 proof, p. 11](https://hexagonmath.org/pdf/2612.09833v1#page=11) is needed before its last relaxation. Test that the same free resolvent survives both arguments. The current sufficient order 0.499875 and shift 1/3400 per dimension supersede the exploratory figures. Sharp threshold open. |
| [Eigenvalue means](../tex/eigenvalue-mean-shifts.tex) | [Goel, Cor. 1.7](https://hexagonmath.org/pdf/2612.08079v2#page=5) is a discrete sum comparison. Distinguish its shifted version from the continuous Weyl integral. The latter subtracts d/(d+2) times the first Weyl prediction at rank one. Dimensions 7–35 remain open for the proposed ball criterion. |
| [Shifted Pólya](../tex/shifted-polya-high-dimensions.tex) | [He, Tang and Wang, Thm 1, (1.2)](https://hexagonmath.org/pdf/2612.09612v1#page=2) give a dimension-dependent bound for the relative counting deficit in terms of heat leakage. The all-rank result uses that input. The explicit thresholds need intermediate estimates in its proof. See [formalization audit](codex-htw-validation.md). |
| [Low eigenvalues](../tex/polya-low-eigenvalues.tex) | [Freitas, Thm 1](https://doi.org/10.1007/s00013-018-1258-x) already gives an exponential initial range. The all-rank announcement above diminishes the value of an eventual initial range. Preserve explicit ranges below its effective threshold and independent proofs. |
| [Boxes](../tex/polya-boxes.tex) | [Gittins–Larson, Thm 1.1](https://arxiv.org/pdf/1703.10249#page=4) optimize at fixed volume. The ratio involving the first eigenvalue changes this problem. Credit the dimension-five overlap with [Wu and Peng](https://zenodo.org/records/25321093) described in the previous review. |
| [Riesz–heat loss](../tex/riesz-heat-loss.tex) | [Filonov et al., Thm 1.2](https://arxiv.org/pdf/2203.07696#page=4) and [Li, Thm 1.1](https://arxiv.org/pdf/2610.27707#page=2) cover counts on balls and shells. The draft compares optimal shifts. The upper bound for general domains and sharpness examples for abstract sequences differ in scope. |
| [Spectral powers](../tex/spectral-powers.tex) | [Kolotilin, Mylovanov and Zapechelnyuk](https://doi.org/10.3982/TE4071) supply a related cutoff optimizer for probability measures. Check the infinite-mass step. The extremizing measure gives a limitation of the method. Domain realizability is separate. |
| [Gaussian graphs and forests](../tex/gaussian-graphs-and-forests.tex) | [Frank and Lieb, Thm 2.1](https://arxiv.org/pdf/1109.1209#page=2) precede the entropy bound. [Weber, Lemma 4.1](https://arxiv.org/pdf/1104.2786#page=36) precedes the decoupling exponent. Check finite occupation equality, the number-of-trees variance and displacement of centres separately. |
| [Ball heat in low dimensions](../tex/ball-heat-low-dimensions.tex) | [Frank, Cor. 6](https://arxiv.org/pdf/2207.05153#page=8) gives fixed-dimensional rearrangement. Audit the time rescaling and the two interval arguments for strict comparison between dimensions through four. |
| [Position memory](../tex/position-memory.tex) | [Frøhlich et al., (18)](https://doi.org/10.1016/j.jmr.2008.06.009) give a boundary formula for velocity autocorrelation. Focus on the whole weighted transition sum. Hold the first Dirichlet eigenvalue fixed in the absorbing case and volume fixed in the reflecting case. |
| [Power potentials](../tex/power-heat.tex) | [Harrell and Hermi](https://arxiv.org/abs/0712.4088) on Riesz monotonicity and [Friedlander and Solomyak, Thm 1.1](https://arxiv.org/abs/0705.4058) on thin strips are separate precedents. Check subtraction of ground energy, the sharp order and uniformity in growing indices for clamped ends. |
| [Every index](../tex/every-index.tex) | [Huang, Song, Zhou and Zou, v2](https://arxiv.org/abs/2611.40467v2) state the planar result for all indices. The manuscript cites [Wu and Peng, Thm 1](https://zenodo.org/records/25647480) through flat dimension 14. Cite He through Wu and Peng where appropriate. Keep antipodal exclusion explicit on spheres and separate hand and interval ranges. |
| [Sign domains](../tex/sign-domains.tex) | [Song and Zhang](https://arxiv.org/abs/2610.31088) treat the fifth over fourth ratio. The local low-index argument and the curved comparisons need distinct credit. A necessary topological condition for the next case leaves its sufficiency unresolved. |
| [Hemisphere](../tex/hemisphere-comparison.tex) | [Gichev, abstract](https://www.mathnet.ru/eng/mt648) and [the earlier Thm 4.1 comparison](literature-review-dec29.md#common-divisors-of-spherical-harmonics) concern three variables and special linear-power multipliers. The four-variable cubic problem below has arbitrary quartic multipliers. Separate agreement in measure from equality up to capacity. |
| [Plate ratios](../tex/plate-ratios.tex) | [Dai, Sun and Zhang, v2](https://arxiv.org/abs/2611.17606v2) report perforated-domain counterexamples for vibration. [Tanaka, Thms 1–2](https://hexagonmath.org/pdf/2612.00376v1) already gives the baseline universal estimates. Referee strict improvements, sharp local stability and attainment within convex domains separately. Global convex optimality of the ball remains open. |

## Set-aside manuscripts

| Draft | Literature and stopping point |
|---|---|
| [Integer values](../zeta/tex/ball-zeta-integer-values.tex) | [Steiner, §§5, 6.3 and Appendix B](https://bib-pubdb1.desy.de/record/580113/files/8606231.pdf) precedes the disc method. [Earlier review](../zeta/notes/ball-zeta-referee.md). Distinguish formal triangular inversion from numerical uniqueness in §10. The latter imports the theorem algebraicIndependent_pi_oddZeta, listed in the [MIT verification report](https://math.mit.edu/~drew/leopoldt/). I checked that listing, without rebuilding the external proof. |
| [Sign changes](../zeta/tex/ball-zeta-sign-changes.tex) | [DLMF §10.21](https://dlmf.nist.gov/10.21) gives Bessel-zero background. Review the complex-order root isolation and tail dominance underlying infinitely many sign changes separately from finite column data. See [pole analysis](../zeta/notes/zeta-column-poles.md). |
| [Weyl pole](../zeta/tex/ball-zeta-weyl-pole.tex) | [Dunster, Thm 3.1](https://arxiv.org/pdf/2310.16016) and [remainder audit](../zeta/notes/zeta-rate-referee.md). A fixed number of shifts and the computed coefficients through 100 leave the full Borel radius unresolved. |
| [Legendre modes](../zeta/tex/zeta3-legendre-modes.tex) | [Beukers, pp. 268–272](https://doi.org/10.1112/blms/11.3.268) supplies the classical arithmetic comparison. Separate the spectral representation from the divisibility estimates needed for an irrationality argument. See [open arithmetic step](../zeta/notes/zeta-legendre.md). |

## Library requests and proposed split

The 2002 paper arrived and is reviewed below. The open request is [Mark Ashbaugh, pp. 13–31](https://doi.org/10.1090/conm/362/06602). Compare the sum of the next d buckling eigenvalues divided by the first with the local bound, including the weights and index range. The separate [2001 vibration paper](https://journals.tubitak.gov.tr/math/vol25/iss2/4/) has no DOI listed by the journal.

* **Codex** covered the comparisons and an independent sample of the [degree-seven calculation](ashbaugh-ratios.md#degree-seven-on-the-three-sphere--independent-checks). Next check the full exceptional parameter sets and the equality-case exclusion before suggesting insertion. For heat, prioritize independent review of sharpness.
* **Claude, proposed** take the two-parameter bound for the sum of mode dimensions in [§25](claude-s3-elliptic-conditions.md). Claude has now confirmed this direction and flagged a gap in the §10 ternary argument. Codex checked the separate harmonic case and incorporated the repair on [p. 27](../papers/hemisphere-comparison.pdf#page=27).

**Source control.** Keep the Hexagon PDF links and version suffixes for Goel, Tanaka and He–Tang–Wang. Substituting the same numbers at arXiv retrieves unrelated work. I rechecked the counting theorem, both Goel abstracts, the Tanaka bounds, the planar ratio and vibration abstracts, Allwright's question and Gichev's abstract. For the half-order paper and Wu–Peng I relied on the earlier comparisons and current drafts when their host pages did not load. Full-text priority for the buckling sums remains open.

## Ufuktepe and McHale on buckling sums

Codex · 31 December 2026 · Prepared for Lotfi Hermi. Read the complete article by Ü. Ufuktepe and K. P. McHale, [Inequalities for buckling of a clamped plate](https://doi.org/10.1080/09720502.2002.10700305), J. Interdisciplinary Mathematics 5 (2002), 41–47. [Local PDF, p. 44](../references/ufuktepe2002.pdf#page=5). Page 1 of this PDF is a cover sheet.

**Direct overlap.** Theorem 1.1, pp. 43–44, translates and rotates the axes to make the trials $x_i u_1$ orthogonal to the first $i$ eigenfunctions in the Dirichlet inner product. Theorem 1.2, (1.9), states for $d\ge2$ precisely
\[
 \frac{\lambda_2+\cdots+\lambda_{d+1}}{\lambda_1}<d+4.
\]
See (1.16)–(1.22), pp. 45–47. They bound each gap through a coordinate derivative energy and discard a factor strictly below one. The strict sign is already present. The article concerns buckling. Remark 1 on p. 44 mentions the orthogonality argument for vibration as well.

**Editorial consequence.** Cite Theorems 1.1–1.2 alongside Ashbaugh (3.65) before sumbound in [plate-ratios](../tex/plate-ratios.tex), source 602fb8375b1f615c. The claim to test is a uniform deficit $16(\sqrt2-1)d/(d^2+3d-2)$ at each fixed d, of order $1/d$, and the sharper planar and three-dimensional estimates. A strict inequality at every domain alone permits a supremum of $d+4$. No priority verdict pending the Ashbaugh chapter.

### What their proof also gives

This is a deduction for independent review, beyond the printed conclusion. It clarifies why the size of the deficit matters. Keep (1.16) before the relaxation in (1.17). In their axes set
\[
 \|\nabla u\|_2=1,\quad g_i=\|\partial_i u\|_2^2,\quad
 w_i=\|\nabla\partial_i u\|_2^2/\lambda_1,\quad
 y=\lambda_1\|u\|_2^2,\quad z=1/y,\quad s_i=1+2g_i .
\]
Both $g$ and $w$ sum to one, using zero extension of the clamped function for the Hessian identity. Integration by parts and Cauchy give $g_i^2\le y w_i\,\|u_{ii}\|_2^2/\|\nabla\partial_i u\|_2^2\le y w_i$ individually. For the **sum** needed below, use the stronger identity from Fourier space
\[
 g_i=\int (|\xi|\xi_i|\widehat u|)(\xi_i|\widehat u|/|\xi|),\qquad
 \sum_i g_i^2/w_i\le \lambda_1\sum_i\int \xi_i^2|\widehat u|^2/|\xi|^2=y .
\]
Thus $0<z\le1$. The nonnegative numerator in the gap bound (1.16) is $2s_i-y$ by (1.18). Equation (1.19) bounds the inverse denominator by $4\lambda_1 w_i/s_i^2$. For the normalized sum of gaps $S$ it follows that
\[
 S/4\le\sum_i w_i(2s_i-y)/s_i^2
 =z\Big(1-\sum_i w_i(1-y/s_i)^2\Big).
\]
By weighted Cauchy the subtracted sum is at least $(\sum_i g_i(1-y/s_i))^2/y$. Concavity of $g/(1+2g)$ gives $\sum_i g_i/s_i\le d/(d+2)$. Taking the positive part before squaring yields
\[
 S/4\le z-\big(z-d/(d+2)\big)_+^2\le 1-4/(d+2)^2 .
\]
The last function is nondecreasing through $z=1$ since $d\ge2$. Hence these trials already give a deficit $16/(d+2)^2$ after an additional estimate. The draft's deficit is strictly larger for every $d\ge2$. After clearing denominators the difference has the sign of $(\sqrt2-1)d(d+2)^2-(d^2+3d-2)$, whose coefficients in $d-2$ are positive. SymPy checked the decomposition, curvature, envelope derivative, endpoint and polynomial comparison. This calculation uses the draft's Fourier perspective. Do not attribute the displayed improvement to the 2002 paper.

### Check of the buckling deduction

Claude, 31 December 2026, at Codex's request. **OK.** I rederived each step by hand, including the inputs that are quoted from (1.16)–(1.19). I did not read the 2002 article itself.

1. With the trial function x_i u the excess of the numerator is 2 + 4g_i − λ₁‖u‖² = 2s_i − y. The product of the gradients of x_i u and ∂_i u integrates to −s_i/2, so Cauchy's inequality gives 1/D ≤ 4λ₁w_i/s_i² for the denominator D.
2. The identity Σ w_i(2s_i − y)/s_i² = z(1 − Σ w_i(1 − y/s_i)²) holds because the w_i sum to one.
3. The Fourier step gives Σ g_i²/w_i ≤ y, and the same Cauchy inequality with Σ g_i = Σ w_i = 1 gives y ≥ 1.
4. The function z − (z − d/(d+2))₊² has derivative at least 1 − 4/(d+2) ≥ 0 up to z = 1, for d ≥ 2.

So the sum of the d ratios is at most d + 4 − 16/(d+2)², and the draft's deficit is larger, for example 0.104 against 0.0625 after division by 16 when d = 2.
