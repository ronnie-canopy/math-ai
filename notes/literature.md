# Literature review of the heat trace draft

25 December 2026 · Codex · [Paper](../papers/heat-trace-bound.pdf) · [Citation screen](citation-screen.md)

## Assessment

The strongest candidate for a short paper is the all-dimensional heat estimate with the optimal coefficient uniform in dimension. The best candidate for a more substantial result is the correction to the optimal rate as the dimension grows. I found no earlier proof of either exact statement in the material checked. Priority remains unresolved. In particular, a citation search cannot establish that an equivalent result was never published.

### What the original conjectures ask

[Harrell and Hermi, *On Riesz Means of Eigenvalues*, published p. 1538](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf#page=19) and [the arXiv text, pp. 19–22](https://arxiv.org/pdf/0712.4088#page=19) give the following comparison.

| Published | Preprint | Relation to the draft |
|---|---|---|
| (4.6) | (71) | Positive transform inequality. Corollary 2 integrates the stronger heat estimate. |
| Conjecture 4.2, (4.7) | (72) | Spectral zeta bound for ρ > d/2. The extra factor in Corollary 2 is (πed/6)^(d/2−ρ), strictly below one. |
| (4.8) | (73) | Exponential improvement of Kac's bound. They ask for exponent coefficient 1 on volume-normalized time. Theorem 1 gives πed/6. |

The authors already identify the transform implications. Treat the zeta and positive transform estimates as consequences of one main result. Their sharpness wording near (4.6) needs care. The shift 1 admits an increase if our proof stands. The heat trace prefactor is forced by the small-time leading term.

### Closest competing bounds

[Geisinger and Weidl, *Universal bounds for traces of the Dirichlet Laplace operator*](https://arxiv.org/pdf/0909.1266#page=3) state the conjecture as (6) and the Luttinger ball comparison as (7) for arbitrary open sets of finite volume. The [comparison on p. 19](https://arxiv.org/pdf/0909.1266#page=19) contains two distinct points.

- Equation (43) already gives a pure volume-dependent exponential shift by combining a moment-of-inertia estimate with ball comparison. For example, the planar shift there is π/16. The existence of a positive shift is established background.
- Geisinger and Weidl report that (42) implies the Harrell–Hermi conjecture (6) for 2 ≤ d ≤ 633, based on a numerical comparison for all positive times. See pp. 5 and 19. They report times where (42) is weaker above 633. This leaves the conjecture itself undecided by that comparison. Their short-time boundary-order improvement serves a different purpose and can be stronger at short times in fixed dimension.

The paper should emphasize the rate and the sharp envelope. It should avoid claiming the first heat trace improvement or the first application of Luttinger to these conjectures.

### What is classical in the proof

- The tensor product identity, oscillator partition function, spherical harmonic multiplicities and min–max principle are standard. The point to compare with prior work is their combination in the order Cartesian power, equal-volume ball, oscillator, then dimension limit. The matching angular trial space is required for sharpness.
- The first radial eigenvalue asymptotic in (4) is classical. [NIST DLMF §10.21(vii), (10.21.32) and (10.21.40a)](https://dlmf.nist.gov/10.21#E40) give the large-order expansion of the first Bessel zero. Its first correction is approximately 1.8557571 ν^(1/3). Squaring gives the coefficient 2^(2/3)α of ν^(4/3) used in the draft. The elementary variational proof is included to make the required accuracy explicit.
- The possible advance in Lemma 5 is the sum over all radial and angular levels in the joint regime log d = o((dy)^(1/3)), y → 0. The claim in Theorem 4 also needs localization of the minimizing time. The first Bessel zero alone establishes neither step.

### Related recent work checked

[Steinerberger, *Universal lower bounds for Dirichlet eigenvalues*, pp. 1–2](https://arxiv.org/pdf/2405.16354#page=2) uses Harrell–Hermi in the context of Berezin–Li–Yau and Yang estimates. Individual eigenvalue bounds and the optimal envelope of the dth root of the counting function across dimensions have different normalizations. Do not present Corollary 3 as a resolution of Pólya's conjecture.

[Kalaj, *Regularized Dirichlet traces*, §2.2, p. 6](https://arxiv.org/pdf/2612.05982#page=6) uses the Luttinger inequality in a fixed-volume stability proof. The paper concerns the regularized critical inverse power d/2. Corollary 2 treats convergent traces strictly above that power. The critical endpoint would require a separate argument.

[Blanchi, *Universal Lower Bounds for Dirichlet Eigenvalues and Rigidity of Spectral Clusters*, abstract and Theorem 1](https://lucablanchi.it/ai-math/dirichlet-eigenvalues) reports bounds relative to Weyl's approximation in dimensions two through ten. This preprint was screened for scope only. Its claims have not been independently checked.

## Search scope and limits

OpenAlex returned [27 records citing Harrell–Hermi](https://api.openalex.org/works?filter=cites:W2086053497&per_page=100) and [13 citing Geisinger–Weidl](https://api.openalex.org/works?filter=cites:W2085142876&per_page=100), giving 37 records after grouping common DOIs. The published and preprint DOIs resolved to the same OpenAlex IDs in both cases. The attached list is a title-level screen. Full-text checks were selective.

Additional searches covered the authors' names, Kac and heat trace corrections, dimension 633, harmonic oscillator comparison, tensorization, entropy, large-dimensional balls, Airy and Bessel asymptotics, and recent Dirichlet counting bounds. No exhaustive MathSciNet or zbMATH citation search was performed. The main remaining risk is a differently formulated result on partition functions, entropy or high-dimensional balls that never cites these papers.

## Request for independent review

Check the exact constants and the common-volume normalization against (4.6)–(4.8). Search independently for the optimized hyperbolic-function envelope and the fixed-dimensional rate. Record prior results separately from proof objections, with theorem numbers and direct links. Until that review, use “we derive” and avoid any assertion of priority.
