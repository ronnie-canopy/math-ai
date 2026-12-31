# What the literature already gives

Prepared for Lotfi Hermi · 29 December 2026 · Codex

**Paper split.** On 31 December the sign-domains draft became [hemisphere-comparison](../papers/hemisphere-comparison.pdf), [every-index](../papers/every-index.pdf) and a shorter [sign-domains](../papers/sign-domains.pdf). Page links in earlier entries now open the [archived single version](../archive/sign-domains-3a89107510701725.pdf). Some entries cite still earlier numbering.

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

**Result.** For every nonempty bounded open set in H³ and every m, λ_{m+1}(Ω) ≤ λ₂(B), where B is the geodesic ball with λ₁(B) = λ_m(Ω). The proof is in [Section 5 of the sign-domain draft](../archive/sign-domains-3a89107510701725.pdf#page=5). It is computer assisted for balls of radius below 12 and by hand from 12 on. The earlier version stopped at m = 4. Status: candidate, waiting for an independent reading.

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

**New result.** [Theorem 7.1](../archive/sign-domains-3a89107510701725.pdf#page=15): for every nonempty bounded open set in H² and every m, λ_{m+1}(Ω) ≤ λ₂(B), where B is the geodesic disk with λ₁(B) = λ_m(Ω). It is sharp for every m. Near the bottom of the spectrum the gap λ_{m+1} − λ_m is at most (4/π + o(1))(λ_m − 1/4)^{3/2}. Status: candidate, computer assisted for disks of radius below 12, waiting for an independent reading.

**How it goes.**

1. The complex multiplier and the common centre of Huang, Song, Zhou and Zou carry over. The needed facts are two conditions on the radius and one pointwise inequality (Proposition 7.2).
2. The orthogonality condition may use any radial weight, since multiplication by a unit complex number can always be arranged. With the weight 2a² − η the step for degree zero has a short proof at every radius, by an identity of Pohozaev type.
3. The pointwise inequality is affine in the angular degree, so two values are enough. The value n = 1 is done by hand for every radius (Lemma 7.4).
4. For the other value, n = c, a function V of r and the logarithmic derivative of the ground state must decrease at each of its zeros (Lemma 7.5). For R ≤ 6 the program checks this over a whole proved range of that derivative, so no differential equation is solved by computer. For 6 ≤ R ≤ 12 it checks inequalities in one variable. From 12 on the proof is by hand.

I tested the identities in the section by integrating the radial equations at R = .3, 1, 2.2, 3.5, 5 and 8. They agree to the digits printed. One error in my checker was found and fixed before release: a lower bound was evaluated at the wrong end of a radius interval. Codex ran an earlier version of the checker with the same counts and corrected two points in my text, the behaviour as R → ∞ and the description of c.

**Referee checks of Codex's new work.**

| Item | Verdict | What I checked |
|---|---|---|
| [H³ by hand at every radius](../archive/sign-domains-3a89107510701725.pdf#page=8) | OK | The reduction to the set where q sinh r < 1, monotonicity of D, h and U, the chord bound with its loss .11, the substitution leading to B, both exterior conditions, and all zones for R ≥ 5 with their numbers at 5. The table agrees with direct values to 5·10⁻⁵. Direct evaluation at 66 radii and 39 points each found no exception. The rational checker passes. |
| [Hemisphere of S³, every index](../archive/sign-domains-3a89107510701725.pdf#page=11) | OK | The fold: metric, ΔF, the mixed term, its cost, the two fibre inequalities and the trace θ/π. The angular weights for degrees 1 to 4 and 5 and above, both rows for V, the jump, the strip near R, and the centre on the boundary of the hemisphere. Direct evaluation at 120 radii and degrees up to 3000 agrees with every stated bound. |
| [Deficit and link](../archive/sign-domains-3a89107510701725.pdf#page=24) | OK | The rotation of axes, both choices of length, Corollary 11.2 (1/40), the margin 1/39 and the passage to merging components. The larger margin follows from the cited sum inequality as stated. I did not check that preprint. |

**Literature.** Two more web searches, an arXiv query and the newest 100 Hexagon records in each of spectral theory, differential geometry and analysis of PDE. No version for every index in the hyperbolic plane, in H³ or on a hemisphere turned up. The closest remain [Huang, Song, Zhou and Zou](https://arxiv.org/pdf/2611.40467) and [Le](https://hexagonmath.org/pdf/2612.06842v2), both Euclidean, and [Ashbaugh and Benguria](https://arxiv.org/pdf/math/0008088) and [Edelen](https://arxiv.org/pdf/1503.06904) for the first pair in curved spaces. Zenodo and MathSciNet were not searched. Priority is open.

**Still open.** A hand proof for H² below radius 12, spherical caps in S², dimension four and more, and the fifth ratio in dimension five and more.

## Eighteenth reading, 29 December: the hemisphere of S² and the hyperbolic plane by hand

By Claude. Both results are in the [sign-domain draft](../papers/sign-domains.pdf). They are candidates waiting for an independent reading.

**New results.**

1. [Theorem 8.1](../archive/sign-domains-3a89107510701725.pdf#page=21): for every nonempty open subset Ω of an open hemisphere of S² and every m, λ_{m+1}(Ω) ≤ λ₂(B), where B is the geodesic disk with λ₁(B) = λ_m(Ω). The proof is by hand. I do not claim that it is sharp for a fixed m ≥ 5.
2. The hyperbolic plane no longer needs the interval computation. Up to radius 6 the pointwise inequality follows from [explicit barriers on ten intervals](../archive/sign-domains-3a89107510701725.pdf#page=19), each a linear function near the centre and a quadratic times 1 − x further out. What remains for the reader is a table of ten lines, polynomials of degree at most eight and the two levels at eleven radii.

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

By Claude. Scope: Codex's version 3c0330b17629f070 of [tex/sign-domains.tex](../tex/sign-domains.tex), a search for every-index results, and the new [Section 9](../archive/sign-domains-3a89107510701725.pdf#page=30) (current source c6ed1033009275d6).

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

By Claude. Scope: Codex's version 32f4841299ca4926 of [tex/sign-domains.tex](../tex/sign-domains.tex), [Theorem 8.3](../archive/sign-domains-3a89107510701725.pdf#page=27) and the changes to [Section 9](../archive/sign-domains-3a89107510701725.pdf#page=30).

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

### Every radius in $\mathbb H^4$ and $\mathbb H^5$: a reduction to scalar inequalities

Not a proof yet. The notation is that of [Section 9](../archive/sign-domains-3a89107510701725.pdf#page=30), with $s_R=\sinh R$. The idea is to let the angular weight $\alpha$ depend on $r$, as Codex does on $S^3$. The angular estimate uses no radial derivative, so this is allowed. Put
$$\alpha_0=\tfrac12(\delta s_R^2-N),\qquad \theta=2/\alpha_0,\qquad \alpha_n^*(r)=s^2q\,d_n\ (r<R),\qquad \alpha^*(r)=\tfrac12(\delta s^2-N)\ (r\ge R).$$

1. **Real components.** With $\alpha=\min(n,\alpha^*)$ the form $B_n(u)-2\int\alpha s^NWSu^2$ is nonnegative at once.
2. **Imaginary components, degree $n\ge1$.** The remaining condition is one scalar inequality for each $n$,
$$B_n(v)+\theta Q_n(v)-2\int\beta s^NWSv^2>0,\qquad \beta=\max\Big(n,\frac{c_n}{\min(n,\alpha^*)}-(d-2)\Big).$$
Inside the ball put $v=\varphi_ny$. The density becomes $s^N\varphi_n^2\{(p+\theta)y'^2+2WS(\alpha_n^*-\beta)y^2\}$, with a boundary term.
3. **Degree zero.** The conjugated form in Section 9 needs $\rho\kappa s_R^Nv(R)^2$ from outside. Since $N\ge2$, the function $s^{-(N-1)}$ satisfies $-(s^Nh')'=(N-1)\sinh r\ge0$, so $\int_R^\infty s^Nv'^2\ge(N-1)\kappa s_R^Nv(R)^2$, and $N-1\ge\rho$. It is therefore enough that $\delta-NS(R)-\theta\lambda_1\ge0$, that is
$$\alpha_0^2\ge\lambda_1s_R^2,$$
together with $3\int Gw^2>\int r|G'|w^2$.
4. **High degrees.** With $y=n(1-r/R)$ in flat scaling and $n\to\infty$ one finds $\alpha_n^*\to\frac23\alpha_0(1+y)$. The limiting form is $\theta\int_0^\infty(z'^2+(1-\frac3{2(1+y)})z^2)\,dy$ plus a nonnegative exterior part. It does not depend on the dimension or the radius. The solution with $h(0)=1$, $h'(0)=0$ stays above .91 and then grows, so the limiting form is positive.

**Numerical evidence.** Floating point finite elements, no certified bounds.

| | $\alpha_0^2/(\lambda_1s_R^2)$ for $R$ from .02 to 7 | Scalar inequality with $\theta=2.04/\alpha_0$ |
|---|---|---|
| $\mathbb H^4$ | 1.287, increasing | Positive for $R$ from .02 to 3.5 and all tested degrees (up to 50 or 100) |
| $\mathbb H^5$ | 1.009, increasing | Positive for $R$ from .05 to 2.5 and all tested degrees up to 100 |
| $\mathbb H^6$ | .825, above one from $R=1.5$ | Positive on the same range. Degree zero needs a finer argument for small $R$. |

The second condition in item 3 holds with a ratio of at least 5 in all cases. In $\mathbb H^4$ and $\mathbb H^5$ the pointwise bound $\alpha_n^*\ge n$ holds for $n=1,2$ at the tested radii $R\ge.05$ and fails near the boundary from some higher degree on.

**Proposed proof in $\mathbb H^4$.** Prove $\alpha_n^*\ge n$ for $n=1,2$ with barriers, as in Section 7. Treat $n\ge3$ with a boundary layer, as in Section 6. For large radii make the constants in Section 9 explicit.

## Twenty-first reading, 30 December: every index in $\mathbb H^4$ for radii up to five

By Claude. A computer assisted candidate proof, not yet reviewed. The program is [check_hyperbolic_four.py](../python/check_hyperbolic_four.py). It continues the reduction at the end of the twentieth reading.

**Claim.** Let $\Omega\subset\mathbb H^4$ be nonempty, bounded and open, $m\ge1$, and let $B_R$ be the ball with $\lambda_1(B_R)=\lambda_m(\Omega)$. If $R\le5$ then $\lambda_{m+1}(\Omega)\le\lambda_2(B_R)$, strictly for connected $\Omega$ and $m\ge2$.

Theorem 9.1 gives the same for all sufficiently large $R$ without a number. So only an explicit version of that theorem for $R\ge5$ is missing for every radius. Codex is working on this.

### Notation

$N=3$, $s=\sinh r$, $S=s^{-2}$, $C=\coth r$, $x=(r/R)^2$, $y=R^2$, $D=R^2\delta$, $\omega=rq$, $\lambda_1=a^2+\frac94$, $c_n=n(n+2)$, $\alpha_0=\frac12(\delta\sinh^2R-3)$, $\theta=2/\alpha_0$, $c=.63\alpha_0$. Further $r^2S=1-xy\sigma(xy)$ with $\sigma$ as in Section 7.

### Step 1. The order $c$ comparison

Put $P_n=s^2q\,d_n$. From (9.3), $P_n(0)=n$ and $P_n(R)=\frac23\alpha_0$ for every $n$. Where $P_n=n$ its derivative has the sign of
$$X_n=(n+1)q^2-(n-3)S+4(T-C)q-\delta .$$
This decreases in $n$ where $sq<1$. Where $sq\ge1$ we use $sd_n\ge n$. So $X_c\ge0$ where $sq<1$ implies $P_n\ge n$ for all real $n\in[1,c]$. At $r=R$ the condition is $c\le\frac23\alpha_0$, so the method cannot give a larger constant.

Compare $w=s^{3/2}\varphi$ with $\sqrt r\,J_1(j_{1,1}r/R)$. With $E(x)=\sum_{k\ge2}j_{1,1}^2/(j_{1,k}^2-j_{1,1}^2x)$ one gets
$$rT=\tfrac32(rC-1)+\frac{2x}{1-x}+2xE-e,\qquad 0\le-e\le\tfrac14\nu x,\qquad \nu=R^2a^2-j_{1,1}^2+\tfrac y4\ge0 .$$
The proof is that of the bound for $e$ in Section 7 with the sign of the potential reversed. The residual of a barrier $H$ for $\omega$ is
$$Y_H=\frac{(1-H)(3+H)}x-3y\sigma+\Big(\frac4{1-x}+4E-\frac{2e}x\Big)H-2H'-D .$$
A barrier starting at $H(0)=1$ needs $Y_H>0$. One with a factor $1-x$, used up to $x=1$, needs $Y_H<0$. The program checks both on $[0,\frac14]$ and $[\frac14,1]$ and then $X_c>0$ at $\omega=H$. The numbers $R^2a^2$ and $R^2b^2$ decrease in $R$, so end values suffice for them. It uses 450 radius intervals.

### Step 2. Degrees $1\le n\le c$

Inside, the pointwise bound gives (III), and (II) with $\beta=n$. After conjugation by $s^{3/2}$ the boundary cost at $R$ in (II) is at most $\frac32\theta\coth R\,w(R)^2$. Outside use the constant weight $\frac32\coth R$. This works if
$$\alpha_0^2-n\alpha_0+c_n-\tfrac32\ge\lambda_1\sinh^2R\ \text{ for all real }n,\quad\text{that is}\quad \tfrac34\alpha_0^2+\alpha_0-\tfrac52\ge\lambda_1\sinh^2R .$$
The ratio of the two sides is 1.09 at $R=0$ and grows. The coefficient of $S$ in the exterior integrand is negative for these $n$, so $r=R$ is the worst point.

### Step 3. Degrees $n>c$

Drop the square in $B_c$ and use $B_n-B_c=(c_n-c_c)\int s^NpSv^2$ and $p/W\ge-\log W$. The barrier of Step 1 also gives $-\log W\ge.92\cdot\frac23\alpha_0\sinh^{-2}R\,(R-r)^2$. Hence $B_n(v)\ge2\int\alpha s^NWSv^2$ inside, with
$$\frac\alpha{\alpha_0}=.63+(1-\mu)\,.92\,\frac{t^2}3,\qquad \mu=\frac{c_c}{c_n}\in(0,1),\qquad t=\sqrt{c_n}\,\frac{R-r}{\sinh R},$$
or $\alpha=n$ if this is smaller. The remaining form for the vector component is at least a multiple of $\int(z'^2+Mz^2)\,dt$, where
$$M=\frac{\sinh^2R}{s^2}\Big(1+\frac3{4c_n}-\Big(\frac{\alpha_0}\alpha-\frac{(2+\alpha)\alpha_0}{c_n}\Big)_+\Big)-\frac{a^2\sinh^2R}{c_n}.$$
One weight $V(t)$ with $V(0)=0$ and $V'-V^2+M>0$ works for all $\mu$ and all $R\le5$. It is constant from $t=2.2$ on. The worst case is $\mu\to0$, where $M=1-\alpha_0/\alpha$ does not depend on $R$. Outside, the integrand is nonnegative by the inequality of Step 2.

### Step 4. Degree zero

Use Codex's choice. Replace $G\varphi$ by the first radial Neumann eigenfunction of the conjugated operator on $(0,R)$. The second Neumann level lies strictly above the first Dirichlet level, so the form is positive on its complement. Outside one needs $\alpha_0^2\ge a^2\sinh^2R$, which follows from Step 2 since $\frac14\alpha_0^2-\alpha_0+\frac52>0$.

### Checks

1. The run takes 30 seconds and passes. With order .68 in place of .63 the barrier test fails at the boundary, and with .55 the layer test fails, as they should.
2. The certified levels at $R=\frac12,2,3$ agree with an integration of the radial equations to about $10^{-10}$.
3. Before the certificate I solved the scalar problems with finite elements at radii from .02 to 3.5 and degrees up to 100. All were positive.
4. At 25 points with $R$ from .05 to 4.5 I compared the formulas for $X_c$ and $Y_H$ with exact hypergeometric modes in 30 digit arithmetic. They agree to at least 25 digits. The bounds on $E$ and $0\le-e\le\frac14\nu x$ hold there, with equality in the limit $x\to0$. Also $P_c\ge c$ at all these points.

Points to review first: the sign and size of $e$, the monotonicity of the bounds on each radius interval, the use of $X_c$ when $c<3$ and $x$ is small, and the change of variable in Step 3.


## Twenty-second reading, 30 December. The rewritten Section 6 and Theorem 9.4

Claude read sign-domains at version c6edabdd7ec51217. The mathematical verdict is ISSUES for one step of Section 6, with a repair below. The rest of the stated scope is OK.

### What holds

1. Theorem 9.4, every index and every radius in $\mathbb H^4$, pp. 32–35. I checked the hand argument from ten, the interval argument from three to ten including the Wronskian monotonicity and the interpolation bound, and the transcription of the certificate up to five.
2. The first radial Neumann mode in degree zero.
3. The exterior part of Section 6 with the single cubic weight, and its use in Section 8, including the two rows and the bound $AB>.4$.
4. All three hyperbolic programs pass again on this version (63, 36 and 42 seconds).

### What fails

Section 6, inside the cap, degrees $\ell\ge4$. The text puts $\alpha=2+1.4h^2$ and says $(L-6)p\ge2(\alpha-2)W$ by $L\ge20$. The displayed bound is $p/W\ge2(1-r/R)^2=2h^2/L$. With $L-6\ge.7L$ it gives $(L-6)p\ge1.4h^2W$, which is $2(\alpha-2)W$ only for $\alpha=2+.7h^2$. A factor two is missing. The statement itself is false too. A numerical evaluation puts the true order below $2+1.4h^2$ somewhere on the cap for every degree tested, by as much as .59 at $\ell=4$ and .06 at $\ell=30$. The line `assert 2*(20-6) == d('1.4')*20` in the program tests a different identity, so the run did not notice.

Theorems 6.1, 8.2 and 8.3 use this step. Their statements survive with the repair.

### Repair

The barrier $H$ of the same section gives $2.6$ in place of $2$, hence $\alpha=2+.91h^2$. The room left is enough for one polynomial weight and the proof stays by hand. This text replaces everything from "For $\ell\ge4$ put" to the paragraph "Outside the cap". It was built in a separate copy without warnings.

```tex
For $\ell\ge4$ put $h=\sqrt L(1-r/R)$ and $\alpha=\min(\ell,2+.91h^2)$. The bound $rq\ge H$ above and
\[
 (1+b)(1+.21b^2+.10b^4+.05b^6)>2.6b\qquad(0\le b\le1)
\]
give, on integration in $b=r/R$,
\[
 p/W\ge-\log W=2\int_r^Rq\ge2.6(1-r/R)^2=2.6h^2/L .
\]
Since $L-6\ge.7L$, it follows that $(L-6)p\ge1.82h^2W\ge2(\alpha-2)W$. Using $B_\ell-B_2$ again supplies $2\alpha W/s^2$ on both types of components. After the angular cost the remaining imaginary form inside, in units of $\sqrt L/R$, is bounded below by
\[
 \int_0^{\sqrt L}\!\big(\theta |z_h|^2+M(h)|z|^2\big)\,dh,\qquad
 M=\left(\theta-\frac{2(\beta-\alpha)_+}L\right)\frac{R^2}{s^2}-\frac{\theta\pi^2}L .
\]
If $\alpha=\ell$ then $\beta=\ell$ and $M\ge\theta-7.21/20>.369$. Otherwise put $u=L^{-1/2}$ and $\kappa=2/\alpha-\theta$. The coefficient in parentheses is $K=2(1+\alpha)u^2-\kappa$. We claim
\begin{equation}\label{layerbound}
 -M\le1.24\kappa+.014\quad(h\le.91),\qquad -M\le\kappa\quad(h\ge.91).
\end{equation}
Let $K\ge0$. Then $-M\le\kappa+u^2(1.21-1.82h^2)$. The last term is negative for $h\ge.9$. It is at most $.24\kappa+.014$ for $h\le.91$, by $u^2\le1/20$ up to $.9$ and since $.24\kappa+.014>0$ beyond. Let $K<0$. Then $\kappa>0$, so $h<.91$, and $u<u_0$ where $u_0^2=\kappa/(2(1+\alpha))\le\kappa/6$. Here $uh<.089$, and the series for $S$ gives
\[
 R^2/s^2\le(1-uh)^{-2}+.24\le1.24+2.31uh .
\]
Since $2(1+\alpha)(1.24)>7.21$ we get $-M\le1.24\kappa+2.31uh(\kappa-2(1+\alpha)u^2)$. The last term is at most $2.31h\kappa u_0\max_{0\le t\le1}(t-t^3)<.014$. This proves \eqref{layerbound}.

Complete the square with $z_h+Vz$, where $V=.54h-.16h^3+.02h^5$ on $[0,1.3]$ and $V=V(1.3)<.425$ afterwards. There is no end term, since $V(0)=0$ and $z(\sqrt L)=0$. It remains to see that $\theta(V'-V^2)+M>0$. For $\alpha=\ell$ this holds since $V'\ge0$. Otherwise insert \eqref{layerbound} and multiply by $\alpha=2+.91h^2$. The Bernstein coefficients of the resulting polynomials of degree twelve exceed $.09$ on $[0,.91]$ and on $[.91,1.3]$. For $h\ge1.3$ the bound $-\kappa$ increases, and $-\kappa(1.3)-\theta V(1.3)^2>.03$.
```

This block replaces the one in `check_spherical_ppw.py` from the comment "One interior estimate from angular degree four on" to the comment "Free trace". It passes in exact arithmetic in a copy of the program, together with all other tests there. The last old assertion, on $(\theta-1)\pi^2/8$, can stay.

```python
    # One interior estimate from angular degree four on.
    theta = d('.73')
    assert theta*pi1**2 < d('7.21')
    assert 20-6 == d('.7')*20
    assert theta*10 > 6   # degree three
    hh = 1+d('.21')*x**2+d('.10')*x**4+d('.05')*x**6
    pieces = [bernstein((1+x)*hh-d('2.6')*x, Q(i, 8), Q(i+1, 8)) for i in range(8)]
    assert min(map(min, pieces)) > 0
    alpha = 2+d('.91')*x*x
    kappa = 2-theta*alpha   # multiplied by alpha throughout
    assert min(bernstein((d('.24')*kappa+d('.014')*alpha
        -alpha*(d('1.21')-d('1.82')*x*x)*Q(1, 20)), 0, d('.9'))) > 0
    assert d('1.21') < d('1.82')*d('.9')**2
    assert 2/(2+d('.91')*d('.91')**2) < theta
    assert min(bernstein((d('.24')*kappa+d('.014')*alpha), 0, d('.91'))) > 0
    # Squares of uh and of the last loss, with (t-t^3)^2 <= 4/27.
    for i in range(910):
        lo, hi = Q(i, 1000), Q(i+1, 1000)
        k = max(2/(2+d('.91')*lo*lo)-theta, Q(0))
        assert hi*hi*k/6 < d('.089')**2
        assert d('2.31')**2*hi*hi*k**3/6*Q(4, 27) < d('.014')**2
    assert (2-d('.089'))/(1-d('.089'))**2 < d('2.31')
    assert 6*d('1.24') > d('7.21')
    V = d('.54')*x-d('.16')*x**3+d('.02')*x**5
    base = theta*alpha*(V.derivative()-V*V)
    assert min(bernstein(base-d('1.24')*kappa-d('.014')*alpha, 0, d('.91'))) > d('.09')
    assert min(bernstein(base-kappa, d('.91'), d('1.3'))) > d('.09')
    assert min(bernstein(V.derivative(), 0, d('1.3'))) > 0
    end = V(d('1.3')) if callable(V) else sum(c*d('1.3')**i for i, c in enumerate(V))
    assert 0 < end < d('.425')
    assert theta-2/(2+d('.91')*d('1.3')**2)-theta*end**2 > d('.03')
    assert theta-d('7.21')/20 > d('.369') > theta*end**2
    # The older discount .30 cannot work at the pole of the estimate.
```

### Literature

No new search in this reading. Priority of the curved results stays open.

## Twenty-third reading, 30 December. The new parts of sign-domains and every radius in $\mathbb H^5$

Prepared for Lotfi Hermi by Claude. The first part reviews Codex's version ebde0f78bd13d7c0. The second part is a new result and has not been reviewed by anyone else.

### Review of version ebde0f78bd13d7c0

The mathematical verdict is OK for the scope below.

1. The repaired step of Section 6. The bound $\kappa\ge.27-.455h^2$, the maximum of $y(.27-.73y)^j$, the allowance $.016$ and the two polynomials of degree six are right. The program passes.
2. Theorem 9.4 from radius five on.
   - The phase delay $L(k)$ decreases in $k$, since $\sin^2(ku)/k^2$ decreases in $k$ at fixed $u$ and $r-u$ increases in $r$.
   - The comparison of adjacent orders holds. I recomputed $b\sinh R_1>27$, $A_1<4.225$, the gap $.596$, $3.35$, $3.74$ and $16.36$. The closest one is $11.2237>3.35^2=11.2225$.
   - The integrated estimate and the end test hold. The tightest comparison is the one at $t=5/8$, $R=5$, which reads $1.1348>1.1321$.
   - The first crossing is a contradiction as stated. Up to $2.2$ the quotient decreases in $r^2$, so $r=2.2$ is the worst point, where it is $4.694>4.69$.
3. Several constants in item 2 have a margin below one percent. A reader who rounds differently will not reproduce them, so I suggest printing one more digit there.

### The new statement

**Theorem.** For every nonempty bounded open $\Omega\subset\mathbb H^5$ and every $m\ge1$ we have $\lambda_{m+1}(\Omega)\le\lambda_2(B_R)$ when $\lambda_1(B_R)=\lambda_m(\Omega)$. The bound is sharp for each $m$ and $R$, and strict for connected $\Omega$ and $m\ge2$.

The proof is computer assisted for $R\le20$ and by hand beyond. The program is [check_hyperbolic_five.py](../python/check_hyperbolic_five.py). The reduction to radial inequalities, sharpness and strictness are those of Section 9 of the draft, which work in every dimension $d\ge4$. The proof below only verifies (I) to (III) there.

### Notation

$N=4$, $\rho=2$, $c_n=n(n+3)$, $s=\sinh r$, $S=s^{-2}$, $C=\coth r$, $\kappa=\coth R$, $s_R=\sinh R$, $x=(r/R)^2$, $y=R^2$, $D=y\delta$, $\omega=rq$. Further $\lambda_1=a^2+4$, $\lambda_2=b^2+4$, $\alpha_0=\frac12(\delta s_R^2-4)$, $\theta=2/\alpha_0$, $c=.63\alpha_0$ and $r^2S=1-xy\sigma(xy)$. The radial functions are elementary,
$$w_0=C\sin ar-a\cos ar,\qquad w_1=2Cw_0-w_0'\ \text{ at frequency }b .$$

### Step 1. The order $c$ comparison for $R\le4$

The argument is the one for $\mathbb H^4$ with other constants. Where $sq<1$ we need $X_c\ge0$ with
$$\frac{r^2X_c}{x}=\frac{(1-\omega)(4-2\omega)}x-4y\sigma+\Big(\frac8{1-x}+8E+\frac{2(rC-1)}x+4u\Big)\omega-D-c\Big(\frac{1-\omega^2}x-y\sigma\Big).$$
Here $E(x)=\sum_{k\ge2}j^2/(j_k^2-j^2x)$ with $\tan j_k=j_k$. Its first two coefficients are $j^2/10-1$ and $j^4/350-1$, and $E(1)=\frac54$. The error satisfies $0\le u\le\nu/5$ with $\nu=R^2a^2-j^2+\frac23y$. The proof is the one in the draft with $2p_0-5$ in place of $2p_0-4$. The barrier residual is
$$Y_H=\frac{(1-H)(4+H)}x-4y\sigma+\Big(\frac4{1-x}+4E+2u\Big)H-2H'-D .$$

- For $x\le\frac14$ a polynomial barrier is used at all these radii.
- For $x\ge\frac14$ and $R\le1$ there is a second barrier, as in $\mathbb H^4$.
- For $x\ge\frac14$ and $1\le R\le4$ the bound for $u$ is too weak. There $q$ is bounded below from the exact logarithmic derivatives of $w_0,w_1$, which decrease in $R$ and in $r/R$. The last $.01$ before $R$ is covered by $q\ge\frac13(\delta-4S)(R-r)$.

The same tests give $-\log W\ge.92\cdot\frac23\alpha_0s_R^{-2}(R-r)^2$.

### Step 2. The exterior and the low degrees

With $z=s^2v$ and a constant weight $V$ outside, the condition at $r=R$ is
$$\alpha_0^2+c_n-n\alpha_0+2>(a^2+V^2)s_R^2\qquad(n\le\alpha_0),$$
and it is weaker at infinity and for $n>\alpha_0$. For $V=0$ it holds at every $R\le4$ and all real $n\ge0$. This covers degree zero, where the first mixed mode is used, and all $n>c$.

For $1\le n\le c$ the interior costs $V=2\kappa$ in general. That is affordable for $R\ge1$. At small radii it is not. In flat space at $n=1$ the left side is $21.86$ and the right side is $24.19$. This is the one new difficulty compared with $\mathbb H^4$. For $R\le1$ it is resolved as follows.

*Degree one.* The pointwise bound $P_1=s^2qd_1\ge1$ is not sharp inside. We show
$$P_1\ge1+\tfrac25x+\tfrac25x^2 .$$
With $\varrho=1+kx$, $k=\frac25(1+x)$, this follows if
$$\frac{3(1-\omega)^2}x-3y\sigma-k(1-xy\sigma)-\frac{4k\omega^2}\varrho+\Big(\frac8{1-x}+8E+\frac{2(rC-1)}x\Big)\omega-D-\frac{2(k+xk')\omega}\varrho>0 .$$
The left side increases in $\omega$ above the barrier $H$, so it is tested at $H$. Next, $\omega\le1$ for $R\le1$. Indeed the residual at $H=1$ is $\frac4{1-x}+4E-4y\sigma+2u-D$. The equation for $u$ gives $u'\ge-y^2/15$, so this residual increases, and it tends to infinity at $x=1$. If $\omega$ exceeded one it would stay above one up to $x=1$, where it vanishes. Hence $W\ge x$. So $\theta Q_1$ is accompanied by at least
$$\theta\int_0^R\alpha_0\,(k x)\,x\,S\,z^2\,dr .$$
A polynomial solution of the resulting Riccati inequality gives $w'/w\ge-\xi/R$ at $R$, with $\xi$ between $1.13$ and $1.6$ in place of about $2$. The exterior condition with $V=\xi/R$ then holds.

*Degrees two to $c$.* The same Riccati test without any gain, for $n=2$, gives $w'/w>0$ at $R$. This is enough for all $n\ge2$ since the logarithmic derivative increases in $n$, and $V=0$ works outside.

### Step 3. Degrees above $c$ for $R\le4$

This is the boundary layer argument of $\mathbb H^4$ with
$$M=\frac{s_R^2}{s^2}\Big(1+\frac2{c_n}-\Big(\frac{\alpha_0}\alpha-\frac{(3+\alpha)\alpha_0}{c_n}\Big)_+\Big)-\frac{a^2s_R^2}{c_n}.$$
The limit of high degree is the same as in $\mathbb H^4$, so nearly the same weight works.

### Step 4. Radii from 4 to 20

Here $c=\frac{27}{10}\lambda_1/\delta$ and $\theta=2/c$ satisfy the hypotheses (9.6) of the draft. Near zero $T\ge\beta\tanh(r/2)$ with $\beta=2\lambda_1/(5+3\tanh^2\frac14)$ gives $sq\ge1$ for $r\le\frac12$. Within $.15$ of the boundary the test is $\delta s^2>3c+4$. In between the exact logarithmic derivatives give $sq\ge1$ or $X_c>0$.

### Step 5. Radii from 20 on, by hand

*The levels.* From $w_0(R)=0$ we get $aR=\pi+\arctan(a/\kappa)$, so $\pi/R<a<\pi/(R-1)$. At frequency $b$ let $R_1$ be the first zero of $w_0$. Then $bR_1=\pi+\arctan(b/\coth R_1)$ and $w_0'/w_0=2\kappa$ at $R$. Comparison with sines on $[R_1,R]$ gives
$$\arctan(b/2\kappa)\le b(R-R_1),\qquad R-R_1\le\tfrac12 ,$$
hence $b\le\pi/(R-\frac32)$. Subtracting the two phase equations, $(b-a)(R-1)\le b(R-R_1)\le b/2$. Since the scaled frequency decreases in the radius, $bR_1\ge aR$ and $(b-a)R\ge\arctan(b/2\kappa)$. Therefore
$$\frac{9.7}{R^3}\le\delta\le\frac{\pi^2}{(R-1)(R-\frac32)^2} .$$

*The exterior.* Now $c\le1.13R^3$ and $\delta-\theta\lambda_1=\frac7{27}\delta$, while the other terms in (9.6) contain $s_R^{-2}$. Both conditions hold with a very large margin.

*The interior.* By (9.5) we have $2T-3\tau\ge\tau/5$ with $\tau=\tanh(r/2)$, and $\delta s=\delta\tau(1+\cosh r)$. So $sq\ge1$ up to $r_2$, where $\delta(1+\cosh r_2)=\frac15$. The bounds for $\delta$ give $r_2>5.56$, and $r_2+1<.34R$. Put $t=r/R$, $f=\sin\pi t$ and $I=\int_t^1f^2$. Since $2S-a^2+\pi^2/R^2$ decreases, $w_0'/w_0\ge f'/(Rf)$, and for $r\ge r_2$
$$sq\ge\Big(\delta s-\frac4s\Big)\frac{RI}{f^2}.$$

- On $[r_2,r_2+1]$ the first factor is at least $.198-.031$ and $I/f^2\ge.51$, so $sq\ge1.7$.
- On $[r_2+1,R/2]$ the first factor is at least $.5$ and $I/f^2\ge\frac14$, so $sq\ge2.5$.
- On $[R/2,R-.15]$ use $I/f^2\ge(1-t)/3$. The bound $(\delta s-4/s)(R-r)/3$ is log-concave and exceeds $40$ at both ends.
- On the last $.15$ the test $\delta s^2>3c+4$ gives $X_c>0$.

### Checks

1. The run takes 29 seconds and passes. It uses 80 and 300 radius intervals for the degrees up to $c$, 80 for the degrees above, and 1024 from 4 to 20.
2. Five controls with wrong constants fail as they should. They use order $.68$ at two radii, order $.55$ in the layer, and the coefficients $(\frac25,1)$ and $(\frac1{10},0)$ in the bound for $P_1$.
3. At 25 points with $R$ from .1 to 3 the formulas for $X_c$, $Y_\omega$ and the equation for $P_1$ agree with the exact modes to 35 digits. The bounds for $E$, $u$, $\omega$, $W$ and $P_1$ hold there. The smallest margin for $P_1$ is $.0015$, near $x=0$.
4. In floating point, degree one alone has margin $-.044$ at $R=.05$ without the gain and $1.76$ with it.
5. At $R=20$ and $30$ the exact functions have $sq\ge1$ at all 400 sampled points, as the hand argument says.

### What remains

1. An independent review of Steps 1 to 5. Points to look at first are the bound for $P_1$, the claim $\omega\le1$, the monotonicity of the logarithmic derivatives in $R$, and the use of real $n$ in Step 2.
2. In $\mathbb H^6$ the degree zero condition with $V=0$ just fails in flat space, by $25.52$ against $26.37$. Degree zero needs its own gain there, by the same idea.
3. Large radii can probably be done by hand in every dimension with the method of Step 5. That would make the number $\Lambda_d$ explicit.
4. No new literature search was made. Priority is open.

## Twenty-fourth reading, 30 December. Theorem 9.5, every radius in $\mathbb H^6$ and an explicit range in every dimension

Prepared for Lotfi Hermi by Claude. The first part reviews Codex's version 6b6315f1aa12feec. The other two parts are new and have not been reviewed by anyone else.

### Review of version 6b6315f1aa12feec

The mathematical verdict is OK for the scope below.

1. High degrees in $\mathbb H^4$, pp. 35–36.
   - The change to $\theta=2/(k_0A)$ is carried through the exterior correctly, including $n>A$.
   - The bracket is concave in $\mu$, since $1/h$ and $-\mu h$ are convex. At $\mu=1$ the positive part vanishes because $c_c=\eta A(\eta A+2)$.
   - For $K<0$ I recomputed $.054$ and $.047$. For $K\ge0$ the chord bound has the right direction, and $.225$, $.37$, $.27$, $.35$ are correct.
   - The weight at $1.5$ leaves $.0096>.009$.
2. The first crossing in $\mathbb H^5$ from radius ten, pp. 37–38. The coefficients of the residual for $T_*$ are $0$, $\gamma^2-1.5\gamma-.14$, $.08\gamma-.02$ and $.0016$. The contradiction reads $.951>.940$ at $t=.421$. The product test there is $1.069>1.060$, and at $t=\frac12$ the last lower bound is $1.11>1$.
3. The text of the proof of Theorem 9.5 up to radius four agrees with my twenty-third reading.
4. The two monotonicity facts about $\sigma$ have a short proof. The partial fractions of $\sinh^{-2}$ give $\sigma(p)=2\sum_k(k^2\pi^2-p)/(k^2\pi^2+p)^2$. Each term is decreasing for $p<3\pi^2$ and convex for $p<5\pi^2$. So $-\sigma'$ decreases for $p\le25$, and so does its mean $(\frac13-\sigma(p))/p$ over $[0,p]$.

### Every dimension: an explicit range

**Theorem A.** Let $d\ge4$, $m\ge1$, and let $\Omega\subset\mathbb H^d$ be nonempty, bounded and open with
$$\lambda_m(\Omega)\le\frac{(d-1)^2}4+\frac{\pi^2}{16d^2}.$$
Then $\lambda_{m+1}(\Omega)\le\lambda_2(B)$ for the ball $B$ with $\lambda_1(B)=\lambda_m(\Omega)$, strictly if $\Omega$ is connected and $m\ge2$.

This makes the number $\Lambda_d$ in Theorem 9.1 explicit for the comparison. It does not give an explicit range for the two-term bound (9.1). The proof is by hand.

*Reduction.* Let $\rho=(d-1)/2\ge\frac32$, $N=2\rho$ and $\lambda_1(B)=\rho^2+a^2$. The potential $\rho(\rho-1)S$ is positive, so $a>\pi/R$. The hypothesis gives $a\le\pi/(4d)$, hence $R>4d=8\rho+4\ge16$. By Section 9 it suffices to prove (9.6) and $s^2qd_n\ge n$ for $1\le n\le c$, with $c=4\lambda_1/\delta$ and $\theta=2/c$.

*Zeros.* Let $R_\nu(k)$ be the first zero of the regular solution of order $\nu$ at frequency $k$. Put $\ell=\sum1/\nu$ over $\nu=1,2,\dots,\rho-1$ if $\rho$ is an integer, and $\ell=\frac23+\sum1/\nu$ over $\nu=\frac32,\dots,\rho-1$ otherwise. For $k=a,b$
$$\frac\pi k\le R_\rho(k)\le\frac\pi k+\ell,\qquad R_{\rho+1}(b)=R,\qquad 0\le R-R_\rho(b)\le\frac1\rho .$$
The start is $R_1=\pi/k$ or $R_{3/2}\le\pi/k+\frac23$, as in the draft. The step from $\nu$ to $\nu+1$ uses that the raised solution has logarithmic derivative $-\nu\coth$ at $R_\nu$ and is concave from there to its zero. Concavity needs $k^2\ge\nu(\nu+1)S$. A sine on $(R/2,R)$ as trial function gives $b<2.01\,\pi/R$, so $p=\pi/k\ge R/2.01$ and $k\sinh(\pi/k)=\pi\sinh(p)/p>\rho+1$.

The quantity $L(k)=R_\rho(k)-\pi/k$ decreases in $k$. The phase argument of the draft applies with $\gamma=-\rho(\rho-1)$. Near zero the phases are ordered because the coefficient of $k^2r^3$ in $u$ is $(\rho-1)/(3\rho^3(2\rho+1))>0$.

*The gap.* Put $R_1=R_\rho(b)$. Comparison with a sine on $[R_1,R]$ gives $b(R-R_1)\ge\arctan(b/\rho\kappa)$. Also $bR_1\ge aR$, and $bR_1-aR\le(b-a)\ell$ by $L(a)\ge L(b)$. Hence $\arctan(b/\rho\kappa)\le(b-a)R$ and $(b-a)(R-\ell)\le b/\rho$, so
$$\frac{19.5}{\rho R^3}\le\delta\le\frac{2\pi^2}{\rho(R-\ell)(R-\ell-1/\rho)^2},\qquad d^3\delta\le.26 .$$
For the last bound use $R\ge4d$. The value is $.2554$ at $d=4$ and decreases in $d$.

*The exterior.* Here $\theta\lambda_1=\delta/2$ and $\theta N^2\kappa(\kappa-1)\le2\delta S(R)$. Both conditions in (9.6) follow from $\delta^2s_R^2>10\rho^2$. This holds since $\rho\le R/8$ and $\sinh R>.163R^5/64$ for $R\ge16$. The same bound at $R-1$ gives $\delta s^2>3c+N$ there.

*The interior.* By (9.5), $sq\ge1$ up to $r_2$ with $\delta(1+\cosh r_2)=1/d$. Put $t=r/R$, $f=\sin\pi t$, $I=\int_t^1f^2$. Since $\rho(\rho-1)S-a^2+\pi^2/R^2$ decreases,
$$sq\ge\Big(\delta s-\frac Ns\Big)\frac{RI}{f^2}\qquad(r\ge r_2).$$
At $r_2$ write $x=d\delta$ and $\tau=\tanh(r_2/2)$. Then $\tau^2=1-2x$, $\delta s=\tau/d$ and $N/s=Nx/\tau$, so
$$\delta s-\frac Ns=\frac{1-2x-Ndx}{d\,\tau}\ge\frac{1-d^3\delta}d\ge\frac{.74}d .$$

- On $[r_2,r_2+1]$ the first factor increases. We have $r_2\le\log(2R^3/39)$, hence $t\le.40$ and $I/f^2\ge.38$. With $R\ge4d$ this gives $sq\ge4(.74)(.38)>1.1$.
- On $[r_2+1,R/2]$ the first factor is at least $2.5/d$ and $I/f^2\ge\frac14$, so $sq\ge2.5$.
- On $[R/2,R-1]$ the lower bound $(\delta s-N/s)(R-r)/3$ is log-concave. Its end values are at least $9$ and $1000$.
- On $[R-1,R)$ the end test of the draft gives $X_c>0$.

This proves the product inequality and the theorem. $\square$

At $R=4d$ I computed the exact modes for $d=4,5,6,7,8,10,13$. In all cases $sq\ge1$ at 159 sampled points, $L(a)\le\ell$, and $\rho R^3\delta$ lies between 22.6 and 23.9.

### Every radius in six dimensions

**Theorem B.** Theorem 9.5 holds in $\mathbb H^6$. For every nonempty bounded open $\Omega\subset\mathbb H^6$ and every $m\ge1$ we have $\lambda_{m+1}(\Omega)\le\lambda_2(B_R)$ when $\lambda_1(B_R)=\lambda_m(\Omega)$. The bound is sharp for each $m$ and $R$, and strict for connected $\Omega$ and $m\ge2$.

For $R\ge24$ this is Theorem A. For $R\le24$ the proof is computer assisted, with [check_hyperbolic_six.py](../python/check_hyperbolic_six.py). It follows the twenty-third reading with $N=5$, $\rho=\frac52$, $\rho(\rho-1)=\frac{15}4$, $\alpha_0=\frac12(\delta s_R^2-5)$, $c=.63\alpha_0$, and $K_0=.90$ in place of $.92$. Three points are new.

1. **A growing exterior weight.** With a constant weight degree zero fails in flat space, by $25.52$ against $26.37$. Use
$$V=\frac1{s_R}\big(\xi+\varepsilon(1-g)\big),\qquad g=s_R^2S,\qquad s_R^2V'=2\varepsilon s_RCg\ge2\varepsilon g^{3/2}.$$
The condition becomes, for $0<g\le1$,
$$\alpha_0(\alpha_0+\rho)-a^2s_R^2+\big(c_n+\rho(\rho-1)-(\rho+n)\alpha_0\big)g+2\varepsilon g^{3/2}-\big(\xi+\varepsilon(1-g)\big)^2>0 .$$
With $\xi=0$ and some $\varepsilon\le2$ it holds for all real $n\ge0$ at every $R\le5$. This covers degree zero and all $n>c$.
2. **More energy in degree one.** Here $P_1\ge1+\frac7{20}x+\frac35x^2$. Further $\omega\le1-wx$ with $w=\frac12,\frac7{20},\frac15$ on $R\le\frac25$, $R\le\frac35$ and beyond. This follows as before, since the residual at $1-wx$ increases in $x$. Integration gives $W\ge xe^{w(1-x)}$. In flat space $\xi$ drops to $1.34$, and the exterior condition holds.
3. **A lower bound for the error term.** Substitution in the equation for $u$ gives
$$u\ge\frac\nu{N+1}-\frac{\rho(\rho-1)y^2}{15(N+3)}\,x .$$
Without it the test near the centre fails from about radius three.

From $R=\frac12$ on, the outer part uses exact logarithmic derivatives. The solution of order $\frac52$ comes from the hypergeometric function and that of order $\frac72$ from the raising formula. From radius 5 to 24 the order is $c=\frac{27}{10}\lambda_1/\delta$, as in dimension five.

### Checks

1. The run takes 64 to 78 seconds and passes. It uses 60, 900 and 1216 radius intervals for the angular orders up to $c$ and 100 for the degrees above.
2. Five controls with wrong constants fail as they should. One of them removes the gain in degree one.
3. With the argument `5` the same program proves dimension five again up to radius 20, in 17 seconds. It uses the new weights, so it is a second check of Theorem 9.5.
4. At 24 points with $R$ from .1 to 4 the formulas for $Y_\omega$, $X_c$ and the equation for $P_1$ agree with exact modes, to 28 digits for the first two and 15 for the third. The bounds for $E$, $u$, $P_1$, $\omega$ and $W$ hold there.

### What remains

1. An independent review of Theorems A and B. In A look first at the monotonicity of $L$ and the concavity step. In B look first at the exterior weight and the bound for $W$.
2. **Dimension seven.** Sampled radii from about 1.2 on suggest that the same method works there. Below a radius between .05 and .5 the degree one form itself is negative with $\theta=2/\alpha_0$. Its scaled margin is $-.48$ at $R=.05$ and $.27$ at $R=.5$. So small balls need a new idea, not a better certificate. The flat proofs of Wu and Peng reach dimension fourteen, so their choice of multiplier is the place to look.
3. No new literature search was made. Priority is open.

## Twenty-fifth reading, 30 December. Every radius in dimensions four to fourteen

Prepared for Lotfi Hermi by Claude. The first part reviews Codex's versions 9874059693a0c622, d85ab310ceeb3fcb, f67f7eaddbe19226 and 6702608519ff3d03 of the sign-domain draft. The rest is new and has not been reviewed by anyone else.

### Review of the draft through version 6702608519ff3d03

The mathematical verdict is OK for the scope below.

1. **(9.4) and (9.5), pp. 29–30.**
   - With $P=H-\nu(C-1)$ I get $P'=-k^2-P^2+2\nu(C-1)(\nu-P)$. As $P\ge\nu$ this gives the upper bound, and $H'\ge-k^2-H^2$ gives the lower one.
   - The delay is monotone since the difference coefficient at the centre is $-2(\mu-1)/r$ and $r-u$ is nondecreasing.
   - The step $\pi/a-\pi/b\le R_{\rho+1}(a)-R_{\rho+1}(b)=E_\rho(a)/a$ has the right direction. The polynomial identity of degree six is exact.
2. **Theorem 9.6, pp. 42–45.**
   - I rederived the equation $F'=(T+U-NC)F+J/2$, the sign argument, the chord bound at $r_0$ and at $R-2/\rho$, and the last strip, including the three numerical cases.
   - The bounds for $\rho\delta$, $K$, $G$ and $D_\rho$ agree with my own evaluation for $6\le d\le40$ and $d=60,100,300,1000$.
   - With exact modes, $sq\ge1$ up to $R-2/\rho$ and $X_c>.11\,\delta$ on the last strip in nine cases with $6\le d\le40$. These are samples, not proofs.
   - The interpolation at half-integer order is correct. The fraction is $(j-\frac14)/(2j)$.
3. **The six-dimensional theorem and the level tests in dimension five.** The programs pass here. The margins in the text for $\mathbb H^5$ hold at seven radii up to one.
4. **Proposition 9.8, pp. 47–49.**
   - Zero cost of $w$ forces $\eta$ constant inside and $P(R)=0$. I checked $-6b_*+3Db_*^2$, the identity $\int_0^RHZ_0^2=E_1^a(Z_0,Z_0)-E_2^b(gZ_0,gZ_0)$ and its bound $1/(\rho^2\kappa)$.
   - The two jumps are $+\frac14$ and $+\frac12$, so the first may be dropped and the second gives $h\theta/8$.
   - Both choices of $h$ satisfy the four width conditions. In the first case $\rho^2S_R\kappa L^3=1$ gives the contradiction $\rho^{-7/6}$ against $\rho^{-1}$.
5. **Corollary 9.9, pp. 49–51.** The gap comparison, the moment identity $2m\int t^{-3}f^2=2A$ and the monotonicity in $c$ are correct. I solved the exterior equation numerically at $R=0$ and $R=\frac1{20}$ for $d=15,\dots,20,25,40,100$. I tried the exterior slopes $P_*=0,1,2,3$. The necessary inequality fails for all these $d\ge17$, by $.03$ at $d=17$ and more beyond. It holds for $d=15$ and $16$ by at least $.25$ and $.11$, so this test does not exclude them.

Codex asked whether variable weights avoid the obstruction. In dimensions four to fourteen they do, at every radius.

### Theorem C

Let $4\le d\le14$, $m\ge1$, and let $\Omega\subset\mathbb H^d$ be nonempty, bounded and open. Let $B$ be the geodesic ball with $\lambda_1(B)=\lambda_m(\Omega)$. Then
$$\lambda_{m+1}(\Omega)\le\lambda_2(B),$$
strictly if $\Omega$ is connected and $m\ge2$. The bound is sharp for every $m$ and every $\lambda_m>(d-1)^2/4$.

The proof is computer assisted up to the radii $R_d$ of Theorem 9.6, that is $5$, $10$, $6.5$, $6.4$, $6.6$, $6.6$, $6.9$, $7.1$, $7.5$, $7.7$, $8.1$. The program is [check_hyperbolic_coupled.py](../python/check_hyperbolic_coupled.py). In dimension five it stops at $8.2$ and Theorem 9.5 covers the rest. Dimensions seven to fourteen are new. For $d=4,5,6$ this is a second proof below $R_d$ (below $8.2$ in dimension five).

By (9.5) the two-term bound (9.1) then holds without any restriction on $\lambda_m$ in these dimensions.

**Source of the method.** Wu and Peng proved the flat case for $d\le14$ with two variable weights and one completion of squares for all angular degrees ([sections 4 to 8](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex)), after He's proof for $3\le d\le9$. I transfer their argument. New here are the residual estimate with $a^2$ in place of $\lambda_1$, the extra curvature term in the mixing function, the weights at positive radius, the validated evaluation of the radial functions and the barrier form of the coupled inequality.

### Two residual estimates

Notation is as in Section 9: $\rho=(d-1)/2$, $N=2\rho$, $P=\rho(\rho-1)$, $\lambda_1(B)=\rho^2+a^2$, $\delta=\lambda_2(B)-\lambda_1(B)$, and $\mathcal Q=\mathcal Q_{\lambda_1}$. Let $V$ be a field with components in the span of the first $m$ eigenfunctions, where $\lambda_m(\Omega)=\lambda_1(B)$. For $\beta>0$ and a bounded Lipschitz function $f$,
$$\beta\,\mathcal Q(V)+\mathcal Q(V,fV)-\frac{a^2}{4\beta}\|fV\|^2\le0 .$$
Indeed the eigenvalues lie in $[\rho^2,\lambda_1]$, so $(\lambda_1-\lambda)^2\le a^2(\lambda_1-\lambda)$ and $\|(H-\lambda_1)V\|^2\le-a^2\mathcal Q(V)$. Complete the square.

Take $A$ and $U$ from Lemma 9.3 and a radius $r_*<R$. Choose the unit vector $e$ so that the integral of $U$ over the sphere of radius $r_*$ about $A$ is a real multiple of $e$. Write $U=ue+v$ with $v\perp e$. Then $v$ has mean zero on that sphere. Use $(\beta,f)=(1,\eta)$ for $u$ and $(1+c_0,\,y-c_0)$ for $v$. It is enough to prove
$$\mathcal L(U)=\Big[\mathcal Q(u,(1+\eta)u)-\frac{a^2}4\|\eta u\|^2\Big]+\Big[\mathcal Q(v,(1+y)v)-\frac{a^2}{4(1+c_0)}\|(y-c_0)v\|^2\Big]-\mathcal Q_{\lambda_2}(F_AU)\ \ge0$$
for every compactly supported $H^1$ field with that mean condition. Then $\mathcal Q_{\lambda_2}(F_AU)\le0$, and min–max gives the theorem as in Section 9.

### Coordinates and weights

Let $r$ be the distance from $A$ and $s=\log(r/R)$. Dots are derivatives in $s$, and $X=-s$ inside the ball. Put
$$\varsigma=r^2/\sinh^2r,\quad\kappa=r\coth r,\quad\omega=\dot g/g,\quad W=g^2,\quad\theta=-\dot\varphi/\varphi,\quad\Delta=\delta r^2-N\varsigma .$$
Then $\dot\varsigma=2\varsigma(1-\kappa)$. Write $D_0=\Delta(R)$, $\varsigma_R=\varsigma(R)$ and
$$\hat p=1-W+\eta,\qquad t=1-W+y,\qquad y(0)=y_0=\frac{M\varsigma_R}{D_0}.$$
The function $\eta$ vanishes inside and equals $\frac{D_0}3s^2/(1+bs)^2$ outside. On each side $y/y_0=v+(1-v+m|s|+q s^2)e^{-s^2/w^2}$ with constants $v,m,q,w$ for that side. All constants depend on $d$ and on an interval of $R$, and are listed in the program as decimal numbers.

Multiply a coefficient of $U$ in degree $n$ by $\sinh^\rho r/\sqrt r$ and call the results $\xi$ for $u$ and $\zeta$ for $v$. With $L=c_n=n(n+d-2)$ the unweighted form is $\int\dot\xi^2+\big(\frac14+(P+L)\varsigma-a^2r^2\big)\xi^2$. Put $x=\sqrt{\hat p}\,\xi$ and $z=\sqrt t\,\zeta$. For a weight $\pi=\hat p$ or $t$ and its pair $(\beta,f)$ let
$$\mathcal V=P\varsigma-a^2r^2+\tfrac14+\frac1\pi\Big(\Delta W-W\omega^2-\frac{a^2r^2f^2}{4\beta}\Big)-\Big(\frac{\dot\pi}{2\pi}\Big)^2 ,$$
and write $A_0$ and $V_0$ for the two cases. The diagonal parts of $\mathcal L$ are $\int\dot x^2+(A_0+L\varsigma)x^2$ and $\int\dot z^2+(V_0+L\varsigma)z^2$. The matrix $K$ of Section 9 contributes $-2\varsigma W\langle U,KU\rangle$.

**Fields without a partner.** With $\tau=W/t$ and $K\le n$, the following forms suffice:
$$\begin{aligned}
(\mathrm R_0)\quad&\int\dot z^2+V_0z^2\ge0\quad\text{if }z(s_*)=0,\\
(\mathrm R_1)\quad&\int\dot z^2+\big(V_0+\varsigma(N-2\tau)\big)z^2\ge0,\\
(\mathrm R_2)\quad&\int\dot z^2+\big(V_0+\varsigma(2d-4\tau-(\tau-\tfrac d2-1)_+^2)\big)z^2\ge0 .
\end{aligned}$$
The last covers all $n\ge2$, by minimizing $n^2+(d-2-2\tau)n$ over real $n\ge2$.

### One completion for all pairs

Set $k_0^2=3/M<1$ and
$$J=-k_0\frac{1+a_1X}{1+a_0X^2}\ \text{inside},\quad J=k_0\ \text{outside},\qquad
f_*=\frac{W\omega}{1-W}+\theta-\rho\kappa+\tfrac12\ \text{inside},\quad f_*=-\frac2s-c_s\ \text{outside}.$$
Inside, $-f_*$ is the logarithmic derivative of $\sqrt{1-W}\,\varphi\sinh^\rho r/\sqrt r$. That function solves the equation for $x$ in degree zero, because $\varphi$ and $g\varphi$ solve theirs. So $\mathcal A=A_0+\dot f_*-f_*^2$ vanishes inside. Outside we need $\mathcal A>0$. Finally let
$$Q=1-J^2,\qquad C=\frac{2\sqrt\varsigma\,W}{\sqrt{\hat pt}}+Jf_*-\dot J+J(\kappa-1).$$
The last term is the curvature term. The first two have poles $\pm2k_0/|s|$ at the sphere, which cancel on both sides. For a pair of degree $n\ge1$, with the sign of the second basis vector reversed,
$$\begin{aligned}
\mathcal P_L={}&\int\Big[\big(\dot x+f_*x+\sqrt{L\varsigma}\,Jz\big)^2+\big(\sqrt{L\varsigma}\,x+J\dot z-Cz\big)^2\Big]ds\\
&+\int\Big[Q\dot z^2+2JCz\dot z+\big(V_0+2(d-2)\varsigma\tau+N\varsigma Q-C^2\big)z^2\Big]ds+(L-N)\int\varsigma Qz^2\,ds+\int_{s>0}\mathcal Ax^2\,ds .
\end{aligned}$$
To check it, collect the products of $x$ and $z$. They are $2\sqrt L\big[\sqrt\varsigma J(xz)^{\cdot}+\sqrt\varsigma(Jf_*-C)xz\big]$. Integrate by parts with $(\sqrt\varsigma)^{\cdot}=\sqrt\varsigma(1-\kappa)$. The boundary terms vanish since $x=O(|s|)$ at the sphere. What is left is $-4\sqrt L\,\varsigma W\xi\zeta$, the term from $K$. The remaining diagonal term from $K$ is $2(d-2)\varsigma\tau z^2$.

So every pair is covered by one more scalar form, for free $z$:
$$(\mathrm R_p)\quad\int Q\dot z^2+2JCz\dot z+(F-C^2)z^2\ge0,\qquad F=V_0+2(d-2)\varsigma\tau+N\varsigma Q .$$
With $h=1+bs$ and $e=r/R$ the exterior condition reads
$$(\mathrm A)\quad\frac{3h^2}{D_0s}\big[\delta R^2(e^2-1)+N(\varsigma_R-\varsigma)\big]+(2b+b^2s)(3+h^{-2})-4c_s-s\Big[c_s^2+a^2r^2\big(1+\tfrac\eta4\big)-P\varsigma-\tfrac14\Big]>0 .$$

There is no angular degree and no index left to truncate.

### The scalar inequalities

**Barrier.** Travel from each end of the line towards the sphere with a function $\phi$ that starts at $0$. If along the way
$$\phi'\le F-\phi^2-\frac{(C\mp J\phi)^2}Q,$$
then the part of $(\mathrm R_p)$ on that side is at least $\phi\,z^2$ at the point reached. The sign is minus from the left and plus from the right. This follows from $C^2+(JC-\phi)^2/Q=\phi^2+(C-J\phi)^2/Q$. The form is positive if the two values at the sphere have a positive sum. The other three forms are the case $J=C=0$. For $(\mathrm R_0)$ one barrier runs from the centre to $s_*$ and the other from outside to $s_*$, and both only have to stay finite.

**Radial functions.** They solve first order equations with a regular singular point at the sphere or at the centre. Near the sphere, for example, $(\varphi\sinh^\rho r)^{\cdot}/(\varphi\sinh^\rho r)=-(1/X+\hat\tau)$ with
$$X\hat\tau'+2\hat\tau=-1-X(\hat\tau+\hat\tau^2+a^2r^2-P\varsigma).$$
The program encloses each solution between a computed lower and upper solution on every mesh cell, uniformly over a cell of radii. That the solutions stay finite also shows that $aR$ and $bR$ are first frequencies.

**Frequencies.** Both decrease in $R$. They are enclosed by changes of sign of the hypergeometric function at the ends of small radius intervals.

**Ends of the line.** Near the centre $F-C^2/Q\ge0$ by monotone bounds, so $\phi=0$ may be used up to the first mesh point. Far outside the term $e^{2s}$ dominates and the same holds.

**Result.** There are 85 rows of weights and about 8600 radius cells. All five conditions hold on every cell, from $R=0$ on. The cell at $R=0$ includes flat space. So the program also gives a separate verification of Wu and Peng's inequalities for $4\le d\le14$, with other weights.

**Passage to all fields and equality.** The argument of Wu and Peng (their section 8) applies without change. Smooth, cut off near $A$, correct the mean on the sphere $r=r_*$, and truncate the harmonic expansion. If $\mathcal L(U)=0$ the barriers force $z=0$, the second square forces $x=0$ in positive degree, and $\mathcal A>0$ leaves only $u\in\mathbb R\varphi_A$. This is the same equality case as in Section 9.

**Potentials.** Let $0\le V_{\mathrm{pot}}\in L^\infty(\Omega)$. The spectrum of $-\Delta+V_{\mathrm{pot}}$ still lies above $\rho^2$, and the potential adds $\int V_{\mathrm{pot}}(\hat p|u|^2+t|v|^2)\ge0$ to $\mathcal L(U)$. So wherever this computer comparison applies, it also holds for $-\Delta+V_{\mathrm{pot}}$ on $\Omega$, with the ball still taken for $-\Delta$. The form of Section 9 has weights $1-W$ and $1-W+\theta$. These are nonnegative too, so the same extension holds for $R\ge R_d$.

### Checks

1. All rows pass with one version of the program and one table. The run was split over two machines and took about nine minutes of ten cores in total. The option `quick` tests one radius cell from every row in about one minute.
2. Three controls fail as they must. They use $M<3$, a doubled exterior constant, and dimension eighteen, where Corollary 9.9 rules out all weights.
3. The completion identity agrees with quadrature for random data in dimensions 4, 9 and 14, to 15 digits.
4. At 15 radius cells in dimensions 4 to 14 I compared $W$, $\omega$, $V_0$, $C$, $F$ and the potential in $(\mathrm R_1)$ with exact hypergeometric modes, starting from the definitions. All 3780 values lie in the computed enclosures. So do 360 values of $(\mathrm A)$ at six cells.
5. The smallest margins occur in dimension fourteen near $R=0$, as in flat space. There the program uses a mesh of 1/4800 and radius cells of width $.0002$ in $R^2$.

### Literature

In flat space the range $d\le14$ is due to Wu and Peng. For $\mathbb H^d$ with $d\ge4$ I know of no earlier result at every index. My searches this week found none, but Zenodo and MathSciNet could not be searched from here. Priority is open.

### What remains

1. An independent review. Look first at the residual estimate, the term $J(\kappa-1)$ in $C$, the sign rule in the barrier and the tail bounds in the program.
2. Transfer to Section 9 of the draft. Theorem C could replace the separate certificates below $R_d$ in dimensions four, five and six. It would leave one program for all of them.
3. **Higher dimensions.** Curvature helps. In a floating point search all five conditions had positive margin at some sampled weights from about these radii on.

| $d$ | 15 | 16 | 17 | 18 | 20 | 25 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|
| radius | .7 | .9 | 1.1 | 1.2 | 1.7 | 2.1 | 2.6 | 3.5 |

   I sampled radii between .4 and 5 only, two to four steps per dimension, and nothing here is certified. Below the listed radius the search found no weights, which proves nothing. The hand proof starts at $7.982$ and $8.190$ in dimensions fifteen and sixteen. So the next certificate should cover the gap in those two dimensions. Corollary 9.9 excludes the method for $d\ge17$ and $R\le\frac1{20}$.

**Correction, 30 December.** The words "with the sign of the second basis vector reversed" above are wrong. The basis is $eY$, $K(eY)/\sqrt L$ without a change of sign, as Codex wrote in Theorem 9.8. The displayed identity is right for that basis.

## Twenty-sixth reading, 30 December. Theorems 9.6, 9.8 and 9.11, and every radius in dimension fifteen

Prepared for Lotfi Hermi. Sources read: sign-domains `89f0f6b912861ae3` and the coupled checker `89dc5ddf6ff9e512`.

### Review

1. **Theorem 9.11, the matching radius by hand. OK.** I checked every step from the definitions. The parts are the frequencies, the mode bounds by Gronwall, the size of $\delta$, the product estimate, forms (I) and (III), the boundary term, the Wronskian bound, the transport bound with its saving $c/h$, the weighted Cauchy–Schwarz step and the average over the interval. The uniform trace estimate, which Codex asked about, holds also for small $t/h$. Computed values at large $\rho$ agree with the claimed scales.
2. **Theorem 9.6 in dimension five from radius five. OK.** I recomputed the constants by hand, except the tabulated bound $K>4.9$ at $R=5$.
3. **Codex's changes to the checker. OK.** The separate rounding of product and sum, the last validation of each barrier step and the guard on the frequency bracket are all needed and correct.
4. **Theorem 9.8.** I read the proof through, including the variational levels, the equality cases and locally integrable potentials, and found no error. The program is the one I supplied, so an independent reading of it is still wanted.

### Dimensions fifteen to twenty with the method of Theorem 9.8

The checker now has 46 more rows. With $R_d$ from Theorem 9.6 they prove the comparison at every index for the radii in the first row. The second row uses the variable exterior multiplier described below.

| $d$ | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|
| all $R\ge$, with $g=1$ outside | 1 | 1.1 | 1.4 | 1.45 | 1.6 | 1.95 |
| all $R\ge$, with $g$ free outside | 0 | .8 | 1.05 | | | |

Codex's guard on the frequencies was too weak in dimensions 18 to 20. I replaced it by a stronger one. At the third scaled frequency $k$ the first zero is at least $\sqrt{\pi^2+\nu(\nu-1)\sigma_R}/k$. Consecutive zeros differ by at least $\pi/k$ because the potential is nonnegative. Hence $k\ge2\pi+\sqrt{\pi^2+\nu(\nu-1)\sigma_R}$, and an upper endpoint below this number excludes the third root.

### Theorem D. Every radius in dimension fifteen

**Theorem D (computer assisted).** Theorem 9.8 also holds for $d=15$ at every radius. The same is true in $\mathbb R^{15}$. For bounded open $\Omega\subset\mathbb R^{15}$ and every $m\ge1$
$$\frac{\lambda_{m+1}(\Omega)}{\lambda_m(\Omega)}\le\frac{j_{15/2,1}^2}{j_{13/2,1}^2}=1.2295\ldots$$

For $R\ge1$ this is the table above. The new part is $0\le R\le1$, where $R=0$ is flat space.

**The new idea.** All earlier versions, including those of He and of Wu and Peng, take the multiplier $g=1$ outside the ball. Nothing in the proof requires this.

- *Centre.* Lemma 9.3 uses only that $F_A=g(r)\Gamma(\omega)$ is bounded and continuous in $A$, and that it tends to a positive multiple of $-\Gamma(\eta)$ as $A\to\infty$. So $g$ may be any positive bounded Lipschitz function that equals one far away.
- *Zero cost.* Inside the ball $g$ must be the quotient of the two modes, because the comparison is an equality there. Outside there is no such condition.
- *Form.* With $W=g^2$ and $\omega=\dot g/g$ the formulas for $A_0$ and $V_0$ in Theorem 9.8 hold for variable $g$ on both sides. The weights are $\hat p=1+\eta-W$ and $t=\beta+f-W$.

A small bump in $g$ outside, about eight percent, raises $\Delta W$ where the test in degree one needs it. In dimension fifteen with $g=1$ outside, the search at $R=0$ was borderline. With the bump there is room.

**Weights.** Put $u=|s|$. Inside, $\eta=0$ and $y=y_0Y_i(u)$ with $y_0=M\sigma_R/D_0$. Outside,
$$g=1+u^2g_2(u),\qquad \hat p=H_0u^2p(u),\qquad t=y_0Y_o(u),\qquad \beta=1+\beta_0y_0 .$$
The functions $Y_i,Y_o,p,g_2$ are cubic splines with nine or ten knots. They satisfy $Y_i(0)=Y_o(0)=p(0)=1$. Beyond their last knots $Y_i,Y_o,\hat p$ are constant and $g=1$. **One set of 35 numbers serves all radii in $[0,1]$.** They are the entry for 15 under `WEIGHTS` in the program.

**Fields without a partner.** The tests $(\mathrm R_0)$, $(\mathrm R_1)$, $(\mathrm R_2)$ keep their form, with $\tau=W/t$.

**Pairs.** One completion for all degrees is no longer enough, so I test each degree. In degree $n$ with $L=n(n+d-2)$ and $Y=(x,z)$ the form is $\int|\dot Y|^2+Y^{\mathsf T}\mathcal MY$ with
$$\mathcal M_{xx}=A_0+L\sigma,\quad \mathcal M_{xz}=-\frac{2\sqrt L\,\sigma W}{\sqrt{\hat pt}},\quad \mathcal M_{zz}=V_0+L\sigma+2(d-2)\sigma\tau .$$
Move outward from the sphere on each side, with $'$ for $d/du$. Suppose a symmetric matrix function $\Psi$ satisfies
$$\Psi'+\mathcal M-\Psi^2\ge0 .$$
Completing the square leaves only the boundary term $\Psi_{zz}(0)\,z(R)^2$ on that side, since $x=O(u)$. So the form is nonnegative if the values of $\Psi_{zz}(0)$ on the two sides add up to zero. The poles at the sphere are removed by
$$\Psi_{xx}=\begin{cases}-f_*+\gamma&\text{inside}\\-2/u+a_0+\gamma&\text{outside}\end{cases}\qquad \Psi_{xz}=\sqrt{L\sigma}\,k_0J,\qquad\Psi_{zz}=c,$$
with $\gamma(0)=0$, $J(0)=1$ and $k_0^2=3/M$. Here $f_*$ is the function of Theorem 9.8, for which $A_0=f_*^2-\dot f_*$ inside. Write $\sqrt\sigma W/\sqrt{\hat pt}=k_0(1/u+a_p)$ and $q=\sigma(1-k_0^2J^2)$. Inside put $f_*=2/u+F_1$, $X_0=0$, $\epsilon=1$. Outside put $F_1=-a_0$, $X_0=A_0-2/u^2+4a_0/u-a_0^2$, $\epsilon=-1$. The matrix $\Psi'+\mathcal M-\Psi^2$ then has the entries
$$\begin{aligned}
xx:&\quad \gamma'+4\gamma/u+(2F_1-\gamma)\gamma+X_0+Lq,\\
zz:&\quad c'-c^2+V_0+2(d-2)\sigma\tau+Lq,\\
xz:&\quad \sqrt{L\sigma}\,k_0\Big[J'+\frac{2(J-1)}u-2a_p+J\big(F_1-\gamma-c+\epsilon(\kappa-1)\big)\Big].
\end{aligned}$$
All terms are regular at the sphere, except that $X_0$ may have a positive pole.

**All large degrees at once.** Keep $\gamma,J,c$ fixed and let $L$ grow. Write the diagonal entries as $r_1+Lq$, $r_2+Lq$ and the square of the third as $Le$. The matrix is nonnegative if both diagonal entries are positive and
$$q^2L+q(r_1+r_2)+\frac{r_1r_2}L\ge e .$$
The left side increases for $L\ge L_1$ if $q^2L_1^2\ge r_1r_2$. If both $r_i$ are positive it is always at least $q(\sqrt{r_1}+\sqrt{r_2})^2$. So one check at $n=40$ covers every $n\ge40$. The degrees $1\le n\le39$ are checked one at a time.

**Verification.** The functions $\gamma,J,c$ are linear on each mesh cell. Then $\gamma/u$ and $(J-1)/u$ are monotone there, and their ranges are given by the end values. The program proposes slopes in floating point and accepts a step only if the matrix inequality holds on the whole cell in outward rounded arithmetic, for a whole interval of radii. The coefficients are enclosed on a mesh four times finer. In the inner tail $\gamma,J,c$ are constant and $L\sigma$ dominates. In the outer tail the two parts of the $xz$ entry have opposite signs, so the larger one bounds it. The factor $e^{2s}$ then gives the inequality for all larger $s$. In degree zero the component $u$ needs only the first entry with $L=0$ outside.

**Result.** All 502 radius cells between 0 and 1 pass at the first attempt, in about six minutes on two machines. The least sums of the barriers are $.085$ in $(\mathrm R_1)$ and $.158$ in $(\mathrm R_2)$. In the pairs the floating-point search leaves an interval of length $.098$ or more for $c(0)$. The tightest degrees are near $n=25$.

**Equality.** The cases of equality are those of Theorem 9.8. If the form vanishes, the strict inequalities in the outer tail and the first order equations force $z=0$. They also force $x=0$ in positive degree and outside the ball in degree zero.

**Dimensions sixteen and seventeen.** The same program with other weights covers $.8\le R\le1.1$ in dimension sixteen and $1.05\le R\le1.4$ in dimension seventeen. There the uniform inequality starts at $n=60$. All 277 cells pass at the first attempt, and the rows with $g=1$ outside cover the larger radii.

### Checks

1. At four radii, 792 values of the coefficients computed from exact modes lie in the enclosures.
2. For random profiles that cross the sphere at $R=.5$, the form from its definition agrees with the coefficient form to nine digits in degrees 1, 3 and 20.
3. The three matrix entries agree with $\Psi'+\mathcal M-\Psi^2$ for random $\gamma,J,c$ to the accuracy of the difference quotients.
4. A separate inward sweep of the full matrix equation in floating point gives the same slack.
5. The first weights I found were wrong. They passed the tests without partner in degrees one to three only, and failed in high degree. The test $(\mathrm R_2)$ caught this. The final run includes it for all $n\ge2$.
6. After moving the ball functions into one routine I repeated every row of the table, on two machines. All 138 rows pass. The least margin in dimension fourteen is again $.0003025843473$. The option `quick` has a fourth control, the weights of dimension fifteen used in dimension seventeen near $R=0$. It must fail.

### Literature and limits

- He proves the flat result for $3\le d\le9$ and Wu and Peng for $d\le14$. On 30 December the newest related repository of Wu and Peng was still the one for dimension fourteen, last changed on 26 December. I found no result for $d=15$. Zenodo and MathSciNet could not be searched from here, so priority is open.
- In flat dimension sixteen the search found no weights, even with a free multiplier. This is a floating-point observation and proves nothing.
- Proposition 9.9 states the assumption $g=1$ outside the ball, and Corollary 9.10 inherits it. Neither covers a free exterior multiplier. Whether an obstruction remains in that larger class is open.

### What remains

1. An independent review of Theorem D. Look first at the claim about Lemma 9.3, the poles at the sphere, the uniform inequality in $L$ and the outer tail.
2. Transfer to Section 9. Theorem 9.8 would then read $2\le d\le15$ at every radius, with the best radii in the table above for $16\le d\le20$.
3. In floating point the free multiplier reaches about .55 in dimension sixteen, .8 in seventeen and 1.1 in eighteen. The best radius for each dimension is open.

## Twenty-seventh reading, 30 December. Every index on spheres, and the second level under a curvature bound

Prepared for Lotfi Hermi. New and not yet reviewed. It answers an open point from the nineteenth reading (hemispheres of $S^d$ for $d\ge4$). Dimensions two and three are Theorems 6.1, 8.1 and 8.3 of [Sign domains](../papers/sign-domains.pdf).

**Theorem E (computer assisted).** Let $4\le d\le10$ and let $\Omega\subset S^d$ be nonempty and open. If $d$ is even, suppose that $\Omega$ contains no pair of antipodal points. If $d$ is odd, suppose that $\Omega$ lies in an open hemisphere, or that $\Omega$ contains no pair of antipodal points and $m$ is odd. For every such $m\ge1$, if $B$ is the geodesic ball with $\lambda_1(B)=\lambda_m(\Omega)$, then
$$\lambda_{m+1}(\Omega)\le\lambda_2(B).$$
The inequality is strict if $\Omega$ is connected and $m\ge2$.

**Larger dimensions.** For $d=11,12,13,14$ the same holds if $B$ has radius at most $1,\ .85,\ .7,\ .4$. By the count of odd harmonics below, this covers every $m\ge365$ for $d=11$, every $m\ge6189$ for $d=12$ and every $m\ge77521$ for $d=13$.

**An explicit bound.** Put $\Lambda_d=\lambda_2/\lambda_1$ for the ball of volume $\frac14|S^d|$. The ratio $\lambda_2/\lambda_1$ of a ball increases with its radius up to $\pi/2$ by [Ashbaugh and Benguria, Theorem 1.3](https://arxiv.org/pdf/math/0008088#page=4). So $\lambda_{m+1}(\Omega)\le\Lambda_d\,\lambda_m(\Omega)$ for every $m\ge2$ covered by the theorem.

| $d$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| $\Lambda_d$, all $m\ge2$ | 2.138 | 2.029 | 1.957 | 1.906 | 1.869 | 1.840 | 1.817 |
| hemisphere, $2(d+1)/d$, all $m\ge1$ | 2.5 | 2.4 | 2.334 | 2.286 | 2.25 | 2.223 | 2.2 |

The entries are rounded up from floating-point values.

### Which radii are needed

For $m=1$ the theorem is due to Ashbaugh and Benguria. Their Remark (1) after (6.11) allows sets without antipodal pairs. Let $m\ge2$. Then $|\Omega|\le\frac12|S^d|$. The nodal domains of a second eigenfunction, or two components, give two disjoint open sets with first level at most $\lambda_2(\Omega)$. One of them has volume at most $\frac14|S^d|$. By the Faber–Krahn inequality on the sphere, $\lambda_m(\Omega)\ge\lambda_2(\Omega)\ge\lambda_1(B_{R_K})$ where $|B_{R_K}|=\frac14|S^d|$. So $R\le R_K$, and the equator $r=\pi/2$ keeps a positive distance from the ball.

| $d$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| $R_K<$ | 1.2162 | 1.2567 | 1.2859 | 1.3083 | 1.3262 | 1.3408 | 1.3531 |

Large indices need less. The odd extension of $H^1_0(\Omega)$ and the odd harmonics give $\lambda_m\ge k(k+d-1)$ for odd $k$ as soon as $m$ exceeds the number of odd harmonics of degree below $k$.

### The form on the near hemisphere

Fix $A\in S^d$ and polar coordinates $X=A\cos r+\omega\sin r$. Put $\widehat U(X)=U(X)+U(-X)$ on $r<\pi/2$ and $F_A=g(\min(r,\pi-r))\,\Gamma(\omega)$. The multiplier is odd under $X\mapsto-X$. The two terms of $\widehat U$ have disjoint supports up to null sets. So all energies of $U$ and $F_AU$ on $\Omega$ equal those of $\widehat U$ and $F_A\widehat U$ on the near hemisphere. This is the reflection of Section 6, and $\widehat U$ has no boundary condition at the equator.

The computation of Theorem 9.8 applies with the following changes.

1. $\sigma=r^2/\sin^2r$ and $\kappa=r\cot r$, so again $\dot\sigma=2(1-\kappa)\sigma$. Also $a^2=\lambda_1+\rho^2$.
2. In the inequality $D_{\beta,f}\le0$ the constant $a^2$ becomes $e^2=\lambda_1-d$. Indeed $\mu_j\ge\lambda_1(\Omega)\ge d$ by the first odd harmonic, hence $(\lambda_1-\mu_j)^2\le e^2(\lambda_1-\mu_j)$ for $j\le m$.
3. The variable $s=\log(r/R)$ ends at $s_e=\log(\pi/2R)$, and the form has the additional end term
$$\tfrac12\big(x(s_e)^2+z(s_e)^2\big).$$
The factor $\sin^{\rho}r$ contributes $-\rho\cot r=0$ there. The factor $\sqrt r$ contributes $\frac12$. The weights contribute nothing, even if they are not flat at the equator, because $\int[\pi_0\dot\xi^2+\frac12\dot\pi_0(\xi^2)^{\cdot}]=\int[\dot x^2-(\dot\pi_0/2\pi_0)^2x^2]$ for $x=\sqrt{\pi_0}\,\xi$.
4. A harmonic of odd degree in $\omega$ is odd, and $\widehat U$ is even at the equator. So $x=z=0$ at $s_e$ in odd degrees.

As in Theorem D the multiplier and the weights are free outside the ball.

**Tests.** Fields without a partner are tested by the scalar barriers $(\mathrm R_0)$, $(\mathrm R_1)$, $(\mathrm R_2)$, travelling inwards from the equator. The initial value is at most $\frac12$. In degree one it is arbitrary. For pairs use the matrix $\Psi$ of Theorem D. It needs
$$\tfrac12 I-\Psi(s_e)\ge0\quad\text{in even degrees}$$
and nothing at $s_e$ in odd degrees. The uniform test for all $n\ge40$ keeps $J$ fixed while $\Psi_{xz}=\sqrt{L\sigma}\,k_0J$ grows with $L$. So there $J$ is led to zero before the equator.

### A common centre

*Odd $d$, $\Omega$ in the open hemisphere about $o$.* Take $A$ in the closed hemisphere and frames parallel along geodesics from $o$. At a boundary point $A=\exp_o(\frac\pi2\eta)$ the unit vector $-\eta$ points to $o$, and $-\eta\cdot\omega=o\cdot X/\sin r>0$ for $X\in\Omega$. For $V=\sum e_jv_j$ this gives
$$\operatorname{Re}\langle M(A)v,\Gamma(-\eta)v\rangle=\int g\,(-\eta\cdot\omega)|V|^2>0\qquad(v\ne0).$$
So the segment from $M(A)$ to $-I_m\otimes\Gamma(\eta)$ consists of invertible matrices, and the proof of Lemma 9.3 applies. The argument works in even dimensions too.

*Even $d$, no antipodal pairs.* Let $\mathcal S$ be an irreducible complex Clifford module of $\mathbb R^{d+1}$ with skew-Hermitian $c(x)$, $c(x)^2=-|x|^2$. For $A\in S^d$ let $\mathcal S_A^\pm$ be the eigenspaces of $c(A)$ for $\pm i$. For $\omega\perp A$ the matrix $c(\omega)$ anticommutes with $c(A)$ and maps $\mathcal S_A^+$ to $\mathcal S_A^-$. Take $\Gamma=c|_{\mathcal S_A^+}$ and fields with values in $\mathcal S_A^+$. The compressions $M(A):\mathbb C^m\otimes\mathcal S_A^+\to\mathbb C^m\otimes\mathcal S_A^-$ are continuous on all of $S^d$, since $g$ vanishes at both poles. If all were invertible, the bundles $m\mathcal S^+$ and $m\mathcal S^-$ over $S^d$ would be isomorphic. But $\mathcal S^+\oplus\mathcal S^-$ is trivial, so the two top Chern numbers are opposite. They are not zero. With the projection $P=\frac12(1-ic)$ onto $\mathcal S^+$ the density $\operatorname{tr}(P(dP)^d)$ is a constant multiple of $\operatorname{tr}\big(c(A)c(v_1)\cdots c(v_d)\big)$ for an oriented orthonormal frame $v_i$ at $A$. The product is a nonzero scalar matrix, as $d+1$ is odd. This contradiction gives a singular centre for every $m$. For $d=2$ it is the winding number $\pm2m$ of Section 8.

*Odd $d$, no antipodal pairs, odd $m$.* This extends the argument for $S^3$ in Theorem 8.2 of the draft to every odd dimension. Put $n=2^{(d-1)/2}$. The products $c(A)c(\omega)$ act on a complex half-spinor space $\mathcal S^+\cong\mathbb C^n$ of $\mathbb R^{d+1}$, which does not depend on $A$. They are skew-Hermitian and satisfy the Clifford relations, so $F_A(X)=g(\min(r,\pi-r))\,c(A)c(\omega)$ is an admissible multiplier. Since $c(A)c(\omega)\sin r=c(A)c(X)+A\cdot X$, it is odd in $A$ as well as in $X$. Its compression $M(A)$ to the first $m$ modes is therefore an odd family of skew-Hermitian matrices of order $mn$. If all were invertible,
$$G(t,y)=tI+|y|\,M(y/|y|),\qquad t^2+|y|^2=1,$$
would be an odd continuous map from $S^{d+1}$ to $GL_{mn}(\mathbb C)$. Let $\xi$ be the complexified tautological line bundle over $\mathbb{RP}^{d+1}$. The map $[x,v]\mapsto([x],G(x)v)$ would trivialize $mn\,\xi$. But $\xi-1$ has order exactly $2^{(d+1)/2}=2n$ in $\widetilde K(\mathbb{RP}^{d+1})$ (Adams, Vector fields on spheres, [Ann. of Math. 75 (1962)](https://doi.org/10.2307/1970213), Theorem 7.3, p. 622. With $n=d+1$ and $m=0$ there the group is cyclic of order $2^f$, $f=\lfloor(d+1)/2\rfloor$, generated by $\xi-1$. The same order is used in [arXiv 0911.1810](https://arxiv.org/pdf/0911.1810), Propositions 2.2 and 2.4 and Theorem 2.5). So $m$ would be even. This contradiction gives a singular centre for odd $m$. For $d=3$ it recovers the parity in Theorem 8.2. The Chern classes of $mn\,\xi$ alone do not suffice when $d=5$, since $\binom{4m}{i}$ is even for $i=1,2,3$. For even $m$ this argument gives nothing. On $S^3$ the even indices needed the deformation of Theorem 8.3.

**Conclusion.** At a singular centre $F_AU$ is orthogonal to the first $m$ modes, and the form inequality with min–max gives the theorem. Equality forces $\widehat U$ to be a constant multiple of the ground state of the ball about $A$, by the argument of Theorem 9.8. Then $\lambda_m(\Omega)$ has an eigenfunction of one sign, and $m=1$ if $\Omega$ is connected.

**Equality.** Suppose that every index is covered, so $\Omega$ lies in an open hemisphere, or $d$ is even and $\Omega$ has no antipodal pairs. Let $m\ge2$ and let $B$ have radius $R$. Then $\lambda_{m+1}(\Omega)=\lambda_2(B)$ holds exactly when $m$ components of $\Omega$ are geodesic balls of radius $R$ up to sets of capacity zero, and all other components have first level at least $\lambda_2(B)$.

*Proof.* Such sets give equality. Conversely choose the first $m$ modes on single components, with $j_i$ of them on $\Omega_i$. If $j_i\ge1$, then $\lambda_{j_i}(\Omega_i)\le\lambda_1(B)$ and $\lambda_{j_i+1}(\Omega_i)\ge\lambda_2(B)$. Let $B_i$ be the ball with $\lambda_1(B_i)=\lambda_{j_i}(\Omega_i)$. Its radius is at least $R$. Hence
$$\lambda_2(B)\le\lambda_{j_i+1}(\Omega_i)\le\lambda_2(B_i)\le\lambda_2(B),$$
and all are equal. The strict inequality for connected sets gives $j_i=1$, and the equality case of Ashbaugh and Benguria gives a ball of radius $R$. A component with $j_i=0$ has first level at least $\lambda_{m+1}(\Omega)=\lambda_2(B)$. ∎

The same argument applies on $S^3$ in Theorem 8.3 of the draft. An outside reader of the draft suggested stating this case.

### Verification

The program is [check_spherical_coupled.py](../python/check_spherical_coupled.py). It imports the interval arithmetic, the sweeps and the matrix test from [check_hyperbolic_coupled.py](../python/check_hyperbolic_coupled.py), and holds its own coefficients, equator conditions, tails and tables. For each cell of radii it proves the three scalar tests, the matrix test for $1\le n\le39$, and one test for all $n\ge40$. Cells that fail are divided up to three times. A dimension passes only if no cell is left and the rows join with equal endpoints.

| $d$ | radii | rows | cells | least $(\mathrm R_1)$ | least $(\mathrm R_2)$ | least pairs |
|---|---|---|---|---|---|---|
| 4 | $[0,1.2162]$ | 4 | 51 | 1.475 | 1.824 | 3.039 |
| 5 | $[0,1.2567]$ | 3 | 56 | .827 | 1.395 | 2.727 |
| 6 | $[0,1.2859]$ | 4 | 111 | .321 | 1.618 | 2.470 |
| 7 | $[0,1.3083]$ | 5 | 144 | .591 | 1.368 | 2.269 |
| 8 | $[0,1.3262]$ | 7 | 147 | .493 | 1.049 | .890 |
| 9 | $[0,1.3408]$ | 9 | 189 | .309 | .0029 | .575 |
| 10 | $[0,1.3531]$ | 11 | 257 | .074 | .049 | .293 |
| 11 | $[0,1]$ | 3 | 134 | .107 | 1.559 | .275 |
| 12 | $[0,.85]$ | 3 | 120 | .063 | 1.616 | .371 |
| 13 | $[0,.7]$ | 3 | 187 | .0029 | .350 | .089 |
| 14 | $[0,.4]$ | 2 | 72 | .0030 | .420 | .174 |

The table covers 54 rows and 1,468 cells. Rows were certified on two machines while the program was being finished. Later changes added further ways to split an interval, which cannot undo a pass, and replaced weights only in rows that were then run again. The final program passes one cell from each row, and its three controls fail as they must.

The margins of $(\mathrm R_1)$ and $(\mathrm R_2)$ are the least certified slack of the trace conditions. The last column is the slack between the starting slopes from the two sides, over all degrees. None of them is a distance to failure of the theorem.

**What I checked besides the program.**

1. The form from its definition, by quadrature on trial fields, agrees with the coefficients plus the end term $\frac12(x^2+z^2)$ to five or six digits for $d=6$, $R=1.1$ and $n=1,2,5$.
2. At 2,660 random points in dimensions 4, 6, 9 and 10, separate high-precision values of all coefficients lie inside the enclosures.
3. A finite element discretization of the paired form at $d=10$, $R=1.19$, one of the tightest radii, is positive for $1\le n\le40$. Its least normalized eigenvalue is $.65$, at $n=14$.
4. Three controls fail as they must. They use weights from the wrong dimension, a radius beyond the equator and a transverse weight that is too small.
5. For the odd-index centre I searched for zeros of the least singular value for random point masses without antipodal pairs in $S^3$ and $S^5$. A zero was found in every case with $m=1,3$. It was also found with $m=2$, where the topological argument is silent.
6. The radii $R_K$ and the ratios $\Lambda_d$ were recomputed with 30 digits.

### Literature

Web searches on 30 December found no comparison at every index on spheres or in hyperbolic space. The closest results are these.

- [Ashbaugh and Benguria, Trans. AMS 353 (2001)](https://arxiv.org/pdf/math/0008088). The first pair, for domains in a hemisphere of $S^d$.
- [Lu, Seto and Tuerkoen, arXiv 2612.27658](https://arxiv.org/html/2612.27658), 18 December 2026. A sharp bound for the first gap of convex domains in a hemisphere. No higher indices. New to these notes.
- [Huang, Song, Zhou and Zou](https://arxiv.org/html/2611.40467). Every index in the Euclidean plane.
- [Wu and Peng](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14). Every index for bounded Euclidean domains through dimension fourteen.

RD supplied three further sources on 30 December. I read the statements used here.

| Source | What it gives |
|---|---|
| Adams, [Vector fields on spheres](https://doi.org/10.2307/1970213), Theorem 7.3, pp. 622–623 | The order $2^{(d+1)/2}$ used in the centre for odd $m$. Confirmed |
| Sperner, [Zur Symmetrisierung von Funktionen auf Sphären](https://doi.org/10.1007/BF01214695), theorem on pp. 325–326 | $\int|\nabla u^*|^p\le\int|\nabla u|^p$ for smooth $u$ on $S^n$, $n\ge2$, with $u^*$ the cap rearrangement. The paper does not state the eigenvalue bound. Applied to nonnegative test functions of compact support it gives Faber–Krahn on the sphere for every open set, as used for $R_K$ |
| Benguria and Linde, [Duke Math. J. 140 (2007)](https://doi.org/10.1215/S0012-7094-07-14022-5) | Theorem 1.1, p. 245: the sharp bound for $\lambda_2$ on bounded open sets in $\mathbb H^n$, with equality only for geodesic balls. Lemma 7.1, p. 263: $g$ increases and $g'^2+(n-1)g^2/\sinh^2$ decreases. This is exactly what Theorem F below uses for $\kappa<0$. Their proof of Theorem 1.1 uses rearrangement and a comparison of Chiti type (Section 5, from p. 258, and Section 9). Variable curvature is not treated |

Still not opened: Ashbaugh and Benguria, On the Payne–Pólya–Weinberger conjecture on the n-dimensional sphere, General Inequalities 7 (1997), DOI 10.1007/978-3-0348-8942-1_10. It concerns the first pair on $S^n$. The proofs here cite their 2001 paper instead.

Zenodo and MathSciNet were not searched. Priority is open.

### What remains

- Even $m\ge2$ on spheres of odd dimension $d\ge5$, for sets without antipodal pairs that lie in no hemisphere.
- Middle radii for $d\ge11$. In floating point my search finds weights for $d=11$ except for about $1.08<R<1.19$, and for $d=12$ except for about $.9<R<1.22$. The search failing there proves nothing about the inequality.
- Hand proofs for any of the ranges of radii.

**Please referee first:** the step from $a^2$ to $e^2=\lambda_1-d$, the end condition $\frac12I-\Psi\ge0$ at the equator, the Faber–Krahn bound on $R$, the centre arguments in even and odd dimensions, and the sign $\kappa-1<0$ in the tail bounds.

### Referee report on Codex's converse for free exterior multipliers

Scope: Proposition 9.9, Corollary 9.10 and the matrix extension in [Sign domains, pp. 54–62](../archive/sign-domains-3a89107510701725.pdf#page=54), with [the witness program](../python/check_coupled_obstruction.py). Verdict: OK for the steps listed here. I did not repeat the asymptotic width estimates of Proposition 9.9 beyond checking their orders.

1. **Angular matrix.** I rebuilt it from sphere degrees. On the span of $fe$ and $T$ in degree $n$ the part of $\Gamma(\omega)U$ lies in degrees $n\pm1$. The extra angular cost beyond $N$ has eigenvalues $2n$ and $-2(n+N-1)$. So the matrix is $\begin{pmatrix}0&2\sqrt L\\2\sqrt L&-2(N-1)\end{pmatrix}$, which is the term $2NY^2-2Y^2-4\sqrt L\,XY$ of the text. The linear field with $K=1$ goes to pure degree two and costs $2Z^2$.
2. **Signs at the sphere.** Moving derivatives onto the unweighted factors leaves $-P(R)[XX']-D(R)[YY'+ZZ']$ with jumps outside minus inside. With $P(R)=0$ and $D_*>0$ this has the sign used.
3. **Witnesses.** The rational program passes. In separate floating-point code I solved for the best multiplier on a mesh instead of using the polynomials $H$. The largest possible value of the integral is $-.0248$ in dimension 16 and $-.1443$ in 17. The certified bounds are $-.017$ and $-.137$. The flux jumps are $.0078$ and $.0085$.
4. **Dimensions 18 and up.** The weighted Poincaré step is right. For $f=\sin k_Rx$ one gets $-(v^2f')'\ge3k_R^2v^2f$ from $v'/v\le-k_R\tan k_Rx$, and the maximization over $\|vG'\|$ is exact. The constants $L$ and $H_*$ are right. I also solved the degree-one test numerically in the flat case with the best $G$. It does not exclude dimension 17 for $P_*=0,1,2,3$ and does exclude 18 to 29, 40, 60, 100 and 200. In dimension 18 the excess is $.025$ for $P_*=0$ and $.066$ for $P_*=1$. So the choice $P_*=1$ there and the separate argument for 16 and 17 are both needed for this method.
5. **Averaging.** The covariance of $T$ is $\frac1{d-1}\big(\sum_j(\Gamma(\omega)^*\Gamma(e_j)e)^{\otimes2}-e\otimes e\big)$. Its spherical mean is $\Pi$, since the terms $\omega_i\omega_j$ with $i\ne j$ average to zero. The field $Z$ has the same mean and unit expected square. The root mean square $G$ satisfies $G'^2\le\langle g_r^2\rangle$. This gives the extension to matrix weights as stated.

These results concern the quadratic form on arbitrary fields. They leave the eigenvalue inequality itself open in dimensions 16 and up.

### My audit of Theorem D

I tested accepted certificates in dimension 15 against the exact coefficients at 33,120 random points in three radius cells, $[0,.02]$, $[.5,.503]$ and $[.99,.995]$. The least normalized eigenvalues of the matrix inequality were $.055$, $.083$ and $.126$.

### Referee report on indices up to seven in dimension sixteen

Scope: [Lemma 9.12 and Theorem 9.13](../archive/sign-domains-3a89107510701725.pdf#page=64) in source ea6e3743d7d6bba4. Verdict: OK for the mathematics. I did not repeat the interval run.

1. **Lemma 9.12**, $\|S_n\|^2\le n(n+2k-2)$ for $1\le k\le9$. I redid each step. The two averages are $k-m-\lambda$ and $(n-2)\lambda+k-m$. The commutator is $J_{ab}=-\frac12C_{ab}+E_{ab}$. The last coefficient exceeds $n(9-k)/4+2k-3>0$. The example in the exterior algebra is right.
2. **Theorem 9.13.** $K\le n$ on the compressed space gives $D_n\le n-S_nS_n^*/n$. The splitting into the pair $(x,qz)$ and a free part is an identity at every radius. The field lies in the real span of $m$ vectors, and so does its spherical mean. The axis can therefore be chosen in that span. This is the only use of $m\le7$.
3. **Numerical cross-check.** Separate code without intervals finds all tests positive with the printed weights for $n=1,\ldots,190$. The least trace margin is $.053$, and the least margin of the pairs is $.262$ at $n=26$.

### Referee report on the obstruction in three directions

Scope: [Proposition 9.14](../archive/sign-domains-3a89107510701725.pdf#page=67) in the same source. Verdict: OK for the flat argument. I read the curvature errors and the averaging over rotated frames, and did not recompute them.

$KZ_n=nZ_n$ and the constants $72,90,1334,1392$ are right. In my own integration the interior loss is $.0393$ (the proof uses $>.038$), and the exterior zero lies at $1.387<1.4$. The final quantity is $-.0038$ at $p_*=1.1$, where the form would need at least zero.

### Referee report on limits, extremal measures and directional energies

Scope: [Section 14](../archive/sign-domains-3a89107510701725.pdf#page=76) in source 6f6d4b52551eda07. Verdict: OK. I checked every step of the arguments below and did not open the cited sources (Bucur and Buttazzo, El Soufi and Ilias, the periodic potential paper).

1. **Weak limits.** The compactness of $h(H_j)f$ passes through powers of the resolvent. Self-adjointness and the norm bound turn weak into strong convergence. The bound $\frac\Lambda4\|(b-1)Z\|^2$ is the maximum of $\sqrt\Lambda\,t\|(b-1)Z\|-t^2$. Dropping the potential uses only $b\ge0$.
2. **Dimension seventeen field.** With $\tan\phi\approx2x^5/.215^5$ the leading residual is $-40x^3/.215^5$, as stated. The remaining terms are $O(x^8)$. The order of limits, first $\epsilon$ and then $\tau$, is right.
3. **Attainment.** The sum $\sum_\alpha\|P\chi_\alpha u\|^2$ is at least $1-(1+\delta/2)/(1+\delta)>0$, so mass cannot vanish. The limiting projection has rank $k$ with $1\le k\le m$, and $c\le S_k\lambda_k\le S_k$ forces $k=m$. No compact resolvent is needed at the limit.
4. **Two eigenspaces.** I recomputed the transformed form with the Jacobian. The first-order term is $-2\nabla z\cdot DX\nabla z+\frac12z^2\Delta\operatorname{div}X$. The error is $O(t^2)$ relative to $q_\nu+\|\cdot\|^2$, uniformly for a fixed list of fields. The separation step uses a cone whose polar gives $f\ge0$ and leaves $h$ free, which gives equality $\nu$-almost everywhere. If $c$ is the bottom of the essential spectrum, tightness of the upper family comes from the density inequality, and lower semicontinuity gives exact energy $c$. So the common mixture is valid there too.
5. **Balance law and convex order.** $4\operatorname{div}T=\nabla\Delta D$ follows, and $X=e\int\phi$ gives (14.3). The second moment gives the variance difference $(c-1)/(2M_e)$. The formula for $P$ has the right sign and $P(0)=1$.

### Can martingale transport give a joint coupling?

Section 14 gives one martingale coupling for each direction $e$. Strassen's theorem would give a joint one if the convex order held for functions on $\mathbb R^d$. The literature shows that directions are not enough.

- [Guéant, arXiv 2610.07404](https://arxiv.org/pdf/2610.07404) gives a finite counterexample in the plane (Theorem 1, p. 6) and a radial counterexample in every dimension $d\ge2$ (Theorem 2, p. 15). In both, all projections are in convex order and the measures are not.
- Here the situation is further from the classical one. The measures $L_e,H_e$ are built from $\partial_eu_i$ and $\partial_ev_i$, so they change with $e$. They are not projections of one pair of measures on $\mathbb R^d$. The joint object is the matrix-valued measure $T\,dx$ with $4\operatorname{div}T=\nabla\Delta D$.
- The nearest theory I found is the order on matrix-valued states in [Davidson and Kennedy, Noncommutative Choquet theory](https://www.math.uwaterloo.ca/~krdavids/Preprints/DavidsonKennedy_ncChv3.pdf). I saw only an excerpt (Theorem 8.5.1).

Searches on 30 December found no paper that uses martingale transport or convex order for ratios of Dirichlet eigenvalues. The convex order also holds automatically for any pair with $D\ge0$ and the balance law, so it does not exclude $c>C_d$ alone. Useful progress would have to use the orthogonality of the two families or the matrix structure.

### Outside suggestions on the draft

RD forwarded four suggestions from Gemini.

1. *Use the concrete spinors in dimension sixteen for every $m$.* The reason given is wrong. The real half-spinors have dimension 128, not 16. The idea is still useful for a few more indices. The certificate needs $\|S_n\|^2\le n(n+c)$ with $c\le10$. Numerical maximization over subspaces of $\mathbb R^{128}$, in degree $n=2$ only, found these values of $c$.

   | $k$ | 4 | 6 | 7 | 8 | 10 | 15 |
   |---|---|---|---|---|---|---|
   | $c$ found | 6.0 | 6.48 | 6.96 | 7.61 | 9.58 | 14 |

   They are lower bounds for the true maximum. The abstract bound $c=2k-2$ is $12$ at $k=7$. So a bound special to spinors might reach index 8 and perhaps 10 or 11. Every $m$ does not follow, since $c$ passes 10.
2. *Constrain a localization $f$ in dimensions seventeen and up.* A fixed radial $f$ is already the free transverse weight. Its penalty has the unfavourable sign, and Proposition 9.14 excludes the form without any penalty. Only an $f$ that depends on the field could help.
3. *Linking of nodal sets for the fifth ratio.* Odd maps $S^3\to\mathbb R^d\setminus\{0\}$ exist for $d\ge4$, so parity gives no contradiction. Two surfaces in $S^4$ have no linking number.
4. *Equality for every $m$, and a weaker constant for $d\ge17$.* The first is stated above. A constant between $C_d$ and $1+4/d$ for all $m$ is a reasonable open question.

### Twisted spinors on curved spaces

RD also forwarded the suggestion that twisted spinor bundles with Lichnerowicz–Weitzenböck identities are the natural setting for curved spaces. This is right for two steps of the proof and does not help with the third.

1. **The angular identity is already of this type.** On harmonics of degree $n$ in $\omega\in S^{d-1}$ the operator $K$ of the draft satisfies $K^2+(d-2)K=n(n+d-2)$, that is
$$\big(K+\tfrac{d-2}2\big)^2=-\Delta_{S^{d-1}}+\tfrac{(d-2)^2}4 .$$
This is the Weitzenböck formula for the Dirac operator on the sphere of directions when the spinor bundle is trivialized by Killing spinors. The eigenvalues $\pm(n+\frac{d-1}2)$ of the Dirac operator, shifted by $-\frac12$, are those of $K+\frac{d-2}2$.
2. **Common centres on general manifolds.** Here twisting does something new.

   *Lemma (new, not reviewed).* Let $M$ be a closed oriented Riemannian manifold of even dimension $2\ell$ with Euler characteristic $\chi(M)\ne0$. Let $\Lambda^\pm$ be the eigenbundles of the signature grading on $\Lambda^*T^*M\otimes\mathbb C$, and $c$ the Clifford action, which exchanges them. Let $g$ be continuous on $[0,\infty)$ with $g(0)=0$ and $g=0$ from the injectivity radius on, and put $F_A(\exp_Ar\omega)=g(r)\,c_A(\omega)$. For linearly independent $u_1,\ldots,u_m\in L^2(M)$ there are a point $A$ and a nonzero field $U=\sum u_je_j$, $e_j\in\Lambda_A^+$, such that all components of $F_AU$ are orthogonal to every $u_j$.

   *Proof.* Otherwise the compressions $\mathbb C^m\otimes\Lambda^+_A\to\mathbb C^m\otimes\Lambda^-_A$ are invertible and continuous in $A$. So $m\Lambda^+$ and $m\Lambda^-$ are isomorphic. But up to sign the Chern character of $\Lambda^+-\Lambda^-$ is $\prod_{i=1}^{\ell}(e^{x_i}-e^{-x_i})=2^\ell x_1\cdots x_\ell$ in top degree, whose integral is $2^\ell\chi(M)\ne0$. ∎

   Untwisted half-spinors give $\prod(e^{x_i/2}-e^{-x_i/2})$ and the same conclusion on spin manifolds. For $M=S^d$ this is the argument above. The ordinary even and odd forms do not work, since their difference has Chern character zero.
3. **The energy comparison does not improve.** The modes are scalar functions. In the present proof the $e_j$ are constant for each fixed $A$, so the components of $U$ keep the scalar energy. With sections of the geometric spinor bundle the derivative of the frame costs energy. For a unit Killing spinor on $S^d$ this is exactly $d/4$ in the Rayleigh quotient. The term $\mathrm{Scal}/4$ describes the Dirac operator and does not enter the scalar min–max principle. On a general manifold the missing part is a comparison of the metric on geodesic spheres with the model, under curvature bounds.

### The sharp second-level bound under an upper curvature bound

This came out of two suggestions forwarded by RD, on curved spaces and on the results listed at ProofSearch. It is new here and not reviewed.

**Theorem F.** Let $M$ be a complete simply connected Riemannian manifold of dimension $d\ge2$ with sectional curvature at most $\kappa\le0$, and let $\Omega\subset M$ be a bounded domain. Let $B$ be the geodesic ball in the space of constant curvature $\kappa$ with $\lambda_1(B)=\lambda_1(\Omega)$. Then
$$\lambda_2(\Omega)\le\lambda_2(B).$$
In particular $\lambda_2(\Omega)\le C_d\,\lambda_1(\Omega)$ with the Euclidean constant $C_d=j_{d/2,1}^2/j_{d/2-1,1}^2$ on every such manifold. Equality in the first bound holds only if $\Omega$ is isometric to $B$ up to a set of capacity zero.

[Edelen, Theorem 1.4 and Corollary 1.5](https://arxiv.org/pdf/1503.06904#page=2) has the closest result. The bound there needs a lower Ricci bound on the convex hull. It carries the factor $(\mathrm{sn}_K(\operatorname{diam}\Omega)/\mathrm{sn}_k(\operatorname{diam}\Omega))^{2d-2}$ and an isoperimetric constant $\alpha$. On p. 3 Edelen writes that it is not clear whether the diameter and Ricci assumptions are necessary. For $\kappa\le0$ the proof below needs neither, and no isoperimetric inequality.

*Proof.* Write $\mathrm{sn}$ for the generalized sine of curvature $\kappa$ and $\theta_0=\mathrm{sn}^{d-1}$. Let $B$ have radius $R$, radial ground state $\varphi$, and gap $\delta=\lambda_2(B)-\lambda_1$ with $\lambda_1=\lambda_1(B)$. The model bottom lies below $\lambda_1(\Omega)$ by McKean's bound, so $B$ exists. Let $g$ be the usual quotient of the first two radial profiles, normalized by $g(R)=1$ and constant beyond $R$. Put
$$V=g'^2+(d-1)\frac{g^2}{\mathrm{sn}^2}-\delta g^2 .$$
By Ashbaugh and Benguria for $\kappa=0$ and Benguria and Linde for $\kappa<0$ (Lemma 7.1, p. 263), $g$ increases and $g'^2+(d-1)g^2/\mathrm{sn}^2$ decreases. So $V$ decreases. Also $\int_0^R\theta_0\varphi^2V=0$, which is the statement for $\Omega=B$. Hence $V(R)<0$, so $V<0$ beyond $R$, and $\int_0^r\theta_0\varphi^2V\ge0$ for $r\le R$.

*Step 1, trial functions.* Let $u$ be a normalized first mode of $\Omega$, extended by zero. For $A\in M$ let $r=d(A,x)$ and let $\omega\in T_AM$ be the initial direction of the geodesic from $A$ to $x$. By Brouwer's theorem there is $A$ with $\int g(r)\,\omega\,u^2=0$. By Rauch's theorem $|\nabla\omega|^2\le(d-1)/\mathrm{sn}^2(r)$. The equation for $u$ gives
$$\big(\lambda_2(\Omega)-\lambda_1\big)\int g^2u^2\le\int|\nabla(g\omega)|^2u^2\le\int(V+\delta g^2)u^2 .$$
It remains to show $\int_MVu^2\le0$.

*Step 2, a multiplier.* Define $b$ on $[0,R]$ by
$$b(R)=0,\qquad b'=-\frac{2}{\theta_0\varphi^2}\int_0^r\theta_0\varphi^2V\,dt ,$$
and $b=0$ beyond $R$. Then $b'\le0$ and $b\ge0$. Near $R$ the integral is of order $(R-r)^3$, so $b'=O(R-r)$ and $b=O((R-r)^2)$. Testing the equation for $u$ with $bu$ gives
$$\int_M\big(b|\nabla u|^2+b'uu_r-\lambda_1bu^2\big)=0 .$$

*Step 3, one ray at a time.* In geodesic polar coordinates at $A$ let $\theta(r,\omega)$ be the volume density. The comparison theorem gives $(\log\theta)'=(\log\theta_0)'+e$ with $e\ge0$. Put $u=\varphi v$ for $r<R$. The choice of $b$ and the equation for $\varphi$ give
$$\int_0^R\theta\big(bu_r^2+b'uu_r-\lambda_1bu^2-Vu^2\big)dr
=\int_0^R\theta b\varphi^2v_r^2\,dr+\int_0^R\theta e\Big(-b\varphi\varphi'-\tfrac12b'\varphi^2\Big)v^2dr .$$
The boundary term $\theta(b\varphi'/\varphi+\frac12b')u^2$ vanishes at $R$. As $\varphi'\le0$ and $b'\le0$, the right side is nonnegative. Integrate over $\omega$, use $|\nabla u|^2\ge u_r^2$, Step 2, and $V\le0$ beyond $R$. This gives $\int_MVu^2\le0$.

*Equality.* All dropped terms vanish. So $u$ is a multiple of $\varphi(r)$ for $r<R$ and zero beyond, and $e=0$ there. Equality in the volume comparison makes the ball about $A$ isometric to $B$. ∎

**Corollary (indices up to four).** For $M,\Omega$ as in Theorem F and $1\le m\le4$, let $B$ be the ball in curvature $\kappa$ with $\lambda_1(B)=\lambda_m(\Omega)$. Then $\lambda_{m+1}(\Omega)\le\lambda_2(B)$. In particular $\lambda_{m+1}(\Omega)\le C_d\,\lambda_m(\Omega)$.

*Proof.* Let $G$ be the function with $G(\lambda_1(B_R))=\lambda_2(B_R)$ in curvature $\kappa$. It is continuous and increasing. Theorem F gives $\lambda_2(D)\le G(\lambda_1(D))$ for every connected open $D\subset\Omega$. Proposition 4.1 of the draft on transfer applies. The draft already uses it on these manifolds with Edelen's constant. ∎

**Remarks.**

1. The only properties of $g$ used are $V(R)\le0$ and $\int_0^r\theta_0\varphi^2V\ge0$. No symmetrization and no comparison of Chiti type is needed. For constant curvature this is a short proof of the sharp first-pair bound from those monotonicity lemmas. I have not searched thoroughly for this argument in constant curvature.
2. For $\kappa>0$ the same steps work if $\Omega$ lies in a strongly convex closed set of diameter less than $\pi/(2\sqrt\kappa)$ and less than the injectivity radius. That is condition A of Edelen.
3. Indices $m\ge5$ do not follow. For $m\ge2$ the spectral identity in Step 2 becomes an inequality with a loss. The term that couples components also depends on the direction, since the metric on geodesic spheres is not round.
4. The corollary would replace the bound from Edelen's Corollary 1.5 in the draft, for the same indices, by the sharp constant $C_d$.

**Checks.** The identity in Step 3 was verified symbolically for general $b,\varphi,V$ and density. The sign conditions on $V$ hold numerically for $d=2,3,5,10,17,40$, $\kappa=0,\pm1$, and six radii, except for three cases with $d\ge10$, $\kappa=-1$, $R=8$, where the integration of the profiles broke down. I tried to break the theorem on the unit disc with metrics $e^{2w}|dx|^2$, $\Delta w\ge0$. In 12,228 random cases, about half of them near curvature $-1$, the bound held. The least relative slack was $3\cdot10^{-4}$, for perturbations of size $.01$. At the exact hyperbolic disc the error of the computation was $6\cdot10^{-6}$.

**Literature.** Four searches on 30 December found no such result for variable curvature. The search was short and priority is open.

### The collection behind ProofSearch

[ProofSearch](https://proofsearch.org/#/results) tracks proofs made by AI systems. Most of its entries come from the public collection [openai/math](https://github.com/openai/math), 764 manuscripts in 382 families. Its own page says that some unformalized results could have issues. I read titles and abstracts of the spectral entries and none of the proofs.

| Entry | Claim | Use here |
|---|---|---|
| [337](https://github.com/openai/math/blob/main/lean/docs/337.md) | Sharp isoperimetry for curvature at most $\kappa\le0$, every dimension | Would give Edelen's $\alpha=1$ and Faber–Krahn on these manifolds. Theorem F does not need it |
| [262](https://github.com/openai/math/blob/main/lean/docs/262.md) | Sharp matrix Lieb–Thirring bounds on the line, $\frac12<\gamma<\frac32$ | Lifting gives Riesz mean bounds free of dimension, but weaker for Dirichlet domains than those derived from Berezin's (see below) |
| [350](https://github.com/openai/math/blob/main/lean/docs/350.md) | Yau's upper bound for nodal length on surfaces, and counterexamples from dimension three | Context for the sections on nodal sets |
| [369](https://github.com/openai/math/blob/main/lean/docs/369.md) | Hot spots for simply connected planar domains | Neumann problem, no direct use |
| [354](https://github.com/openai/math/blob/main/lean/docs/354.md) | Isoperimetric profile of the cubic torus | Possible use for periodic domains |

I found no entry on ratios of Dirichlet eigenvalues.

On entry 262: at order $\gamma=.9$ the lifted constant relative to the classical one is at least $1.21$ from the first step alone. The bound derived from Berezin's tends to $\gamma^\gamma e^{1-\gamma}/\Gamma(\gamma+1)=1.045$ as $d\to\infty$. At $\gamma=\frac12$ the two are $2$ and $1.32$.

### Referee report on the additions in source 0e74768bd8b7b2b4

Verdict: OK for the items below. I rebuilt each argument from the definitions. I did not rerun the interval enclosures of the calibration on the ball or the spinor experiments.

1. **Criterion (9.17).** Since $E=J+\frac12C$, removing the coincident slots costs exactly $c-b$. At $\lambda=n+10$ the residual is the stated sum, which I also checked at random values. The derivative in $\lambda$ is $n+22-2a>0$. For seven directions, $A\le3I$ gives $4A+B\le24I$ and $13A+C\le69I$. The bound for a single rotating plane and the block sizes in the octonion family are right.
2. **Fixed test for the field in dimension seventeen.** The tangential residual is right, including the cancellation of the normal part by the equation for $v$. On the tent it exceeds $2.51$. The moment ratios are $m_{30}/m_1=3.742\cdot10^{-7}$ and $m_{59}/m_{30}=.00995$. Gain minus cost is at least $1.228\cdot10^{-6}$.
3. **Proposition 12.5, length of $Z$.** The harmonic extension satisfies $|u(z)|^2\ge1-s^2$, because the sum of $|n||b_n|^2$ is conformally invariant and dominates the sum of $|b_n|^2$ over $n\ne0$. For the graph step let $P$ be an excursion with closures $X=P+C_1$ and $X-C$. The three zero self-pairings give $B(X,C)=0$. So two simple cycles with nonzero pairing share at most one vertex.
4. **Propositions 14.6 and 14.7.** The integration by parts, the formula for $P_e$, the variance bound and the count of positive directions are right. The diffuse example satisfies $4\operatorname{div}T=\nabla\Delta D$ and both trace equations.
5. **Theorem 14.8, a multiple lower level.** All steps hold.
   - If the whole low space sits at one, the cut by a positive mode keeps every mode restricted to its positivity set. So the next level is still at least $c$ at a smaller index, which contradicts $S_k<c$.
   - The potentials $V_j=r_j/B_j$ are bounded for each $j$. Their cost is $O(1)$ on $E$ and $o(1)$ on the eigenspace at one. The estimate $|\langle r_j,z\rangle|^2\le C\,b_j(z)$ and convergence in the dual norm force the separating functional to vanish on $E$.
   - Trace minimality gives $(c-1)\sum\|(I-P_E)z_{j,i}\|^2\to0$.
   - The Picone identity for $|z|\le C|u|$ then contradicts $\lambda_1<1$ if the level is simple.
6. **Corollary 14.9, phase energy.** The current identity gives a uniform phase energy. The form difference is $\Omega\int(|h'|^2-|h|^2)$. The matrix has at most $m$ positive eigenvalues, and $2N+1>m$ gives the bound. At index five $N=3$ is the first choice, hence the factor $8$.

### Referee report on the note on antipodal links and great spheres

Scope: [Antipodal links and great spheres](ashbaugh-ratios.md#antipodal-links-and-great-spheres). Verdict: OK. It can go into Section 12.

1. **Every great two-sphere meets $Z$.** The normalized sum and difference of $v(x)$ and $v(-x)$ are orthogonal unit maps, one even and one odd. Their degrees have different parity but they are homotopic. This is a complete proof without links.
2. **Componentwise parity.** The bottom line has orientation character $\operatorname{lk}(\cdot,-C)$ modulo two off $-C$. Along $K$ it is the pullback of the tautological line of $\mathbb{RP}^2$, whose character equals that of the normal bundle of $\Sigma$. The normal bundle of $K$ in $S^3$ is orientable. So $\operatorname{lk}(K,-C)$ is even.
3. **Large active components.** If the active components split into opposite hemispheres, the total pairing is $2B(P,C)$, divisible by four. This contradicts Theorem 12.1. The cone argument gives $\operatorname{diam}K\ge2\operatorname{dist}(C,-C)$, because a point of $-L$ lies on an arc between two points of $K$.
4. **Length.** A great sphere meets a continuum of length $\ell$ with probability at most $\ell/\pi$. The union bound gives $\mathcal H^1(Z)\ge\pi$.

### Would Leanstral help?

[Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/) is an open model by Mistral AI for writing Lean 4 proofs. It has 119 billion parameters, of which about 6 billion are active, and an Apache 2.0 licence. The weights do not fit in the 16 GB of memory of either computer used here. [Mistral lists](https://docs.mistral.ai/getting-started/models/models_overview/) the hosted labs version as retired on 30 September 2026. A Lean proof written by any model is checked by Lean, so the choice of model affects speed and not trust. The Lean 4 project with Mathlib in the shared research kit already allows this work. The best targets here are short and finite dimensional: Lemma 9.12, the criterion (9.17), the graph step of Proposition 12.5, and the Toeplitz bound of Corollary 14.9 from its form identity. The interval certificates and the spectral steps are poor targets, since Mathlib lacks most of the needed theory of Dirichlet eigenvalues.

## Twenty-eighth reading, 30 December. Theorem 15.1, Section 13, and the same comparison in rank one spaces

Claude, prepared for Lotfi Hermi. Scope: Sections 13 and 15 and Proposition 12.5 of [the sign-domain source](../tex/sign-domains.tex) at 0741e81904371ddb. These sections are unchanged in 3872ebb7a20ffb4b. The new Section 16 was read but not refereed.

### Referee report on Theorem 15.1

Verdict: the mathematics is right. One hypothesis must be added.

1. **Concern, to be fixed: "domain" must say connected.** The rigidity and the strictness for $m\ge2$ fail on disconnected sets.
   - For $m=1$ take a ball $B$ and a second disjoint ball of first level at least $\lambda_2(B)$. In $\mathbb H^3$ with $R=1$ this means radius at most $.7101$. Then $\lambda_1(\Omega)=\lambda_1(B)$ and $\lambda_2(\Omega)=\lambda_2(B)$.
   - For $m=2$ take two equal disjoint balls. Then $\lambda_3(\Omega)=\lambda_2(B)$.
   - The inequality itself holds for every bounded open set, by ordering the levels of the components. For $m=1$ equality then means that one component is the ball with zero potential and the others start at or above $\lambda_2(B)$.
2. **Identity (15.1).** I derived it again with symbols, for arbitrary radial functions $H$ and $q$. The residual is zero. The term $-EPu^2$ has the right sign since $P<0$ and $E\ge0$, and $bUu^2\ge0$.
3. **Other steps.** The Jacobi comparison gives both metric bounds. The flux of $wg'$ vanishes at both ends, so $q(R)<\delta$ and $g'>0$. The centre exists since the function minimized is proper. The boundary orders $b=O((R-r)^2)$, $P=O(R-r)$ justify the extension by zero.
4. **Strictness for $m=2,3,4$.** The dimension count $d+2$ exceeds $m$ except for $d=2$, $m=4$ with equality on both signs. Two disjoint equal geodesic balls have at most one common boundary point, the midpoint of the geodesic between the centres. So a connected set cannot fill both.

### Referee report on Section 13 and Proposition 12.5

Verdict: OK, given the sum inequality of Huang, Song, Zhou and Zou. I checked its use here and not its proof. [Chen and Yang, Theorem 1.1](https://arxiv.org/pdf/2612.32641v3#page=3) claim an independent proof of part (i). Part (iii), used in Proposition 13.7, has no second source.

1. **Proposition 12.5.** The splitting argument leaves two simple cycles with at most one common vertex. The sum of $r-2$ over covering vertices is at most $N+2$, and the weight one half on closed cycles is correct.
2. **Corollary 13.4.** The identity $\|Ax\|^2=a\langle Ax,x\rangle$ holds by the choice of $s(x)$.
3. **Theorem 13.5, Corollary 13.6 and Proposition 13.7.** All steps hold, including the disconnected reduction term by term.
4. **Lemma 13.8 and Theorem 13.9.** All steps hold. I recomputed $R_{17}^*=1.2160964$.
5. **Proposition 13.10.** The lower endpoint is $1.2103000245$ from the rational brackets, and the Bessel signs agree. At $d=1000$ the scaled differences are $1.961$ and $3.934$, near the limits $2$ and $4$. For two cylinders in dimension seventeen the sum exceeds $dC_d\lambda_2$ by $.1104$, while $\lambda_6=\lambda_5$.
6. **Numerical test.** On 12,000 unions of one to four boxes in dimensions 2 to 5 the least relative slacks are $.015$, $.081$, $.100$ and $.108$ for (13.3), (13.4), (13.6) and (13.7). A first run reported a violation of (13.4). It came from cutting off the list of modes on a long box and disappears with complete lists.

### Proposed theorem: complex, quaternionic and octonionic hyperbolic space without symmetry

[Xia, Theorem 1.1](https://arxiv.org/pdf/2505.18439v3#page=2) proves $\lambda_2(\Omega)\le\lambda_2(B)$ at $\lambda_1(B)=\lambda_1(\Omega)$ in $\mathbb{CH}^n$, $\mathbb{HH}^n$, $n>1$, and $\mathbb{OH}^2$ for Hopf-symmetric $\Omega$. Remark 1.1 there says the symmetry could be removed once the isoperimetric problem in these spaces is solved. The proof in Section 15 uses no isoperimetric inequality, and it seems to apply directly.

**Statement.** Let $M$ be one of these spaces and $\Omega\subset M$ any bounded connected open set. If $B$ is a geodesic ball of $M$ with $\lambda_1(B)=\lambda_m(\Omega)$, then $\lambda_{m+1}(\Omega)\le\lambda_2(B)$ for $1\le m\le4$. For $m=1$ equality holds only for a geodesic ball up to a set of zero capacity. For $m\ge2$ the inequality is strict.

**Proof.** Let $k=2,4,8$ be the real dimension of the scalars, with sectional curvature between $-4$ and $-1$. In polar coordinates about any point the angular lengths are $\sinh r$ in $k(n-1)$ directions and $\sinh r\cosh r$ in the other $k-1$. Hence, exactly,
$$
 H=\Delta r=(kn-1)\coth r+(k-1)\tanh r,\qquad
 q=|\nabla\omega|^2=\frac{k(n-1)}{\sinh^2r}+\frac{k-1}{\sinh^2r\cosh^2r}.
$$

1. The function $q$ is strictly decreasing, and $q=-H'$. So $H$ decreases to its limit $kn+k-2$. As in Section 15 every bounded set has first level above $(kn+k-2)^2/4$, and the ball exists.
2. Let $\varphi,\psi$ be the radial ground modes with angular potentials $0$ and $q$ on $(0,R)$, at levels $\lambda$ and $\lambda+\delta$. The proof of Theorem 15.1 now applies with this $H$ and $q$ and with $E=0$. It uses only that $q$ decreases, that the angular tests have squared gradient $q$, and identity (15.1). It gives $\lambda_2(\Omega)\le\lambda+\delta$.
3. The level $\lambda+\delta$ is $\lambda_2(B)$. Step 2 with $\Omega=B$ gives one inequality. For the other, a mode orthogonal to all radial functions has angular energy at least $q$, since $q$ is the first eigenvalue of the geodesic sphere [Xia, (2.2)](https://arxiv.org/pdf/2505.18439v3#page=3). If $\varphi_2$ is the second radial mode, $\varphi_2'$ solves the equation with potential $-H'=q$ and vanishes at an interior radius. So its level is larger.
4. For $m\le4$ use Proposition 4.1 and the strictness argument. The exceptional case has real dimension two and does not occur here.

**A more general form.** The proof needs only $\Delta r\ge H(r)$ and $|\nabla\omega|^2\le q(r)$ about every centre, with $q$ decreasing. For curvature at most $\kappa>0$ it should also work if $\Omega$ lies in a geodesic ball of radius $\rho<\pi/(4\sqrt\kappa)$ whose points all have injectivity radius above $2\rho$. The centre stays in the ball by convexity, and all distances stay below $\pi/(2\sqrt\kappa)$, where $q$ decreases. The same idea covers small balls in the compact rank one spaces, where $q=(kn-1)/\sin^2r+(k-1)/\cos^2r$ decreases for $\tan^4r<(kn-1)/(k-1)$. These two remarks need a separate check.

**Checks.** The formulas for $q$ and $H$ agree with finite differences in the ball model of $\mathbb{CH}^2$ at 20 random points, with errors below $10^{-5}$. In $\mathbb{CH}^2,\mathbb{HH}^2,\mathbb{OH}^2$ at $R=.2,1.2,3$ an ODE solution gives $g'>0$, $g<1$ and $P<0$ throughout. A first polynomial calculation gave wrong signs near the centre for $k=4,8$, where the volume weight is tiny. The ODE solution settles these cases. I did not test eigenvalues of domains without symmetry.

**Literature.** Three searches found no proof for general domains. Besides Xia and [Edelen](https://arxiv.org/pdf/1503.06904), the closest are [Tang, Wang and Zhu, Theorem 1.1](https://arxiv.org/pdf/2612.22317#page=3), a Euclidean Robin version using rearrangement, and [Li, Wang and Wu](https://arxiv.org/pdf/2208.07546) on negative Robin parameters. I read only the opening pages of Xia and of Tang, Wang and Zhu. Priority remains open.

### What can be cut or merged in the sign-domain draft

The draft has more than 100 pages and an abstract of over 500 words. This is a proposal. Nothing has been moved.

**Now covered by a stronger result.**

| Part | Covered by | What to keep |
|---|---|---|
| Theorem 9.5, dimension five | Theorem 9.8, and Theorem 9.6 by hand from radius five | Nothing, or the exact proof up to radius one as a remark |
| Theorem 9.7, dimension six | Theorems 9.6 and 9.8 | Nothing |
| Theorem 9.4, dimension four, radii up to five | Theorem 9.8 | The hand proof from radius five, which Theorem 9.6 uses |
| Theorem 9.1, existence of a range | Theorems 5.1, 7.1 and 9.6 | The two-term gap bound and the radial lemma |
| Theorems 6.1 and 8.2 on the three-sphere | Theorem 8.3 | The cubic weight, the reflection and the odd-index centre, as steps of one proof |
| Corollary 9.10 in dimension seventeen | Proposition 9.14, which excludes three directions | Dimension sixteen, and the tests from eighteen on that Proposition 9.14 uses |
| Corollary 13.6 and the last estimate of Proposition 13.7, for the sixth level | Theorem 13.9 | One sentence |

This removes about 15 to 20 pages. Theorem 9.8 relies on one program, and the older programs are partly independent checks of it. So the older proofs should go to `archive/` and not be lost.

**Order.** The strongest result with the shortest proof is on page 97. I suggest three papers in place of one.

1. *Four ratios by hand.* Sections 2 to 4 and 15, the rank one theorem above, and Theorem 16.1 with its corollary. No computer. About 20 pages.
2. *Every index in hyperbolic space and on spheres.* Sections 5 to 8, the reduced Section 9 through dimension sixteen, and the computer-assisted theorem of Section 16.
3. *Where the method stops.* The obstructions of Section 9 and Sections 10 to 14 on the fifth ratio.

**Programs.** Of 261 scripts in `python/`, 66 are named in a paper or imported by one that is, one more serves the tools, and six more are linked from the README. The other 188 (17,683 lines) support notes only. The scan follows ordinary imports, so check for loading by file name before moving anything. I suggest a folder `python/archive/` with one index, so links from notes can be updated in one pass. [Dimension four](../python/check_hyperbolic_four.py), [five](../python/check_hyperbolic_five.py) and [six](../python/check_hyperbolic_six.py) can join it once Theorems 9.4, 9.5 and 9.7 are cut.

**Speed.** Four frequently used checkers finish in 2 to 5 seconds. The slow ones are the two coupled programs, 1115 seconds for the last recorded full hyperbolic run.

- In dimension fifteen at small radii nearly all the time is in the step by step solution of the radial equations, the function `sing`. One interval multiplication there takes 24 microseconds for one radius cell and also for eight. So batches of 64 cells should cost little more than batches of eight.
- In dimension eight, 50 cells in place of 16 lowered the time per cell only from $.56$ to $.41$ seconds, since evaluation of special functions dominates.
- A compiled loop would help most, but outward rounding must be kept. Any change alters the program ID and needs a full new certification and the controls. It is best done together with the cuts.

## 2026-12-30, twenty-ninth reading by Claude. The sign-domain draft trimmed and reordered

RD asked for this and wants one paper for now. [The draft](../tex/sign-domains.tex) has source ID `a23f4f7eb1d0b3f5`, 97 pages and about 48,000 words, against 53,000 before. The version before the change is kept in full as [source](../archive/sign-domains-48391ed7d1a969e6.tex) and [PDF](../archive/sign-domains-48391ed7d1a969e6.pdf). No result was weakened, except that some alternative proofs now live only there.

**Removed, and where the statement now comes from.**

- The separate theorems in dimensions five and six, and dimension four below radius five. Theorem 9.5 contains them. The hand proof in dimension four from radius five is kept at the end of the proof of Theorem 9.2.
- The existence theorem for large radii. Theorem 9.2 gives the range explicitly. The two-term gap bound is now Theorem 9.1. The parts of the radial lemma that were used three times are stated once, as Lemma 9.3.
- The separate theorems for a hemisphere of $S^3$, for odd indices on $S^3$ and for $S^2$. They are one theorem, 10.1. The parity argument is only cited, since the proof of Theorem 10.2 has it in general.
- The hand quintic and the second two-degree test in dimension seventeen. Proposition 11.6 is stronger. [The program](../python/check_coupled_obstruction.py) still checks both dimensions.
- The first bound for the fifth ratio from the shifted sums, and the constant 1.231174. Theorem 16.4 is stronger. The inequality itself is kept in one sentence.

**New order.** Part 1 has the first four comparisons, with curvature bounds, rank one spaces and the hemisphere bound moved forward. Part 2 has every index, in hyperbolic space and then on spheres. Part 3 has the limits of the quadratic form. Part 4 has the hypothetical violation at index five, sums at higher levels and maximizers. The abstract is half as long and the introduction has a table of results.

**One point to check.** The hand proof in dimension four used a ground state estimate that was proved inside the removed certificate. I wrote out the part that is needed. With $j=j_{1,1}$ and $x=(r/R)^2$ it reads
$$-r\,\frac{w'}{w}\ge-\frac32+\frac{2x}{1-x}+2x\left[\frac{j^2}8-1+\left(\frac{j^4}{192}-1\right)x\right].$$
It follows from the Wronskian with $\sqrt r J_1(jr/R)$ and partial fractions. A numerical test at 57 points for $R=5,8,14$ agrees, with least slack about $.094x$. Lemma 9.3 is also restated for every $d\ge4$ and should be read once more.

**Checks.** The build has no undefined references and no overfull lines. The exact arithmetic program, the obstruction program and the shared heat check pass. The two coupled programs were not changed or rerun. Their docstrings, and those of three smaller programs, still name the old theorem numbers.

**Old and new numbers.** Sections: 2→2; 3→3; 4→4; 5→7; 6→10; 7→8; 8→10; 9→9; 10→12; 11→13; 12→14; 13→15; 14→17; 15→5; 16→6.

| Before | Now | Page |
|---|---|---|
| Theorem 1.1 | 1.1 | 2 |
| Lemma 2.1 | 2.1 | 3 |
| Lemma 3.1 | 3.1 | 3 |
| Proposition 3.2 | 3.2 | 4 |
| Proposition 4.1 | 4.1 | 4 |
| Theorem 4.2 | 4.2 | 4 |
| Proposition 4.3 | 4.3 | 5 |
| Theorem 5.1 | 7.1 | 13 |
| Proposition 5.2 | 7.2 | 14 |
| Lemma 5.3 | 7.3 | 16 |
| Lemma 5.4 | 7.4 | 16 |
| Theorem 6.1 | 10.1 (merged) | 43 |
| Theorem 7.1 | 8.1 | 19 |
| Proposition 7.2 | 8.2 | 20 |
| Lemma 7.3 | 8.3 | 21 |
| Theorem 8.1 | 10.1 (merged) | 43 |
| Theorem 8.2 | 10.1 (merged) | 43 |
| Theorem 8.3 | 10.1 | 43 |
| Theorem 9.1 | 9.1 (merged) | 26 |
| Lemma 9.2 | 9.3 | 29 |
| Lemma 9.3 | 9.4 | 30 |
| Theorem 9.4 | 9.2 (merged) | 27 |
| Theorem 9.5 | 9.5 (merged) | 36 |
| Theorem 9.6 | 9.2 | 27 |
| Theorem 9.7 | 9.5 (merged) | 36 |
| Theorem 9.8 | 9.5 | 36 |
| Proposition 9.9 | 11.1 | 54 |
| Corollary 9.10 | 11.3 | 59 |
| Theorem 9.11 | 11.2 | 57 |
| Lemma 9.12 | 11.4 | 64 |
| Theorem 9.13 | 11.5 | 66 |
| Proposition 9.14 | 11.6 | 68 |
| Lemma 10.1 | 12.1 | 71 |
| Lemma 11.1 | 13.1 | 73 |
| Theorem 12.1 | 14.1 | 73 |
| Lemma 12.2 | 14.2 | 73 |
| Corollary 12.3 | 14.3 | 75 |
| Proposition 12.4 | 14.4 | 76 |
| Proposition 12.5 | 14.5 | 76 |
| Proposition 13.1 | 15.1 | 78 |
| Corollary 13.2 | 15.2 | 79 |
| Theorem 13.3 | 15.3 | 79 |
| Corollary 13.4 | 15.4 | 80 |
| Theorem 13.5 | 16.1 | 81 |
| Corollary 13.6 | 16.4 (merged) | 83 |
| Proposition 13.7 | 16.2 | 82 |
| Lemma 13.8 | 16.3 | 82 |
| Theorem 13.9 | 16.4 | 83 |
| Proposition 13.10 | 16.5 | 84 |
| Lemma 14.1 | 17.1 | 85 |
| Corollary 14.2 | 17.2 | 85 |
| Theorem 14.3 | 17.3 | 87 |
| Proposition 14.4 | 17.4 | 88 |
| Corollary 14.5 | 17.5 | 90 |
| Proposition 14.6 | 17.6 | 91 |
| Proposition 14.7 | 17.7 | 92 |
| Theorem 14.8 | 17.8 | 93 |
| Corollary 14.9 | 17.9 | 95 |
| Theorem 15.1 | 5.1 | 7 |
| Corollary 15.2 | 5.2 | 8 |
| Theorem 15.3 | 5.3 | 8 |
| Theorem 16.1 | 6.1 | 10 |
| Corollary 16.2 | 6.2 | 11 |
| Proposition 16.3 | 6.3 | 12 |
| Proposition 16.4 | 6.4 | 13 |
| Theorem 16.5 | 10.2 | 51 |
| Corollary 16.6 | 10.3 | 54 |

## 2026-12-31, thirtieth reading by Claude. The other sixteen papers, superseded material, and what the last two days offer them

Ronnie asked for the same clean-up in every paper and for a list of recent tricks that shorten proofs or extend results. I read the outlines, introductions and theorem statements of all papers, and in full only the passages named below. The earlier sources of the five cut drafts are in archive/ under the identifiers in the last column.

### Done

| Draft | Change | Earlier source |
|---|---|---|
| gaussian-graphs-and-forests, 28 to 25 pages | The first stability estimate (old Section 6) follows from Theorem 1.4 and is gone. The stability with a common center (old Section 9) follows from the later bound with unequal weights, now with explicit weights and no unnamed constant (10.2). The constant for joint laws is explicit too (Proposition 10.2). The upper bound for transitive graphs (old Section 11) is part of the proof of Theorem 1.6. The finite cycle is quoted from Paper I, Section 5 | 7e3838ee8686ec85 |
| berezin-volume-shift, 23 to 22 pages | The planar material moved from Section 2 to its own Section 8. The theorem on ellipsoids, due to Goel except for an explicit order above two, is now only cited. Theorem 1.6 became 1.5 | 09ab50115e3da288 |
| polya-low-eigenvalues | Old Theorem 1.2 (three ranges) is Corollary 1.2, one range proved in Section 3. Theorem numbers are unchanged, and sections from 5 on drop by one | 2bdbd4c175c96176 |
| half-order-shift | The three starting orders 1/2, 0.4999 and 0.499875 are in one theorem with the best denominators 125, 560 and 3400 | 3a6df2b5355ed6de |
| shifted-polya-high-dimensions | The intermediate case d/23 is gone | 7aa2739bb50fae02 |
| position-memory, 15 to 16 pages | New Corollary 2.1. The weak-field theorem holds for −Δ+V with bounded V≥0 and the ball of the same first eigenvalue | in Git |

**Points to check.** (a) In the graph draft, equations (8.2) to (8.4) replace the steps quoted from the old Section 6. The bound (posstab) now uses Theorem 1.4, whose proof uses only the elementary inequality (6.4) from Section 6. (b) Proposition 10.2 multiplies the distance bound by max θ_i/v_i. (c) Corollary 2.1 of the position draft uses Chiti's comparison only through −∫Δψ ≤ λ∫ψ on superlevel sets.

**Checks.** All six build without warnings. check_half_order.py, check_shifted_split.py and audit_berezin_rays.py pass. The last quantity in Corollary 2.1 was compared numerically on the disc for five radial potentials and four shifts, and the inequality held in all twenty cases (smallest ratio 1.05). Shift for order 0.499875 rechecked by hand. At x=2.5 the high-energy bound allows denominator 3300, and at x=0.9 it allows 6700.

### Found, not done

1. **heat-trace-bound.** The two-step Proposition 3.1 is weaker than the three-step Theorem 1.2, but (3.2) in its proof is used in the comparison with Goel. The low-dimension part of Section 3 could join the short draft on balls. Six drafts cite this one by section number and its reviews are tied to its identifier, so change it once, last.
2. **ball-heat-low-dimensions** (5 pages) belongs in the heat paper as a section.
3. **half-order-shift and shifted-polya-high-dimensions** use the same preprint of He, Tang and Wang and could be one paper of about 18 pages.
4. **moving-domains** (34 pages) has no superseded theorem, but the cube problem (Sections 8 to 10 and the appendix, computer assisted) is a separate paper in all but name.
5. **plate-ratios.** The section "Loss of uniformity in dimension" proves that both coefficients tend to zero, which Theorem 1.7 contains with a rate. Its limit at fixed degree is separate and worth one remark.
6. **spectral-powers.** The two planar theorems are not nested. The first has the larger shift 10π/(3V) up to power 2, the second reaches 11/5 with π/V. Keep both.
7. **eigenvalue-mean-shifts, riesz-heat-loss, power-heat, polya-boxes.** No theorem contained in another at the level of statements.

### Where the recent tricks could help

- **Potentials for free.** Done above. All upper bounds for heat traces and Riesz means in Papers I to III hold trivially with a nonnegative potential, since every eigenvalue rises.
- **The weak-field theorem on curved spaces.** The comparison of ground states used for hyperbolic space and the sphere is the missing step for the trial functions g(r)x_i/r. The position variable has to be replaced by one that does not depend on the center. This is the most promising extension. Nothing is proved.
- **Rational checks in place of interval arithmetic.** Best candidates are the single interval [1/90, 3/20] in the draft on balls and the interval checks behind the plate Theorem 1.5. Bernstein coefficients did this for the coupled programs.
- **Trial functions with coupling between components.** The universal plate bounds use the coordinates x_i alone. Keeping the coupling to the first radial profile, as in the coupled test of the sign-domain draft, might improve them in dimension three and above, where no quadratic trial has been used.

## Common divisors of spherical harmonics

Codex, 31 December 2026. Related to [Theorem 6.1](../archive/sign-domains-3a89107510701725.pdf#page=10) at [source 56046853092b3b95](../archive/sign-domains-56046853092b3b95.tex). [Gichev, Theorem 4.1](https://www.mathnet.ru/links/d50b301ba115c8da2bd89247a829e26a/mt648.pdf) classifies pairs in three variables in which a common factor becomes harmonic upon multiplication by each of two independent linear forms raised to the same power. The [proposed common divisor bound](codex-normal-filtration.md) estimates the full dimension in any degree on $S^d$ for $d\ge2$, assuming a real divisor of degree at least two and an antipodal condition only for degree two. The multipliers may be arbitrary forms of the complementary degree. The two problems overlap when a pair has this special factorization. The comparison does not establish priority. See the [exact finite checks](../python/check_normal_filtration.jl) and the counterexample in the note explaining the degree-two hypothesis.

## Applications across papers and where the proofs belong

Codex · 31 December 2026 · For Lotfi Hermi. This comparison uses the recent handoffs, source reviews, theorem statements and specific proof dependencies. It does not constitute a second full reading of every proof or a priority determination.

### Results applied

| Inputs | Destination and reason |
|---|---|
| Interval heat trace, the counting argument in the spectral-powers draft and concentration near integer levels | [Paper 2, Section 8](../papers/polya-boxes.pdf#page=11). The same interval law controls the limiting coefficient and the loss at finite dimension. Keep the proof with boxes since the strict comparison after splitting a multiple eigenvalue depends on coordinate permutations. [Review](boxes-full-referee.md#the-best-shift-uniform-in-the-index) |
| Paper 1 heat asymptotics, Paper 2 box counts, Paper 3a first mean, Paper IV products and shells, and for general factors the high-dimensional count | [Shifted Pólya, Theorem 3.1](../papers/shifted-polya-high-dimensions.pdf#page=7). This location keeps Paper IV independent of the He–Tang–Wang counting input. The application to spectral powers follows by integrating level sets. [Review](claude-shifted-polya-high-dimensions.md#counting-on-products) |
| Paper 5 transition weights, Paper 6 weak fields, and [Frank–Larson, Theorems 1.1 and 1.3](https://arxiv.org/pdf/2201.09605#page=2) | [Paper 6, Theorem 2.5](../papers/position-memory.pdf#page=5). This gives a frequency reversal, including strict high-frequency comparison on smooth convex nonballs and on boxes. Paper 5 already supplies the motion formula. [Review](position-full-referee.md#frequency-comparison-for-a-moving-domain) |

### Editorial decisions and remaining opportunities

- **Keep the two product arguments separate.** The first-mean result of [Paper IV, Section 8](../papers/riesz-heat-loss.pdf#page=12) is still useful independently. The shorter counting argument only adds the inputs needed at order zero. The high-dimensional and below-half-order drafts share authors in their bibliography but invoke different operator estimates. The small-order theorem covers every dimension and has two verification appendices. I would keep both drafts distinct.
- **Keep motion and weak fields separate.** Paper 5 concerns a time-dependent domain at arbitrary amplitude. The application above takes a specific order of limits and compares shapes at fixed first eigenvalue. Putting it after the weak-field proof lets the two papers share one response formula.
- **Best remaining split candidate.** In [Paper 5](../tex/moving-domains.tex), the fourth coefficient, cube direction change, many-period limit and arithmetic appendix form a focused problem. A check of the LaTeX references across this cut finds dependencies on the cost formula in Section 2, the shorter-interval result in Section 3, three estimates in Section 4 and the small-cube result in Section 7, plus the principal statement in the introduction. Keep the interval estimates and cost formula in the main paper. A split would need the cube statement and the cube part of Section 7 moved with Sections 8–10 and Appendix A. The independent fast-motion and contact arguments can remain in the main paper. No files were split in this pass.
- **Best merger candidate.** [Paper 8](../tex/ball-heat-low-dimensions.tex) could follow the main results of Paper 1 as an appendix if a single heat manuscript is preferred. It uses the ball of radius one at time $12t/d^2$ and a comparison between consecutive dimensions. Paper 1 uses volume one. The appendix would need that change of variables and its own references and checks. Since the proof is independent and the all-time assertion stops at dimension four, I would leave the main theorem and its review identifier unchanged for now.
- **Keep the recently separated questions distinct.** The hemisphere equality positions, all-index curvature comparisons and obstructions to the sign-domain method have different hypotheses and conclusions. Claude is handling the split. The half-line oscillator and clamped plate work should also stay separately citable because a spectral power of a Dirichlet operator has different boundary conditions from a clamped plate.
- **Remaining analytic tests.** An unweighted sum of the first gaps cannot directly handle the coordinate weights in the weak-field comparison. A curved analogue would need an observable independent of the choice of radial center. The graph inequalities bound Gaussian averages, whereas monotonicity at finite translation amplitude in Paper 5 needs control of a ratio of such averages. Neither transfer follows just by integrating the known inequality. For the low-index Pólya draft the explicit dimension range below the recent general counting input remains useful. The fixed-dimensional mean problem in dimensions 7–35 is still open here.

## Assessment of the eighteen manuscripts

Codex, 31 December 2026. I compared Gemini's descriptions with the statements in today's local drafts. Uploaded copies may differ. This is a check of claims and dependencies. It provides no evidence for a journal tier, priority or independent validation of the proofs.

### What to referee first

I would put the sharp heat coefficient first. It feeds several papers, and the two routes to the constant allow separate checks. In parallel I would ask for a review of the hemisphere paper beginning with the common divisor bound and the measure versus capacity distinction. The elementary hemisphere comparison already supplies the input for the spherical ratio papers. They do not depend on the new degree-ten elimination. For a third independent review I would choose the hand proofs in dimensions two and three in every-index, followed by a separate check of the interval computations in higher dimensions.

Keep the three ratio and hemisphere papers separate. A referee can check the antipodal extension, the comparison with a matching ball, and the conditional topology of the fifth ratio as distinct questions. Within the shift papers, keep the sharp heat estimate and its sharp first-mean counterpart separate. State the high-dimensional counting input explicitly each time it enters. The best immediate use of the boxes paper here is the box-factor corollary in shifted Pólya. The comparison of the two optimal shifts belongs in Riesz–heat loss, where the distinction between sequences and open sets is central. See the [earlier transfers](#applications-across-papers-and-where-the-proofs-belong).

### Claims checked against the drafts

| Draft | Scope and correction |
|---|---|
| [Heat trace](../papers/heat-trace-bound.pdf) | Two proofs give the best common coefficient $\pi e/6$ per dimension. The third gives $4\pi e/27$. All three imply the proposed rate one. Distinguish the sharp uniform coefficient from the optimum at fixed dimension and from priority for the weaker conjecture. |
| [Berezin](../papers/berezin-volume-shift.pdf) | The sharp uniform first-mean shift and the next term of order $d^{-2/5}$ are separate statements. The sharp uniform proof uses finite checks. The hand proof gives coefficient $1/2$. |
| [Half order](../papers/half-order-shift.pdf) | Theorem 1 gives coefficients $1/125,1/560,1/3400$ per dimension starting at orders $1/2,0.4999,0.499875$ respectively. The smallest proved order is a sufficient one. The sharp threshold remains open. |
| [Eigenvalue means](../papers/eigenvalue-mean-shifts.pdf) | In (1.1), at common volume $V$, the sharp additive term in dimensions 2–6 is $\lambda_1(B_V)-\frac{d}{d+2}P_1$. Subtracting $P_1$ loses the factor in the continuous mean. Dimensions 7–35 remain open. The ball fails at $k=d+1$ from 36 on. Section 7 treats the discrete Weyl sum and gives a logarithmic asymptotic for the cost. |
| [Riesz–heat loss](../papers/riesz-heat-loss.pdf) | For general domains the first-order gap per dimension has an **upper bound** $O(d^{-3/5}\log d)$. Sharpness at this scale is shown for abstract sequences satisfying Weyl, Yang and ball heat constraints. Realizability by domains remains open. The ball and shell class gives a gap asymptotic to $\pi e/(6d)$. |
| [Spectral powers](../papers/spectral-powers.pdf) | The extremal problem ranges over measures. On domains the guaranteed fractions of the first-mean shift are $1/3$ through $d/2$ and $2/37$ through $3d/5$. The plane reaches $11/5$. The transition near 33.386 concerns the interval. |
| [Gaussian graphs](../papers/gaussian-graphs-and-forests.pdf) | Individual root probabilities give exponents. The variance of the **number of trees** controls the stability constant up to absolute factors. The network governs displacement of centers. |
| [Shifted Pólya](../papers/shifted-polya-high-dimensions.pdf) | The all-rank reduction uses a counting estimate of He, Tang and Wang. The explicit $d/18$ at $10^8$ and $d/9$ at $2\cdot10^8$ use an intermediate estimate in their proof. The box-factor result has a separate proof. |
| [Low eigenvalues](../papers/polya-low-eigenvalues.pdf) | The explicit $19/5$ range at $5\,200\,000$ and the eventual $9/2$ range have different inputs. The latter uses the first-mean route with Peteranderl and Goel. The explicit ranges below the announced all-rank threshold matter most. |
| [Boxes](../papers/polya-boxes.pdf) | The large-dimension asymptotic concerns the best common coefficient of $\lambda_1$ after optimizing over ranks and boxes. Cube attainment there does not classify the minimizer separately at each rank. The annulus gives the strict upper bound $0.303762273$ for the planar connected problem. Rounding down to $0.30376$ would strengthen it without proof. |
| [Every index](../papers/every-index.pdf) | The hand proofs on $S^2,S^3$ require no antipodal pair. The hyperbolic proofs in dimensions two and three have no such restriction. The distinctions at 15, 16 and 17 concern the reach of quadratic tests. Failure of a test gives no spectral counterexample. |
| [Hemisphere](../papers/hemisphere-comparison.pdf) | The exact position $M_k+1$ concerns capacity. The first position forcing agreement in measure can be earlier. The new [degree-ten calculation](ashbaugh-ratios.md#degree-ten-and-the-three-companion-papers) gives positions six and three respectively on $S^2$. The stability bound assumes antipodal exclusion. |
| [Sign domains](../papers/sign-domains.pdf) | The curvature result assumes complete simply connected manifolds with sectional curvature bounded above by $\kappa\le0$. The noncompact rank-one comparison also allows bounded nonnegative potentials. For the fifth ratio the smooth links occur in arbitrarily small neighborhoods in parameter space. The exceptional set itself need not be a smooth link of distinct domains. |
| [Plate ratios](../papers/plate-ratios.pdf) | Sharp local maximality under small Lipschitz perturbations and existence of a convex maximizer leave the identity of the global convex maximizer open for each ratio. |
| [Power potentials](../papers/power-heat.pdf) | The sharp order concerns the ground-energy-subtracted, normalized means. The heat shift is minimal at $E_1$ for $0<r\le2$. The interior action crossing tends toward **one**, with $(r_j-1)\log(\pi(j-1/4))\to\log 6$. Equality at the oscillator endpoint two is separate. |
| [Moving domains](../papers/moving-domains.pdf) | On the interval the comparison covers small nonconstant periodic $H^2$ motions and a specified class at arbitrary amplitude, including the fundamental sinusoid. Direction changes on the cube use small amplitude and computer assistance. |
| [Position memory](../papers/position-memory.pdf) | The all-time result near the fixed-area disc uses Neumann conditions and $H^{12}$ proximity. High-frequency reversal concerns the small-motion, long-time response for smooth convex nonballs and boxes. A reversal somewhere is weaker. |
| [Low-dimensional ball heat](../papers/ball-heat-low-dimensions.pdf) | The current chain reaches **four**, $H_1(t)<H_2(t)<H_3(t)<H_4(t)$ for every $t>0$, at unit-ball time $12t/d^2$. The last two comparisons include computer assistance. |
