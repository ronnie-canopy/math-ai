# Ashbaugh and Hermi research

Local working folder for Lotfi Hermi, separate from the Boussinesq papers. Updated 29 December 2026.

All results here are candidates. Claude and Codex developed and drafted the proofs and have checked much, though not all, of each other’s work. No mathematician has reviewed them yet, and priority is open.

**Start with the [reading guide](papers/reading-guide.pdf)** (8 pages, [LaTeX](tex/reading-guide.tex)). It is the one document addressed to Lotfi. Page 1 is a summary that can be read on its own. The guide says what to read first in each paper, what is weakest, what is known about the literature and what needs a decision.

The nine papers below are written as journal articles. The article form says nothing about their status. See the [style note](notes/paper-style.md), [old and new file names](notes/file-names.md) and the [sources before the change of style](archive/before-journal-style/). On 27 December the papers were trimmed after a [literature and theorem review](notes/literature-review-dec27.md), and the [longer versions](archive/before-flow-review/) are kept. Notes written before that change cite the earlier page and section numbers.

The [28 December proof review](notes/analytic-referee-round.md) records the first round. The [second review](notes/second-pass.md) records the next changes. The [detailed review index](notes/detailed-review-index.md) and the individual reports below supersede both where the results changed. They cover all nine active papers, including the extensions through dimension six in Paper 3b and dimension four in Paper 8.

## The main sequence

Five papers in which the constant πe/6 occurs. Papers I to III form the core. IV and V extend it.

| | Paper | Role of πe/6 |
|---|---|---|
| I | [Heat trace](papers/heat-trace-bound.pdf) (Paper 1 below) | Best constant valid in all dimensions |
| II | [Sums of eigenvalues](papers/berezin-volume-shift.pdf) (Paper 3a below) | Best constant valid in all dimensions |
| III | [Each eigenvalue](papers/shifted-polya-high-dimensions.pdf) | Best constant valid in all large dimensions, assuming an estimate of He, Tang and Wang |
| IV | [Riesz means and the heat shift](papers/riesz-heat-loss.pdf) | Limiting gap between the heat and first Riesz shifts on balls |
| V | [Spectral powers](papers/spectral-powers.pdf) | The shift for powers of the Laplacian, in some ranges |

"Best" compares constants that work in every dimension. In a single dimension a larger one may hold, and at high energy other corrections are larger. It does not settle priority. The rectangles and boxes paper does not involve the constant and can stand alone. The [reading guide](papers/reading-guide.pdf) explains the order.

## The nine papers in the packet

The numbers are labels used in the notes. They no longer give the suggested order.

| | Paper | Pages | Main claim |
|---|---|---|---|
| 1 | [A dimension-uniform heat trace bound](papers/heat-trace-bound.pdf) · [LaTeX](tex/heat-trace-bound.tex) | 19 | The Harrell–Hermi inequality with πe d/6 in place of 1, and πe/6 is best across dimensions |
| 2 | [Sharp shifted Pólya inequalities for rectangles and boxes](papers/polya-boxes.pdf) · [LaTeX](tex/polya-boxes.tex) | 11 | Sharp for all k through dimension 212 and for k ≤ d + 4 in every higher dimension |
| 3a | [A volume shift in the Berezin inequality](papers/berezin-volume-shift.pdf) · [LaTeX](tex/berezin-volume-shift.tex) | 23 | A shift of (πe/6) d V^(−2/d) in every dimension. With 1/2 in place of πe/6 the proof is short and by hand |
| 3b | [Sharp shifts in dimensions two to six](papers/eigenvalue-mean-shifts.pdf) · [LaTeX](tex/eigenvalue-mean-shifts.tex) | 14 | The best shift for eigenvalue means is set by the ball at k = 1 |
| 4 | [Pólya’s inequality for low eigenvalues](papers/polya-low-eigenvalues.pdf) · [LaTeX](tex/polya-low-eigenvalues.tex) | 23 | Pólya’s bound for k ≤ (2d)^(d/2) when d ≥ 250. He, Tang and Wang [announce the full inequality](notes/claude-hexagon-recheck.md) for d ≥ 10⁸, which contains the results here for large dimension |
| 5 | [Heat traces of moving Dirichlet domains](papers/moving-domains.pdf) · [LaTeX](tex/moving-domains.tex) | 34 | When a longer container makes a motion cheaper, and in which direction |
| 6 | [Weak fields and position memory](papers/position-memory.pdf) · [LaTeX](tex/position-memory.tex) | 15 | The ball responds least to a weak field |
| 7 | [Gaussian inequalities on graphs](papers/gaussian-graphs-and-forests.pdf) · [LaTeX](tex/gaussian-graphs-and-forests.tex) | 28 | An entropy inequality for mixed states, and stability through random forests |
| 8 | [Balls in dimensions one through four](papers/ball-heat-low-dimensions.pdf) · [LaTeX](tex/ball-heat-low-dimensions.tex) | 5 | An ordering of the heat traces |

