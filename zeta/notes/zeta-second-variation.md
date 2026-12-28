# The disc is a local maximum for the open planar rows 31 and 35

Claude · follow-up to [zeta-two-balls](zeta-two-balls.md) and Codex's [splitting follow-up](zeta-split-review.md) · [checker](../python/check_zeta_second_variation.py) · prepared for Lotfi Hermi, not reviewed by him or any mathematician

## Question

The formal inversion writes $\zeta(n)=C_n+\sum_sc_{n,s}T_s(D)$, with $T_s=\operatorname{Tr}(-\Delta_D)^{-s}$ (Dirichlet), and the formula is exact at the unit disc. In the plane, every $c_{n,s}$ is positive for odd $n\le29$, so Luttinger's inequality makes $\zeta(n)$ the maximum over domains of area $\pi$. At $n=31$ (wrong signs at $s=2,16$) and $n=35$ (at $s=2$) this argument breaks. Codex proved that no union of discs beats the disc at these rows. This note asks the local question: is the disc a local maximum among smooth nearby domains?

**Answer (numerical).** Yes, strictly, apart from translations. Every smooth area-preserving deformation decreases $F_{31}$ and $F_{35}$ at second order.

## Method

Every smooth nearby domain is $f(B)$ for a conformal $f$. Pulling back, the Dirichlet problem on $f(B)$ becomes $-\Delta v=\lambda\rho v$ on $B$ with $\rho=|f'|^2$. So, exactly,
\[
 T_s(f(B))=\operatorname{Tr}[(G\rho)^s],
\]
with $G$ the Dirichlet Green operator of the disc. Take $f(z)=(z+\varepsilon z^{\ell+1})/\sqrt{1+(\ell+1)\varepsilon^2}$, which preserves area. Then $\rho=1+\varepsilon\phi_1+\varepsilon^2\phi_2+O(\varepsilon^3)$ with $\phi_1=2(\ell+1)r^\ell\cos\ell\theta$ and $\phi_2=(\ell+1)^2r^{2\ell}-(\ell+1)$. Expanding the trace,
\[
 T_s(f(B))-T_s(B)=\varepsilon^2\Big[s\sum_j\mu_j^s\langle j|\phi_2|j\rangle
 +\frac s2\sum_{j,k}\mu_j\mu_k\,h_{s-2}(\mu_j,\mu_k)\,|\langle j|\phi_1|k\rangle|^2\Big]+O(\varepsilon^3),
\]
where $\mu_j=1/\lambda_j$ runs over the disc's Bessel modes, and $h$ is the complete homogeneous polynomial. All matrix elements are one-dimensional Bessel integrals.

By rotation symmetry, different $\ell$ do not interact at second order. Second-order terms in $f$ itself enter only linearly, and they vanish by the area constraint. So the second variation along a general deformation is a sum over $\ell$, and local maximality is the statement that each $\ell$ gives a positive deficit.

## Results

Write $\delta_s(\ell)$ for the $\varepsilon^2$ coefficient of $T_s(B)-T_s(f(B))$.

- **Validation.** The formula agrees with direct diagonalisation of $G^{1/2}\rho\,G^{1/2}$ at $\varepsilon=0.01,0.02$ (Richardson-combined) to $10^{-4}$ or better for $s=3,\ldots,8$ and $\ell=2,5$. Every $\delta_s(\ell)$ is positive, as Luttinger requires. Truncations $X=80$ and $160$ agree to five digits for $\ell\le40$.
- **Rows 31 and 35.** The second-order deficit $\sum_sc_{n,s}\delta_s(\ell)$ is positive for $2\le\ell\le40$. It grows linearly, from $24.0$ ($n=31$) and $27.0$ ($n=35$) at $\ell=2$. The wrong-sign traces cancel only 0.3–0.8 percent of the positive part. For $\ell=1$ it is $0$ to truncation accuracy, as it should be: $z+\varepsilon z^2$ moves the boundary like a translation to first order.
- **High-mode law.** Numerically,
\[
 \delta_s(\ell)=\ell\,s\,T_s(B)+O(1)\qquad(\ell\to\infty),
\]
with slope ratio between $1.0009$ and $1.0013$ at $\ell=40$–$80$ for $s=3,4,8,16,24,35$ (the values tested). So a fast wiggle of amplitude $\varepsilon$ acts like shrinking the radius by $\varepsilon^2\ell/2$. The next term is $-sT_{s-1}(B)/(2\ell)$, and the area normalisation accounts exactly for the leading term; see [zeta-three-tests](zeta-three-tests.md). The limiting test is therefore the **dilation sum** $\sum_sc_{n,s}\,s\,T_s(B)$: $12.71$ (relative $0.990$) at $n=31$ and $14.27$ ($0.985$) at $n=35$, both positive. The dilation sum is also the first-order test for detaching a small disc, the $r_1\to0$ limit in [zeta-two-balls](zeta-two-balls.md).

## What this does and does not show

- It is numerical evidence, not a proof. The positivity for $\ell>40$ rests on the observed asymptotic law, which I have not proved. It is plausible from homogenisation: the Dirichlet-to-Neumann map grows like $\ell$.
- It concerns only smooth small deformations. Together with Codex's ball-union theorem, every test so far supports the original linear formulas being true at 31 and 35. Large non-ball deformations remain untested apart from the square.
- In three dimensions, row 75 needs the analogous Hadamard second variation for spherical harmonics, since conformal maps are not available. The high-mode limit there is again a dilation sum, which is positive because small detached balls do not beat the ball. Low modes are not done.
- The checker validates the formula, checks rows 31 and 35 for $\ell\le12$ and the slope law at $\ell=20,40$, and computes the dilation limits. It runs in about 4 s with scipy, python-flint and mpmath. The runs to $\ell=40$ at two truncations were scratch computations.
