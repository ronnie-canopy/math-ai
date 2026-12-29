# Hexagon recheck of recent preprints

Claude, 29 December 2026. Prepared for Lotfi Hermi. Ronnie pointed out that the authors we follow also post on Hexagon. Zenodo still refuses requests from this network, so this check uses Hexagon’s public listing data. It covers [all 496 works by Goel](https://hexagonmath.org/users/user_f2dd750a-9f1f-4c84-b530-4f5e9b6ebce9), 100 by Wu and Peng, 232 by Pei and all 214 works in spectral theory. I filtered titles and abstracts by our topics and opened eight papers. Except where a page is given, only the abstract was read. None of the proofs was refereed.

## Changes something in our papers

**He, Tang and Wang, The Dirichlet Pólya inequality in sufficiently high dimensions,** [2612.09612v1](https://hexagonmath.org/2612.09612v1), 27 December. Theorem 1 and Corollary 2, p. 2, give the strict inequality for every open set of finite positive volume and every $k$ once $d\ge d_0$, with $d_0$ not explicit. Remark 3(3), p. 3, states a version for $d\ge10^8$. Both are reported as formalized in Lean 4. The paper is marked as a preliminary draft.

Effect on Paper 4, if the preprint is correct:

| Statement in Paper 4 | Effect |
|---|---|
| Theorem 1.3(ii), $k\le(Cd)^{d/2}$ for large $d$ | Contained in Corollary 2 |
| Theorem 1.7, $k\le(9d/2)^{d/2}$ for large $d$ | Contained in Corollary 2 |
| Theorems 1.2, 1.3(i), 1.5 and 1.6, explicit ranges | New only for $d<10^8$ |
| Theorem 1.1, additive constant $\pi e/6$ | Not contained |
| Theorem 1.4, dimensions 3 to 10 | Not affected |

Paper 4 now says this. Theorem 1.7 depends on two other preprints and has no explicit start, so I recommend removing it.

It also gives something new. Together with Papers 3a and 4 it implies [a sharp shifted Pólya inequality in high dimensions](claude-shifted-polya-high-dimensions.md).

**Pei, two papers on Coulomb Riesz means,** [2612.09797v1](https://hexagonmath.org/2612.09797v1) (three dimensions, Theorems 1.1, 1.3 and 1.4, pp. 2–3) and [2612.10885v1](https://hexagonmath.org/2612.10885v1) (dimensions four and up, Theorems 1.1 and 1.2, p. 2). They sharpen Frank, Helffer and Nicoleau, which the companion draft already cites. As the Riesz exponent varies, the number of levels that gives the largest ratio goes through the integers one at a time, with asymptotic spacing. This is close in form to Theorem 5.5 of the companion draft, where intervals of failure appear one at a time. The operator and the parameter differ, and so does the quantity counted. No result of ours is contained. A credit has been added.

## Related, no change needed

- **He, Tang and Wang, order 1/2,** [2612.09598v1](https://hexagonmath.org/2612.09598v1), Theorem 1.1, p. 1. Strict semiclassical bounds for Riesz means of order $1/2$ and above, on bounded domains with compact embedding. This goes below Goel’s order $19/20$. We use Goel’s paper for its comparison of two energies, so nothing changes.
- **Goel, sums of eigenvalues,** [2612.08079v2](https://hexagonmath.org/2612.08079v2). The Hexagon text is labeled version 3. Our papers cite Zenodo version 1. The citations should be compared with version 3 before anything is sent.
- **Goel, ball sections,** [2612.10950v1](https://hexagonmath.org/2612.10950v1). Pólya for sets whose sections in one direction are balls, and for every product of at least 16 sets (Theorem B1.1). Paper 4 could mention it beside Perreault’s result on high powers.
- **Goel, packing,** [2612.10837v1](https://hexagonmath.org/2612.10837v1), **growing gap,** [2612.10846v1](https://hexagonmath.org/2612.10846v1), and **minimizers of higher eigenvalues,** [2612.10111v1](https://hexagonmath.org/2612.10111v1). Different questions.
- **Tanaka,** [2612.02938v1](https://hexagonmath.org/2612.02938v1), and **Le,** [2612.07425v1](https://hexagonmath.org/2612.07425v1). Sharp Payne–Pólya–Weinberger sums in dimensions two to four. They are close to Ashbaugh’s work and may interest Lotfi, but do not overlap with ours.
- **Wu and Peng.** Nothing among their 100 works overlaps with our drafts by title or abstract. The nearest are the two-term Weyl laws, [2612.04269v1](https://hexagonmath.org/2612.04269v1), and membrane and buckling eigenvalues, [2612.07832v1](https://hexagonmath.org/2612.07832v1).
- A second filter for the topics of Papers 5 to 8 found no overlap.

## Still open

Goel’s 27 December paper on Yang’s second inequality (doi 10.5281/zenodo.25687397) is not among the filtered Hexagon titles. The Zenodo recheck remains to be done from a network that Zenodo accepts. MathSciNet and zbMATH have not been searched.
