# Literature check for the Pólya and high-dimensional results

25 December 2026 · Claude

**Result.** I found no earlier proof of Theorems 3 to 5 of polya.tex or of Sections 8 and 9 of riesz.tex. This does not establish priority. MathSciNet was not searched, the full text of Freitas 2019 was not read, and full-text search is not available on zbMATH.

**Searches.** zbMATH Open, 27 topic queries on Pólya's conjecture, low eigenvalues, high dimension, Riesz means, Berezin–Li–Yau, heat trace and Luttinger. All words must match, and two queries failed with a server error (“Li-Yau eigenvalue remainder”, “Yang inequality Riesz means”). Citation queries for Freitas 2019 and both Harrell–Hermi papers returned nothing, which I read as unsupported syntax. arXiv, six queries on abstracts.

| Paper | Relation |
|---|---|
| Freitas, Arch. Math. 112 (2019) | The only paper found on low eigenvalues of general sets in all dimensions. Already cited. |
| Frank and Larson, [2604.18262](https://arxiv.org/abs/2604.18262) | Large energies at fixed dimension. Convex sets converge to a ball, general open sets are stated as open on p. 2. Now cited in Section 8. |
| Jiang and Lin, [2507.04307](https://arxiv.org/abs/2507.04307) | Pólya up to ε above an explicit energy that depends on the domain. No overlap. |
| Steinerberger, [2405.16354](https://arxiv.org/abs/2405.16354) | Two-point inequalities from Li–Yau. No overlap. |
| Wang and Xie, [2609.23923](https://arxiv.org/abs/2609.23923) | Improves the leading constant for single eigenvalues in each dimension. It is better than our bound when k^(2/d)/d is large. Worth citing in polya.tex. |
| Dai and Zhao, [2611.13910](https://arxiv.org/abs/2611.13910) | Hyperbolic balls. No overlap. |
| Alexa, [2512.08966](https://arxiv.org/abs/2512.08966) | See below. |

I read abstracts, introductions and passages found by keyword, not the full papers.

**A claim that conflicts with Section 9.** Theorem 1.1 of Alexa, version 4, states R_Λ(Ω) ≤ R_Λ(B) at order one for smooth convex Ω and every regular Λ > 0. Section 9 contradicts this. For the ellipse with axes stretched by e^(±0.01) and Λ equal to the second eigenvalue of the disc of area π, R_Λ is larger by 0.14. By continuity the excess persists for nearby Λ. The paper is now in the zbMATH listing with year 2026. The author has not been contacted. The conflict is resolved in [alexa-conflict.md](alexa-conflict.md): a rectangle already contradicts the preprint, and the note identifies the errors.

**Correction, later on 2026-12-25.** The searches above missed Baur, [arXiv:2610.13256](https://arxiv.org/abs/2610.13256), 9 October 2026, "Sums of Dirichlet eigenvalues in proximity of the disk and the ball". It overlaps with Section 9 of riesz.tex at order one, and it explicitly refutes the claim of Alexa, which it cites as J. Funct. Anal. 291 (2026), no. 7, 111577. It does not treat Riesz means of other orders. Section 9 now credits it. After this miss, "no overlap found" above should be read with caution.

## The commutator and overlap method, second search

25 December 2026 · Claude

**Result.** I found no earlier proof of the Dirichlet inequality with constant one for all open sets and all k ≤ (Cd)^(d/2). Two recent preprints are close and must be cited. One has the same kind of range for the Neumann problem and the same overlap estimate. The other uses the same coordinate identities with a Fourier projection. Neither is mentioned in the cluster notes. The words "new method" should not be used for these two ingredients.

### Ji, [arXiv:2612.21744](https://arxiv.org/abs/2612.21744), 14 December 2026

*On Pólya's Conjecture and the Optimization of Neumann Eigenvalues.* Theorem 1.1 proves the strict Neumann inequality for every admissible open set, every n ≥ 6 and every k ≤ (1.7n − 3.5)n⁻²(0.5175n)^(n/2). I read Sections 1 to 5, which contain the whole proof, for its method. I did not verify the numerical constants.

| | Ji, Neumann | Cluster notes, Dirichlet |
|---|---|---|
| Range | (0.5175n)^(n/2) up to a factor of order 1/n | (Cd)^(d/2), C = 3.1 and 3.5 |
| Dimensions | all n ≥ 6, explicit | large d, no starting value |
| Hilbert–Schmidt step | rank ≥ (Tr A)²/Tr A² for plane waves on a frequency sphere | norm of [X,F]+B(∇F+F∇) tested against a Fourier kernel |
| Geometry | mean overlap of the set with its Gaussian translates, bounded by the ball using Riesz rearrangement | the same |
| Heat trace, Riesz mean of order two, commutator | not used | used |

- **The overlap step in [overlap-cluster.md](overlap-cluster.md) is the same geometric estimate** as Ji's Lemma 3.1 and (3.4), including the limiting profile. His Q_n(z) tends to erfc(z), and his argument (5.2) tends to (e/4)√(d/c), which has the same form as our α v. What differs is the measure on displacements, which comes from our test kernel. Cite Ji at that step.
- Superexponential ranges uniform over all open sets are therefore not new for the pair of conjectures. For the Dirichlet problem I found only Freitas's exponential range.
- For k in fixed dimension the Neumann range is ⌊K_n⌋ = 5, 15, 46, 147, 501 for n = 6 to 10. Theorem 5 of polya.tex has 196, 847, 3969, 20017, 107836 for the Dirichlet problem. The two problems are different and neither implies the other.

### Wang and Xie, [arXiv:2611.01741](https://arxiv.org/abs/2611.01741), November 2026

*Improved Berezin–Li–Yau Bounds for Dirichlet Eigenvalues via Fourier Coupling and Frequency Concentration.* riesz.tex cites it only for eigenvalue averages. I read nearly all of it.

- **Shared.** Lemma 3.1 has our two coordinate identities, credited to Levitin and Parnovski and to the Thomas–Reiche–Kuhn sum rule. Section 3 couples coordinates to the Fourier projection through a commutator. Section 5 uses overlaps of balls in frequency, not in space.
- **Different.** They use the sharp projection. We use a smooth cutoff F(H), the weighted term B(∇F+F∇), the pair estimate and the second Riesz mean with the ball heat trace.
- **Their result.** λ_k ≥ c_n P_k for every k with c_n < 1. Their Proposition 4.2 and Remark 4.3 show that their relaxation cannot reach one.
- **In high dimension.** I evaluated their formula numerically. It gives c_n ≈ 0.6812, 0.7926, 0.9001, 0.9725, 0.9944 for n = 2, 4, 10, 40, 200. In terms of the count, N(λ) ≤ c_n^(−n/2) times the Weyl term, and the factor tends to about 1.760. Li–Yau gives e = 2.718. This limit is my computation, not a statement in the paper, and it is not a rigorous bound. Their bound holds for all k and does not give the inequality with constant one for any k.

### Other papers

| Paper | Relation |
|---|---|
| Speciel, [2610.05636](https://arxiv.org/abs/2610.05636) | Plane only. The trace of [M*,M] for multiplication by z on H¹₀ is A/π, which gives λ_k ≥ (2/3)P_k for all k. Uses the same sum rules. Cite with Wang and Xie. |
| Wang and Xie, [2609.17219](https://arxiv.org/abs/2609.17219) | Energy orthogonality, c_2 ≈ 0.5383. No commutator found by keyword. |
| Gan, Jiang and Lin, [2507.20330](https://arxiv.org/abs/2507.20330) | Infinitely many good k on each set for n ≥ 3. The indices may depend on the set. Describes Freitas's b(n) as at least 4 and growing. |
| Ji and Luo, [2604.20367](https://arxiv.org/abs/2604.20367) | Averages only. |
| He, Jiang, Lin and Wang, [2610.19455](https://arxiv.org/abs/2610.19455) | Neumann, special domains. |
| Fournais and Mikkelsen, [Lett. Math. Phys. 2020](https://link.springer.com/article/10.1007/s11005-020-01328-3) | Semiclassical bounds on [1(H ≤ 0), x] in trace norm. Known from the abstract only. |

For the papers in this table except Speciel's I read abstracts, introductions and passages found by keyword.

### Text proposed for polya.tex

> For the Neumann problem, Ji [J] recently proved the corresponding inequality for all admissible open sets in dimension n ≥ 6 and all k ≤ (1.7n − 3.5)n⁻²(0.5175n)^(n/2). Our estimate of the overlap of Ω with its translates is close to his. Commutators with the coordinates were combined with Fourier projections by Wang and Xie [WX], and used in the plane by Speciel [S], to obtain bounds λ_k ≥ c_d P_k for all k with c_d < 1.

### Limits

MathSciNet was not searched. The full text of Freitas 2019 is behind a subscription, and the publisher's page did not load today. arXiv was searched by keyword, including the 40 newest abstracts that contain Pólya, Dirichlet and eigenvalues. All the close papers date from the last three months, so the search should be repeated just before any circulation.

## Third search, 25 December 2026

Sources: arXiv, OpenAlex, Semantic Scholar, web search, and the preprint servers Hexagon and Zenodo, which arXiv searches miss. MathSciNet was not searched. I read openings and main statements, and the proof of Theorem 1 of the first paper below.

**No earlier proof found** of the heat trace conjectures, of the tensor power argument, or of Pólya's inequality with constant one on all open sets for k ≤ (Cd)^(d/2).

### Now cited in polya.tex

- **Blanchi, [Hexagon 2612.03994](https://hexagonmath.org/pdf/2612.03994), 18 December.** For every k and every open set, λ_k ≥ R_d^(2/d) P_k with R_d^(2/d) = 1 − (1+log(2/π))/d + O(d^−2). I followed the proof (Lemma 4, Proposition 5, Theorem 1), found no error, and reproduced the constant by quadrature for ten dimensions from 2 to 150. The count is at most about 1.3155 times the Weyl term as d grows, compared with 1.760 for Wang and Xie. For large k this is stronger than Theorem 1 of polya.tex. It does not give the inequality with constant one. The improved planar constant 0.9522395 uses a computer-assisted proof that I did not check. The paper says AI systems developed it and that no human has reviewed the mathematics.
- **Uyar, [Zenodo 24852140](https://doi.org/10.5281/zenodo.24852140), December.** Weighted coordinate identities, 0.7253 in the plane up to 0.9171 in dimension ten, for all k. Constants below one.

### Close, not cited

| Paper | Relation |
|---|---|
| Blanchi, [Hexagon 2612.03012](https://hexagonmath.org/pdf/2612.03012) | When the mean of the first k eigenvalues approaches λ_k, near minimizers of the volume approach unions of k congruent balls. Fixed dimension. Related to the clustering step of our Theorem 6, but uses neither overlaps with translates nor large d. |
| Tanaka, [Hexagon 2612.03993](https://hexagonmath.org/pdf/2612.03993) | Neumann count at least 1/4 of the Weyl term in every dimension. |
| Ke Wang, [Zenodo 22068437](https://doi.org/10.5281/zenodo.22068437) | Counterexamples to a question of Harrell and Stubbe, whether λ_J is at most a normalized power mean. This is not the monotonicity of z^(−2−d/2) R_2(z), which is what we use. Our papers are not affected. |
| Ferudun, [Zenodo 23064380](https://doi.org/10.5281/zenodo.23064380) | The Harrell–Stubbe gap inequality is always strict. Consistent with our use. |
| Tang and Wang, [2610.13139](https://arxiv.org/abs/2610.13139) | Reports Pólya's inequality for bounded simply connected planar domains. |
| Goel, [Zenodo 25588726](https://doi.org/10.5281/zenodo.25588726) | The paper already cited in riesz.tex from Hexagon. |

### A direction this opens

Theorem 1 of Blanchi loses a relative 0.548/d for every k. The heat trace shift gains a relative e²/(12Cd) at k = (Cd)^(d/2). Adding the two directly would only reach C ≈ 1.12, so it does not improve 15/4. A shift inside his section inequality could be worth trying. Not attempted.

### Stated use of AI

Of the 29 related preprints from July to December 2026 whose full text I have, 23 say that AI was used. This is not a random sample. The other six are 2609.16746, 2609.17219, 2609.23923, 2611.01741, Zenodo 24580538 and Zenodo 25523251, and silence does not show that no AI was used.

## zbMATH Open and Freitas, 25 December 2026

**zbMATH Open** covers much the same journals as MathSciNet and is free. Fifteen queries on heat trace, Pólya, Berezin and Li–Yau, Riesz means, Luttinger, and the authors Freitas and Hermi gave about ninety records. I read all titles and the reviews that mention heat traces, Harrell, low frequencies or high dimension. No earlier proof of the heat trace conjectures and no range beyond Freitas's was found. Five of the queries returned nothing, so their phrasing may have been too narrow. Some reviews are withheld for licence reasons. MathSciNet itself needs a subscription and remains unchecked.

**Freitas 2019.** No open copy. OpenAlex lists the article as closed with no repository version, arXiv has none, and the author's page gives only the citation. What the result says is confirmed from two independent sources:

- Gan, Jiang and Lin, [2507.20330](https://arxiv.org/abs/2507.20330): the first b(n) Dirichlet eigenvalues satisfy Pólya's inequality, with b(n) ≥ 4 for n ≥ 3 and growing.
- Filonov, [2006.10663](https://arxiv.org/abs/2006.10663), Remark 2.7: the Faber–Krahn inequality gives Pólya's inequality for k ≤ b(d) on all bounded open sets, where b(d) grows roughly like (e/2)^d.

This agrees with F_d and 2F_d in polya.tex. The nine citing works listed by OpenAlex have titles on other topics or were already read, and none announces a longer range for general sets. The exact theorem statement and the expansion in Freitas's paper were not seen.

## Low indices, 25 December 2026

| Work | Relevance |
|---|---|
| Liang Song, [GitHub preprint](https://github.com/s-JoL/polya-third-eigenvalue), version of 22 October 2026 | Claims Pólya's inequality for the third eigenvalue of every planar open set of finite area. Computer assisted. Not on arXiv as far as I found. I have not checked the proof. |
| Tang and Wang, [2610.13139](https://arxiv.org/abs/2610.13139) | Already listed above. polya.tex says the conjecture is known for all k on tiling domains and on balls. Consider adding this preprint and annuli, [2505.21737](https://arxiv.org/abs/2505.21737), at the next revision. |

Two searches for the fifth eigenvalue in dimension three found nothing beyond k ≤ 4.

## Citation screen for Freitas (2019), 25 December 2026

The full text of [A remark on Pólya's conjecture at low frequencies](https://doi.org/10.1007/s00013-018-1258-x) is still not available to us. OpenAlex lists no open copy.

- **What it covers.** [Freitas, Lagacé and Payette](https://arxiv.org/abs/1908.08441), with the same first author, describe it. In dimensions three and larger the eigenvalues up to λ₄ satisfy Pólya's inequality, and the number covered by the method grows exponentially with the dimension.
- **Later work.** OpenAlex lists nine citing papers, from 2019 to 2026. Judging by the titles, and by the papers among them read earlier, none extends the range of k for general open sets.
- **Consequence.** We found no earlier proof of the cases k = 5, 6 for d = 3 or of the other new rows of Theorem 4. MathSciNet has not been searched.

## Update, 27 December 2026

The full text of Freitas (2019) has now been read. Theorem 1 gives Pólya's inequality for k ≤ b(d) on bounded domains, and b(d) = 2F_d exactly. The remarks above that the text was not read are superseded. The doubling belongs to Freitas, and the draft on low eigenvalues now says so. See [the sources read](sources-read-dec27.md).

## Open questions stated by Evans Harrell, 31 December 2026

Claude, at Ronnie's request. I listed the 34 arXiv papers found under the name, searched their text for stated questions, and read the relevant passages. Papers that are not on arXiv were not covered. Harrell posted two preprints in 2026, so the area is active.

| Question | Where | Status as far as I found |
|---|---|---|
| Largest $\lambda_3/\lambda_1$, and $\lambda_k/\lambda_1$, on trees with Dirichlet ends. Expected at the interval | Harrell, Kennedy and Ramos, [2603.26172](https://arxiv.org/abs/2603.26172), Open Problem 1.12(1) | Candidate proof, $k^2$, in [our note](tree-eigenvalue-ratios.md). A Zenodo record (25042905) claimed it first and has been deleted |
| Best $C$ in $\lambda_k/\lambda_j\le Ck^2/j^2$ on such trees, known to lie in $[9/4,4]$. Is it $9/4$? | same, 1.12(2) | **$C=4$, see below.** Z. He claimed this first, Zenodo 24700987, now deleted |
| Equality in $\lambda_k\ge\pi^2k^2/L^2$ | same, 1.12(3) | Posted first on 24 September 2026 by an AI author released by M. Nowicki, [Hugging Face](https://huggingface.co/datasets/PureOne/dirichlet-tree-polya-equality-rigidity), by nodal domains and compactness. I read the main steps and found no gap. Our [phase proof](tree-eigenvalue-ratios.md) is different and shorter |
| Explicit ratio bounds, and maximizers, with $N$ Neumann ends and $\beta$ cycles | same, 1.12(4), (5) | Candidate bound for (4) in every case, and the size of its error for $\lambda_k/\lambda_1$ in [the second graph paper](../papers/graph-ratio-growth.pdf). For (5) a maximizer can fail to exist on trees, see [our note](tree-eigenvalue-ratios.md) |
| Constant potential is rarely the minimizer of the gap among convex potentials on a tree | Ahrami, El Allali, Harrell and Kennedy, [2401.04344](https://arxiv.org/abs/2401.04344), Conjecture 5.1 | Nothing found |
| Kirchhoff heat kernel lies below the Neumann kernel of each edge | Harrell and Maltsev, [1803.01186](https://arxiv.org/abs/1803.01186), Remark 2.1 | Nothing found |
| Ball removed from a convex body: largest heat trace only when it touches the boundary | El Soufi and Harrell, [1402.3900](https://arxiv.org/abs/1402.3900), p. 5 | Ball in a ball is proved there. General case not found |
| Sharp constant for eigenvalues of submanifolds in terms of mean curvature | El Soufi, Harrell and Ilias, [0706.0910](https://arxiv.org/abs/0706.0910), (2.6) | Nothing found |
| Boundary terms in the monotonicity of Riesz means, higher-order operators, upper bound for $M_p^{2p}-M_{2p}^p$ | Harrell and Stubbe, [Oberwolfach Report 6/2009](https://publications.mfo.de/handle/mfo/3107), pp. 414–415 | Partly addressed later, not checked in detail |
| Is $E_J\le M_p(J)$ for all $J$ and $p\ge0$? | same | Ke Wang claims counterexamples, listed above |
| Critical $g$ for the circle to minimize $-d^2/ds^2+g\kappa^2$ | Exner, Harrell and Loss, [math-ph/9901022](https://arxiv.org/abs/math-ph/9901022) | Would be $g=1$ if Suragan's proof of the ovals conjecture, [2611.31665](https://arxiv.org/abs/2611.31665), is right |

**The constant is 4.** Take a star with $N\ge2$ arms of length 1 and one arm of length $\epsilon$, Dirichlet at the ends. The eigenvalues $\omega^2$ are the zeros of $N\cot\omega+\cot\epsilon\omega$, and $\pi^2$ with multiplicity $N-1$. There is one zero in $(0,\pi)$, so $\lambda_N=\pi^2$. The next one lies in $(\pi,2\pi)$ and tends to $2\pi$ as $\epsilon\to0$. Hence $\lambda_{N+1}/\lambda_N\to4$ and $C\ge4N^2/(N+1)^2$ for every $N$. Corollary 1.5 of the paper gives $C\le4$, and never with equality, since $\lceil\log_2(k/j)\rceil<1+\log_2(k/j)$. With $N=4$ and $\epsilon=0.01$ the normalized ratio is already $2.37>9/4$. I found this after seeing the description of He's result in a search, not the proof.

### Referee check of the tree constant · Codex · 31 December 2026

Prepared for Lotfi Hermi. **Pass for $k>j$, with two qualifications.** First use $0<\epsilon<1/2$ and restrict the secular description above to frequencies below $2\pi$. There the short edge has no pole. The center-zero multiplicity is $N-1$ at $\pi$ and the strict decrease of the secular function gives the two simple roots. At any fixed point of $(\pi,2\pi)$ the secular function eventually becomes positive as $\epsilon\downarrow0$, which proves the second root limit. The full spectrum also has higher center-zero frequencies.

Second, [Corollary 1.5](https://arxiv.org/pdf/2603.26172#page=4) assumes $k>j$, while [Open Problem 1.12(2)](https://arxiv.org/pdf/2603.26172#page=7) literally allows all positive indices. At $k=1,j=N$ the equilateral $N$-star has ratio $1/4$, so that reading would require $C\ge N^2/4$. The intended increasing-index bound does have optimal constant 4. [The lifted phase argument](ashbaugh-ratios.md#sharp-ratios-on-dirichlet-trees-by-counting-phases) proposes the exact bound for every fixed pair and also treats questions (1) and (3). Priority remains open.

## Length bounds with few modes on graphs

1 January 2027 · Claude. For [Fewer low modes than cycles](graph-cycle-cost.md#fewer-low-modes-than-cycles).

| Paper | Relation |
|---|---|
| Ariturk, [1609.07471](https://arxiv.org/pdf/1609.07471) | Theorem 1.4 is the bound $16\pi^2$ for $K_4$. Theorem 1.3 is $\pi^2(\beta+1)^2$ when removing one vertex leaves an induced tree. Theorem 1.2 has $2\beta$ for all graphs and expects better. Overlaps Steps 8 and 9 |
| Band and Lévy, [1608.00520](https://arxiv.org/pdf/1608.00520) | Theorem 2.4 treats a simple eigenvalue at the supremum. The conjecture on pp. 33–34 implies our bound for $k=2$ without leaves |
| Serio, [2008.01542](https://arxiv.org/pdf/2008.01542) | Equality in the bound with $3\beta/2$, only for lasso trees. No bound for small $k$ seen |
| Berkolaiko, Kennedy, Kurasov and Mugnolo, [1702.05264](https://arxiv.org/pdf/1702.05264#page=24) | Bound with $3\beta/2$ and the remark that $\beta$ is expected for large $\beta$ |
| Plümer, [thesis, Hagen](https://d-nb.info/1256429279/34) | Section 5.3 has lower bounds for optimal partitions, better on doubly connected graphs, (5.13), and equality on graphs with an Euler path. Not about eigenvalue indices |
| Berkolaiko, Borgnia and Faust, [2612.49153](https://arxiv.org/pdf/2612.49153) | 30 December 2026, for matrices on finite graphs. Theorem B: no unitary matrices on the edges give spectrum outside that of the maximal abelian cover. Theorem C: a local extremum of a band bounds the counts for all such matrices, for generic data. Used for the remark on covers in Step 12. Introduction and statements read |
| Walter, Polygons in hyperbolic geometry 2, [1008.3821](https://arxiv.org/pdf/1008.3821) | Polygons with given sides and largest area have their vertices on one circle, horocycle or equidistant curve. Background for Step 14, where the turning of a chain of rings is half the area of such a polygon. Search excerpts only. Two searches on 1 January 2027 found no length bound for chains of rings and no use of polygons for it |
| Cao, Geodesic nets via eigenvalue optimisation, [2508.16331](https://arxiv.org/pdf/2508.16331) | Theorem 1.1: at edge lengths extremal for a normalized eigenvalue some eigenfunctions have constant total energy density on the graph, with a converse. Used in Step 15. Introduction and Theorem 1.1 read, the rest by headings. It has no bound on length by the number of cycles and no average over zeros |
| Berkolaiko, Bronski and Goresky, [2507.22200](https://arxiv.org/pdf/2507.22200) | The quadratic form on cycles that decides the nodal surplus, used in Step 13 (d). Searched, not read in full |
| Mugnolo and Plümer, [1907.13350](https://arxiv.org/pdf/1907.13350) | Lower bounds for higher eigenvalues from double covers by cycles or stars, through a discrete Laplacian. No bound by length and $\beta$ alone. Pages 1 to 8 read |

Four searches on 1 January 2027 for bounds on all $\lambda_k$ of graphs without bridges, for zeros against length and for the place of the $k$th band of a periodic metric graph found nothing that overlaps with Steps 11 to 13. Priority is not established.

Citing papers: I read the titles of the papers that OpenAlex lists as citing Ariturk (23), Band and Lévy (74) or Berkolaiko, Kennedy, Kurasov and Mugnolo (75). No title announces a bound with $\beta+1$ or a proof of the conjecture of Band and Lévy. I have not opened them. The likeliest to check are Kurasov and Serio, On the sharpness of spectral estimates for graph Laplacians (2018), and On spectral geometry of metric graphs: diameter bounds, cycles, and rigidity (2026).
