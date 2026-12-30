# Literature review of the four spectral drafts and follow-up notes

Prepared for Lotfi Hermi · 25 December 2026 · Codex

For the twelve active drafts see the [29 December review](literature-review-dec29.md). The assessment below records the earlier four-draft stage.

## Editorial assessment

Lead with the heat trace envelope and its sharp dimension-independent constant. Present the box classification separately, with a clear distinction between the reviewed cutoff at dimension 213 and the subsequent proposals. The Dirichlet low-index range and the dimension dependence of the Riesz shift deserve their own statements. Both use the heat estimate. A single error there could affect several papers.

This is a targeted priority search, not a referee report. I searched primary texts and abstracts by author, theorem and alternative terminology through web and arXiv literature search, checked the manuscripts and compared [Claude's search](claude-literature.md). I did not search subscription MathSciNet, repeat the full citation graph or verify every external proof. Some recent manuscripts have little or no independent review. No failure to find a match establishes priority.

## 1. Heat trace

[Harrell and Hermi, On Riesz Means of Eigenvalues, p. 1538](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf) give the exponential heat estimate as (4.8) and explain the integral-transform implications (4.6) and (4.7). Keep the equation numbers, since “Conjecture 4.2” alone can obscure which assertion is being proved.

[Geisinger and Weidl, p. 19](https://arxiv.org/pdf/0909.1266) already give a volume-dependent exponential in (43) using the ball and a moment-of-inertia bound. Geisinger and Weidl report that (42) implies the Harrell–Hermi conjecture (6) for 2 ≤ d ≤ 633, based on a numerical comparison for all positive times. Above 633 the comparison fails at some times (pp. 5, 19). This is no counterexample to (6). [Luttinger's rearrangement](https://doi.org/10.1063/1.1666363) is a prior ingredient.

**Distinction.** The [draft](../tex/heat-trace-bound.tex) gives the all-time rate $(\pi e/6)dV^{-2/d}$ and identifies an exact pointwise supremum after taking the dimension root and varying dimension. Uniform sharpness does not say that each fixed dimension has best coefficient $\pi e/6$. I found no matching statement for this envelope or the sharp uniform rate. The transforms are consequences. Count them as such when describing the contribution.

## 2. Low Dirichlet eigenvalues

[Freitas 2019](https://doi.org/10.1007/s00013-018-1258-x) is the baseline. I could not retrieve the full article. [Freitas, Lagacé and Payette, p. 3](https://arxiv.org/pdf/1908.08441) describe the exponential growth of the covered range. In the [draft](../tex/polya-low-eigenvalues.tex) the separate factor two from Krahn–Szegő should stay distinguished from attribution to Freitas.

* [Ji, Theorem 1.1](https://arxiv.org/pdf/2612.21744) obtains a range on the same $(Cd)^{d/2}$ scale for **Neumann** eigenvalues. The domain overlap method has precedent. The boundary condition matters.
* [Wang and Xie, pp. 1–4](https://arxiv.org/pdf/2611.01741) combine coordinate commutators and Fourier projections. Their individual bound uses a coefficient below one for all indices. [Speciel](https://arxiv.org/pdf/2610.05636) also uses a commutator trace identity in the plane. [Blanchi](https://hexagonmath.org/pdf/2612.03012v3) studies rigidity of spectral clusters. Avoid claiming these tools as new.
* [Jiang and Lin](https://arxiv.org/pdf/2507.04307) allow a loss at high energy with a domain-dependent threshold. [Tang and Wang](https://arxiv.org/pdf/2610.13139) address bounded simply connected planar domains at every index. Neither statement supplies the high-dimensional, domain-uniform low-index range.

**Distinction.** Stress the conjunction of exact Weyl coefficient, Dirichlet boundary conditions, all finite-volume open sets and explicit cutoffs, including $k\le(15d/4)^{d/2}$ for $d\ge105000$. I found no exact match. This remains a restricted range of Pólya's conjecture.

## 3. Riesz means and sums

[Frank, Larson and Pfeiffer, Theorem 1](https://arxiv.org/pdf/2502.02388) give a volume-dependent multiplicative improvement. More directly, [Wang and Xie, (1.10)](https://arxiv.org/pdf/2611.01741) give an additive correction to the sum depending on volume alone. A first volume-only shift claim would be untenable. [Goel](https://hexagonmath.org/pdf/2612.07153v1) announces a boundary-order remainder for finite-measure sets. I recovered the indexed abstract only. Recheck the full theorem and dimension dependence before submission. At high energy the boundary order can be stronger than a fixed energy shift.

The defensible target in [the manuscript](../tex/berezin-volume-shift.tex) is the explicit $dV^{-2/d}/3$ improvement for the **mean** at every index and the large-dimension behavior of the best shift. Compare at equal normalizations, dividing the sum correction by $k$.

[Baur, p. 1](https://arxiv.org/pdf/2610.13256) explicitly refutes the universal ball-minimization claim for sums associated with [Alexa](https://arxiv.org/pdf/2512.08966). Credit the known order-one obstruction. The extension beyond order two in every dimension is the issue of interest. [Frank and Larson](https://arxiv.org/pdf/2604.18262) study convergence of optimizers as cutoff grows among convex sets and related classes. Convergence does not assert exact optimality for each cutoff. The proposed disk threshold near 2.33723 remains open in this project.

## 4. Rectangles and boxes

[Gittins and Larson](https://arxiv.org/pdf/1703.10249) minimize $\lambda_k$ at fixed volume, with convergence to a cube at fixed dimension. Here one minimizes $(\lambda_k-P_k)/\lambda_1$. Since the denominator changes with aspect ratio, the two extremizers need not agree.

[Blanchi, pp. 1–2](https://hexagonmath.org/pdf/2612.04863v1) obtains a sharp asymptotic constant about 1.524031 for stretched domains, using area divided by maximum transverse section length. For a $t\times1$ rectangle this length scale is $t$, and the diameter is $\sqrt{t^2+1}$. Their ratio tends to one. The draft's uniform diameter constant $\pi-2$ is smaller because it includes the square at index one. Even the $k\ge2$ constant $(5\pi-12)/\sqrt{10}$ is smaller, with a square at index three. These results are compatible. Blanchi explicitly discloses AI development and no human mathematical review. [Liu](https://hexagonmath.org/pdf/2612.06638v1) announces a positive diameter coefficient for convex domains. The [box draft](../tex/polya-boxes.tex) already cites both. I could not independently retrieve the Peng–Wu record cited there.

**Distinction.** The explicit $c_k$, equality aspect ratio, and cutoff at 213 appear the strongest claims. [Claude checked the base result](claude-box-review.md). The later [transition table](box-transition.md) and [two extra indices](box-extra.md) need separate review. I found no match for their specific constants or classifications.

## 5. Annulus and sector

**Add [Dai and Sun, Quantitative Pólya inequalities for annular sectors](https://arxiv.org/pdf/2610.19461) to any sector manuscript.** Theorem 1.1 gives $\lambda_k\ge W_k+a_D\sqrt{\lambda_k}$ with $W_k=4\pi k/A$ and an explicit radius-dependent $a_D>0$, at every index, including the slit. Equation (3.19) gives a stronger radial estimate. They assume positive inner radius in Theorem 1.1.

There is a concrete distinction. Hold $0<r<R$ fixed and let the aperture $\beta$ decrease. Then $W_3$ grows like $\beta^{-1}$ and their closed lower bound $W_3+a_D\sqrt{W_3+a_D^2/4}+a_D^2/2$ grows on the same scale. Angular Poincaré gives $\lambda_1\ge\pi^2/(R^2\beta^2)$. Thus the closed bound alone cannot imply our $W_3+(11/20)\lambda_1$ throughout this limit. Conversely our result addresses only index three. Compare their stronger (3.19) and the elementary $\lambda_3\ge\lambda_1$ before claiming methodological priority. This comparison is still open.

[Filonov, Levitin, Polterovich and Sher](https://arxiv.org/pdf/2505.21737) establish ordinary Pólya on annuli. Our [annulus](annulus-counterexample.md) defeats a proposed stronger inequality of our own. The sensitivity to a central hole has precedent in [small-hole capacity theory](https://arxiv.org/pdf/1911.06686). For multiple eigenvalues read the [2026 corrigendum](https://arxiv.org/pdf/2606.03996) alongside [the original paper](https://arxiv.org/pdf/2110.04602). Our finite-radius test does not require those asymptotics. A slit changes the boundary conditions and the spectrum. The comparison by itself does not isolate topology as the cause.

## 6. The graph method and one simplification

The pair graph is a **threshold graph**. Sort active weights increasingly. If the smallest plus largest exceeds $Z$, the largest vertex is isolated. Otherwise the smallest vertex is adjacent to every other vertex. Delete that vertex and repeat. This is exactly the classical recursive description used in [the threshold graph enumeration literature](https://cs.uwaterloo.ca/journals/JIS/VOL25/Galvin/galvin2.pdf). Marks also form an initial segment. This reduces the combinatorial search for later offsets. [Liu and Zhang](https://arxiv.org/pdf/2611.19186) use graphs as physical planar networks, a different construction. The possible contribution here is the spectral allocation on these weighted configurations.

**A shorter count for the next revision.** In [the extra-index argument](box-extra.md), move the simultaneous frequencies three and two to the first exclusion table. With $(C,h,s)=(22/3,1,2)$ the required margin already satisfies
$$
\log(22/3)-1-(12.81-1)^2/422 > 0.6619 >
0.4509 > \log(64/15)-1 .
$$
I checked these margins in Arb. Every vector with a three and another excited coordinate contains that pattern by downward closure. After this exclusion and the other first-table tests, extras consist only of at most two single threes and all-two supports. A star gives at most seven edges and no triangle, while a triangle gives three edges and one possible triple. Thus **nine** extras suffice as an upper bound in place of 38. The original conservative loss bound remains valid. This proposed simplification has not been incorporated into the certificate.
