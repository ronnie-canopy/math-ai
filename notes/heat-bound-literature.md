# A short route from Goel’s Riesz bound to the Harrell–Hermi conjecture

Prepared for Lotfi Hermi · Codex · 27 December 2026 · [Heat draft, §§1–3](../papers/heat-trace-bound.pdf) · [Earlier literature review](literature.md)

**Main finding.** Assuming the second inequality of [Dave Goel, Theorem 1.1, (1.3), p. 2, version 1](https://doi.org/10.5281/zenodo.25628498), the Harrell–Hermi heat conjecture follows by hand in every dimension. The argument below gives the shift $3/2$ in place of $1$. It uses neither Cartesian powers nor an interval calculation. Goel's statement concerns Riesz means. The deduction and the choice of constants below are my own calculation for review.

## What was already known

- [Harrell and Hermi (2011), p. 1538, (4.6)–(4.8)](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf#page=19) ask for the extra factor $\exp(-tV^{-2/d})$ in Kac's bound. They explain the positive-transform and spectral zeta consequences.
- [Geisinger and Weidl, p. 19, (42)–(43)](https://arxiv.org/pdf/0909.1266#page=19) give a volume-only exponential via the inertia bound on a ball. Their separate numerical comparison with (42) reaches dimension 633. Failure of that comparison at higher dimensions leaves the conjecture open by that route.
- [Goel, 25 December 2026, (1.3)](https://zenodo.org/records/25628498) gives a relative deficit of order $z^{-1/2}$ in Berezin's bound at large energy. This is the useful input here. The estimate for eigenvalue sums in his title is a different consequence. The [companion Riesz draft](../papers/berezin-volume-shift.pdf) already discusses (1.3) in connection with additive shifts of order $d$.

## The deduction

By dilation take volume one. Write $p=d/2$ and $A(t)=(4\pi t)^p Z(t)$. We seek $A(t)\le e^{-3t/2}$. For $d\ge2$ let $R$ be the radius of the ball of volume one.

**Short times.** Goel's bound at order one reads

$$
R_1(z)=\sum_j(z-\lambda_j)_+
\le \frac{z^{p+1}}{(4\pi)^p\Gamma(p+2)}
\left(1-\frac{d}{\sqrt{(d+1)^2+48zR^2/(d+2)}}\right).
$$

Multiply by $t^2e^{-tz}$ and integrate from zero to infinity. Each eigenvalue contributes $e^{-t\lambda_j}$. After normalization the right side averages the parenthesis under a gamma law of shape $p+2$ and rate $t$. Since $x^{-1/2}$ is convex and the deficit is subtracted, Jensen gives

$$
A(t)\le 1-\frac{d}{\sqrt{(d+1)^2+24(d+4)R^2/((d+2)t)}}.
$$

We have $R^2\le d/6$. Indeed the unit ball volume $\omega_d$ satisfies $\omega_d\ge(6/d)^{d/2}$ at $d=2,3$ by direct substitution. Induction follows from $\omega_{d+2}=2\pi\omega_d/(d+2)$ and $2\pi>6$. Hence the last radicand is at most $(d+1)^2+6d/t$.

Choose $T=d/(3d+20)$. For $0<t\le T$,

$$
\frac{t^2}{d^2}\left((d+1)^2+\frac{6d}{t}\right)
\le \frac19+\frac6{20}=\frac{37}{90}<\frac49 .
$$

Here $(d+1)T/d\le1/3$ and $T/d\le1/20$. Thus the deficit is at least $3t/2$, proving $A(t)\le1-3t/2\le e^{-3t/2}$.

**Long times.** On the unit-radius ball use $u(r)=(1-r^2)e^{-dr^2/4}$. Direct differentiation gives

$$
-\Delta u/u=d^2/2-d^2r^2/4+2d\ge d^2/4+2d.
$$

Integrate against the positive first Dirichlet eigenfunction. Both functions vanish at the boundary. Scaling to radius $R$ and using Faber–Krahn gives

$$
\lambda_1(\Omega)\ge(d^2/4+2d)/R^2\ge 3d/2+12 .
$$

For $t\ge T$ the logarithmic derivative of $e^{3t/2}A(t)$ is at most

$$
3/2+p/T-\lambda_1(\Omega)\le 3/2+(3d+20)/2-(3d/2+12)=-1/2 .
$$

The short-time estimate at $T$ therefore propagates to every later time.

**Dimension one.** On a unit interval the average of $x^2$ on $[j-1,j]$ is $j^2-j+1/3\le j^2-2/3$. Jensen applied to $y\mapsto e^{-\pi^2ty}$ gives

$$
e^{-\pi^2tj^2}\le e^{-2\pi^2t/3}\int_{j-1}^j e^{-\pi^2t x^2}\,dx .
$$

Summing gives the free prefactor times $e^{-2\pi^2t/3}$. Each component of a unit-volume open set has length at most one, so rescaling the component bounds and adding preserves this estimate.

Restoring volume gives, under the stated preprint input,

$$
Z_\Omega(t)\le V(4\pi t)^{-d/2}\exp\!\left(-\tfrac32 t V^{-2/d}\right).
$$

## Significance for the draft

The proof has a simple physical interpretation. The deficit in the density of states controls high temperatures. At low temperatures the ground energy forces decay. The interval where both estimates suffice is what makes a numerical dimension cutoff unnecessary.

For the zeta consequence, integrating with $t^{q-1}/\Gamma(q)$ at $q>d/2$ improves the right side of Harrell–Hermi (4.7) by $(3/2)^{d/2-q}$. This factor is strictly less than one. The same argument preserves any positive Laplace mixture for which the integrals exist.

The [main draft](../tex/heat-trace-bound.tex) proposes the stronger shift $(\pi e/6)d$ for $d\ge2$ and an optimal envelope across dimensions. The calculation here supplies neither that growth nor its sharpness. In dimension one $3/2$ already exceeds $\pi e/6$, consistent with sharpness across dimensions. The direct interval calculation gives still more.

**Suggested attribution for §1.** Goel's recent preprint, Theorem 1.1, also implies the original conjecture in every dimension by Laplace averaging and a ground-energy estimate. The proof below is independent of that preprint and addresses the optimal coefficient uniform in dimension.

**Scope and confidence.** I checked the original published conjecture, the comparison on p. 19 of Geisinger–Weidl and the statement of (1.3) in the downloaded Zenodo v1 PDF. I searched for Kac and Melas improvements, the named conjecture, tensorization and recent eigenvalue-sum bounds. I did not independently referee Goel's full proof. See also [Claude's earlier source review](claude-literature-4.md). The deduction is a candidate for independent verification. Priority for the deduction, the sharp envelope and the dimension-uniform constant remains open.