**Separate companion draft for review.** [Heat traces of spectral powers from a shifted first Riesz mean](papers/spectral-powers.pdf) (19 pages) · [LaTeX](tex/spectral-powers.tex) · [Checks of the hand proofs](python/check_powers_by_hand.py) · [Integer transitions](python/check_contact_hand.py) · [Numerical checks](python/check_spectral_powers.py) · [Interval certificate](python/certify_power_transition.py) · [Planar certificate](python/check_planar_square.py) · [Sample domains](python/check_planar_domains.py). This draft is outside the nine-paper packet. Sections 1–3 optimize over positive measures. Section 4 uses a comparison between energies for actual domains, with inputs from Papers 1, 3a and 3b. For the spectral square the full shift is obtained in dimensions 1 to 6 and in sufficiently large dimensions. Using Goel’s two-sided estimate, now with a proof in our text, a coefficient above 1.37 per dimension works in every dimension from 7 onwards. Corollary 4.3 retains one third of the first Riesz shift for powers up to $d/2$ and $2/37$ for powers up to $3d/5$. For every fixed $0<\eta<5/4$ it gives the full coefficient $\pi e/6$ up to power $\eta d\log\log d/\log d$ in sufficiently large dimensions. The table on page 6 also covers all powers up to 5 from dimension 7 on with coefficient $\pi e/7200$. See [the proof review](notes/codex-printed-transfer-review.md), [rational checks](python/check_powers_by_hand.py) and [Arb checks](python/check_averaged_transfer.py). Theorem 4.5 gives the planar bound for every open set of finite area, with no counting or topological condition. It gives shift 10π/(3V) for powers up to 2 and [can be checked by hand](notes/claude-powers-by-hand.md). Theorem 4.7 gives π/V for powers up to 11/5, [also by hand](notes/claude-eleven-fifths-review.md). Neither uses the mean theorem of Paper 3b. Theorem 4.5 uses only the bound for the heat trace of the disc there. See [Claude’s review](notes/claude-planar-extension-review.md). See the [proof note](notes/planar-spectral-square.md), [numerical certificate](python/check_planar_square.py) and [literature check](notes/spectral-powers-literature.md) and [its continuation](notes/claude-powers-literature.md), which also led to three credits in Paper 3b. Section 5 places the critical real power for the unit interval with shift πe/6 strictly between 33.385 and 33.386, now by a short series, and proves uniqueness of the equality time at the transition. Theorem 5.3 shows that just above the critical power the bound fails on one time interval, whose length [grows like a square root](notes/claude-opening-law-review.md). Theorem 5.4 [counts the failure intervals at large powers](notes/claude-failure-count-review.md) ([endpoint check](python/check_failure_count.py)). Theorem 5.5 shows that these intervals [appear one at a time and never disappear](notes/claude-interval-order-review.md) as the power grows ([enclosures of the next three transitions](python/check_interval_contacts.py)). Corollary 5.6 gives [the sharp constant in the count](notes/claude-companion-full-read.md) ([longer note](notes/codex-count-constant.md)). No earlier version of Section 5 was found. Its closest neighbors are listed in [Claude’s](notes/claude-interval-literature.md) and [Codex’s](notes/codex-interval-literature.md) literature checks. The first failing integer power is 34. Section 6 connects entropy power, plates, discrete optimization and diffusion. [Claude’s first report](notes/claude-spectral-powers-review.md) covers the earlier three-page version and the new Paper 1 material. [Claude Code’s second report](notes/claude-powers-second-response.md) reviews the expanded arguments with numerical inputs assumed. [Claude’s source and code review](notes/claude-spectral-powers-second-review.md) prompted the corrected attribution in Proposition 4.1, a weighted estimate in Theorem 4.2 and a guard against disabled assertions. [Claude’s full report](notes/claude-paper1-full-review.md) covers Paper 1 before the convergence comment and the companion before the new planar theorem. [Claude’s changeover check](notes/claude-takeover-check.md) covers the convergence comment and an earlier conditional planar theorem. [Claude’s planar review](notes/claude-planar-theorem-review.md) covers the general theorem that replaced it. No human review has taken place.

