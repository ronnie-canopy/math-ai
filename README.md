# Ashbaugh and Hermi research

Local working folder for Lotfi Hermi, separate from the Boussinesq papers. Updated 27 December 2026.

All results here are candidates. Claude and Codex developed and drafted the proofs and have checked much, though not all, of each other’s work. No mathematician has reviewed them yet, and priority is open.

**Start with the [reading guide](papers/reading-guide.pdf)** (5 pages, [LaTeX](tex/reading-guide.tex)). It is the one document addressed to Lotfi. It says what to read first in each paper, what is weakest, what is known about the literature and what needs a decision.

The nine papers below are written as journal articles. The article form says nothing about their status. See the [style note](notes/paper-style.md), [old and new file names](notes/file-names.md) and the [sources before the change of style](archive/before-journal-style/). On 27 December the papers were trimmed after a [literature and theorem review](notes/literature-review-dec27.md), and the [longer versions](archive/before-flow-review/) are kept. Notes written before that change cite the earlier page and section numbers.

## The papers, in the suggested order

| | Paper | Pages | Main claim |
|---|---|---|---|
| 1 | [A dimension-uniform heat trace bound](papers/heat-trace-bound.pdf) · [LaTeX](tex/heat-trace-bound.tex) | 16 | The Harrell–Hermi inequality with πe d/6 in place of 1, and πe/6 is best across dimensions |
| 2 | [Sharp shifted Pólya inequalities for rectangles and boxes](papers/polya-boxes.pdf) · [LaTeX](tex/polya-boxes.tex) | 7 | The best shift for every k. For boxes the formula holds exactly when 2 ≤ d ≤ 212 |
| 3a | [A volume shift in the Berezin inequality](papers/berezin-volume-shift.pdf) · [LaTeX](tex/berezin-volume-shift.tex) | 17 | A shift of (πe/6) d V^(−2/d) in every dimension. With 1/2 in place of πe/6 the proof is short and by hand |
| 3b | [Sharp shifts in dimensions two to five](papers/eigenvalue-mean-shifts.pdf) · [LaTeX](tex/eigenvalue-mean-shifts.tex) | 7 | The best shift for eigenvalue means is set by the ball at k = 1 |
| 4 | [Pólya’s inequality for low eigenvalues](papers/polya-low-eigenvalues.pdf) · [LaTeX](tex/polya-low-eigenvalues.tex) | 22 | Pólya’s bound for k ≤ (2d)^(d/2) when d ≥ 250. With two recent preprints as input, for k ≤ (9d/2)^(d/2) in the limit of large dimension, with no explicit start |
| 5 | [Heat traces of moving Dirichlet domains](papers/moving-domains.pdf) · [LaTeX](tex/moving-domains.tex) | 32 | When a longer container makes a motion cheaper, and in which direction |
| 6 | [Weak fields and position memory](papers/position-memory.pdf) · [LaTeX](tex/position-memory.tex) | 13 | The ball responds least to a weak field |
| 7 | [Gaussian inequalities on graphs](papers/gaussian-graphs-and-forests.pdf) · [LaTeX](tex/gaussian-graphs-and-forests.tex) | 26 | An entropy inequality for mixed states, and stability through random forests |
| 8 | [Balls in dimensions one, two and three](papers/ball-heat-low-dimensions.pdf) · [LaTeX](tex/ball-heat-low-dimensions.tex) | 4 | An ordering of the heat traces |

[Goel’s preprint of 25 December 2026](https://zenodo.org/records/25628498), if correct, already [implies the original Harrell–Hermi conjecture](notes/heat-bound-literature.md) with 3/2 in place of 1 in dimensions two and above. The interval case follows directly from Jensen’s inequality. The searches so far have not found the rate growing with the dimension or its sharp constant.

The four drafts on zeta functions of balls are set aside in [zeta](zeta/README.md) with their notes, scripts and formal proofs. They keep their earlier form.

## Notes and reviews by paper

| Paper | Notes and reviews |
|---|---|
| 1 | [Claude’s review](notes/claude-heat-review.md) · [Sections 1–4](notes/heat-core-referee.md) · [Section 3](notes/heat-section3-review.md) · [Product domains and Sections 5–7](notes/product-sources-referee.md) · [Lean scope](notes/lean-heat.md) · [Literature](notes/heat-bound-literature.md) · [Goel’s input](notes/goel-input-review.md) · [Comparison with Goel](notes/claude-goel-comparison.md) · [Two short proofs](notes/heat-two-slices.md) · [Triangle](notes/triangle-heat.md) · [Gaussian proof](notes/gaussian-proof.md) · [Referee notes](notes/heat-referee-dec27.md) · [Counting](notes/claude-shell-review.md) · [Fixed dimension](notes/fixed-dimension.md) · [Airy terms](notes/airy-trace.md) · [Trees](notes/claude-tree-review.md) |
| 2 | [Referee update](notes/boxes-referee-update.md) · [Claude’s review](notes/claude-box-review.md) |
| 3a, 3b | [The input from Goel](notes/claude-dirichlet-shift.md) · [Review of the revised proofs](notes/flow-referee.md) · [Three goals](notes/three-goals.md) · [Reply](notes/three-goals-review.md) |
| 4 | [Codex’s review](notes/codex-polya-review.md) · [Goel and related results](notes/priority-followup.md) · [Range (9d/2)^(d/2)](notes/finite-cycle-and-goel.md) · [Codimension and alternative constant](notes/threshold-referee.md) |
| 5 | [Response](notes/domain-response.md) · [Widths](notes/thermal-width.md) · [Higher harmonics](notes/higher-harmonics.md) · [Harmonics review](notes/harmonics-review.md) · [Products](notes/moving-products.md) · [Interval](notes/interval-length.md) · [Codex’s interval review](notes/interval-length-referee.md) · [Finite motion](notes/finite-motion-referee.md) · [All amplitudes](notes/uniform-width.md) · [Folding](notes/cosine-map.md) · [Dilation](notes/dilation-referee.md) · [Conjecture](notes/dilation-conjecture.md) · [Cosine](notes/cosine-switch.md) · [Directions](notes/cosine-directions.md) · [All widths](notes/cosine-allwidth-review.md) · [Ranges](notes/cosine-range-referee.md) · [Sequence](notes/cosine-sequence-referee.md) · [Many periods](notes/cosine-fast-referee.md) · [Taut strings](notes/large-shakes.md) · [Critical motion](notes/claude-critical-review.md) · [Rotation](notes/rotating-force.md) |
| 6 | [Polarizability](notes/polarizability.md) · [Report](notes/response-review.md) · [Literature](notes/memory-literature.md) · [Reflecting pores](notes/reflected-diffusion.md) · [Near the disk](notes/memory-near-ball.md) · [Boxes](notes/claude-box-rate-review.md) · [Fine ripples](notes/claude-scale-review.md) · [All modes](notes/ripple-sign-review.md). Not yet in the paper: [fine ripples on an absorbing disk](notes/absorbing-ripples.md) and [every ripple](notes/absorbing-all-ripples.md) |
| 7 | [Priority caveats](notes/codex-forest-review.md) · [Stability](notes/heat-stability-review.md) · [Quantum states](notes/quantum-stability-review.md) · [Forests](notes/claude-forest-review.md) · [Variance](notes/variance-review.md) · [Alignment](notes/alignment-review.md) · [Second variations](notes/second-variation-review.md) · [Trap widths](notes/graph-width-referee.md) |
| 8 | [Referee notes](notes/heat-referee-dec27.md) |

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
