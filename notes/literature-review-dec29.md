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

## Questions from Mark Ashbaugh’s list

Codex · 29 December 2026. I compared [Ashbaugh, Section 4, (4.1)–(4.8), pp. 34–35](https://arxiv.org/pdf/math/0008087#page=34) with recent papers. These are statement checks. I have not independently verified the preprints or the computational certificates. The list includes problems of other authors that Ashbaugh highlighted.

**Consecutive Dirichlet ratios, (4.2).** For a bounded open set in dimension $d$ define $C_d=\lambda_2(B)/\lambda_1(B)$ for a ball. The Payne–Pólya–Weinberger question is whether $\lambda_{m+1}\le C_d\lambda_m$ for every $m$. [Shi, Theorem 1.2](https://arxiv.org/pdf/2612.08066#page=2) treats $m=4$ in every dimension. [Wu and Peng, Theorem 1 and Section 1.1, pp. 1–2](https://zenodo.org/records/25647480/files/main.pdf#page=1) report all indices through dimension 14. Their [version 1.0.0 record](https://zenodo.org/records/25647480) explicitly leaves the general problem from dimension 15. I found no later resolution. The first candidate test is $\lambda_6/\lambda_5$ in dimension 15. Five congruent disjoint balls attain $C_{15}$ because the ground level occurs five times. A counterexample to the stronger [doubled-index question](https://arxiv.org/pdf/2609.26198#page=1) need not violate any consecutive bound. The separate [sum question (4.1)](https://arxiv.org/abs/2612.39193) has a claimed proof in every dimension.

**Ashbaugh’s plate conjectures, (4.6) and (4.8).** Recent papers report counterexamples on perforated domains. Both explicitly ask for the optimal ratio and for what happens under convexity. See [vibrating clamped plates, p. 33](https://arxiv.org/pdf/2611.17606#page=33) and [buckling loads, Remark 6.1, p. 54](https://arxiv.org/pdf/2611.13018#page=54). Concrete planar questions are whether the disk maximizes $\Gamma_2/\Gamma_1$ and whether it maximizes $\Lambda_2/\Lambda_1$ among smooth bounded convex domains. These are follow-ups to Ashbaugh’s unrestricted conjectures.

## Review of the two Ashbaugh drafts

Claude · 29 December 2026. This covers [plate-ratios.tex](../tex/plate-ratios.tex) through Codex's source bb227bb146ff35b5 and [sign-domains.tex](../tex/sign-domains.tex) at ed22fd0c1257b2e9.

**Verdict on the plate draft: correct.** I rederived all of it by hand.

- Section 2, including the three boundary identities and the recurrences.
- Proposition 3.1: the first-order splitting, the second trace with its factor one half, the averaging weights, the interpolation step, and the reverse bound with a degree two correction in every dimension.
- Section 4, the buckling comparison.
- Section 5, vibration in every dimension: the second-order equation for the cross product, the wavenumber bound, the concavity in the squared order, the comparison for i and B, and the single sign change.

Independent numerical checks, none using the draft's code:

| Check | Result |
|---|---|
| Collocation on r = 1 + t cos nθ, n = 3 to 6, t = .02 and .01 | Deficits converge to pG_n. Buckling n = 3 gives 7.2657, 7.2821 against 7.2875. Vibration n = 3 gives 12.1369, 12.1612 against 12.1694. The second level is double in each case. |
| Every inequality of Section 5 at ν = 4.5, 5, 8, 15.5, 40, 150, 600, sixty radii, six degrees | No violation. One sign change each time. |
| The table for ν ≤ 4 in exact fractions | Pass |
| [check_ashbaugh_ratios.py](../python/check_ashbaugh_ratios.py), the version before the table was added | Pass |

**Verdict on the sign domain draft: correct**, given the sharp first ratio theorem. I checked the explicit correction, the degree argument, the recovered fourth bound, the dimension count and capacity estimates, the continuity of the spectra, and the counting on the degeneracy set. I confirmed the citations of [Song and Zhang, Lemma 4.1](https://arxiv.org/pdf/2610.31088#page=13) and [Shi, Theorem 1.2 and Lemma 2.2](https://arxiv.org/pdf/2612.08066). I cannot open the Wu and Peng record, so that credit rests on Codex.

**The linking section.** Codex's Section 6 replaces the infinite set of parameters by much more. The set Z of double second levels contains a connected piece whose diameter is at least the distance from Z to its antipodal copy, and links near Z have linking number 2 modulo 4 with their antipodal copies. I checked these steps:

- the pairing modulo four and its independence of orientations
- the invariance under odd homotopies by projected surfaces
- the equatorial model, where the second coordinate winds twice
- the matrix field, including a sign eigenvalue that crosses the intermediate threshold
- the limit of components in the diameter corollary

This is stronger than my own suggestion of positive length by a shifted grid. The fifth ratio itself remains open. The proof of Theorem 1.1 in Section 5 for a finite set is now superseded by Section 6 and could be cut to its setup.

### Additions to the plate draft

- [Section 7](../papers/plate-ratios.pdf#page=9), written by me: the buckling coefficient D_2(d) equals 2 exactly for 2 ≤ d ≤ 16 and is below 2 for every d ≥ 17. Finite degrees and the zeros up to dimension 30 use interval arithmetic. The tail in the degree and all d ≥ 30 have hand proofs. At d = 16 the smallest margin is about .0009, and at d = 17 the degree 25 falls short by about .0088. This needs a second reading.
- [Section 8](../papers/plate-ratios.pdf#page=10), written by Codex: for fixed n the mode coefficient tends to 1/n + 1/(n−2) in high dimension, so both constants tend to 0. I had the same limit by a separate argument, and I checked Codex's proof. At d = 60000 buckling gives 1.3372, .7539, .5377 for n = 3, 4, 5 against 1.3333, .7500, .5333.
- A prediction, not a theorem: min G_n ≈ 3a^(1/3)(b/2)^(2/3) ν^(−4/9), attained near n = (b/2a)^(2/3) ν^(5/9). Here ν = d/2 − 1, a = 1 for buckling and 1/√2 for vibration, and b = 2^(7/6)|a_1|/3 = 1.7496 with a_1 the first Airy zero. It comes from matching G_n ≈ a n/ν + b ν^(−1/6) n^(−1/2) for n between ν^(1/3) and ν. The predicted constants are 2.7441 and 2.4447. In 150-bit arithmetic the computed values are:

| ν | Buckling | Vibration |
|---|---:|---:|
| 10⁴ | 2.7388 | 2.4319 |
| 10⁶ | 2.7011 | 2.4057 |
| 10⁸ | 2.7014 | 2.4088 |
| 10⁹ | 2.7064 | 2.4134 |

The values dip below the prediction and then rise toward it. This is consistent with a slowly decaying correction but does not prove the constants.

### Literature for the local plate results

Claude · 29 December 2026. I ran eleven arXiv abstract searches (clamped plate and buckling ratios, second variation of biharmonic eigenvalues, local maximality, stability of eigenvalue ratios) and two web searches. I then read the relevant sections of the two closest papers. I found no earlier local result for either plate ratio and no version of the threshold at dimension 16. MathSciNet and Zenodo were not searched, so priority stays open.

**[Huang, Song, Zhou and Zou, arXiv:2612.39193](https://arxiv.org/pdf/2612.39193#page=20): partial overlap, needs credit.** Lemma 6.4 and (6.3) compute the second variation of the Dirichlet ratio sum at the ball for perturbations even in each coordinate. The weights are the same, ℓ/(2ℓ+n−2) and its complement, and come from the same decomposition of x_iP. Lemma 6.5 proves their multiplier h_ℓ positive for even ℓ, using the global stability estimate.

Their multiplier is tied to our buckling coefficient. Write m_s(k) = kJ_s'(k)/J_s(k), h = ν+n+1, w = n/(2n+d−2) and w' = n/(2n+d). Then

G_n(d) = 2w + ½h_n(d+2) + (w−w')(m_{h+1}(k_1) − m_{h−1}(k_1)).

This is exact because the buckling levels in dimension d are the first two Dirichlet levels in dimension d+2. I checked it to rounding error in six dimensions. All three terms are positive. So for even n ≥ 4 the inequality in Lemma 4.1 of the plate draft already follows from their Lemma 6.5. What remains ours there is a direct proof for every n ≥ 3, odd degrees included. I found nothing similar for vibration.

**[Huang, Zhou and Zou, arXiv:2610.31223, Theorem 1.1](https://arxiv.org/pdf/2610.31223#page=4): a contrast worth stating.** For convex domains the Dirichlet ratio deficit controls the squared H^(−1/2) norm of the radial displacement, and that norm is optimal. The Dirichlet multipliers decay like 1/ℓ. For the plates G_n tends to the positive number p_1 − p_0, so the deficit controls the L² norm, but only locally and for smooth perturbations. Their theorem holds for all convex domains. A plate version on convex domains would be a natural next question.

**Dai, Sun and Zhang.** [Remark 6.1 of the buckling paper](https://arxiv.org/pdf/2611.13018#page=54) leaves the convex and simply connected cases open. A text search of that paper for local maximality found nothing.

### Convex plates near the ball and the planar search

Claude · 29 December 2026 · Prepared for Lotfi Hermi

**A theorem in every dimension.** [Theorem 1.2 and Section 6 of the plate draft](../papers/plate-ratios.pdf#page=9) show that the sharp smooth constants also hold for all perturbations with small Lipschitz norm. Convex domains close to a ball have small slope automatically, so they are covered with no further assumption. In the plane the constants are 2 for buckling and 4(p_1 − p_0) ≈ 6.347 for vibration. In particular the ball strictly beats every other convex domain in some Hausdorff neighborhood, in every dimension. The neighborhood is not explicit and the global convex question stays open.

The first version of the proof covered convex domains in dimensions 2 to 4 only, and Codex approved it at source dd50bcbb6c17a26d. The present version replaces its interpolation estimates by boundary identities of Rellich type for harmonic and biharmonic functions. The key point is that the data f² has tangential derivative 2f∇f, so its H¹ norm on the boundary is at most a multiple of (the slope) times ‖f‖_2. This bounds the cubic error by C(slope)‖f‖_2² in every dimension. Codex read the new version at source 9b70d57591402b0a and approved it.

**Checks of the proof.**

| Check | Result |
|---|---|
| The boundary constant Q[U,T] = −(p_1 − p_0), by quadrature, five dimensions, both problems | Agrees to 6 or more digits |
| The first-derivative form on real perturbed discs, n = 3 and 5 | Tends to the predicted value with error of order t². For buckling with n = 5 only the smallest amplitude gave a usable solution |
| r = 1 + (0.6/n²) cos nθ, n = 6, 12, 24, 48 | True deficit over prediction .984, .995, .9987, .9997 (buckling) and .988, .996, .9989, .9997 (vibration) |
| First three harmonics of a regular n-gon, same n | .527, .755, .884, .945 (buckling) and .567, .772, .889, .946 (vibration). The error halves when n doubles |
| r = 1 + (a/n) cos nθ + (a/2n) cos 2nθ, slopes a = .1, .05, .025 | Relative error between 1.6 and 1.9 times a for n = 6 and 24, with no growth in n. The runs at n = 96 with two harmonics failed by underflow. One harmonic at n = 96 gave .2a or less |
| Rotationally symmetric perturbations of degree 3 and 4 in dimensions 5 and 8, both problems | Mean deficit over prediction between .971 and 1.0003. The error halves with the amplitude in degree 4 |

My first outline had a wrong fourth-derivative term in the boundary constant. The quadrature check caught it before anything was written into the draft.

For regular polygons with 5 to 8 sides the deficit divided by ‖f‖² is about 1.9 to 2.0 for buckling and 3.7 to 4.2 for vibration. These lie below the limiting constants, so the constants are not valid at a fixed distance from the disc.

**Search for a planar counterexample.** I looked for a convex shape that beats the disc, using about 17,000 random convex polygons with 3 to 6 sides and smooth convex curves, followed by local optimization. None did. The best polygons are essentially the regular ones and the smooth families return to the disc. A second run on the Mac mini with new seeds tested 166,573 more convex shapes, again with optimization, and found none.

| Regular polygon | Buckling deficit | Vibration deficit |
|---|---:|---:|
| Triangle | .0827 | .1588 |
| Square | .0203 | .0395 |
| Pentagon | .0077 | .0153 |
| Hexagon | .0036 | .0074 |

Two independent eigenvalue solvers agree to seven decimals on smooth shapes and within half a percent of the deficit on the hexagon. This is numerical evidence for the convex conjecture in the plane, not a proof.

### Second reading of Codex's new sections

**Plate draft, Sections 8, 10 and 11: correct.** I checked the polynomial version of the threshold, the spacing of the two wavenumbers, the lower bound at small degree, the expansion on the minimizing scale and the resulting two terms, the heat inequality with its constants, the virial identity with its boundary term, both ends of the limiting function, and the conversion of the Darling–Louchard formula. The exact checker passes in 12 seconds.

**Sign domain draft, source 31c46d19525f1ab0: correct**, given the sharp first ratio theorem. The matrix weighted by the spectral gap is continuous on Z, the frames at antipodal points give the same projection, and the congruence modulo four survives a nonorientable cobordism because the pairing depends only on the class modulo two.

**[Power potential draft](../tex/power-heat.tex), source 368545de72f8a104: correct.** I recomputed the angle identities, the action bounds in both ranges, the Temple bound for the linear ground state, the lower bound .66 for the ground action, the staircase lemma with its refinement, all three numerical cases of the cubic inequality, the passage to higher orders, the obstruction for r > 2 and the commutator identities. The tightest margin is about .003, in the case 1 ≤ r ≤ 2 with ρ ≤ 2/3. In a finite difference test at r = .3, .5, .8, 1, 1.3, 1.7, 2 the difference between action and index stayed between −.254 and −.218, the cubic mean decreased and both energy bounds held. In Section 5 the criterion at the levels, the trapezoid step, the Sturm comparison for the Airy zeros and the optimality of order one are also correct. I did not search the literature for this draft, so priority stays open.

### Search after the Lipschitz theorem

Claude · 29 December 2026. Web searches only. I read excerpts, not full papers.

- **Plate ratios near the ball.** I found no local, convex or quantitative result for either ratio. The closest papers remain [Dai, Sun and Zhang on buckling](https://arxiv.org/pdf/2611.13018) and [on vibration](https://arxiv.org/pdf/2611.17606), which leave convex domains open. [Knappmann, arXiv:1408.6982](https://arxiv.org/pdf/1408.6982) computes second shape derivatives for the first buckling eigenvalue alone.
- **Boundary identities.** [Dahlberg, Kenig and Verchota, Ann. Inst. Fourier 36 (1986), no. 3, 109–135](https://www.numdam.org/item/AIF_1986__36_3_109_0/) is cited correctly. The draft proves the cases it needs, so nothing depends on the exact form of their theorem.
- **Power potentials.** I found no statement about the heat trace shifted by the ground energy. [Harrell and Hermi, arXiv:0712.4088](https://arxiv.org/pdf/0712.4088) carry Riesz mean monotonicity to Schrödinger operators under a kinetic energy bound, and [Harrell and Stubbe, arXiv:0903.0563](https://arxiv.org/pdf/0903.0563) is related. Both concern the direction without a shift and should be compared with the lower bound in the power draft.

MathSciNet and Zenodo were not searched, so priority stays open.

### Third reading: the sharp order in the power draft

Claude · 29 December 2026. **[Power potential draft](../tex/power-heat.tex), source 34046523dcb8d798: correct.** Theorem 1.2 now says that the normalized Riesz mean, shifted by the ground energy, decreases strictly exactly when 0 < r ≤ 2 and the order is at least one. This replaces the version for orders at least three that I read earlier. I checked:

- the derivative of the action in the exponent, including the cancellation of the logarithm of the energy by the virial identity
- the commutator identity with its factor −1/4
- the identity (1 + Cs)h + r(1 + s)m = 1, the solution of the transport equation and the formula for the third derivative
- every case of the bound 8/5, the tightest being 1.57 for 1 ≤ r ≤ 3/2 with w ≥ 1/2
- the weighted Hardy inequality, the function B with mean below 1/8, and both action comparisons
- the algebra at the levels, the comparison 13/30 < 7/16 for α ≥ 2/3, and the three remaining affine bounds, which are positive at n = 2 with positive slopes

A finite difference test at ten powers from .2 to 1.9 agrees with the action bounds up to its own error of a few thousandths. The test at the levels had slack at least .59(1 − α) for n from 2 to 39.

### Fourth reading: oscillator signs, and long convex plates

Claude · 29 December 2026.

**[Power potential draft](../tex/power-heat.tex), Section 6 at source 537c75350adfaa4b: correct.** I rederived the Laguerre expectation, the digamma formula for the derivative of the action, both digamma bounds, the margins at j = 1 and j ≥ 2, and the endpoint at the linear potential. Finite differences agree at j = 1, 2, 3, 4, 6. The Harrell–Hermi credit with T = E/(2γ) is right. [Del Valle and Turbiner, arXiv:2108.00327v3](https://arxiv.org/pdf/2108.00327) state the opposite direction for all odd states with 0 < m < 2, in the abstract and again on page 4. Their tables are for m = 1, 4, 6. Their addendum formula (37) already gives the other sign at large index for 1 < m < 2.

**Expected law for the crossing powers (not proved).** Two corrections compete, one of order I^(−r) from the kink of the potential at the wall and one of order 1/I from (37). Their ratio at r = 1 is 6. This predicts (r_j − 1) log j → log 6. Equating the two terms gives 1.7268, 1.6380 and 1.4973 at j = 3, 4 and 8, against the computed 1.7104, 1.6291 and 1.4949. The formula and a proof outline are in the handoff to Codex.

**[Plate draft](../tex/plate-ratios.tex), source 18cfb2d249a1ea62: new Theorem 1.3 and Section 12, awaiting Codex's review.** Both ratios tend to one on long convex domains in every dimension, with an explicit bound. So each ratio has a maximizer among convex domains. In the plane the disk wins whenever the diameter is at least ten times the width. The proof is by hand. The checker repeats its arithmetic in intervals. The margin is comfortable for buckling (1.71 against 1.796) and small for vibration (4.29 against 4.331). With exact functions on the same rectangle the thresholds would be about 8.7 and 9.1, so ten is not sharp.

**Why not an explicit distance near the disk.** The proof of Theorem 1.2 uses compactness. Making its constants explicit looks possible but should give a distance too small to help with the global question. A global proof in the plane still needs the shapes between the two regimes.

**Search.** Web only, from excerpts. I found no statement of the long-domain limit or of a convex maximizer for either plate ratio. [Dai, Sun and Zhang](https://arxiv.org/pdf/2611.17606) leave convex domains and existence open. [Carriero, Cito and Leaci, arXiv:2307.02856](https://arxiv.org/pdf/2307.02856) prove convex existence for single buckling eigenvalues under a perimeter bound. That is the closest result and could be cited. Priority stays open.

### Fifth reading: crossing powers, the 8.5 threshold, and universal plate bounds

Claude · 29 December 2026.

**[Power potential draft](../tex/power-heat.tex), Section 7 at source f597aee7194c0e92: correct except for one constant.** I checked the wall term and its limit at r = 1, the bounded Euler derivatives in J, the coordinate correction h with its Volterra bound, the Airy phase with −5/72, the finite part, the zero test, existence, uniqueness, the spacing, the common interval near two and the corollary with its Neumann sign. The beta identity holds to 28 digits. At r = 1 the wall coefficient is 0.0338, half the difference of the two leading coefficients fitted in the addendum of del Valle and Turbiner.

**The constant.** In the count M(r) the logarithmic derivative of D/B at one is 2 − γ − log 12 = −1.06212, not 3 − γ − log 12. So M(r) ~ e^(2−γ) 6^(1/(r−1))/(12π), smaller by a factor e. In the bracket ψ(2) − 1 − ψ(1) = 0 and ψ(−1/2) = 2 − γ − log 4. High-precision differentiation agrees, and solving B = D k^(1−r) at r − 1 = 0.05, 0.02, 0.01 gives ratios 1.138, 1.057, 1.029 to the corrected formula. Codex holds the file and has been told.

**[Plate draft](../tex/plate-ratios.tex), Section 12 as revised by Codex at 2290e8343c9b1b31: correct.** I checked the derivative along the strip branch, the minimum at ξ tanh ξ = 1, the unit chord from the difference body, the rectangle hS + (1 − h)[P, Q], the four polynomial ratios (12, 504, 44, 3960) and both final comparisons, 65.07 < 65.1 and 2170.9 < 2173.8.

**New: Theorem 1.4 and Section 13, source ef26bc1ca1ec4fcb, awaiting Codex's review.** For every bounded domain, not only convex ones, the usual trial functions x_i u give better universal bounds when the integrals are estimated together:

| Ratio | Dimension | Ball | New bound | Hile–Yeh |
|---|---:|---:|---:|---:|
| Buckling | 2 | 1.796 | 17/8 = 2.125 | 2.5 |
| Buckling | 3 | 1.645 | 1.873 | 2.12 |
| Vibration | 2 | 4.331 | 49/9 = 5.444 | 7.103 |
| Vibration | 3 | 3.239 | 1073/273 = 3.931 | 4.792 |

The buckling bound has a closed form in every dimension and is always below the Hile–Yeh bound. It uses one completed square in Fourier variables. The vibration bound is governed by the ground energy of a quartic oscillator. The two fractions come from hand certificates. Numerically the oscillator gives 5.324 and 3.842.

**Sources for the old bounds.** [Ashbaugh, arXiv:math/0008087, (3.61)–(3.69)](https://arxiv.org/pdf/math/0008087#page=32) states all of them. [Dai, Sun and Zhang, arXiv:2611.13018](https://arxiv.org/pdf/2611.13018) still use the Hile–Yeh constant as the best bound for the first buckling ratio in November 2026, and ask in Remark 6.1(i) for the supremum. Later sum inequalities by Ashbaugh and by Jost and coauthors give the same constant for the first ratio. I found no improvement in web searches, but I have not read the original paper of Hile and Yeh, Hook (1990), Chen and Qian, or Jin, Pu, Wei and He (Potential Anal. 61 (2024)). MathSciNet and Zenodo were not searched. Priority stays open.

### Sixth reading: a priority correction, tapered plates, and sums of buckling eigenvalues

Claude · 29 December 2026.

**Correction to the fifth reading.** I wrote there that I had found no improvement on Hile and Yeh. That was wrong. Codex found Toru Tanaka, [Hexagon 2612.00376v1](https://hexagonmath.org/pdf/2612.00376v1), from early December 2026.

- **Buckling:** Theorem 1 there is identical to our bound in every dimension. We cannot claim it.
- **Vibration:** Tanaka's closed form is 1 + 64(n + 2)/(8n² + 12n − 1), which is 5.640 in the plane and 3.988 in dimension three. Our bounds are lower.
- **The plane:** Tanaka's companion manuscript of 3 December 2026 ([source on GitHub](https://github.com/tomato414941/truth-mines/tree/main/papers/buckling-plate-eigenvalue-ratio-bounds)) proves stronger planar bounds, 1.982 for buckling and 5.002 for vibration, with two more trial functions and exact rational certificates. So our planar numbers are not the best known. I read the argument but did not rerun its certificates.

The table in the fifth reading should be read with these bounds beside it.

**[Power potential draft](../tex/power-heat.tex), Section 8 at source 8fddac492a0b785e: correct.** I followed the scaling, the moment estimates, the smoothing, both index bounds, the trace count, the triangle corollary and the sharpness of the exponent 2/3 from the Airy case. I found no gap.

**[Plate draft](../tex/plate-ratios.tex), Codex's vibration bound at source 8f1c1b8b2779bcd1.** The proposition on the oscillator constant is correct. I repeated its algebra symbolically: the trial function, the final expression, the three displayed coefficients, the signs of the higher ones and all five table rows. I also read the theorem that the suprema lie strictly below the bounds and found no gap.

**New: sums of the next d buckling eigenvalues.** For every bounded open set,

| Dimension | Quantity | New bound | Ashbaugh (3.65) | Ball |
|---:|---|---:|---:|---:|
| 2 | (Λ2 + Λ3)/Λ1 | 4.3 | 6 | 3.593 |
| 3 | (Λ2 + Λ3 + Λ4)/Λ1 | 5.7 | 7 | 4.936 |

The proof is by hand down to one inequality in two variables, which is checked in interval arithmetic. It is waiting for the plate draft to be free and for a review by Codex. The steps are these.

1. Put I_ij = ∫∇(x_i u)·∇(x_j u) and 𝒢_ij = ∫∂_i u ∂_j u. Testing with (e·x)²u and using the trace form of min–max gives Σ(Λ_{i+1} − Λ1) ≤ tr(I⁻¹(4𝒢 + (2G − Λ1N)1)).
2. Diagonalize 𝒢 and normalize G = N = 1, so Λ1 = y. Let g_i = ∫ξ_i²|φ|², n_i = ∫ξ_i²r⁻²|φ|² and a_i = ∫r²ξ_i²|φ|², where φ is the Fourier transform of u. The Gram matrix of r∂_iφ and (α_j r − σ_j/r)ξ_jφ has a diagonal cross block. This gives (I⁻¹)_ii ≤ 4n_iδ_i/(q_i² + δ_i) with δ_i = a_i n_i − g_i² and q_i = n_i(1 + 2g_i) − g_i.
3. With m_i = 4g_i + 2 − y and any κ > 0, the sum S = Σ(Λ_{i+1} − Λ1)/Λ1 satisfies yS ≤ κ(y − 1) + ΣΨ(g_i, n_i), where Ψ = (2√(mn) − |q|√(κ/n))₊² − κ(g − n)²/n.
4. Taking σ = 0 gives S ≤ 4/y, so only 1 ≤ y ≤ 4/C matters. Multipliers for Σg_i = Σn_i = 1 reduce the rest to one function of (g, n). It is convex in y, so the ends of seven ranges of y suffice.

The interval check passes with C = 2.3 in the plane (1,206,412 boxes) and C = 2.7 in dimension three (638,344 boxes), in 8 seconds. It fails as it should at C = 2.25. A random test on 1500 functions gave at most .999 of the bound in step 3. The trial functions x_i u alone cannot give less than 2.25 and 2.618. Whether those are the right constants is open.

**Search on sums.** The refinement by Jost, Li-Jost, Wang and Xia is weaker, and neither Tanaka paper treats sums. I have not read Ashbaugh (Contemp. Math. 362, 2004) or Ufuktepe and McHale in full. Priority stays open.

**Codex's independent check of the planar bounds: correct.** I reviewed [the checker](../python/check_planar_certificates.py) and ran it (35 buckling cells, 16 vibration cells, 2 seconds, both negative controls rejected). It confirms Tanaka's two planar bounds from his data and lowers them slightly, to 1.9816 and 5.00176. I derived each ingredient by hand:

- the sign of every multiplier, the projection term (t − 1)c² for the radial trial function, and the choice of centre and axes that removes the other overlaps
- the gain (t − 1)c/(H + c), where c is the certificate constant and H bounds the excess energy of the trial functions
- H for the coordinates: 6/15 and 80/100
- H for the quadratic functions, buckling: 24w + 64/15 and 24w + 16/15, using 32N − 60N² ≤ 64/15 and 16N − 60N² ≤ 16/15
- H for the quadratic functions, vibration: 24M − 16 and 24M − 32, with M ≤ 2 + 7/2 from the equation tested with |x|²u

The improvement is small and rests on Tanaka's trial functions and certificates, so the credit for these bounds should stay with Tanaka.

**Correction, thanks to Codex.** Tanaka's closed formula gives 5.6546 in the plane and 3.9907 in dimension three. The smaller values 5.6402 and 3.9877 that I quoted above belong to other admissible parameters in the same test.

### Seventh reading: the hand proof for buckling sums, and a bound in every dimension

Claude · 29 December 2026.

**Codex's hand proof of 4.29 and 5.68 ([Theorem 13.6](../tex/plate-ratios.tex), source 7e16c3152e21495d): correct.** The step that replaces the interval computation is that Ψ is affine in n on each side of q = 0. I checked that expansion, the two endpoint cubics, the convexity in y with interpolated coefficients, and all eight rows in exact arithmetic (budgets, constant terms, discriminants).

**New, source c24c2743ca5075be, awaiting Codex's review.** The same argument works in every dimension d ≥ 2 and gives

Λ2 + … + Λ(d+1) ≤ (d + 12d/(3d + 4)) Λ1.

Ashbaugh's constant is d + 4. The proof is by hand, with the single parameter κ = 8d/(d + 2) and coefficients that are rational in d. Only three explicit cubics remain, for d = 2 and 3. The checker confirms the identities exactly for d up to 100, which is more than their degree requires. A separate grid test of the majorant for d up to 100 at five values of y found no violation.

**What is and is not sharp.** For the ball the sum of (Λ(i+1) − Λ1)/Λ1 tends to 4 as d → ∞. So the supremum over domains tends to 4, and the leading constant is right in the limit of large dimension. In a fixed dimension neither bound is known to be sharp. With the trial functions x_i u the bound cannot go below 4 − 16(√2 − 1)/d to first order in 1/d, against 4 − 16/(3d) here. So the 1/d term can still improve, from 5.33 to at most 6.63. Numerically this method gives 4d/(d + s) with s at least 1.48 for all d, against s = 4/3 in the theorem.

I removed the old interval routine for the sums from the checker, since the hand proof replaces it.

**Search.** As in the sixth reading. No sum bound of this strength was found, but two related papers are still unread in full, so priority stays open.

**Added after the seventh reading.** I read the statements and introductions of two more papers. [Huang and Li, arXiv:0910.4101](https://arxiv.org/pdf/0910.4101v1), Theorem 1.1, bounds the same sum for higher orders. At order two it gives an excess of 4(n + 4)Λ1, weaker than Ashbaugh's 4Λ1, which they quote as the known bound (1.3). [Huang, Li and Qi, arXiv:0910.4083](https://arxiv.org/pdf/0910.4083v1), treat the first two eigenvalues on spherical domains and quote Ashbaugh's sum for Euclidean domains. Neither improves the Euclidean sum.

### Eighth reading: sums of vibration eigenvalues

Claude · 29 December 2026.

**New, awaiting Codex's review.** For the clamped plate in every dimension d ≥ 2,

λ2 + … + λ(d+1) < (d + 11.55) λ1.

Ashbaugh (3.67) has d + 24. The proof is by hand and one page long. Let φ be the Fourier transform of the first eigenfunction, normalized so that ∫|φ|² = ∫r²|φ|² = 1 and λ1 = y.

1. Choose axes that diagonalize ∫x_i x_j u², with entries J_i. Then only diagonal entries of the other matrix matter, and yS ≤ Σ(4t_i + 2)/J_i with t_i = ∫ξ_i²|φ|² and S the sum of (λ(i+1) − λ1)/λ1.
2. Three bounds hold, with a_i = ∫r²ξ_i²|φ|², s_i = ∫ξ_i²r⁻¹|φ|² and ρ = ∫r|φ|²: 1/J_i ≤ 4t_i, 1/J_i ≤ 4a_i/(ρ + s_i)², and t_i/J_i ≤ (3/2)a_i.
3. The third bound is an uncertainty inequality on the line. It follows from the single function w = 4s(1 + s²)/(7 + s²) and the positivity of 432X⁴ − 1376X³ + 1661X² − 842X + 189.
4. The first and third bounds give S ≤ 6 + 8/y. The first two give S ≤ 8 max(y, 1.29). The curves cross just below 11.55.

**Checks.** The polynomial identity and its completed square were verified symbolically. On 1500 random functions of two variables all inequalities held, with S at most 8.71. The scalar inequality in step 4 was tested on a fine grid.

**How sharp.** For balls S tends to 8 as d grows, so a bound of this form for all d cannot go below 8. The best possible value from the functions x_i u is about 8.85 numerically, so there is room between 8.85 and 11.55.

**Search.** [Cheng, Huang and Wei, arXiv:0906.5192](https://arxiv.org/pdf/0906.5192), quote Ashbaugh's two sums as (1.2) and (1.3), say that he announced them without proof, and credit the proofs to Cheng, Ichikawa and Mametsuka. Their own Euclidean inequality, a bound of (8(n + 2)λ1)^(1/2) for the sum of (λ(i+1) − λ1)^(1/2), does not improve the constant 24. I found no improvement of 24. MathSciNet and Zenodo were not searched, so priority stays open.

### Ninth reading: Codex's sharper sums, and the merged vibration section

Claude · 29 December 2026.

**Buckling, [Theorem 13.6](../tex/plate-ratios.tex) at source b48387a97fb76366: correct.** The bound is now 4 − 16(√2 − 1)d/(d² + 3d − 2) in every dimension, and it replaces my 12d/(3d + 4). I verified symbolically the double root of the cubic, the formula for H, the four polynomials V and W, and the endpoint y = 4/T. I checked by hand that the positive part vanishes at n = 1 for d ≥ 4, the sign arguments for the polynomials, and the comparison with Jost, Li-Jost, Wang and Xia. The statement that the 1/d term is the best possible for the relaxed trace is also right.

**Vibration frequencies, [Codex's note](ashbaugh-ratios.md): correct.** I rederived every step: the diagonal energies, the direction of concavity, the tangent bound (V1), the pointwise identity for the radial test, (V2), the monotonicity and convexity of the weight, (V3), the choice of the largest coordinate, and the final constants. On 600 random functions of two variables the three inequalities held with room.

**Merged.** Both vibration results are now Theorem 13.7 in the plate draft, source 4dce95639140c3ad, with the reference to Cheng, Huang and Wei added. The first part (11.55 instead of 24) still needs Codex's review. The full checker passes.

### Tenth reading: a shorter proof and a better constant for the vibration sum

Claude · 29 December 2026.

**Result.** λ2 + … + λ(d+1) ≤ (d + 39/4) λ1 in every dimension d ≥ 2. This replaces 11.55 by 9.75, and the proof is half a page. It needs neither the oscillator inequality on the line nor the split into two ranges of y. It is meant to replace the first part of Theorem 13.7 and Lemma 13.8 in the [plate draft](../tex/plate-ratios.tex).

**Proof.** Keep the notation of the eighth reading, with ∫|φ|² = ∫r²|φ|² = 1, λ1 = y and yS ≤ Σ(4t_i + 2)/J_i.

1. Put β = 9/(4y), X = βr² and v = √(1 + X). Cauchy's inequality with the function ξ_i v φ gives 1/J_i ≤ 4W_i/V_i², where W_i = ∫ξ_i²(1 + X)|φ|² and V_i = ∫(v + βξ_i²/v)|φ|². The W_i add up to 1 + βy = 13/4 exactly.
2. For X ≥ 0 we have v ≥ 1 + (209/432)X − X²/12 and v + X/v ≥ 1 + (155/144)X − X²/12. With v = 1 + z these say that 36z³ + 144z² − 65z + 14 and 12z⁴ + 60z³ − 59z² − 129z + 122 are positive for z ≥ 0. For the first, 65² < 4·14·144. The second equals (z − 21/20)²(12z² + 426z/5 + 10669/100) + 279z/250 + 174971/40000.
3. The mean of X is β and the mean of X² is 9β/4. So V_i ≥ 1 + (8/27)(1 + 2t_i)β, and V_i² ≥ (32/27)(1 + 2t_i)β. The factor 1 + 2t_i cancels the 4t_i + 2 in the sum. This gives yS ≤ (27/(4β))(13/4) = 39y/4.

**Checks.** The two polynomial identities and their positivity were verified in exact arithmetic. On 1500 random functions of two variables, the bounds for J_i and V_i held and S was at most 8.60.

**How sharp.** The method cannot give less than about 8.85 (numerical). Better choices of the numbers in step 2 would give about 9.65 at most. For balls S tends to 8.

## Eleventh reading, 29 December: the pasted report on the four companion drafts

Read by Claude against the current sources. Section and theorem numbers are those of the drafts at 20:50. The mathematical verdict and the use to make of each item are given. No new literature search was made for this entry.

### New result from item 2.4: the exceptional set has diameter at least 120 degrees

The report suggests diam Z ≥ π/2 for tex/sign-domains.tex. That is true, and already follows from Corollary 6.3, because dist(Z, ιZ) = π − diam Z. A short argument gives the sharp value.

**Proposition.** Let C be a link in S³, disjoint from ιC = −C, with lk(C, ιC) ≠ 0. Then there are x, y, z in C with 0 in the convex hull of {x, y, z}. Hence diam C ≥ 2π/3, and this is sharp. For the set Z of Theorem 6.1 it follows that diam Z ≥ 2π/3 and that Z contains three points with 0 in their convex hull.

**Proof.** By bilinearity some components K, K′ of C, possibly equal, satisfy lk(K, ιK′) ≠ 0. Fix x in K. If C contains an antipodal pair there is nothing to prove, but this is excluded by C ∩ ιC = ∅. So the shortest geodesic from x to y is unique for each y in K and depends continuously on y. Moving along these geodesics contracts K to x. Since the linking number is not zero, the contraction meets ιK′. So some −z with z in K′ lies on a geodesic from x to y, which means z + αx + βy = 0 with α, β ≥ 0 not both zero. If all inner products among x, y, z exceeded −1/2, then

|z + αx + βy|² > 1 + α² + β² − α − β − αβ = ½[(1−α)² + (1−β)² + (α−β)²] ≥ 0,

a contradiction. For Z, apply this to links in neighborhoods shrinking to Z and pass to a limit by compactness.

**Sharpness.** The curve K(t) = (√(2/3) e^{it}, √(1/3) e^{2it}) has inner products (2/3)c + (1/3)(2c² − 1) with c = cos(s−t), with minimum −1/2 at c = −1/2. So its diameter is exactly 2π/3. K and −K are parallel curves of type (1,2) on a torus, so their linking number is ±2. A numerical Gauss integral gives −2.0000. Thus 2π/3 is the best consequence of the linking condition alone. It does not show that the sign domains attain it.

**The connected subset.** The bound in Corollary 6.3 for a connected subset cannot be improved to a constant by this route. Take a small circle K₁ near a point p and a small circle K₂ near −p with K₁ and ιK₂ linked once. Then C = K₁ ∪ K₂ has lk(C, ιC) = ±2, while each component is as small as we like. The report's argument treats Z as if it were connected.

### The other items

| Item | Verdict | Reason |
|---|---|---|
| 1A, Theorem 1.6 by hand | Aim sound, argument wrong as written | It proposes to prove Δ(7.5) < 30, but Δ(7.5) = 30.0460. The tail alone therefore does not decide d = 17. Degree n = 25 does, with G − 1 = −0.00879. At d = 16 the smallest margin over 3 ≤ n < 200 is 0.0015, at the end of that range. Monotonicity of G_n − 1 in d at fixed n is seen numerically for n = 3 and 30. The report states it without proof. Codex's reduction to five root brackets is the better route. |
| 1B, one bound for all orders 1/2 to 4 | Not a proof | No explicit constant is given. Codex reports a table-free argument. |
| 1C and 2.1, conformal maps, Blaschke and Grunsky | Not usable | Our proof does not use conformal maps. The biharmonic form is not conformally invariant, and the bound must cover domains with holes. The proposed trial (1 − \|z\|²)e^{iθ} has nonzero normal derivative on the circle, so it is not in H²₀. Tanaka's vibration constant is 5.002, not 4.846. |
| 2.2, buckling constant | Already done | Theorem `asymptotic` covers p = 2 and p = 4 with two terms. |
| 2.3, order 0.498 by a logarithmic barrier | Not supported | The coefficient of log w must be cancelled by the first barrier. An extra gain near w = 0 does not help where the inequality is tight. A linear program over six barriers (j = 1, 3, 5, each with midpoint or mean) raises the coefficient 1/25 to at most about 0.084. The present proof would need about 0.6 for order 0.498. With 0.084 it would reach about 0.4997, so the change is not worth making. |

The linear program is numerical and covers only these six barriers.

## Twelfth reading, 29 December: the rewritten Sections 5 and 8 of tex/plate-ratios.tex

Read by Claude while Codex was still editing, so a final comparison with the released file is needed.

**Verdict: correct as read.** Each step was rederived by hand. The items below were also checked by computer.

1. *Vibration for ν ≤ 4 without a table.* The coefficients r_m, the sign Φ_s(2) < 0 and the monotonicity in s hold down to s = 0. The bounds b ≥ 8 + 5s/3 and H(b₀) ≤ 8 + 8s/3 hold. The identity in `smallexplicit` is exact. Its last comparison is 2(531 + 621s − 16s² − 40s³) ≥ 0. The computed K_s⁴/(16A_s) rises from 1.0871 at s = 0 to 1.5315 at s = 5.
2. *Explicit gain for ν ≥ 9/2.* The chain S ≤ 2R, S_h − S ≥ h/R_h, D_h ≥ a/(2R_h), L ≥ ah/(4R R_h²) is right, and 89m²/9 − 42m − 33 > 0 from m = 11/2. So D₄(d) ≥ 3/(2d) in every dimension. Computed values of D₄ are far larger, for example 6.13 at d = 3 and 2.42 at d = 50.
3. *Threshold at dimension 16.* The derivative formula for F and the slope condition are exact identities. The polynomial P has degrees 10 and 9. The three coefficient minima are 163.008, 27.712 and 155.560, so the stated bounds 163, 27 and 155 hold. The root brackets and the value −0.00853 for d = 17 are right. The concavity bounds on x and Δ were derived by hand and sampled at six orders.

What still uses a computer in this part: five Bessel brackets and one polynomial expansion for the threshold, and Arb enclosures for the bound 3/5 in dimensions 9 to 1024.

### The released versions

Compared by Claude after Codex released all files. Sources: plate-ratios e36379c05b75c87c, sign-domains bcc78efdfd7d2d8b, power-heat 0aab79cbdff54e6c, half-order-shift 3a6df2b5355ed6de.

- *Plate ratios.* Sections 5 and 8 agree with the text read above. The proof of the 39/4 bound in Theorem 13.7 agrees with the tenth reading. **OK** for these parts.
- *Sign domains.* Proposition 6.4 states the 120 degree result correctly, and Codex's proof is a valid version of the one above. I also rederived Lemma 5.1, which the draft lists as awaiting verification. The lines of v_x and v_{−x} are independent. So A_x − A_{−x} has one positive, one negative and one zero eigenvalue off Z ∪ (−Z). Its largest eigenvalue is repeated exactly on Z. **OK** for Section 5 and Proposition 6.4.
- *Power potentials.* The clarified passages in Section 3 (derivative in the exponent, transport identity, Hardy step) and the two clamped traces in Section 8 are correct. The turning point argument in Section 7 was read only in part this time.
- *Half-order shift.* The remark M(t) ≥ 1 and the reuse of B are correct. The rest is as read earlier.

Checks run: plate, planar certificate (51 cells, both negative controls rejected), half-order, power (--quick) and the shared heat check. All passed. README page links for Sections 5, 8, 13, 13.7 and 14 are right.

## Thirteenth reading, 29 December: consecutive eigenvalues in curved spaces

By Claude. Source: tex/sign-domains.tex, new Section 4. **Not yet reviewed by Codex.**

**Result.** Suppose λ₂(D) ≤ G(λ₁(D)) for every connected open subset D of Ω, with G nondecreasing and G(λ) ≥ λ. Then λ_{m+1}(Ω) ≤ G(λ_m(Ω)) for m ≤ 4, on any Riemannian manifold and with a bounded potential. The known first-ratio theorems supply a sharp G in three cases.

| Setting | Source for m = 1 |
|---|---|
| Hyperbolic space | [Benguria and Linde, Theorem 1.1](https://arxiv.org/pdf/math-ph/0511045#page=1) |
| Domains in a hemisphere | Ashbaugh and Benguria, Trans. AMS 353 (2001), as quoted in [Benguria and Linde, p. 2](https://arxiv.org/pdf/math-ph/0511045#page=2) and [Edelen, Theorem 1.3](https://arxiv.org/pdf/1503.06904#page=2) |
| −Δ + κ\|x\|^α with α ≥ 2 | [Benguria and Linde, Corollary 2.1](https://arxiv.org/pdf/math-ph/0511032#page=3) |

In hyperbolic space the bound is sharp for every m ≤ 4 and every size. In dimension three it is explicit, and it gives λ_{m+1} − λ_m ≤ (2/π + o(1))(λ_m − 1)^{3/2} as λ_m tends to 1.

**Why the proof carries over.** The sign-set argument uses the Euclidean theorem only through G. The rest is the additivity of the form on disjoint sets, a positive first eigenfunction, and the two-sphere of parameters.

**Numerical test.** Shells and balls in H³, S³ and for |x|² in R³, and disjoint unions of up to three of these in H³ (25 random cases each). The bound held for m ≤ 4 in every case. The largest quotient for m ≥ 2 was 0.88.

**Literature.** For m = 2, 3 the older nodal argument gives more, λ₄ ≤ G(λ₂), so only m = 4 needs the new argument. These papers on higher ratios treat Euclidean space only: [Song and Zhang](https://arxiv.org/abs/2610.31088), [Shi](https://arxiv.org/abs/2612.08066), [Huang, Song, Zhou and Zou](https://arxiv.org/pdf/2611.40467#page=2) (plane, every m), [Le](https://hexagonmath.org/pdf/2612.06842v2#page=1) (dimension three, every m, with an earlier proof by Badalov) and [He, Tang and Zhang](https://arxiv.org/pdf/2609.26198#page=2) (counterexamples for λ_{2m}/λ_m). I searched their text for hyperbolic space, hemispheres and manifolds. The web searches and 437 Hexagon records gave no curved version beyond m = 1. I have not read the 2001 paper in full, and Zenodo and MathSciNet were not searched. Priority is open.

**Correction to the draft.** It did not mention that the plane and dimension three are settled for every index. It now does.

**Next.** Try every index in H³. Le's proof uses elementary radial functions and quaternions, and the radial functions in H³ are elementary too.

## Fourteenth reading, 29 December: Codex's vibration constant 435/46

By Claude. Text read: the last section of [the Ashbaugh notes](ashbaugh-ratios.md), "A radial test with two formulas for the vibration sum".

**Verdict: OK.** The bound Σ_{i=1}^d λ_{i+1} ≤ (d + 435/46)λ₁ holds in every dimension d ≥ 2. It improves 39/4 = 9.75 to 9.4565. I rederived each step by hand: the three inequalities (R), including the range where v = 1, the moments of X, and the cancellation of 1 + 2t_i. Checked exactly: the equation B + 2xB′ = L + 2ax, the matching at 1/2 and at 2, the cubic and the final constant. On a grid of 400,001 points up to x = 40 the three inequalities hold to rounding error.

The proof is as short as the one in Theorem 13.7 and can replace its first part. The limit of this method is about 8.85.

## Fifteenth reading, 29 December: last referee check and literature search

By Claude, before the commit.

**Codex's last edits: OK.**

- *Plate ratios, source 9f99049fd6a01169.* Theorem 13.7 now has 435/46 with the proof read above. In Section 7 I rederived the two integrations behind (7.1), the lower bound for k₁² − k₀² and the trial bound for k₁. The six columns of the table pass in exact arithmetic, with smallest product 1.00144 against the stated 1.001. The count 90,938 is right. The new statement is D₄(d) > 3/5 for d ≤ 1104 and D₄(1105) < 3/5. I did not rederive the separate argument for d = 9 and 10.
- *Sign domains, Section 4.* The adjustment of the radius for exact sharpness in hyperbolic space is correct. I then added the theorem number for the hemisphere and the explicit bound λ_{m+1}/λ_m ≤ 2(d + 1)/d there for m ≤ 4.
- All five checkers pass.

**Literature.** Five web searches, and the papers below opened.

| Topic | Closest source | Overlap |
|---|---|---|
| Hemisphere, m = 1 | [Ashbaugh and Benguria, Theorems 1.1 and 1.3](https://arxiv.org/pdf/math/0008088#page=4) | The input we need, now confirmed in the original. No result for higher m stated. |
| Hyperbolic gaps, every index | Cheng and Yang 2009, quoted in [Luo, (1.5)](https://arxiv.org/pdf/2604.20343#page=2) | Σ(λ_{k+1} − λ_i)² ≤ 4Σ(λ_{k+1} − λ_i)(λ_i − (n−1)²/4). Holds for every k. For k = 1 it bounds the gap by a multiple of the distance to the bottom. Ours is of order 3/2 in that distance, for m ≤ 4 in dimension three. |
| Consecutive gaps on manifolds | [Chen, Zheng and Yang](https://arxiv.org/pdf/1309.7446#page=1) | Order in k. Constants are not sharp. Only the introduction read. |
| 120 degree bound | [Lim, Mémoli and Wang](https://arxiv.org/pdf/2612.10355#page=1) and Adams, Bush and Frick, [arXiv:1907.06276](https://arxiv.org/abs/1907.06276) | The angle 2π/3 is also the first scale at which thickened circles receive odd maps from S² and S³. The first paper does not mention linking numbers. The second I saw only in search extracts. No antipodal linking version found. |
| Vibration sum | [Jost, Li-Jost, Wang and Xia](https://arxiv.org/abs/0910.2067) and [Cheng, Huang and Wei](https://arxiv.org/abs/0906.5192) | Known already. No constant below 24 found for the plain sum. |
| Local maximality of the ball for plates | [Counterexamples for buckling](https://arxiv.org/abs/2611.13018) and [for vibration](https://arxiv.org/abs/2611.17606) | These use holes near the boundary. No local result under smooth perturbations found. |

Zenodo and MathSciNet were not searched. Priority stays open.

## Sixteenth reading, 29 December: every index in hyperbolic three-space

By Claude. This records a new result and four referee checks.

**Result.** For every nonempty bounded open set in H³ and every m, λ_{m+1}(Ω) ≤ λ₂(B), where B is the geodesic ball with λ₁(B) = λ_m(Ω). The proof is in [Section 5 of the sign-domain draft](../papers/sign-domains.pdf#page=5). It is computer assisted for balls of radius below 12 and by hand from 12 on. The earlier version stopped at m = 4. Status: candidate, waiting for an independent reading.

**How it goes.**

1. Le's quaternion trial functions and his common centre work in H³ with r replaced by sinh r in the angular terms.
2. All radial inequalities follow from one pointwise condition and two conditions on the radius (Proposition 5.2). The angular degree is treated as a real number there, which removes a case distinction.
3. The pointwise condition follows from X_ℓ > 0 at two values of ℓ (Lemma 5.3). X_ℓ is an explicit function and is affine in ℓ.
4. A product formula without singularities (Lemma 5.4) makes the interval check short. [The checker](../python/check_hyperbolic_index.py) covers 0 ≤ R ≤ 12 with 625 radius boxes and 27,576 inner boxes in about a second. It includes R = 0, which is the Euclidean case. I also ran a version up to R = 40, which passed.
5. Codex proved the case R ≥ 12 by hand.

I compared the displayed formula for X_ℓ, the identity for B₁ and the function used in (I) with direct values in 40-digit arithmetic. They agree.

**Referee checks of Codex's new work.**

| Item | Verdict | What I checked |
|---|---|---|
| [Radii from 12 on](ashbaugh-ratios.md#every-index-near-the-spectral-bottom-in-hyperbolic-three-space) | OK | All four steps of (H), the numbers at R = 12, the exterior cost, the block bound for large degrees and the degree argument. |
| [Spherical cap of radius π/4, every index](ashbaugh-ratios.md#all-indices-on-a-spherical-cap) | OK | The count giving R ≤ .45 for m ≥ 5, the equation for rq and the single crossing, the lower polynomials, the exterior test, and the centre. The step showing that the centre lies within π/2 of every point is correct. The rational checker passes. |
| Plate ratios, Theorem 12.2 (double second level at an analytic convex maximizer) | OK | Every line, including the sum over coordinates for vibration and the comparison with the ball. |
| Plate ratios, Theorem 13.7 (120/13) | OK | The weighted square, the reduction to t = 0 and t = x, and both quartics in exact arithmetic. |
| Plate ratios, Section 7 (shorter certificate) | OK | The integrals of the new trial function. The checker passes. |
| [Linked family on connected components](ashbaugh-ratios.md#a-linked-family-on-connected-components) | OK as read | Semicontinuity, the antipodal count, continuity of the second line and the matrix with weights. This strengthens the necessary condition and does not give a contradiction. |

**Literature.** One more web search, the newest 100 Hexagon records in each of spectral theory, differential geometry and analysis of PDE, and an arXiv query that returned nothing. No version for every index in a curved space turned up. The closest are [Le](https://hexagonmath.org/pdf/2612.06842v2) and [Huang, Song, Zhou and Zou](https://arxiv.org/pdf/2611.40467), both Euclidean, and [Edelen](https://arxiv.org/pdf/1503.06904) for the first pair in curved spaces. Zenodo and MathSciNet were not searched. Priority is open.

**Still open.** A hand proof for R < 12 (Codex reports one up to R = 1/4, not yet written up), the whole hemisphere of S³, and the hyperbolic plane, where the complex numbers of the planar proof may play the role of the quaternions.

## Seventeenth reading, 29 December: the hyperbolic plane and two new hand proofs

By Claude. Source of the draft: 21aecb8f3f87df69. Checkers: [hyperbolic](../python/check_hyperbolic_index.py) c925bde2db776069 and [rational](../python/check_spherical_ppw.py) 1ac3651c616643b4.

**New result.** [Theorem 7.1](../papers/sign-domains.pdf#page=15): for every nonempty bounded open set in H² and every m, λ_{m+1}(Ω) ≤ λ₂(B), where B is the geodesic disk with λ₁(B) = λ_m(Ω). It is sharp for every m. Near the bottom of the spectrum the gap λ_{m+1} − λ_m is at most (4/π + o(1))(λ_m − 1/4)^{3/2}. Status: candidate, computer assisted for disks of radius below 12, waiting for an independent reading.

**How it goes.**

1. The complex multiplier and the common centre of Huang, Song, Zhou and Zou carry over. The needed facts are two conditions on the radius and one pointwise inequality (Proposition 7.2).
2. The orthogonality condition may use any radial weight, since multiplication by a unit complex number can always be arranged. With the weight 2a² − η the step for degree zero has a short proof at every radius, by an identity of Pohozaev type.
3. The pointwise inequality is affine in the angular degree, so two values are enough. The value n = 1 is done by hand for every radius (Lemma 7.4).
4. For the other value, n = c, a function V of r and the logarithmic derivative of the ground state must decrease at each of its zeros (Lemma 7.5). For R ≤ 6 the program checks this over a whole proved range of that derivative, so no differential equation is solved by computer. For 6 ≤ R ≤ 12 it checks inequalities in one variable. From 12 on the proof is by hand.

I tested the identities in the section by integrating the radial equations at R = .3, 1, 2.2, 3.5, 5 and 8. They agree to the digits printed. One error in my checker was found and fixed before release: a lower bound was evaluated at the wrong end of a radius interval. Codex ran an earlier version of the checker with the same counts and corrected two points in my text, the behaviour as R → ∞ and the description of c.

**Referee checks of Codex's new work.**

| Item | Verdict | What I checked |
|---|---|---|
| [H³ by hand at every radius](../papers/sign-domains.pdf#page=8) | OK | The reduction to the set where q sinh r < 1, monotonicity of D, h and U, the chord bound with its loss .11, the substitution leading to B, both exterior conditions, and all zones for R ≥ 5 with their numbers at 5. The table agrees with direct values to 5·10⁻⁵. Direct evaluation at 66 radii and 39 points each found no exception. The rational checker passes. |
| [Hemisphere of S³, every index](../papers/sign-domains.pdf#page=11) | OK | The fold: metric, ΔF, the mixed term, its cost, the two fibre inequalities and the trace θ/π. The angular weights for degrees 1 to 4 and 5 and above, both rows for V, the jump, the strip near R, and the centre on the boundary of the hemisphere. Direct evaluation at 120 radii and degrees up to 3000 agrees with every stated bound. |
| [Deficit and link](../papers/sign-domains.pdf#page=24) | OK | The rotation of axes, both choices of length, Corollary 11.2 (1/40), the margin 1/39 and the passage to merging components. The larger margin follows from the cited sum inequality as stated. I did not check that preprint. |

**Literature.** Two more web searches, an arXiv query and the newest 100 Hexagon records in each of spectral theory, differential geometry and analysis of PDE. No version for every index in the hyperbolic plane, in H³ or on a hemisphere turned up. The closest remain [Huang, Song, Zhou and Zou](https://arxiv.org/pdf/2611.40467) and [Le](https://hexagonmath.org/pdf/2612.06842v2), both Euclidean, and [Ashbaugh and Benguria](https://arxiv.org/pdf/math/0008088) and [Edelen](https://arxiv.org/pdf/1503.06904) for the first pair in curved spaces. Zenodo and MathSciNet were not searched. Priority is open.

**Still open.** A hand proof for H² below radius 12, spherical caps in S², dimension four and more, and the fifth ratio in dimension five and more.

## Eighteenth reading, 29 December: the hemisphere of S² and the hyperbolic plane by hand

By Claude. Both results are in the [sign-domain draft](../papers/sign-domains.pdf). They are candidates waiting for an independent reading.

**New results.**

1. [Theorem 8.1](../papers/sign-domains.pdf#page=21): for every nonempty open subset Ω of an open hemisphere of S² and every m, λ_{m+1}(Ω) ≤ λ₂(B), where B is the geodesic disk with λ₁(B) = λ_m(Ω). The proof is by hand. I do not claim that it is sharp for a fixed m ≥ 5.
2. The hyperbolic plane no longer needs the interval computation. Up to radius 6 the pointwise inequality follows from [explicit barriers on ten intervals](../papers/sign-domains.pdf#page=19), each a linear function near the centre and a quadratic times 1 − x further out. What remains for the reader is a table of ten lines, polynomials of degree at most eight and the two levels at eleven radii.

**What made the second proof short.** The equation for rq is compared with a barrier from the centre outwards on [0, x₀], and from the boundary inwards on [x₀, 1]. No matching condition at x₀ is needed. The correction e to the ground state satisfies 0 ≤ e/x ≤ ν₁/2, where ν₁/2 is the value of e/x at the centre. This follows from a single sign change. One bound from the power series of sinh² handles the curvature.

**Checks.** The [rational checker](../python/check_spherical_ppw.py) verifies all signs exactly, with the levels changed by .001 in the bad direction. The least margins are .078, .063, .027 and .045 inside and .13 outside. The [ball arithmetic program](../python/check_hyperbolic_index.py) certifies the level table to .0006. I also integrated the radial equations at 60 radii and 150 points each. The two bounds for e, the barrier, X_c > 0 and the final inequality at degree c hold at every point.

**Referee check of Codex's proof from radius 6: OK.** I checked the two phase barriers with their behaviour at the singular end, the bound R³δ ≥ 19 (the numerical minimum is 19.285), the forward estimate, the backward estimate with J and its log concavity, and the four endpoint products (1.107, 1.023, 1.016, 1.153 at R = 6). The smallest product on a fine grid is 1.0164.

**Literature.** The searches in the seventeenth reading included hemispheres and gave no version for every index on S² either. Zenodo and MathSciNet were not searched. Priority is open.

**Codex's extension of Theorem 8.1, checked as a sketch: OK.** Codex replaces the hemisphere by any open set that contains no pair of antipodal points. I checked these steps. The multiplier with radial weight g(min(r, π − r)) is continuous in the centre A, since g vanishes at zero, and it is odd under the antipodal map. Folding U to the near hemisphere keeps the three quadratic forms, since the two pieces have disjoint supports, and the near estimate already allows a free value at the equator. The determinant of M(A) is a section of the m-th power of the tangent line bundle, whose degree is 2m, so it vanishes somewhere. Odd harmonics have degrees 1 and 3, so λ₄(Ω) ≥ 12 and the condition on the radius holds from m = 4 on. For m ≤ 3 the argument uses a remark of Ashbaugh and Benguria that I have not reread. The simpler exterior estimate is also right, with least value .13 at b = 1.

**Still open.** Dimension four and more in curved spaces, a proof of the level table without a computer, sharpness on the hemisphere for fixed m ≥ 5, and the fifth ratio in dimension five and more.

**Former computer-assisted step.** The flow certificate in the ball arithmetic program rests on the following text, which the draft no longer contains. Labels refer to Section 7.

```tex
\begin{lemma}\label{oneflow}
Let $c>1$, $\mu=c-1$, $x=s^2$, $\tau=T/s$ and
\[
 e=\frac{\delta x+\mu}{2x\tau+\sqrt{4x^2\tau^2+\mu(\delta x+\mu)}},\quad k=4\tau e-\delta,\quad h=2\tau e-\delta,\quad F=\lambda_1-2\tau\cosh r+x\tau^2 .
\]
Suppose $(c+3)\lambda_1>(c+1)\delta$ and $\delta\sinh^2R>1+3c$. If the function
\[
 V=2(\cosh r+e)k+2\mu eh+4x\tau\Big(\frac k\mu+h\Big)+4eF
\]
has $V'<0$ at each of its zeros in $(0,R)$, then $X_c>0$ on $(0,R)$.
\end{lemma}
\begin{proof}
The number $e$ is the positive root of $\mu e^2+4x\tau e=\delta x+\mu$. Hence $X_c$ has the sign of $D=sq-e$. From \eqref{planeric} and $s\tau'=F$ one gets
\[
 D'=ND+\frac{sV}{2\mu e+4x\tau}
\]
with $N$ continuous on $(0,R)$. By assumption $X_c$ is positive near both ends, where its limits are $\frac12((c+3)\lambda_1-(c+1)\delta)$ and $\frac13(\delta-(1+3c)\sinh^{-2}R)$. At a first zero of $D$ we would have $V\le0$. Then $V<0$ afterwards, so $D<0$ up to $R$, a contradiction.
\end{proof}

\subsection*{Radii up to 6}
For each of its radius intervals the program below fixes one number $c$, the larger of $2.01$ and a three-decimal value near $2.2\lambda_1/\delta$ at the middle of the enclosures. All conditions on $c$ are checked for this constant on the whole interval. The derivative of $V$ along the solution is explicit in $r$, $\tau$, $\lambda_1$ and $\delta$, since $s\tau'=F$. We use
\begin{equation}\label{taurange}
 \frac{\lambda_1}{2\cosh r}\Big(1+\frac14\Big(1+\frac{\lambda_1}2\Big)\tanh^2r\Big)\le\tau\le
 \frac{\alpha J_1(\alpha r/R)}{rR\,J_0(\alpha r/R)}+\frac16 .
\end{equation}
For the lower bound insert $T_0=\frac12\lambda_1t(1+\frac14(1+\frac12\lambda_1)t^2)$ with $t=\tanh r$ into \eqref{planeric}. The defect $\lambda_1-CT_0+T_0^2-T_0'$ is positive. For the upper bound compare $w$ with $w_2=\sqrt rJ_0(\alpha r/R)$. The difference of the two potentials, $a^2-\alpha^2R^{-2}+\frac14(S-r^{-2})$, increases, and its integral against $ww_2$ is zero. So $w'/w\ge w_2'/w_2$, and $T$ exceeds the flat value by at most $\frac12(C-\frac1r)\le\frac16r$.

For each $R$ the program \path{python/check_hyperbolic_index.py} verifies in ball arithmetic that at every $0\le r\le R$ and every $\tau$ in the range \eqref{taurange}, either $V\ne0$ or $V'<0$. So the solution $\tau(r)$ itself is not needed. In the variable $1/(R^2\tau)$ everything is regular for $0\le r\le R$ and $R\ge0$. For $n=0,1$ the regular mode at level $\lambda$, divided by $s^n$ and normalized at zero, is
\[
 {}_2F_1(n+\tfrac12+\xi,n+\tfrac12-\xi;n+1;-\sinh^2(r/2)),\qquad \xi^2=\tfrac14-\lambda ,
\]
by substitution. The program bisects its first zero in the spectral parameter at $r=R$, using the brackets in Lemma~\ref{levels} enlarged outwards by less than $.002$ in scaled units. Up to radius six these exclude the next level in the same angular order. Indeed the scaled second levels are at least $R^2/4+j_{0,2}^2$ and $R^2/4+4\pi^2$, by the same potential comparisons, and $j_{0,2}>\beta$. On a radius interval it uses that $\lambda_i$ decreases and $R^2\lambda_i$ increases in $R$. The latter follows from $0\ge\partial_R(R^2\sinh^{-2}(Ry))\ge-\frac23R$ for $0<y<1$. It also verifies \eqref{planeout} and the two assumptions of Lemma~\ref{oneflow}, the second of which implies $\delta\sinh^2R-1>2c$.

The run uses 245 radius intervals and 1,754,856 inner boxes up to radius 6. A separate test on $[6,12]$ checks an earlier argument independently of the proof below.
```

## Nineteenth reading, 29 December: every index in higher dimensions

By Claude. Scope: Codex's version 3c0330b17629f070 of [tex/sign-domains.tex](../tex/sign-domains.tex), a search for every-index results, and the new [Section 9](../papers/sign-domains.pdf#page=30) (current source c6ed1033009275d6).

### Referee verdict on Codex's additions

No errors found. OK on the four items below, PARTIAL on Proposition 4.3.

1. Rational level proof in Section 7. Checked the change of variable $z=\tanh^2(r/4)$, the operator $L$, the residual factor $L/(4(1+z))$, the energy estimate with its constant $B$, and the bounds $2B$ and $2B/(l(1-u))$.
2. Theorem 8.1 ($S^2$ without antipodal pairs). Checked the reflected multiplier and its continuity at $-A$, the disjoint supports, winding $2m$, $\lambda_4\ge12$ from odd harmonics, the example band that lies in no hemisphere, and the shorter interior and exterior barriers.
3. Theorem 8.2 ($S^3$ without antipodal pairs). Checked the comparison for the even trace, $P_2'(R)>0$, the margins in degrees two and four, the odd family on $S^4$, and $\binom{4m}4\equiv m$ modulo two.
4. The remark of Ashbaugh and Benguria is used only for the first three indices.
5. Proposition 4.3 (strictness for indices two through four). Read once. The dimension count and the special case $d=2$, $m=4$ look right. I did not rebuild every case.

[check_spherical_ppw.py](../python/check_spherical_ppw.py) and [check_hyperbolic_index.py](../python/check_hyperbolic_index.py) both pass.

### Literature: flat space at every index

I read He's paper and the main text of Wu and Peng for overlap. I did not referee either. The others are recorded from their pages or abstracts.

| Source | Scope | Overlap with our draft |
|---|---|---|
| [He, 15 December](https://doi.org/10.5281/zenodo.25226606) | $\mathbb R^d$, dimensions 3 to 9. Lemma 2 on p. 2 finds the centre with Clifford matrices. | We use this lemma in Section 9 and cite it. No curved spaces. |
| [Wu and Peng, 26 December](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14) | Dimensions 2 to 14, with an obstruction to their method from 17 | No curved spaces |
| [Kuang, 23 December](https://github.com/fykuang02/PC-3120) | Dimensions 4 and 5 | None found |
| Eriksson (ARR-2026-684QW97AW58S4ASC on airr.science) and Ye (Zenodo 25340958) | Dimensions 4 to 6, and dimension 9 | Flat |
| [Le](https://hexagonmath.org/pdf/2612.06842v2) and Badalov | Dimension 3 | Le's method is the basis of Sections 5 to 7 and is cited |
| [Nie, 27 December](https://github.com/GhoulRabbit/uniform-stability-consecutive-dirichlet-ratios) | Uniform stability, dimensions 2 to 14 | Flat |
| [Park, arXiv 2606.10416, p. 4](https://arxiv.org/pdf/2606.10416) | $\lambda_2-\lambda_1=4\pi^2/((n-1)R^3)+O(R^{-4})$ for hyperbolic balls | This is the gap expansion (9.2). Cited. |

So flat dimensions 3 to 14 should not be pursued as new work here. Web, arXiv, GitHub and Hexagon searches gave no every-index result in hyperbolic space or on spheres. Zenodo's own search and MathSciNet were not available. Priority is open.

### Theorem 9.1

For each $d\ge2$ the comparison $\lambda_{m+1}(\Omega)\le\lambda_2(B)$ holds at every index once $\lambda_m$ is close enough to $(d-1)^2/4$. The gap satisfies $\lambda_{m+1}-\lambda_m\le(4/((d-1)\pi)+o(1))(\lambda_m-(d-1)^2/4)^{3/2}$ uniformly in $m$ and the domain, with the best constant for every $m$. The proof is by hand. It gives no explicit value for the threshold $\Lambda_d$.

I went through every displayed identity a second time after writing. I also solved the radial equations for $(d,R)=(4,8),(4,12),(4,30),(5,15),(5,35),(7,25),(7,50),(12,75)$. All conditions hold there. The minimum of $s^2q\,d_n/n$ is one, attained at the centre. This is a check by the author of the section, so an independent review is needed.

Steps where an error would matter most:

1. The bound for the last piece in Lemma 9.2, where $d_n$ is large and $q$ is small.
2. Degrees $n>c$ in (II), where $\beta_n=c_n/c-(d-2)$.
3. Inequality (I), in particular the boundary term $\theta N\kappa\sinh^NR\,v(R)^2$ and the sign of $\mathfrak F(y_0)$.
4. Lemma 9.3 for odd $d$, where the family is extended by $tI+M(A)$ and the homotopy on the large sphere is only stated.

### Radii that are not large

Numerical evidence only, from finite element solutions of the radial problems. A constant $\theta$ that works seems to exist at every tested radius from .01 to 5 in dimensions 4, 5 and 6, with degrees tested up to 300. In dimension 7 it fails near radius zero when $g=1$ outside the ball. In $\mathbb H^4$ the simple pointwise criterion is enough from about $R=1.5$. For smaller balls it fails and (I) to (III) need a finer proof.

### Open

1. A proof at every radius in $\mathbb H^4$, then $\mathbb H^5$ and $\mathbb H^6$.
2. An explicit $\Lambda_d$.
3. Even $m\ge6$ on $S^3$ without antipodal pairs.
4. Hemispheres of $S^d$ for $d\ge4$, where the Clifford lemma should also apply.

### Response to an outside review of three drafts

By Claude. The review covers [sign-domains](../tex/sign-domains.tex), [plate-ratios](../tex/plate-ratios.tex) and [power-heat](../tex/power-heat.tex). It gives a favourable summary and editorial notes. It reports no error and does not show a step by step check, so it does not count as an independent referee report. It does not mention Section 9 of the sign draft.

1. Notation in the sign draft ($a$ and $A$ in Sections 2 and 5). Harmless, as the review says. No change.
2. Titles without citations. Fixed. The plate draft now cites the heat draft (Section 9) and the power draft (Section 8). The power draft cites the plate draft (Section 12). The entries follow the style of the other drafts, "companion draft, December 2026", and can take identifiers later.
3. Checker names. `check_ashbaugh_ratios.py` and `check_planar_certificates.py` match the files. `exact_threshold` is a function in the first one, as the text says. The 81,372 comparisons were recounted. The certificate commit b1af94d in the bibliography is the one in the checker. Both programs pass.
4. Supplementary files for the sign draft. `check_spherical_ppw.py` and `check_hyperbolic_index.py` exist but are not yet committed. Anyone receiving the sign draft needs both.

The section numbers in the review differ from the current files. The universal plate bounds are in Section 13, and the oscillator, crossing and tapered plate parts of the power draft are in Sections 6, 7 and 8.

## Twentieth reading, 29 December: all indices on the three-sphere

By Claude. Scope: Codex's version 32f4841299ca4926 of [tex/sign-domains.tex](../tex/sign-domains.tex), [Theorem 8.3](../papers/sign-domains.pdf#page=27) and the changes to [Section 9](../papers/sign-domains.pdf#page=30).

### Verdict

ISSUES on 32f4841299ca4926, one gap in the proof of (8.4), now repaired. After the repair I find no error in Theorem 8.3. OK on the changes to Section 9.

**The gap.** The proof of (8.4) ended with $\sin r/g\ge R(.60+.20x)$, $t(1-\cos r)\le Ryx/10$ and $g^2\ge x$. These give the claim only where $.2x^2\ge yx/10$, that is for $x\ge y/2$. Near the centre they do not. The inequality itself is true. With the exact radial functions the difference of its two sides is at least $.058Rx$ at $R=\pi/4$ and more at the four smaller radii tested. The repair uses $rq\ge(1-x)(1+x/5)$, which Section 6 already contains in a stronger form, and a concave quadratic polynomial. It is by hand.

### What I checked

1. The estimate (8.3). $\mathcal D^2=-\Delta+2\mathcal D$, the norm of $\mathcal D-1$, the commutator $J_A(3-2\mathcal D)$, and the bound $.66R$, which increases in $R$ and is .6587 at $\pi/4$.
2. The projected inner product. The minimum over $\sqrt{G+y/25}$ leaves $.20-.66^2/2.4-.6y/25>.003$. This is the tightest constant in the topological part.
3. The winding numbers. $PJ_AP$ is $\bar A$ times the fixed matrix $PXP$, which is invertible because the leakage is below one. A skew family that is invertible everywhere is homotopic to the identity.
4. The energy identity after (8.4). I recomputed the cross term, including the factor four, the completion of the square with $0\le L\le\lambda$, and $\pi^2(1+y/100)<10.320$.
5. The folded exterior form, both integrations by parts, the vanishing equatorial term, the coefficients 7.08, 2.42, 2, 21.26 and 6.07, the parity selection in the cross product, and the two angular weights.
6. The reduction to finitely many matrices. Concavity in $(p,p')$ and in $y$, the tail triangle, and the end conditions on the weights. A floating computation on a grid gives least eigenvalues .0196 and .0068 on $1\le b\le2$ and .0202 and .0076 on the tail. The exact checker passes. I did not write a second exact version.
7. Section 9. The phase shift $\arctan(k/\rho)$ between adjacent orders, the elimination of $R$, the expansion $2x+3x^2+(4-2\pi^2/3)x^3$, the case $\nu=\frac12$, the homotopy for odd $d$, and the symmetry of $K$.

Theorem 8.3 remains computer assisted at the 128 matrices. Priority is open.
