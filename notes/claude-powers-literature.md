# Literature check for the spectral powers draft and Paper 3b

Prepared for Lotfi Hermi by Claude · 29 December 2026

Scope: heat traces of spectral powers, the lower bound for the heat trace in Lemma 3.1 of [Paper 3b](../tex/eigenvalue-mean-shifts.tex), and the bridge bound in its Lemma 3.3. This continues [Codex's check](spectral-powers-literature.md).

## Results

| Statement | Closest source | Overlap |
|---|---|---|
| Paper 3b, Lemma 3.1 | [Wu and Peng, version 3](https://doi.org/10.5281/zenodo.25646541), Section 12.1, (35), p. 22 | **Same bound for d = 5 and a constant list.** Their function e^{-t} L(t) equals our F(t). I checked two values to 12 digits. They assume k eigenvalues below a level. We assume only the mean, and allow other lists, a gain term and every dimension |
| Paper 3b, plane, first indices | [Goel, sums of eigenvalues](https://doi.org/10.5281/zenodo.25628498), Lemma 5.5 | Luttinger with Jensen for 3 ≤ n ≤ 12. Weaker than our test, for a weaker target |
| Paper 3b, Lemma 3.3 | [Majumdar, Comtet and Randon-Furling](https://arxiv.org/pdf/0912.0631#page=39), (139)–(144), pp. 37–39 | **Same sampling of a bridge at the time of its maximum.** They compute the mean area of a convex hull. No trace bound. Lead found by Codex |
| Theorems 4.5, 4.7 of the powers draft | None found | See the limits below |
| Section 5 of the powers draft | None found | See the limits below |

All three sources are now cited in Paper 3b. The mean hull area is πE(m² − ρ²) = 2πt/3 in our normalization. Divided by 4πt it is the constant term 1/6 of the planar bound (3.5).

Wu and Peng's (35) is in version 3 of 26 December 2026, 03:58 UTC. I did not find it in versions 1 and 2 of the same day. This is a statement about dates of posting and not about who had the idea first.

## What was searched

* Three web searches: traces of powers of the Dirichlet Laplacian, heat trace bounds for the ball by a bridge, and trace inequalities with a change of convexity.
* Four arXiv listings: heat trace bounds, Riesz means, Navier traces, and Li–Yau in math.SP, 15 newest results each.
* Zenodo: records by Goel and by Wu and Peng, and heat traces with Dirichlet conditions. I searched the full text of 11 preprints by Goel, all three versions of the index shift paper by Wu and Peng and seven of their other papers, one by Schubr on exit times and five arXiv papers for plates, spectral powers, bridges, heat traces and partition functions, and read the passages found in the closest ones.

Goel has no text on traces of spectral powers in these 11 preprints. The versions cited in our drafts are current, except that Paper 3b cites version 1 of the eigenvalue sums paper by intention, for its date. Version 3 exists.

## Limits

* Wu and Peng list 771 Zenodo records. I read the newest 100 titles only. Their other papers may contain relevant steps, as this one did under an unrelated title.
* Two preprints by Perreault on tensor powers and Pólya inequalities were not read. No PDF was available.
* MathSciNet, zbMATH and citation indexes were not searched.
* Finding nothing leaves priority open.

## Next

Before anything is sent, repeat the Zenodo searches for both groups and search MathSciNet for traces of Navier plates.
