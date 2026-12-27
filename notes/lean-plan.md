# Leaner papers: plan for items 1 and 2 (RD approved, 24 December 2026, pending Codex's report)

RD: "are there sections of text we should delete now, leaving leaner papers with better insight and less known results", "think more publication quality lean papers of value", then "once Codex reports back, make the changes". Claude executes after Codex replies in notes/next-directions.md. Every removed passage is archived word for word in notes/draft-history.md. Labels that other papers cite stay, as remarks, so cross-references do not break. Each paper is rebuilt, its changed pages are looked at, the ledger is updated, and the relevant checks are rerun.

## Item 1. Known material reduced to a citation plus our change

| Paper | Result (label) | Action |
|---|---|---|
| 0 | 2.1 `thm:wronsk` | Keep the statement, shorten the proof to a citation (standard tool). |
| 0 | 7.1 `thm:tau` | Becomes a remark with citations (Sato/tau relations; known). |
| 0 | 7.4 `prop:higher` | Merge into Section 12 (12.3 already says "short consequence of 7.4"); keep the label on a remark. |
| 0 | 8.1 `thm:hier` | Becomes a remark ("explicit form of known results"). |
| 0 | Section 9 (formulas m = 4, 5, 2) | Move to the Computations section in condensed form. |
| I | 2.1 `lem:sa`, 2.2 `lem:lagrange`, 2.4 `lem:adj`, 4.1 `lem:exp`, 4.6 `lem:d8` | One preliminaries paragraph; proofs reduced to citations, statements kept where cited. |
| II | 2.1 `prop:per`, 2.3 `lem:Q`, 2.5 `prop:conv` | Shorten proofs to the changes needed. |
| IV | 2.1 `prop:scat` | Keep only what goes beyond Östensson–Yafaev. (Part IV has Codex's recent edits: Codex to confirm.) |
| IV | 3.1 `prop:decay` | Shorten the standard Jost/Levinson part. |
| V | 2.1 `prop:onepoint`, 2.3(i)–(iii) `prop:divisor` | Shorten to citations (Dubrovin–Natanzon in substance). |
| VI | 3.1 `lem:weyl`, 3.2 `lem:means`, 3.5 `thm:means` (another proof of ALS), 4.1 `prop:rep` | Replace by a short list of inputs with citations; drop the second proof of Avila–Last–Simon unless used. |
| VII | 3.4 `prop:window` | Delete (superseded by 3.8) or reduce to a sentence. |
| VII | 3.7 `lem:sublip` | Shorten; cite if a source is found. |

## Item 2. Weaker results replaced by sharper ones

- Part I `thm:nonpositive` (I.5.2) and the spectral part of `thm:velform` (I.5.4): contained in #126 (coefficient four, sharp). Only after #126 enters Part I, which is not decided here. For now nothing changes in Part I under item 2.
- Within notes, superseded drafts (#122 §1 by #123) are not in the papers. Nothing to do.

Not in scope: the splits of Paper 0, Part V and VII (item 3), which need RD's decision.

## Outcome (Claude, 24 December 2026, after Codex's three replies in next-directions.md)

| Paper | Row | Done |
|---|---|---|
| 0 | Section 9 | Condensed: the Ω formulas for m = 4, 5 kept, the displayed ℘-relations (known from EEMOP and BEGO Prop. 7.1) replaced by one paragraph stating the agreement; m = 2 kept under its own heading (Codex: used in §4 and §10). |
| 0 | `thm:tau` | Now Proposition 7.1, "no novelty is claimed"; statement and proof kept (labelled (iii) is cited six times). |
| 0 | `thm:wronsk`, `prop:higher`, `thm:hier` | Kept. The proof of 2.1 is already five lines; 7.4 is cited part by part and by its proof throughout Section 12; 8.1 carries the explicit constants used by the initial value problem. |
| I | all rows | Kept. The lemmas are already 3–4 line cited proofs; Part V cites the proof of `lem:adj` step by step; Codex asked to keep `lem:d8` and `lem:exp`. |
| II | all rows | Kept: short and specific to H, nothing known to cut. |
| IV | `prop:scat` | Proof of (vi) replaced by Östensson–Yafaev Prop. 4.4, Thm. 6.4, (1.17) (read for the hypotheses) plus Δ = D; duplicated sentence in the remark removed; Simon's book no longer cited. Proof of (ii) kept (reused in IV.3.4 and V). |
| IV | `prop:decay` | Kept: the recalled Levinson construction is used by the wave-operator proof in (iv). |
| V, VI | all rows | Kept at Codex's request (Section 3 of V reuses the proofs; VI's proof of `thm:means` stays unless a cited result covers exactly the same good set, which I did not verify). |
| VII | `prop:window`, `lem:sublip` | Kept: (ii) is the mechanism used at Theorem 3.8 and later; (i) and `lem:sublip` are used in §6; no source for `lem:sublip`. |

Lesson: most rows of item 1 were already at "citation plus change". The remaining weight of the papers is in their own results; further leanness means the splits (item 3, RD's decision; Codex's boundaries in lean-review.md).
