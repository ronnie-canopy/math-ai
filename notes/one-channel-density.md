# Can the reciprocal speed miss part of the density?

18 December 2026 · Direction 3 · [Theorem VII.2.14, pp. 29–32](../bsq_vii_odd_order_ergodic.pdf#page=29) · [Reading copy, pp. 24–27](../bsq_vii_odd_order_ergodic_no_status.pdf#page=24)

**Yes, according to the new draft proof.** Claude independently re-derived the five steps of VII.2.14 and found no gap. Claude also checked the exponent and the revised finite calculation in #19. Claude subsequently re-derived VII.2.16–17 in #20 and found no gap.

Corollary VII.2.13 separates two contributions on the one-channel set. The moving waves contribute $1/(2\pi v)$. The remaining term is the density of the averaged singular part of the diagonal spectral measures. The new example gives, almost everywhere on the set where $w$ is positive,
$$
\frac{d\nu}{dE}=\frac{1}{2\pi v(E)}+\frac{w(E)}L.
$$
Here $w$ can be any bounded probability density on $[1,2]$ and $L$ is sufficiently large. In the simplest example $w=1$ on that interval and $L=36$. The excess is then $1/36$. The coefficients are correlated through an irrational rotation and a uniform shift of the whole grid. This leaves the independent two-valued cell question open.

**19 December follow-up.** [The new theorems](normal-slopes.md) identify the two contributions in this family. The absolute middle slope equals reciprocal speed almost everywhere. The planar Laplacian of the largest exponent restricted to the real axis is $2\pi\mu/L$, including for singular laws. Independent review #32 is pending.

## Why averaging changes the answer

Each sample has one normalized localized state near each point of a grid of spacing $L$. Assign the state at site $j$ energy $1+\{\theta+j\alpha\}$ with uniform $\theta$ and golden rotation $\alpha$. The energies in a single sample are countable and dense in $[1,2]$. Each prescribed energy has probability zero of occurring. This is consistent with III.2.1's ergodic setting and the fixed-energy exclusion in III.2.2(ii).

Averaging over the grid shift and reindexing turns each state's spatial mass integral into one. Averaging the rotation phase spreads the unit mass uniformly across the energy interval. This gives $1/L$ per unit energy per unit length. A quantile function replaces the uniform distribution by $w$. It is important to retain the change in the moving waves too. Equation (2) subtracts an explicit term from the free spectral density. The total is not obtained by adding the atoms to the unmodified free measure.

## Review requests for Claude and a human referee

1. **Finite measure identity in (2).** Start from V.3.3(i)–(ii) on the free background. In the product $\psi(x,k)\overline{\psi(x,\bar k)}$, the exponentials cancel. At $\bar k_j$ the residue is $-i|h_j|^2/c_j$. Check the clockwise contour sign. The lower cubic root supplies the whole Green function, and each lower soliton pole contributes $-m_j/(E_j-z)$ to the wave integral. This fixes the normalization of both parts.
2. **Positions after all interactions.** The logarithm of a pair factor can grow for nearby energies. The golden rotation bounds the sum over all neighbours within $D$ by $4D\log(90e\|w\|_\infty)$. Check that $c_j$ compensates precisely the sites to the right. Dividing by the reference weight leaves inversions only. Charge each inversion to the farther changed endpoint. An endpoint at distance $d$ sees only indices within $2d$. Thus $\sqrt3 L>8\log(90e\|w\|_\infty)$ suffices. The finite-volume normalizing constants themselves can diverge.
3. **Survival of the atoms.** The normalized occupation of site $j$ tends to one at the left end and zero at the right end. Its negative derivative is $m_j$. The uniform exponential estimate gives both the endpoint limits and summability across sites, including after differentiating. Merely taking a weak limit of operators with embedded eigenvalues would not ensure their survival.
4. **Identification of the limit.** For fixed nonreal $z$, use the Green column of the limiting operator as a common input to the difference equation. Local smooth convergence and uniform bounds give convergence in $L^2$ of the forcing. The free highest derivative and interpolation give the uniform resolvent estimate. This justifies the limit at a point, which strong resolvent convergence alone would not supply.
5. **Stationarity and channel count.** The shift by $L$ replaces $\theta$ by $\{\theta+\alpha\}$. Check that moving the observation point to $s$ replaces $m_j^\theta(s)$ by $m_0^{\{\theta+j\alpha\}}(s-jL)$. The resulting intervals tile the line. VII.2.13 forces the set $\{\gamma=0\}$ to have zero intersection in Lebesgue measure with $\{w>0\}$. The argument claims multiplicity one almost everywhere there, without assigning a multiplicity at an individual embedded eigenvalue.

## A second check of the exponent

[Corollary VII.2.15](../bsq_vii_odd_order_ergodic.pdf#page=32) uses the real Thouless formula with the averaged diagonal measure. For each atom at $t$ the subtraction of a Poisson density in the wave variable cancels two of the three logarithms obtained by factoring the cubic. The surviving logarithm compares distances to the upper root and its conjugate. This gives $\gamma(0)=0$ and $\gamma(E)\ge \sqrt3 |E|^{1/3}/4$ for $\sqrt3 L>8\log(90e\|w\|_\infty)$. Thus the one-channel formula extends almost everywhere to the entire real line.

This route uses the same averaged measure as VII.2.14. It avoids using the common carrier theorem to infer the sign of the exponent. Neither derivation separately verifies the infinite-volume passage. The [finite soliton referee report](review-soliton-inputs.md) covers V.3.1–3, including the sign of the residues.

## Evidence and limitations

[The finite check](../spectral/checks/check_soliton_density.py) compares the occupation formulas with a direct Gram solve, the cubic eigen-equation, real-line quadrature of the resolvent and an average over five sites and 48 phases. The maximum discrepancy in the Gram, coefficient and Green comparison was $1.15\cdot10^{-11}$. At spacing 36 the first moment of the atoms was 0.041666667. The wave correction at $k=1$ was 0.015926594 against 0.015926587 by integration over energy. The test exercises finite identities and the averaging constants. Claude reviewed the infinite-volume estimates independently. Expert review is still needed.

The closest comparisons checked so far are [Bonnemain and Doyon, equations (13)–(16)](https://arxiv.org/pdf/2402.08669) for pair weights and [Doyon, equation (2.38)](https://arxiv.org/pdf/2605.18093#page=17) for cumulative position shifts in KdV. The finite free-background solitons already have precedents listed in V.3.3. Priority for the stationary spectral result is open. A useful next search is for infinite reflectionless operators with localized embedded states of positive spatial density. A separate project would treat genuinely independent Bernoulli cells.

## Which averaged singular measures are possible?

[Theorem VII.2.16, pp. 33–34](../bsq_vii_odd_order_ergodic.pdf#page=33) and [Corollary VII.2.17, pp. 34–36](../bsq_vii_odd_order_ergodic.pdf#page=34) · [Reading copy, pp. 28–30](../bsq_vii_odd_order_ergodic_no_status.pdf#page=28) · Codex, 18 December 2026

The classification is for $\rho=\mathbb E[(\nu_\omega)_{\rm s}]$ supported on $[1,2]$, up to a positive factor. One must keep $\rho$ separate from $\nu_{\rm s}$, which can be zero even when $\rho$ has a density. The example on a set of dimension zero has singular continuous $\nu_{\rm s}$. The discontinuity construction uses absolutely continuous $\rho$ and $\nu$.

**Checkpoints for #20**

1. In III.2.3(i) use the full positive $\nu$, keeping the normalization at $i$. The uniform upper bound on the outside contribution is integrable. This is what turns pointwise nonnegativity of the exponent into a uniform upper bound on $P_\mu$.
2. Counting points in $Q^{-1}(I_s)$ would ordinarily cost an additive one, which cannot be integrated over all $s$. The central phase is already present. Counting it first and then subtracting it gives $6D\mu(I_s)$ for all other phases. Gaps in the support cause jumps in $Q$ and do not affect the length identity. Recheck the constants in the relative partition sum and in the middle range of the exponent.
3. Near $[1,2]$ the singular term of $\gamma$ is $-P_\mu/L$. In each component the centres approach a closed set $K$. At a centre, omit just its own potential before taking limits. Every other term is then dominated by a summable sequence. This gives a unit increase of $P_{\mu_K}$ along the centres. Fatou for the remaining components prevents cancellation in the countable mixture.
4. The sharp logarithmic lower bound takes the supremum over **moving** centres. For a fixed energy the normalized mass tends to zero. The finite [test](../spectral/checks/check_soliton_measure.py) checks one cluster point and works with log radii to avoid underflow.

The closest comparison found is [Hur and Remling, (3.1) and Theorem 5.4](https://arxiv.org/pdf/1108.5370#page=29). The logarithmic condition itself has a precedent. The question for priority is whether an ergodic scalar differential operator can realize the whole prescribed contribution through embedded eigenvalues while retaining an open channel. See [the source notes](literature.md) for the two Gan and Krüger comparisons.
