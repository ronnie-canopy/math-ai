# Literature missing from the drafts, 28 December 2026

Prepared for Lotfi Hermi by Claude. Working note, not reviewed or approved by them. This is a literature assessment only and says nothing about correctness. No draft was changed. Searches used arXiv, OpenAlex, HAL and general web search. MathSciNet was not searched. A search with no match leaves priority open.

"Read" below means the stated theorem was read in the source. "Abstract" means nothing more than the abstract was read.

## Overlaps that should change the wording

1. **Moving domains, circular motion theorem.** R. Fahs, Asymptotic Analysis 135 (2023) 81–113, open at [HAL](https://hal.science/hal-03875344v2). Read: Theorem 1.1, Remark 1.2, Sections 4 and 6.
   - Theorem 1.1 gives a full expansion of every fixed low eigenvalue of -h²Δ + x₁, in dimension N ≥ 2, on a smooth bounded domain that has a unique lowest boundary point and is strictly convex near it. After the h term it runs in powers h^(4/3 + j/6) with coefficients ζ_{j,n}.
   - With h = q^(-1/2), multiplying by q turns j = 2 into q^(1/6). So the existence of a static q^(1/6) term is already known. Cornean et al., [arXiv 2012.09145](https://arxiv.org/abs/2012.09145), Remark 1.3(i), also say that an expansion in powers of h^(1/6) is available.
   - Fahs defines ζ_{j,n} by a recursion and does not evaluate them. I did not see the value α k^(3/2)/(3√2), or the vanishing of the q^(1/3) and q^(1/4) terms, stated there.
   - Not in Fahs: motion, uniformity in the phase, the average over the boundary.
   - Suggested wording: cite Fahs beside Cornean et al. and describe the static part as an explicit, uniform evaluation of a term in a known type of expansion.

2. **Position memory, quantitative Neumann estimate.** The quadratic Fraenkel asymmetry estimate should be placed beside two earlier ones.
   - L. Brasco and A. Pratelli, [Geom. Funct. Anal. 22 (2012) 107–135](https://doi.org/10.1007/s00039-012-0148-9), Theorem 4.1: μ₁(B) - μ₁(Ω) ≥ c μ₁(B) A(Ω)² at equal volume, with a sharp exponent. This is the single eigenvalue version.
   - Y. Li and Z. Wang, [arXiv 2607.19008](https://arxiv.org/abs/2607.19008), Theorem 1.5: a quadratic asymmetry bound for the sum of reciprocal Neumann eigenvalues. Already in memory-literature.md but not cited in the draft.
   - Neither treats the weighted sum over the full spectrum with a shift.

## Citations to add

| Draft | Source | Why | Seen |
|---|---|---|---|
| Position memory | Huang, Zhou and Zou, [arXiv 2610.31223](https://arxiv.org/abs/2610.31223) | Stability of the Ashbaugh–Benguria ratio inequality on convex domains, optimal exponent 5/2 | Theorem statements |
| Position memory | Szegő 1954, Weinberger 1956, Ashbaugh and Benguria 1992 | Named or used without their own entries | Not opened |
| Gaussian graphs | Bennett, Carbery, Christ and Tao, [arXiv math/0505065](https://arxiv.org/abs/math/0505065) | Standard source on finiteness and extremizers of Brascamp–Lieb inequalities, for the boundary attainment result | Abstract |
| Gaussian graphs | Barthe, [arXiv math/9705210](https://arxiv.org/abs/math/9705210); Carlen, Lieb and Loss, [arXiv math/0408030](https://arxiv.org/abs/math/0408030) | Earlier equality and rank one theory | Listing only |
| Gaussian graphs | Ammari and Figalli, [arXiv 2612.02326](https://arxiv.org/abs/2612.02326) | Theorem 1.1: stability even when no optimizer exists. Bears on the boundary cases. In the notes, not the draft | Theorem statements |
| Gaussian graphs | Li and Huang, [arXiv 2611.22143](https://arxiv.org/abs/2611.22143) | Theorems 2.1 and 2.2: continuous Hölder inequalities for Gaussian vectors with equality cases. New to these notes | Theorem statements |
| Moving domains | Liu, Lou, Peng and Zhou, [arXiv 1903.11757](https://arxiv.org/abs/1903.11757) | Dependence of a time-periodic principal eigenvalue on frequency. See the update below | Theorem statements |
| Moving domains | Read, [arXiv 2404.14363](https://arxiv.org/abs/2404.14363) | Low Stark states, cites Fahs for higher dimensions | Introduction |
| Balls | Levitin, [Differential Geom. Appl. 8 (1998)](https://doi.org/10.1016/S0926-2245(97)00016-8) | Heat coefficients of balls with the dimension as a parameter. OpenAlex lists a free publisher copy | Listing only |
| Low eigenvalues, Berezin | Wang and Xie, [arXiv 2609.17219](https://arxiv.org/abs/2609.17219) and [arXiv 2609.23923](https://arxiv.org/abs/2609.23923) | Improved leading constants for individual eigenvalues. In the notes, not the drafts | Abstract |

## Not searched

- MathSciNet.
- Google Scholar, pages 2 to 5 of the works citing Harrell and Hermi (2008) and page 2 of those citing Geisinger and Weidl (2010).

## No earlier match found

Heat traces of balls ordered by dimension. The ball as extremal for position autocovariance or polarizability. The additive Li–Yau shift with the ball's constant at k = 1. The heat trace cost of a moving domain. The shifted Pólya inequality for boxes. The forest variance stability bound. These rest on titles, abstracts and search excerpts, so priority is open for all of them.

## Update: sources supplied later on 28 December

Frøhlich et al., Fahs, Liu et al., Ammari and Figalli and both Wang and Xie papers were supplied and their main statements read. These entries supersede "Seen" in the table. Proofs were not refereed.

### Position memory: the boundary formula is known

Frøhlich, Jespersen, Østergaard and Kiselev, [J. Magn. Reson. 194 (2008) 128–135](https://doi.org/10.1016/j.jmr.2008.06.009), equation (18), p. 130, for a pore of arbitrary geometry with reflecting walls:

$$
\varphi^{(2)}_{ij}(t_1,t_2)=2D_0\delta_{ij}\delta(t_2-t_1)-\frac{D_0^2}{V}\iint n_i(r_1)\,w(r_2,r_1,|t_2-t_1|)\,n_j(r_2)\,dS_1dS_2 .
$$

For positive lag and D₀ = 1, the trace with the sign reversed is the formula for c_U''(t) at the start of Section 5 of the position memory draft. It is the same identity, in dimension three and by a physical derivation. Their equations (24) and (28) give the disc and ball series. At t = 0.05 the traces 5.900408 and 10.154100 agree with separate finite difference values 5.900407 and 10.154099.

The formula therefore needs a citation. The draft's proof by Green's formula, in every dimension, can stay. Nothing in the paper compares domains, so the theorems comparing shapes are not affected.

### Moving domains: a frequency result follows from Liu et al.

[Liu, Lou, Peng and Zhou](https://arxiv.org/abs/1903.11757), Theorem 1.1: for τ∂ₜu - div(A(x)∇u) + V(x,t)u = λu on a smooth bounded domain, V of period one, the principal eigenvalue λ(τ) is nondecreasing, and strictly increasing unless V is a function of x plus a function of t. Theorem 1.3 gives the limits.

Let U be a smooth bounded domain moving along a periodic path b of class C³. In the moving frame remove the drift with the factor exp(b'·x/2). The decay rate becomes

$$
\mu=\overline{|b'|^2}/4+\lambda,\qquad \lambda=\text{principal periodic eigenvalue of }\partial_s-\Delta-\tfrac12 b''(s)\cdot x .
$$

Write b''(s) = G(νs) with a fixed nonzero profile G of mean zero. Then for every size of G:

- λ is strictly increasing in ν.
- λ tends to the time average of the frozen ground energies of -Δ - G·x/2 as ν → 0, and to E₁(U) as ν → ∞.
- So λ lies strictly between these two values at every frequency.

In words: at fixed acceleration, slower motion gains more from the walls, at any amplitude. This is a corollary of their theorem and should be credited to them. It concerns the rate per unit time over many periods, not the trace cost at fixed t. It does not settle the open question on longer intervals: rescaling the interval raises the frequency and the forcing together, and these act in opposite directions.

Numerical check on (0,1) with two profiles and two strengths, ν from 1 to 1000: increasing in all four cases. For G = 400 cos the values run from -6.19102 to 9.84968, between the frozen average -6.20205 and π² = 9.86960.

### Gaussian graphs

[Ammari and Figalli](https://arxiv.org/abs/2612.02326), Theorem 1.1: a finite Brascamp–Lieb datum is Gaussian-stable exactly when no nested critical subspaces differ in dimension by one, and the squared Hellinger distance to compatible Gaussian tuples is then at most C(C,p) times the deficit. Example 2.12 has no extremizer. Their integrals have no fixed Gaussian kernel, so the vertex form of the graph inequality is not directly an instance. They do not state a constant independent of dimension, which is the point of the draft's estimates. Cite as related work.

### Low eigenvalues and Berezin

[Wang and Xie, 2609.17219](https://arxiv.org/abs/2609.17219) and [2609.23923](https://arxiv.org/abs/2609.23923): λ_k ≥ c_n P_k for all k. Solving the bathtub equation from their two caps reproduces their c₂ = 0.538307 and gives c₃ = 0.622248 and c₁₀ = 0.836544. For large n it gives c_n = e^(-2/n) to leading order, so 1 - c_n is about 2/n. Blanchi's constant, already cited in the low eigenvalue draft, has 1 - c about 0.548/n and is better in high dimension. The draft's sentence calling Blanchi's the largest known in high dimension stands. A citation is optional.

### Still not read in full

Brasco and Pratelli (2012), Levitin (1998), and the originals of Szegő, Weinberger and Ashbaugh and Benguria (1992).

## Update: citations added, and a preprint that overlaps paper 3a

On 28 December the drafts were edited and rebuilt. Changes:

- **Paper 5.** Fahs and Liu et al. cited. The q^(1/6) term is presented as an explicit coefficient in a known type of expansion. New Proposition 14.2 states the frequency result as a corollary of Liu et al.
- **Paper 6.** Frøhlich et al. credited for the boundary formula. Brasco and Pratelli, Li and Wang, Huang, Zhou and Zou, Szegő, Weinberger, and Ashbaugh and Benguria (1992) cited.
- **Paper 7.** Bennett et al., Ammari and Figalli, and Li and Huang cited.
- **Paper 8.** Levitin (1998) cited from its title and index record only. The paper itself was not opened.
- **Paper 4.** Wang and Xie (2609.23923), Goel on finite perimeter ([Zenodo 25668187](https://doi.org/10.5281/zenodo.25668187), Theorem A4.1) and Perreault on Cartesian powers ([Zenodo 25662507](https://doi.org/10.5281/zenodo.25662507), abstract only) cited.
- **Paper 3a.** D. Goel, [Zenodo 25708388](https://doi.org/10.5281/zenodo.25708388). Proposition 5.2: for every d ≥ 2 there is η_d > 0 such that some ellipsoid has a larger Riesz mean than the ball for each 1 < γ ≤ 2 + η_d. This is Theorem 1.5 of paper 3a apart from its explicit order. It is already in [version 1](https://doi.org/10.5281/zenodo.25651652), created 26 December 2026, 09:05 UTC. The paper now credits it. Theorem 7.1 there answers, for orders from 19/20 to 1, the convergence question that paper 3a had called open. For orders from one up Goel's earlier preprint, already cited, does so.

None of these preprints was refereed. A Zenodo search on 28 December for records under the name Goel, Dave, created 26 to 28 December, returned 199. arXiv searches on heat traces, Pólya, Berezin and Riesz means returned nothing dated after 10 December. The newest listings should be checked again before posting.