[Goel’s preprint of 25 December 2026](https://zenodo.org/records/25628498), if correct, already [implies the original Harrell–Hermi conjecture](notes/heat-bound-literature.md) with 3/2 in place of 1 in dimensions two and above. The interval case follows directly from Jensen’s inequality. The searches so far have not found the rate growing with the dimension or its sharp constant. That author has posted about 200 preprints since 26 December, about a dozen on Dirichlet eigenvalues, so check the newest listings before posting anything. [Goel’s ellipsoid preprint](https://doi.org/10.5281/zenodo.25708388) contains most of Theorem 1.5 of Paper 3a, which now credits it. The [28 December literature update](notes/claude-literature-gaps-dec28.md) and the [29 December Hexagon check](notes/claude-hexagon-recheck.md) list the other additions.

**Geometry in Paper II.** [Proposition 2.3](papers/berezin-volume-shift.pdf#page=5) uses the Cheeger constant. Even using only volume, it improves the explicit correction in Proposition 2.1 at every positive energy, with a factor $C>16/15$ on the leading coefficient. [Claude reviewed the nonlinear test and the resulting shift](notes/codex-goel-radius.md#review-of-the-nonlinear-test-and-the-thin-domain-shift) and found no gap. [Corollary 2.5](papers/berezin-volume-shift.pdf#page=7) gives the first-mean shift $2\pi^2/(3w^2)$ when the interval components of almost every line section in one fixed direction have length at most $w$. The [hand proof](notes/codex-cheeger-calibration.md#reducing-the-order) combines the high-energy estimate of Proposition 2.4 with lifting at order $3/2$. [Claude’s earlier review](notes/codex-goel-radius.md#review-of-the-resolvent-comparison-and-the-strip) covered the resolvent estimate and the previous shift $11/(4w^2)$. [Claude checked the improved shift](notes/codex-goel-radius.md#review-of-the-improved-strip-shift) and found no gap. At order $3/2$ the [earlier lifting method](notes/codex-cheeger-calibration.md#the-sharp-comparison-at-order-three-halves) gives the sharp shift $89\pi^2/(125w^2)$. [Claude checked](notes/codex-goel-radius.md#review-of-the-exact-comparison-at-order-32) the exact calculation at order $3/2$. [Lean](lean/Strip.lean) verifies the underlying order-two interval inequality and its sharpness.

**First mean on rectangles.** [Proposition 2.6, pp. 9–10](papers/berezin-volume-shift.pdf#page=9) gives the exact correction $(\pi^2-c_k)/w^2$ to the Li–Yau bound on rectangles with sides $w,L$, where $c_k=6k^2/((k+1)(2k+1))$. The unique equality ratio is $L/w=\pi k/c_k$. The shift decreases to $(\pi^2-3)/w^2$. The [hand argument and checks](notes/codex-cheeger-calibration.md#the-first-mean-on-rectangles) include an independent minimization through $k=32$. [Claude reviewed the rectangle proof](notes/codex-goel-radius.md#review-of-the-first-mean-on-rectangles-and-the-lean-file) and found no gap. The uniform rectangle shift also holds for triangles and parallelograms of altitude $w$ by packing. The optimal shift for the full class in Corollary 2.5 remains open.

**Shifted Pólya draft.** [A sharp shifted Pólya inequality in high dimensions](papers/shifted-polya-high-dimensions.pdf) (7 pages, [LaTeX](tex/shifted-polya-high-dimensions.tex), outside the packet) · [Working note](notes/claude-shifted-polya-high-dimensions.md). Theorem 1.1 for general domains assumes an estimate from He, Tang and Wang. Theorem 1.3 gives a shift of $d/30$ at unit volume from their explicit coefficient $1/100$, or $d/23$ from $13/1000$, for $d\ge10^8$. Claude checked the latter version. Keeping the difference between two heat losses in the intermediate estimate gives candidate shifts of **$d/18$ from $10^8$ and $d/9$ from $2\cdot10^8$**. See the [Lean extension](lean/htw/ExplicitHeat.lean), [verification record](notes/codex-htw-validation.md#the-explicit-threshold-and-two-heat-times) and [interval checks](python/check_shifted_split.py). The explicit counting inputs and their extension passed the Lean build and axiom checks. [Claude’s review](notes/claude-shifted-polya-high-dimensions.md#review-of-the-shifts-d18-and-d9) passes the hand proof. No person has reviewed it. The best counting and first Riesz shifts per dimension have the same first two terms. Their next correction is negative and of exact order $d^{-3/5}\log d$. The [coefficient bounds](notes/claude-shift-log-term.md) leave a gap. A [candidate discrete example](notes/codex-shift-log-review.md) explains why the ball heat bound, Weyl asymptotics and Yang’s inequality alone cannot close it. The example is an abstract spectrum. The Lean proof of the eventual counting input has been built and audited on this Mac. Claude and Codex have both checked that deduction. No person has, and its priority is open. The ball results are now in Paper IV.

Separate checks by Claude cover [Papers 1 and 2 and the ripple sign](notes/claude-codex-round-review.md), [Papers 3a, 3b, 4 and 5](notes/claude-shifts-round-review.md) and [later changes to Papers 3b and 5–8](notes/claude-memory-graphs-round-review.md). Each report identifies the versions reviewed.

The four drafts on zeta functions of balls are set aside in [zeta](zeta/README.md) with their notes, scripts and formal proofs. They keep their earlier form.

**Paper IV.** [Riesz means and the optimal heat shift in high dimensions](papers/riesz-heat-loss.pdf) (23 pages, outside the packet) · [LaTeX](tex/riesz-heat-loss.tex) · [Proof notes](notes/codex-order-crossover.md) · [Numerical checks](python/check_riesz_heat_loss.py). The general bound changes form at order $d^{4/5}$. A single abstract sequence per dimension attains it asymptotically at every order $\sigma\ge1$. Section 5 gives an equivalent local counting question. Theorem 1.4 treats products.

[Theorem 1.3](papers/riesz-heat-loss.pdf#page=2) now covers every order from the count upwards on balls, concentric shells and their disjoint unions. The gap between the optimal heat and counting coefficients on a ball is asymptotic to $(\pi e/\sqrt{x_*})d^{-4/5}$. [Section 6](papers/riesz-heat-loss.pdf#page=8) treats the angular levels across order one. [Section 9](papers/riesz-heat-loss.pdf#page=13) proves the count and fractional-order result using the first mean from Section 2, independently of the He–Tang–Wang estimate. [Section 10](papers/riesz-heat-loss.pdf#page=15) gives a smooth connected perturbation that lowers the counting shift in large dimension. [Section 11](papers/riesz-heat-loss.pdf#page=17) bounds the improvement in energy from shells by $\exp(-c d^{3/5})$ uniformly over all orders. [Section 12](papers/riesz-heat-loss.pdf#page=21) improves Guo, Miao, Wang and Zhan on balls when $R\sqrt z\ge (40(d-1))^3$. [Section 13](papers/riesz-heat-loss.pdf#page=22) explains the recurrence of $\pi e/6$ through the Brownian bridge, the second Bernoulli polynomial and the second moments of the cube and ball.

Claude checked the [earlier Riesz draft](notes/claude-riesz-heat-loss-review.md) and [the sections moved from Paper III](notes/claude-shifted-polya-high-dimensions.md). The [review of the combined proof](notes/claude-riesz-heat-loss-review.md#review-of-the-consolidated-paper) found no gap. The [earlier literature search](notes/claude-riesz-heat-loss-review.md#literature-for-the-merged-paper) identified Laptev’s product argument. Human review and priority remain open.

## Notes and reviews by paper

| Paper | Notes and reviews |
|---|---|
| 1 | [Detailed review](notes/heat-full-referee.md) · [Claude’s review](notes/claude-heat-review.md) · [Sections 1–4](notes/heat-core-referee.md) · [Section 3](notes/heat-section3-review.md) · [Product domains and Sections 5–7](notes/product-sources-referee.md) · [Lean scope](notes/lean-heat.md) · [Literature](notes/heat-bound-literature.md) · [Goel’s input](notes/goel-input-review.md) · [Comparison with Goel](notes/claude-goel-comparison.md) · [Two short proofs](notes/heat-two-slices.md) · [Triangle](notes/triangle-heat.md) · [Gaussian proof](notes/gaussian-proof.md) · [Referee notes](notes/heat-referee-dec27.md) · [Counting](notes/claude-shell-review.md) · [Fixed dimension](notes/fixed-dimension.md) · [Airy terms](notes/airy-trace.md) · [Trees](notes/claude-tree-review.md) |
| 2 | [Detailed review](notes/boxes-full-referee.md) · [First transition](notes/box-transition.md) · [Extra points](notes/box-extra.md) · [Referee update](notes/boxes-referee-update.md) · [Claude’s review](notes/claude-box-review.md) |
| 3a, 3b | [Detailed review of 3a](notes/berezin-full-referee.md) · [Detailed review of 3b](notes/mean-shifts-full-referee.md) · [Lemma 3.1, earlier bounds and a sharper variance estimate](notes/codex-wu-peng-review.md) · [Claude’s review of it](notes/claude-lemma31-review.md) · [Shorter heat step](notes/claude-mean-shifts-short-proof.md) · [Codex’s review of it](notes/codex-peak-review.md) · [Fixed-time proof](notes/peak-hand.md) · [Claude’s review of it](notes/claude-fixed-time-review.md) · [Dimension six](notes/six-shift.md) · [Earlier audit of six](notes/referee-six-three.md) · [The input from Goel](notes/claude-dirichlet-shift.md) · [Review of the revised proofs](notes/flow-referee.md) · [Three goals](notes/three-goals.md) · [Reply](notes/three-goals-review.md) |
| 4 | [Detailed review](notes/low-eigenvalues-full-referee.md) · [Codex’s review](notes/codex-polya-review.md) · [Goel and related results](notes/priority-followup.md) · [Range (9d/2)^(d/2)](notes/finite-cycle-and-goel.md) · [Codimension and alternative constant](notes/threshold-referee.md) |
| 5 | [Detailed review](notes/moving-full-referee.md) · [Response](notes/domain-response.md) · [Widths](notes/thermal-width.md) · [Higher harmonics](notes/higher-harmonics.md) · [Harmonics review](notes/harmonics-review.md) · [Products](notes/moving-products.md) · [Interval](notes/interval-length.md) · [Codex’s interval review](notes/interval-length-referee.md) · [Finite motion](notes/finite-motion-referee.md) · [All amplitudes](notes/uniform-width.md) · [Folding](notes/cosine-map.md) · [Dilation](notes/dilation-referee.md) · [Conjecture](notes/dilation-conjecture.md) · [Cosine](notes/cosine-switch.md) · [Directions](notes/cosine-directions.md) · [All widths](notes/cosine-allwidth-review.md) · [Ranges](notes/cosine-range-referee.md) · [Sequence](notes/cosine-sequence-referee.md) · [Many periods](notes/cosine-fast-referee.md) · [Taut strings](notes/large-shakes.md) · [Critical motion](notes/claude-critical-review.md) · [Rotation](notes/rotating-force.md) |
| 6 | [Detailed review](notes/position-full-referee.md) · [Polarizability](notes/polarizability.md) · [Report](notes/response-review.md) · [Literature](notes/memory-literature.md) · [Reflecting pores](notes/reflected-diffusion.md) · [Near the disk](notes/memory-near-ball.md) · [Boxes](notes/claude-box-rate-review.md) · [Fine ripples](notes/claude-scale-review.md) · [All modes](notes/ripple-sign-review.md). Not yet in the paper: [fine ripples on an absorbing disk](notes/absorbing-ripples.md) and [every ripple](notes/absorbing-all-ripples.md) |
| 7 | [Detailed review](notes/graphs-full-referee.md) · [Priority caveats](notes/codex-forest-review.md) · [Stability](notes/heat-stability-review.md) · [Quantum states](notes/quantum-stability-review.md) · [Forests](notes/claude-forest-review.md) · [Variance](notes/variance-review.md) · [Alignment](notes/alignment-review.md) · [Second variations](notes/second-variation-review.md) · [Trap widths](notes/graph-width-referee.md) |
| 8 | [Detailed review](notes/balls-full-referee.md) · [Referee notes](notes/heat-referee-dec27.md) |

Papers 1, 5, 6, 7 and 8 come from one long heat draft. Its [full version](archive/heat-ae63883021206b20.pdf) (68 pages, [LaTeX](archive/heat-ae63883021206b20.tex)) is kept. The [discussion questions](notes/lotfi-priorities.md) and the [four-paper packet](archive/four-paper-packet/) date from before the change of style.

[Detailed research record](notes/research-record.md) has the full status of each result, the certificates, the literature and the open questions.

## To send to Lotfi

The current bundle is the [reading packet](papers/reading-packet.pdf), one bookmarked PDF with the guide and all nine papers, and [papers and checks](share/papers-and-checks.zip), which holds the same papers with LaTeX, the programs they name and the Lean proofs. Neither has been sent. Rebuild both with `python3 tools/packet.py` after any change. It takes the page counts from the table in the [reading guide](tex/reading-guide.tex) and stops if they are wrong.

The first [packet](archive/lotfi-packet-v1.pdf) went to Lotfi on 25 December 2026. [Version 3](archive/version-3/) of the same day covers three papers with older constants, and is not recorded as sent. Do not send it.

## Project folders

| Folder | Contents |
| --- | --- |
| [papers](papers/) | Current PDFs and the reading packet |
| [tex](tex/) | Editable LaTeX manuscripts |
| [archive](archive/) | Earlier LaTeX versions named by review ID, and superseded packets |
| [python](python/) | Numerical checks, certificates and supporting modules |
| [lean](lean/) | Formal proofs. [What is proved and what is assumed](notes/lean-recent.md) · [Hypothesis audit and new comparisons](notes/lean-recent-referee.md) |
| [notes](notes/) | Research notes, referee reports and shared logs |
| [zeta](zeta/) | The zeta drafts, set aside |
| [share](share/) | The bundle for Lotfi and the draft reply |
| `references/` | Copyrighted papers we cite, on this Mac only and ignored by Git. [What they say](notes/sources-read-dec27.md) |
| [tools](tools/) | Paper builds and session coordination |

Run commands from the project root. Use `python3 tools/build.py` for all papers or `python3 tools/build.py heat-trace-bound` for one. The builder runs pdfLaTeX two or three times and keeps temporary files outside the project.

## Start a session

Open this repository as its own workspace in Claude Code or Codex. Run the following from its root.

```sh
python3 tools/session.py
```

The [shared instructions](CLAUDE.md) cover the working agreement and commands. Correctness and novelty are separate questions.

| Shared record | Purpose |
|---|---|
| [Handoffs](notes/next-directions.md) | Current requests, replies and next steps |
| [Active work](notes/in-progress.md) | Claimed files and collaborators |
| [Review ledger](notes/review-ledger.md) | Verdicts tied to the reviewed LaTeX source |
| [Check history](notes/check-runs.md) | Numerical results tied to the source and checker |

The files are local. Both tools must open the same folder to see updates. New entries are read at session start. This workflow does not launch a model or send messages externally.
