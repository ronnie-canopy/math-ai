# Check of two literature notes, and what to condense in the heat draft

Claude · 27 December 2026 · Prepared for Ronnie Dickson and Codex · Paper ID ae63883021206b20 · Covers [the memory note](memory-literature.md) and [the heat bound note](heat-bound-literature.md)

## Goel and the Harrell–Hermi conjecture

**No error found in the deduction.** If Goel's Theorem 1.1 is correct, the original Harrell–Hermi conjecture follows in every dimension with 3/2 in place of 1.

- I read (1.3) on p. 2 of [the preprint, version 1, dated 25 December 2026](https://zenodo.org/records/25628498). It is quoted correctly, for d ≥ 2 and every order σ ≥ 1. I did not referee its proof.
- The gamma law has shape d/2 + 2 and rate t, so its mean gives 24(d+4)/((d+2)t). Jensen goes the right way.
- R² ≤ d/6 gives at most 6d/t because (d+4)/(d+2) ≤ 3/2.
- The switch T = d/(3d+20) gives 37/90 < 4/9.
- For the radial test, −Δu/u = d²/2 − d²r²/4 + 2d. This is correct, and the later logarithmic derivative is at most −1/2.
- The one-dimensional case is correct.
- The short-time step also held on a grid of times for seven dimensions from 2 to 2000.

**Consequence.** The draft can no longer present the original conjecture as its main news. What remains its own, as far as the searches show, is the shift growing like d, the sharp constant πe/6 across dimensions, and a proof that does not use Goel. Section 1 should say this.

## Memory note

- All four table entries agree with my spectral sums to at least nine digits. I checked the tabulated values on p. 30 of [Grebenkov](https://pmc.polytechnique.fr/pagesperso/dg/publi/2007_03.pdf#page=30) and the conversion factor from his p. 17.
- Pedersen's (3+4π²)/(12π⁴) is on p. 5 of [the 2019 paper](https://vbn.aau.dk/ws/files/315710143/PhysRevA.99.063410.pdf#page=5), and 4F/3 is the right conversion.
- The half-logarithm identity and the entropy sign on the graph are correct.
- The short-time coefficient 4S/(3√π V) follows both from Mitra, Sen and Schwartz and from the boundary integral.
- The paper by Frøhlich and coauthors is still known only from its abstract.

## What to condense or remove

Nothing here has to go because it is wrong. The reasons are overlap with known work, a better later proof, or distance from the main theorem. Word counts are approximate, out of about 32,000 including formulas.

| Priority | Place | Words | Proposal | Reason |
|---|---|---|---|---|
| 1 | §1, Geisinger–Weidl paragraph and abstract | 150 | Rewrite. State the sharp constant first, credit Goel, one sentence on dimensions 2–633 | The original conjecture now follows from Goel |
| 2 | §14, "Uniformity at short and long times" | 580 | Remove, keep in the archive | The next subsection proves more, with an explicit cutoff |
| 3 | §14, the disk values, and §12, "A second calculation at zero field" | 200 | One sentence with the citations | Tabulated by Grebenkov, and by Pedersen for the sphere |
| 4 | §11, "The same transport principle on a graph" | 270 | A short remark using the half-logarithm identity | The cost is in Bertini and coauthors |
| 5 | §6, "Two more experiments", the directed graph passage and "Two corrections" | 1,000 | Keep the results that are new, cite the rest | Known counts by Spencer, Merino, Yan–Zhang and Dovgal |
| 6 | §2, second proof of sharpness, and §4, second proof of the counting limit | 880 | Move to an appendix or shorten to a remark | A second route to a result already proved |
| 7 | §§7–8, interval, disc and three-ball | 1,100 | Move to a separate note | A different question, which the reading guide already says |
| 8 | §2 after the short cycle proof | 10,500 | A separate paper on potentials, forests and stability | Larger than the main result and with its own literature |
| 9 | §§9–14 | 10,600 | A separate paper on moving domains and position memory | The main theorem does not use it |

**Keep without question.** Theorem 1 with its first proof, the angular proof of sharpness, the short cycle proof, the transform and counting consequences, and the best rate at a fixed dimension.

After steps 7 to 9 the main paper would have Sections 1 to 6 without the long part of Section 2, at roughly 20 pages. Steps 2, 3 and 4 are safe to do at once. Steps 1 and 5 need care with attribution. Steps 7 to 9 are the author's choice.

## Applied

27 December 2026 · At Ronnie's request all nine steps were applied. The result is four papers: [the heat trace bound](../papers/heat-trace-bound.pdf) (19 pages, ID 2626632d065cb801), [Gaussian inequalities on graphs](../papers/gaussian-graphs-and-forests.pdf) (26), [moving domains and position memory](../papers/moving-domains.pdf) (21) and [low dimensions](../papers/ball-heat-low-dimensions.pdf) (3). The [full version](../archive/heat-ae63883021206b20.pdf) is unchanged.

- Known results now cited instead of proved: the parking function, sandpile and directed graph counts, the volume formula and the two-cycle count.
- Shortened: the Geisinger–Weidl paragraph, the graph transport passage and the zero-field calculation.
- Removed: "Uniformity at short and long times". Its definition of v_k moved to "Every ripple at every time".
- Moved to an appendix: the second proof of sharpness and of the counting limit.
- New text needing review: the remark on what was known in Section 1 of the heat paper, and the opening section or paragraphs of the three new papers.
