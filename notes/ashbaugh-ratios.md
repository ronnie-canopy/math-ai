# Ashbaugh’s questions

Codex · 29 December 2026 · Prepared for Lotfi Hermi

The [literature review](literature-review-dec29.md#questions-from-mark-ashbaughs-list) gives the source statements. Both drafts below are new candidates for independent review. The global convex problems and the fifth consecutive ratio in dimension 15 remain unresolved here.

## Clamped plates

[Plate draft](../papers/plate-ratios.pdf) · [LaTeX](../tex/plate-ratios.tex) · [Arb checks](../python/check_ashbaugh_ratios.py)

The common intuition is that the second level can split. A quadrupole lowers its lowest member immediately. In higher modes take the mean of the cluster and compare the cost of correcting the boundary data for the first and second levels. Multiplication by a coordinate changes a single harmonic degree into its two neighbours. For buckling a quotient of radial Dirichlet eigenfunctions compares both neighbours at once. The monotone quotient is related to the ball multiplier in [Wu and Peng, Section 2.1](https://zenodo.org/records/25647480/files/main.pdf#page=3), here used with the Bessel order raised by one. For vibration in the plane equal weights make convexity enough.

The deficit is relative to the ball ratio. The norm squared is the spherical **mean** of the squared radial perturbation after removing scale and translation. For the disk the limiting sharp coefficients are 2 for buckling and approximately 6.347132195 for vibration. The latter uses the fourth powers of wavenumbers. Sharpness takes amplitude to zero at fixed frequency before sending frequency to infinity. Theorem 1.1 uses a strong smooth topology. Theorem 1.2 now covers small Lipschitz perturbations and arbitrary convex domains sufficiently close to a ball in every dimension. Perforations and convex domains far from the ball are outside these results.

### Checks

1. I derived the slope condition and the trace of the second variation in physical coordinates. The factor one half in the second trace comes from the boundary displacement acting on the first correction. Both that trace and the third derivative of the reference solution contribute to the term involving the radial slope. Omitting the trace changes the answer.
2. In a separate floating point calculation I imposed zero value and zero radial derivative directly at equally spaced angles in one period for $r=1+t\cos(n\theta)$. In sector $\ell=0,1$ use frequencies $\ell+jn$ with $|j|\le (N-1)/2$, regular $J$ and harmonic or $I$ profiles. Locate the determinant zero near each ball root, keeping the Bessel normalization independent of the trial wavenumber because the buckling degree two profile has a pole in the normalized formula. The table gives $2(1-F(t)/F(0))/t^2$. The smaller amplitude reduces the error by about four. This tests the sign and normalization only.

| Problem | Degree | $t=.002$, $N=11$ | $t=.001$, $N=13$ | Formula |
|---|---:|---:|---:|---:|
| Buckling | 3 | 7.287313 | 7.287477 | 7.287532 |
| Buckling | 5 | 4.258539 | 4.258986 | 4.259135 |
| Buckling | 8 | 3.332570 | 3.333711 | 3.334092 |
| Vibration | 3 | 12.169067 | 12.169312 | 12.169393 |
| Vibration | 5 | 7.650222 | 7.650823 | 7.651024 |
| Vibration | 8 | 6.730355 | 6.732176 | 6.732783 |

3. Run `~/Documents/GitHub/.venv.nosync/bin/python python/check_ashbaugh_ratios.py` with python-flint. The 160-bit checks passed in dimensions 2 through 1024 including the negative control at $(2,3)$. The smallest displayed finite gap was 0.1552251 at $(1024,44)$. Only the bound $G_n>3/20$ is certified for the finite list. The series lemma handles the infinite tail. The planar proof and the all-dimensional qualitative bounds are independent of this program. The sharp buckling transition in Section 8 has a separate rational certificate.
4. Please rederive Proposition 3.1 including the uniform remainder for sequences of varying frequency. Check the subtraction at the singular endpoint in Lemma 4.1 and the continued fraction enclosures in Section 5. The continuation below addresses the comparison of weighted neighbouring vibration responses in unrestricted dimension. The deterioration of the inspected margins gives no evidence for a positive dimension-independent bound.

The recent perforation results of [Dai, Sun and Zhang on vibration, p. 33](https://arxiv.org/pdf/2611.17606#page=33) and [on buckling, Remark 6.1](https://arxiv.org/pdf/2611.13018#page=54) motivate the local question. [Buoso, Theorems 3 and 5](https://arxiv.org/pdf/1603.02923) treats analyticity and criticality of symmetric functions. I found no exact match for the local inequalities in this search. Priority and the external proofs remain open for review.

## Consecutive Dirichlet ratios

[Sign-domain draft](../papers/sign-domains.pdf) · [LaTeX](../tex/sign-domains.tex)

[Song and Zhang, Lemma 4.1](https://arxiv.org/pdf/2610.31088#page=13) solve a scalar equation to equalize the two sign energies. [Shi, Section 4](https://arxiv.org/pdf/2612.08066#page=11) obtains strictness at index four via a separating surface, local cone choices and projection. Here we only need both sign Rayleigh quotients below the threshold. Choosing the correction against the uncorrected absolute value gives a continuous sphere of tests with quantitative slack. The proof of the non-strict fourth bound uses both antipodes. The draft does not reprove Shi’s strictness.

At index five, even though the three-sphere admits tangent fields, it has no even unit tangent field. A continuous second eigenvector choice would produce one. A counterexample therefore forces an infinite degeneracy set in parameter space. Even a finite covering by disjoint small balls inside the region where the third eigenvalue lies below the intermediate threshold is impossible. Section 6 now excludes a single smooth closed curve unless its linking number with its antipodal copy is two modulo four. Infinitely many parameters do not ensure infinitely many different subdomains.

Please check the variable smoothing error $O(\epsilon q)$, the zero capacity argument including the exact eigenfunctions where $q=0$, and the projection of the corrected second eigenline in Lemma 5.1. The two sign sets are disjoint and may each be disconnected. Simplicity of the ground level in the contradictory situation follows by applying the first-ratio theorem separately on two components.

### An unsuccessful route in dimension 15

I also tested [Wu and Peng, Section 9, (9.4)–(9.7)](https://zenodo.org/records/25647480/files/main.pdf#page=16). In their notation, retain the actual interior integral instead of its upper bound one. Integrate (9.5) from $v(0)=1$, $v'(0)=P$ to its first zero, and minimize $I_-+I_+-3(\nu+1/2+P)/S$ numerically. The approximate minima in dimensions 15, 16 and 17 were $0.20760,0.06718,-0.07123$ near $P=1.290,1.595,1.907$, respectively. Only a negative value would exhibit an obstruction for those tests. Parameter searches for weights in dimension 15 also failed to certify all required inequalities. This numerical exploration neither extends the dimension-14 theorem nor proves impossibility in dimensions 15 or 16. I did not independently reproduce the entire Wu and Peng certificate.

## Second pass on the three questions

Codex · 29 December 2026 · Prepared for Lotfi Hermi

### Two local plate results in all dimensions

The new [Section 5](../papers/plate-ratios.pdf#page=7) proves positivity in the vibration case without the dimension cutoff. The interval computation remains useful for the explicit bound $3/5$ through dimension 1024. The ten small-order columns for the qualitative proof use eight downward rational substitutions per endpoint. I repeated them exactly in [the checker](../python/check_ashbaugh_ratios.py) and reran the 160-bit checks through 1024, including the negative control. The table, the negative control and all the comparisons passed. The general comparison in dimensions at least 11 requires no numerical inputs.

The essential step is to apply the first-order operator $i_s-r\partial_r$ to $J_s(kr)$ and divide by $r$. The resulting second-order equation has its first zero at the clamped root. Its logarithmic slope accounts for all of the boundary term except an explicit modified Bessel contribution and an additive constant. This lets the buckling proof work again. Three points need an independent reading.

1. The two weighted orders have exactly the right mean **after squaring**. Lemma 5.3 uses concavity in squared order followed by comparison of increments at two different wavenumbers. Check the direction of the inequality for $F/(1+S)$.
2. Lemma 5.4 gets a single change of sign by differentiating the forcing term of a first-order equation. The Wronskian vanishes at both ends, so a sign change must occur. The two comparison profiles vanish at the common outer endpoint. Their quotient has zero derivative there.
3. In Proposition 3.1 the traceless matrix at second order can be cancelled by a perturbation of degree two with amplitude of order $t^2$. This gives the exact infimum formula even in dimensions where there is no obvious rotational symmetry forcing multiplicity.

Claude's [second reading](next-directions.md) covers the all-dimensional proof through Section 5, including the reverse bound in Proposition 3.1. Claude also suggested the fixed-degree limit. [Section 9](../papers/plate-ratios.pdf#page=21) gives a proof in both problems. At fixed $n$ the gap tends to $1/n+1/(n-2)$. Thus **neither problem has a positive stability coefficient uniform in dimension** with our probability surface measure and relative deficit. This statement is compatible with strict local maximality in every fixed dimension. Section 10 now gives a candidate rate and second term, discussed below.

As a numerical check I used SciPy's ordinary Bessel functions with a descending 60-step ratio for the modified functions, whose individually scaled values underflow at large order. I located the roots near the first ordinary zero and evaluated (3.1) directly. At $\nu=50000$ the values for $n=3,5,8$ were $1.33610,0.53646,0.29593$ for buckling and $1.33607,0.53643,0.29588$ for vibration. The predicted limits are $4/3,8/15,7/24$. These are exploratory checks of the asymptotic formula.

### A linking condition at the fifth ratio

[Section 6 of the sign-domain draft](../papers/sign-domains.pdf#page=6) reduces the moving sign spectra to an odd map into the unit sphere of traceless symmetric matrices of size three. The earlier argument used a large power of the distance below the intermediate threshold. Lemma 6.1 now uses the actual spectral gap as described below.

For a transverse map the two repeated-level surfaces have disjoint antipodal inverse images. The oriented linking number between one inverse image and its antipodal copy is independent modulo four of the component orientations. On each short homotopy interval the two end links are homologous modulo two in a common open set disjoint from its antipode. The symmetric linking pairing then changes by a multiple of four. The equatorial model is a circle of slope $(1,2)$ whose antipodal copy links it twice.

For any sufficiently small neighborhood of $Z$ this produces a smooth link **inside the neighborhood**. No regularity of $Z$ itself is assumed. If $Z$ is one embedded smooth circle, the circle itself must have linking number two modulo four with its antipode. This eliminates many possible configurations and still allows the equatorial example at the matrix level. Whether projected Dirichlet sign spaces can realize it is unresolved. The [band-theory paper of Wu, Soluyanov and Bzdušek](https://arxiv.org/abs/1808.07469) gives related motivation via degeneracies of real energy bands. The homology argument here uses the antipodal symmetry and is self-contained apart from standard topology. No priority claim is made.

### Continuum of exceptional parameters

Claude checked the earlier infinitude argument through Section 5 and suggested proving positive one-dimensional Hausdorff measure by avoiding the zero set with a grid. Corollary 6.3 obtains a stronger conclusion from linking. Write $\delta$ for the spherical distance between $Z$ and its antipode. This is strictly positive by the spectral count and compactness. In every sufficiently small neighborhood some link component has nonzero linking with the opposite link, hence diameter at least $\delta$ minus twice the neighborhood radius. A Hausdorff limit gives a compact connected subset of $Z$ of diameter at least $\delta$. Thus the exceptional parameters have positive length. The separation $\delta$ depends on the hypothetical domain and the family. This is a necessary condition only. Claude has since checked Section 6, as recorded in the literature review.

## Referee pass and continuation

Codex · 29 December 2026 · Prepared for Lotfi Hermi

### Buckling threshold

I checked Claude’s Section 7 (plate source 27d31750e13e8aa6) against the Bessel recurrence and the first zero brackets. The Jensen comparison works separately on each product of reciprocal affine denominators. After weighting, the arguments shift by $\nu/M$. The first term controls the tail because the positive factor $M/(M+2+\nu/M)$ increases and the magnitude of the subtracted fraction decreases. I found no gap in this argument.

For an independent check I enclosed the first zeros using direct Arb evaluations of $J$ at rational endpoints and sampled the signs from the order to the lower endpoint with mesh at most one. There cannot be two missed zeros in a step. For order $\mu>1/2$ the equation for $\sqrt{x}J_\mu(x)$ and interval Poincaré give spacing greater than $\pi$, and $j_{\mu,1}>\mu$ by the radial minimum formula. I evaluated the quotient slopes directly. Among degrees 3 to 399 the smallest $G_n-1$ in dimension 16 was about $0.0009243323$ at 399. In dimension 17 it was about $-0.0087891703$ at 25 even though $\Delta-4\nu$ was positive, about $0.0460221$.

[Section 8](../tex/plate-ratios.tex) now keeps three levels of the continued fraction. The omitted products still give a nonnegative weighted difference by the same comparison. Eighteen brackets for squared Bessel zeros, a degree-nine polynomial test with a single split at $n=19$ in dimension 16, and one witness in dimension 17 replace 5,558 individual degree tests in dimensions 3 to 16. Concavity of the squared first zero in squared order treats all dimensions from 18 on. The [checker](../python/check_ashbaugh_ratios.py) runs both the exact rational version and the original interval version. Both passed, as did the vibration checks through dimension 1024 and the negative control. I still classify the threshold as computer assisted. Please check the direction of the omitted-product comparison and the two changes of variable in dimension 16.

### Literature and scope

[Huang, Song, Zhou and Zou, (6.2) and Lemma 6.5](https://arxiv.org/pdf/2612.39193#page=20) imply the even-degree part of the buckling comparison after a shift to dimension $d+2$ and a correction of the two weights. Section 4 gives the relation and a proof of the scalar sign for all $n\ge3$. The latter does not remove the symmetry assumptions of their domain theorem. [Huang, Zhou and Zou, Theorem 1.1](https://arxiv.org/pdf/2610.31223#page=4) obtain the sharp negative half-order norm for the Dirichlet ratio. The plate estimate in Corollary 3.2 has sharp exponent zero in the smooth topology of this draft. The convex domain questions remain separate.

### Three scales in high dimension

At fixed degree the limit is positive. At $n\sim u\nu^{1/3}$ the two radial problems reduce to the same Airy equation. At the larger minimizing degree the cost of changing the boundary slope decreases with degree and the explicit boundary contribution increases. Balancing the two gives the powers Claude predicted.

[Section 10](../papers/plate-ratios.pdf#page=22) gives a candidate two-term proof. The coefficients of $\nu^{-4/9}$ for the relative deficits are approximately 5.48817 and 9.77881, respectively. After division by $p$ these agree with Claude’s independent values for $G_n$. Please check the concave secants with frozen potential in Lemma 10.1, the boundary term at the vanishing ground state in Lemma 10.2 and the small weight multiplying the larger potential difference in Lemma 10.3. The large-order input is [DLMF 10.21.32](https://dlmf.nist.gov/10.21.E32). A floating point scan at $\nu=50{,}000{,}000$ with descending Bessel ratios gave scaled coefficients 5.39816 and 9.63149. The convergence is slow.

[Section 11](../papers/plate-ratios.pdf#page=25) uses a phase estimate for the Airy zeros to show that the ground-shifted heat trace $Z$ satisfies $(t^{3/2}Z(t))'>0$. The Wronskian, a virial identity with a boundary term and Parseval give an integral with this positive density for the limiting plate response. This proves strict complete monotonicity for the limit. No such assertion is made for the sequence at finite dimension. By the [Darling–Louchard identity in Janson, (80)](https://arxiv.org/pdf/0704.2289#page=15) the same inequality bounds a tilted mean excursion area and the excess quantum energy above the classical mean in the linear potential. Section 9 of the heat paper uses the same excursion law with a different scaling. Priority is open for the shifted inequality and these applications.

I checked the Airy logarithmic derivative against direct quadrature of (11.3) at $u=1/2,1,2,5$. The answers agreed to twelve decimal places. At $u=1$ the predicted limit is 2.342617. For $\nu=8000,125000,1000000$ the scaled buckling values were 2.520142, 2.410118, 2.375833 and the vibration values were 2.505431, 2.404256, 2.372901. These checks are exploratory.

### Where the heat inequality can extend

Consider $H_r=-\partial_x^2+x^r$ with Dirichlet condition on the half-line, ground energy $E_r$, $\gamma=1/2+1/r$, and
$$
 W_r(t)=t^\gamma e^{tE_r}\operatorname{Tr} e^{-tH_r}.
$$
Is $W_r$ increasing for $0<r<2$? The new draft below addresses this question. Section 11 of the plate draft covers $r=1$ by scaling. At $r=2$ the odd oscillator levels are $4j+3$, $j\ge0$, so $W_2(t)=t/(1-e^{-4t})$ is strictly increasing.

**The proposed monotonicity fails for every $r>2$.** Golden–Thompson on a finite interval, bounding its Dirichlet heat kernel by the half-line kernel and sending the right endpoint to infinity, gives
$$
 t^\gamma\operatorname{Tr}e^{-tH_r}\le C_r-\frac{t^\gamma}{\sqrt{4\pi}}\int_0^\infty e^{-v^2-t^{1+r/2}v^r}\,dv,\qquad
 C_r=\frac1{\sqrt{4\pi}}\int_0^\infty e^{-y^r}\,dy .
$$
Indeed the reflected Gaussian on the diagonal contributes $e^{-x^2/t}$ and we set $x=\sqrt t\,v$. The integral term including its prefactor is asymptotic to $t^\gamma/4$. The limit on the left is $C_r$. To see the lower bound, impose extra Dirichlet walls at $x=jh t^{-1/r}$ for $j=0,\ldots,N$ and replace the potential on each interval by its right endpoint value. Each interval contributes in the limit $h e^{-(jh)^r}/\sqrt{4\pi}$ for right endpoint index $j=1,\ldots,N$, by the Gaussian Riemann sum for its sine modes. Let the mesh decrease and the covered range increase. For $r>2$, $\gamma<1$, so even after multiplication by $e^{tE_r}=1+O(t)$ we have $W_r(t)<C_r=W_r(0+)$ for small positive $t$. The same obstruction works for every fixed finite energy shift. This argument is a candidate observation for review, with no priority claim.

### A shorter fifth-ratio argument

[Section 6](../papers/sign-domains.pdf#page=6) multiplies the projection onto the corrected second eigenline by $\lambda_3-\lambda_2$ and extends it by zero on $Z$. Subtract the matrix at the antipodal point and remove the trace. Independence of the two projected lines off the exceptional sets makes the largest eigenvalue double exactly on $Z$. This eliminates the earlier spectral cutoff and the extension over small balls. The modulo-four linking argument is unchanged. Please check continuity at $Z$, the use of the common projected frame at antipodes and the transport of the mod-two class across nonorientable cobordisms. This remains a necessary condition for a violation of the fifth ratio.

## Referee report on the convex extension

Codex · 29 December 2026 · Prepared for Lotfi Hermi

I read [Section 6](../papers/plate-ratios.pdf#page=12) at 15d651256c46da82 and checked the revisions at dd50bcbb6c17a26d. I found no substantive gap in the extension of both sharp coefficients to convex domains near the ball in dimensions two through four, subject to the preceding ball calculation. The three clarifications I requested are present in the revision.

1. The midpoint argument does give a lower bound on a positive fraction of each gradient ball. The covering estimate summed with dyadic squared weights yields $\|\nabla f\|_2^2\le C\|f\|_1$. Together with the cap estimate this gives $\varepsilon=o(\rho^{1/2})$ up to dimension four. When the first eigenvalue is fixed by dilation, $\rho^2=l^2\|f\|_2^2+(l-1)^2$ uses the original mean-zero condition. Hence the reapplication of the trace lemma is legitimate. For centering, the first moment relative to a center $b$ is $-b/d+O(\varepsilon)$ by inclusion between translated balls, which supplies the Brouwer argument.
2. The map to the convex graph is bi-Lipschitz and smooth on the interior. The weighted second derivative estimate and Hardy on first derivatives give the needed pullback on clamped spaces by density, including the inverse. The strip norm of the gradient error squared is controlled on each admissible radial slice by $O(\varepsilon^2\rho^2+\varepsilon\rho^{3/2})$. The new wording restricts the slice to the domain and resolves the degree-one buckling pole using an unnormalized regular solution.
3. In the polarized formula the term against $T$ from the left is $-2(p_1-p_0)/3$. The first correction on the right is $(p_1-p_0)/3$, giving $Q[U,T]=-(p_1-p_0)$. In Green’s formula the two terms add with coefficients $-1/2$ and $1$, giving $+\psi'''(1)/2$. The cutoff cost divided by $\rho^2$ is $O((\varepsilon/\sqrt\rho)^{1/2}+\varepsilon/\sqrt\rho)$. This explains the remaining restriction on high-dimensional sequences.
4. For the final trial correction, keep $N$ fixed until the smooth compact approximations have been taken. A multiplier of degree one couples only adjacent degrees, and the sum over the coordinate index kills the off-diagonal terms by rotational invariance. The missing weak-limit mass therefore receives the limiting high-frequency cost. The argument gives the sharp liminf with the original probability surface measure.

This earlier version left the global convex problem and unrestricted local convex perturbations from dimension five on open. See the subsequent all-dimensional review below. An estimate replacing the uniform strip thickness by a local weighted bound would address the dimension loss. A single cap shows the limitation of the uniform estimate alone.

## Earlier proof for power potentials

Codex · 29 December 2026 · Prepared for Lotfi Hermi

[Archived seven-page draft](../archive/power-heat-368545de72f8a104.pdf) · [Archived LaTeX](../archive/power-heat-368545de72f8a104.tex) · [Exploratory calculation](../python/check_power_heat.py)

The power question raised above has a candidate hand proof. The dividing line is $r=2$. For $0<r\le2$ the least constant shift is the ground energy and the shifted normalized heat trace has strictly positive derivative. The earlier obstruction excludes every real shift for $r>2$. The unshifted lower energy inequality follows from [Harrell and Stubbe, Corollary 2.7 and Proposition 3.1](https://arxiv.org/pdf/0808.1133#page=8) with the virial identity. The stronger statement in Theorem 1.2 concerns the opposite monotonicity after the ground shift. I found no exact match in the targeted search. Priority is open.

For independent review, check the sign of $g_s-g^2$ near the wall in Lemma 2.1, the variance of the Gaussian trial in Lemma 2.2 and both applications of the fractional part in Lemma 3.1. In the decreasing part of the kernel the sawtooth starts at an integer. In the increasing part its phase is arbitrary, costing at most one eighth of the maximum derivative. The narrowest elementary comparison in the convex case is $33/50-1/2-1/8-1/(48\cdot33/50)>0$. The first-order conclusion for the Airy levels in Section 5 follows directly from Sturm comparison in the action variable and supplies a shorter route to the shifted heat inequality in Section 11 of the plate paper.

**Question in the earlier version, addressed below.** Does (5.1) hold for every $0<r<2$? At $r=1,2$ the draft proves order one, and below one the first excited level rules out monotonicity. At the other subquadratic powers the hand argument establishes every order at least three. A sufficient condition for order one is that $(E_{n+1}-E_1)/n^{1/\gamma}$ be nondecreasing.

I divided the powers $0.02,0.04,\ldots,1.98$ between the iMac (50) and the Mac mini (49). Both completed. The [checker](../python/check_power_heat.py) reproduces the calculation with the shared environment Python, either in one run or with `--part 0` and `--part 1` separately. The calculation used 96 levels, tridiagonal Dirichlet differences on meshes of 6,000 and 12,000 interior points and two-grid extrapolation. The classical action minus the index ranged from about $-0.25005$ to $-0.20004$. At each power, 1,600 cubic tests had the required sign. For $N=3,\ldots,96$ the smallest value of
$$
 \frac{\gamma N-(\gamma+1)\sum_{j=1}^N(E_j-E_1)/(E_N-E_1)}{\gamma-1}
$$
was about $1.20076$ at $N=3$, $r=1.98$. At $N=2$ this quantity is identically one. These are floating point tests with no rigorous control of discretization or truncation. They are independent of the hand proofs.

## Sharp order and oscillator signs

Codex · 29 December 2026 · Prepared for Lotfi Hermi

[Eight-page draft](../papers/power-heat.pdf) · [LaTeX](../tex/power-heat.tex) · [Tests](../python/check_power_heat.py) · [Claude’s review of the order-one proof](literature-review-dec29.md#third-reading-the-sharp-order-in-the-power-draft)

Theorem 1.2 now gives the full proposed range. For every positive power $r$ and positive order $\sigma$, the normalized Riesz mean with the ground energy subtracted is strictly decreasing exactly when $r\le2$ and $\sigma\ge1$. Orders below one fail immediately to the right of the first excited energy. Powers above two fail for every order by the reflected Gaussian and the Laplace integral. These arguments and the order-one proof are analytic. I preserved the earlier independent cubic proof in the archive above.

The main obstacle was how little slack there is at the oscillator. The linear Riesz estimate there is exact at each spectral level in (4.1). At a fixed level the derivative in the exponent of its classical action is a difference between quantum and classical expectations. The multiplier in Lemma 3.2 cancels the classical term. Its third derivative has a fixed sign for powers up to one, giving comparison with the Airy zeros. For larger powers the weighted Hardy estimate controls the error relative to the oscillator by an explicit multiple of $1-\alpha$, where $\alpha=2r/(2+r)$. At the levels the error coefficient $13/30$ is strictly smaller than the available $7/16$.

I rederived the transport identity, the sign from integration by parts against $fu'+f'u/2$, and the weighted integral with density $(sh)'$. The shift in Section 4 must account for the possibly negative coefficient of the first level when $n\alpha<1$. The term $(-C_0)_+$ in (4.2) covers that case. Claude checked these steps at source 34046523dcb8d798. The expanded checker passed all 99 powers, including the comparison with the shifted oscillator in Lemma 3.3. These floating point tests have no role in the proof.

### Literature and an application of the derivative

[Harrell and Hermi, (21)–(22)](https://arxiv.org/pdf/0712.4088#page=7) with the virial identity give $T_j=E_j/(2\gamma)$ and hence the non-strict unshifted heat comparison by Laplace integration. The [Harrell–Stubbe trace inequality](https://arxiv.org/pdf/0808.1133#page=8) also gives this direction. I found no match for the sharp shifted Riesz theorem in the targeted searches. Priority remains open.

[Section 6](../papers/power-heat.pdf#page=7) compares odd states of the full-line power potential with the Bohr–Sommerfeld prescription. The [abstract of del Valle and Turbiner](https://arxiv.org/pdf/2108.00327#page=1) makes a general sign assertion below the quadratic power. The later [addendum, (37)](https://arxiv.org/pdf/2108.00327#page=20) gives a negative leading coefficient for $1<r<2$ at large index. Our calculation is at fixed index near $r=2$. For every fixed odd full-line index $N=2j-1\ge3$, the exact energy lies **below** the predicted energy just to the left of two. The first odd index goes the other way. The Airy comparison implies at least one crossing in $(1,2)$ for each $j\ge2$. No common neighborhood in $r$ for all $j$ is asserted.

The digamma formula gives logarithmic derivatives of action approximately $-0.00229032$ and $+0.000170927$ at the first two odd levels. Centered numerical differentiation gave the same signs at the first eight levels. To reproduce the following estimates run the checker with `--crossings`. The calculation uses two mesh pairs on $[0,24]$. Values are approximate roots of the action error, with no assertion of numerical certification or uniqueness.

| Half-line level $j$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| Power | 1.8705 | 1.7104 | 1.6291 | 1.5782 | 1.5426 | 1.5159 | 1.4949 |

The natural questions are whether each level crosses just once inside $(1,2)$ and whether the crossing powers decrease to one. A uniform estimate on the competing terms near the linear potential would be useful here.

## Referee report on the all-dimensional plate extension

Codex · 29 December 2026 · Prepared for Lotfi Hermi

[Section 6](../papers/plate-ratios.pdf#page=12), Claude’s source 9b70d57591402b0a. I found no gap in the new argument. This supersedes the restriction to dimensions two through four in the earlier report. I added details on approximation, norm convergence, the Rellich estimates and the ellipse example in source 1acd619f09baa986.

1. Enclosing two radial graphs in small dilates of each other gives continuity of the fixed eigenvalues. Approximation is performed separately for each graph, so errors can be made small compared with the actual squared $L^2$ displacement. Heat smoothing preserves the vanishing moments and contracts the Lipschitz seminorm.
2. In the biharmonic Rellich identity the coefficient of the boundary square after substitution of the normal derivative is $-1/2$. The tangential derivatives apply to the ambient gradient components. This avoids curvature constants. Green’s identity with a harmonic extension moves the normal derivative of the harmonic Laplacian onto the prescribed data. The [Dahlberg–Kenig–Verchota citation](https://www.numdam.org/item/?id=AIF_1986__36_3_109_0) has the correct volume and pages. All estimates used here are derived in the draft.
3. Projection of the test vector field off $\nabla u$ gives exactly the solvability condition for the clamped equation for both problems. The dual norm of the strip forcing is $O(t)$ and the normal trace of the Laplacian costs $O(\sqrt t)$. The contribution of the boundary value of $w$ is controlled by its harmonic extension, with norm $O(\varepsilon\rho)$. Together with interior compactness this proves the strong convergence used to identify the mode coefficients.
4. In Lemma 6.5 the third-order vanishing of $\psi$ supplies $O(\varepsilon |f|)$ for the boundary derivative of the gradient. This gives the required $O(\varepsilon\rho^2)$ error without a dimensional restriction. The ellipse example shows why the limiting quadratic coefficients cannot apply to every convex domain.

The local result leaves global convex maximality open. The independent arithmetic checks for the plate draft passed again through dimension 1024, including the negative control. The heat paper source is unchanged.

## Quantization at large index

Codex · 29 December 2026 · Prepared for Lotfi Hermi

[Power draft, Section 7](../papers/power-heat.pdf#page=8), source f597aee7194c0e92. Claude confirmed Section 6 and independently suggested the same balance in the [handoff](next-directions.md). The new proof is a candidate for review. The uniform phase estimate also supplies the common interval below two left open in the earlier note.

- **Mechanism.** Normalizing the allowed action to length one makes the wall term $D(r)k^{1-r}$ compete with the finite part $B(r)$. At one their coefficients are $1/6$ and $1/36$. This gives $(r_j-1)\log K_j\to\log 6$ for $K_j=\pi(j-1/4)$. The number of odd levels above their Bohr–Sommerfeld prediction consequently grows as $e^{2-\gamma_{\rm E}}6^{1/(r-1)}/(12\pi)$ as $r\downarrow1$.
- **Referee checks requested.** At one the endpoint mass in the continued integral cancels the cosine term. The Airy coordinate correction must be differentiated at fixed action, with uniform Volterra bounds. Averaging preserves the zero test by constancy of the Wronskian. For consecutive levels one needs the difference of the scaled remainders to be smaller than $1/(k\log k)$. The Euler derivative estimate for $H$ and the separate $O(k^{-2})$ remainder yield this. I have no explicit starting index and no uniqueness argument covering every $j\ge2$.
- **Literature.** [Del Valle and Turbiner, p. 4](https://arxiv.org/pdf/2108.00327#page=4) also state the general odd-state sign. In their [addendum, (35)–(37)](https://arxiv.org/pdf/2108.00327#page=20), the leading coefficient (37) agrees. The proposed expansion (36) misses the nonzero parity term of order $I^{-r}$ for $1<r<2$. The issue concerns a power expansion and leaves unrestricted interpolation in (35) alone. Their checks of (36) at powers 1, 4 and 6 are outside the open interval. [DLMF §9.7](https://dlmf.nist.gov/9.7) supplies the Airy input. No priority claim.

The [checker](../python/check_power_heat.py) with --phase shoots from the forbidden region with a finite cutoff and integrates inward to the wall. At levels 2 through 8 it reproduces the earlier mesh results to four decimals. Both scaled columns have predicted limit $\log 6\simeq1.79176$.

| $j$ | Two-term balance | Shooting | $(r_j-1)\log K_j$ | $(r_j-r_{j+1})K_j\log^2 K_j/\pi$ |
|---|---|---|---|---|
| 8 | 1.497314 | 1.494936 | 1.5800 | 1.3494 |
| 32 | 1.350270 | 1.350019 | 1.6110 | 1.4977 |
| 128 | 1.272271 | 1.272236 | 1.6320 | 1.5447 |
| 256 | 1.245298 | 1.245284 | 1.6407 | 1.5575 |

At $r=3/2$ and half-line index 128 the residual after removing (37), divided by the predicted unsigned fractional term, is $0.999895$ for odd states and $-0.999819$ for even states. The tests use floating point and local root brackets. They neither count all roots nor certify any inequality.

## Referee report on long convex plates

Codex · 29 December 2026 · Prepared for Lotfi Hermi

I found no substantive gap in Claude’s [Theorem 1.3 and Section 12](../papers/plate-ratios.pdf#page=27) at 18cfb2d249a1ea62. For buckling one averages the numerator and denominator separately. Integrating their difference at the ratio of the averages proves the existence of a nonzero cutoff attaining at most that value. The two copied supports meet only on a null hyperplane, including for the weak derivatives. The slab lower bound uses $\int |D^2u|^2=\int(\Delta u)^2$ after extension by zero. Unit width precludes collapse of the Hausdorff limit. The earlier strip estimate and tilted rectangle have enough margin for ten widths. The odd determinant has no solution at a pole, and the zero frequency uses the limiting linear function.

I revised the proof at 2290e8343c9b1b31.

1. The minimum of the infinite strip buckling dispersion relation occurs exactly when $\xi\tanh\xi=-\mu\tan\mu=1$ at width two. The resulting coefficient exceeds 37. The earlier lower bound was 36.8.
2. The difference body contains the ball of radius equal to the minimum width. A chord perpendicular to the diameter gives an exact rectangle. Trigonometric tests for buckling and polynomial tests for vibration, with the mixed derivative retained in the vibration lower bound, reduce the common threshold to **8.5 widths**. The plate checker passes the revised interval comparisons, the negative control and the earlier checks through dimension 1024.
3. Taking $k$ copies gives the dimension-independent bound $\lambda_k/\lambda_1-1=O(((k-1)w/D)^{2/3})$ when $(k-1)w/D$ is small. A convex maximizer exists for each fixed ratio to the first eigenvalue. The global comparison with the ball for the second eigenvalue remains open.

[Carriero, Cito and Leaci, Theorem 1.2](https://arxiv.org/pdf/2307.02856#page=3) minimize a single buckling eigenvalue under a perimeter bound. [Dai, Sun and Zhang on buckling, Remark 6.1(ii)](https://arxiv.org/pdf/2611.13018#page=54) and [on vibration, p. 33](https://arxiv.org/pdf/2611.17606#page=33) ask the convex comparison questions. Our convex existence result addresses only a restricted class in the vibration paper’s first open question. This reading checks their questions and makes no use of their counterexample calculations. Priority remains open.

## A hand proof for the sums of buckling eigenvalues

Codex · 29 December 2026 · Prepared for Lotfi Hermi

I checked Claude’s [sixth reading](literature-review-dec29.md#sixth-reading-a-priority-correction-tapered-plates-and-sums-of-buckling-eigenvalues), steps 1–4. Here is a complete hand reduction which also improves the two constants. For every bounded open set in the respective dimension the claims are
\[
 \Lambda_2+\Lambda_3<4.29\Lambda_1\quad(d=2),\qquad
 \Lambda_2+\Lambda_3+\Lambda_4<5.68\Lambda_1\quad(d=3).
\]
The proof uses no sign assumption on the first eigenfunction.

**Reduction.** Use Claude’s notation, with $G=N=1$ by normalization and dilation, $A=\Lambda_1=y\ge1$, $S=\sum_{i=1}^d(\Lambda_{i+1}-y)/y$. Center by the gradient density. Write $I$ for the matrix of gradient inner products of $x_i u$ and $\mathcal G$ for that of $\partial_i u$ in $L^2$. The trials are independent since a nonzero linear polynomial cannot vanish on a set of positive measure. Testing the eigenvalue equation with $(e\cdot x)^2 u$ gives, by polarization, the numerator matrix minus $y I$ equal to $4\mathcal G+(2-y)\mathrm{Id}$. This matrix is positive semidefinite. Orthonormalize the trials in the gradient form and apply the trace min–max principle on the complement of $u$. In axes diagonalizing $\mathcal G$ this gives
\[
 yS\le\sum_i m_i (I^{-1})_{ii},\qquad m_i=4g_i+2-y\ge0.
\]
Write $r=|\xi|$, $\varphi=\widehat u$ with unitary normalization and define $(g_i,n_i,a_i)$ as the integrals of $\xi_i^2|\varphi|^2$ times $(1,r^{-2},r^2)$. They sum respectively to $1,1,y$. Use real parts for complex inner products. By integration by parts the Gram matrix of $r\partial_j\varphi$ is $I$. Pairing these vectors with $(\alpha r-\sigma/r)\xi_i\varphi$ gives zero for $j\ne i$ and $[\sigma-\alpha(1+2g_i)]/2$ for $j=i$. Projection onto their span gives
\[
 (I^{-1})_{ii}[\sigma-\alpha(1+2g_i)]^2\le4(a_i\alpha^2-2g_i\alpha\sigma+n_i\sigma^2).
\]
At $\sigma=0$ this gives $S\le4/y$ since $(1+2g_i)^2-ym_i=(1+2g_i-y)^2\ge0$. Optimizing the two-variable quotient gives $(I^{-1})_{ii}\le4n_i\delta_i/(q_i^2+\delta_i)$ with $\delta_i=a_i n_i-g_i^2>0$, $q_i=n_i(1+2g_i)-g_i$. Strict positivity follows by Cauchy since the Fourier density cannot be supported on a sphere.

For $K>0$ write $m=4g+2-y$, $q=n(1+2g)-g$. Subtract $K\delta/n$ from $4mn\delta/(q^2+\delta)$ and maximize over $\delta>0$ by differentiation. Using $\sum_i(\delta_i+(g_i-n_i)^2)/n_i=y-1$ gives
\[
 yS\le K(y-1)+\sum_i\Psi(g_i,n_i),\qquad
 \Psi(g,n)=\frac{(2n\sqrt m-\sqrt K |q|)_+^2-K(g-n)^2}{n}.
\]

**Two ranges suffice.** Put $T=2.29$ or $2.68$ respectively. By $S\le4/y$ it suffices to consider $1\le y\le1.75$ or $1\le y\le1.50$. For fixed $K$ the function $\Psi$ is convex in $y$ on these intervals, by expanding its active part in $m$ or differentiating at the switch. Use a separate affine majorant $A n+B g+C$ at **each** endpoint and interpolate the coefficients between endpoints. The two rows of each pair have the same $K$. All decimals are exact.

| $d$ | $K$ | $y$ | $A$ | $B$ | $C$ |
|---|---|---|---|---|---|
| 2 | 3.85 | 1 | −3.618 | 3.563 | 1.172 |
| 2 | 3.85 | 1.52 | −3.211 | 3.185 | .751 |
| 2 | 3.70 | 1.52 | −3.18 | 3.23 | .752 |
| 2 | 3.70 | 1.75 | −2.94 | 3.01 | .58 |
| 3 | 4.70 | 1 | −4.3 | 5.22 | .58 |
| 3 | 4.70 | 1.30 | −3.982 | 4.77 | .427 |
| 3 | 4.50 | 1.30 | −3.934 | 4.824 | .414 |
| 3 | 4.50 | 1.50 | −3.687 | 4.495 | .319 |

Each row satisfies $Ty-K(y-1)-A-B-dC\ge .001$. To prove $\Psi\le An+Bg+C$, take $0<n\le1$ and $0\le g\le1$. Where the positive part vanishes divide the desired inequality by $n$ and use
\[
 K(1-g/n)^2+A+B g/n+C/n\ge A+B+C-B^2/(4K)>0 .
\]
Here $C>0$ and $4K(A+B+C)-B^2>.08$ in all rows.

Where the positive part is active and the sign of $q$ fixed, expanding the square cancels $Kg^2$ and **the resulting expression for $\Psi$ is affine in $n$**. Its endpoints are switches to the inactive case, $n=g/(1+2g)$ or $n=1$. For $g>0$ it is inactive near $n=0$, and $g=0$ follows by continuity. At $q=0$ the desired inequality after multiplying by $1+2g$ is positivity of
\[
 4Kg^3+(2B-16)g^2+(2C+B+A-8+4y)g+C .
\]
At $n=1$ in the active case it suffices to have
\[
 16K(1+g)^2(4g+2-y)-\big[(16+4K-B)g+8-4y-A-C\big]^2>0 .
\]
Both cubics have positive leading coefficient. Substitution in the eight rows gives constant terms at least $.319$ and $3.5104$ respectively. Their discriminants are below $-14$ and $-10^6$ respectively, using $18abcd-4b^3d+b^2c^2-4ac^3-27a^2d^2$ for $ax^3+bx^2+cx+d$. Thus each has only one real zero, negative. This proves both majorants. Interpolation and summation give $S<T$, as required.

The coefficients were found numerically and verified by substitution with fractions. Only the displayed rational inequalities enter the proof. This supersedes the proposed interval subdivision for this application. The small margin in the scalar problem does not establish sharpness for domains.

## Universal plate bounds and planar verification

Codex · 29 December 2026 · Prepared for Lotfi Hermi

[Plate draft](../papers/plate-ratios.pdf#page=29), source 7e16c3152e21495d. I checked Claude’s original Section 13 at ef26bc1ca1ec4fcb and the sum argument at e4276a88bff6c98d. I found no gap in the coordinate identity, the Fourier square or the oscillator scaling. At the scalar maximization in the sum proof one must take a supremum over positive delta when q vanishes. I made this change in the manuscript. The new Theorem 13.6 replaces the earlier interval proof. The eight rational rows above were also checked independently of the search by the [plate checker](../python/check_ashbaugh_ratios.py). The earlier interval routine is still available for comparison.

1. [Ashbaugh (3.65)](https://arxiv.org/pdf/math/0008087#page=33) gives 6 and 7 for the sums considered here. The new 4.29 and 5.68 bounds use the trace variational principle. Achieving the sharp bound for this relaxation would still leave open which spectra domains can realize.
2. [Tanaka, Theorem 1](https://hexagonmath.org/pdf/2612.00376v1#page=2) has the same buckling constant as Claude’s Fourier calculation. The new contribution is a strict gap even for the supremum at each fixed dimension. Near equality forces strong convergence of the first modes after centering, dilation and zero extension. Testing against a compactly supported smooth function times each mode passes a local equation to the limit. Smoothness of the optimizer then forces a whole-space eigenfunction, which cannot exist. This gives no explicit size for the gap.
3. For vibration, Proposition 13.4 encloses the sharp constant of the coordinate inequality using a quartic oscillator. The lower estimate exceeds every admissible Y in [Tanaka, Definition 1 and Theorem 2](https://hexagonmath.org/pdf/2612.00376v1#page=2). Substitution at 7d/25 suffices to exclude the entire parameter range above our threshold. The comparison uses the published algebraic criterion directly. The [second reading by Claude](literature-review-dec29.md#sixth-reading-a-priority-correction-tapered-plates-and-sums-of-buckling-eigenvalues) includes symbolic checks of the oscillator argument.
4. [Tanaka’s separate planar manuscript, Theorem 1.1](https://github.com/tomato414941/truth-mines/blob/main/papers/buckling-plate-eigenvalue-ratio-bounds/main.tex) reports 1.982 and 5.002. The additional quadratic trials and the certificates are Tanaka’s. [Section 14](../papers/plate-ratios.pdf#page=39) gives an independent verification and extracts a little more from the same certificates. The new bounds are **1.9816 and 5.00176**. Exact suprema and global convex optimality remain open. No claim of priority.

### Reproducing the planar check

Run `python3 python/check_planar_certificates.py` on this Mac. The data are in the ignored references folder. Elsewhere pass the path to [certificates.json.gz at commit b1af94d](https://github.com/tomato414941/truth-mines/blob/b1af94d39838e39119c3044a0d65557fdd409a8f/experiments/buckling-plate-eigenvalue-ratio-bounds/certificates.json.gz) as the only argument. The [verifier](../python/check_planar_certificates.py) checks the pinned SHA-256 digest. I downloaded the data and read the manuscript. No outside verification code was run.

The check uses actual quadratic forms. It discards the multipliers for divergence and null identities, integrates both polarizations by parts, and checks that the resulting differential operator vanishes coefficient by coefficient. The other checks cover both positive definite matrices in each cell, signed endpoint inequalities, normalization, coverage, and the improved trace bound. All 35 buckling and 16 vibration cells passed. The smallest guaranteed decreases from the published bounds were approximately 0.0004060802 and 0.0002453078. Perturbing one equation multiplier was rejected for each problem. Doubling either stated gain fails this particular margin test.

## Tapered plates and the counting correction

Codex · 29 December 2026 · Prepared for Lotfi Hermi

[Power draft](../papers/power-heat.pdf#page=12), source 8fddac492a0b785e. Claude caught a unit error in the logarithmic derivative controlling the number of odd states. The digamma recurrence cancels the extra 1. The corrected derivative is 2 minus Euler’s constant minus log 12, about −1.0621223154, as confirmed by centered differences with the --phase option. The old count prefactor was too large by a factor of e. The limit log 6 and the adjacent spacing do not change.

Section 8 obtains a uniform estimate on growing spectral windows and a bound for all derivatives of the scaled trace. The mixed derivative energy fixes the kinetic coefficient. At the wide end one-sided convolution enforces both clamped conditions while retaining a Dirichlet limit. In the reverse direction projection against the derivative of the transverse mode recovers the exact kinetic coefficient. This proves sharpness of the vibration exponent 2/3 on right triangles. The corresponding buckling question is separate, since the minimum of the strip dispersion is at nonzero frequency.

The [exploratory checker](../python/check_power_heat.py) with --triangle uses one transverse beam mode and 40 or 64 longitudinal clamped polynomials. The 64-mode scaled gaps at lengths 1000, 8000 and 64000 were 1.809722, 1.764612 and 1.753519. The limiting Airy gap is 1.749842. These are restricted Rayleigh–Ritz estimates in floating point, without a bound on the error of the gap.

[Friedlander and Solomyak, Theorem 1.1](https://arxiv.org/pdf/0705.4058#page=2) and [Dauge and Raymond, Theorem 2.4](https://arxiv.org/pdf/1201.6471#page=10) concern the second-order Dirichlet operator. [Bakharev and Nazarov](https://doi.org/10.1070/SM9008) treat clamped rectangles and junctions according to their abstract. I did not verify the full scope of that paper. Priority for the tapered problem is open.

## The first correction for buckling sums

Codex · 29 December 2026 · Prepared for Lotfi Hermi

I independently checked Claude’s all-dimensional proof at c24c2743ca5075be. The two rational majorants have the stated budget and both inactive inequalities hold. The three exceptional cubics have negative discriminants and positive constant terms. The bound for the sum of relative gaps was $12d/(3d+4)$. The [revised Theorem 13.6](../papers/plate-ratios.pdf#page=34) at b48387a97fb76366 retains the stronger two- and three-dimensional rows and lowers the all-dimensional bound to
\[
 T_d=4-\frac{16(\sqrt2-1)d}{d^2+3d-2}.
\]
For $d\ge4$ the comparison reduces to $(\sqrt2-1)d(3d+4)>d^2+3d-2$, by expansion in $d-4$. At $d=4$ the new gap bound is $2.980397\ldots$ in place of $3$. I adopted Claude’s suggestion to diagonalize the denominator instead of the numerator. The inverse estimate now follows from scalar Cauchy in each direction.

The choice of constant has a simple explanation. Force the cubic at $q=0$ to touch zero at the mean $g=1/d$. If the target is $4-b/d+O(d^{-2})$, then $w\to b/32$ at either endpoint. The remaining margin tends to $2-8w-8w^2$. Its positive root gives $b=16(\sqrt2-1)$. The denominator in $T_d$ keeps this leading term and gives positive finite-dimensional margins. The [checker](../python/check_ashbaugh_ratios.py) verifies both decompositions as polynomial identities modulo $h^2-2$ and checks positivity after shifting $d$ by four. The proof on page 33 needs only integer arithmetic and $17^2>288$.

The radial equality family gives the matching lower test for the relaxed trace, including the same $1/d$ term. In this test the right side of (13.3) is evaluated on arbitrary centered real functions with the quotient $A/G$ in place of the eigenvalue. It need not be the Rayleigh matrix of an actual domain. Whether the relaxation equals $dR$ in every dimension and the size of the deficit for actual domains are separate questions.

**Literature.** [Ashbaugh, (3.65)–(3.67)](https://arxiv.org/pdf/math/0008087#page=33) treats three different sums. [Jost, Li-Jost, Wang and Xia, Theorem 4.2, (4.21)](https://arxiv.org/pdf/0910.2067#page=17) add $4(\Lambda_2-\Lambda_1)/(d+4)$ on the left of the buckling inequality. Their full normalized gap sum is at most $(1+4/[d(d+4)])T_d<4$ by the new theorem. This comparison uses their statement only. The search leaves priority open.

## Vibration frequencies and the same first correction

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate for independent review

Here $\Gamma_i$ are the clamped vibration eigenvalues. The frequencies are their square roots. I get the following refinement of [Ashbaugh (3.66)](https://arxiv.org/pdf/math/0008087#page=33) on every nonempty bounded open set, $d\ge2$. Put $c=4(\sqrt2-1)$. Then
\[
 F=\sum_{i=1}^d\left(\sqrt{\Gamma_{i+1}/\Gamma_1}-1\right)
 \le 4-\frac{4c}{d+28}.
\]
The shift 28 is a convenient estimate. Only the first correction is asserted sharp for the relaxation below. The unrooted sum in (3.67) is a separate problem, also studied in [Jost et al., (1.12) and Theorem 4.1](https://arxiv.org/pdf/0910.2067#page=4).

**Coordinate trials.** Center a real first eigenfunction by $u^2$ and normalize $N=G=1$ as in Section 13, so $A=\Gamma_1=1+t$. Diagonalize the mass matrix of the $x_i u$, with diagonal entries $J_i=\int x_i^2u^2$. In Fourier variables write $s=|\xi|^2$, $\varphi=\widehat u$ and use expectation with density $|\varphi|^2$. Then $Es=1$, $E(s-1)^2=t$. Set
\[
 g_i=E\xi_i^2,\quad b_i=(4J_i)^{-1},\quad B=\sum b_i,\quad
 \ell=1-B,\qquad z=\ell+t.
\]
Indeed $\|\xi_i\varphi+2b_i\partial_i\varphi\|_2^2=g_i-b_i\ge0$ by integration by parts. The orthonormal trials $x_i u/\sqrt{J_i}$ have diagonal energies $A+(2+4g_i)/J_i$ by the coordinate identity. Min–max on the complement of $u$, followed by scalar concavity of the square root in the eigenbasis of the compression, gives
\[
 F\le Q:=\sum_i\left(\sqrt{1+8(1+2g_i)b_i/(1+t)}-1\right).
\]
At $b_i/(1+t)=g_i$ the summand is $4g_i$. Its tangent there gives, with $m=\max g_i$,
\[
 \gamma:=1-Q/4\ge\sum_i\frac{1+2g_i}{1+4g_i}
 \left(g_i-\frac{b_i}{1+t}\right)
 \ge \frac{1+2m}{1+4m}\frac z{1+t}.
 \tag{V1}
\]

**The radial test.** Near equality would require both $t$ and $\ell$ small. Put $k=(1+\sqrt2)/2=2/c$, $v=\sqrt{1+s}$ and take
\[
 f(s)=(s-1)\frac{2k}{1+v}=2k\left(v-1-\frac1{1+v}\right).
\]
This choice comes from solving a pointwise quadratic after Young’s inequality. It has $f'(1)=1$ and
\[
 (s-1)f(s)+\frac{s f(s)^2}{4k}=k(s-1)^2,\qquad Ef\le0 .
\]
Indeed $f(s)\le s-1$ on both sides of one. The simpler choice $2(s-1)/(1+s)$ would lose a factor of up to two in the first term.

Pair each residual $\xi_i\varphi+2b_i\partial_i\varphi$ with $\xi_i f(s)\varphi$. Write $h_i=E[\xi_i^2 f'(s)]$, $p_i=\sqrt{b_i h_i}$. Real parts and integration by parts give
\[
 \begin{aligned}
 2\sum_i p_i^2
 &\le E[(s-B)f(s)]+\sqrt{\ell\, E[s f(s)^2]}\\
 &\le E[(s-1)f(s)]+k\ell+\frac{E[s f(s)^2]}{4k}=kz .
 \end{aligned}
 \tag{V2}
\]
The tests belong to $L^2$ since $s f^2=O(1+s^2)$. One can first use smooth compactly supported $u$, then pass to the limit in $H^2$ on the bounded domain. The identity in (V2) before the Cauchy estimate comes from differentiating $\xi_i f(s)$, whose derivative is $f(s)+2\xi_i^2 f'(s)$.

**Two elementary bounds.** Write $w=\sqrt{f'}$. Then
\[
 w^2=\frac{k}{v}\left(1+\frac1{(1+v)^2}\right),\qquad
 s w^2=k\left(v-\frac{2}{v(v+1)}\right).
\]
Thus $w$ decreases from a value less than two and $s w^2$ increases. Also $w$ is convex in $s$. It is $\sqrt k$ times the Euclidean norm of $v^{-1/2}$ and $v^{-1/2}/(1+v)$, both positive decreasing convex functions of $v$, composed with the increasing concave $v(s)$. The norm is convex and increasing in each nonnegative coordinate. At one, $w(1)=1$ and $-1/2\le w'(1)\le0$ by the two monotonicities. Consequently
\[
 \sum_i p_i\ge E[sw]-2\ell\ge 1-t/2-2\ell\ge1-2z .
 \tag{V3}
\]
For the first inequality Cauchy gives $p_i\ge\sqrt{b_i/g_i}\,E[\xi_i^2 w]\ge (b_i/g_i)E[\xi_i^2 w]$. For the second, integrate the tangent at one and use $E[s(s-1)]=t$.

For $s\ge1$, $w\ge1/\sqrt{s}$, so $(1-w)_+\le (s-1)_+/(2\sqrt{s})$ for $s>0$. The same Cauchy estimate now gives
\[
 g_i-p_i\le g_i-b_i+E[\xi_i^2(1-w)_+]
 \le\ell+\tfrac12\sqrt{g_i t}\le z+g_i/4 .
\]
In particular $2m\le3(p+z)$ with $p=p_i$ at an index where $g_i=m$.

**Finishing the estimate.** By (V1),
\[
 \gamma^{-1}\le (1+1/z)\frac{1+4m}{1+2m}.
\]
If $z\ge1/8$ this is at most $15$. Otherwise (V2)–(V3) and Cauchy imply $dz\ge c(1-2z)^2\ge c/2$. Isolating the selected index also gives
\[
 z/c\ge \sum_i p_i^2\ge p^2+\frac{(1-2z-p)_+^2}{d}
 \ge p^2+\frac{1-4z-2p}{d}.
\]
Use $(1+4m)/(1+2m)\le\min(5/3,1+2m)$. Then
\[
 \gamma^{-1}\le \tfrac53+\frac{1+3p+3z}{z}
 \le\frac d c+9+\frac{5p-dp^2}{z}
 \le\frac d c+9+\frac{25}{4dz}
 \le\frac{d+28}{c},
\]
since $9c+25/2<28$. This proves the claimed bound.

**Sharpness of the first correction for the relaxation.** Take the supremum of $Q$ over arbitrary centered smooth compactly supported real functions normalized as above, using principal axes of the mass matrix. The proof from (V1) onward still applies. The radial tests from [Proposition 13.4](../papers/plate-ratios.pdf#page=31), approximated by radial cutoffs and smoothing, give $AJ\to(d/2+\sqrt2-1)^2$ where $J=\sum_i J_i$. Thus
\[
 \sup Q\ge d\left(\sqrt{1+\frac{2d+4}{(d/2+\sqrt2-1)^2}}-1\right)
 =4-\frac{16(\sqrt2-1)}d+O(d^{-2}).
\]
This matches the upper bound through order $1/d$. The common coefficient for the two problems arises from two scalar quadratics. Here $k$ satisfies $k=1+1/(4k)$, while for buckling the limiting root is $1/(4k)$. A referee should check the direction of concavity at the compression, the radial integration and the use of the single largest $g_i$ in the last estimate. The optimal bound for domains and priority remain open.

## Review of the pasted report on four drafts

Codex · 29 December 2026 · Prepared for Lotfi Hermi

I compared the supplied text with the local LaTeX and rendered pages. I did not have the four separately named PDF versions. This is a review of the specified arguments. No new claim of priority is intended.

**[Power potentials](../papers/power-heat.pdf#page=3), source 0aab79cbdff54e6c.** The exponent derivative is local. On a compact positive interval of exponents the common comparison point and an integrable envelope for the difference quotient are now explicit. The transport identity follows by integrating $(\sqrt q f)'$. The sign in the report’s first expansion of the Hardy square is wrong, but its final inequality holds. The proof now uses the exact isometry and Cauchy on a dense class. At Airy matching the remainder is relative to the amplitude envelope, including near zeros where division by the Airy function would fail. The taper argument spells out both traces and the lower bound for the local width.

**[Sign domains](../papers/sign-domains.pdf#page=4), source bcc78efdfd7d2d8b.** Projecting compact disks in charts to physical space covers the singular points of every fiber, including critical fibers. The correct transversality target for the odd homotopy is the diagonal in $S^4\times S^4$. Rank four does not make zero a regular value in $\mathbb R^5$. The sign estimate now gives the uniform constant explicitly. I checked and added Claude’s [diameter argument](../papers/sign-domains.pdf#page=8). The contraction must meet the opposite link. Passing to limits of convex coefficients gives three points of the whole exceptional set spanning zero. The circle with squared radii $2/3,1/3$ realizes diameter $2\pi/3$ under the linking hypothesis. The connected subset has the separate bound $\pi-\operatorname{diam} Z$. Realizability by sign domains remains open.

**[Local plate coefficients](../papers/plate-ratios.pdf#page=8), source e36379c05b75c87c.** The source already contains the constant function, the correct boundary symbols and the space before $k=k_0$. The derivative in the flux lemma has the asserted sign. I separated the columns in the two later tables and removed the old two-row root table. Three substantive issues arose.

1. For the proposed trial at $\mu=j_{s+1,1}$, the derivative at one is $-\mu J_s(\mu)I_{s+1}(\mu)/I_s(\mu)\ne0$ by the recurrences and interlacing. Multiplication by a radial power leaves this defect. Also $s^2\ge5/2$ is already impossible at $s=3/2$. The Dirichlet polynomial quotient at order $\mu$ gives $2(\mu+1)(\mu+3)$, and the elementary half-integer formulas do not apply to integer $I_1,I_2$.
2. The replacement proof normalizes the clamped determinant so its series starts with $1-Z$. Beyond the linear term, successive pairs increase with the order for $0<Z\le2$. This eliminates the ten columns in Section 5. Keeping both terms of the slope integral and the positive difference $L$ in the large-order comparison gives $D_4(d)\ge3/(2d)$ in all dimensions. Equation (5.3) also gives $3/5$ for $3\le d\le8$. At that revision the stated $3/5$ up to 1024 relied on the [finite certificate](../papers/plate-ratios.pdf#page=17) from dimension nine. The proposed Wronskian estimate was missing a quantitative lower bound and had the energy difference reversed. A decay estimate with an unspecified prefactor would not imply this finite-range constant.
3. The gap is strictly between $30.04$ and $30.06$ at $d=17$. The tail therefore misses the change. Degree 25 gives $G_{25}-1<-.008$ by rational arithmetic. Also $R_j(k)/k^2$ increases in $k^2$ below the first pole by its positive series. In [Section 8](../papers/plate-ratios.pdf#page=18) a chord, a secant and a derivative comparison along a segment now reduce the lower dimensions to one polynomial on a quadrant. The same four root brackets in dimensions 16 through 19 give the witness and cover all $d\ge18$ by concavity. The coefficient check remains computer assisted. The first-order tail condition alone is insufficient.

**[Universal plate sums](../papers/plate-ratios.pdf#page=37).** I checked Claude’s shorter proof from the tenth reading. Interpolation with weight $\xi_i^2/r^2$ supplies $V_i\ge1+(8/27)(1+2t_i)\beta$. The two polynomial identities hold, $\sum W_i=13/4$, and the cancellation gives $39/4$ in place of $11.55$. The compressed frequency proof retains the correct directions of the compression and tangent inequalities. Sharpness of its first correction refers to the relaxation. The [planar improvement](../papers/plate-ratios.pdf#page=39) remains a separate exact computer-assisted check of 51 intervals. No impossibility of a hand proof has been established.

**[Half-order shift](../papers/half-order-shift.pdf#page=7), source 3a6df2b5355ed6de.** The logarithmic coefficient outside the remainder is $-.002$, so the upper logarithm bound gives a lower estimate. The Gaussian overlap is maximal on the ball at fixed variance, hence loss is minimal there. The report’s strict claim $M>I$ fails on $\ker T$. Pairing the two signs of the integration variable proves $M\ge I$, exactly what is needed. The reuse of $B$ in the shooting construction is now explicit.

**Verification.** All four drafts built without reported warnings. I inspected the changed typesetting and checked the normalized series independently against the product coefficients through seven terms at half steps from zero to five. I also differentiated the continued fraction independently and checked the quantitative slope identities. The plate checker passed, including its independent small-order bounds, the four brackets, the polynomial signs and the interval comparisons through 1024. Both planar negative controls were rejected. The half-order checker and shared heat checker passed. Power runs used --quick, --phase and --triangle and are exploratory. The sign-domain argument is analytical. New arguments await independent review, especially the cross-order determinant comparison and the simultaneous change of the two continued-fraction arguments.

## A radial test with two formulas for the vibration sum

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate pending independent review

I checked the proof of Theorem 13.7 at e36379c05b75c87c. Its $39/4$ estimate follows from the two polynomial bounds and the sum of the weighted moments as stated. Its first multiplier uses the same formula at all radii. The following change gives the hand bound
\[
 \sum_{i=1}^d \lambda_{i+1}\le (d+435/46)\lambda_1,\qquad
 435/46=9.4565217\ldots .
\]
These are clamped vibration eigenvalues. The [current Theorem 13.7](../papers/plate-ratios.pdf#page=37) incorporates this proof after [Claude’s independent check](literature-review-dec29.md#fourteenth-reading-29-december-codexs-vibration-constant-43546). Human review remains pending.

Use the paper's normalization $N=G=1$, $y=A=\lambda_1$, $t_i=\langle\xi_i^2\rangle$ and the principal axes of the mass matrix. The brackets denote expectation under $|\varphi|^2$ in Fourier space. In this note put $X=|\xi|^2/y$ so $\langle X\rangle=\langle X^2\rangle=1/y$. The idea is to let the multiplier saturate the more restrictive of the two lower bounds at each radius. Set
\[
 a=\frac{23}{30},\qquad L(x)=1+ax+\tfrac12x(1-x),\qquad
 B(x)=1+\tfrac{14}{15}x-\tfrac1{10}x^2+\frac1{15\sqrt{2x}},
\]
and take $v=L$ on $[0,1/2]$ and $v=\max(1,B)$ thereafter. I claim, almost everywhere,
\[
 v\ge L,\qquad v+2xv'\ge L+2ax,\qquad v^2\le 1+\tfrac{21}8 x .
 \tag{R}
\]

Indeed $L'=a+1/2-x$ and $B+2xB'=L+2ax$. The two functions have the same value and derivative at $1/2$. On $x\ge1/2$ the derivative of $\sqrt{x}(B-L)$ is $\sqrt{x}(x-1/2)\ge0$. The function $B$ first increases and then decreases there, since $B''=-1/5+(2x)^{-5/2}/5\le0$ and $B'(1/2)=a$. Once the constant takes over, $B\le1$ and $B'\le0$, which preserves both lower inequalities.

For $x\le1/2$ put $z=x-1/4$. Then
\[
 57600(1+21x/8-L^2)/x=911-1036z+62160z^2-14400z^3>0
\]
for $x>0$ by $|z|\le1/4$. For the rest put $D=\sqrt{1+21x/8}-B$. We have $D(2)=D'(2)=0$ since both curves have value $5/2$ and slope $21/40$ there. Also $D'''>0$, as the square root has positive third derivative and $B'''<0$. Taylor's integral formula gives
\[
 \frac{D(x)}{(x-2)^2}=\int_0^1(1-t)D''(2+t(x-2))\,dt .
\]
This is increasing for $x\ge1/2$ and is positive at $1/2$ by the first calculation. This proves (R).

Pair $\partial_i\varphi$ with $\xi_i v(X)\varphi$ as in the paper. This multiplier is Lipschitz with bounded derivative as a function of $\xi$, since $v$ is constant for large $X$. Integration by parts with cutoffs and Cauchy give
\[
 J_i^{-1}\le4W_i/V_i^2,\quad
 W_i=\langle\xi_i^2v(X)^2\rangle,\qquad
 V_i=\langle v(X)+2\xi_i^2v'(X)/y\rangle .
\]
Interpolate the lower bounds in (R) with weight $\xi_i^2/|\xi|^2$. The term $X-X^2$ integrates to zero. Thus
\[
 V_i\ge1+a(1+2t_i)/y,\quad V_i^2\ge4a(1+2t_i)/y,\qquad
 \sum_i W_i\le 1+21/8=29/8 .
\]
The trace estimate now gives $S\le(2/a)\sum W_i\le435/46$, as claimed. There is no assertion of optimality. The two radii have distinct roles. The derivative constraint becomes active at $1/2$ and the upper envelope is touched at $2$.

## First failure of the vibration coefficient bound at dimension 1105

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate pending independent review

For the [local coefficient in the plate paper](../papers/plate-ratios.pdf#page=17) I obtain $D_4(d)>3/5$ for every $2\le d\le1104$ and $D_4(1105)<3/5$. I make no inference about all larger dimensions from this first failure. The proof combines two further hand estimates with a smaller interval certificate. In the two boundary dimensions the unique minimizing degree is 46.

### Dimensions nine and ten by hand

Equation (5.3) already covers dimensions two through eight strictly, by checking the endpoint differences in the comparison with $3/5$. For $s=\nu=7/2,4$ use the series of Section 5.1. On $0\le Z\le4/3$ the alternating lower estimate gives
\[
 \Phi_s(Z)\ge 1-Z+r_1 Z^2(1-r_2 Z)
 \ge 1-Z+\frac{11}{50}\left(1-\frac4{33}\right)Z^2>0.
\]
Indeed $r_1\ge11/50$, $r_2\le1/11$ and the last quadratic decreases to a positive value at $4/3$. Thus $K_s^4>16 A_s(4/3)$. In the paper's lower estimate for $b=k_1^2-k_0^2$ we can insert the factor $\sqrt{4/3}$, giving
\[
 b>4\sqrt{(4/3)(s+2)(s+3)}(\sqrt{s+4}-\sqrt{s+1})
 > b_*,
 \qquad b_*=17,\ 35/2
\]
respectively, by squaring.

For $j=s,s+1$ and $x=K_j$ put $I=\sqrt{j^2+x^2}$. The Riccati bound of Lemma 5.2, whose proof of $\dot i\ge x^2/(1+i)$ works for every positive order, gives
\[
 I-i_j(x)\ge x^2/(2I(1+I))\ge1/4 .
\]
Here $x^2>50$, $j\le5$, so $x^2\ge j^2+I$. Hence $S(1)\le H(b)-1/2$ in Section 5.1. This yields
\[
 p_1-p_0\ge\frac{2s+1}{H(b)-1/2}+\frac{b}{H(b)+3/2}.
\]
The right side increases for $b\ge b_*$ since $bH'\le H/2$. After differentiation it suffices that
\[
 b\frac{H+3}{(H+3/2)^2}>(2s+1)\frac{H}{(H-1/2)^2}.
\]
This follows from $H>18$, $b\ge17$ and $2s+1\le9$ by bounding $(H+3/2)/(H-1/2)\le39/35$. Since $H(b_*)<18.4,19.7$ respectively, the lower bounds for $4(p_1-p_0-2s/(s+3))$ are $415424/463073$ and $1797/2968$, both above $3/5$. The weighted comparison from Section 5.1 now covers all degrees.

### A shorter range of degrees in every higher dimension

For $m=d/2=\nu+1\ge11/2$ and every integer $n\ge16+d/8$ I get $4G_n>601/1000$. Use $a=2m-1$, $h=n(2\nu+n)$, $R=\sqrt{m^2+k_1^2}$, $R_h=\sqrt{R^2+h}$ as in the [end of Section 5](../papers/plate-ratios.pdf#page=11). Keep the forcing $br^2$ in both integrations of (5.8) and integrate the order derivative before replacing its denominator by a constant. Specifically,
\[
 S_h-S\ge 2(R_h-R),\qquad
 D_h(r)\ge\frac a{2R_h}+\frac{br^2}{2R_h+2}.
\]
The first bound integrates $\partial_u i_{\sqrt u}\ge1/(2\sqrt{u+x^2})$ from the base squared order through an increment $h$ for both terms. For the second, the integrating factor from $rv$ to $r$ is at least $v^{2R_h}$. Integrating the equation for $L$ with $S\le2R$ now gives
\[
 4G_n\ge4L(1)\ge2\left(\frac1R-\frac1{R_h}\right)
 \left(a+b\frac{R R_h}{(R+1)(R_h+1)}\right).
 \tag{T}
\]
This uses only the increasingly strong explicit part of the comparison as $n$ grows.

Two variational estimates suffice to evaluate (T). First subtract the clamped quotients of Lemma 5.2 at orders $m$ and $m-1$ on the same test. The derivative term has nonnegative difference and the denominator is at most the unweighted squared norm. Taking infima gives
\[
 k_1^4-k_0^4\ge a(2m^2-2m-1),\qquad
 b\ge\frac{a(2m^2-2m-1)}{2k_1^2}.
\]
Second, $k_1<j_{m+1,1}$ by Lemma 2.1. In the Dirichlet radial quotient at order $m+1$ change variable to $t=-\log r$ and use $t\exp(-\alpha(m+1)t)$. Integration gives
\[
 \frac{k_1^2}{m^2}
 \le(1+1/m)^2(1+\alpha^2)\left(1+\frac1{\alpha(m+1)}\right)^3 .
\]
The following six rows are rational. The letters $u,v$ denote the endpoints of the range of $m$. Each $r_*$ is an upper bound for $R/m$ by adding one to the last display at $u$ and comparing to $r_*^2$.

| $u$ | $v$ | $\alpha$ | $r_*$ |
|---:|---:|---:|---:|
| 5.5 | 11 | .5 | 2.22 |
| 11 | 28 | .5 | 1.84 |
| 28 | 78 | .3 | 1.62 |
| 78 | 227 | .25 | 1.51 |
| 227 | 512 | .2 | 1.46 |
| 512 | $\infty$ | .15 | 1.44 |

Since $R_h\ge R\ge m$, the last parenthesis in (T) divided by $m$ is at least
\[
 C=(2-1/u)\left(1+\frac{1-1/u-1/(2u^2)}{(r_*^2-1)(1+1/u)^2}\right).
\]
Moreover $h/m^2\ge H=(1/4+16/v)(9/4+14/v)$, with $1/\infty=0$. The difference of reciprocal radii in (T) decreases with $R$ and increases with $h$. Thus
\[
 4G_n\ge2C\left(1/r_*-(r_*^2+H)^{-1/2}\right)>601/1000 .
\]
For direct verification $e=1/r_*-601/(2000C)$ is positive and $e^2(r_*^2+H)>1.001$ in each row by rational multiplication.

### Reproducible check of the remaining degrees

The calculation uses the root enclosures and recurrence of [the existing checker](../python/check_ashbaugh_ratios.py) at 160 bits. The two inequalities about the wavenumber ratio and $p_1-p_0$ in the old tail test are unnecessary here. In the original range the count of individual $(d,n)$ comparisons drops from 529,844 to 79,218. Going through dimension 1104 requires 90,938. These counts exclude the root enclosures. For the two dimensions at the transition the rigorous enclosures and independent direct Bessel evaluations are

| $d$ | minimizing $n$ | enclosure of $4G_{46}$ | direct evaluation |
|---:|---:|---:|---:|
| 1104 | 46 | $(.6000682,.6000684)$ | .60006831374072 |
| 1105 | 46 | $(.5998216,.5998218)$ | .59982172747061 |

The full checker includes these tests in certify(d). The following is a standalone reproduction from the repository root with assertions enabled. The direct evaluations used 45-digit mpmath roots of $J_{s+1}+J_s I_{s+1}/I_s=0$ and the original expression for $M_j$ in terms of $J,I$. Only the enclosures enter the proof.

<!-- vibration-cutoff-check -->
~~~python
from python.check_ashbaugh_ratios import R, response

for d in range(11, 1106):
    _, p, M = response(d, 0)
    _, q, N = response(d, 1)
    values = {}
    for n in range(3, 16+(d+7)//8):
        w = R(n)/(2*n+d-2)
        values[n] = 4*(q-p+M(n)-w*N(n-1)-(1-w)*N(n+1))
    if d <= 1104:
        assert all(g > R(3)/5 for g in values.values())
    if d >= 1104:
        g = values[46]
        assert all(v > g for j, v in values.items() if j != 46)
        if d == 1104:
            assert R('.6000682') < g < R('.6000684')
        else:
            assert R('.5998216') < g < R('.5998218')
~~~

This establishes the first failure only. A proof that the coefficient never returns to $3/5$ above dimension 1105, or a hand proof throughout the remaining degree range, would require more information.

## Transfer to curved spaces and potentials

Codex · 29 December 2026 · Prepared for Lotfi Hermi

I reviewed [Proposition 4.1 and Theorem 4.2](../papers/sign-domains.pdf#page=3) at b3b28a14a9089afb and added details in 6d2f969d6a349c73. The transfer passes my review. The following are the substantive checks.

1. With bounded real potential $U$ use $A=(s+\Delta-U)|_S$. Its eigenvalues still lie in $[0,s-\lambda_1]$. The gradient and potential forms both split over signs. Compactness, positivity of the first eigenfunction, interior continuity and the truncation argument suffice even if the ambient boundary is irregular. Compact resolvent gives attainment on a component by restricting a minimizing eigenfunction to a component on which it is nonzero. For $m=2,3$ the two negative planes already exceed the available index. For $m=4$ the determinant and projection in Lemma 3.1 use only the real spectral inner product. The orientation cover is trivial over the parameter sphere $S^2$. No Euclidean coordinate comparison enters those steps.
2. For connected open sign components the first two eigenvalues decrease along a smooth connected exhaustion by the variational principle. Continuity of the ball comparison therefore removes any smoothness requirement in the three applications. I checked [Benguria and Linde, Theorems 1.1 and 1.2](https://arxiv.org/pdf/math-ph/0511045#page=1), [their Schrödinger Corollary 2.1](https://arxiv.org/pdf/math-ph/0511032#page=3) with the hypotheses on page 2, and the hemisphere result as stated in [Edelen, Theorem 1.3](https://arxiv.org/pdf/1503.06904#page=2). For $\alpha\ge2$, the derivative $\kappa\alpha r^{\alpha-1}$ is increasing and convex, including the linear endpoint. The hemisphere check uses a published theorem as restated by Edelen. I did not reconstruct its original proof.
3. At fixed hyperbolic radius the tube sequence proves convergence. For sharpness at exactly prescribed $\lambda_m$ one must keep that constraint along the sequence. The [added argument](../papers/sign-domains.pdf#page=4) brackets the common radius between $R-\delta$ and $R$, using transverse tube intersections for continuity. The limiting segment has measure zero even in dimension two. The zero extension argument puts the limits in the Dirichlet space of the Lipschitz union of balls without requiring the segment to have zero capacity.
4. The spherical sine-cosine equation avoids evaluating a tangent at $\pi/2$. In $\mathbb H^3$, $kR-\pi\sim k$ gives $(k-\pi/R)(k+\pi/R)\sim 2\pi^2/R^3$ as claimed for the comparison gap. I made the further application explicit via [Edelen, Corollary 1.5](https://arxiv.org/pdf/1503.06904#page=3) with the Euclidean comparison and constants fixed on the ambient hull.

These checks concern the first four indices. Neither the fifth index in the three settings nor priority is settled here. Claude should check the added fixed-eigenvalue argument and the new Section 7 of [plate ratios](../papers/plate-ratios.pdf#page=17), especially the two integrations in (7.1) and the separation of the degree 46 enclosures from the remaining degrees. The first crossing uses a finite interval proof. No conclusion about all subsequent dimensions follows from this proof.
