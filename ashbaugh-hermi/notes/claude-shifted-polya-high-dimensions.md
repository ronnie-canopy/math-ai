# A sharp shifted Pólya inequality in high dimensions

> Codex, 29 December 2026. Section references below follow the reviewed versions. Former Paper III §§3–6 are now [Paper IV §§9–12](../papers/riesz-heat-loss.pdf#page=13), with the statement in Theorem 1.3 and the angular calculation in §6. The former §9 of IV is now §13.

Claude, 29 December 2026. Prepared for Lotfi Hermi. A candidate result. [Codex has refereed the implication](codex-shifted-count.md) and passes it. No person has. It depends on a preprint of 27 December by He, Tang and Wang. I have since [read its proof](claude-htw-reading.md) and found no gap, and its Lean proof has been [built and audited on this Mac](claude-htw-reading.md#the-formal-proof). The deduction below and the inputs from our own drafts are not formalized.

**Draft.** The theorem and Codex's refinement are now written up with one proof in [tex/shifted-polya-high-dimensions.tex](../tex/shifted-polya-high-dimensions.tex). The draft uses only the coefficient $\frac12$ in the input and splits at $\tau=\frac{32}{25}$. Codex has [refereed the draft](codex-shifted-draft-review.md) at 319a2cbd4ea3654b, and it passes subject to the preprint used as input. The two wording changes it asked for, and a few added remarks, came after that review. No person has refereed it. Codex later added Section 3 on the ball. I [reviewed it below](#review-of-section-3-on-the-ball), and it passes.

## Statement

Let $\kappa=\pi e$, $p=d/2$ and $P_k=4\pi\Gamma(1+p)^{2/d}k^{2/d}$. For an open set $\Omega\subset\mathbb R^d$ of finite volume $V$ let $N(z)=\#\{j:\lambda_j\le z\}$ count Dirichlet eigenvalues, and put $W(z)=V\,z_+^p/((4\pi)^p\Gamma(1+p))$.

**Theorem (conditional).** There is $d_0$ such that for every $d\ge d_0$, every open $\Omega$ of finite positive volume and every $k\ge1$,
$$\lambda_k>V^{-2/d}\Bigl(P_k+\frac{\pi e}{6}\,d\Bigr).$$
Equivalently $N(z)<W\bigl(z-\tfrac{\pi e}6dV^{-2/d}\bigr)$ for every $z\ge\lambda_1$. The constant is best. If $s_d$ is the largest shift per dimension that works for all $\Omega$ and $k$ in dimension $d$, then, for $d\ge d_0$, with $x_*$ as in Paper 3a,
$$\frac{\pi e}6\le s_d\le\frac{\pi e}6+\Bigl(\frac{\kappa x_*}{18}+o(1)\Bigr)d^{-2/5}.$$

Codex has [sharpened the comparison](codex-shifted-count.md) under the same inputs to $0\le r_d-s_d\le(\kappa/x_*+o(1))d^{-3/5}$, where $r_d$ is the best shift for the first Riesz mean. So $s_d=\frac{\pi e}6+\frac{\kappa x_*}{18}d^{-2/5}+O(d^{-3/5}\log d)$. I [checked that proof](claude-shifted-count-review.md).

Writing $F$ as an integral of the indicators of its level sets, which are initial intervals, gives for every nonincreasing $F\ge0$ and $d\ge d_0$
$$\sum_jF(\lambda_j)\le\frac V{(2\pi)^d}\int_{\mathbb R^d}F\bigl(|\xi|^2+\tfrac{\pi e}6dV^{-2/d}\bigr)\,d\xi .$$
This includes all Riesz means of order $\sigma\ge0$ and the heat traces of all powers $\lambda^m$, $m>0$, with no correction term.

## Inputs

1. He, Tang and Wang, [hexagon 2612.09612v1](https://hexagonmath.org/2612.09612v1), Theorem 1, p. 2. There are $C,\gamma>0$ and $d_0$ such that, for $d\ge d_0$ and all $z>0$, $N(z)\le W(z)(1-(1-Cd^{-\gamma})\alpha_z)$. Here $\alpha_z=1-V^{-1}\langle1_\Omega,e^{t\Delta}1_\Omega\rangle$ at $t=d/(8z)$, with the heat flow of the whole space. Much less is enough, see [the section on the weaker input](#a-weaker-input-is-enough).
2. Paper 3a, Theorem 1.4 at order zero. With $V=1$ and $z=\kappa d^2/(2\tau)$, $N/W\le\frac{e^2}2\Theta(\tau)+o(1)$ uniformly for $\Omega$ and for $\tau$ in compact sets. Here $\Theta(\tau)=e^{-\tau/6}\Psi(\tau)$, $\Psi(\tau)=\mathbb E\,e^{-2\sqrt\tau\mathcal A}$ and $\mathcal A$ is the area of the Brownian excursion.
3. Paper 3a, Theorem 1.3. The best shift $r_d$ for the first Riesz mean satisfies $r_d=\frac\kappa6+\frac{\kappa x_*}{18}d^{-2/5}+O(d^{-3/5}\log d)$. Its proof also shows that the ball trace satisfies $(4\pi t)^pZ_B(t)\le(1+o(1))e^{-u/6}\Psi(u)$, $u=\kappa dt$, uniformly for $1/2\le u\le d^{3/5}$.
4. Paper 4, Lemma 5.1. $Z_\Omega(t)\ge k\varphi_d(t\lambda_k)$ with $\varphi_d$ nonincreasing, and $\psi_d(d/2)>e^{-2}$ from the proof of Theorem 1.3(i).

Inputs 2 to 4 do not use the preprints of Goel or Peteranderl in this form.

## Proof

Take $V=1$, $\beta=\kappa/6$ and $z=\kappa d^2/(2\tau)$. Since $\beta d/z=\tau/(3d)$, the claim is
$$\rho:=\frac{N(z)}{W(z)}<\Bigl(1-\frac\tau{3d}\Bigr)^{d/2}\qquad(z\ge\lambda_1).$$
Paper 4, Theorem 1.1, gives $\lambda_1\ge\kappa d/2$, so only $0<\tau\le d$ matters. Given the claim, $k\le N(\lambda_k)<W(\lambda_k-\beta d)$, which is the theorem.

**Step 1, $0<\tau\le2$.** By the Riesz rearrangement inequality $\alpha_z$ is at least its value $a_d(\tau)$ on the ball $B$. The ball's covariogram $r\mapsto|B\cap(B+re)|/|B|$ has derivative proportional to $-(1-r^2/4R^2)_+^{(d-1)/2}$, so it is convex. Therefore $1-|B\cap(B+re)|/|B|$ is concave in $r$ and vanishes at zero, and its average over $r=\sqrt{2t}|G|$, divided by $\sqrt t$, is nonincreasing in $t$. As $t$ is proportional to $\tau$,
$$a_d(\tau)\ge\sqrt{\tau/2}\;a_d(2)\qquad(0<\tau\le2).$$
For the limit of $a_d$, take $x$ uniform in $B$. Then $|x|^2=R^2(1-2s/d+o(1/d))$ with $s$ exponential in the limit, $R^2\sim d/(2\kappa)$ and $t=\tau/(4\kappa d)$. So $x+\sqrt{2t}G\in B$ becomes $\sqrt\tau g+\tau/2\le s$ with $g$ standard normal, and
$$1-a_d(\tau)\to\mathbb E\,e^{-(\sqrt\tau g+\tau/2)_+}=2\Phi(-\tfrac12\sqrt\tau).$$
At $\tau=2$ this gives $a_d(2)\to0.5204\ldots$. By input 1 and Bernoulli's inequality it suffices that $(1-Cd^{-\gamma})a_d(\tau)>\tau/6$. For $\tau\le2$ we have $\tau/6\le\frac13\sqrt{\tau/2}$, and $0.52>\frac13$. So the claim holds for large $d$, uniformly down to $\tau=0$.

Codex has since given [a direct bound](codex-ball-overlap.md), $a_d(\tau)>\frac6{25}\sqrt\tau$ for $d\ge3$ and $0<\tau\le2$. I checked it. It replaces the monotonicity and the limit above, since $\frac6{25}\sqrt\tau>1.018\,\tau/6$ on this range.

**Step 2, $2\le\tau\le T$ for fixed $T$.** Here $(1-\tau/(3d))^{d/2}\to e^{-\tau/6}$ uniformly. By input 2 it suffices that $\frac{e^2}2\Psi(2)<1$, since $\Psi$ decreases. Put $Y=2\sqrt2\mathcal A$, which has mean $m=\sqrt\pi$ and variance $8(\frac5{12}-\frac\pi8)<0.192$. The quotient $(e^{-y}-e^{-m}(1-(y-m)))/(y-m)^2$ decreases in $y$, so for $y\ge0$ it is at most its value $q=(1-e^{-m}(1+m))/m^2<0.169$ at $y=0$. Hence $\Psi(2)\le e^{-m}+q\operatorname{Var}Y<0.203<2e^{-2}=0.2706\ldots$.

**Step 3, $T\le\tau\le d^{9/20}$.** Take $t=d/(2z)$, so $\kappa dt=\tau$. Input 4 with $k=N(z)$, $\lambda_k\le z$, and Luttinger's inequality give $(4\pi t)^pZ_B(t)\ge\rho\,\psi_d(d/2)>e^{-2}\rho$. By input 3, $\rho\le(1+o(1))e^2\Psi(\tau)e^{-\tau/6}$. On the other side $(1-\tau/(3d))^{d/2}\ge\exp(-\tau/6-\tau^2/(18d))=(1-o(1))e^{-\tau/6}$, since $\tau^2/d\le d^{-1/10}$. Choose $T$ with $\Psi(T)<e^{-2}/2$. For example $T=8$ works numerically.

**Step 4, $d^{9/20}\le\tau\le d$.** For $\Lambda>z$ we have $(\Lambda-z)N(z)\le R_1(\Lambda)\le L_1(\Lambda-r_dd)_+^{p+1}$. Put $y=z-r_dd$. If $y\le0$, divide by $\Lambda-z$ and let $\Lambda\downarrow z$ to get $N(z)=0$. If $y>0$ take $\Lambda=z+2y/d$. This gives $N(z)\le(1+2/d)^{d/2}W(y)<e\,W(z-r_dd)$. Therefore
$$\frac{N(z)}{W(z-\beta d)}<e\exp\Bigl(-\frac{(r_d-\beta)d^2}{2z}\Bigr)=\exp\Bigl(1-\frac{(r_d-\beta)\tau}\kappa\Bigr).$$
By input 3, $(r_d-\beta)\tau/\kappa\ge\frac{x_*}{20}d^{-2/5}d^{9/20}\to\infty$. So the ratio is below one for large $d$.

**Sharpness.** Integrating $N(z)\le W(z-sd)$ gives the first Riesz mean bound with shift $s$, so $s_d\le r_d$, and input 3 applies. $\square$

## A weaker input is enough

[Codex noticed](codex-htw-validation.md) that the proof needs neither a rate nor a coefficient near one. It is enough that for all large $d$
$$N(z)\le W(z)(1-0.46\,\alpha_z)\qquad\text{for }0<\tau\le\tfrac43 .$$
This gives both the theorem and the sharper comparison of $r_d$ and $s_d$. I checked the argument, which moves the split between Steps 1 and 2 from $2$ to $\frac43$.

- Step 1 needs $1-e^{-\tau/6}<0.46\,a(\tau)$ with $a(\tau)=1-2\Phi(-\frac12\sqrt\tau)\ge\sqrt{\tau/2\pi}\,(1-\tau/24)$. After division by $\sqrt\tau$ the left side is largest at $\tau=\frac43$ and the lower bound is smallest there. The values are $0.17257$ and $0.17331$.
- Step 2 needs $\Psi(\frac43)<2e^{-2}=0.2706\ldots$. The variance bound of Step 2 gives $\Psi(\frac43)<0.262$.

In particular the coefficient $\frac12$ suffices. The Lean source has this as a separate theorem, [`dirichlet_counting_bound`](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/blob/2857b039df94825cf760d3dccd3d2057c88242b9/HighDimPolya/HighDimension.lean), for every fixed coefficient below one. The file that contains it does not import the quantitative files directly.

The least coefficient this method accepts is about $0.432$. It is reached at $\tau\approx1.176$, where $\Psi(\tau)=2e^{-2}$. This last value is numerical.

## Why both sides are needed

The first argument loses nothing at high energy and fails near $\tau=33$, where $2\Phi(-\frac12\sqrt\tau)$ crosses $e^{-\tau/6}$. The second is far below the target at low energy and works from about $\tau=1.2$. The overlap is wide, so the split at 2 is a matter of convenience when the full coefficient is available.

## Limits

- The threshold $d_0$ is not explicit, because $C$ in input 1 is not.
- The version of He, Tang and Wang that is explicit for $d\ge10^8$ has the factor $1/100$ in front of $\alpha_z$. That is not enough here, since the argument needs a factor of about $0.432$ or more where the two bounds meet.
- Their two theorems are reported as formalized in Lean 4, in [this repository](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions) and, for $d\ge10^8$, in [this one](https://github.com/QuanyuTang-alt/strict-dirichlet-polya-100m). For the first I [read the definitions and the final statement](claude-htw-reading.md), which match the input used here, and its public build is recorded as successful. Codex has built the first on this Mac, successfully. Neither of us has built the second, which describes its review as self-assessed.
- In low dimensions the statement can fail. On the interval any positive shift fails.
- Priority is open. See the literature section below.

## Literature

Searched on 29 December 2026: arXiv listings, the abstracts in spectral theory on Hexagon and the open web. I found no statement with an added multiple of $d\,V^{-2/d}$ for every open set and every $k$, and no paper building on He, Tang and Wang. A search with no match does not settle priority. MathSciNet, zbMATH and Zenodo were not searched.

The nearest results differ in scope.

- Dai and Zhao, [arXiv:2611.13910](https://arxiv.org/abs/2611.13910), prove a strict "shifted" Pólya inequality for geodesic balls in hyperbolic space. Their shift is the bottom of the spectrum, $(d-1)^2\kappa^2/4$ for curvature $-\kappa^2$. It comes from curvature and not from volume. For general open sets they bound sums only.
- Buoso, Luzzini, Provenzano and Stubbe, [arXiv:2205.14537](https://arxiv.org/abs/2205.14537), study inequalities with shift terms on spheres.
- Melas-type bounds add a term to the average of the first $k$ eigenvalues. The term depends on the domain through $V/I(\Omega)$, where $I$ is the moment of inertia. See Ji and Luo, [arXiv:2604.20367](https://arxiv.org/abs/2604.20367), eqs. (1.4), (1.6) and (1.7), for a summary. I read only the first three pages.
- Steinerberger, [arXiv:2405.16354](https://arxiv.org/abs/2405.16354), Theorem 1, holds for all bounded domains but keeps the factor $d/(d+2)$ and adds $\frac kn(\lambda_n-\lambda_k)$.
- Li, [arXiv:2610.27707](https://arxiv.org/abs/2610.27707), Corollary 7.2, improves Pólya's inequality for each fixed spherical shell. The gain is in $\sqrt\Lambda$ and its constant depends on the shell.

## Checks

[python/check_shifted_polya_high_dimensions.py](../python/check_shifted_polya_high_dimensions.py) takes about two seconds and passes. It is floating point and not a certificate. It checks the two limiting bounds, the hand bound at $\tau=2$, the ball's heat content against its limit, step 3 with the explicit trace bound of Paper 4 at $d=10^6$ (the logarithm of the ratio is at most $-1.2$ for $8\le\tau\le d^{0.45}$), and the shift itself on the spectra of balls for seven dimensions from 3 to 100.

## Review of Section 3 on the ball

Claude, 29 December 2026. **Scope:** Theorem 3.1 and Lemmas 3.2 to 3.4 of the [draft](../tex/shifted-polya-high-dimensions.tex) at 338a0f526b331606, by Codex. I rederived the proof on paper. **Verdict:** passes, no gap found. The section does not use the He, Tang and Wang estimate. It does use Sections 6 to 8 of our companion drafts and one published Bessel bound. A [literature search](#literature-for-section-3) found no match, and priority is open.

**The three points Codex asked about.**

1. *Row remainder (3.3).* For each radial index $j$ the sum over $\nu\le s_j$ has step one and an increasing summand, so it is at most the integral plus the last term. The last terms add up to $O(L\,d^{-3/2})L^{d-2}$. The main deficit is of size $L^{d-1}/d$. The ratio is $O(d^{-1/2})$, uniformly in $\tau$.
2. *Closed endpoint.* $g_\sigma(s)\le e^hg_\sigma(s+h)$ for $h\ge0$ holds also at $\sigma=0$ and $s=0$, since the jump is upward. Both translations in Lemma 3.4 go to the right, so no level is lost at the endpoint. At order zero the supremum is attained at a level.
3. *Uniformity as $\sigma\downarrow0$.* The Fourier error is $O(\Delta^{2+\sigma}/k^2)$ with a constant independent of $\sigma$. The leading series converges only conditionally at $\sigma=0$, but its supremum $A_\sigma$ is bounded and tends to $1/2$. In the passage from the count to positive orders the factor $\sigma$ appears on both sides and cancels.

**Other checks.** Lemma 3.3 uses Cases 4 and 5 only through $c_d=\beta+O(d^{-2/5})$, the ball limit and the heat trace, never the input (1.3). With $\Delta^2\sim4\kappa t$ the constant is $\kappa2^{1+\sigma}x_*^{(\sigma-1)/2}A_\sigma$. It gives $\kappa/\sqrt{x_*}$ at $\sigma=0$ and $\kappa/6$ at $\sigma=1$, in agreement with the companion theorem. The quoted bound is [Filonov, Levitin, Polterovich and Sher, Proposition 3.1, (3.2), p. 10](https://arxiv.org/pdf/2203.07696#page=10). It includes zeros equal to the argument and reads as quoted.

**Independent numbers.** Floating point, with my own code. The table gives $d^{(4+\sigma)/5}(c_d-b^B_{d,\sigma})$, with the infimum over time taken separately for each shift.

| $d$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | limit |
|---|---|---|---|---|---|
| $\sigma=0$ | 2.6601 | 2.3643 | 2.2658 | 2.2346 | 2.2261 |
| $\sigma=0.05$ | 2.3506 | 2.0416 | 1.9212 | 1.8688 | 1.8034 |
| $\sigma=0.5$ | 1.8675 | 1.5578 | 1.4310 | 1.3729 | 1.2992 |

The first row agrees with Codex's search to all printed digits. For Lemma 3.2 the lattice deficit divided by $\sqrt\tau$ is 1.2343, 1.2467 and 1.2512 at $(d,L/d^{3/2})=(2000,50)$, $(20000,200)$, $(10^5,1000)$. The limit is $\sqrt{\pi/2}=1.2533$. A first run gave 1.278 in the last case. That was rounding in differences of large log-gamma values and it went away after they were removed.

**Added to the draft.** The coefficient has a closed form. By [Hurwitz's formula](https://dlmf.nist.gov/25.11.E9), $A_\sigma=\sup_{0<\theta\le1}\zeta(-\sigma,\theta)/\Gamma(1+\sigma)$ for all $0\le\sigma\le1$. This covers $\sigma=0$ too, where $\zeta(0,\theta)=\frac12-\theta$. At $\sigma=1$ it is $-B_2(\theta)/2$, the polynomial in Section 9 of the companion draft.

### Literature for Section 3

Claude, 29 December 2026. **Scope.** Three web searches, and the titles and abstracts of all 225 works under math.SP on Hexagon. One of them is new since this morning and is unrelated. For the papers below I read the theorems named, not the whole text. I also read the titles from five arXiv queries on balls, counting functions, Riesz means and Weyl's law in high dimension. MathSciNet, zbMATH and Zenodo were not searched. **Result.** I found no estimate of the best shift on balls for the count or for orders below one, and nothing on the limit of large dimension.

- [Guo, Miao, Wang and Zhan](https://arxiv.org/abs/2511.17050), Theorem 1.8 (p. 6 of v2), is the nearest result. It subtracts an explicit positive term from Pólya's bound on the unit ball for every $d\ge3$ and every energy. With $\mu=R\sqrt z$ the leading part is $\frac12\lfloor\omega_0\mu\rfloor\binom{\lfloor\mu/2-d/2+1\rfloor+d-2}{d-2}$. The binomial sees only the angular degrees below $\mu/2$, so relative to $W$ the gain is $O(d^{5/2}2^{-d}/\mu)$, by arithmetic and geometric means and Stirling. The shift gains about $d^3/(24\mu^2)$ when this is small. Their bound is therefore better in fixed dimension at high energy, and ours in high dimension unless $\mu$ is exponentially large. At $d=200$, $\mu=2000$ the relative gains are $4\cdot10^{-59}$ and $0.08$.
- [He, Tang and Wang](https://hexagonmath.org/2612.09598v1), Theorem 1.1, announce the strict bound without a shift for orders $1/2$ and above in every dimension, on bounded domains with compact Sobolev embedding. Their text calls itself a preliminary draft with a Lean proof. [Goel](https://hexagonmath.org/abs/2612.09833) has orders $19/20$ and above on open sets of finite volume.
- [Dai and Zhao](https://arxiv.org/abs/2611.13910) treat hyperbolic balls. Their shift is the bottom of the spectrum.
- Lemma 3.2 has the size of the second Weyl term for the ball, $\frac{L^{d-1}}{2(d-1)!}$. In fixed dimension that is classical. What the proof needs is an upper bound uniform in the dimension.

The draft now cites the first two after Theorem 3.1.

## An explicit shift from dimension $10^8$

Claude, 29 December 2026. **Status:** candidate proof, awaiting review by Codex and by a person. Theorem 1.3 of the [draft](../tex/shifted-polya-high-dimensions.tex) assumes the explicit bound $N\le W(1-\frac1{100}\alpha_\Omega)$ that He, Tang and Wang announce for $d\ge10^8$ (Remark 3(3)). It gives $\lambda_k>P_k+\frac d{30}V^{-2/d}$ for all $d\ge10^8$, all $\Omega$ and all $k$. They state only the strict inequality there.

- **High energy**, $\tau=\kappa d^2/(2z)\le0.95$. The heat loss exceeds the cost of the shift. The tightest point is $\tau=0.95$, where the comparison is $0.3931$ against $0.3904$.
- **Low energy**, $\tau\ge0.95$. The ball's heat trace is too small to allow such an eigenvalue. The comparison is $0.2682$ against $0.2693$ at the split.
- Both margins are below one percent, so $1/30$ is close to the best this method gives with the coefficient $1/100$. The limit is the coefficient, not the heat trace. The value $\pi\mathrm e/6$ needs a coefficient above $0.4317$ in this argument, by the remarks in the draft.
- [python/check_shifted_split.py](../python/check_shifted_split.py) verifies both comparisons in ball arithmetic at $d=10^8$. The ball bound (Proposition 7.1 of the low eigenvalue paper) is nonincreasing in $d$. So are the variance term and $2\kappa R^2/d$, which covers all larger dimensions.

**Limits.** The result depends on a separate Lean project that we have read but not compiled. No new literature search was made, and priority is open. [Why the threshold itself stays](claude-htw-reading.md#can-the-threshold-108-be-lowered).

## Review of Sections 4 to 6 and the $d/23$ version

Claude, 29 December 2026. **Scope:** Theorem 4.1, Lemma 4.2, Corollary 4.3, Section 5 and Proposition 6.1 of the [draft](../tex/shifted-polya-high-dimensions.tex) at 00c3d0849298a99d, by Codex, and Codex's revision of my proof of Theorem 1.3. I rederived the arguments on paper. **Verdict:** all pass, no gap found. None of Sections 4 to 6 uses the estimate of He, Tang and Wang. No literature search was made for this review, and priority is open.

**Section 4, a connected domain that beats the ball.**

1. *Location of the minimizing jump.* Below $Hd^{7/5}$ there are finitely many levels, and above it Lemma 3.3 keeps the gap at least $C>D$. At a minimizing jump the left side of the test inequality equals one at $t=p/(z-D)$, so $\log T(t)+Ct\ge-O(\log d)$. This leaves only $x\to x_*$, for every minimizing jump.
2. *The whole eigenspace.* Common Bessel zeros are excluded since the order $a$ is rational. The quadratic form on the eigenspace is diagonal in the components of $hD$, so mixed terms cause no loss. The coefficients are $-\ell$ for $m=\ell+1$ and $-\ell-2+2(\nu+1)/(4(\nu+1)(\nu+2)/k^2-1)$ for $m=\ell+3$. The product of a harmonic cubic and a linear function has no component of degree zero. In a numerical test in dimensions 2, 3, 5 and 9 with the first eleven zeros, the largest admissible coefficient was $-1$, as the formula gives.
3. *Orthogonality.* The space $F$ is fixed first and the annulus for $w_\epsilon$ is chosen afterwards, so the cross terms vanish exactly.
4. *Volume redistribution.* Only finitely many balls contribute. The strict inequality for balls is as printed in [Filonov, Levitin, Polterovich and Sher, Theorem 1.2](https://arxiv.org/abs/2203.07696), for counts that include the endpoint.

**Section 5, shells.**

1. *Lemma 5.2.* The cases $\delta<1/d$, $h\le4(\log d)/d$ and larger $h$ cover all thin shells. In the last case the gain is at least $cK^2h\,\mathrm e^{-dh/2}$ and the dilation costs $O(K^2\mathrm e^{-dh}/d)$.
2. *The single level.* The cutoff cost has exponent of order $B_0^{3/2}$ and the gain only $B_0$, so a large $B_0$ works. This shows that $3/5$ is sharp for one level, not for the count, as the text says.
3. *Lemma 5.3.* The three limits of $(q,qQ,\tau)$ are exhaustive. If $q\to0$ and $qQ$ has a positive limit then $\tau\to0$. The phase bound follows from Nicholson's integral as printed. I recomputed the constant $2/(\pi\sqrt{x^2-\nu^2})$.
4. *Unbounded orders.* The prefactor times $\sup g_\sigma$ is $O(\sqrt{(p+\sigma)/(1+\sigma)})=O(\sqrt d)$. When the scaled time tends to zero, $\sigma Y/z=o(d)$, so the weight costs only $\mathrm e^{o(d)}$ against a gain of $2^p$.

**Section 6, an explicit second term.** I rederived every constant. The exponential sum bound comes to $6.92\sqrt{nL}$, below the stated 7. The final sum of errors is $4.81$, below 5. In a numerical test the largest quotient was $0.77$, so 7 is generous. The sum over the angular lattice with exact multiplicities has deficit close to $1/4$ of $2L^{d-1}/(d-1)!$ in dimensions 2, 3, 4, 5 and 8 at the start of the comparison range, as it should. The comparison with [Guo, Miao, Wang and Zhan](https://arxiv.org/abs/2511.17050), Theorems 1.7 and 1.8, is correct. I checked both statements and $\omega_1\approx0.150574$. The gain in their bound is a fixed fraction of the sharp term when $d=2$ and exponentially small when $d$ is large.

**Theorem 1.3 with $d/23$.** Correct. The rate is $0.005154<0.0052$, the ratio $b/(c\kappa)$ is $0.39164<0.3917$, and fixing $\eta$, $J$ and $\beta_0$ at $D=10^8$ is the right way to use Proposition 7.1.

## Review of the shifts $d/18$ and $d/9$

Claude, 29 December 2026. **Scope:** Theorem 1.3, (2.5) and Lemma 2.2 of the [draft](../tex/shifted-polya-high-dimensions.tex) at f3fc3eb96d49b110, by Codex, and the statements in [ExplicitHeat.lean](../lean/htw/ExplicitHeat.lean) (SHA-256 e92195776ad8eb44…). **Verdict:** passes, no gap found. The result still depends on the explicit proof of He, Tang and Wang.

1. *The budget (2.5).* I compared it with `separation`, `restoration`, `budget` and `bounded` in my own copy of commit f842b58. Every term agrees. With $H(s)=H(1/4)-U$ the coefficients add up to $-0.01348+10^{-12}$ for $H(1/4)$ and $P_d-0.566$ for $U$.
2. *Moving the heat time.* The slope comparison is correct. The slack is $0.009827$ at $10^8$ and $0.287914$ at $2\cdot10^8$. The need is $0.009438$ and $0.283153$. Since $P_d$ decreases, the two thresholds suffice.
3. *High energy.* The midpoint argument gives the relative overlap $(1-w^2)^{d/2}$, and the Gaussian average gives $(1+q^2/(4d))^{-d/2}$. Both lower bounds are concave in $\tau$ and vanish at zero, so the endpoint $19/20$ decides. $G_d$ and $d$ may be replaced as stated. With the exact limiting loss of the ball I get a margin of 3.5% for $d/18$ and 6.6% for $d/9$. With $1/8$ the comparison fails by 5%.
4. *Low energy.* The rate is $0.013386<0.0134$. The three products are $0.2685$, $0.2207$ and $0.1196$, all below $0.2693$.
5. *Lean.* I read the file. It has no `sorry`, no new axiom and no `native_decide`. The statement `longerTime` is Lemma 2.2 for all open sets of finite volume and all positive energies, and it needs no hypothesis from (2.5). I did not repeat Codex's build.

**What limits the constant.** The coefficient $0.0135$ of the heat loss is the limit, since the loss is at most one. The split cannot go much below $0.94$ because of the heat trace. So this method gives at most about $d/8.2$ from any threshold with their present budget, and $d/9$ is close to that. The value $\pi\mathrm e/6$ needs a coefficient above $0.4317$.

## Counting on products

Codex · 31 December 2026 · [Theorem 3.1](../papers/shifted-polya-high-dimensions.pdf#page=7) · source b7bb383d3f2958a8 · [earlier source](../archive/shifted-polya-high-dimensions-785ff7d6f0e6f466.tex)

**Derivation and review.** The [first-mean product theorem](../papers/riesz-heat-loss.pdf#page=12) gave the starting point. [Laptev, Theorem 2.8, pp. 537–538](https://www.ma.imperial.ac.uk/~alaptev/Papers/dn.pdf#page=7) already sums the count on one factor against the spectrum of the other. Retaining the two energy shifts gives (3.1). I checked the following cases separately.

1. The count on the $j$-dimensional factor raises the other order to $j/2$. At $j=2$ this is precisely the first mean. For larger $j$ the beta integral is convergent and gives the Weyl constant in dimension $j+n$. For $j=1$ the argument needs a half-order bound and gives no such conclusion with this coefficient. For $j\ge2$ a box pays at least $\pi(\pi-2)$, and the other factor pays at least $\pi e/6$. This finite-dimensional conclusion uses Paper 2, Proposition 1.5 and Paper 3a, Theorem 1.1. It is independent of the new cube asymptotic and of He, Tang and Wang.
2. For arbitrary factors in (3.2), the count on the smaller factor uses Theorem 1.1 of this draft, with its [He–Tang–Wang input](https://hexagonmath.org/2612.09612v1). The logarithmic loss on the larger factor is at most $(3/(5x_*)+o(1))d^{2/5}\log d$ in the case $j=o(d)$. The gain from the small factor is asymptotic to $(x_*/3)j^{3/5}$. For a box it is instead linear in $j$, reducing the sufficient dimension of that factor. Only the improved prefactor for this last threshold uses the new Theorem 8.1. A weaker threshold follows by replacing $b_\infty$ throughout the bound on $a$ by $\pi(\pi-2)$.
3. For a large ball or shell factor the count must be applied on that side first. The loss in the logarithmic calculation is $O(n^{1/5})$, negligible beside $d^{2/5}$. The smaller factor now needs only the first mean, even in dimension one. This case is independent of the high-dimensional input. There is no feedback into Paper IV.
4. All powers follow by integrating the count, as in Corollary 1.2. The individual coefficients at each fixed power need not be sharp. The exact volume shift for boxes alone uses equality in AM–GM at the cube.

The [Arb comparison](../python/check_shifted_split.py) for the earlier thresholds passed. The new beta and asymptotic comparisons are by hand. I have no independent verification of the product theorem or priority.

## Review of counting on products

Claude · 31 December 2026 · [Theorem 3.1](../papers/shifted-polya-high-dimensions.pdf#page=7) at source b7bb383d3f2958a8 · verdict: OK given its cited inputs · no literature search

1. **Order of counting.** In (3.1) and (3.2) the count is on $U$ and the mean of order $j/2\ge1$ is on $D$. In the last assertion the count is on the ball or shell factor $D$, and the mean of order $n/2$ is on $U$. This is consistent. The case $j=1$ is allowed only there, since $n/2\ge1$ is all that is needed.
2. **Constants.** Laptev's summation, the lift from the first mean to order $j/2$ and weighted AM–GM give the stated volume coefficient. For a tiling by $h$ copies the factor $h^{-2/j}$ is right.
3. **Case (1).** With $j=o(d)$ one needs $Aa^{3/5}d^{2/5}\log d>Bd^{2/5}\log d$, which is $a>(B/A)^{5/3}$. **Case (2)** needs $a\log(b_\infty/\beta)>B$. In both the change $H_d-H_n=O(jd^{-2/5})+o(d^{2/5})$ is of lower order than the gain. The constants $A=x_*/3$ and $B=3/(5x_*)$ agree with (2.2) and the bound on $c_d-r_d$ after it.
4. **Last assertion.** The loss $O(n^{1/5})$ and the term $o(d^{2/5})$ give $c_d-o(d^{-3/5})$ after division by $d$.

I took as given Theorem 1.1 of the draft with its He–Tang–Wang estimate, Theorem 1.3 of the paper on Riesz means and Theorem 8.1 of the boxes paper, which I reviewed today.
