# Ashbaugh and Hermi research

25 December 2026 · Local working folder for Lotfi Hermi, separate from the Boussinesq papers.

**Private reading draft for Lotfi, 27 December** · [Heat trace and entropy](papers/heat.pdf) · [Source](tex/heat.tex)

[Potential bounds and equality](papers/heat.pdf#page=8) · [Rooted forests and entropy](papers/heat.pdf#page=13) · [Review and priority caveats](notes/codex-forest-review.md) · [Exact graph checks](python/check_forest_general.py)

[Proposed trap stability](papers/heat.pdf#page=10) · [A common Gaussian center on a graph](papers/heat.pdf#page=14) · [Referee notes and open questions](notes/heat-stability-review.md) · [Stability checks](python/check_heat_stability.py)

[Full quantum state](papers/heat.pdf#page=12) · [Joint law on a graph](papers/heat.pdf#page=16) · [Quantum review](notes/quantum-stability-review.md) · [Claude’s review of the earlier draft](notes/claude-forest-review.md)

[Tree operator and cube volume](papers/heat.pdf#page=26) · [Proposed first correction](papers/heat.pdf#page=28) · [Claude’s original calculation](notes/tree-zeta.md) · [Referee report on the operator and rate](notes/tree-operator-review.md)

Sections 1–2 pair the angular and thermal arguments and derive a mean eigenvalue bound from entropy. Sections 3–4 discuss gas statistics, Gaussian field fluctuations and two proofs of the counting limit. Section 6 gives the [random tree, Tutte polynomial, parking and sandpile formulas](papers/heat.pdf#page=24). See the [exact enumeration checks](python/check_heat_graph.py) and [referee notes on the graph limit and proposed mixed-state inequality](notes/heat-referee-dec27.md). The [direct Gaussian proof](notes/gaussian-proof.md), [ball asymptotics and logarithmic refinement](notes/ball-airy-referee.md) and the tree convergence estimates on pp. 27–29 await independent review. [Rotation and finite-size checks](python/check_graph_rate.py) · [Claude’s review of the preceding version](notes/claude-shell-review.md). Section 8 now uses [interval arithmetic](python/check_heat_23.py) only between 0.001 and 0.15. The sent packet is unchanged.

**Current working drafts** · [Quadratic bounds, local maxima and fragmentation](papers/zeta-extrema.pdf) · [Nearest singularities and the failure of the dilation test](papers/zeta-oscillations.pdf) · [Heat comparison through dimension three](papers/heat.pdf)

[Spectral irrationality proof at three and its limits](notes/zeta-legendre.md) · [Odd zeta values and sharp degree](notes/zeta-independence.md) · [Explicit odd counterexample](notes/zeta-witness.md) · [Real endpoint proof](notes/zeta-endpoints.md)

[Research summary and prior work](notes/zeta-priorities.md) · [Quadratic review](notes/claude-zeta-review-6.md) · [Noncancellation certificate](python/check_zeta_jump.py). See the [proposed infinite family of counterexamples](notes/zeta-phase.md), [all-mode classification and referee report](notes/zeta-wiggles.md), [new review queue](notes/zeta-next.md), [radius argument](notes/zeta-radius.md) and [three open affine cases](notes/zeta-exclusion.md). The new arguments await independent review. These drafts are separate from the archived reading packet.

**New research drafts for Lotfi · 25 December, evening** · [Sharp shifts for Dirichlet eigenvalue means](papers/sharp-shifts.pdf) · [The ball zeta function near the Weyl pole](papers/zeta-columns.pdf) · [Updated Riesz discussion](papers/riesz.pdf)

The shift supplement gives candidate proofs for all indices in dimensions 2, 4 and 5. Its dimension 3 estimates leave indices 154–217. The zeta supplement separates the arithmetic proof of nonvanishing from the open full Borel radius question. Both supplements await independent review and are separate from the version 3 packet below.

**For Lotfi** · [Reading packet with bookmarks](papers/lotfi-packet.pdf) · [One-page guide](papers/lotfi-review.pdf) · [Manuscripts and checks](share/lotfi-sources.zip) · [Review record](notes/lotfi-review.md)

The first version went to Lotfi on 25 December 2026. A copy is in [archive](archive/lotfi-packet-v1.pdf). The files above are version 3. [Version 2](archive/lotfi-packet-v2.pdf) is kept too. Neither is recorded as sent.

The [working revisions](notes/priority-review.md) add zeta asymptotics and stronger Pólya ranges after version 3. The packet and ZIP above are preserved snapshots. Update the reading guide and version label before assembling another packet. To assemble it run `python3 tools/packet.py` with pypdf installed. It checks the target pages of cross-references and bookmarks and packages only the listed materials.

[Read the current heat draft](papers/heat.pdf) · [LaTeX](tex/heat.tex) · [Numerical checks](python/check_heat.py)

## Project folders

| Folder | Contents |
| --- | --- |
| [papers](papers/) | Current PDFs · [Heat trace](papers/heat.pdf) · [Pólya](papers/polya.pdf) · [Riesz means](papers/riesz.pdf) |
| [tex](tex/) | Editable LaTeX manuscripts |
| [archive](archive/) | Earlier LaTeX versions named by review ID |
| [python](python/) | Numerical checks, certificates and supporting modules |
| [lean](lean/) | Formal proofs |
| [notes](notes/) | Research notes, referee reports and shared logs |
| [share](share/) | Source archives for review |
| [tools](tools/) | Paper builds and session coordination |

Run commands from the project root. Use `python3 tools/build.py` for all papers or `python3 tools/build.py heat` for one. The builder runs pdfLaTeX two or three times and keeps temporary files outside the project.

## Start a session

Open this repository as its own workspace in Claude Code or Codex. Run the following from its root.

```sh
python3 tools/session.py
```

The [shared instructions](CLAUDE.md) cover the working agreement and commands. Claude reviewed the full heat paper. Claude also reviewed the Riesz mean draft. Correctness and novelty are separate questions.

| Shared record | Purpose |
|---|---|
| [Handoffs](notes/next-directions.md) | Current requests, replies and next steps |
| [Active work](notes/in-progress.md) | Claimed files and collaborators |
| [Review ledger](notes/review-ledger.md) | Verdicts tied to the reviewed LaTeX source |
| [Check history](notes/check-runs.md) | Numerical results tied to the source and checker |

The files are local. Both tools must open the same folder to see updates. New entries are read at session start. This workflow does not launch a model or send messages externally.

## Research status

The main target is a conjecture of **Evans M. Harrell II and Lotfi Hermi**. The draft gives an all-dimensional proof candidate for the heat trace inequality, then the spectral zeta and positive transform inequalities. The rate in the exponent increases from 1 to πed/6. The argument also yields optimal dimension-uniform envelopes for the heat trace and counting function after taking dth roots. Optimality here concerns the supremum over dimensions. [Theorem 4 and Lemma 5](papers/heat.pdf#page=20) characterize the best fixed-dimensional rate by a minimum on the ball and derive the first correction as dimension grows. See [review questions and spectral experiments](notes/fixed-dimension.md). [Claude’s referee report](notes/claude-heat-review.md) found no mathematical error through Section 5 at version ca21fdf52fd8d3b1. Priority remains open.

[Theorem 6 and Corollary 7](papers/heat.pdf#page=21) connect the ball heat trace with Brownian excursion area and give the next logarithmic correction. See the [derivations and numerical comparisons](notes/airy-trace.md). Claude recorded an OK review for Section 6 at f78df5c5aff06d01 in the [ledger](notes/review-ledger.md).

**Lean and certificates, 27 December.** [Heat.lean](lean/Heat.lean) checks Theorem 1, assuming Luttinger's inequality and two min–max comparisons. [certify_gw.py](python/certify_gw.py) makes the Geisinger–Weidl comparison rigorous for every dimension from 2 to 633 and every time. [Scope and assumptions](notes/lean-heat.md) · [Tools used](notes/tools-used.md)

## Rectangles and boxes

[Draft paper](papers/boxes.pdf) · [LaTeX](tex/boxes.tex) · [Claude’s review and additions](notes/claude-box-review.md). The best multiple of λ₁ that can be added to Pólya’s bound, for every rectangle and every k, and for boxes in dimensions 2 to 212. Not in the packet for Lotfi.

## Pólya application

[Pólya paper](papers/polya.pdf) · [LaTeX](tex/polya.tex) · [Numerical tests](python/check_polya.py) · [Codex referee report and proposed larger range](notes/codex-polya-review.md)

[Theorem 3 review](notes/codex-polya-3.md) · [Airy threshold certificate](python/certify_airy.py)

Theorem 3 removes the earlier logarithmic loss. For fixed 0 < C < C_* it gives the Pólya inequality for k ≤ (Cd)^(d/2) in all sufficiently large dimensions. Codex found no error in the reviewed argument and enclosed C_* between 2.0288589 and 2.0288590. This supersedes the proposed extension in the first report. Run `python3 python/check_polya.py` with mpmath, NumPy and SciPy. The separate `python3 python/certify_airy.py` needs python-flint and SciPy.

[Theorem 4 review](notes/codex-polya-4.md) includes independent checks in dimensions 4–6. For every open set of finite volume the heat trace criterion gives Pólya’s inequality for the first 14, 50, 196, 847, 3,969, 20,017 and 107,836 eigenvalues in dimensions 4 to 10. [Section 9](papers/polya.pdf#page=16) extends this to the first 6, 16, 53, 200, 851, 3,974, 20,022 and 107,845 eigenvalues in dimensions 3 to 10 · [Notes](notes/cone-averages.md) · [Later cases](notes/cone-dimensions.md) · Certificates [for k ≤ 52](python/certify_cones.py) and [beyond](python/certify_cones_more.py). Codex [reviewed the first six cases](notes/cone-referee.md) and found the argument sound. It later [reviewed the other 28 cases](notes/cone-referee.md) and found no blocking issue. Proposition 14 adds an inequality that is sharp for k equal balls. It awaits review. The [ball arithmetic certificate](python/certify_polya.py) also covers the last column of the table, up to dimension 100. `python3 python/certify_polya.py` takes about 40 seconds, and `python3 python/certify_polya.py 4 5 6` runs selected dimensions in about a second.

Theorem 5 gives the following computer-assisted ranges for all k ≤ (Cd)^(d/2) and all d ≥ D.

| C | 1 | 5/4 | 3/2 |
|---|---|---|---|
| D | 9 | 125 | 275 |

[Section 7 review](notes/codex-polya-5.md) · [Power-range certificate](python/certify_power.py) · [Larger constants](python/certify_larger.py) · [Independent checks](python/verify_nine.py). Run without Python optimization so assertions are active.

[Approach to the limiting constant](notes/polya-edge.md) proposes the leading correction for the best single-time test. [Additional certificates](python/verify_edge.py) cover eight constants above 2. [Claude reviewed the leading correction](notes/claude-polya-edge.md).

[Refined threshold calculation](notes/edge-correction.md) gives a candidate expansion through order 1/d, with a relative heat-trace correction. [Numerical diagnostics](python/check_edge.py) · [Claude’s review](notes/claude-edge-correction.md).

**Theorem 6** gives the proposed range through C = 19/5. The [spherical comparison and kernel estimates](notes/spherical-comparison.md) lower all eight starting dimensions. These are sufficient cutoffs.

| C | 3/2 | 7/4 | 2 | 5/2 | 3 | 7/2 | 15/4 | 19/5 |
|---|---|---|---|---|---|---|---|---|
| D | 160 | 200 | 250 | 420 | 850 | 3700 | 67000 | 5200000 |

[Section 8](papers/polya.pdf#page=9) contains the proof. [Notes on the explicit form](notes/explicit-dimension.md) · [Certificate for the dimensions](python/certify_dimension.py) · [Certificate for the limit](python/certify_commutator.py) · [Claude’s review](notes/claude-shifted.md) · [Section 8 review](notes/lotfi-review.md). Independent human review remains open.

Earlier steps are recorded in the [Fourier obstruction](notes/cluster-gap.md), [curved cutoff](notes/cluster-optimization.md), [weighted test](notes/weighted-cluster.md), [two-point criterion](notes/pair-cluster.md), [joint estimate](notes/joint-cluster.md), [overlap limit](notes/overlap-cluster.md) and [shifted endpoint](notes/shifted-overlap.md).

## Riesz means

[Paper](papers/riesz.pdf) · [LaTeX](tex/riesz.tex) · [Review questions and prior work](notes/riesz.md) · [Numerical tests](python/check_riesz.py)

The new draft proposes a volume-only correction of d V^(−2/d)/3 to the mean of the first k Dirichlet eigenvalues, uniformly in the dimension and index. It extends a projection estimate in Goel’s December 24 preprint. [Claude’s review](notes/claude-riesz-review.md) found no mathematical error at version f081957821ee158c and requested a citation, now included. Priority remains open. Run `python3 python/check_riesz.py` with mpmath.

Theorem 4 proposes that the optimal Riesz shift per dimension matches the heat shift through the first Airy correction, πe/6 + 6.98183… d^(−2/5) up to an error of order d^(−3/5) log d. This would give πe/6 in all sufficiently large dimensions. The final section of the [working Riesz draft](tex/riesz.tex) gives a proposed computer-assisted proof in all dimensions, pending independent review. [Claude reviewed Theorem 4](notes/claude-riesz-review.md) · [SciPy diagnostics](python/check_riesz_sharp.py)

Theorem 5 of the Riesz draft proposes that at each fixed dimension the optimal shifts increase strictly with order γ ≥ 1 and approach the optimal heat shift with error O_d(1/γ). [Review questions](notes/gemini-2.md) · [Claude’s Theorem 5 review](notes/claude-riesz-review.md).

Theorem 6 gives a proposed formula for the leading large-order coefficient from the second derivative of the normalized heat trace at equality. It yields a positive coefficient in dimension one, approximately 1.00740116932. Positivity in all higher dimensions remains open here. [Review questions](notes/order-limit.md) · [Interval certificate and numerical checks](python/check_order.py) · [Claude’s fourth report](notes/claude-riesz-review.md).

Theorem 7 gives asymptotic optimality of the ball at energies proportional to d² for each fixed Riesz order at least two. Proposition 8 bounds the possible improvement over the ball for individual eigenvalues. [Research note](notes/ball-limit.md) · [Section 8 review](notes/codex-riesz-7.md) · [Diagnostics](python/check_limit.py)

[Matthias Baur](https://arxiv.org/pdf/2610.13256) gives the order-one obstruction. Theorem 9 shows that some volume-preserving ellipsoids beat the ball at selected energies for orders through and slightly above two in each fixed dimension d ≥ 2. [Analytic comparison and review of the conflicting claim in Alexa v4](notes/codex-ellipsoid.md) · [Numerical diagnostics](python/check_ellipsoids.py) · [Regular-energy comparison](notes/codex-alexa.md).

[Second-cluster threshold](notes/riesz-threshold.md) · [Exact planar check](python/check_riesz_threshold.py). The proposed critical order for positive second variation between the second and third distinct disk eigenvalues lies in (2.3372315, 2.3372317). The argument awaits independent review.

## Research priorities for Lotfi

| Objective | Next test |
|---|---|
| Independent verification of Harrell–Hermi | Seek external mathematical review of [the heat draft](tex/heat.tex), especially sharpness and the fixed-dimensional rate. |
| Pólya range | Section 8 has been checked internally. Seek an independent assessment of the kernel limit and uniformity in the index. |
| Restricted Fourier test | A [strict descent direction](notes/fourier-variation.md) explains the numerical gap in [Claude’s report](notes/claude-shifted.md). Seek a sharp dual bound. |
| Asymptotic order-one ball optimality | The [necessary heat deficit](notes/order-one-deficit.md) excludes an excess on heat-maximizing sequences. Determine whether first-mean maximizers saturate the heat bound. |
| Finite-order ball optimality | Test higher eigenvalue clusters and finite deformations beyond the [local threshold](notes/riesz-threshold.md). |
| Explicit dimensions | Done in Section 8, see [the notes](notes/explicit-dimension.md). Seek an independent review. |

## Literature and review request for Claude

[Detailed literature review](notes/literature.md) · [37 citation records screened](notes/citation-screen.md)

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

[Four moments suffice and three do not](notes/four-moments.md) gives C_* > 2.02817 by quartic interpolation and a three-moment obstruction for general nonnegative laws. [Rational checks](python/check_four.py) · [Claude’s review](notes/claude-four-moments.md).

[Eight excursion moments](notes/moment-proof.md) give a hand proof of C_* > 2.028. The [exact rational checker](python/check_moments.py) narrows the interval to (2.028858908661937, 2.028858908661938) using 27 moments. [Lean proof from the normalized moment recurrence and root equation](lean/Moment.lean) · [Mathematical review](notes/claude-riesz-review.md) · [Lean audit](notes/claude-codex-audit.md).

[Analytic Airy bound and formalization scope](notes/proof-options.md) · [Lean proofs](lean/Transfer.lean) · [Independent checks for dimensions 4–6](python/verify_low.py) · [Review](notes/codex-polya-4.md)

The draft recipient was standardized to Lotfi Hermi, including archived sources. Historical IDs in filenames and reviews refer to the originals before that metadata edit. The heat paper at f78df5c5aff06d01 changed only in the recipient line.
