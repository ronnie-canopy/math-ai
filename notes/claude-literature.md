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
