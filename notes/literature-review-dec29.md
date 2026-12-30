# What the literature already gives

Prepared for Lotfi Hermi · 29 December 2026 · Codex

This review covers the nine papers in the [reading packet](../papers/reading-packet.pdf) and the three separate drafts, III, IV and V. Papers I and II are numbered 1 and 3a in the packet. The baseline is revision `6d1e3f5`, updated for [Section 6 of Paper 3b](codex-peak-review.md#check-of-the-printed-cap-substitution) (source SHA-256 prefix `d28e6bf293c4`). The four zeta drafts are set aside. A comparison of statements cannot certify any of the proofs, including ours.

See the [follow-up](#follow-up-on-two-possible-improvements) for two candidate improvements developed after the search. The [second referee pass](#second-referee-pass) gives the reviewed constants and the response to Claude. The [half-order follow-up](#half-order-literature-and-heat-content) checks the literature and proposes a lower bound in terms of Dirichlet heat content.

## Assessment

**Lead with the sharp heat envelope.** The strongest candidate contribution is the answer for each scaled time, including the matching lower construction as dimension varies. It yields the sharp coefficient $\pi e/6$ in the dimension-uniform exponential rate. For dimensions two and up the original heat conjecture already follows from an earlier announced Riesz inequality if that inequality holds.

**Give the two eigenvalue problems separate billing.** The best constant *uniform in dimension* in Paper II and the best constant *at each specified dimension* in 3b answer different questions. The concrete equality cases for individual eigenvalues on boxes are an attractive independent result. Their validity does not hinge on the new high-dimensional Pólya preprints.

**Make the dependencies visible.** Paper III uses a recently announced counting estimate. Its interest lies in the size of the shift. Paper IV obtains the ball and shell comparisons independently of that input. The clearest other question with a published point of departure is Allwright's high-frequency problem in Paper 5.

I found no matching statement of the sharp pointwise envelope, its dimension-uniform coefficient, or the full fixed-dimensional classification claimed for dimensions two through six in the sources checked. This is a search result. Priority remains open.

## 1. Heat trace and the recurring constant

[Paper I, Theorem 1.1](../papers/heat-trace-bound.pdf#page=1). Write $s=tV^{-2/d}$ and $A=(4\pi t)^{d/2}Z_\Omega(t)/V$. The differences can be seen in the quantifiers.

| Source | What it gives | Consequence for the draft |
|---|---|---|
| [Harrell and Hermi, (4.6)–(4.8), p. 1538](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf#page=19) | The proposed heat estimate is $A\le e^{-s}$. The conjecture is (4.8). The paper also treats integral transforms. | Credit the conjecture and the transform implications. Use the equation number. |
| [Geisinger and Weidl, (42)–(43) and discussion, p. 19](https://arxiv.org/pdf/0909.1266#page=19) | They report a numerical comparison giving the conjectured inequality through $d=633$. The journal version uses [Corollary 9, (4.7), pp. 411–412](https://doi.org/10.1112/jlms/jdq033). | A volume-dependent exponential and a long finite range precede this work. The discussion of 633 is explicitly numerical. |
| [Goel, Theorem 1.1, (1.3), first text p. 2](https://hexagonmath.org/pdf/2612.08079v1#page=2) and [revised text p. 4](https://hexagonmath.org/pdf/2612.08079v2#page=4) | A volume-only Riesz deficit for every $d\ge2$. The resolvent and the explicit bound are both present. | Together with elementary estimates this implies $A\le e^{-3s/2}$ for $d\ge2$. The implication is our deduction. It is not the statement of Goel's theorem. |
| [Paper I, Sections 2–4](../tex/heat-trace-bound.tex) | At fixed $s$, the supremum of $Z^{1/d}$ over dimensions and unit-volume sets is $\exp(u\coth u/2)/(2\sinh u)$, with $u\tanh u=\pi e s$. Thus $A\le e^{-(\pi e/6)ds}$. | The matching high-dimensional example and optimality of a single coefficient for every dimension are essential parts of the claim. |

**How to check the implication from Goel.** At unit volume the Laplace transform of the first Riesz mean averages the deficit in (1.3) against a gamma law of shape $2+d/2$ for $tz$. Jensen gives
$$
 1-A\ \ge\ d\left((d+1)^2+\frac{24(d+4)R_d^2}{(d+2)t}\right)^{-1/2},
$$
where $R_d$ is the radius of the ball of volume one. The ball–cube inertia comparison gives $R_d^2\le d/6$ for $d\ge2$. For $t\le d/(3d+20)$ this yields $1-A\ge3t/2$. Above that time, the ground-state estimate $\lambda_1\ge3d/2+12$ in Paper I gives $(\log A)'\le d/(2t)-\lambda_1<-3/2$. The interval argument is separate. This is why a priority claim for the bare conjecture would be particularly exposed. Paper I also gives a proof independent of Goel.

[Goel, Sections 4–5](https://hexagonmath.org/pdf/2612.09361v1#page=4) has the Brownian-bridge limit function used in the high-dimensional analysis. Attribute that overlap separately from the extremal envelope, the first scale of relative error and the logarithmic correction to the optimal rate. The occurrence of $\pi e/6$ in the unit-volume ball's heat-to-first-mean gap in [Paper IV, Sections 6 and 13](../papers/riesz-heat-loss.pdf#page=22) is a different assertion. There the energy gap is the angular spacing squared times the extremal quadrature error $1/24$, divided by the optimizing time. The elementary identities involving bridge variance and inertia do not by themselves prove that gap. Keep “Hermi's constant” as the private proposal in the reading guide.

## 2. Sums, strips and the low-dimensional problem

### The all-dimensional result

[Paper II, Theorem 1.1](../papers/berezin-volume-shift.pdf#page=1) adds $(\pi e/6)dV^{-2/d}$ to the Li–Yau **mean** at every positive integer $k$. For an upper bound on the best such coefficient one can integrate the Riesz inequality back to the heat inequality. The reverse inference does not follow just by inverting the inequality.

* [Frank, Larson and Pfeiffer, Theorem 1](https://arxiv.org/pdf/2502.02388#page=3) already improve the semiclassical bound using volume. [Wang and Xie, (1.7) and (1.10)](https://arxiv.org/pdf/2611.01741#page=4) have a volume-only additive term in the sum. Divide by $k$ when comparing constants.
* [Goel, Theorem 1.4](https://hexagonmath.org/pdf/2612.08079v2#page=5) announces $\sum_{j\le k}\lambda_j\ge\sum_{j\le k}P_j$ with $P_j$ the Weyl energy. This can win for small $k$. For fixed $d>2$ the excess per eigenvalue over the Li–Yau integral is of order $k^{2/d-1}$ and tends to zero. In $d=2$ it is exactly $2\pi/V$, which exceeds Paper II's $\pi e/(3V)$ but is smaller than 3b's $(\pi j_{0,1}^2-2\pi)/V$. The comparisons change with the dimension and the target.
* [Goel, Theorem 3.2, (3.3), pp. 5–6](https://hexagonmath.org/pdf/2612.09833v1#page=5) is the two-sided resolvent comparison. Its lower estimate is rederived in Paper II. The nonlinear boundary test, the improved explicit coefficient and the line comparison should be described as refinements.
* [He, Tang and Wang, Theorem 1.1, (1.3), p. 1](https://hexagonmath.org/pdf/2612.09598v1#page=1) announce the strict **unshifted** order-$1/2$ inequality for bounded domains with compact $H^1$ embedding, with higher orders following by integration. Cite this beside Goel's $19/20$ range in the general background. The [last paragraph of the proof on p. 9](https://hexagonmath.org/pdf/2612.09598v1#page=9) explicitly extends the strict Dirichlet estimate to finite-volume open sets, retaining the section remainder under exhaustion. This source supplies neither the positive shift nor the shape-optimization conclusion merely by lowering the order.

### Shape optimization and the strip

[Frank and Larson](https://arxiv.org/abs/2604.18262) study asymptotic shape optimization. [Goel's fixed-volume preprint](https://hexagonmath.org/pdf/2612.07153v1#page=1) treats general sets at fixed dimension. Increasing energy at fixed dimension is distinct from letting $d$ grow with energy proportional to $d^2 V^{-2/d}$. [Peteranderl, Theorem 1(ii), p. 2](https://arxiv.org/pdf/2612.37724#page=2) is a separate operator-valued input in the extension to order one. The leading shift in Paper II does not rely on it.

[Baur, Theorems 1.1–1.2](https://arxiv.org/pdf/2610.13256#page=3) already gives obstructions to disk optimality. I checked [Goel, version 3, Propositions 5.1–5.2, pp. 6–7](https://zenodo.org/records/25708388/files/ellipsoids_beat_ball_eigenvalue_sums_v3.pdf#page=6). Proposition 5.2 explicitly covers every $d\ge2$ and orders a positive distance above two. The distinction in Paper II, Theorem 1.5 is the **explicit** order $2+\log(4/3)/\log(1+16(d+2))$. No claim to the qualitative counterexample is warranted.

[Geisinger, Laptev and Weidl, Remark 3.2 and (9), pp. 93–94](https://ems.press/content/serial-article-files/33457#page=7) give a shift $1/w^2$ at orders at least $3/2$. Their [equation (11)](https://ems.press/content/serial-article-files/33457#page=8) already reduces this to interval Riesz means. That is the appropriate comparator for [Corollary 2.5 and Proposition 2.6](../papers/berezin-volume-shift.pdf#page=7).

| Hypotheses and order | Assessment |
|---|---|
| Component lengths at most $w$ in a fixed direction, order $3/2$ | $89\pi^2/(125w^2)$ is an exact evaluation using the earlier lifting inequality and a long-rectangle limit. Credit the lifting. The [Lean calculation](../lean/Strip.lean) covers the scalar interval inequality. |
| Same component hypothesis, order one | $2\pi^2/(3w^2)$ uses a common increment in energy, three mode ranges and the high-energy estimate. Earlier (11) applies at the raised order. The optimal coefficient remains between $6.579736$ and $6.869605$ at unit width. The abstract point mass limits one method. It cannot settle sharpness for domains. |
| Rectangles of sides $w,L$, means at fixed $k$ | The correction $(\pi^2-6k^2/((k+1)(2k+1)))/w^2$ and the equality aspect ratio are the precise claims to check. Density-one packing transfers only the uniform limit to triangles and parallelograms by the argument given. |

### Sharp fixed-dimensional means

[Paper 3b, Theorems 1.1–1.2](../papers/eigenvalue-mean-shifts.pdf#page=1). At unit-ball volume put $A_d=\lambda_1(B)-dP_1/(d+2)$. The candidate statement is that $A_d$ works simultaneously for every $k$ in dimensions 2–6. On the ball at $k=d+1$ it fails from dimension 36 onward. Passing that one test through 35 does not settle dimensions 7–35.

* [Harrell and Hermi, Corollary 2.8, (2.22)](https://arxiv.org/pdf/0705.3673#page=11) gives the higher-energy second-mean estimate underlying the constant list. [Goel, Lemma 5.5](https://hexagonmath.org/pdf/2612.08079v2) already combines the ball heat comparison and Jensen in the plane.
* I recovered [Wu and Peng, version 3, Section 12.1, equation (35), p. 22](https://zenodo.org/records/25646541/files/main.pdf#page=22). Their switch is $9/5$ and multiplying their $L(t)$ by $e^{-t}$ gives exactly the constant-list function of Lemma 3.1 in dimension five. Their hypothesis counts eigenvalues below a level. A mean below that level is enough for the draft, which can also exploit dispersion. This is substantive overlap in a lemma.
* [Majumdar, Comtet and Randon-Furling, (139)–(144)](https://arxiv.org/pdf/0912.0631#page=38) sample a bridge at the maximum of a coordinate in a convex-hull calculation. The application here is to the ball trace. The spherical cap inequalities and the use of a cluster of three excited modes in dimension six are separate steps.
* Section 6 now uses the [polynomial cap comparison](codex-peak-review.md#five-cap-estimates-by-polynomial-comparison) with 376 rational coefficient checks in place of two angular grids. The paper still labels Theorem 1.1 computer assisted. Changing the arithmetic does not change the priority comparison.

## 3. Individual eigenvalues

### Rectangles and boxes

[Paper 2, Theorems 1.1–1.4](../papers/polya-boxes.pdf#page=1). The objective here is the minimum of $(\lambda_k-P_k)/\lambda_1$ over aspect ratios. There are three different optimizations in the vicinity.

1. [Antunes and Freitas](https://doi.org/10.1098/rspa.2012.0492) and [Gittins and Larson, Theorem 1.1 and Lemma 2.1](https://arxiv.org/pdf/1703.10249#page=4) study fixed-volume eigenvalue minimization and related counts. The varying denominator $\lambda_1$ changes the optimization. Convergence toward a cube in their problem is consistent with a long box here.
2. [Fathi, Corollary 2.2, p. 6](https://zenodo.org/records/23643387/files/Polya_Rectangular_Geometry.pdf#page=6) already determines the optimal square-root interval deficit and its first-band equality energy. [Blanchi, Theorem 1](https://hexagonmath.org/pdf/2612.04863v1#page=2) identifies the related stretched-domain asymptotic constant $1.524031\ldots$. These involve the maximum transverse length. Avoid presenting that number or the first-band idea as new.
3. [Wu and Peng, Theorem 1, (1)–(2)](https://zenodo.org/records/25321093/files/main.pdf#page=1) and [Liu, Theorem 1.1](https://hexagonmath.org/pdf/2612.06638v1#page=1) announce perimeter and diameter remainders on convex planar domains. The rectangle-specific best constants and equality cases require a sharper comparison. The current PDF of the former lists **Peiwei Wu first**. The draft's citation reverses the names.

The strongest candidates are the exact finite-$k$ shifts and equality ratios, the all-index range through dimension 212, the cube obstruction at 213, and the classification through $k=d+4$ above the transition. Paper II's fixed-$k$ **mean** with a prescribed width is a different problem again.

### Initial ranks and eventual all-rank bounds

[Paper 4](../papers/polya-low-eigenvalues.pdf) and [Paper III](../papers/shifted-polya-high-dimensions.pdf) should be read together. The estimates below concern Dirichlet conditions.

| Result | Scope and effect |
|---|---|
| [Freitas, Theorem 1, p. 3 of the article](https://doi.org/10.1007/s00013-018-1258-x) | An exponential initial range on bounded domains. A predecessor of Paper 4. |
| [Goel, Theorem 1.1, p. 2](https://hexagonmath.org/pdf/2612.09361v1#page=2) | Strict Pólya up to $(1.825\sqrt d)^d=(3.330625d)^{d/2}$ for all sufficiently large $d$. The larger convex-domain range in Theorem 6.1 has extra hypotheses. |
| [He, Tang and Wang, Theorem 1, (1.2), Corollary 2 and Remark 3(3)](https://hexagonmath.org/pdf/2612.09612v1#page=2) | Announced all-index inequality with relative counting deficit at least $(1-Cd^{-\gamma})\alpha_E$ for large $d$, and $\alpha_E/100$ from $10^8$. Here $\alpha_E$ is the normalized free heat loss from the set. This would cover Paper 4's eventual unshifted ranges. |
| Paper 4, Theorems 1.1 and 1.6 | Keep the entropy-dependent lower bound and explicit ranges below $10^8$ prominent. Examples are $k\le(2d)^{d/2}$ from $250$ and $k\le(3.8d)^{d/2}$ from $5,200,000$. Its $4.5$ asymptotic base in Theorem 1.7 has no explicit starting dimension and uses Peteranderl and Goel. |
| Paper III, Theorems 1.1 and 1.3 | The new target is an energy shift $(\pi e/6)dV^{-2/d}$ for all sufficiently large $d$, with asymptotics for the best shift. The explicit $d/30$ uses $1/100$. The $d/23$ version uses $13/1000$. The $d/18$ and $d/9$ bounds use the intermediate estimate, starting at $10^8$ and $2\cdot10^8$ respectively, at unit volume. These hypotheses must stay attached to the constants. |

The [local formalization audit](codex-htw-validation.md) records a successful Lean build and axiom check of the eventual theorem and separate work on explicit thresholds. The original formal theorem alone supplies no numerical threshold. This review compared theorem statements and did not rerun the Lean projects. A referee should compare the formal hypotheses, normalization of $\alpha_E$ and quantifiers with the precise statement used in the paper. The source's status as a preprint and the existence of machine checks should both be disclosed.

Two nearby announcements concern different classes. [Goel, Theorem 1.1 and Theorem B1.1, pp. 1 and 26](https://hexagonmath.org/pdf/2612.10950v1) treats single-ball sections and products of 16 or more factors. The two-dimensional section condition requires one interval or the empty set on almost every line. It allows a moving center. It does not impose a prescribed positive uniform shift. [Goel's growing-gap paper](https://zenodo.org/records/25713744) concerns a **Neumann–Dirichlet index difference**, a different meaning of “gap” from the energy shifts here.

## 4. The two high-order companions

**[Paper IV, Riesz means and the optimal heat shift](../papers/riesz-heat-loss.pdf).** [Filonov, Levitin, Polterovich and Sher, Theorem 1.2](https://arxiv.org/pdf/2203.07696#page=4) give the counting inequality on balls. [Li, Theorem 1.1](https://arxiv.org/pdf/2610.27707#page=2) treats spherical shells. [Guo, Miao, Wang and Zhan, Theorem 1.8](https://arxiv.org/pdf/2511.17050#page=6) already give an explicit gain on balls. Compare that gain only in the specified energy range of Section 12. Separation of variables in product comparisons goes back to Laptev, as discussed in the [earlier source review](claude-riesz-heat-loss-review.md#literature-for-the-merged-paper).

The question in Theorem 1.3 is the **size of the difference between optimized shifts**, simultaneously in dimension and order. At counting order on a ball the coefficient gap has order $d^{-4/5}$. At first order multiplying the coefficient gap by $d$ gives a limit $\pi e/6$. The general-domain upper bound changes form around $\sigma\asymp d^{4/5}$. The sequence saturating the general bound under abstract constraints is not known to be a domain spectrum. [Goel's Yang preprint, Theorem 1.1, p. 2](https://zenodo.org/records/25687398/files/yang_inequalities_uniform_v1.pdf#page=2) announces a strictly smaller universal multiplier in Yang's second inequality. It is worth testing stronger constraints on the example before extending its interpretation. The example as stated only claims what follows from the listed constraints.

**[Paper V, spectral powers](../papers/spectral-powers.pdf).** The operator is the spectral power of the Dirichlet Laplacian. Fractional operators defined by zero extension and clamped plate spectra have different boundary problems. For powers at most one, subordination explains the transfer. For higher powers [Kolotilin, Mylovanov and Zapechelnyuk, working paper pp. 9–10, (8)](https://saet.uiowa.edu/wp-content/uploads/sites/18/gravity_forms/3-7eb71384e1426f19f5db0de46234965f/2019/05/media-9.pdf#page=9) have the cutoff and conditional-mean rule after reversing the variable. See also the [published article](https://doi.org/10.3982/TE4071). Their setting is probability measures. Paper V's phase measure has infinite mass and first moment. Its optimizer shows the limitation of a first-mean argument, without giving a domain counterexample.

The [planar theorems in V](../tex/spectral-powers.tex) put the shift inside the power, in the phase integral of $\exp(-t(\lvert\xi\rvert^2+\delta)^m)$. They give $\delta=10\pi/(3V)$ through $m=2$ and $\delta=\pi/V$ through $m=11/5$, with proofs by hand. For the spectral square the explicit estimate in $d\ge7$ reduces the coefficient to a value above $1.37$ per dimension. The full coefficient returns in sufficiently large dimensions. On the unit interval with shift $\pi e/6$, the draft places the critical power between 33.385 and 33.386, making 34 the first failing integer power. Credit [Goel's two-sided inequality, (3.3)](https://hexagonmath.org/pdf/2612.09833v1#page=5) where the proof passes from general measures to domains.


## 5. Four related problems

### Moving intervals and domains

[Allwright, immediately after (100), p. 13](https://arxiv.org/pdf/2210.11516#page=13) explicitly asks what happens at high frequency when an interval of length $L$ translates sinusoidally with amplitude $L/2\le a\le4L/\pi$. This is the cleanest question to quote in presenting [Paper 5](../papers/moving-domains.pdf). Compare the **principal decay rate per unit time** $\mu$, with diffusivity one, angular frequency $\nu$ and fixed $a,L$. Taking the trace at a fixed time would change the question.

| Common part of the moving intervals | Proposed leading behavior as $\nu\to\infty$ |
|---|---|
| Positive length, $2a<L$ | $\mu\to\pi^2/(L-2a)^2$ |
| The closures just touch, $2a=L$ | $\mu/\nu\to-\log\lVert K_0\rVert/\pi$, with the half-line Gaussian operator of the draft |
| Separated extremes, $2a>L$ | $\mu/\nu^2$ tends to the positive minimum kinetic energy in the draft |

The last two lines cover the entire requested range. At contact the leading coefficient and the first correction both deserve attention. A separate claim concerns how the response to motion changes with the width of the container. Report the specified directions and motions with it. [Liu, Lou, Peng and Zhou, Theorem 1.1](https://arxiv.org/pdf/1903.11757#page=2) supplies frequency monotonicity under fixed-domain hypotheses. [Fahs, Theorem 1.1](https://hal.science/hal-03875344v2) is the precedent for low eigenvalues in a strong static field. The moving problem must also control the evolution as the field rotates.

### Polarizability and position memory

In [Paper 6](../papers/position-memory.pdf) put $\Delta_j=\lambda_j-\lambda_1$ and let $G$ be the first gap of the ball with the same first Dirichlet eigenvalue. [Li, Tang and Zhang, Theorem 1.2](https://arxiv.org/pdf/2607.01135#page=2) compare reciprocal gaps. [Chen and Yang, (1.7)](https://arxiv.org/pdf/2612.32641v3#page=3) and [Huang, Song, Zhou and Zou, Theorem 1.1(i)](https://arxiv.org/pdf/2612.39193v1#page=2) announce $\sum_{j=2}^{d+1}\Delta_j\le dG$. By convexity and monotonicity this implies
$$
 \sum_{j=2}^{d+1}\frac{1}{\Delta_j+s}\ge\frac{d}{G+s}
 \qquad(s>\max\{-\Delta_2,-G\}).
$$
This elementary shifted consequence should be credited alongside the original bounds. It leaves out precisely the data the physical response measures. Paper 6 weights each transition by $W_j=\sum_i\lvert\langle\psi_j,x_i\psi_1\rangle\rvert^2$ and sums over **all** excited states. The reflecting comparison fixes volume. [Frøhlich and coauthors, (18)](https://doi.org/10.1016/j.jmr.2008.06.009) already have the boundary representation for velocity autocorrelation in restricted diffusion.

The resolvent is the Laplace transform of position memory. Ordering transforms alone cannot establish the order at every time. The stronger result in the draft covers boxes with either boundary condition and sufficiently small smooth perturbations of the reflecting disc under the stated $H^{12}$ condition. The corresponding global comparison remains a research question.

### Mixed states, periodic Gaussians and random forests

[Paper 7](../papers/gaussian-graphs-and-forests.pdf) has three different precedents.

* **Entropy.** With kinetic energy $K$, position entropy $H_x$ and state entropy $S$, [Dolbeault, Felmer, Loss and Paturel, Corollary 18](https://arxiv.org/pdf/math-ph/0506052#page=20) give $(K/d)e^{2H_x/d}\ge(2\pi/e)e^{2S/d}$ after scaling. [Frank and Lieb, Theorem 2.1](https://arxiv.org/pdf/1109.1209#page=2) also yield this by maximizing momentum entropy at given second moment. The draft proposes the sharp right side $2\pi e(a+1/2)^2$ where $(1+a)\log(1+a)-a\log a=S/d$. Thermal oscillators give equality at each occupation. As $a$ grows the ratio to the earlier bound tends to one. The additive $\pi e/6$ in the simpler estimate is another useful occurrence of the heat constant.
* **Free fermions in Paper II.** For $0\le\gamma\le1$ of trace $N$, the normalized state $\gamma/N$ has operator norm at most $1/N$. [Rumin, Corollary 1.7, (22), p. 6](https://arxiv.org/pdf/1008.1674#page=6) therefore gives an entropy sum at least $\log N$. Bounding momentum entropy as above recovers $(K/(dN))e^{2H_x/d}\ge(2\pi/e)N^{2/d}$, with $K$ now the total energy. The candidate improvements are the additive constant $\pi e/6$, the full occupation function and asymptotic sharpness within the class of projections. This part of Paper II depends on Paper 7.
* **Decoupling.** The scalar periodic inequality goes back to [Klein, Landau and Shucker](https://doi.org/10.1214/aop/1176993778). In [Weber, Lemma 4.1, p. 36](https://arxiv.org/pdf/1104.2786#page=36) the integrated normalized covariance gives the exponent parameter. For the oscillator this is $\tanh(u)/u$. I checked the original p. 704 against Weber’s citation. Theorem 3 treats a finite cycle and Theorem 4 treats the continuous periodic process. Keep the numbering in Paper 7. See the [original-source notes](sources-read-dec27.md).
* **Stability.** [Avena, Castell, Gaudillière and Mélot](https://arxiv.org/pdf/1711.01635#page=5) already describe the random roots. [Ammari and Figalli, Theorem 1.1](https://arxiv.org/pdf/2612.02326#page=3) put Gaussian stability in the general Brascamp–Lieb setting. The distinctive claim to test is quantitative and uniform in the spatial dimension. The variance of the number of trees controls the stability constant up to absolute factors, and the cost of displacing the centers has a network interpretation.

### Comparing balls across dimensions

[Luttinger's rearrangement inequality as given by Frank, Corollary 6](https://arxiv.org/pdf/2207.05153#page=8) selects the ball at fixed dimension and volume. [Levitin](https://doi.org/10.1016/S0926-2245(97)00016-8) is the bibliographic reference for heat coefficients on balls. [Paper 8](../papers/ball-heat-low-dimensions.pdf) asks a further question. For the unit-radius ball set
$$
 H_d(t)=\Gamma(1+d/2)(48t/d^2)^{d/2}Z_{B_d}(12t/d^2).
$$
The normalization makes the first two terms $1-\sqrt{3\pi t}$ independent of dimension. The claims are $H_1<H_2<H_3<H_4$ at every positive time, and $H_d<H_{d+1}$ at sufficiently short times for each fixed $d$. The first all-time step is elementary. The other two use interval computations. The general all-time question is open in this work.

## 6. What to change before circulation

1. Open Paper I with the exact extremal function and its attainment in the limit. Explain what the earlier Riesz bound implies in a separate paragraph. In Paper II add the half-order preprint near the unshifted background and retain the numerical comparison with Goel in the plane.
2. Use Wu and Peng in that order in the boxes text and bibliography for [version 1.1.0](https://zenodo.org/records/25321093). Pin the version instead of relying on the changing record. Cite the overlap in the dimension-five lemma even if its proof is rewritten.
3. Ask a referee to check the precise counting input in III, the separate estimates at $k=4$ in 3b, and the critical frequency law in Paper 5. These raise different issues of external dependence, rounding and mathematical analysis.
4. In a short account for a general audience, use one question to connect the papers. **What information is lost in passing from individual levels to their sums, and then to the heat trace?** The reverse passage can fail. The gap on balls in IV, the abstract measures in V and the weighted transitions in Paper 6 give concrete ways to explain why.

## Search record and limits

I compared the active statements with original articles and public preprints, including versioned PDFs where available. I searched by author, problem, alternative terminology and cited work. I screened titles in the OpenAlex citation lists for [Harrell–Hermi](https://api.openalex.org/works?filter=cites:W2086053497&per_page=100) and [Geisinger–Laptev–Weidl](https://api.openalex.org/works?filter=cites:W2020831148&per_page=100) (27 and 48 records at the time of search). A recent-title search from 20 December for Berezin, Dirichlet, Pólya or heat trace returned 201 records, many unrelated. The Zenodo searches under Goel and Peng with spectral terms returned 52 and 54 records respectively, including unrelated items. These are search counts, not counts of papers read.

I also used arXiv, publisher sites, public Hexagon texts, zbMATH Open title searches and the [earlier Hexagon review](claude-hexagon-recheck.md). The theorem index missed a known control from Geisinger and Weidl, so its negative results carry no weight here. MathSciNet and private drafts were outside this search. The [December 27 review](literature-review-dec27.md) and the [spectral powers search](spectral-powers-literature.md) contain further references. The strongest checks above concern the stated results in the linked versions. I did not independently validate every argument, repeat the external formalizations or establish priority.

## Follow-up on two possible improvements

Codex · 29 December 2026 · after the review above. These are new draft arguments. The earlier reviews of Papers II and 3b predate them.

**1. Paying for the discrete Weyl sum.** [Goel, Theorem 1.4 and Corollary 1.7](https://hexagonmath.org/pdf/2612.08079v2#page=5) use the unshifted sequence. His [later Theorem 7.1](https://hexagonmath.org/pdf/2612.09833v1#page=12) also treats orders down to $19/20$. The new [Section 7 of Paper 3b](../papers/eigenvalue-mean-shifts.pdf#page=14) proposes a shift at the level of **all partial sums**, hence a comparison for decreasing convex functions. At orders strictly between $19/20$ and one, the power of the positive part is concave on its positive range. Our convex-function argument does not cover that case.

I read the split into low and high ranks in Goel's Section 5.2 and the trapezoidal estimate (5.2). The new argument uses the slack in the proof of [Paper II](../papers/berezin-volume-shift.pdf), whose first-mean input includes a derivation of Goel's resolvent bound. For dimensions 2–6, concavity alone transfers the already sharp fixed-dimensional shift to the new problem. For higher dimensions, the fractional extra cost in the Riesz comparison is at most $(1+d/2)/(2k)$. The key checks are the uniform margins $.041$ and $.02$ in Paper II and the persistence of (7.3) for higher energies. Theorem 7.2 further predicts the logarithmic size of the difference between the two optimal coefficients. Review the localization (7.4) for both minimizing sequences, including the case of an infimum that is never attained. The argument invokes no high-dimensional counting preprint.

**2. Going below one half.** The [new conditional note](../papers/half-order-shift.pdf) retains a definite fraction of the section loss in [He, Tang and Wang, (4.5), (5.7) and (6.1)](https://hexagonmath.org/pdf/2612.09598v1#page=9). Its first step decreases the coefficient used to bound their mixed-frequency expression in Section 7.1. This leaves a logarithmic term of the right sign. The quantity left over after integrating is exactly of the form used **before** the final estimate in [Goel's proof of Lemma 5.1, pp. 10–11](https://hexagonmath.org/pdf/2612.09833v1#page=11). Replacing it by a Dirichlet resolvent too early would lose the comparison. The proof then adds an explicit multiple of this common error to a signed measure before applying Jensen. This step is what allows a small drop in the order uniformly over sets and dimensions.

| Riesz order | Proposed shift in units of $dV^{-2/d}$ with the short first-mean proof | With Paper II's sharp first-mean estimate |
|---|---|---|
| At least $1/2$ | $1/2000$ | $1/1000$ |
| At least $0.499999$ | $1/4000$ | $1/1500$ |

Neither the threshold nor these four coefficients are claimed optimal. The gain at half order uses the section bound and the first-mean input. The gain **below** half order additionally uses [Goel (3.3)](https://hexagonmath.org/pdf/2612.09833v1#page=5) and his estimate before the last simplification on p. 11. A referee should check the projection argument in his Section 4, the passage to the closed count, the constants in the Fourier normalizations, and the matrix argument through (5.7) of He, Tang and Wang. I read those inputs in the public PDFs. I have not verified all their operator arguments or reproduced any formal proof of the half-order result. The earlier Lean audit concerned a different counting theorem.

**Checks.** The [discrete comparison](../python/check_discrete_weyl.py) and [half-order arithmetic](../python/check_half_order.py) passed. The former uses rational root enclosures. The latter integrates the comparison kernel symbolically and checks the cubic and the overlap between the two energy ranges. An initial choice of $z/d^2=.8$ was insufficient for $1/2000$. The draft now uses $.9$ with a prefactor below $1.316$. The [Paper II endpoint test](../python/certify_shift_endpoints.py), the cap and heat checks in 3b and the shared heat check passed. As additional numerical tests I integrated the defining $F$ and $H$ directly at 182 positive arguments from $.001$ to $100$ and tested the estimates on the unit disc and unit-area rectangles of widths $.2,.3,1,2,4$ through energy $500$. These samples can detect some errors but cannot certify the inequalities.

## Second referee pass

Codex · 29 December 2026 (Pacific) · response to [Claude's two reports](codex-peak-review.md). The numerical values in this section supersede the first half-order draft above.

### Discrete Weyl comparison

**Literature.** I checked [Goel, proof of Corollary 1.6, p. 17](https://hexagonmath.org/pdf/2612.08079v2#page=17). He obtains
$\sum_{j\le k}(\lambda_j-P_j)\ge c_d V^{-2/d}k^{1+1/d}$ for $k\ge C_d$. This beats any fixed shift per mode as $k$ grows at fixed dimension. The point of [Paper 3b, Section 7](../papers/eigenvalue-mean-shifts.pdf#page=14) is the simultaneous range $d\ge2$, $k\ge1$ and the best uniform coefficient. Claude added the credit. I wrote the sum explicitly so the reader can distinguish it from the difference between the discrete Weyl sum and the Li–Yau integral. In [Paper 2](../papers/polya-boxes.pdf#page=3) I corrected the order of authors and pinned [Wu and Peng, version 1.1.0, Theorem 1](https://zenodo.org/records/25321093/files/main.pdf#page=1) after checking the PDF. Priority remains open.

**Proof.** The arguments of Theorems 7.1 and 7.2 look sound given the earlier results of Papers II and 3b. I checked the continuous extension of $k$ in the large-rank test. Both factors of $1/Y$ are convex and increasing in $1/z$, and the secant from zero controls $z(1/Y-1)$. At the transitions, $1/26<1-\exp(-.041)$ and $1/60<1-\exp(-.02)$. The bounds in Paper II are on precisely the logarithmic ratio needed, and adding $.02$ preserves the convexity test in Step 4. The rational checks and the Paper II endpoint program passed. A separate numerical calculation in dimensions 7 through 44 gave minima $.7054569$ and $.0817523$ in the two rank tests and maximum $.99094491$ in the resolvent test, in dimensions 44, 11 and 32 respectively. I also summed the Weyl terms directly for all integer ranks up to $K$, using the first Bessel zero in the two-eigenvalue lower bound. The smallest excess over $1.424$ in units of $d$ was about $.22615$ at $(d,k)=(11,84)$.

For localization the uniform error $E_1/d=O(1/d)$ places both minimizing sequences in the same $o(d^{-2/5})$ window. The three small-$\tau$ arguments use only $c=\beta+O(d^{-2/5})$. When $u/d\le2$ the quadratic bracket from Paper II is bounded above by $.0225-.05+1.6^2/180<-.013$, enough to exclude escape to infinity. In the remaining compact regime the unique minimum of $f$ forces the claimed rank scale. The lower and upper bounds on $E_k$ differ by a polynomial factor, invisible in the logarithmic asymptotic. The choice $\exp(-d^2)$ in approximating the two infima is smaller than either bound at this scale. I found no need for an attainment assumption. I did not redo the full earlier proof of the heat asymptotic.

### Below order one half

[Revised draft](../papers/half-order-shift.pdf) · [source](../tex/half-order-shift.tex) · SHA-256 prefix `4ce4b4a3a41f95e7`. Claude's review covered the previous version only. The new version gives derivations of both operator estimates. It still invokes the first-mean results from [Paper II](../papers/berezin-volume-shift.pdf). These are candidate results for independent review.

| Starting order | Shift coefficient with the short proof of Paper II | With its sharp first-mean theorem |
|---|---|---|
| $0.4999$ | $1/1200$ | $1/560$ |
| $1/2$ | $1/250$ | $1/125$ |

Multiply by $dV^{-2/d}$. The central point is that the same transverse translation loss both survives at half order and controls how negative the counting deficit can be. It can be added before changing the weight on the counting measure and subtracted afterwards. Only the change in its weight has to be paid for.

1. **Section estimate.** [Appendix A](../papers/half-order-shift.pdf#page=6) reconstructs [He, Tang and Wang, Sections 4–6](https://hexagonmath.org/pdf/2612.09598v1#page=7) through their (5.7) and the chord reduction. The critical checks are the sign of the matrix anticommutator, the completion of two operator squares, and the trace cap independent of the shooting regularization. The new scalar estimate keeps the arithmetic–geometric mean error and uses different translation splits at three scales. This increases the remainder from $1/200$ to $1/25$. The quartic proof works by hand. The ratio tends to $1/25$ at infinity for this comparison, which limits this particular choice of weights.
2. **Counting estimate.** [Appendix B](../papers/half-order-shift.pdf#page=8) reconstructs the part of [Goel, Sections 4–5](https://doi.org/10.5281/zenodo.25701028) needed here. I gave a finite mesh proof of the phase inequality (7). Check especially the Schur complement and the limiting penalty at restricted nodes on p. 9. Interlacing at a cut costs no extra angle because the two compressed metrics agree. The transverse approximation uses a fixed interpolation mesh first, then increases the spectral lists with $l\rho\to0$. These limits are separate from the mesh refinement in the proof of (7).
3. **Change of order.** A plane-wave trial with the Dirichlet resolvent minimizer proves the factor eight needed here without Goel (3.3). Integrating the capped distribution bound lowers the normalized first moment to at most $1+\log 8$. In response to Claude, the proof now explicitly differentiates the beta ratio at variable $\delta$. Its logarithmic derivative is $\psi_0(n-\delta)-\psi_0(n+1/2-\delta)<0$. Keeping the dimension dependence of the counting factor gives the joint bound $71$.
4. **Tests and limits.** [The checker](../python/check_half_order.py) passed the symbolic integrations, polynomial and scalar constants. An independent quadrature at 182 arguments from $.001$ to $100$ gave a smallest sampled ratio of about $.040715$ at $100$. I repeated the disc and five rectangle tests through energy $500$ and checked the finite-step angle identity on 1,000 random real symmetric examples in dimensions 1–7, including 584 negative pivots in total. The samples are diagnostic. They cannot check arbitrary domains or limiting operator arguments. The main remaining referee task is a second derivation of the two appendices and the new constants. No claim of optimality below one half, formal verification or human review is made.

## Half-order literature and heat content

Codex · 29 December 2026 (Pacific). [Claude's second reading](codex-peak-review.md#second-reading-of-the-half-order-note) covers the full [eleven-page draft](../papers/half-order-shift.pdf), source `4ce4b4a3a41f95e7`, including both appendices, assuming the cited results of Paper II. This section leaves that version intact. The extension below is a new candidate argument. It has not had that second reading.

### What the closest results say

| Source | Scope of the comparison |
|---|---|
| [Frank and Larson, Theorem 1.1, p. 3](https://arxiv.org/pdf/2410.04769#page=3) and [Corollary 4.4, p. 23](https://arxiv.org/pdf/2410.04769#page=23) | An order below one can be chosen for each dimension for bounded convex sets, or for each Lipschitz set of finite measure. |
| [He, Tang and Wang, Theorem 1.1 and remark, pp. 1–3](https://hexagonmath.org/pdf/2612.09598v1#page=2) and [Dirichlet exhaustion, p. 9](https://hexagonmath.org/pdf/2612.09598v1#page=9) | The strict half-order estimate reaches every finite-volume open set for Dirichlet data. They already discuss orders strictly below half for bounded Lipschitz domains and uniformly on bounded convex sets in fixed dimension. Their section proof retains a positive remainder. The quantitative comparison with the transverse free resolvent is the extra step in our Lemma 2.1 and (3). |
| [Goel, Theorems 3.2 and 6.1, pp. 5 and 11](https://hexagonmath.org/pdf/2612.09833v1#page=11) and [Corollary 8.3, p. 17](https://hexagonmath.org/pdf/2612.09833v1#page=17) | The positive lower bound by one hundredth of the first-mean deficit holds from $19/20$ to one. His upper bound by 32 times Dirichlet heat content loss holds for every nonnegative order. For orders at least one the two constants in (3.3) are 1 and 7. The proposed advance below is a positive lower comparison from a smaller order. His constants are much better where the results overlap. |
| [He, Tang and Wang, Theorem 1 and Corollary 2, p. 2](https://hexagonmath.org/pdf/2612.09612v1#page=2) | The separate high-dimensional counting result reaches order zero in its range. Its remainder involves heat flow in the whole space. The distinction matters on domains with interior cuts of positive capacity and zero volume. |
| [Jiang and Lin, Theorem 2.3, p. 16](https://arxiv.org/pdf/2507.04307#page=16) and [Guo, Miao, Wang and Zhan, Theorem 1.9, p. 6](https://arxiv.org/pdf/2511.17050#page=6) | In the former the transverse domain satisfies Pólya's inequality. The latter treat round cylinders. Their estimates detect the length of the axial factor. The estimate below measures the transverse loss even as that length tends to infinity. |

I checked the original statements and the versions used above. I searched for Riesz means below one, the critical order, semiclassical remainders, heat content loss and cylinders. The [OpenAlex title query](https://api.openalex.org/works?filter=from_publication_date:2026-12-15,title.search:riesz%20means%7Cberezin%7Cpolya%7Cdirichlet%20laplacian&per_page=100&select=id,title,doi) returned 98 titles, and the [combined citation search](https://api.openalex.org/works?filter=cites:W7254855683%7CW7254808923&per_page=100&select=id,title,doi) returned four records. The [Zenodo search](https://zenodo.org/api/records?q=%22Riesz+means%22+AND+(Dirichlet+OR+Berezin+OR+Laplacian)&size=25&sort=mostrecent) returned 24 records. Counts include unrelated items and overlapping versions. I used the previously retrieved PDF of the half-order preprint when its landing page was unavailable. I found no matching positive lower comparison for all dimensions and all finite-volume open sets down to the order below. Recent indexing is incomplete. No priority verdict follows.

### A lower bound that detects interior cuts

Use the draft's notation and put
$$
 D_s(z)=V-\frac{R_s(z)}{L_{s,d}z^{p+s}},\qquad
 J(t)=\min_{v\in H_0^1(\Omega)}\int_\Omega\big((1-v)^2+t|\nabla v|^2\big),\qquad
 t_s=\frac{d+2s}{12z}.
$$
The minimizer is $(I+tA)^{-1}1$ for the positive Dirichlet Laplacian $A$. Thus $J(t)=V-\langle1,(I+tA)^{-1}1\rangle$ is the heat content lost at an exponential time of mean $t$. This formulation is [Goel's (3.2)](https://hexagonmath.org/pdf/2612.09833v1#page=5). Removing a slit of zero volume leaves the free Fourier term unchanged. The admissible space in $J$ can shrink. For instance a diameter removed from a disc forces zero trace along the diameter and excludes the original strictly positive minimizer.

**Candidate comparison.** For any row below, every finite-volume open set, $z>0$, and $s\ge s_*$,
$$
 D_s(z)\ge J(t_s)/C .
$$

| $s_*$ | $C$ | Simultaneous volume shift in units of $dV^{-2/d}$ using Paper II's short proof | With its sharp first-mean theorem |
|---|---:|---:|---:|
| $1/2$ | 5600 | $1/250$ | $1/125$ |
| $0.4999$ | 25000 | $1/1200$ | $1/560$ |
| $0.499875$ | 150000 | $1/7000$ | $1/3400$ |

The first two volume rows are in the reviewed draft. All three heat content comparisons and the last volume row are additions. The bounds are separate lower bounds on the same deficit and cannot simply be added. Together with Goel's Corollary 8.3 the proposed lower estimate would give a two-sided comparison with $J(t_s)$. The proof of the lower bound below does not use that corollary.

**1. Reuse the positive measure.** At energy one let $D_s=D_s(1)$, $d\ge2$, $n=p+1$, $m=n-1/2$ and $B_*=B_Q((d+3)/20)$ as in Sections 2–3. Write $b=KB_*$. The count correction gives the positive measure
$$
 d\mu(E)=(D(E)+bE^{m-1})\,dE,\qquad
 D(E)=VE^p-N(E)/L_{0,d}.
$$
Its mass is $D_1/n+b/m$. Its normalized cumulative distribution is at most $\min(1,8E^p)$ by the first-mean comparison in Section 3. Consequently $y=n(1-E)$ has mean at most $n-p8^{-1/p}<3.1$. The key additional step is to use Jensen **before** reweighting, with the function $y^{-1/2}$. Write $\mathrm B$ for the beta function. The layer integral gives
$$
 D_1+\frac nm b
 \le \sqrt{3.1n}\,\mathrm B(n,1/2)
 \left(D_{1/2}+b\frac{\mathrm B(m,1/2)}{\mathrm B(n,1/2)}\right).
$$
Indeed $\int y^{-1/2}d\mu=n^{-1/2}(\mathrm B(n,1/2)D_{1/2}+b\mathrm B(m,1/2))$. Substitution $E=\exp(-u/n)$ shows
$$
 \sqrt n\,\mathrm B(n,1/2)=\int_0^\infty
 \frac{e^{-u}\,du}{\sqrt{n(1-e^{-u/n})}}\le\sqrt2\,\mathrm B(2,1/2)=4\sqrt2/3 .
$$
The denominator increases with $n$ by $e^x\ge1+x$. Thus the prefactor is below $10/3$. As in Section 3, Cauchy–Schwarz gives $\mathrm B(m,1/2)/\mathrm B(n,1/2)\le n/m$ and $Kn/m\le71$. Retaining the subtraction on the left now gives
$$
 D_1\le\tfrac{10}3D_{1/2}+\tfrac73\,71 B_*\le5600D_{1/2},
$$
using $D_{1/2}\ge.03B_*$ from (3). Even if the Fourier remainder is insensitive to a cut, the first-mean deficit in this estimate sees the cut.

**2. Retain the half-order deficit in the change of order.** The last estimate of Lemma 3.1 before inserting (3) gives, for $s=1/2-\delta$,
$$
 D_s\ge e^{-3.5\delta}D_{1/2}-71(1-e^{-3.25\delta})B_*
 \ge\left[1-\left(3.5+\frac{71\cdot3.25}{.03}\right)\delta\right]D_{1/2}.
$$
This still works for $0\le\delta\le1/8000$. In the digamma estimate take $.499875$ in place of $.4999$. We have $\log(4.499875)>1.5$ and $\sum_{j=0}^4(j+.499875)^{-1}<3.6$, which retain both derivative bounds. The bracket at $1/10000$ and $1/8000$ equals $13829/60000$ and $1829/48000$, respectively. Dividing by 5600 proves $D_{s_*}\ge D_1/C$ at all three starting orders. For $d=1$ the count on a union of intervals gives $D(E)\ge0$ directly. The weight $(1-E)^{s_*-1}\ge1$ and $\mathrm B(n,s_*)\le1/s_*$ give $D_{s_*}\ge(s_*/n)D_1$. Dilation restores every energy.

**3. Move to higher orders.** Paper II, Proposition 2.1, gives $D_1(z)\ge J(t_1)$. For $s_*<s\le1$, the beta integral expresses $D_s(z)$ as the average of $D_{s_*}(zX)$ with $X\sim\mathrm{Beta}(p+s_*+1,s-s_*)$. Each lower bound $J(t_1/X)/C$ dominates $J(t_s)/C$ by monotonicity. For $s>1$ start at order one instead, with $X\sim\mathrm{Beta}(p+2,s-1)$. The spectral formula makes $x\mapsto J(t_1/x)$ convex, since each multiplier is $t_1\lambda/(x+t_1\lambda)$. Thus
$$
 D_s(z)\ge J(t_1/\mathbb EX)\ge\frac{p+1}{p+2}J(t_s).
$$
Here $t_1/(t_s\mathbb EX)=(p+1)(p+1+s)/((p+s)(p+2))$ and $J$ is increasing and concave with $J(0)=0$. This suffices for the extension. Goel (3.3) already gives coefficient one from order one.

**4. Check the extra volume row.** At $\delta=1/8000$ the retained Fourier coefficient is at least $.03(1829/48000)>1/900$. Averaging the projections leaves $1/1800$ in Section 4. For $x=z/d^2$ at unit volume the two high-energy checks are
$$
 \frac{3b_0}4<\frac{x}{3600(1+1.3\sqrt{x})},\qquad
 (x,b_0)=(.9,1/7000),\ (2.5,1/3400).
$$
Use $\sqrt{.9}<.949$ and $\sqrt{2.5}<1.582$. The low-energy factor $\sqrt{2e/\pi}(3e)^{1/8000}<1.316$ is absorbed at both endpoints by $\exp((b_1-b_0)/(2x))$ with $b_1=1/2,\pi e/6$, respectively. The interval proof only needs $s_*\ge2/5$ and $b_0\le.008$. Integration propagates the same shift upwards.

**Cylinder consequence.** For $a>0$, separation on $(0,a)\times\Omega$ gives
$$
 \frac{N_{(0,a)\times\Omega}(z)}{a L_{0,d+1}z^{(d+1)/2}}
 \le V-\frac1{5600}J\left(\frac{d+2}{12z}\right).
$$
Indeed the count is at most $aR_{1/2}(z)/\pi$. After dividing by $a$ this latter bound becomes exact as $a\to\infty$ at fixed energy, since the floor errors sum to at most $N_\Omega(z)$. The heat content estimate above still has its factor $1/5600$ in that limit.

**Test with a cut.** At $z=10^4$, compare the unit square with the same square cut along the full vertical midline. For $q=1,2$ these have the spectra $\pi^2(q^2i^2+j^2)$ for positive integers $i,j$, each list taken $q$ times. Their free Fourier terms coincide. At half order I obtained $D_{1/2}\approx .04684,.07006$ and $J(t_{1/2})\approx .01987,.02975$, respectively. For a reproducible check, subtract from one the sum over positive odd $i,j$ of
$$
 \frac{64}{\pi^4 i^2 j^2}\frac{1}{1+t\pi^2(q^2i^2+j^2)}
$$
to obtain $J(t)$. The weights are squared integrals of normalized sine modes summed over components. At each of the three starting orders, truncating both indices at 999 costs at most $(1-(\sum_{i\le999,\ i\ \mathrm{odd}}8/(\pi i)^2)^2)/(1+t\pi^2\,1001^2)<.0000033$. This illustrates which feature the extra estimate captures.

**Review scope.** I checked the mass, the layer normalization, both gamma bounds, the direction of the averaging inequalities and the constants with rational estimates. The existing half-order checker and the shared heat test passed. The existing checker stops at $10^{-4}$. A separate in-memory run replacing the endpoint and the affected constants also passed. The new endpoint checks are written out here for hand verification. Claude's earlier report does not cover them. I have not independently verified Goel's upper bound 32 or the high-dimensional counting proof in this pass. Neither is an input to the new lower estimate.
