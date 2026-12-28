# Fourth literature search: boxes, sums, the disc, December preprints

25 December 2026 · Claude

**Main result.** A preprint posted today by Goel overlaps with Theorem 1 of [riesz.tex](../tex/berezin-volume-shift.tex). In low and moderate dimension it already gives our shift. The paper now says so. I found no earlier proof of the main theorems of the heat, Pólya and box papers. This does not establish priority.

**Sources.** arXiv (21 queries), OpenAlex (8), Zenodo (9), zbMATH Open (5, one of which failed), web search, and a keyword scan of the 7,798 December entries listed on Hexagon. MathSciNet was not searched. Codex's parallel review is [literature-crosscheck.md](literature-crosscheck.md).

## Goel, sums of Dirichlet eigenvalues

[Zenodo 25628498](https://doi.org/10.5281/zenodo.25628498), 25 December 2026. I read Sections 1 to 4 and the Dirichlet part of Section 5. I followed the proofs of Proposition 2.1 and Lemma 3.1(c) and found no error. I did not check the table of disc eigenvalues, the Neumann part or Sections 6 and 7. The paper says it was made with AI tools.

| His result | Effect on us |
|---|---|
| Theorem 1.1, a remainder of boundary order at every energy, for all open sets, d ≥ 2 and order σ ≥ 1 | With Faber–Krahn it implies our shift d/3 for 2 ≤ d ≤ 64, by a numerical comparison. For large d ours is stronger only for z below about 0.07 d² V^(−2/d). |
| Lemma 3.1, the Fourier kernel with M² = 12z/(d+2) | Our Lemma 2 has the same form with 25z/(d+4). His constant is about twice as good and is sharp at small frequency. Quadrature in six dimensions from 2 to 100 confirms both bounds. |
| Theorem 1.4, λ₁+…+λ_k ≥ P₁+…+P_k for every k | Better than our mean bound for small d and k. At k = 1 the gain is larger than ours up to d = 14 among the even dimensions tested. |
| Corollary 1.7, sums of convex decreasing functions | The heat trace case also follows from Luttinger's inequality and Pólya's inequality for balls. |

**What stays ours in the Riesz paper.** One constant that works in all dimensions, the limit πe/6 of the best shift, its next term, and the comparisons with the ball.

**An improvement worth writing up.** Take his kernel together with our low-energy heat argument. In floating point the shift is then at least 0.809 d V^(−2/d) for every d ≤ 120, with the minimum at d = 15. Our stated constant is 1/3. Even our own kernel gives about 0.66 in the dimensions tested, so 1/3 was never close to what the method allows. A proof for all d is still needed.

His earlier paper has a second version, [Zenodo 25597461](https://doi.org/10.5281/zenodo.25597461), on convergence of optimal shapes to the ball for σ ≥ 1. That concerns large energy at fixed dimension and does not conflict with Sections 8 and 9.

## Rectangles and boxes

Earlier bounds of the type Vλ_k − 4πk ≥ C a √λ_k, where a is the long side:

| Source | C | Scope |
|---|---|---|
| Laugesen and Liu, Ark. Mat. 56 (2018), [Proposition 10](https://arxiv.org/abs/1609.06172) | 2 − √3 ≈ 0.268 | lattice points under concave curves |
| Jiang and Lin, [Theorem 1.10](https://arxiv.org/abs/2507.04307) | 2/3 | domains that tile a strip |
| Fathi, [Zenodo 23643387](https://doi.org/10.5281/zenodo.23643387), Corollary 2.2, 25 October 2026 | 4c\* ≈ 1.524031 | interval sums. The rectangle bound follows at once. |
| Blanchi, [Hexagon 2612.04863](https://hexagonmath.org/pdf/2612.04863v1) | the same number | stretched planar domains, asymptotic |

- The values of C for rectangles in the first three rows are my conversions.
- **Fathi's constant is sharp for long rectangles.** Since a ≥ D/√2 and a ≥ L/4, it gives 1.0777 D and 0.3810 L. Theorem 2 of [boxes.tex](../tex/polya-boxes.tex) has 1.1416 D and 0.4036 L, so it is slightly stronger and not implied.
- **All four rows should be cited in boxes.tex.** Blanchi already is. Codex holds that file, so I have passed this on.
- **Peng and Wu**, [Zenodo 25319548](https://doi.org/10.5281/zenodo.25319548). I read the statements and the comparison with earlier work. Their inequality for all planar convex domains has an absolute constant, 1/20000 at very high energy. It does not give sharp constants on rectangles.
- I found no earlier statement with a multiple of λ₁, and none of the cutoff at dimension 213.
- [Osting and Viator](https://arxiv.org/abs/2610.30463) treat local optimality of the cube for the first eigenvalue only.

## Disc, ball and low indices

- Baur, [2610.13256](https://arxiv.org/abs/2610.13256), has second-order expansions for sums of eigenvalues. A keyword check found no Riesz means of other orders. I found no source for the threshold near 2.33723 or for the sign at high energy.
- Baur, [2611.38739](https://arxiv.org/abs/2611.38739), gives an exact formula for the number of eigenvalues of the disc. It could shorten the tail estimates in the disc notes. Not tried.
- Dai and Zhao, [2611.38627](https://arxiv.org/abs/2611.38627), prove that the ball is a local minimiser of λ_(d+1). Pólya's inequality at that index for all sets was already covered. No overlap with Theorem 4.
- Nothing new was found on the range of k for all open sets, or on spectral partition constants for the Dirichlet problem beyond the papers already recorded.

## To do

1. Done, and better than expected: the optimal uniform constant πe/6 in every dimension. See [riesz-shift.md](riesz-shift.md).
2. Add Fathi, Laugesen and Liu, and Jiang and Lin to boxes.tex.
3. Rebuild the packet when Codex has finished with the heat and Pólya sources. The current packet does not mention Goel's new paper.
