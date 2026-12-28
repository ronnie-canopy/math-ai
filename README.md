# Ashbaugh and Hermi research

Local working folder for Lotfi Hermi, separate from the Boussinesq papers. Updated 27 December 2026.

All results here are candidates. Claude and Codex developed and drafted the proofs and have checked much, though not all, of each other’s work. No mathematician has reviewed them yet, and priority is open.

## Heat trace papers

On 27 December 2026 the long heat draft was condensed and split into four papers. The [full version](archive/heat-ae63883021206b20.pdf) (68 pages, [LaTeX](archive/heat-ae63883021206b20.tex)) is kept. Page and section numbers for the heat draft in notes written before the split refer to it or to an earlier version.

[Claude’s review of all four papers](notes/claude-split-review.md) found no mathematical error. It is a model’s review, and several limit arguments were not re-verified.

A first reader needs only Sections 1 and 2 of the first paper. See the [discussion questions](notes/lotfi-priorities.md) and [four-paper packet](share/heat-four-paper-review.zip). The [scripts named in the four papers](share/heat-checks.zip) are bundled together.

### 1. The heat trace bound

[A dimension-uniform heat trace bound](papers/heat.pdf), 20 pages · [LaTeX](tex/heat.tex)

The paper proposes a proof of the Harrell–Hermi heat trace inequality in every dimension with πed/6 in place of the constant 1 in the exponent, and a proof that πe/6 is the best constant across dimensions. [Goel’s preprint of 25 December 2026](https://zenodo.org/records/25628498), if correct, already [implies the original conjecture](notes/heat-bound-literature.md) with 3/2 in place of 1. Section 1 gives [two short proofs](papers/heat.pdf#page=3) with rates about 1.0056d for the midpoint and 1.2651d for the [triangle](notes/triangle-heat.md). Both use sharp Young and the semigroup law. A [comparison with Goel’s preprint](notes/claude-goel-comparison.md) covers versions 1 and 3. The searches so far have not found the rate growing with the dimension or its sharp constant.

| Page | Contents | Notes and reviews |
|---|---|---|
| [1](papers/heat.pdf#page=1) | The bound, and what was known | [Claude’s review](notes/claude-heat-review.md) · [Lean scope](notes/lean-heat.md) · [Goel’s bound](notes/heat-bound-literature.md) · [Reflection proof and source check](notes/goel-input-review.md) · [Two short proofs and improved shifts through dimension 14](notes/heat-two-slices.md) · [Comparison with Goel](notes/claude-goel-comparison.md) |
| [4](papers/heat.pdf#page=4) | Sharpness, with a second proof on a cycle graph | [Direct Gaussian proof](notes/gaussian-proof.md) · [Priority caveats](notes/codex-forest-review.md) |
| [6](papers/heat.pdf#page=6) | Transform conjectures, quantum gases and random fields | [Referee notes](notes/heat-referee-dec27.md) |
| [8](papers/heat.pdf#page=8) | Counting eigenvalues and the best rate at a fixed dimension | [Counting](notes/claude-shell-review.md) · [Fixed dimension](notes/fixed-dimension.md) |
| [10](papers/heat.pdf#page=10) | Brownian excursions, random trees and sandpiles | [Airy terms](notes/airy-trace.md) · [Trees](notes/claude-tree-review.md) |
| [18](papers/heat.pdf#page=18) | Appendix. A second route to sharpness and the counting limit | [Referee notes](notes/heat-referee-dec27.md) |

### 2. Gaussian inequalities on graphs

[Confining potentials, stability and rooted forests](papers/gaussian-forests.pdf), 26 pages · [LaTeX](tex/gaussian-forests.tex)

| Page | Contents | Notes and reviews |
|---|---|---|
| [1](papers/gaussian-forests.pdf#page=1) | Position entropy and the cycle proof | [Priority caveats](notes/codex-forest-review.md) |
| [4](papers/gaussian-forests.pdf#page=4) | Confining potentials, stability and quantum states | [Stability](notes/heat-stability-review.md) · [Quantum states](notes/quantum-stability-review.md) |
| [10](papers/gaussian-forests.pdf#page=10) | Rooted forests and Gaussian graphs | [Forests](notes/claude-forest-review.md) · [Variance](notes/variance-review.md) · [Alignment](notes/alignment-review.md) |
| [21](papers/gaussian-forests.pdf#page=21) | Small changes, moving traps and changing widths | [Second variations](notes/second-variation-review.md) |

### 3. Moving domains and position memory

[Moving domains and position memory](papers/moving-domains.pdf), 28 pages · [LaTeX](tex/moving-domains.tex)

| Page | Contents | Notes and reviews |
|---|---|---|
| [1](papers/moving-domains.pdf#page=1) | Moving a domain with hard walls | [Report](notes/domain-response.md) · [Widths](notes/thermal-width.md) |
| [3](papers/moving-domains.pdf#page=3) | Boxes, and why a longer interval costs less (computer assisted) | [Products](notes/moving-products.md) · [Interval](notes/interval-length.md) · [Codex’s review](notes/interval-length-referee.md) |
| [5](papers/moving-domains.pdf#page=5) | Motions of finite size on an interval, and a conjecture on Gaussian measure | [Finite motion](notes/finite-motion-referee.md) · [All amplitudes](notes/uniform-width.md) · [Conjecture](notes/dilation-conjecture.md) |
| [12](papers/moving-domains.pdf#page=12) | Fast motion and taut strings | [Taut strings](notes/large-shakes.md) · [Critical motion](notes/critical-motion.md) |
| [15](papers/moving-domains.pdf#page=15) | Circular motion, perimeter and curvature | [Report](notes/rotating-force.md) |
| [17](papers/moving-domains.pdf#page=17) | Weak fields and the eigenvalue ratio | [Polarizability](notes/polarizability.md) · [Report](notes/response-review.md) · [Literature](notes/memory-literature.md) |
| [19](papers/moving-domains.pdf#page=19) | Correction to the critical interval | [Claude’s review](notes/claude-critical-review.md) |
| [20](papers/moving-domains.pdf#page=20) | Which shape remembers its starting position | [Reflecting pores](notes/reflected-diffusion.md) · [Near the disk](notes/memory-near-ball.md) · [Boxes](notes/claude-box-rate-review.md) · [Literature](notes/memory-literature.md) |
| [24](papers/moving-domains.pdf#page=24) | Ripples on the reflecting disk | [Fine ripples](notes/claude-scale-review.md) · [All modes](notes/ripple-sign-review.md) · [Claude’s review](notes/claude-ripple-sign-review.md) |
| [27](papers/moving-domains.pdf#page=27) | Smooth disk variations and the obstruction to finite spectral changes | [Discussion](notes/lotfi-priorities.md) |

Not yet in the paper: [fine ripples on an absorbing disk](notes/absorbing-ripples.md) and [every ripple on an absorbing disk](notes/absorbing-all-ripples.md), both awaiting review.

### 4. Low dimensions

[The interval, the disc and the three-ball](papers/low-dimensions.pdf), 3 pages · [LaTeX](tex/low-dimensions.tex) · [Referee notes](notes/heat-referee-dec27.md)

## Other drafts

| Draft | Subject |
|---|---|
| [Riesz means](papers/riesz.pdf) | A volume shift in the Berezin inequality, uniform in dimension, with a section on free fermions. [The input from Goel is now proved in the draft](notes/claude-dirichlet-shift.md) |
| [Pólya’s inequality](papers/polya.pdf) | Low eigenvalues in high dimension |
| [Rectangles and boxes](papers/boxes.pdf) | Sharp shifted Pólya inequalities |
| [Sharp shifts](papers/sharp-shifts.pdf) | The sharp shift for eigenvalue means at every index in dimensions 2 to 5, now 7 pages. Large indices follow from [the bound in the Riesz draft](notes/claude-dirichlet-shift.md) and small ones from computer-checked heat trace comparisons |
| [Zeta function near the Weyl pole](papers/zeta-columns.pdf) | The ball zeta function |
| [Integer zeta values](papers/zeta-extrema.pdf) | Quadratic trace bounds |
| [Legendre modes](papers/zeta-legendre.pdf) | Irrationality at three and the obstacle at five |
| [Sign changes](papers/zeta-oscillations.pdf) | Inverse ball trace formulas |

[Detailed research record](notes/research-record.md) has the full status of each result, the certificates, the literature and the open questions.

## Sent to Lotfi

The first [reading packet](archive/lotfi-packet-v1.pdf) went to Lotfi on 25 December 2026. [Version 3](papers/lotfi-packet.pdf), its [guide](papers/lotfi-review.pdf) and its [sources](share/lotfi-sources.zip) are kept as they were and are not recorded as sent. They are older than the drafts above. Update the reading guide and page counts in [packet.py](tools/packet.py) before building another packet.

## Project folders

| Folder | Contents |
| --- | --- |
| [papers](papers/) | Current PDFs and the version 3 packet |
| [tex](tex/) | Editable LaTeX manuscripts |
| [archive](archive/) | Earlier LaTeX versions named by review ID |
| [python](python/) | Numerical checks, certificates and supporting modules |
| [lean](lean/) | Formal proofs. [What is proved and what is assumed](notes/lean-recent.md) · [Hypothesis audit and new comparisons](notes/lean-recent-referee.md) |
| [notes](notes/) | Research notes, referee reports and shared logs |
| [share](share/) | Script bundle, version 3 sources and the draft reply to Lotfi |
| [tools](tools/) | Paper builds and session coordination |

Run commands from the project root. Use `python3 tools/build.py` for all papers or `python3 tools/build.py heat` for one. The builder runs pdfLaTeX two or three times and keeps temporary files outside the project.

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
