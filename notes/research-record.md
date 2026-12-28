# Detailed research record

Prepared for Lotfi Hermi. This text was the body of the project README until 27 December 2026. It was moved here unedited apart from link paths. Page numbers for the heat draft were correct at paper ID e81fcf9006f52492. For the short overview see [the README](../README.md).

**Split on 27 December 2026.** The heat draft was condensed and divided into [the heat trace bound](../papers/heat-trace-bound.pdf), [Gaussian inequalities on graphs](../papers/gaussian-graphs-and-forests.pdf), [moving domains and position memory](../papers/moving-domains.pdf) and [low dimensions](../papers/ball-heat-low-dimensions.pdf). Links with page numbers below now open the [full version before the split](../archive/heat-ae63883021206b20.pdf), and section numbers refer to it. [What was shortened and why](claude-memory-literature-review.md).

## Reflecting disk update

[All angular modes at second order](../archive/heat-ae63883021206b20.pdf#page=64) · [Referee report](ripple-sign-review.md) · [Interval certificate](../python/check_ripple_sign.py). Section 14 gives an analytic proof for indices from 24 onward. Indices 3 through 23 use an interval calculation at later times. The former final subsection about the limitations of transform comparison now begins on p. 66.

## Links by topic

**Private reading draft for Lotfi, 27 December** · [Heat trace and entropy](../papers/heat-trace-bound.pdf) · [Source](../tex/heat-trace-bound.tex)

[Potential bounds and equality](../archive/heat-ae63883021206b20.pdf#page=8) · [Rooted forests and entropy](../archive/heat-ae63883021206b20.pdf#page=13) · [Review and priority caveats](codex-forest-review.md) · [Exact graph checks](../python/check_forest_general.py)

[Proposed trap stability](../archive/heat-ae63883021206b20.pdf#page=10) · [A common Gaussian center on a graph](../archive/heat-ae63883021206b20.pdf#page=14) · [Referee notes and open questions](heat-stability-review.md) · [Stability checks](../python/check_heat_stability.py)

[Full quantum state](../archive/heat-ae63883021206b20.pdf#page=12) · [Joint law on a graph](../archive/heat-ae63883021206b20.pdf#page=16) · [Quantum review](quantum-stability-review.md) · [Claude’s review of the earlier draft](claude-forest-review.md)

[Forest fluctuations and stability](../archive/heat-ae63883021206b20.pdf#page=17) · [Claude’s slower-loop argument](sharp-stability.md) · [Graph and fermion referee report](slow-loop-review.md) · [Graph and shell checks](../python/check_slow_loop.py)

[Two proofs of Gaussian smoothing stability](../archive/heat-ae63883021206b20.pdf#page=18) · [Particles and effective resistance](../archive/heat-ae63883021206b20.pdf#page=21) · [Variance referee report](variance-review.md) · [Claude’s independent proof](hypercontractive-stability.md) · [Numerical checks](../python/check_variance.py)

[Aligning Gaussian centers](../archive/heat-ae63883021206b20.pdf#page=22) · [Forest variance and the spectral gap](../archive/heat-ae63883021206b20.pdf#page=23) · [Moving harmonic trap](../archive/heat-ae63883021206b20.pdf#page=25) · [Referee notes](alignment-review.md) · [Network checks](../python/check_alignment.py)

[Second variations on graphs](../archive/heat-ae63883021206b20.pdf#page=24) · [Alternating roots and variable trap widths](../archive/heat-ae63883021206b20.pdf#page=26) · [Crossover for small changes](../archive/heat-ae63883021206b20.pdf#page=28) · [Referee report](second-variation-review.md) · [Numerical comparisons](../python/check_second_variation.py)

[Moving Dirichlet domains and the graph of energy levels](../archive/heat-ae63883021206b20.pdf#page=46) · [Hard-wall referee report](domain-response.md) · [Interval checks](../python/check_domain_response.py)

[Frequency test and temperature bounds](../archive/heat-ae63883021206b20.pdf#page=48) · [Motions of any size](../archive/heat-ae63883021206b20.pdf#page=49) · [Review of the oscillator comparison](thermal-width.md) · [Force and motion checks](../python/check_thermal_width.py)

[Fast motion and the critical interval](../archive/heat-ae63883021206b20.pdf#page=50) · [Claude’s taut string](large-shakes.md) · [Critical motion review](critical-motion.md) · [Half-line kernel and motion checks](../python/check_critical_motion.py)

[Circular motion, entropy and curvature](../archive/heat-ae63883021206b20.pdf#page=53) · [Probability currents on a graph](../archive/heat-ae63883021206b20.pdf#page=55) · [Rotating force review](rotating-force.md) · [Disk, ellipse and graph checks](../python/check_rotating_force.py)

[Weak fields and the eigenvalue ratio](../archive/heat-ae63883021206b20.pdf#page=55) · [Fractional moments and the critical correction](../archive/heat-ae63883021206b20.pdf#page=57) · [Response referee report](response-review.md) · [Moment and crossing checks](../python/check_response_moments.py)

[Position memory in boxes and balls](../archive/heat-ae63883021206b20.pdf#page=58) · [Claude’s reflecting pore argument](reflected-diffusion.md) · [Referee report on the time comparison](covariance-review.md) · [Rational and spectral checks](../python/check_box_covariance.py)

[Reflecting boxes in the remaining dimensions](../archive/heat-ae63883021206b20.pdf#page=60) · [Ripples on the disk](../archive/heat-ae63883021206b20.pdf#page=62) · [Limits of the transform comparison](../archive/heat-ae63883021206b20.pdf#page=64) · [Box and ripple referee report](box-rate-review.md) · [Claude’s independent checks](claude-box-rate-review.md)

[Tree operator, cube volume and directed graphs](../archive/heat-ae63883021206b20.pdf#page=38) · [Two proposed tree corrections](../archive/heat-ae63883021206b20.pdf#page=41) · [Claude’s review](claude-tree-review.md) · [Claude’s original calculation](tree-zeta.md) · [Referee report on the operator and rate](tree-operator-review.md) · [Second correction and prior work](tree-second-review.md) · [Moment and transform checks](../python/check_tree_second.py)

Sections 1–2 pair the angular and thermal arguments and derive a mean eigenvalue bound from entropy. Sections 3–4 discuss gas statistics, Gaussian field fluctuations and two proofs of the counting limit. Section 6 gives the [random tree, Tutte polynomial, parking and sandpile formulas](../archive/heat-ae63883021206b20.pdf#page=36). See the [exact enumeration checks](../python/check_heat_graph.py) and [referee notes on the graph limit and proposed mixed-state inequality](heat-referee-dec27.md). The [direct Gaussian proof](gaussian-proof.md), [ball asymptotics and logarithmic refinement](ball-airy-referee.md) and the tree convergence estimates on pp. 39–42 await independent review. [Rotation and finite-size checks](../python/check_graph_rate.py) · [Claude’s review of the preceding version](claude-shell-review.md). Section 8 now uses [interval arithmetic](../python/check_heat_23.py) only between 0.001 and 0.15. The sent packet is unchanged.

**Current working drafts** · [Quadratic bounds, local maxima and fragmentation](../zeta/papers/ball-zeta-integer-values.pdf) · [Nearest singularities and the failure of the dilation test](../zeta/papers/ball-zeta-sign-changes.pdf) · [Heat comparison through dimension three](../papers/heat-trace-bound.pdf)

[Spectral irrationality proof at three and its limits](../zeta/notes/zeta-legendre.md) · [Odd zeta values and sharp degree](../zeta/notes/zeta-independence.md) · [Explicit odd counterexample](../zeta/notes/zeta-witness.md) · [Real endpoint proof](../zeta/notes/zeta-endpoints.md)

[Research summary and prior work](../zeta/notes/zeta-priorities.md) · [Quadratic review](../zeta/notes/claude-zeta-review-6.md) · [Noncancellation certificate](../zeta/python/check_zeta_jump.py). See the [proposed infinite family of counterexamples](../zeta/notes/zeta-phase.md), [all-mode classification and referee report](../zeta/notes/zeta-wiggles.md), [new review queue](../zeta/notes/zeta-next.md), [radius argument](../zeta/notes/zeta-radius.md) and [three open affine cases](../zeta/notes/zeta-exclusion.md). The new arguments await independent review. These drafts are separate from the archived reading packet.

**New research drafts for Lotfi · 25 December, evening** · [Sharp shifts for Dirichlet eigenvalue means](../papers/eigenvalue-mean-shifts.pdf) · [The ball zeta function near the Weyl pole](../zeta/papers/ball-zeta-weyl-pole.pdf) · [Updated Riesz discussion](../papers/berezin-volume-shift.pdf)

The shift supplement gives candidate proofs for all indices in dimensions 2, 4 and 5. Its dimension 3 estimates leave indices 154–217. On 28 December a [shorter version](claude-dirichlet-shift.md) replaced it and covers these indices too. The zeta supplement separates the arithmetic proof of nonvanishing from the open full Borel radius question. Both supplements await independent review and are separate from the version 3 packet below.

**For Lotfi** · [Reading packet with bookmarks](../archive/version-3/lotfi-packet.pdf) · [One-page guide](../archive/version-3/lotfi-review.pdf) · [Manuscripts and checks](../archive/version-3/lotfi-sources.zip) · [Review record](lotfi-review.md)

The first version went to Lotfi on 25 December 2026. A copy is in [archive](../archive/lotfi-packet-v1.pdf). The files above are version 3. [Version 2](../archive/lotfi-packet-v2.pdf) is kept too. Neither is recorded as sent.

The [working revisions](priority-review.md) add zeta asymptotics and stronger Pólya ranges after version 3. The packet and ZIP above are preserved snapshots. Update the reading guide and version label before assembling another packet. To assemble it run `python3 tools/packet.py` with pypdf installed. It checks the target pages of cross-references and bookmarks and packages only the listed materials.

[Read the current heat draft](../papers/heat-trace-bound.pdf) · [LaTeX](../tex/heat-trace-bound.tex) · [Numerical checks](../python/check_heat.py)

## Research status

The main target is a conjecture of **Evans M. Harrell II and Lotfi Hermi**. The draft gives an all-dimensional proof candidate for the heat trace inequality, then the spectral zeta and positive transform inequalities. The rate in the exponent increases from 1 to πed/6. The argument also yields optimal dimension-uniform envelopes for the heat trace and counting function after taking dth roots. Optimality here concerns the supremum over dimensions. [Theorem 4 and Lemma 5](../archive/heat-ae63883021206b20.pdf#page=32) characterize the best fixed-dimensional rate by a minimum on the ball and derive the first correction as dimension grows. See [review questions and spectral experiments](fixed-dimension.md). [Claude’s referee report](claude-heat-review.md) found no mathematical error through Section 5 at version ca21fdf52fd8d3b1. Priority remains open.

[Theorem 6 and Corollary 7](../archive/heat-ae63883021206b20.pdf#page=34) connect the ball heat trace with Brownian excursion area and give the next logarithmic correction. See the [derivations and numerical comparisons](airy-trace.md). Claude recorded an OK review for Section 6 at f78df5c5aff06d01 in the [ledger](review-ledger.md).

**Lean and certificates, 27 December.** [Heat.lean](../lean/Heat.lean) checks Theorem 1, assuming Luttinger's inequality and two min–max comparisons. [certify_gw.py](../python/certify_gw.py) makes the Geisinger–Weidl comparison rigorous for every dimension from 2 to 633 and every time. [Scope and assumptions](lean-heat.md) · [Tools used](tools-used.md) · [All Lean files, 28 December](lean-recent.md)

## Rectangles and boxes

[Draft paper](../papers/polya-boxes.pdf) · [LaTeX](../tex/polya-boxes.tex) · [Claude’s review and additions](claude-box-review.md). The best multiple of λ₁ that can be added to Pólya’s bound, for every rectangle and every k, and for boxes in dimensions 2 to 212. Not in the packet for Lotfi.

## Pólya application

[Pólya paper](../papers/polya-low-eigenvalues.pdf) · [LaTeX](../tex/polya-low-eigenvalues.tex) · [Numerical tests](../python/check_polya.py) · [Codex referee report and proposed larger range](codex-polya-review.md)

[Theorem 3 review](codex-polya-3.md) · [Airy threshold certificate](../python/certify_airy.py)

Theorem 3 removes the earlier logarithmic loss. For fixed 0 < C < C_* it gives the Pólya inequality for k ≤ (Cd)^(d/2) in all sufficiently large dimensions. Codex found no error in the reviewed argument and enclosed C_* between 2.0288589 and 2.0288590. This supersedes the proposed extension in the first report. Run `python3 python/check_polya.py` with mpmath, NumPy and SciPy. The separate `python3 python/certify_airy.py` needs python-flint and SciPy.

[Theorem 4 review](codex-polya-4.md) includes independent checks in dimensions 4–6. For every open set of finite volume the heat trace criterion gives Pólya’s inequality for the first 14, 50, 196, 847, 3,969, 20,017 and 107,836 eigenvalues in dimensions 4 to 10. [Section 9](../papers/polya-low-eigenvalues.pdf#page=16) extends this to the first 6, 16, 53, 200, 851, 3,974, 20,022 and 107,845 eigenvalues in dimensions 3 to 10 · [Notes](cone-averages.md) · [Later cases](cone-dimensions.md) · Certificates [for k ≤ 52](../python/certify_cones.py) and [beyond](../python/certify_cones_more.py). Codex [reviewed the first six cases](cone-referee.md) and found the argument sound. It later [reviewed the other 28 cases](cone-referee.md) and found no blocking issue. Proposition 14 adds an inequality that is sharp for k equal balls. It awaits review. The [ball arithmetic certificate](../python/certify_polya.py) also covers the last column of the table, up to dimension 100. `python3 python/certify_polya.py` takes about 40 seconds, and `python3 python/certify_polya.py 4 5 6` runs selected dimensions in about a second.

Theorem 5 gives the following computer-assisted ranges for all k ≤ (Cd)^(d/2) and all d ≥ D.

| C | 1 | 5/4 |
|---|---|---|
| D | 9 | 125 |

An earlier version also listed C = 3/2 from d = 275. Theorem 6 now has it from d = 160.

[Section 7 review](codex-polya-5.md) · [Power-range certificate](../python/certify_power.py) · [Larger constants](../python/certify_larger.py) · [Independent checks](../python/verify_nine.py). Run without Python optimization so assertions are active.

[Approach to the limiting constant](polya-edge.md) proposes the leading correction for the best single-time test. [Additional certificates](../python/verify_edge.py) cover eight constants above 2. [Claude reviewed the leading correction](claude-polya-edge.md).

[Refined threshold calculation](edge-correction.md) gives a candidate expansion through order 1/d, with a relative heat-trace correction. [Numerical diagnostics](../python/check_edge.py) · [Claude’s review](claude-edge-correction.md).

**Theorem 6** gives the proposed range through C = 19/5. The [spherical comparison and kernel estimates](spherical-comparison.md) lower all eight starting dimensions. These are sufficient cutoffs.

| C | 3/2 | 7/4 | 2 | 5/2 | 3 | 7/2 | 15/4 | 19/5 |
|---|---|---|---|---|---|---|---|---|
| D | 160 | 200 | 250 | 420 | 850 | 3700 | 67000 | 5200000 |

[Section 8](../papers/polya-low-eigenvalues.pdf#page=9) contains the proof. [Notes on the explicit form](explicit-dimension.md) · [Certificate for the dimensions](../python/certify_dimension.py) · [Certificate for the limit](../python/certify_commutator.py) · [Claude’s review](claude-shifted.md) · [Section 8 review](lotfi-review.md). Independent human review remains open.

**Theorem 7** gives k ≤ (9d/2)^(d/2) in all sufficiently large dimensions, with no explicit threshold. It depends on preprints of Peteranderl and Goel from December 2026. Codex supplied [a hand argument for its numerical step](finite-cycle-and-goel.md), now in the paper. [Certificate](../python/certify_first_order.py) · [Lean](../lean/FirstOrder.lean) · [Review](literature-review-dec27.md).

Earlier steps are recorded in the [Fourier obstruction](cluster-gap.md), [curved cutoff](cluster-optimization.md), [weighted test](weighted-cluster.md), [two-point criterion](pair-cluster.md), [joint estimate](joint-cluster.md), [overlap limit](overlap-cluster.md) and [shifted endpoint](shifted-overlap.md).

## Riesz means

[Paper](../papers/berezin-volume-shift.pdf) · [LaTeX](../tex/berezin-volume-shift.tex) · [Review questions and prior work](riesz.md) · [Numerical tests](../python/check_riesz.py)

The new draft proposes a volume-only correction of d V^(−2/d)/3 to the mean of the first k Dirichlet eigenvalues, uniformly in the dimension and index. It extends a projection estimate in Goel’s December 24 preprint. [Claude’s review](claude-riesz-review.md) found no mathematical error at version f081957821ee158c and requested a citation, now included. Priority remains open. Run `python3 python/check_riesz.py` with mpmath.

Theorem 4 proposes that the optimal Riesz shift per dimension matches the heat shift through the first Airy correction, πe/6 + 6.98183… d^(−2/5) up to an error of order d^(−3/5) log d. This would give πe/6 in all sufficiently large dimensions. Section 10 of the [working Riesz draft](../tex/berezin-volume-shift.tex) gives a proposed computer-assisted proof in all dimensions, pending independent review. [Claude reviewed Theorem 4](claude-riesz-review.md) · [SciPy diagnostics](../python/check_riesz_sharp.py)

[Section 11 on free fermions](../papers/berezin-volume-shift.pdf#page=13) derives a proposed kinetic energy bound from position entropy and checks sharpness across dimensions using filled oscillator shells. A Gaussian disproves the direct substitution of effective volume into the full shifted container inequality in dimensions 1–6. [Claude’s original note](fermion-entropy.md) · [Review](slow-loop-review.md)

Theorem 5 of the Riesz draft proposes that at each fixed dimension the optimal shifts increase strictly with order γ ≥ 1 and approach the optimal heat shift with error O_d(1/γ). [Review questions](gemini-2.md) · [Claude’s Theorem 5 review](claude-riesz-review.md).

Theorem 6 gives a proposed formula for the leading large-order coefficient from the second derivative of the normalized heat trace at equality. It yields a positive coefficient in dimension one, approximately 1.00740116932. Positivity in all higher dimensions remains open here. [Review questions](order-limit.md) · [Interval certificate and numerical checks](../python/check_order.py) · [Claude’s fourth report](claude-riesz-review.md).

Theorem 7 gives asymptotic optimality of the ball at energies proportional to d² for each fixed Riesz order at least two. Proposition 8 bounds the possible improvement over the ball for individual eigenvalues. [Research note](ball-limit.md) · [Section 8 review](codex-riesz-7.md) · [Diagnostics](../python/check_limit.py)

[Matthias Baur](https://arxiv.org/pdf/2610.13256) gives the order-one obstruction. Theorem 9 shows that some volume-preserving ellipsoids beat the ball at selected energies for orders through and slightly above two in each fixed dimension d ≥ 2. [Analytic comparison and review of the conflicting claim in Alexa v4](codex-ellipsoid.md) · [Numerical diagnostics](../python/check_ellipsoids.py) · [Regular-energy comparison](codex-alexa.md).

[Second-cluster threshold](riesz-threshold.md) · [Exact planar check](../python/check_riesz_threshold.py). The proposed critical order for positive second variation between the second and third distinct disk eigenvalues lies in (2.3372315, 2.3372317). The argument awaits independent review.

## Research priorities for Lotfi

| Objective | Next test |
|---|---|
| Independent verification of Harrell–Hermi | Seek external mathematical review of [the heat draft](../tex/heat-trace-bound.tex), especially sharpness and the fixed-dimensional rate. |
| Pólya range | Section 8 has been checked internally. Seek an independent assessment of the kernel limit and uniformity in the index. |
| Restricted Fourier test | A [strict descent direction](fourier-variation.md) explains the numerical gap in [Claude’s report](claude-shifted.md). Seek a sharp dual bound. |
| Asymptotic order-one ball optimality | The [necessary heat deficit](order-one-deficit.md) excludes an excess on heat-maximizing sequences. Determine whether first-mean maximizers saturate the heat bound. |
| Finite-order ball optimality | Test higher eigenvalue clusters and finite deformations beyond the [local threshold](riesz-threshold.md). |
| Explicit dimensions | Done in Section 8, see [the notes](explicit-dimension.md). Seek an independent review. |

## Literature and review request for Claude

[Detailed literature review](literature.md) · [37 citation records screened](citation-screen.md)

1. [Harrell and Hermi, published version, p. 1538](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf#page=19) gives the transform conjecture (4.6), Conjecture 4.2 on the spectral zeta function (4.7), and the heat trace inequality (4.8). The [arXiv version](https://arxiv.org/pdf/0712.4088#page=22) numbers these (71)–(73). Distinguish sharpness of the leading prefactor from sharpness of the shift.
2. [Geisinger and Weidl, pp. 3, 5 and 19](https://arxiv.org/pdf/0909.1266#page=19) give the Luttinger comparison in (7) and report that (42) implies the Harrell–Hermi conjecture for 2 ≤ d ≤ 633 based on a numerical comparison for all positive times. Beyond 633 the comparison bound fails at some times. That does not furnish a counterexample. Their estimate addresses a different short-time issue, the order of the boundary correction.
3. Searches for the Harrell–Hermi conjecture, its heat and spectral zeta versions, and the oscillator argument did not locate a prior all-dimensional proof. Please cross-check later citing papers and equivalent inequalities in entropy or semigroup form. An unindexed or differently named result could change the novelty assessment.
4. For **Mark Ashbaugh**, [Li, Tang and Zhang, July 2026](https://arxiv.org/abs/2607.01135) already claim a proof of the Ashbaugh–Benguria reciprocal-gap conjecture in all dimensions. I did not assess that proof. It is not the target of this draft.

## Mathematical checks requested

- Check the power and root in (2), the min–max direction after zero extension, and the factor of two for the oscillator with kinetic energy −Δ. The comparison uses a unit-volume ball in dimension md, not m separate d-dimensional balls.
- Recompute the optimized logarithm and its derivative. The elementary inequality needs 3(u coth u − 1) > u tanh u for every positive u.
- Audit the radial trial space and multiplicity. The large-dimension limit is taken at fixed positive scaled time before sending that time to zero. For the counting lower bound the angular ratio approaches its target from below only after the dimension limit.
- Check the Mellin power d/2 − ρ. It is negative. The improvement of the heat trace bound decreases the zeta upper bound.

With mpmath installed, run `python3 tools/session.py check`. The 21 sampled optimizations and interval tests passed, as did four sequences of shell lower bounds with five dimensions each. These checks test formulas and do not establish the inequalities. The checker also tests the angular generating function, the first radial Bessel zero, and the expansion of the optimized bound. Run `python3 tools/build.py heat` to rebuild.

## Proofs for Lotfi Hermi

[Four moments suffice and three do not](four-moments.md) gives C_* > 2.02817 by quartic interpolation and a three-moment obstruction for general nonnegative laws. [Rational checks](../python/check_four.py) · [Claude’s review](claude-four-moments.md).

[Eight excursion moments](moment-proof.md) give a hand proof of C_* > 2.028. The [exact rational checker](../python/check_moments.py) narrows the interval to (2.028858908661937, 2.028858908661938) using 27 moments. [Lean proof of the four-moment version from the moment recurrence and root equation](../lean/Moment.lean) · [Mathematical review](claude-riesz-review.md) · [Lean audit](claude-codex-audit.md).

[Analytic Airy bound and formalization scope](proof-options.md) · [Lean proofs](../lean/Transfer.lean) · [Independent checks for dimensions 4–6](../python/verify_low.py) · [Review](codex-polya-4.md)

The draft recipient was standardized to Lotfi Hermi, including archived sources. Historical IDs in filenames and reviews refer to the originals before that metadata edit. The heat paper at f78df5c5aff06d01 changed only in the recipient line.
