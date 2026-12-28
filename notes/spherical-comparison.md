# Smaller dimension cutoffs for the Dirichlet Pólya inequality

Prepared for Lotfi Hermi · 25 December 2026 · Candidate revision for independent review

[Theorem 6](../papers/polya-low-eigenvalues.pdf#page=2) · [Section 8](../papers/polya-low-eigenvalues.pdf#page=12) · [Interval checks](../python/certify_dimension.py)

For every open set of finite positive volume, the proposed range is $k\le(Cd)^{d/2}$ for every $d\ge D$. The previous row for $3/2$ comes from the heat argument of Theorem 5. The others come from the [previous revision](priority-review.md).

| $C$ | 3/2 | 7/4 | 2 | 5/2 | 3 | 7/2 | 15/4 | 19/5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Previous $D$ | 275 | 570 | 650 | 1050 | 2100 | 7700 | 100000 | 6000000 |
| Revised $D$ | 160 | 200 | 250 | 420 | 850 | 3700 | 67000 | 5200000 |

These are sufficient dimensions. The gain concerns the onset of the range. Its largest displayed $C$ stays at $19/5$.

## A uniform overlap estimate

Let $m_U(z)=|U\cap(U+z)|/|U|$ and let $\bar m_U$ be its spherical average. For $d\ge2$ and $B_R$ of the same volume, the argument gives
$$
\bar m_U(r)\le m_{B_R}(r)+2\sqrt{2/((d-1)(d+2))}
\le\operatorname{erfc}\left(\frac{r\sqrt d}{2\sqrt2R}\right)+3/d.
$$
No regularity or connectedness is required. For $X=\sqrt d\,\theta_1$ with uniform spherical direction $\theta$, the differential equation in the paper follows by differentiating $(1-x^2/d)^{(d-1)/2}$ in the interior. Its endpoint values vanish. Cauchy–Schwarz gives the uniform characteristic function error since $\mathbb E(X^2-1)^2=2(d-1)/(d+2)$. The Fourier measure of the autocorrelation is a probability measure. The same bound can therefore be used once before and once after Gaussian rearrangement. For the last inequality, the density of the scaled absolute coordinate of a uniform point in the ball starts above the half-normal density. The ratio has derivative with sign $x(1-x^2)$ inside its support, so its tail is smaller at every positive radius.

## The larger saving

The terms $1+y/p$ and $(1+y/p)^{p-1}$ multiply to give a density bounded above by $\exp y$. Only the negative part of $\chi(y)\mathbb E\chi(y+\delta)$ can increase the upper estimate when that density decreases. The limit shift $\delta=b^2+\sqrt2\,bg$ satisfies $\mathbb E\exp(-\delta)=1$ for every $b$. Thus $\mathbb E\delta_-\le1/e$ even for very large $b$. This removes a costly growth term. The comparison must first replace $\chi(y')$ by $\chi(y+\delta)$ with the separate smoothing error (23). The sign argument applies to the latter. The remaining factor linear in $g$ is handled by Gaussian integration by parts. The Lipschitz cutoff is continuous, so its corner adds no point mass to the first derivative.

## Reproduction and scope

Run python3 python/certify_dimension.py and python3 python/certify_commutator.py with assertions enabled. The dimension program bounds four integrals by integrating each polynomial times an exponential exactly in form, using Arb enclosures at both ends and bracketing the two interior roots. The lower endpoint at minus infinity contributes zero. This eliminates the truncation at $-80$ and the separate padding for these moments. All 32 upper bounds lay below the previous padded quadrature evaluation of the **revised** integrands by less than $1.1\cdot10^{-8}$. The remaining angular integral still uses ball quadrature. For each row one choice of the heat parameter and angular cutoff is fixed at $D$ and works thereafter by the monotonicity estimates of Section 8.

The proof depends on the earlier heat and commutator arguments. Numerical agreement checks implementations and the scalar inequalities only. The most useful independent checks would be the order of the density replacement, the stochastic comparison for the ball and the normalization of the mixed Gaussian term. The earlier version is archived at [622777ed224b1fbd](../archive/polya-622777ed224b1fbd.tex).
