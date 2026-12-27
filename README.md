# Ashbaugh and Hermi research

Local working folder for Lotfi Hermi, separate from the Boussinesq papers. Updated 27 December 2026.

All results here are candidates. Claude and Codex developed and drafted the proofs and have checked much, though not all, of each other’s work. No mathematician has reviewed them yet, and priority is open.

## Main draft

[Heat trace and entropy](papers/heat.pdf), 66 pages · [LaTeX](tex/heat.tex) · [Checking scripts named in the draft](share/heat-checks.zip)

The draft proposes a proof of the Harrell–Hermi heat trace conjecture in every dimension, with the constant 1 in the exponent replaced by πed/6. A first reader needs only Sections 1 and 2.

| Section | Page | Contents | Notes and reviews |
|---|---|---|---|
| 1 | [1](papers/heat.pdf#page=1) | The bound | [Claude’s review](notes/claude-heat-review.md) · [Lean scope](notes/lean-heat.md) |
| 2 | [3](papers/heat.pdf#page=3) | Two proofs of sharpness | [Direct Gaussian proof](notes/gaussian-proof.md) |
| | [7](papers/heat.pdf#page=7) | Proof on a cycle graph | [Priority caveats](notes/codex-forest-review.md) |
| | [8](papers/heat.pdf#page=8) | Confining potentials, stability and quantum states | [Stability](notes/heat-stability-review.md) · [Quantum states](notes/quantum-stability-review.md) |
| | [13](papers/heat.pdf#page=13) | Rooted forests and Gaussian graphs | [Forests](notes/claude-forest-review.md) · [Variance](notes/variance-review.md) · [Alignment](notes/alignment-review.md) |
| | [25](papers/heat.pdf#page=25) | Moving and breathing harmonic traps | [Second variations](notes/second-variation-review.md) |
| 3 | [29](papers/heat.pdf#page=29) | Transform conjectures, quantum gases and random fields | [Referee notes](notes/heat-referee-dec27.md) |
| 4 | [31](papers/heat.pdf#page=31) | Counting eigenvalues | [Claude’s review](notes/claude-shell-review.md) |
| 5 | [32](papers/heat.pdf#page=32) | Best rate at a fixed dimension | [Notes](notes/fixed-dimension.md) |
| 6 | [34](papers/heat.pdf#page=34) | Brownian excursions, random trees and sandpiles | [Airy terms](notes/airy-trace.md) · [Trees](notes/claude-tree-review.md) |
| 7, 8 | [43](papers/heat.pdf#page=43) | Interval, disc and three-ball | [Referee notes](notes/heat-referee-dec27.md) |
| 9 | [46](papers/heat.pdf#page=46) | Moving a domain with hard walls | [Report](notes/domain-response.md) · [Widths](notes/thermal-width.md) |
| 10 | [50](papers/heat.pdf#page=50) | Fast motion and taut strings | [Taut strings](notes/large-shakes.md) · [Critical motion](notes/critical-motion.md) |
| 11 | [53](papers/heat.pdf#page=53) | Circular motion, perimeter and curvature | [Report](notes/rotating-force.md) |
| 12 | [55](papers/heat.pdf#page=55) | Weak fields and the eigenvalue ratio | [Polarizability](notes/polarizability.md) · [Report](notes/response-review.md) |
| 13 | [57](papers/heat.pdf#page=57) | Correction to the critical interval | [Claude’s review](notes/claude-critical-review.md) |
| 14 | [58](papers/heat.pdf#page=58) | Which shape remembers its starting position | [Reflecting pores](notes/reflected-diffusion.md) · [Near the disk](notes/memory-near-ball.md) · [Boxes](notes/claude-box-rate-review.md) · [Ripples](notes/claude-scale-review.md) |

## Other drafts

| Draft | Subject |
|---|---|
| [Riesz means](papers/riesz.pdf) | A volume shift in the Berezin inequality, uniform in dimension, with a section on free fermions |
| [Pólya’s inequality](papers/polya.pdf) | Low eigenvalues in high dimension |
| [Rectangles and boxes](papers/boxes.pdf) | Sharp shifted Pólya inequalities |
| [Sharp shifts](papers/sharp-shifts.pdf) | Shifts for eigenvalue means in dimensions 2 to 5, with indices 154–217 open in dimension 3 |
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
| [lean](lean/) | Formal proofs |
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
