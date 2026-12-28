# Which shape remembers its starting position? A literature review for Lotfi

Codex · 27 December 2026 · [Draft ae63883021206b20, §§12 and 14](../papers/heat-trace-bound.pdf#page=55), with a graph connection to §11

**The clearest overlap is numerical and exact.** The disk and sphere values in both wall experiments can be read from one table in Grebenkov after normalizing the signal. The boundary representation also has a close antecedent in diffusion MRI. The questions to put to a specialist are whether the ball minimizes the **weighted, shifted** response and whether the **ratio of the time curves** is increasing. The sources checked here leave priority for those comparisons open.

## What the two experiments measure

Take diffusivity one. For reflection use the uniform stationary law and compare at fixed volume. For absorption use the process conditioned on indefinite survival, with stationary density $\psi_1^2$, and compare at fixed first Dirichlet eigenvalue. In both cases put

$$
W_j=\sum_i |\langle\psi_j,x_i\psi_1\rangle|^2,\qquad
\Delta_j=\lambda_j-\lambda_1,\qquad
c(t)=\sum_{j\ge2}W_j e^{-t\Delta_j},\qquad
F(s)=\sum_{j\ge2}\frac{W_j}{s+\Delta_j}.
$$

Centering removes the stationary mode. Thus $F(0)$ is the area under the covariance curve. Division by $d$ gives the directional average. For a ball every direction gives that same value. In a general pore the individual directions can differ.

This identifies three separate tests. A calculation on a ball supplies a benchmark. An inequality for $F(s)$ compares exponentially weighted areas. An increasing $c_U/c_B$ requires a pointwise comparison of the logarithmic decay rates $-c'/c$. Even a comparison at every positive shift does not by itself supply this last step. The example at the end of §14 concerns abstract spectral measures. Realization by a domain remains a separate question.

## One table checks both calculations

D. S. Grebenkov, [Multiple correlation function approach. Rigorous results for simple geometries](https://pmc.polytechnique.fr/pagesperso/dg/publi/2007_03.pdf#page=30), *Diffusion Fundamentals* 5 (2007), Table A.1 and the [normalized second moment in §4](https://pmc.polytechnique.fr/pagesperso/dg/publi/2007_03.pdf#page=17). His [review of reflected Brownian motion, Eq. (41)](https://pmc.polytechnique.fr/pagesperso/dg/publi/2007_01.pdf) gives the correlation framework.

Use radius one and write $J=j_{0,1}^2$. The table gives the reflecting column directly. For strong surface relaxation the reference signal itself decays. Dividing by it is essential.

| Domain | Reflecting $F_N(0)/d$ | Strong relaxation, tabulated $\zeta_{-1}^{(\infty)}$ | Conditioned $F_D(0)/d$ |
|---|---|---|---|
| Disk | $7/96$ | $(4+J)/(6J^3)$ | $(4+J)/(24J^2)$ |
| Sphere | $8/175$ | $(3+4\pi^2)/(8\pi^6)$ | $(3+4\pi^2)/(48\pi^4)$ |

Here is the conversion. Grebenkov's normalized coefficient at surface parameter $h$ is

$$
\zeta'_{-1}(h)=\zeta_{-1}(h)
\frac{\lambda_{00}(\lambda_{00}+h(h-d+2))}{2h^2d}.
$$

As $h\to\infty$ the multiplier tends to $\lambda_1/(2d)$, or $J/4$ and $\pi^2/6$ respectively. In the long-time correlation the ground-state decay cancels against the reference signal. The remaining exponents are gaps and the two coordinate insertions give precisely the squared transition elements above. In particular multiplying the last disk entry by $2J^2$ gives the draft's $(J+4)/12$. The radial calculation in §12 provides an independent derivation in general dimension. Sharpness **among domains** still requires the comparison argument.

A second check comes from T. G. Pedersen, [Stark effect in spherical quantum dots](https://vbn.aau.dk/ws/files/315710143/PhysRevA.99.063410.pdf#page=5), *Physical Review A* 99, 063410 (2019), Eq. (1) and discussion of Eq. (8). His Hamiltonian is $-\Delta/2+Fx$, so his energy is half the draft energy at field $2F$. Writing his quadratic term as $-\alpha F^2/2$ gives

$$
\alpha_{100}=4F_D(0)/3=(3+4\pi^2)/(12\pi^4).
$$

The factors come from the kinetic energy and the convention for the quadratic term. Pedersen points back to [his 2017 paper](https://doi.org/10.1088/1367-2630/aa6499). The 2019 text is the source checked here.

## The boundary formula and the sign of the correlation

Frøhlich, Jespersen, Østergaard and Kiselev, [The effect of impermeable boundaries of arbitrary geometry on the apparent diffusion coefficient](https://pubmed.ncbi.nlm.nih.gov/18619878/), *Journal of Magnetic Resonance* 194 (2008), 128–135, describe a double surface integral involving propagation between boundary points for the velocity autocorrelation. **Abstract checked only.** This is direct precedent for the method. A term-by-term identification needs their full conventions.

For a stationary process the mixed time derivative of $c(v-u)$ is $-c''(v-u)$ for $v>u$. This explains the sign when comparing a velocity correlation to the draft's positive spectral sum for $c''$. Brownian velocity is distributional. Since $c'(0+)=-d$, the even extension gives a contact term $2d\,\delta_0$ in the negative second derivative. The draft's boundary integral applies strictly at positive lag.

There is a separate check at short times. For volume $V$ and surface area $S$ in three dimensions the direction-averaged apparent diffusivity from mean square displacement is $[c(0)-c(t)]/(3t)$. The surface correction of [Mitra, Sen and Schwartz (1993)](https://doi.org/10.1103/PhysRevB.47.8565) therefore gives

$$
c(t)=c(0)-3t+\frac{4S}{3\sqrt{\pi}\,V}t^{3/2}+o(t^{3/2}).
$$

This tests a short-time coefficient. It cannot establish the sign of the variation at every time.

## How close are the shape theorems?

| Source and precise location | What transfers to the draft | What still needs a proof here |
|---|---|---|
| [Ashbaugh and Benguria, §4, step (vi), Eq. (4.11)](http://www.fis.puc.cl/~rbenguri/105.pdf#page=10) | Chiti's single crossing transfers increasing radial tests to the comparison ball. | Verify the radial monotonicities for the shifted response throughout its stated range. |
| [Li, Tang and Zhang, Theorem 1.2](https://arxiv.org/pdf/2607.01135#page=2) | At fixed first Dirichlet eigenvalue the ball bounds the sum of the first $d$ reciprocal gaps from below, with the common factor $\lambda_1$. | (Field) weights all levels by coordinate transitions and allows a shift. |
| [He, Li and Tang, Theorem 1.2](https://arxiv.org/pdf/2606.08271#page=2) | At fixed volume the ball minimizes the sum of the reciprocals of the first $d$ positive Neumann eigenvalues. The centering and radial extension are relevant. | The reflecting covariance involves eigenfunctions as well as eigenvalues. |
| [Li and Wang, Theorems 1.5 and 1.9](https://arxiv.org/pdf/2607.19008#page=3) | The Neumann reciprocal deficit controls squared Fraenkel asymmetry, with sharp order. | A quantitative deficit for the weighted covariance would require additional control of the transitions. |

The three 2026 sources are arXiv preprints. The distinction between eigenvalues and transitions matters even on the ball, where angular orthogonality removes every angular degree except one from the coordinate response.

**A useful test for the disk calculation.** [Brasco and De Philippis, §4.4, Theorem 4.7](https://arxiv.org/pdf/1604.05072#page=36) discuss nearly spherical perturbations orthogonal to linear and quadratic restrictions in the sharpness analysis for Szegő–Weinberger. On the unit circle the normal component of $z^k$ is $\cos((k-1)\theta)$. Area normalization has zero first derivative. Hence $k\ge4$ passes that orthogonality test. The first mode in the draft, $k=3$, is quadrupolar and falls outside it. This is a reason to examine that case separately when comparing proofs.

The disk claim (Sign) concerns the derivative in time of the **second-order coefficient** for each mode and finite superpositions. In (Ripple) the variation is taken before the high-frequency limit. Neither statement gives uniform control of the remainder for a fixed nonzero deformation over all times. The box result (Memory) makes a stronger finite-shape assertion in both experiments. I found no exact counterpart for these time comparisons in the sources above.

## A graph connection where entropy does real work

[Bertini, Chetrite, Faggionato and Gabrielli, Theorem 3, Eqs. (3.20) and (3.23)](https://arxiv.org/pdf/1710.08001#page=10) give the periodic empirical measure and current cost. On one undirected edge with symmetric rate $c$, put $m=2c\sqrt{p_i p_k}$ and $\bar j=c(p_i-p_k)$. Then

$$
\sqrt{m^2+\bar j^2}=c(p_i+p_k),\qquad
\operatorname{arsinh}(\bar j/m)=\tfrac12\log(p_i/p_k).
$$

Their edge cost becomes the draft's $c(\sqrt{p_i}-\sqrt{p_k})^2+\Phi(j,m)$ minus $j\log(p_i/p_k)/2$. Sum once over oriented representatives of the edges. By conservation this last signed term is $\tfrac12\,d(\sum_i p_i\log p_i)/dt$. Its period average vanishes. This explains precisely why the existing large-deviation cost and the direct eigenvector argument in §11 agree. For a nonperiodic path the endpoint entropy survives.

## Suggested edits and limits of the search

1. After the planar value in §12, cite Grebenkov's normalized second moment and Table A.1 for both dimensions. Add Pedersen for the three-dimensional Stark convention.
2. Beside the boundary integral in §14, credit Frøhlich and coauthors for the boundary-propagation approach. Retain Mitra and coauthors for the short-time coefficient. Check the full 2008 paper before asserting equality of formulas.
3. Keep the graph citation. The half-log identity above gives a short bridge between the two proofs.

I searched public literature on restricted diffusion, gradient dephasing, quantum-dot polarizability, reciprocal eigenvalue inequalities and shape stability. I checked selected full texts and screened 50 OpenAlex citing records by title across three DOI searches. The zbMATH title and TheoremSearch queries had limited recall. A known reciprocal-gap preprint was missed by the theorem queries. This is a targeted review for discussion, with no exhaustive priority finding or independent certification of the draft's proofs.
