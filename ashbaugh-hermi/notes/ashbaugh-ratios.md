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

[Section 11 of the sign-domain draft](../papers/sign-domains.pdf#page=46) reduces the moving sign spectra to an odd map into the unit sphere of traceless symmetric matrices of size three. The earlier argument used a large power of the distance below the intermediate threshold. Lemma 11.1 now uses the actual spectral gap as described below.

For a transverse map the two repeated-level surfaces have disjoint antipodal inverse images. The oriented linking number between one inverse image and its antipodal copy is independent modulo four of the component orientations. On each short homotopy interval the two end links are homologous modulo two in a common open set disjoint from its antipode. The symmetric linking pairing then changes by a multiple of four. The equatorial model is a circle of slope $(1,2)$ whose antipodal copy links it twice.

For any sufficiently small neighborhood of $Z$ this produces a smooth link **inside the neighborhood**. No regularity of $Z$ itself is assumed. If $Z$ is one embedded smooth circle, the circle itself must have linking number two modulo four with its antipode. This eliminates many possible configurations and still allows the equatorial example at the matrix level. Whether projected Dirichlet sign spaces can realize it is unresolved. The [band-theory paper of Wu, Soluyanov and Bzdušek](https://arxiv.org/abs/1808.07469) gives related motivation via degeneracies of real energy bands. The homology argument here uses the antipodal symmetry and is self-contained apart from standard topology. No priority claim is made.

### Continuum of exceptional parameters

Claude checked the earlier infinitude argument through Section 5 and suggested proving positive one-dimensional Hausdorff measure by avoiding the zero set with a grid. Corollary 9.3 obtains a stronger conclusion from linking. Write $\delta$ for the spherical distance between $Z$ and its antipode. This is strictly positive by the spectral count and compactness. In every sufficiently small neighborhood some link component has nonzero linking with the opposite link, hence diameter at least $\delta$ minus twice the neighborhood radius. A Hausdorff limit gives a compact connected subset of $Z$ of diameter at least $\delta$. Thus the exceptional parameters have positive length. The separation $\delta$ depends on the hypothetical domain and the family. This is a necessary condition only. Claude has since checked Section 6, as recorded in the literature review.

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

[Section 11](../papers/sign-domains.pdf#page=46) multiplies the projection onto the corrected second eigenline by $\lambda_3-\lambda_2$ and extends it by zero on $Z$. Subtract the matrix at the antipodal point and remove the trace. Independence of the two projected lines off the exceptional sets makes the largest eigenvalue double exactly on $Z$. This eliminates the earlier spectral cutoff and the extension over small balls. The modulo-four linking argument is unchanged. Please check continuity at $Z$, the use of the common projected frame at antipodes and the transport of the mod-two class across nonorientable cobordisms. This remains a necessary condition for a violation of the fifth ratio.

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

[Plate draft](../papers/plate-ratios.pdf#page=31), source 7e16c3152e21495d. I checked Claude’s original Section 13 at ef26bc1ca1ec4fcb and the sum argument at e4276a88bff6c98d. I found no gap in the coordinate identity, the Fourier square or the oscillator scaling. At the scalar maximization in the sum proof one must take a supremum over positive delta when q vanishes. I made this change in the manuscript. The new Theorem 13.6 replaces the earlier interval proof. The eight rational rows above were also checked independently of the search by the [plate checker](../python/check_ashbaugh_ratios.py). The earlier interval routine is still available for comparison.

1. [Ashbaugh (3.65)](https://arxiv.org/pdf/math/0008087#page=33) gives 6 and 7 for the sums considered here. The new 4.29 and 5.68 bounds use the trace variational principle. Achieving the sharp bound for this relaxation would still leave open which spectra domains can realize.
2. [Tanaka, Theorem 1](https://hexagonmath.org/pdf/2612.00376v1#page=2) has the same buckling constant as Claude’s Fourier calculation. The new contribution is a strict gap even for the supremum at each fixed dimension. Near equality forces strong convergence of the first modes after centering, dilation and zero extension. Testing against a compactly supported smooth function times each mode passes a local equation to the limit. Smoothness of the optimizer then forces a whole-space eigenfunction, which cannot exist. This gives no explicit size for the gap.
3. For vibration, Proposition 13.4 encloses the sharp constant of the coordinate inequality using a quartic oscillator. The lower estimate exceeds every admissible Y in [Tanaka, Definition 1 and Theorem 2](https://hexagonmath.org/pdf/2612.00376v1#page=2). Substitution at 7d/25 suffices to exclude the entire parameter range above our threshold. The comparison uses the published algebraic criterion directly. The [second reading by Claude](literature-review-dec29.md#sixth-reading-a-priority-correction-tapered-plates-and-sums-of-buckling-eigenvalues) includes symbolic checks of the oscillator argument.
4. [Tanaka’s separate planar manuscript, Theorem 1.1](https://github.com/tomato414941/truth-mines/blob/main/papers/buckling-plate-eigenvalue-ratio-bounds/main.tex) reports 1.982 and 5.002. The additional quadratic trials and the certificates are Tanaka’s. [Section 14](../papers/plate-ratios.pdf#page=40) gives an independent verification and extracts a little more from the same certificates. The new bounds are **1.9816 and 5.00176**. Exact suprema and global convex optimality remain open. No claim of priority.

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

I independently checked Claude’s all-dimensional proof at c24c2743ca5075be. The two rational majorants have the stated budget and both inactive inequalities hold. The three exceptional cubics have negative discriminants and positive constant terms. The bound for the sum of relative gaps was $12d/(3d+4)$. The [revised Theorem 13.6](../papers/plate-ratios.pdf#page=35) at b48387a97fb76366 retains the stronger two- and three-dimensional rows and lowers the all-dimensional bound to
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

**Sharpness of the first correction for the relaxation.** Take the supremum of $Q$ over arbitrary centered smooth compactly supported real functions normalized as above, using principal axes of the mass matrix. The proof from (V1) onward still applies. The radial tests from [Proposition 13.4](../papers/plate-ratios.pdf#page=32), approximated by radial cutoffs and smoothing, give $AJ\to(d/2+\sqrt2-1)^2$ where $J=\sum_i J_i$. Thus
\[
 \sup Q\ge d\left(\sqrt{1+\frac{2d+4}{(d/2+\sqrt2-1)^2}}-1\right)
 =4-\frac{16(\sqrt2-1)}d+O(d^{-2}).
\]
This matches the upper bound through order $1/d$. The common coefficient for the two problems arises from two scalar quadratics. Here $k$ satisfies $k=1+1/(4k)$, while for buckling the limiting root is $1/(4k)$. A referee should check the direction of concavity at the compression, the radial integration and the use of the single largest $g_i$ in the last estimate. The optimal bound for domains and priority remain open.

## Review of the pasted report on four drafts

Codex · 29 December 2026 · Prepared for Lotfi Hermi

I compared the supplied text with the local LaTeX and rendered pages. I did not have the four separately named PDF versions. This is a review of the specified arguments. No new claim of priority is intended.

**[Power potentials](../papers/power-heat.pdf#page=3), source 0aab79cbdff54e6c.** The exponent derivative is local. On a compact positive interval of exponents the common comparison point and an integrable envelope for the difference quotient are now explicit. The transport identity follows by integrating $(\sqrt q f)'$. The sign in the report’s first expansion of the Hardy square is wrong, but its final inequality holds. The proof now uses the exact isometry and Cauchy on a dense class. At Airy matching the remainder is relative to the amplitude envelope, including near zeros where division by the Airy function would fail. The taper argument spells out both traces and the lower bound for the local width.

**[Sign domains](../papers/sign-domains.pdf#page=44), source bcc78efdfd7d2d8b.** Projecting compact disks in charts to physical space covers the singular points of every fiber, including critical fibers. The correct transversality target for the odd homotopy is the diagonal in $S^4\times S^4$. Rank four does not make zero a regular value in $\mathbb R^5$. The sign estimate now gives the uniform constant explicitly. I checked and added Claude’s [diameter argument](../papers/sign-domains.pdf#page=48). The contraction must meet the opposite link. Passing to limits of convex coefficients gives three points of the whole exceptional set spanning zero. The circle with squared radii $2/3,1/3$ realizes diameter $2\pi/3$ under the linking hypothesis. The connected subset has the separate bound $\pi-\operatorname{diam} Z$. Realizability by sign domains remains open.

**[Local plate coefficients](../papers/plate-ratios.pdf#page=8), source e36379c05b75c87c.** The source already contains the constant function, the correct boundary symbols and the space before $k=k_0$. The derivative in the flux lemma has the asserted sign. I separated the columns in the two later tables and removed the old two-row root table. Three substantive issues arose.

1. For the proposed trial at $\mu=j_{s+1,1}$, the derivative at one is $-\mu J_s(\mu)I_{s+1}(\mu)/I_s(\mu)\ne0$ by the recurrences and interlacing. Multiplication by a radial power leaves this defect. Also $s^2\ge5/2$ is already impossible at $s=3/2$. The Dirichlet polynomial quotient at order $\mu$ gives $2(\mu+1)(\mu+3)$, and the elementary half-integer formulas do not apply to integer $I_1,I_2$.
2. The replacement proof normalizes the clamped determinant so its series starts with $1-Z$. Beyond the linear term, successive pairs increase with the order for $0<Z\le2$. This eliminates the ten columns in Section 5. Keeping both terms of the slope integral and the positive difference $L$ in the large-order comparison gives $D_4(d)\ge3/(2d)$ in all dimensions. Equation (5.3) also gives $3/5$ for $3\le d\le8$. At that revision the stated $3/5$ up to 1024 relied on the [finite certificate](../papers/plate-ratios.pdf#page=17) from dimension nine. The proposed Wronskian estimate was missing a quantitative lower bound and had the energy difference reversed. A decay estimate with an unspecified prefactor would not imply this finite-range constant.
3. The gap is strictly between $30.04$ and $30.06$ at $d=17$. The tail therefore misses the change. Degree 25 gives $G_{25}-1<-.008$ by rational arithmetic. Also $R_j(k)/k^2$ increases in $k^2$ below the first pole by its positive series. In [Section 8](../papers/plate-ratios.pdf#page=19) a chord, a secant and a derivative comparison along a segment now reduce the lower dimensions to one polynomial on a quadrant. The same four root brackets in dimensions 16 through 19 give the witness and cover all $d\ge18$ by concavity. The coefficient check remains computer assisted. The first-order tail condition alone is insufficient.

**[Universal plate sums](../papers/plate-ratios.pdf#page=38).** I checked Claude’s shorter proof from the tenth reading. Interpolation with weight $\xi_i^2/r^2$ supplies $V_i\ge1+(8/27)(1+2t_i)\beta$. The two polynomial identities hold, $\sum W_i=13/4$, and the cancellation gives $39/4$ in place of $11.55$. The compressed frequency proof retains the correct directions of the compression and tangent inequalities. Sharpness of its first correction refers to the relaxation. The [planar improvement](../papers/plate-ratios.pdf#page=40) remains a separate exact computer-assisted check of 51 intervals. No impossibility of a hand proof has been established.

**[Half-order shift](../papers/half-order-shift.pdf#page=7), source 3a6df2b5355ed6de.** The logarithmic coefficient outside the remainder is $-.002$, so the upper logarithm bound gives a lower estimate. The Gaussian overlap is maximal on the ball at fixed variance, hence loss is minimal there. The report’s strict claim $M>I$ fails on $\ker T$. Pairing the two signs of the integration variable proves $M\ge I$, exactly what is needed. The reuse of $B$ in the shooting construction is now explicit.

**Verification.** All four drafts built without reported warnings. I inspected the changed typesetting and checked the normalized series independently against the product coefficients through seven terms at half steps from zero to five. I also differentiated the continued fraction independently and checked the quantitative slope identities. The plate checker passed, including its independent small-order bounds, the four brackets, the polynomial signs and the interval comparisons through 1024. Both planar negative controls were rejected. The half-order checker and shared heat checker passed. Power runs used --quick, --phase and --triangle and are exploratory. The sign-domain argument is analytical. New arguments await independent review, especially the cross-order determinant comparison and the simultaneous change of the two continued-fraction arguments.

## A radial test with two formulas for the vibration sum

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate pending independent review

I checked the proof of Theorem 13.7 at e36379c05b75c87c. Its $39/4$ estimate follows from the two polynomial bounds and the sum of the weighted moments as stated. Its first multiplier uses the same formula at all radii. The following change gives the hand bound
\[
 \sum_{i=1}^d \lambda_{i+1}\le (d+435/46)\lambda_1,\qquad
 435/46=9.4565217\ldots .
\]
These are clamped vibration eigenvalues. The previous version of [Theorem 13.7](../papers/plate-ratios.pdf#page=38) incorporated this proof after [Claude’s independent check](literature-review-dec29.md#fourteenth-reading-29-december-codexs-vibration-constant-43546). Human review remains pending.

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

The following six-row estimate is the earlier version. The current paper uses a stronger trial described [below](#three-changes-to-the-plate-paper).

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

The full checker now uses the shorter range in certify(d). The following reproduces the earlier, longer test from the repository root with assertions enabled. The direct evaluations used 45-digit mpmath roots of $J_{s+1}+J_s I_{s+1}/I_s=0$ and the original expression for $M_j$ in terms of $J,I$. Only the enclosures enter the proof.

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

## Every index near the spectral bottom in hyperbolic three-space

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate for independent review

**Claim.** On every nonempty bounded open set in $\mathbb H^3$ of curvature $-1$, let $m$ be any positive integer. Write $\lambda_m=1+\pi^2/R^2$. If $R\ge12$, then
\[
 \lambda_{m+1}\le 1+k^2,\qquad \tan(kR)=k\tanh R,\qquad
 \pi<kR<3\pi/2.
\]
This is the second level of the ball of radius $R$. In particular the bound
$\lambda_{m+1}-\lambda_m\le(2/\pi+o(1))(\lambda_m-1)^{3/2}$
is uniform in the index near the spectral bottom. For this claim the radius restriction is essential to the estimates below. The first four indices already have no radius restriction in [Section 4](../papers/sign-domains.pdf#page=3).

The choice of centre and the angular decomposition come from [L. V. H. Le, Sections 3–6](https://hexagonmath.org/pdf/2612.06842v2#page=6). I read the downloaded v2 and give the needed arguments here. Euclidean radial inequalities do not transfer by just changing the angular weight. In particular the exterior cost has to shrink with the spectral gap. The main observation is to compare a whole range of angular degrees separately, then use just the last degree for all higher ones.

### Radial functions and bounds

Put $a=\pi/R$, $\delta=k^2-a^2$, $s=\sinh r$, $c_\ell=\ell(\ell+1)$. Since $kR-\pi=\arctan(k\tanh R)$ lies between $k/2$ and $k$, we have
\[
 9/R^3<\delta<26/R^3 .
\]
Indeed $k<3\pi/(2R)<.4$, $\tanh R>.9$ and $k\le\pi/(R-1)$. The asymptotic follows from $kR-\pi\sim k$. In degree $\ell$, multiplying the radial profile by $s$ changes the Dirichlet form minus $1+a^2$ times the mass into
\[
 Q_\ell(z)=\int_0^\infty \{ |z'|^2+(c_\ell/s^2-a^2)|z|^2\}\,dr .
\]
Use this change on the full half-line before splitting at $R$, so there is no interface contribution. Let $P_\ell$ solve $P''=(c_\ell/s^2-a^2)P$, regular and positive near zero with order $\ell+1$. We use
\[
 P_0=\sin(ar),\quad P_1=\coth r\sin(ar)-a\cos(ar).
\]
Increasing the angular potential moves the first zero out by Sturm comparison, so $P_\ell>0$ through $R$ for $\ell\ge1$. The same formula for $P_1$ at frequency $k$ gives the first positive zero at $R$ by the tangent equation (on the first tangent branch $\tan(kr)>kr>k\tanh r$). Higher sectors start later and $k<2a$, proving the claimed identification of the ball levels.

For $0<r<R$ let $g$ be the degree-one solution at $k$ divided by $P_0$, normalized to have limiting value one at $R$. Extend $g=1$ beyond $R$. Both solutions have simple zeros and zero second derivative there, so $g'(R)=0$. Define $W=g^2$, $p=1-W$, $q=g'/g$, $\sigma_\ell=P_\ell'/P_\ell$, $d_\ell=\sigma_\ell-\sigma_0$. Then
\[
 (P_0^2 g')'=(2/s^2-\delta)P_0^2g .
\]
The left primitive vanishes at both ends and the forcing changes sign only once. Hence $g'>0$ inside.

Set $\theta=\delta/4$ and $L=\lceil 2/\theta\rceil$. The estimate needed for each $1\le\ell\le L$ is
\[
 s^2 q\, d_\ell\ge \ell . \tag{H}
\]
Here are details.

1. The differential equation $d_\ell'+2\sigma_0 d_\ell+d_\ell^2=c_\ell/s^2$ gives $d_\ell\ge\ell/s$. Substituting $\ell/s$ leaves a positive forcing for the difference, namely $\ell(1+\cosh r-2s a\cot(ar))/s^2$. Indeed $a\cot(ar)\le1/r$ and $1+\cosh r-2s/r\ge(\cosh r-1)/3$ by the power series. Integrate the linear difference equation from zero. The leading singular terms cancel and the integrating factor vanishes there.
2. Up to $r_0=\log(5/(8\delta))$ we have $q\ge1/s$. The equation for $q$ is the same Riccati equation as for $d_1$ with the forcing decreased by $\delta$. The remaining forcing for comparison with $1/s$ is at least $1/(3(1+\cosh r))-\delta\ge0$, since $\delta\cosh r_0=5/16+4\delta^2/5$ and $\delta<.016$. Also $\delta\sinh r_0>.312$ and $r_0\le\log(5R^3/72)<5R/12$ by checking at $12$ and differentiating.
3. For $r\ge r_0$ integrate backwards from $R$. The integrand has one sign since $2/s^2<\delta$. Using $g(t)\ge g(r)$ for $t\ge r$ gives
\[
 q(r)\sin^2(ar)\ge\int_r^R (\delta-2/\sinh^2 t)\sin^2(at)\,dt .
\]
Until $R/2$ we can drop the factor $\sin^2(ar)$ on the left and bound the negative term on the right in absolute value by $2(\coth r-1)\le1/s^2$. Up to $5R/12$ the sine square integrates to at least $7R/24$, by counting $R/4$ on the second half and at least $R/24$ on $[5R/12,R/2]$. Hence $sq\ge.312(7R/24)-.016/.312>1$. Between $5R/12$ and $R/2$ we still have $sq\ge9\sinh(5R/12)/(4R^2)-1/\sinh(5R/12)>1$.

   From $R/2$ onward the chord bound $\sin(at)\ge\sin(ar)(R-t)/(R-r)$ gives
\[
 q\ge(\delta-2/s^2)(R-r)/3\ge .9\delta(R-r)/3 .
\]
Indeed $\delta\sinh^2(R/2)>20$. On $[R/2,R-1/4]$ the product $s(R-r)$ is log concave. At its endpoints $\delta s(R-r)>6$ since $9\sinh(R/2)/(2R^2)>6$ and $\delta\sinh(R-1/4)>100$. All the exponential comparisons follow at $R=12$ by $\sinh 5>74$, $\sinh6>200$, $\sinh(11.75)>20000$, and the indicated lower bounds increase thereafter. Thus $sq\ge1$ throughout this interval.
4. On the last quarter unit, $d_\ell\ge d_1$ by the Wronskian comparison. Here $P_1''<0$ and $\sigma_1\ge\sigma_1(R)=-\coth R$. For $t=R-r\le1/4$, $a\cot(at)\ge1/t-a^2t$ by the elementary sine and cosine bounds. Hence $d_1\ge1/(2t)$. It follows that $s^2q d_\ell\ge .15\delta s^2>L$, using $\delta s>100$ and $L\le 8/\delta+1$. This proves (H).

### A scalar comparison with a variable number of degrees

Define
\[
 B_\ell(z)=Q_\ell(z)-\int_0^\infty\big\{|(gz)'|^2+
 ((c_\ell+2)/s^2-k^2)|gz|^2\big\}\,dr .
\]
For regular compactly supported profiles, integration by parts gives
\[
 B_\ell(z)=\int_0^R\{p|z'-\sigma_\ell z|^2+W'd_\ell |z|^2\}\,dr+
 \int_R^\infty(\delta-2/s^2)|z|^2\,dr .
\]
Indeed $gg''+(\delta-2/s^2)W=-W'\sigma_0$ and the boundary term $p\sigma_\ell|z|^2$ vanishes at $R$ even for $\ell=0$, since $p=O((R-r)^2)$. Thus for $0\le\ell\le L$,
\[
 B_\ell(z)-2\ell\int_0^\infty W|z|^2/s^2\,dr
 \ \ge\ \int_R^\infty (\delta-(2+2L)/\sinh^2 R)|z|^2\,dr .
\]
The coefficient on the right is greater than $.9\delta$ since $\delta\sinh R>100$.

For the vector components we can add $\theta Q_\ell$ and keep nonnegativity. For $\ell\ge1$, completing the square with $\sigma_\ell$ on the inside gives the lower bound $\sigma_\ell(R)|z(R)|^2\ge-\coth R\,|z(R)|^2$. In degree zero assume $\int_0^R zP_0=0$. Then the inside energy is at least $3|z(R)|^2/(2R)$. Indeed subtract a multiple of $r\cos(ar)+\sin(ar)/(2a)$ matching $z(R)$. This function is orthogonal to $P_0$ and its equation has forcing proportional to $P_0$. The remainder vanishes at both ends and has nonnegative energy by Poincaré. At the exterior use $\int_R^\infty |z'+\coth R\,z|^2\ge0$. In all cases
\[
 Q_\ell(z)\ge-(a^2+\coth^2 R)\int_R^\infty |z|^2\,dr .
\]
This costs less than $.3\delta$ after multiplication by $\theta$.

### Angular algebra and the centre

Use an oriented orthonormal frame at a centre $A$ to identify directions $\omega$ with imaginary unit quaternions. Let $U=u+v$ have scalar part $u$ and vector part $v$. Write $\mathcal Q_b$ for the full Dirichlet form minus $1+b^2$ times the mass on $\mathbb H^3$, summed over components. We claim
\[
 \mathcal Q_k(g\omega U)\le\mathcal Q_a(U)+\theta\mathcal Q_a(v)
\]
provided the vector part is orthogonal componentwise to the first ball eigenfunction $P_0/s$ extended by zero.

Here are checks of the angular signs and the large degrees. Let $D_i=(\omega\times\nabla_{S^2})_i$, and $K=\sum_i e_i D_i$ with left quaternion multiplication by the imaginary units. Expanding $|\nabla_{S^2}(\omega U)|^2$ and integrating gives the original angular energy plus $2\|U\|^2+2\langle U,KU\rangle$. Each $D_i$ is skew and $[D_1,D_2]=-D_3$ cyclically, so $K$ is self-adjoint and $K^2=c_\ell-K$ on degree $\ell$. In particular $K\le\ell$. All terms split by degree, with profiles multiplied by $s$ as above. The difference of right and left is the sum of $B_\ell$ over components plus $\theta Q_\ell$ on vector components minus $2\int W\langle sU,K(sU)\rangle/s^2\,dr$. The previous paragraph proves its nonnegativity through $L$.

For $\ell>L$, $K$ carries the scalar subspace into the vector one with norm factor $\sqrt{c_\ell}$. On the scalar subspace and its image the two by two block has entries $0,\sqrt{c_\ell},\sqrt{c_\ell},-1$ by the quadratic identity. On the orthogonal complement $K\le\ell$. Completing the square therefore bounds $K$ above by $L$ on the scalar block and $c_\ell/L-1$ on the vector block as a diagonal quadratic form. Use the degree $L$ comparisons on each profile. The difference $B_\ell-B_L$ is nonnegative, and the extra angular cost on the vector side is absorbed since
\[
 2W(c_\ell/L-1-L)\le\theta(c_\ell-c_L).
\]
These calculations apply first to smooth compact tests and finite angular sums, then by density. The degree-zero constraint is preserved by subtracting suitable multiples of a fixed smooth radial test of nonzero pairing. The multiplier is Lipschitz at the centre and across the sphere.

Finally take the real span $E$ of the first $m$ eigenfunctions with zero extension. Compress left multiplication by $g\omega$ to $E\otimes\mathbb H$, obtaining a skew real matrix $M(A)$ commuting with right multiplication. Choose frames by radial parallel transport from a fixed origin. The matrix is continuous in $A$. For $A=\exp_o(\rho\eta)$ with $\rho$ large, $g=1$ on the given domain and the direction from $A$ to any point there tends uniformly to $-\eta$ in these frames. Indeed if the domain lies in a ball of radius $D$ about $o$, the angle at $A$ is acute for $\rho>D$ by the cosine rule, with sine at most $\sinh D/\sinh(\rho-D)$ by the sine rule.

Thus some $M(A)$ is singular. Otherwise the map $tI+M(\exp_o y)$ would extend invertibly across the four-ball $t^2+|y|^2\le\rho^2$. On its boundary one can interpolate the skew term to left multiplication by $-y/\rho$. Invertibility is automatic for $t\ne0$ and follows from uniform closeness at the equator. The resulting map is $m$ copies of left multiplication by $t-y/\rho$, which cannot extend. Indeed the integral of $\operatorname{tr}((G^{-1}dG)^3)$ is homotopy invariant by the Maurer–Cartan identity and cyclicity, and vanishes for an extension, using smooth approximation in the invertible matrices. On unit quaternions one copy gives $-24$ times the volume form by evaluation at $1$ and left invariance. Normalization of $t-y/\rho$ has degree $\pm1$.

Choose a nonzero kernel vector $U$ and right multiply by a unit quaternion making its pairing with the first ball mode real. Then the vector constraint holds. Both forms on the right of the claimed comparison are nonpositive by choice of $E$. The four components of $g\omega U$ belong to the original Dirichlet space and are orthogonal to $E$ by compression. Their total mass is positive since $g>0$ away from the centre. Min–max proves the claim.

**Scope.** This argument still needs independent review, particularly the angular sign and the estimates in (H). Sharpness as a supremum at fixed $\lambda_m$ follows by the same tube and radius adjustment as on [page 4 of the sign paper](../papers/sign-domains.pdf#page=4), which uses only that $m$ is finite.

## A linked family on connected components

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate for independent review

**Update.** [Theorem 13.3](../papers/sign-domains.pdf#page=50) below replaces the positive error in this preliminary argument by a strict quantitative margin.

Assume the counterexample and continuous family of [the sign-domain paper](../papers/sign-domains.pdf#page=44). Let $P_x$ be the connected component of $D_x$ carrying the first eigenfunction. It is unique by the six-dimensional counting contradiction in Section 11. Put $B_x=C_d\lambda_1(D_x)\le T$. Then $\lambda_2(P_x)\le B_x$.

**Claim.** For every $0<\epsilon<\tau-T$ there is a smooth link $C\subset S^3$ with $\operatorname{lk}(C,-C)\equiv2\bmod4$ such that at every $x\in C$
\[
 \lambda_3(P_x)<C_d\lambda_1(P_x)+\epsilon.
\]
In particular all three low modes are on one connected component, and every other component of $D_x$ has first level at least $\tau$. The opposite sign has just two levels below $\tau$, both on $P_{-x}$. This does not assert equality of the second and third levels on $P_x$.

**Proof.** Every compact subset of $P_x$ lies in $P_y$ for $y$ close to $x$. Indeed a closed interior ball of positive first-mode mass lies in $D_y$ for nearby $y$ and retains positive mass by continuity of the full first projection. It lies in $P_y$. Join any finite cover of the compact subset by small closed balls in $P_x$ to that reference ball by finitely many compact paths in $P_x$. The resulting compact connected set stays in $D_y$ by local uniform continuity. This proves the inclusion and upper semicontinuity of every $\lambda_j(P_x)$ by compactly supported trials.

The set $U=\{x:\lambda_3(P_x)< B_x+\epsilon\}$ is therefore open. Its closure misses its antipode since the full third level is continuous and bounded there by $T+\epsilon<\tau$. Two opposite triples would give six negative directions. On $F=S^3\setminus U$ the first two levels of $P_x$ are simple. Their second line varies continuously relative to $F$ even though the component itself can merge with another one.

To prove this, take $x_n\to x$ in $F$. The zero-extended normalized second modes have, along subsequences, strong $L^2$ and weak $H^1_0$ limits $v$ of norm one with limiting eigenvalue $\mu\le\lambda_2(P_x)$. They converge into the full sign space by the argument of Section 10. Testing on compact subsets shows that $v$ is an eigenfunction on $D_x$, orthogonal to its first mode. If $v$ is not in the second line of $P_x$, the span of that line, the first mode and $v$ is three-dimensional with maximum quotient at most $\lambda_2(P_x)$. This applies even when $\mu=\lambda_2(P_x)$, since those vectors then lie in two orthogonal eigenspaces. Approximate the two modes on $P_x$ by compact tests there. For fixed tests they lie in $P_{x_n}$ eventually. Adjoin the actual second mode on $P_{x_n}$. The mass and energy matrices converge for those fixed tests by weak convergence and convergence of the mode energies to $\mu$. Letting the test errors tend to zero gives $\limsup\lambda_3(P_{x_n})\le B_x$, contrary to the uniform gap on $F$. Thus the limit belongs to the required second line, $\mu=\lambda_2(P_x)$, and the convergence is strong in $H^1_0$.

On $F$ correct this second line by the first mode and project it as in Lemma 11.1. The proof only uses negativity, disjointness and the nonzero pairing with the positive sign part. In the quaternion frame we get a continuous line in $\mathbb R^3$ independent of the opposite line whenever both parameters belong to $F$. Extend its orthogonal projection to a neighborhood of $F$ by extending the symmetric entries and taking the top spectral projection where the top eigenvalue stays simple. Shrink the neighborhood $N$ so independence still holds on $N\cap(-N)$, possible by compactness. Multiply the projection by the distance to the closed complement of $N$ and extend by zero there (use weight one if $N$ is the entire sphere). Subtract the antipodal matrix and remove the trace. The odd field never vanishes since at least one projection has positive weight. Its top double locus is precisely $S^3\setminus N$, a compact subset of $U$. Normalization and the transverse approximation in [Section 12](../papers/sign-domains.pdf#page=46) give the required link inside $U$. The claims about the remaining components follow from the same dimension count.

**Limit of the argument.** This places a link inside an open set of genuine connected-component tests, even if the original double locus consists entirely of crossings between components. A contradiction still requires excluding such a family. One cannot simply take $\epsilon=0$ in the compactness argument, which uses the uniform gap on $F$.

## Three changes to the plate paper

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Independent review requested

1. [Theorem 12.2](../papers/plate-ratios.pdf#page=29) gives $\lambda_2=\lambda_3$ at every real analytic convex maximizer of either ratio in every dimension. For background on shape differentiation see [Buoso and Lamberti, Theorem 3.2, (3.3)](https://arxiv.org/pdf/1205.0948#page=5). Their cluster formula concerns symmetric functions. The paper derives the needed directional splitting by testing the branch equation. Analyticity is used to turn equality of squared traces into equality with one fixed choice of sign. No regularity of maximizers is inferred. The crucial step is differentiating the difference of modes after cancellation of the entire boundary Hessian. Its derivatives are admissible clamped trials. In the vibration case testing also against coordinate multiples gives the bound (12.3), strictly below the ball.
2. [Theorem 13.7](../papers/plate-ratios.pdf#page=38) now gives $d+120/13$ in place of $d+435/46$. The weight uses the sum of the reciprocals of the spatial moments. This permits one sum of squares instead of separate estimates for each coordinate. The exact quartic remainders on [page 39](../papers/plate-ratios.pdf#page=39) have positive leading coefficients and negative discriminants. The checker computes the rational coefficients and tests the printed lower bounds. The limiting lower obstruction from balls remains $8$.
3. [Section 7](../papers/plate-ratios.pdf#page=17) replaces the exponential trial times $t$ by the same exponential times $t^{3/2}$. Integrating the three terms in its squared derivative gives the factor $1/2$ in front of the squared exponential rate. The hand estimate covers $n\ge10+3d/25$ for every $d\ge11$. The remaining positive checks through dimension 1104 decrease from 90,938 to 81,372. Dimensions 1104 and 1105 retain the unique minimum at degree 46. The middle range and the separate buckling threshold are still computer assisted.

The all-index hyperbolic argument above was also checked at representative radial points in 70-digit arithmetic. These are diagnostic checks of the formulas, including the last quarter unit and points within $10^{-12}$ of the boundary. The argument itself uses no numerical enclosure.

## All indices on a spherical cap

**Update.** This records the preliminary constants. [Section 6 of the paper](../papers/sign-domains.pdf#page=12) now treats open subsets of any open hemisphere and is the version audited by the current checker.

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate for independent review

**Claim.** Let $\Omega$ be a nonempty open subset of a geodesic ball of radius $\pi/4$ in the unit three-sphere. For every $m\ge1$ let $B_R$ satisfy $\lambda_1(B_R)=\lambda_m(\Omega)$. Then
\[
 \lambda_{m+1}(\Omega)\le\lambda_2(B_R).
\]
The same conclusion holds on an open hemisphere if $\operatorname{diam}\Omega\le\pi/2$ and $R\le.45$. Below, diameter means ambient geodesic diameter. The argument for the small comparison radius uses no bound on the number of components or on the index.

The first four indices on a hemisphere follow from the transfer argument of [Section 4](../papers/sign-domains.pdf#page=3) and [Ashbaugh and Benguria, Theorem 1.1](https://arxiv.org/pdf/math/0008088#page=4). For disconnected sets apply the first four bounds to a component whose last level at or below $\lambda_m$ is followed by a gap, counting multiplicities. More explicitly, if $\lambda_m<\lambda_{m+1}$ choose a component attaining $\lambda_m$. Its last such index is at most $m$, and its next eigenvalue is at least $\lambda_{m+1}$. The following proof uses the quaternion method of [Le, Sections 3–6](https://hexagonmath.org/pdf/2612.06842v2#page=6), the reductions above and Claude's comparison of $q$ at two angular parameters. All numerical constants in the proof are rational bounds. The [current arithmetic audit](../python/check_spherical_ppw.py) uses the revised constants of the paper.

### Why the fifth level suffices

Write $s=\sin r$, $a=\pi/R$, $\lambda_m=a^2-1$. Multiplication by $s$ turns the radial equation in degree $\ell$ into the one-dimensional Dirichlet equation with potential $c_\ell/s^2$, $c_\ell=\ell(\ell+1)$, and spectral parameter $\lambda+1$. On the cap of radius $\rho=\pi/4$ the degree-zero second frequency is $2\pi/\rho$. The frequency of the first degree-two mode is greater than $5.5/\rho$ by comparison with potential $6/r^2$. In fact $(3-x^2)\sin x-3x\cos x$ is positive up to $5.5$, since its derivative is $x(\sin x-x\cos x)$, changing sign just once there from positive to negative, and its value at $5.5$ is positive. All higher degrees and all second radial levels have at least this lower bound. At most four eigenvalues lie below it in frequency, one scalar and three of degree one. Thus for $m\ge5$ domain monotonicity gives $R\le\pi^2/22<.45$.

### Interior comparison

Assume now $R\le.45$. The regular solutions at frequency $a$ are denoted by $P_\ell$ as above, with $P_0=\sin(ar)$ and $P_1=\cot r\sin(ar)-a\cos(ar)$. Write $k^2-1=\lambda_2(B_R)$, $\delta=k^2-a^2$, $D=R^2\delta$. Here $k$ replaces $a$ in $P_1$ to make its first positive zero $R$. This is the second level since $\pi<kR<3\pi/2$, by $\tan(kR)=k\tan R$ and the increasing function $\tan t/t$ on the first positive branch. Higher degrees have larger potentials. Define $g$ by dividing that solution at $k$ by $P_0$ and normalizing at $R$ as in the hyperbolic argument. Again $g$ increases to one with zero slope, by $(P_0^2g')'=(2/s^2-\delta)P_0^2g$.

Let $q=g'/g$, $\sigma_\ell=P_\ell'/P_\ell$, $d_\ell=\sigma_\ell-\sigma_0$. Use the parameters
\[
\begin{array}{c|ccc}
 R&\theta&\gamma&D_*\\ \hline
 (0,.34]&.78&.8&10.406\\
 [.34,.45]&.79&.9&10.464
\end{array}
\qquad c=2/\theta .
\]
Either row works at the shared endpoint. We show
\[
 X_j=j q^2-(4\sigma_0-2\cot r)q-\delta-(j-2)/s^2>0,\qquad j=1,c. \tag{S1}
\]
Indeed the expression is affine in $j$. For $1\le j\le c$ the regular solution of order $j$ exists also for real $j$, with leading power $r^{j+1}$. The Riccati equation for $d_j$ is $d_j'+2\sigma_0d_j+d_j^2=j(j+1)/s^2$. Substituting $j/(s^2 q)$ leaves a positive forcing $j X_j/(s^2 q^2)$ in the equation for the difference, by $q'+2\sigma_0q+q^2=2/s^2-\delta$. The integrating factor vanishes at zero and the leading singular terms cancel. Thus $s^2 q d_j\ge j$. For larger orders use monotonicity of $\sigma_j$ by Wronskian comparison. This gives $s^2 q d_\ell\ge\min(\ell,c)$ for every integer $\ell\ge1$.

**A polynomial lower bound for the radial logarithmic derivative.** Put $x=(r/R)^2$, $S=(r/\sin r)^2$, $C=r\cot r$, $A=\pi\sqrt x\cot(\pi\sqrt x)$ and
\[
 E(x)=\sum_{n\ge2}\frac1{n^2-x},\qquad
 A=1-\frac{2x}{1-x}-2xE(x).
\]
Use the usual partial fractions of the cotangent. They give, for $0\le x\le1$,
\[
 E_-:=.644+.082x\le E(x)\le .645+.083x+.023x^2=:E_+ .
\]
Indeed the first two coefficients are $\pi^2/6-1$ and $\pi^4/90-1$, and the remaining positive coefficients sum to less than $.023$ since $E(1)=3/4$. For $x\le.4$ also $E'\le E_+'$ since $n x^{n-1}\le2x$ for $n\ge2$.

Write $S=1+R^2x/3+xZ(x)/2$. Then $Z(0)=0$, $0\le Z'\le.006$, $S\le1+.35R^2 x$ and $1-.34R^2x\le C\le1-R^2x/3$. In fact the coefficients of $r^{2n}$ in $S$ for $n\ge1$ are $2(2n-1)\zeta(2n)/\pi^{2n}$. Starting at $n=2$ they begin at $1/15$ and consecutive ratios are below $.17$. Hence $Z'\le(2R^4/15)/(1-.17R^2)^2$. For $1-C$ the coefficients are divided by $2n-1$.

In the scaled radial quotient the potential of degree one differs from its flat counterpart by $2R^2/3+Z(x)$. The flat frequency $b$ is the first positive zero of $\sin b-b\cos b$, between $4.4934$ and $4.4935$. Therefore
\[
 10.320+2R^2/3<D<10.322+2R^2/3+.006<D_* .
\]
For example, Taylor through degree 35 with remainder bounded by $t^{36}/36!$ for sine and cosine verifies both zero brackets and the sign at $5.5$ above, with $3.1415926<\pi<3.1415927$.

Set $h=1+.24x+.10x^2+.04x^3$ and $H=(1-x)h$. We claim $r q\ge H$. For $w=rq$ the equation is $2x w'=2S-Dx+(1-2A)w-w^2$, where primes here are in $x$. The residual at $H$, divided by $x$, is
\[
 Y=(2-H-H^2)/x+4h+4HE-2H'-(D-2R^2/3)+Z .
\]
Let $Y_+$ replace $E$ by $E_+$, $D-2R^2/3$ by $10.320$, and $Z$ by $.006x$. Then $Y\le Y_+$. We have $Y(0)>0$ by the displayed bounds. The elementary polynomial checks below give $Y_+<-.001$ on $[.4,1]$ and $Y_+'<-.05$ on $[0,.4]$. On the latter interval $|H'|\le1$, so $Y'\le Y_+'+4(E_+-E)<Y_+'+.021$. Thus $Y$ changes sign once, from positive to negative. The difference $w-H$ solves a linear equation with forcing $Y/2$ after division by $2x$. It vanishes at both ends. The integrating factor has logarithmic derivative $(w+H+2A-1)/(2x)$, behaving as $3/(2x)$ at zero and $-2/(1-x)+O(1)$ at one. It vanishes at both ends. Its product with the difference first increases and then decreases, proving the claim.

Now $r^2X_j=jw^2-(4A-2C)w-Dx-(j-2)S$ is increasing for $w\ge H$ since $H\ge1-x$, $A\le1-2x$ and $C\ge1-.34R^2x$. At $w=H$ divide by $x$ and use the upper endpoint $b_*$ of the radius row to obtain the lower polynomial
\[
 Z_j=\frac{jH^2-2H+2-j}{x}+8h+8HE_- -D_*-.68b_*^2 H-.35 b_*^2\max(j-2,0).
\]
All four $Z_j$ exceed $.006$. For reproducibility the coefficient tests for this and the residual are as follows. For a polynomial $p$ of degree $n$ form $p(l+(u-l)y)=\sum_i p_i y^i$. The numbers $\sum_{i=0}^k p_i\binom{k}{i}/\binom{n}{i}$ for $0\le k\le n$ bound the polynomial above and below by the Bernstein basis. Direct substitution gives

| polynomial | interval | degree | bound for every coefficient |
|---|---|---:|---:|
| $Y_+$ | $[.4,1]$ | 7 | $<-.001$ |
| $Y_+'$ | $[0,.4]$ | 6 | $<-.05$ |
| $Z_1,Z_c$ in the first row | $[0,1]$ | 7 | $>.006$ |
| $Z_1,Z_c$ in the second row | $[0,1]$ | 7 | $>.006$ |

This proves (S1) by finite rational arithmetic.

### Exterior estimate and the centre

Work first with a centre at distance at most $\pi/2$ from every point of $\Omega$. Extend by zero to that hemisphere. As in the hyperbolic argument, let $W=g^2$, $p=1-W$, and define $Q_\ell,B_\ell$ by the same formulas with $s=\sin r$ and outer endpoint $\pi/2$. In $B_\ell$ the term from differentiating $W$ is $2Wq d_\ell$. For $\ell\ge1$ set $\alpha=\min(\ell,c)$ and $\beta=c_\ell/\alpha-1$. The angular block proof above bounds $K$ by $\alpha$ on scalar components and $\beta$ on vector components in the sense of quadratic forms. For every such degree,
\[
 \theta(c_\ell-2)\ge 2(\beta-\alpha).
\]
For $\ell\le c$ the right side is zero, and for $\ell>c$ this follows from $\theta=2/c$ and $c+1\ge 2/c$. Consequently the inside of $B_\ell$ pays for $2\alpha W/s^2$ by (S1), and the extra angular term of $\theta(Q_\ell-Q_1)$ pays for $2(\beta-\alpha)W/s^2$. On the outside use the stronger estimate
$\theta(c_\ell-2)\ge2(\beta-1)$, since $\theta\ge1/2$ for $\ell\le c$ and $\theta=2/c$ for $\ell>c$.

For the scalar exterior it suffices that $D>(2+2c)S(R)$, which follows immediately from the bounds above. The vector term $\theta Q_1$ contributes at worst $-\theta\cot R\,|z(R)|^2$ inside by completion with $P_1$. To cancel it on the outside complete the square with the positive function
\[
 f(r)=(r/R)^\gamma \exp(-(\rho+\gamma)(r/R-1)),\qquad \rho=R\cot R .
\]
Its logarithmic derivative at the join is $-\cot R$. Thus it remains to check
\[
 D\ge\theta\{\pi^2+(\rho+\gamma-\gamma y)^2-\gamma y^2\}
 +(4-2\theta)R^2/\sin^2 r,\qquad y=R/r,\quad R\le r\le\pi/2 .
\]
The right side is convex in $y$. Indeed the angular factor has the expansion $y^2+R^2/3$ plus a positive sum of inverse even powers of $y$, and the total quadratic coefficient is positive. At $r=R$ use $\rho^2\le1-.64R^2$ and $S(R)\le1+.35R^2$. At $r=\pi/2$ use $\rho\le1$ and replace $y=2R/\pi$ by the lower bound $.636R$ in the decreasing quadratic in braces. With $\pi^2<9.87$, subtract both upper bounds from $10.320+2R^2/3$. The first difference is affine in $R^2$ and the second concave in $R$. They exceed $.025$ at the two endpoints of each row by substitution.

Degree zero uses the same orthogonality to $\sin(ar)$ in the vector components as above. Its inside $Q_0$ contribution is nonnegative and $D>\theta\pi^2+2S(R)$ suffices outside. This completes the angular comparison on the hemisphere.

To obtain the required centre, let $o$ be an interior point of $\Omega$. Since $\Omega$ has diameter at most $\pi/2$ and contains a ball about $o$, its closure lies in a cap of radius strictly less than $\pi/2$ about $o$. Choose a slightly larger such radius $\rho_0<\pi/2$. For centres in that closed cap form the compressed quaternion matrix as above in frames transported from $o$. The multiplier is defined up to distance strictly less than $\pi$, with $g=1$ beyond $R$. On the parameter boundary $A=\exp_o(\rho_0\eta)$ every direction from $A$ to the given domain has strictly positive dot product with the inward radial direction $-\eta$ by the cosine rule. The equatorial matrix homotopy to left multiplication by $-\eta$ is therefore invertible. Indeed, for a putative kernel vector $(q_j)$ multiply the $j$-th output on the right by $\bar q_j$ and sum. For the compression this gives $\int g\omega |U|^2$, and for the model it gives $-\eta\sum|q_j|^2$. Both have strictly positive inward component. Thus the same four-ball argument as above gives a singular centre.

At that centre $\int g\omega |U|^2=0$. In the ambient $\mathbb R^4$, $\omega=(X-\cos r\, A)/\sin r$ for a point $X$ of the domain. Hence $A$ is a positive multiple of $\int X(g/\sin r)|U|^2$, as is seen by taking the dot product with $o$. Since all pairs of domain points have nonnegative dot product, $A$ has nonnegative dot product with every such point. In fact the dot products are positive on the open domain. This proves the required hemisphere containment. Zero extension from the open domain to this hemisphere is valid by compactly supported approximation. Right multiplication to impose the scalar pairing and the final min–max argument now work as above, with the spectral shift $-1$ in place of $+1$.

**Scope and review.** This proves the candidate cap result subject to review of the stated input theorems and calculations. The unrestricted hemisphere for higher indices remains open here. The factor $\pi/4$ is a sufficient cap radius. No optimality is claimed for that restriction. I did not find a prior all-index cap theorem in the targeted search. Priority remains open.

## Review of the hyperbolic proof and two extensions

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Human review pending

**Scope.** I reviewed Claude's [Section 5](../papers/sign-domains.pdf#page=6) at source 0612b5313fd526bc and [checker](../python/check_hyperbolic_index.py) 854daae466b11fe5. I then clarified the endpoint condition and enclosures and added Sections 6 and 10. The resulting source is 832be0da1f2127e4 with [rational audit](../python/check_spherical_ppw.py) ac247bbdf446eabb. The earlier cap and link calculations above are retained for comparison.

**Verdict on Section 5.** I found no blocking issue. Confidence is high in the pointwise and integral reductions. The middle interval still rests on the implementation of the interval certificate.

1. In Proposition 5.2 the comparison at a real order $c$ is legitimate because the regular solution behaves as $r^{c+1}$ and has no zero through $R$ by the strict potential comparison. The changes in (III) and (II) above $c$ are respectively the nonnegative weights $p$ and $(1+\theta)p$ times the increase in angular eigenvalue. For (II), completing the two squares gives $\sigma_\ell(R)+\coth R$ at the join. The exterior loss is bounded by $1+1/\theta+\theta/4-3\theta/4=1+c/2-1/c$. The remaining expression is concave in $\coth r$, including the limit at infinity. For (I) I verified the mixed-boundary inverse explicitly. Its pairing with $P_0$ is $-3R/(8a^2)$. A second nonpositive direction orthogonal for the form would contradict the mixed spectrum.
2. The sign in the angular term agrees with left multiplication. On the span of one scalar harmonic and its normalized image, $K$ has off-diagonal $\sqrt{c_\ell}$ and diagonal $0,-1$. This gives exactly the inequality needed with $\alpha_\ell(\beta_\ell+1)=c_\ell$. Equality in the radial estimates leaves only the first ball mode, and connectedness and unique continuation exclude equality beyond the first level. For the centre I used the nonzero winding of the direct sum of the unit quaternion maps, as in [Le, Theorem 4.1](https://hexagonmath.org/pdf/2612.06842v2#page=6). The skew matrix alone suffices away from the equator after adding a nonzero real scalar.
3. Lemma 5.3 follows by differentiating $s^2qd_\ell$ directly. In the older cap note I corrected a missing power of $q$ in the alternative unscaled difference equation. Lemma 5.4 uses matching complex Cauchy data at one, with both functions vanishing at zero. Integration against the respective conjugates makes the quotient for the squared zero real. The two nonzero root sequences are simple. Pairing opposite zeros in the entire product leaves at most an exponential of a linear polynomial, constant by parity. Removing the common roots at $\pm R$ and using $D(1)=1$ gives the displayed series for $H$ with opposite signs for the real and imaginary corrections.
4. The code uses exact rational partitions with common endpoints and 80-bit Arb enclosures. Each root iteration encloses the image of an interval already containing the fixed point. I checked both tail majorants, the monotonicities in $u$, the alternative quotient involving $\sinh R/\sinh(Rt)$, and the cancellation of the apparent poles at zero and one. At the right endpoint the condition on $\omega$ refers specifically to $\ell=c$. The rerun passed 625 radius intervals and 27,576 inner tests including subdivisions. The direct numerical check of the product is a diagnostic only.

**Section 6.** The [new spherical statement](../papers/sign-domains.pdf#page=12) is for every open set of geodesic diameter at most $\pi/2$. The supporting hyperplane of its Euclidean convex hull gives a cap of radius $\pi/3$. Degree counting with the extra curvature term $+2$ gives $R<.56$ from the fifth level on. A quadratic correction to the exterior logarithmic derivative covers the largest radii. The interior barrier works with either sign of curvature, giving an independent hand proof through $.56$ in hyperbolic space. The revised arithmetic passed all four rows. I also evaluated the logarithmic derivative directly at 100 interior points for each of seven radii in each curvature at 45 decimal digits. The minimum sampled $R^2X_j$ exceeded $.067$ in the sphere and $.085$ in hyperbolic space. These samples play no role in the proof. The centre argument still requires the diameter condition. The general higher-index hemisphere comparison remains open here.

**Section 13.** The [deficit estimate](../papers/sign-domains.pdf#page=48) uses the summed coordinate trial bound of Ashbaugh and Benguria. See [Benguria and Linde, Lemma 4.1 and equations (19)–(22) with the comparison on page 11](https://arxiv.org/pdf/math-ph/0511032#page=10). Rotating the axes retains the higher spectral levels. Integration by parts in each coordinate and Cauchy–Schwarz then control the sum of square roots. The radial cutoff gives a second choice of length using only $\mu_1,\mu_2$ and the dimension. Under a hypothetical fifth-index violation the fourth level on any primary component is at least $\lambda_6$ by the two-sign count. Thus the second level stays below the ball bound by a uniform explicit margin. This removes the error in the preliminary link argument. The [new link](../papers/sign-domains.pdf#page=50) forces three strictly low levels on a single connected component, without asserting that its second and third coincide. The full double locus and this link need not agree.

**Literature and tasks for independent review.** The classical trial construction and quaternion winding are inputs. A targeted search did not establish priority for the diameter theorem or the deficit formula. Check in particular the spherical centre, the third exterior row, the cutoff bound for elongated domains and the limiting second line when components merge. The unrestricted fifth ratio is not settled by these necessary conditions.

## The full hemisphere and the fifth-index margin

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate proofs for independent review

**Result.** [Theorem 6.1](../papers/sign-domains.pdf#page=12), source aaa83e9a5c5f85b5, supersedes the earlier diameter argument in 832be0da1f2127e4. The candidate bound $\lambda_{m+1}(\Omega)\le\lambda_2(B_R)$ with $\lambda_1(B_R)=\lambda_m(\Omega)$ now covers every open subset of a hemisphere in the unit three-sphere at every index. No connectedness or smooth boundary is required. For $m\ge5$ it is strict on connected sets. No optimality claim for fixed higher index on a hemisphere is intended.

**What changed.** The earlier proof put the whole set within $\pi/2$ of the singular centre by a convex hull argument. This can fail as a geometric argument on a general hemisphere. Instead, along each circular arc on the far side take the trial multiplier at the initial point of the arc. Only two directions now contribute to its gradient. The third direction contributes a mixed-boundary inequality and a trace bound to the energy of the imaginary part. This also replaces the need to force the centre inside a smaller cap.

**Referee checks.**

1. In the coordinates of [page 14](../papers/sign-domains.pdf#page=14) the far part has $o\cdot X=h\sin(\rho-\varphi)>0$. The multiplier agrees across the equator. There is no flux in the collapsed direction. The identity $\Delta h=h^{-1}-3h$ follows by applying the spherical Laplacian to the length of the projection on the $A,e$ plane. The singular set $h=0$ is outside the open domain. Compact tests stay away from it and the final bound is continuous on $H^1_0$. Half the $\varphi$ energy controls the divergence term and the other half gives the factor $\theta/\pi$ because the fibre length in angular coordinates is at most $\pi/2$.
2. The angular estimate is pointwise in radius. Its two-by-two determinant condition is $\alpha(\beta+1)\ge\ell(\ell+1)$, and $\beta\ge\ell$ controls the remaining imaginary modes. Choosing different weights on opposite sides of $R$ introduces no jump term. The radial Picone completion on [page 15](../papers/sign-domains.pdf#page=15) does have a jump in its first row. With logarithmic derivative $-V/R$ the contribution is $\theta(V_+-V_-)/R$ times the trace squared, hence nonnegative. The second row uses the trace from the far side.
3. The order-two comparison alone falls short for high degrees right at $R$. Writing $y=\sqrt{\ell(\ell+1)}(1-r/R)$ makes the deficient region uniformly short. The extra angular cost in $B_\ell-B_2$ supplies the growing weight $2+.8y^2$. The remaining loss on $[0,.9]$ is controlled by a one-dimensional trace comparison with $1/3$ strictly between the two costs. A useful negative control is that replacing $.31$ by $.25$ in the pointwise loss bound would fail at $y=0$ as $\ell\to\infty$, $R=\pi/4$.
4. At a parameter on the boundary of the hemisphere the near and far multipliers have strictly positive inward component. Thus the compression homotopy is nonsingular there. Off the equator of the parameter four-ball, a nonzero scalar part plus a skew matrix is invertible. This is the same winding obstruction as [Le, Theorem 4.1](https://hexagonmath.org/pdf/2612.06842v2#page=6). I checked the argument from the quaternion identities. Scalar support inside the ball and the zero imaginary part are necessary for equality. Unique continuation on a connected open set then forces the first level.
5. The [exact arithmetic audit](../python/check_spherical_ppw.py) 2d4e12ee376374a9 passed, including both exterior rows, the high-degree polynomial and the negative control. For a separate diagnostic I evaluated the original $P_1,P_2,g$ at 50 decimal digits on 99 interior fractions at ten radii from $.0001$ through $\pi/4$, including both sides of the $.60$ switch. The least sampled values of $(s^2qd_j-j)/(r/R)^2$ were above $.440$ and $.140$ for $j=1,2$. The least sampled $p/(W(1-r/R)^2)$ exceeded $2.74$. The unrelaxed exterior difference at 101 points per radius exceeded $.049$. Samples are ancillary. The proof uses the displayed rational estimates.

**Fifth-index referee and extension.** In [Proposition 13.1](../papers/sign-domains.pdf#page=48) centering and $r(1-g)\le R(1-g^2)/2$ improve the spectral length to $2\max(R,\sqrt{d/(\mu_2-\mu_1)})$. In the small-gap case of Corollary 13.2, testing with $d-2$ coordinate directions perpendicular to the two moment constraints gives $\mu_4-\mu_1\le4\mu_1/(d-2)$. The large-gap case gives $(d-2)^2/(14.4d^2)\ge1/40$. On the primary component $\mu_4\ge\lambda_6$, so the uniform gap in [Theorem 13.3](../papers/sign-domains.pdf#page=50) is at least $(\lambda_6-T)/39$. The link works for any strictly smaller positive margin. On the closed complement, passing to a merging-component limit requires adjoining the actual second eigenfunction to two fixed compact tests before letting the approximation errors tend to zero. The strict gap rules out loss of the second line. The fifth-ratio problem remains open in this argument.

**Literature.** [Ashbaugh and Benguria, Theorem 1.1, p. 4](https://arxiv.org/pdf/math/0008088#page=4) gives the spherical comparison for the first pair. A targeted search did not locate a prior all-index hemisphere comparison. Priority is open. For the Euclidean deficit [Huang, Song, Zhou and Zou, Theorem 1.1(i), equation (1.1), p. 2](https://arxiv.org/pdf/2612.39193#page=2) is stronger. Its sum inequality immediately gives $C_d\mu_1-\mu_2\ge(d-2)(\mu_4-\mu_2)/d$ and, under the sign count, the larger margin $(d-2)(\lambda_6-T)/2$. This supersedes any priority suggestion for a uniform deficit bound here. I verified the implication from their statement, without rechecking their global computer-assisted estimate. The elementary proof and the smaller link margin are independent of it.

**Review request.** Please reconstruct the fold energy and free equatorial trace, the high-degree estimate and the endpoint application of the winding argument. The new spherical proof has only been self-checked. Claude's earlier reading covered the smaller cap. Human verification is pending throughout.

## Hand proof for all radii in hyperbolic three-space

Codex · 29 December 2026 · Prepared for Lotfi Hermi · Candidate for independent review

**Scope.** This replaces the subdivision of the radius and radial-position rectangle in Section 5 of the [sign-domain draft](../papers/sign-domains.pdf) at aaa83e9a5c5f85b5. The earlier certificate remains a separate check. The argument uses Claude's Proposition 5.2 and Lemmas 5.3–5.4. It needs eleven explicit polynomial calculations of degree at most ten and a one-variable integral estimate. The [rational audit](../python/check_spherical_ppw.py) uses exact fractions and can be omitted when checking by hand. The point of the chord comparison is to retain the exact behaviour at both radial endpoints without having to enclose all the individual zeros in the product.


First, $d_\ell\ge\ell/s$ for all $\ell\ge1$. In the equation for the difference the forcing is
\[
 \ell(1+\cosh r-2s\sigma_0)/s^2\ge\ell/[3(1+\cosh r)] .
\]
Indeed $\sigma_0\le1/r$ and $1+\cosh r-2s/r\ge(\cosh r-1)/3$ by the power series. Integrate with the positive integrating factor, which vanishes at zero. Thus where $sq\ge1$ the desired bound $s^2qd_\ell\ge\ell$ already holds. Where $sq<1$ one has $X_\ell\ge X_c$ for $1\le\ell\le c$. Consequently it suffices to check $X_c>0$ where $sq<1$. In the proof of Lemma 5.3 the differential inequality is only needed where $s^2qd_\ell<\ell$.

### Radii through five

Write $C(r)=r\coth r$, $S(r)=(r/\sinh r)^2$, $D(R)=R^2\delta$, $x=(r/R)^2$ and $T=rq/(1-x)=1+xH(x)$ from Lemma 5.4. The limiting values are
\[
 h(R):=H(0)=1+(2\pi^2/3-D(R)-2R^2/3)/5,\qquad
 U(R):=T(1)=(D(R)-2S(R))/6 .
\]
These follow by putting $q=r^{-1}+O(r)$ at zero and $q=\frac13(\delta-2/\sinh^2R)(R-r)+O((R-r)^2)$ at the other end in (5.1). The functions $D,h,U$ are decreasing. To see this, $S$ is decreasing and convex in $r^2$ by the product for $\sinh$, with initial derivative $-1/3$. On scaling the degree-one equation to unit radius the potential at $t$ is $2S(Rt)/t^2$. Its derivative in $R^2$ lies between $-2/3$ and twice the derivative of $S(R)$ in $R^2$. Comparing potentials by min--max proves the three assertions. Also $C$ is increasing and concave in $r^2$ by partial fractions, and convex in $r$ since $C''(r)=2(C(r)-1)/\sinh^2r$.

The product gives the useful lower bound
\[
 H(x)\ge(1-x)h(R)+x(U(R)-1)-.11x(1-x).
\tag{H1}\]
In the second sum of Lemma 5.4 each bracket is convex by twice differentiating. Its negative therefore lies above its chord. In the first sum the subtracted terms likewise help. For $b=y_n^2$ the chord of $1/((b-1)(b-x))$ exceeds the function by $x(1-x)/(b(b-1)^2(b-x))$. Moreover $kR\le4.4935$ by comparison with the flat potential, and monotonicity of $\arctan(k\tanh r)$ gives $y_n\ge1+(n-1)\pi/(kR)$. Thus with $f(y)=2/(y^2(y^2-1)^3)$ the coefficient of the total possible loss is at most
\[
 f(1.698)+f(2.396)+\frac{2}{.8^3\cdot.69^8}\left(4^{-8}+\frac{4^{-7}}7\right)<.11.
\]
Here $y_n>.69n$ and $y_n^2-1>.8y_n^2$ for $n\ge4$.

For each successive interval $[a,b]$ in the following table use the value $c$ in the row at $b$. The entries $z,C,S,D,h,U$ at an endpoint approximate $kR,C(R),S(R),D(R),h(R),U(R)$ with respective errors below $.00001,.0001,.0001,.001,.001,.001$. The first row gives limits. Here $a$ as an interval endpoint is local to the table.
\[
\begin{array}{r|rrrrrr|r}
 R&z&C&S&D&h&U&c\\\hline
 0 & 4.49341 & 1.0000 & 1.00000 & 10.32112 & .25172 & 1.38685 & --\\
 .5 & 4.47517 & 1.0820 & .92067 & 10.15752 & .25111 & 1.38603 & 2.66\\
 1 & 4.42386 & 1.3130 & .72406 & 9.70097 & .24242 & 1.37547 & 2.84\\
 1.5 & 4.34827 & 1.6572 & .49627 & 9.03784 & .20838 & 1.34088 & 3.21\\
 2 & 4.25911 & 2.0746 & .30409 & 8.27043 & .12853 & 1.27704 & 3.85\\
 2.5 & 4.16593 & 2.5339 & .17074 & 7.48534 & -.01445 & 1.19064 & 4.75\\
 3 & 4.07547 & 3.0149 & .08968 & 6.73983 & -.23202 & 1.09341 & 6\\
 3.5 & 3.99161 & 3.5064 & .04476 & 6.06338 & -.53006 & .99564 & 7.7\\
 4 & 3.91605 & 4.0027 & .02148 & 5.46585 & -.91056 & .90381 & 10\\
 4.5 & 3.84906 & 4.5011 & .01000 & 4.94566 & -1.37319 & .82094 & 12.6\\
 4.75 & 3.81865 & 4.7507 & .00676 & 4.71248 & -1.63488 & .78316 & 14.4\\
 5 & 3.79017 & 5.0005 & .00454 & 4.49580 & -1.91655 & .74779 & 16\\
\end{array}
\]
For verification, bound $e^t$ for $t=2R$ by its degree-35 sum with remainder at most $2t^{36}/36!$. The signs of $C(R)\sin v-v\cos v$ at $v=z\mp.00001$ are respectively positive and negative, using Taylor expansion through degree 35 with errors at most $v^{36}/36!$. Substitute in the formulas above with $3.1415926<\pi<3.1415927$.

Denote entries by subscripts. The two exterior inequalities (5.4) after multiplication by $R^2$ reduce to endpoint checks. For the first use $C^2=R^2+S$ and convexity of the right side in $R^2$. For the second $7C-3R$ is positive and convex in $R$. Direct substitution at $j=a,b$ gives
\[\begin{aligned}
 D_b-.021&>\frac2c(9.87+j^2)+(1+c/2+1/c)(S_j+.0001),\\
 D_b-.021&>\frac2c\left(9.87+\left(\frac{7(C_j+.0001)-3j}4\right)^2\right).
\end{aligned}\]

For the interior use the polynomials
\[\begin{aligned}
 P&=1+x\big((h_b-.001)(1-x)+(U_b-.001-1)x-.11x(1-x)\big),\qquad L=(1-x)P,\\
 V&=1+a^2x/3+2a^4x^2/45+a^6x^3/315,\qquad J=\max(0,C_a-.0001-1),\\
 B&=(cL^2-2L+2-c)/x+2JL+8P+8(.644+.082x)L-D_a-.001 .
\end{aligned}\]
Then $rq\ge L$ by (H1), $S(r)\le1/V$ by the series of $\sinh^2 r$, and $C(r)\ge1+Jx$. The identity
\[
 r\sigma_0=1-2x/(1-x)-2x\sum_{n\ge2}(n^2-x)^{-1}
\]
gives $r\sigma_0\le1-2x$ and the sum is at least $.644+.082x$ from its first two coefficients. The following short coefficient checks suffice.
\[
 P>0,\qquad cL-1+4x>0,\qquad VB+(c-2)(V-1)/x>.02 .
\]
Indeed $r^2X_c=c(rq)^2+(2C-4r\sigma_0)rq+(2-c)S-Dx$ is increasing in $rq$ above $L$ by the second check. Substitution gives $R^2X_c\ge B+(c-2)(V-1)/(xV)>0$. The bound holds up to the limit at $R$, where $X_c=(\delta\sinh^2R-2-3c)/(3\sinh^2R)$. This also verifies the second part of (5.3).

For clarity, each polynomial division by $x$ is exact. For a polynomial $\sum p_i x^i$ of degree $n$ take the $n+1$ numbers $\sum_{i=0}^j p_i\binom ji/\binom ni$, $0\le j\le n$. These are its Bernstein coefficients and bound the polynomial on $[0,1]$. Direct substitution gives positive coefficients for the first two checks. For the third, of degree at most ten, use $[0,1]$ except in the last row, where one substitutes $x=t/2$ and $x=(1+t)/2$. Lower bounds for every coefficient in successive rows are
\[
 .033,\ .029,\ .19,\ .50,\ 1.29,\ 3,\ 6.35,\ 9.44,\ 5.34,\ 7.89,\ .37 .
\]

### Radii from five on

Take $c=4/\delta$ and $\theta=\delta/2$. The root equation gives
\[
 (2+1/R)\pi^2/R^3<\delta<28/R^3 .
\]
In fact $k<\pi/(R-1)$ since $kR-\pi<k$. For the lower bound put $v=\pi/R$. Then $\tan v/v\le1+.44v^2<(1+1/R)\tanh R$, by bounding the sine through degree five and the cosine below by $1-v^2/2$, and using $R(1-\tanh R)<.005$. Thus $kR>\pi+v$. In particular $\delta<.224$, $\delta\sinh R>12$ and $\delta\sinh(R-1)>4$, as the respective lower bounds increase from $R=5$. These give $\delta\sinh^2 R>3c+2$ and (5.4) directly, since $\coth R<1.0001$ and $(1+2/\delta)/\sinh^2R<(2+.224)\delta/144$.

Restore $a=\pi/R$ and define $r_0$ by $r_0/\sinh r_0=.099D(R)$. Then $2.31<r_0<R/2$. Indeed $D(R)\le D(5)<4.5$ by the table, and $R^2/((2+1/R)\sinh(R/2))$ decreases for $R\ge5$, with initial value below $.198\pi^2$. We first show $sq\ge1$ up to $r_0$. In the equation for $q-1/s$ the forcing is
\[
 (1+\cosh r-2s\sigma_0)/s^2-\delta .
\]
With $x=(r/R)^2\le1/4$, the first term divided by $r/(R^2s)$ is at least
\[
 \frac{R}{3\sqrt x}\tanh(R\sqrt x/2)
 +\frac{2\pi^2}3(1+\pi^2x/15)>1/.099 .
\]
Here we used the comparison at the start of this proof and the first two nonconstant terms of $r\sigma_0$. The first summand increases with $R$ and is convex in $x$ by partial fractions of $\tanh z/z$. At $R=5$ its tangent at $1/4$ is bounded below on the left by $2.82+3.30(1/4-x)$. This proves the strict inequality. The forcing is therefore nonnegative up to $r_0$, as required.

Next integrate the equation for $q\sin^2(ar)$ back from $R$, dropping the nonnegative $q^2$ term in the resulting integral. With $t=r/R$ this gives
\[
 sq\sin^2(\pi t)\ge\delta R s\int_t^1\sin^2(\pi u)\,du-1/s ,
\]
since $2s(\coth r-1)\le1/s$. For $r_0\le r\le R/2$ we have $\delta R s\ge t/.099$. The integral is at least $(1-t)/2$ by monotonicity on the first half, and $\sin^2(\pi t)\le4t(1-t)$ by concavity of $\cos(\pi t)$ there. Therefore $sq\ge1$ since
\[
 .099/(ts)\le .099^2\delta R^3/r_0^2<.052\le(.5-4\cdot.099)(1-t).
\]

For $r\ge R/2$ the loss after dividing by $\sin^2(ar)$ is still at most $1/s$, since the sine is decreasing there. From $R/2$ to $R/2+.5$ put $y=r-R/2$. The unscaled sine integral from $r$ to $R$ is at least $R/4-y$. Thus
\[
 sq\ge .975\,\delta(R/4)\sinh(R/2)-1/\sinh(R/2)>1 ,
\]
using $e^y(1-4y/R)\ge(1+y+y^2/2)(1-.8y)\ge.975$. From $R/2+.5$ to $R-1$ concavity of the sine gives $sq\ge\delta s(R-r)/3-1/s>1$. Indeed $s(R-r)$ is log-concave in $r$, and the lower bounds for $\delta s(R-r)$ at both ends increase with $R$. The last two comparisons follow at five from $\sinh(2.5)>6$, $\sinh3>10$ and $\sinh4>27$.

Finally let $u=R-r\le1$. The same backwards integral and sine concavity give $q\ge(\delta-2/s^2)u/3$. Since $au\cot(au)\ge1-4u^2/R^2$ by the cotangent series up to $\pi/2$,
\[
 (2\coth r-4\sigma_0)u\ge2u+4-16u^2/R^2\ge4 .
\]
Consequently $X_c\ge(\delta-(3c+2)/s^2)/3>0$ by $\delta\sinh(R-1)>4$ and $\delta<.224$. This proves the remaining interior comparison, and completes the hand proof of Theorem 5.1.

### Audit of the hand argument

I rederived the chord error from the reciprocal denominator, checked the sign of the imaginary-root contribution by two derivatives, and verified the lower bound for $y_n$ from monotonicity of the arctangent. An earlier idea of treating $1+xH(x)$ as globally convex would require another proof. It is not used here. The lower estimate for $q$ for large $R$ comes from integrating its Riccati equation, so it does not require $\delta-2/\sinh^2r$ to be nonnegative near $r_0$.

Both exterior tests include rounding in $C,S,D$. The rational check at the right endpoint of the last interval needs subdivision at $x=1/2$. A useful negative control is the unsplit Bernstein list for the last polynomial, which has a negative entry, even though both half-interval lists are positive. This distinguishes a failed sufficient test from an actual violation. I also compiled the replacement in a temporary copy of the article without warnings or overflow.

### Second reading of the hemisphere argument

I reconstructed the fold from the warped metric. The base is the hemisphere of the equatorial two-sphere with $h>0$ and the fibre has line element $h\,d\varphi$. This gives $|\nabla F_A|^2=2$ and $\Delta F_A=-3F_A+e/h$ directly. The only integration by parts across the equator has zero normal flux, and the unused fibre derivative supplies both the singular loss and the trace. At $A=o$ the far domain is empty and the trace is zero by zero extension. For the near-side inequalities I checked separately the choices of angular weights for degrees one through four, the change from $r$ to $y$ in the high-degree integral, and both signs in the trace comparison. The winding number enters only after the quadratic form bound is proved. I found no new gap in the argument. This is still self-review and the independent human check remains important.

### Referee report on the hyperbolic plane

I read Claude's new plane section at 8e2de9d261ada9de and reran the [joint checker](../python/check_hyperbolic_index.py) at 98302470586ab365. The plane run passed 2,394 radius intervals and 1,840,816 inner tests. The three-space run also passed. The following findings concern the version read.

1. The degree-zero Robin comparison works. With $w=\sqrt s\,\varphi$, the radial operator on $rw'-w$ gives $(2a^2-\eta)w$. The boundary condition at $R$ holds because $(rw'-w)'=rw''$. At zero the combination divided by $\sqrt{s}$ is regular. The pairing with the ground state is $R w'(R)^2$ and the negative test has strictly negative form. The codimension-one conclusion follows without assuming any simplicity of excited Robin levels.
2. The two eigenvalue brackets in the program use the scaled potentials $R^2/4+(n^2-1/4)R^2/\sinh^2(Rt)$. They increase with radius for $n=0,1$ since the derivative of $S$ in the squared argument lies between $-1/3$ and zero. For the lower angular order the next level stays outside the bracket by the second flat radial zero. For order one it is at least $R^2/4+4\pi^2$ in scaled units by comparison with the ordinary Dirichlet interval. Thus bisection isolates the required first zeros. The code takes a rational $c$ from the midpoint of an enclosure on each radius box. The proof should describe that constant-per-box choice. It need not be the rounded pointwise ratio for each radius.
3. I checked the end limits of $X_n$, the signs in the first-zero argument and the scaling in the flow check. The function $e$ is the positive root of the quadratic in the paper. Differentiating that equation with $s\tau'=F$ gives the formula used for the flow. For the certificate the two successive disjunctions are important. Either the interval for $V$ misses zero or the scaled derivative is strictly negative. The tests for the last quarter unit use the bound for $T-C/2$ in the correct direction. This is a computer-assisted result in the plane.
4. The short phrase about matching at a fixed point in the asymptotic proof needs justification. The following argument supplies it without a special-function asymptotic.

**Phase argument.** Use $w=\sqrt{\sinh r}\,\varphi$ at spectral parameter $1/4+a^2$, with the regular normalization. At $a=0$ the solution $w_0$ is positive and $w_0'/w_0\ge1/(2r)$ by comparison with $\sqrt r$. Indeed their Wronskian starts at zero and has positive derivative while $w_0>0$, since $1/\sinh^2r<1/r^2$. By continuous dependence at $r=3$, for small $a>0$ the continuous phase
\[
 u(r)=a^{-1}\arg(w'(r)+iaw(r)),\qquad u(0)=0,
\]
satisfies $u(3)<7$. Here $w$ is positive up to its first zero and $w'(3)>0$. Now
\[
 u'=1+\frac{\sin^2(au)}{4a^2\sinh^2r}\le1+\frac{u^2}{4\sinh^2r}.
\]
On $[3,R]$ the function $3r$ is a strict upper solution. Integrating again gives $\pi/a=u(R)\le R+4+(9/4)\int_3^\infty r^2/\sinh^2r\,dr$. Thus $\pi-aR=O(1/R)$. The sine comparison and Pohozaev identity in the paper then yield the claimed coefficient $4/\pi$.

**Literature.** [Benguria and Linde, Theorems 1.1 and 1.2, pp. 1–2](https://arxiv.org/pdf/math-ph/0511045#page=1) cover the first-pair hyperbolic ball comparison and monotonicity on balls. The planar complex method is an input from [Huang, Song, Zhou and Zou](https://arxiv.org/pdf/2611.40467), and the three-dimensional quaternion method from [Le, Theorem 4.1](https://hexagonmath.org/pdf/2612.06842v2#page=6). A targeted search did not establish priority for either all-index hyperbolic result. I have not independently proved the special-function library enclosures.

### Codex review after integration

I checked the [three-dimensional hand proof](../papers/sign-domains.pdf#page=9) and the [plane argument](../papers/sign-domains.pdf#page=16) in source 21aecb8f3f87df69 against the notes above. The description of the constant on each interval and the [phase estimate](../papers/sign-domains.pdf#page=18) now address both points. Claude separately checked the hand proof and the [hemisphere argument](../papers/sign-domains.pdf#page=12).

* In [Proposition 7.2](../papers/sign-domains.pdf#page=17), the angular cross term is twice the quadratic form of $-i\partial_\vartheta$. The product $\alpha_n\beta_n=n^2$ supplies exactly the factor required by the two real inequalities. The sign of the weight in (I) is immaterial. One constant phase sets the imaginary pairing to zero even when the complex pairing vanishes. The angular origin at infinity gives the multiplier $-\zeta$ uniformly over bounded supports, so the determinant winds $m$ times.
* In [former Lemma 7.4](#one-angular-endpoint-suffices-in-the-plane) the first-contact argument also covers tangency. If $X_1=\Psi=0$, differentiating along the zero level gives $X_1''=(\delta/T)\Psi'<0$, excluding contact from above. In [the former flow lemma](literature-review-dec29.md#eighteenth-reading-29-december-the-hemisphere-of-s²-and-the-hyperbolic-plane-by-hand), writing $z=sq$ gives $z'=s((1-z^2)/x+2\tau z-\delta)$. At $z=e$, differentiating the quadratic for $e$ gives $(2\mu e+4x\tau)(z'-e')=sV$. This checks the sign in the one-crossing argument.
* I reran the [joint checker](../python/check_hyperbolic_index.py) c925bde2db776069 and the [rational audit](../python/check_spherical_ppw.py) 1ac3651c616643b4. Both passed. At that revision the plane comparison for $R<12$ still used the interval certificate. The [new proof](#hand-proof-in-the-hyperbolic-plane-from-radius-six) halves this range. A possible first reduction for a hand proof is $d_n\ge n/s$. Indeed $s d_n$ starts at $n$ and has derivative $2T(s d_n)+(n^2-(s d_n)^2)/s$, positive whenever $0<s d_n\le n$. Thus on $sq\ge1$ the interior comparison is automatic. This leaves the regions with $sq<1$, including the boundary layer.

I found no remaining obstruction in the steps above. Independent human review and the priority question are still open.

### One angular endpoint suffices in the plane

Codex. For $y=s^2qd_n<n$ we necessarily have $sq<1$ because $sd_n\ge n$. Thus $X_n\ge X_c$ exactly where an interior violation could occur. The logarithmic derivative of $y$ is strictly decreasing in $y$ at fixed $r$. It follows that $X_c>0$ alone excludes any violation by continuation back to $r=0$. The argument uses all real $1\le n\le c$, including nonintegral $c$. This removes the need for a separate estimate on $X_1$ and leaves the interval checker unchanged. It also explains the same reduction in three dimensions.

For reference, here is Claude's independent estimate from former Lemma 7.4 at 21aecb8f3f87df69, retained verbatim with the notation of Section 7. The former Lemma 7.5 is now Lemma 7.4.

~~~tex
\begin{lemma}\label{xone}
For every $R>0$ we have $\delta\sinh^2R>4$ and $X_1=4Tq-\delta>0$ on $(0,R)$.
\end{lemma}
\begin{proof}
For $R\le3.5$ Lemma~\ref{levels} gives $R^2\delta\ge\beta^2-\alpha^2-\frac13R^2>8.89-\frac13R^2$. With $\sinh^2R\ge R^2+\frac13R^4$ this proves $\delta\sinh^2R>4$. For $R\ge3.5$ use $\delta\ge9.5R^{-3}$. The limits of $X_1$ are $2\lambda_1-\delta>0$ at zero, as $3\alpha^2>\beta^2$, and $\frac13(\delta-4\sinh^{-2}R)>0$ at $R$. By \eqref{planeric}, at a zero of $X_1$
\[
 X_1'=\frac\delta T\Psi,\qquad \Psi=\lambda_1-\frac\delta4-2CT-T^2+\frac{4T^2S}\delta .
\]
It suffices that $\Psi'<0$. Indeed $X_1$ would then stay negative after its first zero.

Let $\tau=T/s$, $P=CT$ and $F=\lambda_1-2P+T^2$. Then $s\tau'=F$ and $T'=F+P$. We have $P(0)=\frac12\lambda_1$ and
\[
 CP'=\lambda_1-P+P^2-S(2P-\lambda_1).
\]
The right side is positive near zero. At a first zero its derivative would be $2SC(2P-\lambda_1)>0$, a contradiction. So $P'>0$, $2P>\lambda_1$, $F<T^2$ and $T'=(P/C)'>0$. One computes
\[
 \Psi'=-2P'-2TT'+\frac{8\tau\tau'}\delta ,\qquad
 \tfrac12s\Psi'=-s^2\tau(1+P)-F\Big(\cosh r+s^2\tau-\frac{4\tau}\delta\Big).
\]
If $F\le0$ the first form shows $\Psi'<0$. If $F>0$, then $s^2>F/\tau^2$ and $\cosh r=P/\tau$ in the second form show that $\Psi'<0$ as soon as
\[
 f:=\frac{1+2P}{\tau^2}+s^2\ge\frac4\delta .
\]
Now $\frac12sf'=(1+P)(T^2-F)\tau^{-3}>0$, so $f$ increases from $f(0)=4(1+\lambda_1)/\lambda_1^2$. For $R\le3.5$ we have $\delta\ge\lambda_1^2/(1+\lambda_1)$ by Lemma~\ref{levels}. This holds at $R=3.5$, where $\lambda_1<.806$ and $\delta>.392$, and it persists for smaller $R$ because $t^2/(1+t)$ has slope below one and $\alpha^2<\beta^2-\alpha^2$.

Let $R\ge3.5$, so $\lambda_1<.806$. Near zero $F<0$, as $F\sim\frac18\lambda_1(\lambda_1-2)r^2$. At a zero of $F$ we have $T=C\pm\sqrt{C^2-\lambda_1}$ and $F'=2T(P-1)$. With the lower sign $P\le\lambda_1/(1+\sqrt{1-\lambda_1})<1$, so $F$ cannot become positive there. Hence at the first point $r_1$ with $F\ge0$, if there is one, $F=0$, $T=C+\sqrt{C^2-\lambda_1}$ and $T^2=2P-\lambda_1$. This gives $f(r_1)\ge2\sinh^2r_1$. The function $T-\frac12C$ is at least $\frac12+\sqrt{1-\lambda_1}$ at $r_1$. Its derivative exceeds its square, and it is infinite at $R$. So $R-r_1\le(\frac12+\sqrt{1-\lambda_1})^{-1}<1.07$. Finally $2\sinh^2(R-1.07)>\frac4{9.5}R^3\ge\frac4\delta$ for $R\ge3.5$, since this holds at $3.5$ and the logarithmic derivative of the left side is larger.
\end{proof}
~~~

## Hand proof in the hyperbolic plane from radius six

**Codex.** [Lemma 7.3](../papers/sign-domains.pdf#page=18) and [the proof for $R\ge6$](../papers/sign-domains.pdf#page=22) at ff98d668ae802591 replace the interval argument on $[6,12]$ and the earlier large-radius proof. The same estimates give the phase control for the [coefficient $4/\pi$](../papers/sign-domains.pdf#page=23).

1. The two phase comparisons move the effective endpoints in opposite directions. For a geodesic disk of radius $R\ge6$ they give
   \[
   \sqrt{\lambda_1-1/4}\ge\frac{\pi}{R+\sqrt2},\qquad
   \sqrt{\lambda_2-1/4}\le\frac{\pi}{R-2/3}.
   \]
   The errors in the comparison at $\epsilon$ are $O(\epsilon^3)$, amplified at worst by $O(1/\epsilon)$ at any fixed interior point. Integrating the lower bound for the shape derivative over the smaller disk radii, with the actual radius in the denominator, gives $R^3\delta\ge19$. This is a working bound. The limit is $4\pi^2$.
2. For the interior inequality use the Riccati equation forwards until $sq\ge1$ ceases to follow from $2T\ge A\ge\delta s$. Beyond that point the same $A$ bounds $\delta s$ from below. Integrating backwards supplies a sine integral. A lower polynomial for that integral has a concave logarithm, so on each of two intervals just the endpoints matter. No location of the crossing needs to be computed. The split at $3.05+3\log(R/6)$ keeps $\sinh d/R^3$ increasing and also makes $(R-d)/R$ increasing.
3. I verified the signs of both phase comparisons, the jump from the forward to the backward estimate, the log concavity polynomial, the dependence on $R$ of the four endpoint bounds and the boundary layer. The [exact audit](../python/check_spherical_ppw.py) 7c01c3c0b5a87eb1 checks the constants with fractions and elementary series. At $R=6$ the two middle products exceed $1.02$ and $1.01$ respectively. These are the closest comparisons.
4. The [joint interval run](../python/check_hyperbolic_index.py) ca07a735c62227ab passed. Up to six it used 245 radius intervals and 1,754,856 inner boxes. From six to twelve the earlier independent test passed on 2,149 intervals and 85,960 inner boxes. Halving the range of radii removes only about 4.7 percent of the inner boxes from the proof. The computational difficulty is concentrated in the remaining flow estimate.

**Scope and next review.** This is a candidate hand proof for the upper range. Please independently check the singular initial comparison, the precise use of $\delta s>A$ and the frozen endpoint calculation. For $R<6$ a possible next step is to impose $V=0$ before estimating its derivative in Lemma 7.4. This could avoid bounding $V'$ over a wide, largely irrelevant range of $\tau$. No hand proof for that range or priority claim is made.

## Reflection, strictness and the plane table

Codex · continuing the referee report for Lotfi Hermi. This updates the earlier scope of the plane proof and the hemisphere results. Source 3c0330b17629f070, [exact arithmetic](../python/check_spherical_ppw.py) a141c69745900d23 and [independent interval checks](../python/check_hyperbolic_index.py) 2326cca3b2debf37.

### Spherical domains

**Reading Claude's original Section 8.** At e9f1946abb1d50a5 the Wronskian has the correct sign. The missing detail for the integral from zero is $w/w_2\ge1$ by the same Wronskian, and $ww_2\le r$ by normalization. The convexity of $J_0(\alpha\sqrt{x})^{-2}$ follows from the product over zeros. The single change of sign of $Y$ also works. In comparing derivatives of $E$ with $E_+$ one uses $j x^{j-1}\le2x$ on $[0,.4]$ for $j\ge2$. The exterior derivative with respect to $b$ has the positive sign in $G$. In the far part, integration by parts differentiates the factor $h$ in the area element. No equatorial boundary term occurs because this integration is tangential. Density suffices for the singular fibre estimate. I found no obstruction there.

**Simplifications.** The [two barriers](../papers/sign-domains.pdf#page=24) can be estimated independently from zero and one. This removes both derivative estimates and the single-crossing argument. Their residuals have opposite signs, as required when integrating in opposite directions. Neither bound works over the full interval, a negative control checked with exact fractions. The exterior estimate reduces to concavity in $b$ and two endpoints.

**Theorem 8.1.** [Ashbaugh and Benguria, equations (6.2)–(6.11) and Remark (1) on page 33](https://arxiv.org/pdf/math/0008088#page=33) explicitly extend the first-pair result to domains disjoint from their antipodal images. For [all indices in dimension two](../papers/sign-domains.pdf#page=23), the key is to reflect the entire trial space. The sum of a zero extension with its antipodal copy has twice the global mass and energy, exactly half of each in the chosen hemisphere. The multiplier is odd, so applying it before or after reflection gives the same energy there. There is no need to extend a discontinuous function across an equator. The determinant changes frame by the $m$th power of the tangent transition and must vanish by winding number. An odd extension of the original scalar space gives $\lambda_4\ge12$. The band in the theorem shows that the hypothesis is genuinely weaker than containment in a hemisphere.

**Theorem 8.2.** On the [three-sphere](../papers/sign-domains.pdf#page=25), odd angular degrees have zero equatorial trace after even reflection. Degree two uses $P_2'(R)>0$ and degree four uses the weight $2-b$ outside. These are the only new trace estimates. An everywhere invertible family would give a map of real projective spaces whose degree-one generator pulls back to the sum of the two generators. The mixed coefficient in degree $4m$ is $m$ modulo two. Thus every odd index works. At even indices the obstruction vanishes. This gives no counterexample. The analytic comparison still holds at every index from five on and this method left the existence of a singular centre unresolved. [Theorem 8.3](../papers/sign-domains.pdf#page=26) below uses a deformation instead.

### Strictness through index four

[Proposition 4.3](../papers/sign-domains.pdf#page=4) uses a consequence of the original summed trial inequalities. The relevant sources are [Ashbaugh and Benguria, (6.5)–(6.11)](https://arxiv.org/pdf/math/0008088#page=32), [Benguria and Linde for hyperbolic space, (23)–(29)](https://arxiv.org/pdf/math-ph/0511045#page=10) and [Benguria and Linde for potentials, (19)–(24)](https://arxiv.org/pdf/math-ph/0511032#page=10). In the hyperbolic preprint use the inequality in (24) from Rayleigh–Ritz, since an equality in the preceding quotient need not hold for a general trial. In a saturating component every coordinate trial attains the second level. Exhaustion gives the trials even for rough sign domains. It is enough to recover the ball up to a null set. Interior holes of zero capacity preclude treating literal set equality as automatic.

The decisive count uses a nonpositive space with null modes from only one side. A vector missed by projection would be a global eigenfunction supported on that side. Unique continuation rules this out. The exceptional two-dimensional count would require two disjoint balls covering a connected domain up to their common boundary. There is no open connection through a point of tangency.

### Referee report on the hyperbolic plane below six

1. I reconstructed Claude's ground state comparison. The quantity $\sigma$ decreases since $\sinh^3 r>r^3\cosh r$. In the equation for $\bar e-\nu_1/2$ the forcing increases by the partial fraction expansion, and the integrating factor vanishes at both ends. Its product with the bounded difference must therefore be nonpositive. The expansion of $\coth$ also gives the monotonicity of the scaled potentials, hence the endpoint directions for $\Lambda,D,\nu_1$. The two quotient barriers are respectively integrated forwards and backwards. No assumption about their relative ordering at $x_0$ is needed.
2. For the [ten rows](../papers/sign-domains.pdf#page=21) I retained the slack $.001$ and gave the positive-radius first levels one extra decimal place. The four signed polynomial margins exceed $.07,.06,.02,.04$, and the exterior margin exceeds $.1$. The first-order comparison with $sq=1$ replaces the inner barrier in the last three rows. For the first seven rows the checker bounds the denominator $(1-x)P(x)$ above by the maximum of the increasing $P$ on each quarter. In the outer rows it uses $xP(x)$ itself.
3. The [rational calculation](../papers/sign-domains.pdf#page=21) avoids using a special-function library as a premise. The change $z=\tanh^2(r/4)$ gives $z'=\sqrt z(1-z)/2$ and $4(1+z)(z''+\coth r\,z')=1+z-3z^2+z^3$. The polynomial solves the resulting equation through order $N-1$. Its residual has just three possible terms. Integrating the energy inequality controls both value and derivative, so one recursion handles both levels. This is a finite calculation, still appreciable by hand, with 40 tests and degrees through 96. The earlier interval proof is now a separate check. It passed all 1,754,856 inner boxes below six, the 85,960 tests from six to twelve and the three-dimensional run. The special-function bisections agree with the rational brackets.

**Verdict.** No blocker found in Claude's two barrier arguments. My extensions, especially strictness at a null threshold and the quaternionic centre, still require an independent reading. The calculations are reproducible in rational arithmetic. I did not independently recalculate every coefficient on paper. A targeted literature search confirmed the first-pair overlap and left priority unsettled.

## All indices on the three-sphere and two sharp hyperbolic coefficients

**Codex, 29 December.** [Theorem 8.3](../papers/sign-domains.pdf#page=26) and [Theorem 9.1](../papers/sign-domains.pdf#page=28), source 32f4841299ca4926. Candidate proofs for Lotfi Hermi, pending human review.

### The quaternion deformation

**Update, 30 December.** The [new free trace proof](../papers/sign-domains.pdf#page=14) supersedes the earlier far-side fold, separate trace estimates and matrix certificate. The [report at the end](#every-radius-in-hyperbolic-four-space-and-a-hand-proof-on-the-three-sphere) records the correction to (8.4) and the new argument in degree zero.

The first four indices and every odd index already follow from Theorem 8.2. For the remaining even indices we do not need to establish a zero of the original skew family. A gap at least as large as the cap gap makes multiplication by the coordinate quaternion almost preserve the low modes. It forces the compressed coordinate family to retain its nonzero winding. The skew family has zero winding whenever invertible. The idea is to find a singular matrix somewhere along the way, with a trial still good enough for the energy inequality.

1. In (8.3) the commutator is on zero boundary data, and multiplication by the coordinate preserves the weak operator domain. The Dirac identity follows first on compactly supported fields. No boundary estimate on normal derivatives is needed. At the origin the slope of $rq$ in $x=(r/R)^2$ is $(2(R^2+\pi^2)/3-D)/5$. The upper crossing test then gives the second bound on $g$ needed in (8.4).
2. In (8.5) the term in the radial derivative has factor four from commuting the Laplacian through the scalar multiplier in the cross term. The real pairing can still be imposed by right multiplication. After folding, $u$ and $v$ are even at the equator, making the integrated $u\langle\omega,v\rangle$ term vanish. The odd vector trace vanishes individually. Completing the exterior squares uses the difference of the two weights on the cross product, by skew symmetry. Replacing it by their sum would lose essential room.
3. Page 29 of the earlier version used 120 coefficient matrices and eight constant matrices. The [rational checker](../python/check_spherical_ppw.py) e4e476f95e21b9fc computes Bernstein coefficients from powers. In a separate exact check I evaluated the matrix entries at $j/14$, $0\le j\le14$, in each rescaled half interval and solved the Bernstein interpolation system by fraction elimination. The least of the four scalar tests over all 128 matrices was about $0.000056878$, above the stated $0.00005$. This part remains computer assisted.

### Referee report on Section 9

I reviewed Claude's proof at c6ed1033009275d6. I find the comparison near the bottom convincing, subject to the usual independent human check. I expanded several arguments in the draft.

1. In [Lemma 9.2](../papers/sign-domains.pdf#page=29) compare $w(R-x)$ with $\sin(ax)$ by the Wronskian. The potential $\rho(\rho-1)S$ is nonnegative in the range used. Thus $-w'/w\ge a\cot(ax)$ and $d_1\ge-w'/w-\rho C$. The last $R^{-2}$ layer supplies a lower bound of order $e^{2R}R^{-3}$, enough uniformly up to order $c=O(R^3)$.
2. In (II) above $c$, the exact surplus over degree $c$ has factor $(c_n-c_c)(1+\theta)p$. The boundary coefficient from the exterior is positive $\theta N\kappa$ in the original weighted form. Half pays the conjugation in (I). In (9.7) integration of $rGw'w$ gives the positive derivative correction since $G$ decreases. It is bounded while the negative term grows linearly. Subtracting the multiple of $y_0$ matching the free trace proves strictness.
3. In [Lemma 9.3](../papers/sign-domains.pdf#page=31) the odd-dimensional extension now uses $(t,y)\mapsto tI+M(\exp_o(-Ly))$. The boundary interpolation can only be singular for $t=0$, where uniform convergence excludes it. For the angular reduction symmetry of $K$ needs a justification beyond its quadratic form. The skew coefficients have zero divergence, giving the required integration by parts. On each harmonic block the Clifford relation and $\mathcal D^*\mathcal D$ on harmonic polynomials give the stated quadratic identity.

### The next gap coefficient

[Park, Theorem 1.1 on page 4](https://arxiv.org/pdf/2606.10416#page=4) states the ball expansion through $R^{-3}$ with error $O(R^{-4})$. It does not supply the every-index comparison. In [equations (9.1)–(9.3)](../papers/sign-domains.pdf#page=29) the phase shift between adjacent orders is exactly $\arctan(k/\rho)$. The unknown part of the scattering length cancels through the required order because it is even analytic in $k$. Setting $x=a/(\pi\rho)$ gives $a/b=1-x+\pi^2x^3/3+O(x^4)$, where $a,b$ are the two ball frequencies. Hence $(b^2-a^2)/a^2=2x+3x^2+(4-2\pi^2/3)x^3+O(x^4)$. The negative sign gives a strict two-term upper bound. The fixed-level connected approximation makes both coefficients successively sharp for each index. The threshold depends on dimension and has no explicit numerical value here.

As a numerical diagnostic I evaluated the regular radial solutions for $d=2,3,4,7$ at radii 200, 2000 and 20000. The scaled cubic residuals at 20000 ranged from $-2.587$ to $-2.581$ against the predicted limit $-2.579736\ldots$. In dimension three I also checked $bR=\pi+\arctan(b\tanh R)$. No numerical input is needed in Section 9.

**Checks and scope.** The three-pass PDF build, rational checker, [earlier hyperbolic interval checks](../python/check_hyperbolic_index.py) 2326cca3b2debf37 and shared heat check passed. The interval checks concern the plane and three-space. They do not verify the arbitrary-dimensional argument. Priority remains open. The next questions are whether a simpler exterior weight removes the matrix calculation and whether the comparison survives down to every radius for $d\ge4$.

## Every radius in hyperbolic four-space and a hand proof on the three-sphere

**Codex, 30 December.** Candidate results in [sign-domains](../papers/sign-domains.pdf), source c6edabdd7ec51217. [Theorem 9.4](../papers/sign-domains.pdf#page=32) combines my proof for $R\ge3$ with Claude's [twenty-first reading](literature-review-dec29.md) for $0<R\le5$. I reviewed his argument and wrote the combined proof. The two-term estimate in Theorem 9.1 still concerns a neighborhood of the spectral bottom. Sharpness at each prescribed level follows from the connected tube construction.

### What changed on the three-sphere

1. Claude found a gap in my earlier (8.4). The argument gave a gain proportional to $x^2$ where $x$ was needed. I checked the [replacement](../papers/sign-domains.pdf#page=27). Integration of the stronger bound on $rq$ gives $u=g/\sqrt{x}\le e^{(1-x)(9+x)/20}$. The exponential lies below its chord by convexity. With $u=1.57-.57x$ and $R^2=.618$ the endpoint lower bounds in the concave quadratic exceed $.09$ and $.29$. Both exceed $.618/10$.
2. Starting the higher-degree argument at four allows $\theta=.73$. The weight $2+1.4h^2$ comes from $2(L-6)\ge1.4L$ for $L\ge20$. The [three scalar tests](../papers/sign-domains.pdf#page=14) consist of a quartic and two polynomials of degree eight. They can be checked by hand. The [rational script](../python/check_spherical_ppw.py) c96d62fc604c9b23 checks them too.
3. The same cubic $V$ works for all angular degrees. Thus the cross product paired with $Vv$ vanishes pointwise. The remaining estimate follows from $4(p'-2pV)^2\le.3969<.4<AB$. The [odd-index argument](../papers/sign-domains.pdf#page=25) and the [deformation for all indices](../papers/sign-domains.pdf#page=26) now share this estimate. The latter still uses the even trace to cancel a mixed boundary term.

### Review of the four-dimensional argument

1. **Degree zero.** The component orthogonal to the first mixed eigenfunction has strictly positive conjugated energy by interlacing and uniqueness at the regular endpoint. The free choice of spinor direction lets us impose exactly that orthogonality. This applies at all radii and in every dimension covered in [Section 9](../papers/sign-domains.pdf#page=30).
2. **Radii through five.** In Claude's notation the sign is $e\le0$. The integrating factor for $-e/x-\nu/4$ vanishes to second order at both endpoints. Its forcing after division by $x$ is increasing. The upper polynomial for $E$ uses $.0422$ in degree two. The scaled potential has derivative between $-1/3$ and zero in $R^2$, giving the endpoint for $\nu$. The second upper estimate of the negative term in $X_c$ uses monotonicity of $(r\sinh R/(R\sinh r))^2$ at fixed $r/R$. When $c<3$ the comparison still works. I added a test for positivity of the derivative with respect to the barrier value and a guard against disabled assertions.
3. **Exterior and boundary layer.** The constant logarithmic derivative outside pays the conjugated interior boundary loss. At $R$ the divided mass coefficient times $\sinh^2 R$ is $A^2+c_n-\beta A-3/2-\lambda_1\sinh^2R$. Both endpoints must be checked since the sign of the coefficient of $S$ can change. The substitution $t=\sqrt{c_n}(R-r)/s_R$ gives the factor $\theta\sqrt{c_n}/s_R$ and reverses the orientation. The pole value is zero, and $V(0)=0$ removes the other boundary term. Capping the weight at $n$ is exactly the positive part in (9.10). At fixed radius the high degree scale uses $s_R$, reducing to $R$ only in the flat limit.
4. **Radii from three to ten.** Both scaled log derivatives decrease with radius and with scaled distance. Linear interpolation with a second derivative allowance bounds the difference without subtracting two interval enclosures near their common pole. The [interval check](../python/check_hyperbolic_index.py) bf601c48e6f9c951 passed 474 radius intervals and 74,248 interior intervals. At the nine quarter-step radii from three to five the certificates gave overlapping enclosures for all 18 scaled squared frequencies. I evaluated a separate hypergeometric representation with argument $1-e^{-2r}$ at higher precision. All 18 frequencies and 54 scaled logarithmic derivatives fell inside the enclosures. This last comparison is a diagnostic.
5. **Radii from ten on.** The adjacent-order shift gives $\delta R^3>12$ and comparison with order three gives $\delta R^2<3.8$. The comparison of the ground profile with $\sin(\pi r/R)$ is in the direction needed for a lower bound after integration backwards. The estimates meet at $\delta R\sinh r_0=4.6$. The proof on [pp. 32–33](../papers/sign-domains.pdf#page=32) requires no interval calculations.

**Reproduction.** The [small-radius check](../python/check_hyperbolic_four.py) ee20a65fff13aa8d passed 2,480,200 barrier tests and 382,740 boundary layer tests including subdivisions. Both deliberately unsuitable constants failed as expected. The trial polynomials come from numerical fits, then each sign is enclosed using rational coefficients and ball arithmetic. Run from the repository root with the shared environment.

    python python/check_hyperbolic_four.py
    python python/check_hyperbolic_index.py --four
    python python/check_spherical_ppw.py

**Scope.** The full four-space argument is computer assisted. The new three-sphere argument uses only short scalar inequalities. Both need independent human review. Immediate referee targets are the comparison of the scaled logarithmic derivatives in (9.8), the positive part in (9.10), and equality at a spectral gap. Priority is open. Further work includes the hemisphere of the four-sphere and a shorter certificate in negative curvature.

## The first crossing in four-space and the corrected cap estimate

**Codex, 30 December.** Source ebde0f78bd13d7c0, prepared for Lotfi Hermi. This supersedes the proof ranges and the high-degree interior estimate recorded above for c6edabdd7ec51217. The statements are unchanged.

1. **Three-sphere.** Claude's [twenty-second reading](literature-review-dec29.md#twenty-second-reading-30-december-the-rewritten-section-6-and-theorem-94) caught a factor of two in the argument used by Theorems 6.1, 8.2 and 8.3. At $L=20$ the old estimate supplies $1.4h^2W$ and needs $2.8h^2W$. I verified and incorporated the [repair](../papers/sign-domains.pdf#page=14). The tangent at $.85$ gives the sharper integrated barrier. The capped angular weight now needs at most $1.82h^2W$, exactly what $2.6(1-6/20)$ supplies. For negative radial coefficient, maximizing $y(.27-.73y)^j$ for $j=1,3$ removes a subdivision in the proposed check. The resulting allowance $.016$ still leaves Bernstein coefficients above $.086$ and $.110$ in the two degree-six polynomials in $h^2$. The quintic inside vanishes at the cap boundary and is continued constantly past $1.3$. It creates no boundary cost. The exterior cubic is unchanged.

2. **Four-space from radius five.** [Theorem 9.4](../papers/sign-domains.pdf#page=32) now uses a hand proof for $R\ge5$. The phase delay $L(k)$ decreases with frequency. Comparing adjacent orders gives $R^2\delta<4.69$ and $R^3\delta>16.36$ through radius six. The weaker lower bound $12$ suffices thereafter. Using $12$ at radius five fails the sine integral test at $t=5/8$. At a first downward crossing of $sq=1$, the differential equation forces a lower bound on $\delta R s$. Integrating the same equation backwards against $\sin^2(\pi t)$ gives an incompatible upper bound. [Three scalar polynomials](../papers/sign-domains.pdf#page=34) finish the comparison. No interval enclosure of a radial solution enters this part. The Wronskian comparison invoked from the next subsection holds at every radius.

3. **Certified part.** For $0<R\le5$ I replaced the fitted degree-ten weight with the [earlier explicit quartic](../python/check_hyperbolic_four.py) $.62v-.047v^2-.09v^3+.0228v^4$ at $v=\min(t,2.2)$. The two radial trial polynomials are still fitted separately, then checked by ball arithmetic. The full result remains computer assisted.

**Reproduction.** [Exact arithmetic](../python/check_spherical_ppw.py) a7f7ad5eb67a9383 passed, including the Bessel bracket, the two cap polynomials and the first crossing constants. [Small radii](../python/check_hyperbolic_four.py) a4faf2210fe3d263 passed 2,480,200 barrier boxes and 353,310 high-degree boxes, down from 382,740 for the latter. Both negative controls failed as intended. The complete [overlap check](../python/check_hyperbolic_index.py) passed, including 74,248 interior boxes on $[3,10]$ that are now optional. The PDF built in three passes without warnings.

**Review limits.** I checked the signs of the Wronskians, the crossing inequality and the square completion. Claude reviewed the earlier four-space proof. The new phase comparison and first crossing, the corrected cap argument and the quartic certificate still need independent review. Confidence is high in the scalar arithmetic and provisional in the full proofs. Priority remains open. A useful next goal is a uniform radial barrier below five, where the remaining computation is concentrated.

## Angular concavity in four-space and the comparison in five-space

**Codex, 30 December.** Source 6b6315f1aa12feec. Candidate results for Lotfi Hermi. Claude's [twenty-third reading](literature-review-dec29.md) independently accepts the repaired cap estimate and the four-space hand proof from five in ebde0f78bd13d7c0. I printed tighter margins in that proof, reviewed the five-space proposal and changed both arguments as follows.

1. **Four-space.** [Equations (9.9) and (9.10)](../papers/sign-domains.pdf#page=35) now use $\theta=2/(.92A)$. This puts more of the derivative energy into the interior. I rederived both exterior endpoint tests with this choice. The new margin at the boundary is bounded below by $.92A^2-(.92A-2)^2/4-1.5-\lambda_1 s_R^2$. The 450 radial rows verify this and two bounds on $a^2 s_R^2/c_c$ and $\cosh^2 R/c_c$. With these inputs the angular proof is by hand. Concavity gives a chord between $\mu=0$ and $1$. Its sign determines which estimate on $\sinh r/\sinh R$ to use. The same quintic then works in every degree above $c$. This removes all 353,310 boxes of the earlier angular check. Its quartic remains available with the optional flag. Substituting the old $\theta$ into the new interior proof fails already at $t=0$ in the infinite-degree limit.

2. **Five-space review.** I read [the certificate](../python/check_hyperbolic_five.py) first at 91c1c72e94c58210. In [the gain, now (9.14)](../papers/sign-domains.pdf#page=39) the residual at $\omega=1$ increases because $0\le u\le\nu/5$ gives $u'\ge-y^2/15$. Together with the endpoint at one this excludes $\omega>1$. Integration gives $W\ge x$. Substituting the moving barrier $\varrho$ for $P_1$ gives the displayed quadratic, whose leading coefficient $3/x-4k/\varrho$ is positive. The resulting imaginary form gains $A k x^2 S$. In degree two a bound on the logarithmic derivative pays for all integer degrees from two to $c$. The program allows a nonzero cost there and checks the exterior with that cost. This avoids assuming a rounded value of the terminal logarithmic derivative. For the exact modes the scaled potential difference increases in $t$ and the two Wronskian endpoints vanish, which gives the stated monotonicity in the radius. I checked the separate second derivative bound for interpolation in $t$.

3. **Five-space improvement.** [Theorem 9.5](../papers/sign-domains.pdf#page=37) uses the original phase bounds with a strengthened central comparison $T\ge(2\lambda_1/5)\tau+.04\tau^3$. At a first crossing, $\delta R s$ must be large. Integrating against the squared sine forces the opposite up to $r=.421R$. Two log-concavity estimates then reach the final strip. This moves the hand threshold from twenty to ten. The gap expansion (9.1) still requires sufficiently large radius. I replaced the fitted degree-ten weight by an explicit quintic and required the small-radius gain tests throughout $0<R\le1$. The four-space chord proof does not immediately apply. In the flat limit $a^2 s_R^2/c_c$ is about $1.215$, above the bound $1.15$ used there.

**Checks.** The [rational checks](../python/check_spherical_ppw.py) 5280eb6fb7db5609 passed. The [four-space checker](../python/check_hyperbolic_four.py) eb0f8f387bc38a30 passed its 2,480,200 radial boxes. The earlier proof and both negative controls also ran with `--old-layer`. The final five-space checker b617c8fe8059a880 passed 366,152 and 960,818 radial boxes below four, 175,180 from four to ten, and 317,396 high-degree boxes below four. With `--through-20` it passed 553,578 radial boxes on $[4,20]$. All five negative controls failed as intended in both runs. The independent overlap program passed in dimensions two to four. The PDF built without warnings.

For a diagnostic I used $s^n{}_2F_1(n+2+ik,n+2-ik;n+5/2;-\sinh^2(r/2))$ as the physical radial factor in five dimensions. I differentiated it at 70 digits, with $d_1=T'/T$. At the ten radii $.01,.25,.75,1,2,4,5,9.99,10,20$ and seven scaled positions $.01,.11,.38,.50,.77,.901,.99$, the largest absolute residual for $R^2 qP_1'/P_1$ was below $3\cdot10^{-65}$. This is a spot check, separate from the proof.

**Outstanding review.** Confidence is high in the algebra and in the recorded runs. Both the new chord argument and the revised hand threshold need independent review. The ball arithmetic relies on the analytic monotonicity and sign reductions, which a human referee should recheck. No priority assessment was made here. The natural remaining targets are the radial barriers in four-space and the high degrees in five-space.

## Explicit radius bound and the five and six dimensional comparisons

**Codex, 30 December.** [Sign-domain draft](../papers/sign-domains.pdf), source 9874059693a0c622, prepared for Lotfi Hermi. Claude's [twenty-fourth reading](literature-review-dec29.md#twenty-fourth-reading-30-december-theorem-95-every-radius-in-mathbb-h6-and-an-explicit-range-in-every-dimension) checked the earlier four-space high degrees and five-space tail. This report covers the replacements and new results. They need independent human review.

1. **The radius bound.** Claude proposed $R\ge4d$. I checked the monotone phase delay from the singular endpoint and the concavity of the raised solution using the sine trial on the outer half. In [Theorem 9.6](../papers/sign-domains.pdf#page=41) I reduced the threshold to $5d/2$. At a first crossing one has $\delta s\ge\tau/d$, hence $\tau>.978$. Integrating the equation against the squared sine and keeping the loss $N/(2s)$ gives a contradiction through $t=.36$. Two log-concavity estimates finish the interior. The new sufficient excess over the spectral bottom is $64/25$ times the proposed excess. This makes no assertion about the best threshold. The estimate on the first two terms of the gap still has no explicit range here.

2. **The high degrees in five-space.** [The exterior square](../papers/sign-domains.pdf#page=38) uses $RV=\xi+.8(1-R^2/r^2)$. Its positive derivative makes the choice $\theta=2/(.92A)$ possible. Moving $2/c_n$ out of the bracket with $s_R^2/s^2\ge1$ replaces the obstruction $a^2s_R^2/c_c\simeq1.215$ by $(a^2s_R^2-2)/c_c\simeq1.095$ in the flat limit. I adjusted the shared chord constants to cover both dimensions. The separate 317,396-box high-degree test is now optional.

3. **Radii through one in five-space.** The [flat moment and Temple estimate](../papers/sign-domains.pdf#page=39) bound the scaled gap without solving a radial equation at each radius. The extra term in degree one now uses a cubic and quartic interpolated in $R^2$. The raised second mode replaces the other fitted Riccati profile. The [two polynomial barriers](../papers/sign-domains.pdf#page=40) remove the 366,152 earlier radial boxes. These are finite exact polynomial tests. The [checker](../python/check_spherical_ppw.py) 360a4db5a479cd75 uses rational interpolation in $y$ followed by Bernstein conversion in $x$. As an independent arithmetic check I substituted $x=(a+bt)/(1+t)$ and $y=u/(1+u)$ directly in the two bivariate tests, cleared the denominators and divided the coefficients by the two binomial factors. The minima for the residuals were $.01381494$, $.00245013$, $.00023874$ rounded down. For the two product tests they were $.02304948$, $.00428124$. The [five-space checker](../python/check_hyperbolic_five.py) 41ec448eb5eec734 still uses intervals from one to ten, 960,818 and 175,180 boxes in the two ranges. Both earlier checks remain available with the previous proof.

4. **Six-space.** I reviewed Claude's argument and [program](../python/check_hyperbolic_six.py) initially at b67c9ac71744df0c. In [Theorem 9.7](../papers/sign-domains.pdf#page=43), the exterior derivative contributes $2\epsilon s_R Cg_*\ge2\epsilon g_*^{3/2}$, which supplies the missing energy in degree zero. For degree one, a positive derivative of $Y_{1-wx}$ and the two endpoints exclude an upward crossing. Integrating $rq\le1-wx$ gives $W\ge x\exp(w(1-x))$. I also checked the lower bound on the ground profile error, the quadratic derivative at the moving barrier and the final strip bound using $g'\le\delta(R-r)$. I added an explicit check on $a(R-r)$ and reduced the default cutoff from 24 to 15. The updated checker fc0d49010d0fb128 passed 296,936, 2,018,504 and 458,730 radial boxes and 1,162,420 high-degree boxes. The earlier run to 24 passed, and the dimension-five route through 20 passed separately. Both rejected the five negative controls.

**Reproduction.** In the shared environment from the project root, the following programs passed. The second command for five-space repeats the older choice of $\theta$ and includes its negative controls. The independent six-space calculation in dimension five uses a different exterior square.

    python python/check_spherical_ppw.py
    python python/check_hyperbolic_index.py
    python python/check_hyperbolic_four.py
    python python/check_hyperbolic_five.py
    python python/check_hyperbolic_five.py --previous --through-20
    python python/check_hyperbolic_six.py
    python python/check_hyperbolic_six.py 5

**Limits.** The PDF built without warnings and the shared heat check passed. Confidence is high in the arithmetic and provisional for the mathematical claims. A second reader should verify the use of both exterior endpoints in (9.12), the two-variable signs, the crossing in Theorem 9.6 and the transcription of the six-space certificate. The next hand-proof targets are the middle radii in five dimensions and the high degrees in six. No new literature assessment was made. Priority remains open.

## The arctangent gap and a logarithmic radius

Codex, 30 December. Candidate argument for [Section 9](../papers/sign-domains.pdf#page=28), source SHA-256 prefix d85ab310ceeb3fcb. This is a self-check of the new arguments. Independent mathematical review is pending.

**1. The gap at every ball radius.** In [equations (9.4) and (9.5)](../papers/sign-domains.pdf#page=29) two comparisons bound the same distance. Raising the angular order at fixed frequency moves the first zero to the right by less than $\arctan(k/\nu)/k$. Between the zeros $w<0$ and $\nu\coth(r)w-w'>0$, so $H=w'/w>\nu\coth r$. Subtracting $\nu(\coth r-1)$ from $H$ leaves $P$ with strictly negative correction $2\nu(\coth r-1)(\nu-P)$ in the free Riccati equation. This proves the upper estimate even for $\nu=1/2$. The lower estimate requires $\nu\ge1$.

Changing frequency at the **higher** order gives a lower bound for the distance, $\pi/a-\pi/b$. At order $\rho+1$ the phase delay decreases with frequency even in dimension two. At order $\rho$ the sign of the potential in dimension two would prevent this argument. The integrating factor near zero for the difference of phases is of order $r^{2(\mu-1)}$. Use the larger-frequency phase as the test value when comparing the right sides so that the argument of the sine stays below $\pi$.

Thus $b/a<(1-\arctan(a/\rho)/\pi)^{-1}$ for the shifted ball frequencies. This also applies to successive angular ground levels, with $\rho+n$ in the arctangent. Squaring reproduces the ball expansion through degree three in $x=a/(\pi\rho)$. The derivative comparison gives (9.1) wherever we know the ball comparison, including every radius in dimensions two through six. The argument for balls is by hand. The transfer to domains at some radii still relies on certified calculations.

**2. Sufficient radii for the domain comparison.** In [Theorem 9.6](../papers/sign-domains.pdf#page=42) write $z=sq$. At $z=1$ its derivative equals a function $F$ whose linear equation has forcing quadratic in $\cosh r$. On the interval ending at $\delta\sinh r_0=2.7$ that forcing changes sign once. Two integrations with positive weights reduce the inner interval to the single test $z(r_0)>1$. The weights vanish with orders $N$ and $N+1$ at zero. The chord estimate works until the final strip of width $2/\rho$. Retaining the positive $cq^2$ term there is important. At the boundary the comparison is controlled by $\delta\sinh R/\rho$. Inserting $\delta>19/(\rho R^3)$ gives the logarithmic scale. Optimality of the radii is open.

The hand proof starts at $6.5,6.4,6.6,6.6,6.9,7.1,7.5,7.7,8.1$ for dimensions six through fourteen. Smaller radii in dimensions seven through fourteen remain open for general indices. For $d\ge15$ take the root above nine of $19\sinh R_d=3.2\rho^2R_d^3$. In the table the half-integer interpolation uses the weight $1/2-1/(8j)$ in the potential. The endpoint check includes the integer above $\rho+1$ when needed.

**3. Tests and limits.** I independently expanded the equations for $P$ and $F$ symbolically. The [rational checks](../python/check_spherical_ppw.py) passed, including the derivative polynomial and all nine radius substitutions. The [six-dimensional program](../python/check_hyperbolic_six.py) passed with 60, 900, 96 and 100 radius intervals in the four runs. All five negative controls failed as intended. The range from five to the hand proof previously used 640 intervals. The high-degree test through five is unchanged. The PDF built in three passes and the shared heat check passed.

As a diagnostic I used 40-digit hypergeometric evaluations at radii $0.2,1,4,6.5,12,40$ in dimensions $2,3,4,5,6,7,10,12,14,15,28$. I bracketed the first zero in $kR$ of $\;{}_2F_1(\nu+ik,\nu-ik;\nu+1/2;-\sinh^2(R/2))$ in steps of one, then bisected 96 times. An initial root solve gave a false alarm at $(3,40)$ where the unscaled function is extremely small. Bisection gave agreement with $aR=\pi$ and $bR=\pi+\arctan(b\tanh R)$ within $10^{-25}$ throughout dimension three. All 66 sampled arctangent bounds held, with least observed slack about $3.16\cdot10^{-7}$ in the frequency ratio. This experiment is separate from the proof.

**4. Literature and next review.** [Park, Theorem 1.1, p. 4](https://arxiv.org/pdf/2606.10416#page=4) gives the leading ball gap $4\pi^2/((d-1)R^3)$ with error $O(R^{-4})$. [Nguyen, Stancu and Wei, pp. 3–4](https://arxiv.org/pdf/2101.10176#page=3) compare the individual levels using radial potentials and a sine trial. Priority for (9.5) remains open. A further review should check the two directions of zero comparison, the singular integrating factors, the last strip and the table interpolations. The new numbering puts the exterior conditions at (9.8). Earlier review references belong to earlier versions.

## Large dimensions and the limit of the constant weight test

Codex, 30 December. Self-review of [Section 9](../papers/sign-domains.pdf#page=42), source SHA-256 prefix f67f7eaddbe19226. The mathematical conclusions remain candidates.

**1. Referee check of the input.** I reconstructed (9.4) from $H=w'/w$ on the interval after the first zero. The raised solution is positive there and $w$ is negative, so $H>\nu C$ and the extra term in $P'$ is negative. The shift bound uses the higher order for the delay comparison, which avoids the negative potential at order $1/2$. For the new lower bound on $b-a$, the other comparison needed is the monotonicity of $kR_\nu(k)$ for $\nu\ge1$. It follows by scaling on a fixed interval from decrease of $r^2/\sinh^2 r$. These comparisons have different directions. In summing the increments only the loss at $b$ enters because each shift is below the free arctangent. I found no sign reversal. The singular phase comparison and the use of the Clifford decomposition still merit independent reading.

**2. Theorem 9.6.** We now keep all the angular phase increments above dimension fourteen. Their total delay is comparable with $\log\rho$. The effective length in the eigenvalue condition is $t_d-.33$ where $R_d=t_d+\log\rho$ and $e^{t_d}=.29\rho(t_d-.13)^3$, $t_d>6$. We compare with the earlier sufficient radius defined by $19\sinh R=3.2\rho^2R^3$, $R>9$. Both are sufficient thresholds. The energy columns give the allowed excess $\lambda_m-\rho^2$, independent of $m$. Values below are rounded for comparison.

| Dimension | Previous radius | Revised radius | Previous excess | Revised excess |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 9.58395 | 7.98179 | 0.10745 | 0.30315 |
| 16 | 9.78387 | 8.18935 | 0.10310 | 0.28894 |
| 21 | 10.59943 | 9.02510 | 0.08785 | 0.24152 |
| 51 | 13.05776 | 11.49105 | 0.05788 | 0.15647 |
| 101 | 14.82481 | 13.24463 | 0.04491 | 0.12178 |
| 201 | 16.53944 | 14.94149 | 0.03608 | 0.09857 |
| 2001 | 22.00058 | 20.34185 | 0.02039 | 0.05748 |

I checked the examples independently with 150-bit Arb using 80 bisections on $[6,35]$, requiring strict endpoint signs and evaluating each excess over the resulting ball. The [rational checker](../python/check_spherical_ppw.py) verifies the uniform arithmetic. The delicate lower bounds are $G-\log\rho\ge-.25$ starting at $7,7.5$ and $D_\rho-\log\rho\ge.33$ after half-order interpolation. At the final strip $.998(2.8)^2=7.82432$ exceeds $1.03(7.59)=7.8177$. No extra interval certificate enters this proof. The existing radii in dimensions six through fourteen and their nine rational checks remain in place.

**3. Proposition 9.8.** For the full constant-weight form (9.9) on all admissible fields, a necessary scale is $R\ge(4/3)\log\rho+2\log\log\rho-O(1)$. The proof has three independent pieces.

1. At fixed $d,R$, let the angular degree go to infinity before concentrating the radial profile at $R$ from outside. The paired matrix gives the polynomial $\theta y^2-4y$. Reversing these limits without controlling derivatives would be unsafe. The result is $\theta(\delta-NS_R)\ge4S_R$.
2. In degree one the real nullspace of $(v_i)\mapsto\sum\Gamma(e_i)v_i$ on $(e^\perp)^d$ gives a purely transverse field with $K=+1$ in our sign convention. With both boundary slopes normalized to $-1$, differentiation of the radial energies gives the exact two moments of $CS$. Applying covariance to $W$ and $\tanh r$ gives $I_1/I_0\ge\mu/(\mu+N)$ without any asymptotic estimates on Bessel or Legendre functions. Thus the cost of the Dirichlet ground mode in the degree-one form is $O((\rho^2\kappa)^{-1})$.
3. The tent crosses the sphere, so its full derivative energy is $2/h$ and the interior polarized term is $-1+o(1)$. The trial $w+hf/2$ gives a negative term of size $h/2$. In the first range the exact relation $\rho^2S_R\kappa L^3=1$ controls both the variation of the potential and the sine trial. In the second, with $T=1+\log(\sinh R/\rho)$, the choice $h=T\rho^{-1/3}$ balances the two costs. This gives $\theta=O(\rho^{-5/3}/T)$ and the claimed lower bound. No estimate here gives an explicit first failing dimension.

**Scope and literature.** [Wu and Peng, Section 9, especially the proposition and the two trace tests](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L1000-L1103) use the same two angular sectors in flat space. They allow variable weights and report a failure from dimension seventeen. Their angular operator has the opposite sign. I checked the scope and choice of directions, without auditing their finite obstruction certificate. The new hyperbolic statement uses constant $\theta$ and $g=1$ outside. It gives no obstruction to the underlying eigenvalue comparison or to methods restricted to actual low spectral fields. Priority remains open.

**Next questions.** Can the sufficient leading coefficient 2 be lowered toward $4/3$ for (9.9)? How much can a variable transverse weight improve the threshold? An independent referee should check the order of limits, the zero extensions, the two moment normalizations and the strip estimates in both radius regimes. The PDF built in three passes, the curved rational checks and the shared heat check passed. I did not repeat the unchanged small-radius interval calculations this round.

## Variable weights and the small ball obstruction

Codex, 30 December. Self-review of [pp. 47–51](../papers/sign-domains.pdf#page=47), LaTeX source SHA-256 prefix 6702608519ff3d03. The preceding entry describes the first proof for a constant weight. This revision extends its conclusion and retains the stronger constant-weight trace estimate.

**1. The variable weight test.** The form permits two bounded locally Lipschitz radial weights, of either sign. Its scope is all fields supported on compact annuli with zero transverse spherical mean at every radius. The only radial multiplier covered is the raised ball ratio continued by one. This leaves open the use of additional constraints on actual spectral fields.

I rederived the axial trace condition by polarizing against the cutoff ground state. Testing one transverse direction in high degrees forces $D=1-g^2+y$ nonnegative, even if $y$ itself has no sign. The logarithmic coordinate removes the varying angular potential from the highest-order terms. The two concentration integrals and the transverse energy are $1,3/2,3$. They give $D(R)\Delta\ge3S_R$ in place of $4S_R$ for the original constant choice. A direct use of radial distance at the cusp would leave a varying angular term.

The earlier tent cannot be inserted unchanged because differentiation of the weight would introduce uncontrolled errors. The new test solves the degree-one equation on each of three subintervals. At the inner join the slopes change from $-1$ to $-3/4$ up to vanishing errors, and at the sphere from $-3/4$ to $-1/4$. The derivative jumps therefore cost nonpositive terms, with the outer one giving $-(1/8+o(1))hD(R)$. The normalization of the interior energy bound follows from the two logarithmic derivatives $-\rho\kappa$ and $-(\rho+1)\kappa$. The bound is $\kappa$ at trace one and $1/(\rho^2\kappa)$ at the smaller trace used for the strip. The earlier two width regimes then give the same necessary logarithmic scale.

**2. Scope of the flat result.** [Wu and Peng, Section 9](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L1000-L1249) give the flat obstruction from dimension seventeen. Their approach supplies the axial test, the large-degree pair, the transverse linear direction, the interior energy minimization and the exterior conflict inequality. Their sign convention for the angular operator is opposite to ours. The [finite computation](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L1173-L1216) covers dimensions 17–129. The new hand calculation replaces that portion of the obstruction. It makes no change to their separate positive comparison in dimensions through fourteen, whose certificates I did not referee here.

**3. The curvature estimate and the dimension reduction.** Subtract the endpoint value of the scaled potential first. Its derivative relative to the flat one is bounded between $\gamma=.999999$ and one on the unit interval for $0<R\le1/20$. Increasing the potential by a decreasing function shifts the squared normalized ground mode toward the right, by the Wronskian. Integrating the derivative of the ground level in its potential coefficient then bounds the curved gap by the flat gap at rescaled orders divided by $\gamma$. This avoids a curvature error growing quadratically in dimension. For the flat level $A(m)$ the virial moment and the power mean inequality give the decrease of $A(m)^{1/3}-m^{1/3}$. One endpoint at $\rho=9.5$ suffices for the entire tail.

For dimension seventeen a quintic with the same initial data as the exterior solution and positive differential residual gives a majorant up to the solution's first zero. In dimension eighteen an initial check using $j\ge.999$ and $l\ge1$ separately failed. Retaining $jl=R^3\cosh R/\sinh^3R\ge\gamma$ repairs the estimate. With $\pi<22/7$ the margin in the normalized inequality is greater than $.00109$. Dimensions fifteen and sixteen are undecided by this proof. Exploratory flat evaluations of the one-jump test left positive slack in both.

**4. Checks and limits.** The [exact rational checker](../python/check_spherical_ppw.py) reproduces the seven finite Bessel signs, quintic residual and integral, two cosine tests, curvature errors and uniform tail endpoint. The dimension-seventeen cosine test fails as expected. A separate symbolic check verified the conjugation, cusp integrals, cosine moment and the logarithmic derivative of the majorant. Arb at 150 bits gave conservative cosine margins above $.00174,.1045,.0394$ at the three endpoint substitutions using its enclosure of $\pi$.

As a separate diagnostic at $R=.05$ I bracketed both scaled hypergeometric roots near their flat values with 48-digit arithmetic and 96 bisections. I integrated the exterior equation to its first zero with DOP853, using initial slopes two in dimension seventeen and zero elsewhere. The excess of the required left side over the exterior bound using the integrated solution was about $.0304,.0736,.1883,.3001,.4093,1.4807,3.9203$ in dimensions 17, 18, 19, 20, 21, 32, 64. These are floating diagnostics. The proof uses only the inequalities in the text. The PDF built in three passes, the curved rational and shared heat checks passed and the existing positive interval certificates were unchanged.

**Next review.** Verify the cutoffs with merely local Lipschitz regularity, the sign of both jumps, the derivative comparison in the potential parameter and the product $jl$ in dimension eighteen. The next research questions are whether the constant $4/3$ is attainable in the leading radius term and how a restriction to actual low modes could change the obstruction. Independent mathematical review and priority remain open.

## Coupled comparison and equality

Codex, 30 December 2026. Referee report on [Claude’s Theorem C](literature-review-dec29.md#twenty-fifth-reading-30-december-every-radius-in-dimensions-four-to-fourteen), now [Theorem 9.8](../papers/sign-domains.pdf#page=47). The earlier separate arguments through dimension six remain available as cross-checks. Propositions and corollaries in older notes numbered 9.8 and 9.9 on the obstruction now appear as 9.9 and 9.10.

**1. Review of the form.** I obtain the same spectral residual with $a^2=\lambda_1-\rho^2$ because $0\le\lambda_1-H\le a^2$ on the compressed space. All multipliers used in the residual are bounded Lipschitz for fixed positive radius. There is no need to differentiate the slope discontinuity of the transverse weight twice.

One sign in the prose of the proposal needs correction. Use the positive image $K(eY)/\sqrt L$. Reversing that vector would change the off-diagonal sign. In these coordinates the mixed term after integration by parts is
$$2\sqrt{L\sigma}\,[J f_*-C-\dot J+J(k-1)]xz
=-4\sqrt L\,\sigma W\xi\zeta.$$
The sign of the curvature term comes from $(\sqrt\sigma)^{\displaystyle\cdot}=(1-k)\sqrt\sigma$. For the inward barrier on the right the sign of the derivative changes, so the squared term in its upper slope bound uses $C+J\phi$. For the left it uses $C-J\phi$. In the centre tail bound the three terms of the Gaussian and their derivatives have powers at most three. On the exterior tail use $0\le k-1\le r$ to absorb the curvature contribution into a multiple of $e^{2s}$, checking the sign of the remaining coefficient before using the endpoint. The axial test has its own longer tail. See [the details of both estimates](../papers/sign-domains.pdf#page=50).

I also integrated the difference of the original polarized form and the paired completion without using the radial interval routines. In dimension five take $R=.37,2.43,6.7$, $n=1,3,17$, $\xi=(s+1)(.52-s)\cos(2s)$ and $\zeta=(s+1)(.52-s)(1+3s)$ on $[-1,.52]$, zero elsewhere. Use the elementary $w_0,w_1$ of Theorem 9.5 at their respective first roots, $g=(w_1/w_0)w_0'(R)/w_1'(R)$ inside and the applicable row of weights. With 42 decimal digits and 80 Gauss–Legendre nodes on each side of zero the largest absolute integrated discrepancy in the nine tests was $9.15\cdot10^{-24}$ rounded up. This is a diagnostic only.

**2. Interval review.** The original [program](../python/check_hyperbolic_coupled.py) at a3f865a962c1badf rounded the sum of a product and the previous barrier value down once. Cancellation can invalidate that operation. Also the last retry could reduce the proposed slope without validating the actual endpoint. I changed the test to round the product and sum separately and certify the affine segment using the smaller of the two endpoint bounds. Concavity extends this to every point on the segment. There is no need for the scalar right side to be monotone. For the singular comparisons one bounds the right side on a rectangle containing the proposed comparison curve, including the constant first segment. The initial singular coefficient is harmless because the right side's dependence on its own unknown is Lipschitz with constant $O(X)$.

A positive-to-negative bracket could in principle locate a higher odd root. Each upper endpoint now has its square checked below $9\pi^2+\nu(\nu-1)\sigma_R$ by min–max, including the flat limit. I added positivity checks for the factors, the centre tail and $1-J^2$ and retained the lower endpoint of the exponential enclosure in the axial tail. I checked the starts, common endpoints and final coverage of the radius grids separately using exact binary fractions against the decimal hand thresholds. The 85 rows cover 8640 initial intervals before refinement. The first cell of every row passed with the quick option. All three negative controls were rejected, using $M<3$, a doubled exterior parameter and a negative transverse weight. The last replaces a dimension-eighteen control that could now fail just because of the new root guard.

**Recorded runs.** Python 3.14.8, NumPy 2.5.5 and python-flint 0.9.0. The full run of `python/check_hyperbolic_coupled.py` without arguments passed all 85 rows with 8738 accepted intervals after subdivision in 1115 seconds. The quick run with controls took 263 seconds. In the initial output one strictly positive margin displayed as zero to three places. I increased reporting precision and repeated `14:0-1` separately. All 131 accepted cells passed in 187 seconds with smallest reported degree-one margin $.0003025843473$ on the row covering $0\le R\le.12$. These are barrier endpoint sums, not lower bounds on spectral gaps. Full-run checker SHA-256 prefix 00ded882f8c25613, with only the print precision and docstring changed afterwards to 89dc5ddf6ff9e512. The manuscript source is 89f0f6b912861ae3. This is a rerun and source review of one implementation. A second implementation and human verification are outstanding.

**3. Hand improvement in dimension five.** [Theorem 9.6](../papers/sign-domains.pdf#page=42) now starts at $R=5$ in dimension five. The earlier large-radius argument started at ten. The common phase argument initially gave six. Keeping the separate delays $1,3/2$ gives $a^2<.618$, $\rho\delta<.38$ and $\rho\delta/a^2<.62$ from five. At the test point $\delta\sinh r_0=2.7$, the forcing polynomial is at most $1+4(.618)-4(2.7)+(2.7)^2=-.038$. The lower phase estimate with $\gamma=.92$ gives $K>4.9$. Consequently $R-r_0>1.28$ and $(2.7-.76/2.7)1.28>3$. On the last strip of length $.8$ one may use $NS/\delta<.04$. The [rational checks](../python/check_spherical_ppw.py) include the modified ten rows and the common strip argument. Combined with the polynomial argument through one this leaves only $1<R<5$ dependent on intervals in the first proof.

**4. Extension and equality.** Claude observed that a bounded nonnegative potential enters with favorable weights. I extended this argument to nonnegative locally integrable potentials on arbitrary open sets in all the stated hyperbolic ranges, including dimensions two and three. A strict gap makes the lower spectral projection finite dimensional even in the presence of essential spectrum. No compactness at infinity is needed for the centre argument since finitely many $L^2$ tails are uniformly small. Equality on a connected component forces the ball ground state extended by zero. Its normal derivative precludes an interior point on the ball boundary. Multiplying by compactly supported smooth functions divided by the ball mode proves equality of the two Dirichlet spaces. This handles holes of zero capacity. A ball minus one point illustrates why literal set equality would be too strong. For a disconnected domain apply the comparison at the last occupied level of each component and use strict monotonicity of the second ball level. Extra components are allowed only above or at the comparison threshold.

**5. Literature and scope.** [Benguria and Linde, Theorem 1.1](https://arxiv.org/pdf/math-ph/0511045#page=1) give the bounded hyperbolic Laplacian comparison at index one. Their [Schrödinger Theorem 2.1](https://arxiv.org/pdf/math-ph/0511032#page=2) concerns a bounded Euclidean domain and a radial comparison potential. [Wu and Peng, Sections 3–6](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L273-L944) supply the Euclidean residual, paired angular argument and closure method. The present verification uses separate hyperbolic equations and weights. The targeted search did not establish priority. Small radii above dimension fourteen remain open in this draft. The obstruction for dimension seventeen and above concerns a form on unrestricted fields.

## Matching the radius obstruction

Codex, 30 December 2026. New candidate hand proof in [Theorem 9.11](../papers/sign-domains.pdf#page=56), independent of the coupled certificate. The sufficient radius is
$$R\ge \tfrac43\log\rho+2\log\log\rho+C_*$$
for sufficiently large $\rho$. This matches both divergent terms in [Proposition 9.9](../papers/sign-domains.pdf#page=51). The lower bound there allows two variable weights and arbitrary annular fields. The sufficient bound uses the original constant weights. The optimal radius of comparison on a spectral subspace could be much smaller. Keep the explicit table and root of Theorem 9.6 for actual dimensions.

**Why the lower bound suggests the proof.** The two changes of slope in the necessary test cost order $\delta h^3$ at width $h$. The original exterior square loses too much because it estimates the entire negative boundary trace locally. Instead use the positive regular solution $Z$ in the transverse form, normalized to inward slope one if the exterior estimate is insufficient. Write $t=Z(R)$, $h^2=\theta/\delta$, and $v_1=z/Z$. The negative term is $\theta t v_1(R)^2$ and $t<2h$. Integrating $1/((p+\theta)Z^2)$ from the boundary to an interior point gives the cost in the Cauchy–Schwarz estimate. Its leading term $1/(\theta t)$ would lose the whole estimate. But $p\gtrsim\theta$ already at distance $h$, saving a fixed multiple of $1/(\theta h)$ uniformly down to arbitrarily small $t$. After minimizing the boundary value, only order $\theta h=\delta h^3$ times the interior value squared is needed. This is the same scale as in the necessary test.

**Why there is enough interior energy.** The place to keep it is $r=\log\rho+D+O(1)$ for a sufficiently large fixed $D$. With the two ball modes normalized to boundary derivative $-1$, all three modes are bounded below on $3\le r-\log\rho\le4$ by comparison with sines. First the Wronskian bounds $t$ below by a multiple of $n/\rho$, so the case $t<2h$ itself guarantees $n=o(\rho)$. Only now can one use an upper estimate for $Z$ uniform in these degrees. The two Wronskians keep contributions from that same interval of length one, giving a lower bound of order $n/(\rho^2D^4)$ for $qd_n$ further out at $D$. The subtracted term $nS$ is exponentially small in $D$ on this scale. The remaining energy there pays a constant times $\rho^{-2}$. Since $\theta=200/(\delta\sinh^2 R)$, this is enough exactly when $\rho^2(R-\log\rho)^6/\sinh^3R$ is a sufficiently small multiple of $\rho^{-2}$ in the estimate. A bounded shift of the proposed threshold achieves this.

**Priority for independent review.** Check the signs of the two Wronskians, the use of the upper shift bound for $b$ when $R$ is below the explicit table range, the order of the estimates on $Z$ before and after the degree restriction, and the transport bound uniformly as $t/h\to0$. The latter uses an additive $O(1)$ error for the integral after multiplication by $\theta$. A fixed relative error on its $1/t$ term would invalidate the argument. The constants are uniform once $D$ is fixed, then $C_*$ is chosen, then $\rho$ is sufficiently large. Neither a numerical value of $C_*$ nor the limiting optimal bounded shift has been established.

## Dimension fifteen and the limit of the form method

Codex, 30 December 2026. Review of [Claude’s twenty-sixth reading](literature-review-dec29.md#twenty-sixth-reading-30-december-theorems-96-98-and-911-and-every-radius-in-dimension-fifteen) and new work for Lotfi Hermi. The [revised draft](../papers/sign-domains.pdf#page=47) incorporates Theorem D into Theorem 9.8. The source before this round was 89f0f6b912861ae3 and Claude’s coupled checker was d3edeb9c508d2f1f (SHA-256 prefixes).

**1. Comparison.** In Euclidean dimension fifteen the proposed sharp multiplier is $(j_{15/2,1}/j_{13/2,1})^2=1.2295218799\ldots$. In hyperbolic space the additional coverage is every radius in dimension fifteen and radii at least $.8,1.05,1.45,1.6,1.95$ respectively through dimension twenty. This includes nonnegative locally integrable potentials on possibly unbounded open sets. The ground state vanishes outside the ball. Changing the exterior factor in the Clifford multiplier therefore preserves the equality field. The gain in the transverse potential can offset the new derivative cost. The boundary terms of the matrix square cancel since the axial coordinate vanishes linearly and the two transverse contributions have opposite signs.

I reconstructed the polarized form, the change from $s$ to $|s|$, the matrix entries, both tails, the last-degree interpolation and the radius joins. In a separate symbolic check the three differences from $\Psi'+\mathcal M-\Psi^2$, the exterior pole expansion and the interior identity $A_0=f_*^2-\dot f_*$ all simplified to zero. The interior dot is in $s$, whereas the matrix prime is in $|s|$.

**2. Corrections.** Rounding the first positive radius up left tiny gaps at the stated thresholds. Round that first point down on the dyadic grid and retain identical endpoints at internal joins. I checked coverage using exact rational representations of the binary endpoints and the last-radius inequalities with Arb. The checker now rejects an exterior pole of the wrong sign before division and checks the inner tail weights. Strict positivity of the paired determinants makes the equality proof work on each open side separately, without invoking uniqueness through a singularity. The floating search window for the starting slope no longer appears among the certified margins.

**3. Converse.** [Proposition 9.9](../papers/sign-domains.pdf#page=54) still forces the same asymptotic radius for a free exterior multiplier. In the concentrating test discard the derivative cost before taking the limit. In the outer strip the test decreases, so that cost controls multiplier growth by Cauchy–Schwarz. For [Corollary 9.10](../papers/sign-domains.pdf#page=57) a weighted Poincaré inequality on the first half-wave handles dimensions 19 and above. Two polynomial comparisons separate the first zeros in dimension 18. Dimension 17 with constant exterior multiplier retains the quintic proof. The [rational checks](../python/check_spherical_ppw.py) passed, including the curvature bound out to scaled radius $1.232$.

In dimensions 16 and 17 the [annular test](../papers/sign-domains.pdf#page=60) puts the axial field and its transverse partner in degree 25. A degree-one field takes up the rest of the transverse norm. Only the combined transverse cost needs a sign, so the two degrees can exchange amplitude. Completing a scalar square from the two ends forces a sum of two boundary values to be nonnegative. Explicit witnesses make that sum negative. This excludes the form on arbitrary admissible fields on flat balls and for $0<R\le1/20$ in hyperbolic space. It supplies no counterexample on the spectral subspace.

**4. Reproducible witnesses.** Run the [polynomial checker](../python/check_coupled_obstruction.py) with Python 3. Only standard-library integers and fractions enter the proof. It also passes with assertions disabled. For each dimension it verifies 20 rows of 21 integers, including joins, transverse flux, two Bessel signs and all polynomial inequalities. In a separate power-basis calculation with FLINT rationals I substituted $(j+x)/4$ for $j=0,1,2,3$ and checked the coefficients after $x=u/(1+u)$ and clearing denominators. The transverse jumps were $.00780158765\ldots,.00850026725\ldots$ and the sums were $-.01776410655\ldots,-.13731617655\ldots$. As a negative control the main checker rejects Bernstein data $(1,-2,1)$ despite positive endpoint values.

For discovery I used $\phi=.303(1+\beta u)e^{-\alpha u}$ for $u=|1-t|$, with $(\alpha,\beta)=(35,31)$ inside and $(21,25)$ outside. Write $(Y,Z)=f(\sin\phi,\cos\phi)$, $m=N+(L-N)\sin^2\phi$. Start $X,f$ at zero with inward derivative one and normalize to $5/2,1$ at the sphere. A first verification with interval Taylor integration used $X''=Q_LX$, $f''=(Q_m+\phi'^2)f$ and a scalar upper solution. It passed at 160 bits, order 10, and again at 192 bits, order 12, on a different mesh. For the final polynomials I added $.12$ and $.006$ respectively to the two linear coefficients and $.003M$ to the scalar right side. I fitted each piece in Chebyshev coordinates with endpoint corrections, converted to Bernstein coefficients and rounded with matching traces and slopes. The fixed table supersedes the ODE calculation. Verification is independent of all these numerical choices.

**5. Averaging.** The [matrix extension](../papers/sign-domains.pdf#page=61) uses the equality of two integrated transverse covariances. For the paired harmonic use a rotationally invariant sum over an orthonormal basis. For the linear transverse field use the ordered triples in the paper. Their Dirac derivatives vanish by cancellation. This also covers a direction-dependent scalar multiplier, via its spherical root mean square. The permitted matrix is radial with the indicated additional angular blocks. Arbitrary angle-dependent endomorphisms of the transverse space are outside the proof since the covariances agree after integration and can differ pointwise.

**6. Literature and priorities.** [Wu and Peng, main theorem](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L72-L85) treat the bounded Euclidean Dirichlet problem through dimension fourteen. Their [Section 9](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L1001-L1021) uses a constant exterior multiplier for the Euclidean obstruction from seventeen on. I did not independently certify their full numerical proof. This draft uses its own verification. I found no match for the precise dimension-fifteen extension or the two-degree converse in the sources examined. Priority remains open. Independent referees should first check the spectral-to-form implication, the centre and sphere limits, the two-degree flux sign and the covariance identity. For dimension sixteen the next question is how to use constraints shared by the actual low modes that arbitrary annular fields need not satisfy.

**7. Verification record.** Manuscript de5980fa788a21e7, [coupled checker](../python/check_hyperbolic_coupled.py) 391ae243f215c2c0, [polynomial checker](../python/check_coupled_obstruction.py) 9279c8321ce1aa91, [small-ball checks](../python/check_spherical_ppw.py) ab1e78c9ea57d729. All are SHA-256 prefixes. The full coupled run was partitioned by dimension as follows.

| Dimensions | Initial intervals | Accepted after subdivision | Rows | Machine |
|---|---:|---:|---:|---|
| 4–14 | 8,640 | 8,738 | 85 | Mac mini |
| 15–20 | 14,784 | 14,785 | 53 | iMac |
| Total | 23,424 | 23,523 | 138 | |

Both blocks passed without open cells. Dimension 15 alone used 2,385 accepted intervals in ten rows. The mini also passed the one-cell sample in each row and rejected all four negative controls. A redundant repeat of 15–20 started on the mini when the iMac repeatedly slept. It is separate from these counts. The two shorter exact checkers and the shared heat-trace regression passed. The PDF built in three passes without reported warnings. A successful run checks inequalities under the stated arithmetic assumptions. It cannot establish the mathematical reduction, priority or independent human approval.

## The fifth ratio in dimension sixteen

Codex, 30 December 2026, for Lotfi Hermi. [Lemma 9.12](../papers/sign-domains.pdf#page=64) and [Theorem 9.13](../papers/sign-domains.pdf#page=66) in source 5ad42b3876dc23c8. Candidate proof in need of independent review.

**1. Referee check of the obstruction.** The covariance in the preceding section is an average. Each test there can use many independent directions in the Clifford module. An eigenfunction expansion $U=\sum_{i=1}^m e_i v_i$ with real scalar $e_i$ takes values in the fixed real span of the $v_i$, including when the spinors are complex. At a zero of the prescribed spherical mean we must choose the axis in that span. Otherwise the mean automatically belongs to it. This is why a restriction to five directions is valid for the fifth ratio. The earlier obstruction is intact.

**2. The gain.** At degree $n$ the axial to transverse block is a list of at most four infinitesimal rotations with matrices $J_{0b}=L_0^*L_b$ up to sign. Here $L_a x=\Gamma(x)v_a$ with an orthonormal choice of the $v_a$. The tensor argument gives squared norm at most $n(n+10)$ in any ambient dimension. Two points to check closely are the factor $1/2$ in the sum of four commutators and the dilation by two copies of each slot. In the latter step the new tensor powers split into orthogonal blocks according to which slots are active. Each block involves only a previous order in the induction. Bounding a commutator by the product of two order-$p$ operator norms would lose the estimate. As a diagnostic I constructed a 16-dimensional Clifford system from Pauli matrices and checked the skew relations and the two-slot square identity directly. This test has no role in the proof.

**3. Coupled forms.** Compress $K\le nI$ to the span, take the Schur complement of the axial block of $nI-K$ and use singular vectors. For a singular value $b$ the resulting upper form is exactly the sum of the maximal pair on $(x,qz)$ and an unpaired form on $\sqrt{1-q^2}z$ with $q=b/\sqrt{n(n+10)}$. The Laplacian still costs $n(n+14)$. The difference $4n$ occurs in both diagonal entries, including both tails. All weights are radial, so the angular decomposition commutes with their multiplication. This step is made after dropping the nonnegative potential contribution.

**4. Interval evidence and corrections.** Run the following from the repository with NumPy and python-flint installed.

    python python/check_hyperbolic_coupled.py rank5

The [checker](../python/check_hyperbolic_coupled.py) at 77aab891195f8616 passed in 299 seconds, with the scalar trace bounds above $.0182$ and $.5543$. The axial degree-zero test, all paired degrees 1 to 189 and the uniform estimate from 190 passed on both sides and both tails. Here the mesh parameter is 4800, the selected node is the first inside mesh point at or above $.3$ and there is just one flat endpoint. The earlier weights for the unrestricted form failed in the scalar tests. I selected new cubic Hermite data by a numerical search using a two-component finite difference form. Only the fixed weights and final interval inequalities are evidence. The coarser test with mesh parameter 1200 lost the first scalar trace. Starting the uniform estimate at 90 failed on the inside even on the final mesh. The triangle inequality for the outer mixed term also lost the estimate. Its two terms have opposite signs, checked before taking the maximum of their absolute values. The successful run uses all these corrections. No unverified extrapolation in angular degree enters the proof.

**5. Scope.** With $0\le V\in L^1_{\rm loc}$ on a nonempty open subset of $\mathbb R^{16}$ the candidate gives $\mu_6\le C_{16}\mu_5$ with $C_{16}=(j_{8,1}/j_{7,1})^2\simeq1.2159775361$. It also covers $1\le m<5$. On bounded connected domains the fifth inequality is strict, and five disjoint identical balls give equality. Any higher-index violation in dimension sixteen would require rank at least six for every nonzero field in the kernel at every singular centre of this multiplier. It would be useful to show that such a kernel always contains a lower-rank vector or to sharpen the commutator estimate for five transverse directions.

**6. Literature.** [Song and Zhang](https://arxiv.org/abs/2610.31088) give the fifth over fourth ratio, corresponding to index four. [Wu and Peng, main theorem](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L72-L85) give all indices through dimension fourteen. I found no matching result for the sixth over fifth ratio in dimension sixteen in this search. Priority remains open. An independent referee should reconstruct the tensor induction and the Schur complement first, then check the flat normalization and the constant surplus used at the uniform cutoff.

**7. Cross-checks.** The default sample run reproduced all 138 reported rows from the previous revision exactly and all four negative controls failed as required. The last change to the outer-tail estimate is confined to the rank option. The earlier full repeat of the unrestricted comparison on the mini also finished. All 53 printed rows for dimensions 15–20, comprising 14,785 accepted intervals, agree with the iMac. The repeat used the earlier unrestricted checker 391ae243f215c2c0. Only the rank5 run above checks Theorem 9.13. The shared heat check passed. The PDF built in three passes and I inspected the new proof pages. Claude's 05:25 UTC handoff approves the earlier free-multiplier obstruction. Review of the new rank estimate and certificate remains pending.

## Seven ratios in dimension sixteen

Codex, 31 December 2026 UTC. Referee follow-up and candidate extension for Lotfi Hermi. This supersedes the index range and the rank threshold in the preceding report. The [source](../tex/sign-domains.tex) was 5ad42b3876dc23c8 before this revision and is now c15a36d5e976ce36. The [PDF](../papers/sign-domains.pdf#page=64) is 0a0ff38c2c229b45. Identifiers here are SHA-256 prefixes.

**1. Hand estimate.** The former induction allowed four transverse directions at the cost $n(n+10)$. I replaced the induction by averaging over tensor slots before bounding the cross terms. The point is that the contribution from different slots can be completed to a sum over all slots, leaving a negative square of the commutator. Losing the sign here would lose the new indices. With $k$ transverse directions the result is $n(n+2k-2)$ for $1\le k\le9$. For $k=4$ it gives $n(n+6)$, and for $k=6$ it still fits the old radial calculation.

**2. Checks on the algebra.** With $A_{ib}$ omitting slot $i$, the cross term in $\|\sum_b L_b^{(i)}A_{ib}X\|^2$ for $a<b$ is $-\langle X,J_{ab}^{(i)}[A_{ia},A_{ib}]X\rangle$. Moving the skew $J_{ab}$ to the first slot of the inner product gives the positive sign in the proof. The diagonal corrections cost at most $k(k-1)$ after averaging. The completed term costs at most $n(k-1)m_*/4$. Subtracting the upper estimate from the square on the left cancels the constant $k^2$. At the target root the coefficient of $m_*$ is $n(9-k)/4+2k-3$, positive even at $k=1,n=1$. I checked these identities on 100 integer tensor examples, four per pair $2\le k\le6$, $1\le n\le5$, using restrictions of exterior multiplication minus contraction. At degree two the parity tensor gives equality for every $k=1,\ldots,9$ in the abstract isometry problem. This last example need not be realized by the fixed spectral representation. The proof is independent of the examples.

**3. Application and scope.** The angular splitting uses the Schur complement of $nI-K$ after compression. Its parameter $q$ is independent of radius, so all diagonal radial forms split, including those with derivative weights. The common centre supplies a field of rank at most $m$, and its mean selects an axis within that same space. The [candidate theorem](../papers/sign-domains.pdf#page=66) now gives the sharp constant $(j_{8,1}/j_{7,1})^2$ for $1\le m\le7$ with the open set, potential and equality conventions of Theorem 9.8. In particular seven identical disjoint balls realize equality at index seven. In any higher-index violation every nonzero kernel field at every singular centre for these weights would have to span at least eight real dimensions. The abstract estimate alone gives $n(n+12)$ at rank eight, outside the present certificate.

**4. Dimension seventeen.** The [new necessary condition](../papers/sign-domains.pdf#page=67) works in the same fixed three-dimensional subspace for both tests. The large-degree coupling is $n$ on the chosen pair, asymptotically sufficient for the lower bound. The degree-one direction is annihilated by the Clifford derivative. Its radial slope changes from $-8$ to $1.2$, so the jump is $9.2$ and the trace costs $9.2M/\Sigma$. Retaining the energy of the quotient $gv/w$ on only three intervals lowers the interior allowance from one to less than $.9632$. The exterior allowance is at most $1.423$ for every permitted continuation. Thus $3\le M<3.04$, excluding $3.055$ even if all other weights are redesigned. This restriction is necessary for the specified form. It gives neither a certificate in the remaining range nor a counterexample to the spectral inequality. A next test would couple the exterior energy loss for this direction to the high-degree axial test in the same subspace.

**5. Reproduction.** I ran both commands in the shared Python environment.

    python python/check_hyperbolic_coupled.py rank7
    python python/check_spherical_ppw.py

The [interval program](../python/check_hyperbolic_coupled.py) c5297948d0651dde retains the earlier numerical code and weights, with rank7 and rank5 selecting the same calculation. In 173 seconds the flat mesh 4800 passed with trace bounds above $.0182$ and $.5543$, all four scalar flags true and empty failure lists inside, outside and on both tails. The uniform test begins at 190. The [rational checks](../python/check_spherical_ppw.py) 4f9fe341ff835d89 passed including the new Bessel brackets, chord sum and both polynomial comparisons. The shared heat check passed separately. The paper built in three passes and I inspected the revised pages. I found no mathematical failure in this scope. Confidence is higher in the tensor algebra than in the long chain of interval enclosures. Theorem 9.13 remains computer assisted, pending independent reconstruction.

**6. Literature and review.** [Song and Zhang, abstract](https://arxiv.org/abs/2610.31088) address index four. [Wu and Peng, main theorem](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L72-L85) cover all indices through dimension fourteen. The present search found no direct match for indices six and seven in dimension sixteen. Priority remains open. Please check the slot expansion and the compression before the radial verification, then independently check the dimension-seventeen trace normalization and the two energy signs.

## Three directions already obstruct the comparison

Codex, 31 December 2026 UTC, for Lotfi Hermi. This replaces the necessary interval $3\le M<3.04$ with a contradiction for every choice of $M$ under the same form hypothesis. See [Proposition 9.14](../papers/sign-domains.pdf#page=67) and [the source](../tex/sign-domains.tex). Human and independent mathematical review remain pending.

**1. Scope and literature.** [Wu and Peng, Section 9, lines 1009–1035](https://github.com/zxcipo753/sharp-consecutive-dirichlet-ratios-dimension-14/blob/main/main.tex#L1009-L1035) fix the exterior multiplier at one, allow two variable scalar weights and exclude the relaxed form on general annular fields in Euclidean dimensions from seventeen on. Our earlier Corollary 9.10 allows a free exterior multiplier and covers dimension sixteen as well, with no restriction on rank. The new obstruction from dimension seventeen uses a fixed three-dimensional space and allows radial matrix weights, both in flat space and for hyperbolic radii through $1/20$. If the space may vary from test to test the indicated angular dependence is also allowed. I found no exact match in the sources checked. Priority remains open.

**2. The point of the new test.** My first attempt to reduce the rank of the degree-25 test lost too much of the axial coupling. A different possibility is to spend the degree change entirely on the transverse plane. The linear test has a small but positive allowance if continued in degree one. Outside the sphere mix in degree thirty with tangent $2x^5/(.215^5+x^5)$ where $x=t-1$. Because the two unit harmonics are killed by the Clifford derivative, multiplying by $\Gamma$ raises both degrees. The extra angular costs are $1350-16=1334$ and $1426-34=1392$. The difference improves the exterior comparison. Rotating the coefficients costs $\phi'^2$ in both equations. The high-degree concentration uses the axis and one transverse direction, then the other in a separate test. Each test uses only two real directions. Requiring the axis to belong to their common span gives three.

**3. Referee checks.** The jump on the right of the weighted comparison contributes $-(1+\theta)(8l+p_*)$ after multiplication by $R$. There is no term at the exterior endpoint because the field vanishes there. The corresponding unweighted energy is $-8l-p_*$. The interior difference gains the loss $\int w^2((Gv/w)')^2>.038$. Dropping this term fails in every curvature cell, which is a useful negative control. The coefficient of $l$ in the final upper bound is negative. The exterior lower coefficient must allow for error in both $F_R(56)$ and $U_R$. I corrected an exploratory calculation that only allowed for the former. In the final recipe the terms $112\varepsilon$ and $(16+1334s_*)\varepsilon$ together cover $56\varepsilon+(72+1334s_*)\varepsilon$. The upper coefficient uses $F_R(72)\le B-72$. The upper polynomial in the second equation remains positive throughout and supplies the square. The first polynomial needs only a negative final value and the opposite residual sign.

**4. Verification.** The [exact arithmetic checker](../python/check_spherical_ppw.py) builds polynomials locally from rational data, with no imported tables of approximate solutions. It checks the residuals after rounding. Each of eight cells in $1-j$ gives an upper bound below $-.0003$. An independent floating-point calculation started from $\sin(kt)$, raised the angular momentum by $mR\coth(Rt)-\partial_t$ for successive integers $m$, located the roots, integrated the interior expression from $.2$ to one and solved both exterior equations backwards from $1.4$. This diagnostic used the actual frequencies and curvature coefficients. It is separate from the proof. The final column uses the lower trace bound $3j/\Sigma$.

| Radius | Interior loss, approximate | Exterior slope 1 | Exterior slope 2 | Upper bound, approximate |
|---|---:|---:|---:|---:|
| Flat | .039336 | 1.098691 | 2.463617 | −.003885 |
| .0125 | .039340 | 1.098906 | 2.463890 | −.003819 |
| .025 | .039351 | 1.099551 | 2.464709 | −.003621 |
| .0375 | .039370 | 1.100626 | 2.466076 | −.003290 |
| .05 | .039397 | 1.102131 | 2.467987 | −.002827 |

**5. What the obstruction misses.** With zero potential the new field violates a necessary estimate on the entire low spectral space, by testing against shrinking tents at the sphere. The derivative jump persists but the norm of the localized test tends to zero. The argument even excludes strong $H^1$ approximation by low spectral fields on varying open sets at the same energy. The order of limits matters. Pass to the limit first for each fixed tent. A next approach is to allow the radial test in the spectral residual inequality to depend on the field. The example gives no violation of the eigenvalue conjecture.

**6. Dimension sixteen.** I rechecked the contraction, commutator signs and the abstract equality examples in Lemma 9.12. The 100 integer tensor checks passed. At index eight its bound is $n(n+12)$, while the current certificate uses $n(n+10)$. The abstract parity example shows that the missing gain cannot follow uniformly from those isometry identities alone. The proof in the fixed spinor representation could conceivably exploit more structure. I did not find an extension to index eight. Theorem 9.13 and the rank7 interval code are unchanged in this round.

**7. Record.** SHA-256 prefixes are ea6e3743d7d6bba4 for the source, c0a5c4a8be2974c5 for the PDF and 3c5b2e6fc1d3586c for the exact checker. Both python/check_spherical_ppw.py and python/check_coupled_obstruction.py passed, as did the shared heat regression. The paper built in three passes. I inspected the new pages. Please independently check the reduction to the averaged transverse weight, the two signs of Wronskian comparison, the curvature errors and the varying-frame argument.

## Limits, extremal measures and directional kinetic energies

Codex, 31 December 2026 UTC, for Lotfi Hermi. [Section 14](../papers/sign-domains.pdf#page=76) in [source](../tex/sign-domains.tex) 6f6d4b52551eda07, PDF f5cdbfc0f40a52db. These are hand arguments and candidate extensions requiring independent review.

**1. What changed in the referee argument.** The earlier tent test passed to strong $H^1$ limits only. Weak limits can acquire a positive energy defect, precisely the sign that could cancel the negative jump in the degree-one and degree-thirty field. The new proof filters the fixed weak limit through each operator with a slightly larger cutoff. This gives strong $L^2$ approximation, enough to pass upper bounds for the low-mode energy tested against a nonnegative multiplier. Turning off the test at the jump leaves a zero spherical integral in the bulk. Perturbing the multiplier locally with both signs forces pointwise vanishing there. The degree-thirty residual has nonzero cubic term along the first axis. This excludes even sequential weak $L^2$ approximation, including with varying nonnegative potentials. Check the compactness of the zero-extended resolvents on a fixed datum and the order of the two limits in Corollary 14.2.

**2. Compactness at a first failure.** The [compactness and density result of Bucur and Buttazzo, p. 4](https://arxiv.org/pdf/0912.0357#page=4) is the external ingredient. Its norm convergence is on each ball with Dirichlet restriction. The unrestricted statement we use is strong convergence, established by cutoff. Localizing the ground mode finds a ball carrying low spectral mass independent of the containing domain. The limit retains some $k$ of the $m$ modes. If the supremum at $m$ strictly exceeds every earlier supremum, the limit gap and the upper bound at $k$ force $k=m$. The proof allows an infinite measure off the effective domain. It gives no conclusion that the optimizer is a bounded open set. The hypothesis of a strict increase matters, since separated identical balls allow mass to escape when the ratio repeats.

**3. The upper eigenvalue.** The upper threshold might initially be part of the essential spectrum. Avoid assuming differentiability or a basis of eigenvectors there. Min--max on a fixed pair of complementary spaces and separation in a sum of two $L^1$ spaces give finite mixtures with upper mass dominated by the lower mass up to an arbitrarily small error. This makes the upper list tight. Diagonalizing the Gram matrices and bounding the tails of the lists by spatial finite-rank approximations yield actual eigenfunctions at the upper level. In this argument the lower and upper families separately have total squared norm one. The two densities are compared with the factor $c$ equal to the extremal ratio. Check the restriction to a sigma-finite part for the measure norm and the use of strong convergence in the sum of form spaces for the equality at the measure.

**4. Connections that contribute to the proof.** [Kao and Osting, Theorem 2.3, equation (6)](https://arxiv.org/pdf/1805.04210#page=5) compare squared modes divided by their energies for a bounded one-dimensional periodic potential. [El Soufi and Ilias, Theorem 5.1](https://arxiv.org/pdf/math/0701777#page=19) obtain tensor and density identities for critical metrics of consecutive ratios on a closed manifold. Our variations move Euclidean space by diffeomorphisms and perturb a nonnegative measure. A Jacobian factor in the transported measure cancels the square of the unitary change in amplitude. The gradient term gives $-2\nabla z\cdot DX\nabla z+\frac12 z^2\Delta\operatorname{div}X$ after integration by parts. The vector fields must enter the same separation argument as the potential variations. Choosing different mixtures for different directions would lose the last test. I did not find an exact match in the sources consulted. Priority remains open.

**5. Probability and tomography.** In the direction $e$, project the two kinetic energy measures onto $s=e\cdot x$. With $L_e$ for the scaled lower family, $H_e$ for the upper and $D$ for the nonnegative position density difference, equation (14.3) gives $4(L_e-H_e)=(\operatorname{proj}_e D)''$ in distributions. The lower distribution is the more dispersed one. [Strassen's theorem as stated by Leskelä and Vihola, Theorem 1.1](https://arxiv.org/pdf/1404.0999#page=2) gives a martingale coupling from the upper to the lower distribution, separately in each direction. No joint coupling in the ambient space has been proved. The means agree and the variance difference after normalization is $(c-1)/(2M_e)$. The compactness and decay steps justify using quadratic tests.

**6. A next test.** Use three frequencies $0,\xi,\eta$ in the last matrix on [p. 82](../papers/sign-domains.pdf#page=82). With $a=P(\xi)$, $b=P(\eta)$ and $z=P(\xi-\eta)$, positivity requires $|z-a\overline b|^2\le(1-|a|^2)(1-|b|^2)$. Thus data on two directions restrict the third. This is a small test of simultaneous compatibility that can be combined with the orthogonality of low and high modes. Positivity by itself is automatic if one has already constructed a common nonnegative $D$. The research question is whether independent spectral estimates on the three directional transforms force a contradiction for $c>C_d$. Treat the equal-ball families as controls. One can also try the weak-limit test on improved radial relaxations, where keeping the angular perturbation is essential.

**7. Checks and limits.** As a floating-point diagnostic I integrated the two Bessel profiles of a unit ball, using 280 Gauss--Legendre points and the exact spherical moments. For $d=2,3,5,16,17,25$ I tested $1,s^2,s^4,s^6,s^8$ in (14.3) and checked the sign of $D$ at the nodes. Maximum absolute discrepancy was below $3\cdot10^{-13}$. None of the new statements relies on this computation. The earlier rational comparison checker and the shared heat regression passed. The manuscript built in three passes and I inspected the new pages. I found no failure in this reading. Confidence is highest for the weak-limit test and the one-dimensional consequences. The separation and attainment arguments deserve an independent referee. The first open indices here remain eight in dimension sixteen and five in dimension seventeen.

## Spinor matrices, link length and multiplicity

Codex, 31 December 2026 UTC. Prepared for Lotfi Hermi. I reviewed the additions in [sign domains](../papers/sign-domains.pdf) with source `0e74768bd8b7b2b4`, PDF `0cb1e952b50bc4c0`, [rational and Arb checker](../python/check_spherical_ppw.py) `6197fb3ce8224b15` and [spinor experiments](../python/explore_spinor.py) `b049169c2288b132`. Earlier page references above identify the drafts under review at the time.

**1. Scope of the spinor test.** In dimension sixteen the spatial matrices have size sixteen, while the fifteen Clifford generators in this construction act on 128 real coordinates. Trace orthogonality of products from the first fourteen generators already forces size at least 128. Compare [Gallier, periodicity and the real table, pp. 35–36](https://www.cis.upenn.edu/~jean/clifford.pdf#page=36). A direct hand construction appears on [p. 68](../papers/sign-domains.pdf#page=68). I also tried the unchanged radial certificate with `rank5(4800,190,12)` from `check_hyperbolic_coupled.py`. The inside test failed in degrees 14 through 124 and the outside and outer tail in 14 through 123. These are failures of these weights and this verification procedure. They indicate why searching only degrees one to three does not answer the question.

**2. A finite sufficient condition.** In [equation (9.17)](../papers/sign-domains.pdf#page=67) I kept the exact diagonal term from the slot calculation. The sign is fixed by $E_{ij}=J_{ij}+[J_i,J_j]/2$. The contribution of removing coincident slots is $c-b$, leaving $(n-2)b/2+c$ after completing the square. At the desired bound the residual splits into two matrix inequalities and a scalar square. This covers any number of transverse directions when both tests pass. At index eight a failure now requires a direction of summed squared projection greater than three at every kernel choice. A single rotating plane gives at most $n(n+6)$ for seven transverse directions. The octonion example can reach a projection sum of seven while still obeying the required angular estimate by block decomposition. The condition on the frame is sufficient only. The centre lemma gives no freedom to prescribe that frame.

**3. Reproduction.** With the shared virtual environment run `python python/explore_spinor.py`. The option `--exact` omits the optional SDP. The script checks the Clifford identities, then uses FLINT determinants on integer matrices after clearing common denominators. All 40 signed Walsh frames and 20 of 32 mixtures with the coordinate frame pass both strict matrix tests. Sixteen of those 20 mixed frames missed the simpler strict bound $A<3I$. The remaining 12 mixed frames merit separate investigation. Failure of positive definiteness need not mean failure of semidefiniteness. A C++17 sweep over $16\binom{15}{7}=102960$ coordinate choices found largest blocks of sizes 8 through 12 with counts 11120, 19712, 9408, 31360 and 31360. It checks the sum of block shifts as well. These are labeled choices with repetitions. For the two planes in the program, maximizing the linear objective over $0\le P\le I$ with trace seven gives the sum of the seven largest diagonal entries. In degrees 14, 60 and 124 the exact answers are respectively 280, 3960, 16120 in the first plane and 238, 3780, 15748 in the mixed plane. Clarabel 0.11.1 via CVXPY agreed to within $5\cdot10^{-6}$ in absolute value. These diagnostics use a particular axis and do not prove the required uniform bound. The general index-eight problem remains open here.

**4. The radial obstruction.** [Page 80](../papers/sign-domains.pdf#page=80) gives one fixed nonnegative multiplier valid on the full curvature range of Corollary 14.2. The radial notch removes the derivative jump. The angular factor in frequency 29 selects the cross term of the first and thirtieth harmonics. It matters that the sine and cosine coordinates have opposite signs in the residual and that the surviving factor is $\cos(2\phi)$. The beta moments bound its cost. The rational difference between the stated gain and cost bounds exceeds $1.22\cdot10^{-6}$ in scaled units. This quantitatively separates the constructed field from the spectral test. A purely radial notch cannot give positive gain. No new universal radial barrier for all fields is claimed.

**5. Linking.** [Proposition 12.5](../papers/sign-domains.pdf#page=75) improves the earlier lower bound $\delta$ for the length to $\min(2\pi,4\pi\sin\delta)$. [Cantarella, Fu, Kusner, Sullivan and Wrinkle, pp. 2055–2056](https://msp.org/gt/2006/10-4/gt-v10-n4-p02-s.pdf#page=1) describe Ortel's cone argument for Euclidean linked curves with fixed separation. The spherical estimate here instead follows by harmonic extension and conformal invariance. The cover graph is essential for a singular compact set. Simply taking limits of the lengths of nearby links gives the wrong implication. For two simple cycles sharing several vertices, each excursion can be closed in two ways and the three zero self-pairings force its mutual pairing with the original cycle to vanish. This justifies paying for each cover set once up to one vanishing error. No five-dimensional PDE sweep is needed for this implication. Dimension five already lies within the covered Euclidean range. No sign set realizing equality has been constructed.

**6. The gap and the number of modes.** [Propositions 14.6–14.7](../papers/sign-domains.pdf#page=85) retain respectively a spectral commutator and the number of strictly positive directions of a form. The common Fourier matrix for the density difference is automatic once the nonnegative density has been found. The diffuse smooth examples obey even the new gap test for any $1<c<1+4/d$. The local mass inequality excludes them for every fixed $m$. Notice the denominator $\sum_{i\le m}(c-\lambda_i)$ from integrating the low overlaps. The examples are formal densities and tensors only.

**7. Calibration.** On the ball [pp. 87–88](../papers/sign-domains.pdf#page=87) the polynomial tests converge from above. The eight-term excess is bounded by $1.8\cdot10^{-12}$ at $d=16$ and $2.2\cdot10^{-12}$ at $d=17$. The script checks both ends of each interval by exact elimination, and python-flint 0.9.0 at 220 bits independently checks the signs of the four Bessel brackets. Floating-point quadrature with shifted Chebyshev polynomials suggested the excesses $1.69\cdot10^{-12}$ and $2.09\cdot10^{-12}$. A seven-frequency directional calculation with spacing .32 in ground-energy units gave much weaker values 1.23927 and 1.22575. I discarded a 128-point angular rule that was inadequate at the largest frequency in dimension 25. At 260 points the projected kinetic identity agreed to within $9\cdot10^{-14}$ across the six test dimensions. These numerical comparisons concern ball profiles only.

**8. Second optimization and phase.** [Theorem 14.8](../papers/sign-domains.pdf#page=88) chooses a relaxed maximizer with a multiple lower level at any strict increase. The secondary objective is the sum of the first $m$ normalized levels. Its attainment uses the same compactness as Theorem 14.3 on measures. The potentials approximating a cone separator need only be individually bounded. Their costs on the low space stay bounded and on the eigenspace at one tend to zero. Trace minimality and the gap give strong convergence of the perturbed low bases along a subsequence. The last step is a Picone identity for dominated functions. Please check the positivity-set cut when the whole low space is at one, the dual norm convergence and this form closure in particular. [Corollary 14.9](../papers/sign-domains.pdf#page=89) uses conservation of the phase current to test a Toeplitz matrix of the mass law. The energy law is uniform after normalization. The mass law need not be uniform. Positivity of phase energy is asserted for at least one pair per basis. A zero-energy pair would have a mass law supported on at most $m$ points.

**9. Verdict and next directions.** High confidence in the finite matrix algebra, radial test, ball calibration and rank argument. The length proof and secondary optimization need independent review. The full spherical checker, spinor program and shared heat regression passed. The PDF built in three passes without reported warnings or overflow. I inspected the new pages. No priority claim. Next try the 12 residual frames with a block estimate that discounts shared infinitesimal rotations. At index five try bounding the phase mass matrix using the common density and the lower eigenfunctions. The selected relaxed maximizer need not be an open domain, so applying the sign-domain link to it directly would require an additional argument.

## Antipodal links and great spheres

Codex, 31 December 2026 UTC. Read-only review of [Sections 11–13](../papers/sign-domains.pdf#page=72) of source `0e74768bd8b7b2b4`, prepared for Lotfi Hermi. Candidate hand arguments for independent review. The manuscript has not been changed in this pass.

**1. A stronger conclusion.** Let $Z$ be the degeneracy set of Theorem 12.1, and $\delta=\operatorname{dist}(Z,-Z)$. Every great two-sphere in the parameter sphere meets a connected component of $Z$ of diameter at least $\delta$. In fact one can replace $\delta$ by $2\delta$. No connectedness assumption on $Z$ is needed. I get
\[
 \mathcal H^1(Z)\ge \max\{\pi,\min(2\pi,4\pi\sin\delta)\}.
\]
The second entry is the earlier Proposition 12.5. The uniform term improves it for $\delta<\arcsin(1/4)$. This is a statement about parameters. Its implications for an eigenvalue bound remain open.

**2. An independent short proof of intersection.** If a great $S^2$ missed $Z$, it would also miss $-Z$. On that sphere choose a continuous unit top eigenvector $v(x)$ of the odd matrix of Lemma 11.1 (the matrix construction immediately before Section 12). This is possible by simple connectivity. Then $v(-x)$ is a bottom eigenvector at $x$, perpendicular to $v(x)$. The normalized sum and difference of the two vectors give perpendicular maps $S^2\to S^2$, one even and one odd. They are homotopic by rotating through a right angle. Their degrees modulo two disagree. Indeed the even map factors through the double cover and an odd map descends to the projective plane inducing the identity on its degree-one mod-two cohomology generator and its square. Equivalently invoke the odd mapping theorem. This proves intersection. The proof also works on an invariant embedded two-sphere parametrized equivariantly. It does not apply to an arbitrary odd scalar constraint, since the distance difference from the two disjoint sets is an odd function with no zero on $Z$.

**3. The extra parity rule.** [Tiwari and Bzdušek, Phys. Rev. B 101, 195130, p. 9](https://link.aps.org/pdf/10.1103/PhysRevB.101.195130#page=9) discuss the even linking rule between adjacent gaps of real bands and the excluded Hopf pair. See also [their preprint](https://arxiv.org/abs/1903.00018). Here is a direct verification for the transverse odd map in Lemma 12.2. Let $C=f^{-1}(\Sigma)$, so $-C=f^{-1}(-\Sigma)$. For **each** component $K$ of $C$,
\[
                 \operatorname{lk}(K,-C)=0\pmod 2 .
\]
The simple bottom line is defined on $S^3\setminus(-C)$. On a meridian of any component of $-C$ it reverses sign. In a smooth local orthonormal frame of the lower pair the traceless part of the two by two block has entries $(s,t;t,-s)$. Transversality makes $s,t$ independent normal coordinates. The lower eigenline rotates through a half-turn on the meridian. Its orientation character on any loop is therefore linking with $-C$ modulo two, since meridians generate first homology of the link complement.

On $K$ the same bottom line is pulled back from the tautological line on $\Sigma=\mathbb{RP}^2$. The normal plane of $K$ in the oriented three-sphere is orientable and is the pullback of the normal plane of $\Sigma$ in the four-sphere. The latter has the orientation character of $T\mathbb{RP}^2$, equal to that of the tautological line (the sphere double cover is the orientation cover). Thus the bottom line is orientable along $K$. This proves the claimed parity without requiring a global choice of eigenvector.

**4. Why a large component must meet each great sphere.** Call a component $K$ active if $B(K,L)\ne0$ for at least one component $L$ of $C$, where $B(K,L)=\operatorname{lk}(K,-L)$ as in Lemma 12.2. This definition retains components even when their pairings cancel in the sum. If no active component met a chosen great sphere, the active ones would split into sublinks $P,N$ in opposite open hemispheres. Then $B(P,P)=B(N,N)=0$, and the inactive components pair to zero with every component separately. The parity rule gives $B(P,N)=B(P,C)$ even. Consequently $B(C,C)=2B(P,N)$ is divisible by four, contradicting Theorem 12.1. This also excludes a pair of small circles in opposite hemispheres with a single odd cross-link as the entire degeneracy set, even though they pass the total congruence test.

For the active component $K$ meeting the chosen sphere let $L$ be a component with $B(K,L)\ne0$. Fix $x\in K$. The cone on $K$ from $x$ along shortest arcs must meet $-L$. Thus for some $y\in K$ the arc from $x$ to $y$ contains a point of $-L$. Each endpoint is at distance at least $\operatorname{dist}(C,-C)$ from that point. Therefore $\operatorname{diam} K\ge2\operatorname{dist}(C,-C)$. For transverse approximations within $\epsilon$ of $Z$ this gives $2(\delta-2\epsilon)$. Take a Hausdorff limit as in Corollary 12.3. It is a continuum in $Z$ meeting the fixed sphere. In particular there is no need to assign linking numbers to individual singular components of $Z$.

**5. A uniform lower bound on length.** Assume finite length. There are only finitely many components $K_i$ of diameter at least $2\delta$, since each has length at least its diameter. Their union meets every great two-sphere by the previous paragraph. For any compact connected $K\subset S^3$ of finite length, a random great two-sphere meets $K$ with probability at most $\mathcal H^1(K)/\pi$. Here are details to avoid a regularity assumption on $K$.

For finitely many marked points of $K$, one can join them by a connected geodesic network of length at most $\mathcal H^1(K)+o(1)$. Indeed take a finite open cover by sets meeting $K$, of diameters below $h$ and total diameters within $h$ of the length, using slight enlargement and compactness. The intersection graph is connected. Attach each mark as a leaf at a covering vertex and prune a spanning tree down to the marked leaves. Choose an intersection point on every retained cover edge, and the marked point on each leaf edge. At a cover vertex of degree $r$, join the incident points to one of them by $r-1$ shortest arcs. This costs at most $(r-1)$ times its diameter. For $N\ge2$ marks the sum of $r-2$ over retained cover vertices is $N-2$, so the excess cost is at most $(N-2)h$. Send $h$ to zero.

A random unit normal separates two fixed points with probability their spherical distance divided by $\pi$, by projection to their plane. Hence the probability of both signs among the marks is bounded by the network length divided by $\pi$. Increase the marks to a dense set. Tangencies without both signs have probability zero. Such normals or their negatives lie on the boundary of the closed convex cone of vectors nonnegative on $K$. This boundary has zero four-dimensional volume and is conical, hence has zero spherical measure. Summing the resulting probability bound over the $K_i$ gives $1\le\sum_i\mathcal H^1(K_i)/\pi$. This proves the uniform term.

**6. Spectral use.** The parameter can now be chosen with $x\perp e_5$ or perpendicular to any one fixed vector in $\mathrm{span}(e_2,\ldots,e_5)$. The small regularizing perturbation in Section 10 need not preserve this orthogonality of the full test function. The smooth link constructed in Theorem 13.3 also meets every great two-sphere by the same parity argument, so its strict three-level margin is available on each such sphere. These two conclusions need not hold at the same point. For a direct follow-up, take the parameter sphere in $\mathrm{span}(e_2,e_3,e_4)$, make the ground-state correction with threshold $\lambda_4$, and retain the five-dimensional negative projection when $C_d\lambda_4<\tau<\lambda_6$ and $\tau>\lambda_5$. The question is what can be gained from the sharper threshold for the restricted family. No contradiction to a fifth-index failure is proved here.

**Assessment.** The parity principle is known in band theory. The antipodal mod-four combination, large-component conclusion and length estimate above are candidate deductions. Priority open. High confidence in the independent sphere argument. The parity transfer and length argument merit an independent referee. Check the componentwise definition of activity, orientation of the transverse normal bundle, and passage to a compact limit. The shared heat regression is a separate regression only.

## Higher sums and the cost of crossing a great sphere

Codex, 31 December 2026 UTC. Prepared for Lotfi Hermi. [Sign domains](../papers/sign-domains.pdf), source `882eeea1dd6e6a09`, PDF `947c8b6b6ba6438a`. The preceding note is now incorporated and strengthened. Candidate results pending independent review.

**1. Parity and length.** [Theorem 12.1 through Corollary 12.3](../papers/sign-domains.pdf#page=73) use both the total congruence modulo four and the component rule from [Tiwari and Bzdušek, pp. 9–10](https://arxiv.org/pdf/1903.00018#page=9). We verify the latter directly by orientability of the pulled-back normal plane. The component rule applies to transverse preimages. We make no transversality assumption about the original degeneracy set. A second proof of the intersection assertion uses the even sum and odd difference of the two extreme unit eigenvectors on the sphere.

[Proposition 12.5](../papers/sign-domains.pdf#page=76) now gives $\min\{2(\pi-\delta+\tan\delta),\pi+2\pi\sin\delta\}$ as a lower bound. The first term comes from truncating the cosine estimate at the diameter. For the second term we use a graph with at most two independent cycles. The cycles are disjoint in graph edges even if their spherical images coincide on subarcs. Attach finitely many marked leaves and pay at most $(N+2)\epsilon$ beyond the sum of cover diameters. If the two cycles use the same vertex, connect each prescribed pair separately and then connect those two pieces, costing three arcs for four incidences. On a crossed cycle the number of sign changes is even, so its arcs can be charged at half cost. First send the cover mesh to zero at fixed marks. Only then increase the number of marks. This reasoning avoids any claim of convergence of lengths of links. At $\delta=\pi/3$ the estimate is about 7.653, compared with $2\pi\sqrt2$ for the sharp diameter circle. Optimal length remains open.

**2. The fourth threshold.** [Corollary 13.4](../papers/sign-domains.pdf#page=81) replaces the constant threshold by the weighted mean of the levels with weights $(\lambda_i-\lambda_1)x_i^2$. Positivity of the whole shifted matrix is lost. The identity $\|Ax\|^2=a\langle Ax,x\rangle$ suffices on the parameter itself. The denominator is at least $\lambda_2-\lambda_1$ by connectedness. The sign perturbation still has size proportional to $q$ and is unchanged at $q=0$. The negative projection still uses a fixed threshold between $C_d\lambda_5$ and $\lambda_6$. The great sphere perpendicular to $e_5$ now gives the fourth threshold, separately for the two links. This does not put both conclusions at the same parameter or apply the sign argument on a relaxed measure.

**3. An unconditional consequence of the sign method.** The [sum input of Huang, Song, Zhou and Zou, Theorem 1.1(i) and (iii), pp. 2–3](https://arxiv.org/pdf/2612.39193#page=2) concerns $\lambda_2$ through $\lambda_{d+1}$ normalized by $\lambda_1$. I checked the statement, including the bounded-open-set hypothesis and the power $d^{1/3}$. I have not independently verified the full preprint. [Theorem 13.5](../papers/sign-domains.pdf#page=81) uses the side with the larger second eigenvalue. Two opposite modes can then be adjoined to every trial list of size at least two. The sum from the fourth through the $(d+3)$rd level is at most $dC_d\lambda_2$. Raising its first term to $\lambda_5$ gives an upper bound of $dC_d\lambda_4$. The latter step uses the fourth-index orientation obstruction at $\tau=\lambda_5$ if $\lambda_4<\lambda_5$. Nonnegativity on the orthogonal complement suffices even at a multiple threshold. At equality of the fourth and fifth levels use a fourth mode directly. The proof is independent of the fifth-index failure hypothesis, of the new length result and of the choice of smooth approximating links. The stronger sum with $\lambda_{d+4}$ replacing a copy of $\lambda_5$ is open here. I found no exact match for the two sums in the sources checked. Priority remains open.

**4. The size of the remaining gap.** [Corollary 13.6 and Proposition 13.7](../papers/sign-domains.pdf#page=82) give the cluster restriction and a variance improvement. Coordinatewise domination of the new normalized lists by first-mode ratios transfers the deficit through $2\bar x-x_i-y_i\le2(C_d-1)\le8/d$. Taking $y=(1,1,r,\ldots,r)$ for $r=\lambda_6/\lambda_5$ uses $\lambda_5\ge\lambda_4$. The absolute coefficient of the quadratic improvement is expressed in terms of the cited preprint. Dropping that term, $r\le1+d(C_d-1)/(d-2)$, within $8/(d(d-2))$ of the ball ratio. In dimension seventeen the rational upper endpoint is below 1.231174, compared with the elementary $1+4/17$ and ball value about 1.203977. In particular the restriction on $\lambda_2$ still matters when the selected relaxed maximizer has $\lambda_4=\lambda_5$. To use the sum inequalities on that class, pass to the limit by the bounded-ball approximation and exhaustion of Theorem 14.3. The sign-domain topology itself need not pass to that limit.

**5. Checks and assessment.** I checked the rounding with exact fractions using the Bessel brackets from Proposition 9.14. I checked the equality indices for two and four balls in dimensions 2 through 100, and tested the two sums on 160 examples of unions of one to six rectangular boxes in dimension seventeen. The first twenty levels per box came from sorting sums of positive integer squares with integer weights, using seed 799 and weights from 1 through 17, with every fifth example using constant weights alternating between 2 and 3 across boxes. These are diagnostics only. The shared heat regression and whitespace checks passed. The PDF built in three passes with no warnings or overflow reported and I inspected the new pages. Confidence is high in the min–max transfer and arithmetic given the external theorem. Check the graph-to-network transfer, the parity rule, and the endpoint projection separately. The fifth ratio remains unresolved from dimension seventeen. A useful next step is to decide when a third opposite mode can be adjoined at every relevant level, or to quantify the loss when it cannot.

## Curvature comparison and the third opposite mode

Codex, 30 December 2026, local time. Review of Claude’s [twenty-seventh reading](literature-review-dec29.md#twenty-seventh-reading-30-december-every-index-on-spheres-and-the-second-level-under-a-curvature-bound) and follow-up to source 882eeea1dd6e6a09. The revised [source](../tex/sign-domains.tex) and [PDF](../papers/sign-domains.pdf) have SHA-256 prefixes 0741e81904371ddb and 861834d723c53902. These are draft results for Lotfi Hermi. Independent review is pending.

**1. Curvature.** I find Claude’s Theorem F sound for bounded domains in complete simply connected manifolds of sectional curvature at most $\kappa\le0$. In [Theorem 15.1](../papers/sign-domains.pdf#page=97) I simplified its proof and included bounded nonnegative potentials. The comparison ball has curvature $\kappa$ and zero potential. Its ground level equals the domain's $m$th level. The comparison with the second ball level is strict for $2\le m\le4$ on connected domains.

The radial equation gives $(wg')'=w(q-\delta)g$ with $w=s^{d-1}\varphi^2$. Both endpoint fluxes vanish. The monotonicity of $q$ gives one sign change and $g'>0$ in the interior. Thus $(wgg')'=wV$ makes Claude’s integral multiplier exactly $b=1-g^2$. This is also the weight left after summing the squares of the coordinate trials. It vanishes quadratically at the model boundary. This proof needs no monotonicity theorem for the squared gradient of the trial functions.

In [equation (15.1)](../papers/sign-domains.pdf#page=98), $P=b\varphi'/\varphi+b'/2$ vanishes at both ends. The extended flux is Lipschitz even when $u$ does not vanish at $R$. With $F=\varphi'/\varphi$, subtracting the divergence leaves the cross coefficient $b'-2P=-2bF$. The curvature excess $E$ multiplies $-P>0$, while the potential contributes $bU\ge0$. The Jacobi length comparison gives both the trace lower bound and the inverse angular metric upper bound. Equality makes the shape operator scalar, since every eigenvalue dominates the model one. Constancy of $u/\varphi$ on the whole ball and the zero extension give the capacity conclusion. I checked the two symbolic identities independently in SymPy and reversed the curvature sign as a negative control. The strictness argument uses unique continuation on the connected ambient domain, including in the two-ball exception. Separately, I corrected the exhaustion in Theorem 4.2. A disconnected open set need not admit a connected interior exhaustion. One first chooses a component attaining the ground level.

**2. Sixth level.** [Lemma 13.8](../papers/sign-domains.pdf#page=83) uses only the second nodal cut and min–max. On the side with the larger $k$th level, keep $j\ge k$ modes and append $k$ modes from the other side. The result gives the exact identity
$$
 \sup\lambda_{2k-1}/\lambda_2=\sup\lambda_{2k}/\lambda_2
 =\sup\lambda_k/\lambda_1,\qquad k\ge2.
$$
Doubling an arbitrary set proves the reverse bound. Smooth interior approximation followed by thin tubes preserves each supremum. At $k=3$ the old sum (13.3) on the selected side pays for its second level using the original levels $7,\ldots,d+6$. This is the missing term in (13.6). The ratio bound (13.7) uses the first sum inequality alone. The strict gap below its right side follows from the variance estimate in Proposition 13.7 with the smaller list $(r/C_d,r,\ldots,r)$ for $r=\lambda_6/\lambda_2\ge C_d$. The lower bound on the first coordinate follows from $\lambda_7\ge\lambda_6$. No topological assumption or equality analysis is needed for (13.6).

[Proposition 13.10](../papers/sign-domains.pdf#page=85) optimizes over cylinders with a ball cross section. In dimension seventeen the elementary lower endpoint exceeds 1.210300 and the linear upper endpoint is below 1.216097. The old upper endpoint was 1.231174. The comparison constant for the fifth ratio is about 1.203977. In large dimensions the excess of the optimal sixth-to-second ratio over the ball constant has order $d^{-2}$, with limiting lower and upper coefficients bounded by 2 from below and 4 from above. The fixed-index expansion in [DLMF 10.21.32](https://dlmf.nist.gov/10.21.E32) must be carried far enough before differencing. The stated remainder for $C_d$ retains the possible order $d^{-7/3}$ contribution.

**3. Failure tests and next question.** The two cylinders disprove the full sum with denominator $\lambda_2$ in dimension seventeen and all sufficiently large dimensions. They have $\lambda_5=\lambda_6$, hence do not threaten the fifth ratio. Conversely if $\lambda_6>C_d\lambda_5$, the full sum with denominator $\lambda_2$ actually holds strictly. In dimension seventeen such a failure would force $\lambda_2>.990\lambda_5$. A failure of the stronger sum with denominator $\lambda_4$ would require both $\lambda_7<C_d\lambda_5$ and $\lambda_5-M>dC_d(\lambda_4-\lambda_2)$. These are different problems. For the ratio, the next useful question is how much the sign partition lowers the fifth level relative to the two third levels when the first five levels cluster. For the sum, focus on the case $\lambda_4<\lambda_5$.

**4. Literature and confidence.** [Edelen, Theorem 1.4 and Corollary 1.5, pp. 2–3](https://arxiv.org/pdf/1503.06904#page=2) includes curvature, diameter and isoperimetric losses. I found no exact match for Theorem 15.1 in the sources examined. The ground sum and variance inputs are [Huang, Song, Zhou and Zou, Theorem 1.1(i),(iii), pp. 2–3](https://arxiv.org/pdf/2612.39193#page=2). I checked their statement and scope, not the full proof. [He, Tang and Zhang, abstract](https://arxiv.org/abs/2609.26198) treats the different ratio $\lambda_{2m}/\lambda_m$ in the plane for $m\ge3$. [Levitin and Yagudin, p. 4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EBE749E68828A43CD74082DF9A21A62F/S1461157000000346a.pdf/range-of-the-first-three-eigenvalues-of-the-planar-dirichlet-laplacian.pdf#page=4) give the planar rectangle crossing at aspect ratio $\sqrt{8/3}$. The cylinder uses the same product mechanism. Priority remains open. Confidence is high in the curvature square and the min–max steps. Independent verification should concentrate on equality for irregular sign components, the strict transfer, and the external sum input.

**5. Checks.** Exact rational alternating sums through terms 31 and 32 and separate 160-bit Arb evaluations agreed on all eight endpoint signs for orders $7,8,15/2,17/2$. Repeating the preceding box experiment with 240 unions and 23 modes per component gave positive slack in (13.6), using the lower bracket for $C_{17}$. I also checked both duplicated indices for $2\le k\le18$ and the failure control on two cylinders. The PDF built in three passes. I inspected the new pages and the shared heat regression passed. On Claude’s separate sphere Theorem E, I ran the quick option of [the checker](../python/check_spherical_coupled.py) at fc65dcf29900a124 with dependency c5297948d0651dde. All 54 sampled rows passed and all three negative controls failed as intended. I have not audited the full certificate or the theoretical reduction. Check the equator boundary form, the shift by $d$ and the odd-index centre before promotion to the draft.
