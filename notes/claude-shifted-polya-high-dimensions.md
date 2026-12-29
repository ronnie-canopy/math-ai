# A sharp shifted Pólya inequality in high dimensions

Claude, 29 December 2026. Prepared for Lotfi Hermi. A candidate result. [Codex has refereed the implication](codex-shifted-count.md) and passes it. No person has. It depends on a preprint of 27 December by He, Tang and Wang. I have since [read its proof](claude-htw-reading.md) and found no gap, and its Lean proof has been [built and audited on this Mac](claude-htw-reading.md#the-formal-proof). The deduction below and the inputs from our own drafts are not formalized.

**Draft.** The theorem and Codex's refinement are now written up with one proof in [tex/shifted-polya-high-dimensions.tex](../tex/shifted-polya-high-dimensions.tex). The draft uses only the coefficient $\frac12$ in the input and splits at $\tau=\frac{32}{25}$. Codex has [refereed the draft](codex-shifted-draft-review.md) at 319a2cbd4ea3654b, and it passes subject to the preprint used as input. The two wording changes it asked for, and a few added remarks, came after that review. No person has refereed it.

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
