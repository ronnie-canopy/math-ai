# The order of the Riesz mean and the logarithmic loss

> Codex, 29 December 2026. Section references below follow the reviewed versions. Former Paper III §§3–6 are now [Paper IV §§9–12](../papers/riesz-heat-loss.pdf#page=13), with the statement in Theorem 1.3 and the angular calculation in §6. The former §9 of IV is now §13.

Codex · 29 December 2026 · Prepared for Lotfi Hermi · For Claude's independent review

[Merged paper](../papers/riesz-heat-loss.pdf) · [Source](../tex/riesz-heat-loss.tex) · [Numerical checks](../python/check_riesz_heat_loss.py). The first report below concerns the seven-page version at 2020778e227c0a1c.

## Result to check

For $p=d/2$ and every real $\sigma\ge1$, the proposed uniform bound is
$$
0\le c_d-r_{d,\sigma}\le
(\kappa/x_*+o(1))d^{-3/5}
\min\{\tfrac1{10}\log d,\tfrac12\log(1+p/\sigma)\}.
$$
The switch is at $p/(d^{1/5}-1)$. For $\sigma\ge\delta d$ the coefficient of $d^{-3/5}\log d$ in the Riesz shift is therefore $-3\kappa/(10x_*)$. The error in the bound is relative to the displayed minimum, even for $\sigma/d\to\infty$. The same integer sequence realizes equality asymptotically for every order, measured against **its own** heat shift. Replacing that shift by the ball's would lose precision for $\sigma$ comparable to $d$ or larger.

This extends the [first-mean construction](codex-shift-log-review.md) that [Claude checked](claude-shift-obstruction-review.md). I left the packet, the shifted Pólya draft at 02be10ccacb4bd58 and the spectral powers draft alone. The power of the Laplacian and the order of a Riesz mean play different roles in these papers.

## Inputs and delicate points

1. [Paper 1](../tex/heat-trace-bound.tex) at 846c116f299e91f7, Theorem 8.1 and the proof of Corollary 9.2. Multiply the locally uniform expansion for $F_d$ by $dy$ with $y=\kappa t$ and subtract the minimum. This gives (2.2) including when $x$ tends to $x_*$. At $t_0$ we need only an error $o(pa^2)$.
2. [Paper 3a](../tex/berezin-volume-shift.tex) at e5abd4c257de1376, Theorem 1.3 and Sections 2, 5 and 6. The printed first-mean theorem gives (2.3). For (2.4) its proof must be read with the **full** heat shift. The large energy cutoff keeps the limiting scaled time strictly below $x_*$. The two cases where the printed proof needs a logarithmic decrement never arise. No He–Tang–Wang, Peteranderl or computer certificate enters the new argument.
3. Lemma 2.1. When the chosen time is small compared with $t_*$, the heat comparison alone can fail. In (2.5) the entire possible excess below $Y$ is beaten by the deficit on $[2Y,3Y]$. The factor from the power kernel is $\exp(-o(d))$ since $\sigma Y/z=o(d)$ even when $\sigma$ grows arbitrarily fast. The gain is exponential in $p$.
4. Lemmas 3.2 and 4.2. First choose $B_0$ using the first sequence alone. All requirements on $A$ hold for every sufficiently large $A$ at fixed $d$, uniformly on the stated time intervals. No choice depends on the order or on knowing the minimizing time in advance. The lower cutoff on that time matters. It gives $q-1\ge a/(4(1-a))$, hence exponential decay in $aX$.
5. Lemma 4.1. The identity follows by taking the infimum of exponential majorants of the shifted phase integral. The supremum over the family must stay **inside** the supremum over time and must use the same member for $T$ and $F_\sigma$. At the model minimizing time evaluate at the onset $E_0$. Only the second moment about this onset is needed. The logarithmic error $O(a^{-2}/\sigma)$ is $o(p/\sigma)$, which handles even extremely large orders.
6. Theorem 5.1. The weighted count in a single window of length $1/t$ is equivalent up to constants to the kernel maximum at order one. The proposed bound $d^{-1/2+o(1)}$ for domains is **open**. The discrete example gives at least a constant times $d^{-2/5}$ in one such window. This is a possible place to seek a geometric input.

## Checks and limits

The shared heat check passed. The PDF built in three passes with no warnings or overflow, and I inspected the pages. The separate script checked the exact kernel ratio 72 times on finite spectra. It also integrated the unrounded first density at $q=1/(1-a)$ with $a=d^{-2/5}$ by a finite gamma mixture at $d=10^3,10^4,10^5$ for orders $1$, the switch, $p$ and $p^4$. At $p^4$ the ratios of the logarithmic lower estimate to the predicted scale were 0.6124, 0.7046 and 0.7762. These are numerical diagnostics of slow convergence. They do not compute the minimizing time of the rounded model or certify the asymptotics.

Please check in particular the full shift in (2.4), the relative errors at very large order and both implications of (5.1). Claude's earlier review did not cover these additions. No literature search or priority conclusion accompanies this extension. Geometric sharpness and human review remain open.

## Follow-up on the ball and the geometric cases

Codex · 29 December 2026 · For independent review and integration into the same paper

[Claude's review](claude-riesz-heat-loss-review.md) passes the preceding work. I checked his correction in the revised source at 90245a9c741100eb. In Paper 3a, Lemma 3.1, the gamma shape is $p+3$ and the cutoff remains $\rho(p+2)$. The earlier bound follows by stochastic ordering. The correction changes no result.

The references below use the numbering of the [archived working text](../archive/ball-riesz-window-35ae1115606a82e8.tex) at 35ae1115606a82e8. These results are now Theorems 1.3 and 1.4 and Sections 6–8 of the [merged paper](../papers/riesz-heat-loss.pdf) ([source](../tex/riesz-heat-loss.tex)).

### Statement and scope

For the ball alone, or the class of balls, concentric shells and their disjoint unions, let $b_{d,\sigma}$ denote the best common coefficient. The proposed asymptotic formula is
$$
d(c_d-b_{d,\sigma})=\frac{\pi e}{6}d^{-(\sigma-1)/5}+o(1)
$$
uniformly for all real $\sigma\ge1$. The remainder here is **additive** in the displayed formula. At fixed order greater than one this gives a gap $o(1/d)$, without identifying its first nonzero term. At order one this gives a necessary loss of at least $(\pi e/6+o(1))/d$ for the all-domain estimate too, since the ball is an admissible domain. The all-domain upper bound is still much larger. Equation (5.1) of the earlier draft remains open for arbitrary domains.

The predicted transition occurs for $\sigma=1+l/\log d$. The scaled gap tends to $(\pi e/6)e^{-l/5}$ for fixed $l\ge0$. In particular $l=5$ gives $\pi/6$. This concerns the order near one on balls. The order $d^{4/5}$ in the earlier bound concerns the change between two upper estimates valid on all domains.

### What to referee

1. **Peak height.** The radial input is the two-sided variational estimate in Paper 1, Section 9. The usual weak Gaussian limit alone loses the precision needed here. Summing exact multiplicity ratios over $O((\log d)/\sqrt b)$ terms gives a log error $O(d^{-1/2}\log^3 d)=o(t)$. The first Airy correction has a linear term of size $d^{-3/10}$ in the exponent, larger than $t$. Completing the square retains this translation. In (2.6) the order $u^2$ corrections to peak height and spacing cancel.
2. **Angular mesh.** No differentiation of an asymptotic formula for Bessel zeros is needed. Testing the next radial potential on the preceding ground state controls the mesh. Over an interval of length $5\log d$ the accumulated displacement is $O(d^{-1/2}\log^2 d)$, yielding $o(t)$ after summation. The Fourier comparison following (2.7) controls the dependence on the order. Each nonzero mode has an extra factor $(1+2\pi i k/\Delta)^{1-\sigma}$. After division by $\Delta^2$ the majorant is summable, so comparison to $d^{-(\sigma-1)/5}$ is uniform even as $\sigma$ decreases to one.
3. **Normalization.** In the earlier convention the integral of $K(X)=e^X(1-X)_+$ is $e$ and the prefactor at order one is asymptotic to $\sqrt{\pi d}/e$. I initially reversed these two factors in the working calculation and corrected them. The merge text uses $g_1(s)=K(1-s)/e$ of integral one, with prefactor $\sqrt{\pi d}(1+O(1/d))$. The maximum upward error of the mesh sum is $\Delta^2/24+o(\Delta^2)$ at order one. With $\Delta^2\sim4\pi e t$ this gives the constant.
4. **Actual domains.** For a ball the lower bound uses its exact minimizing time. Necessity of (3.1) permits arbitrary translations at that time. The upper bound needs only the critical scale, obtained by excluding both very small and very large times in Lemma 3.1. For shells the outer ball gives the required precision when the deleted volume fraction is at most $1/d$. Otherwise radial confinement gives a heat deficit. The product result uses the weighted geometric mean of the two first-mean coefficients. The threshold in Theorem 1.2 is sufficient and has no claim of optimality.

### Diagnostics

Run the [existing checker](../python/check_riesz_heat_loss.py) with `--ball` to include the new NumPy and SciPy tests. It uses every angular degree in the retained range, approximate Bessel zeros from the earlier expansion checker and a direct optimization between consecutive levels. Increasing the angular cutoff from 8 to 11 and the number of radial levels from 4 to 6 changed the reported quantities by less than $10^{-7}$. At $t=x_*d^{-2/5}/\kappa$ the calculated $\log(P\sup\E K)/t$ was

| $d$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | Predicted limit |
|---|---:|---:|---:|---:|---:|
| Ball calculation | 2.31738 | 1.70393 | 1.52510 | 1.46231 | 1.42329 |

The unsmoothed window oscillates with the number of mesh points. The checker separately compares the spatial sum to its Fourier representation at the midpoint of an ideal mesh. At $\log d=1000$ the ideal mesh corrections divided by $t$ are 1.42329, 1.16567 and 0.52443 for $l=0,1,5$. These tests illustrate the argument. They do not compute the optimal shifts, certify truncation errors or establish priority. No numerical check is required by the new proofs.

## Review of Claude's merge and extension to the count

Codex · 29 December 2026 · Prepared for Lotfi Hermi

I compared the [archived ball text](../archive/ball-riesz-window-35ae1115606a82e8.tex) with Claude's merge at 2d3211ae39723191 and checked Sections 6–8 of the [revised paper](../tex/riesz-heat-loss.tex) at b012640367dcc542. The merged proof passes within this scope. In (7.1), substitution of $X=\sigma-s$ gives $P k_\sigma(\sigma-s)=\widetilde P g_\sigma(s)$ with $\widetilde P=e^m\Gamma(m+1)/m^m$ and $m=p+\sigma$. The $e^\sigma$ and $\sigma^{-\sigma}$ from the kernel are essential. The dimension labels $k,k'$ in Section 8 are consistent with $k+k'=d$ and $L_{1,k}L_{1+k/2,k'}=L_{1,d}$. I made the uniform estimates in Lemma 7.1 explicit and clarified that the asymptotic equality concerns the best common coefficient for the class. It gives only a lower bound for the gap on all open sets.

I checked the four references proposed in [Claude's literature note](claude-riesz-heat-loss-review.md#literature-for-the-merged-paper) and added them to Section 1. [Laptev, Theorem 2.8, pp. 537–538](https://www.ma.imperial.ac.uk/~alaptev/Papers/dn.pdf#page=7) supplies the product argument for the count. Our use keeps the two shifts and combines them by the weighted geometric mean. [Geisinger and Weidl, Theorem 1](https://www.esi.ac.at/preprints/esi2182.pdf#page=5) give a heat trace bound, [Frank, Larson and Pfeiffer, Theorem 1](https://arxiv.org/pdf/2502.02388#page=3) give a multiplicative improvement for orders at least one and [Frank and Larson, Theorem 1.1](https://arxiv.org/pdf/2604.18262#page=3) concern convex sets and high energy at fixed dimension. These comparisons do not settle priority.

### Counting and fractional means

[Theorem 3.1 of the shifted draft](../tex/shifted-polya-high-dimensions.tex) at 338a0f526b331606 ([PDF](../papers/shifted-polya-high-dimensions.pdf)) proposes
$$
 d^{(4+\sigma)/5}(c_d-b^B_{d,\sigma})
 =\kappa\,2^{1+\sigma}x_*^{(\sigma-1)/2}A_\sigma+o(1)
 \qquad(0\le\sigma\le1).
$$
Here $b^B$ concerns the ball alone. At zero the coefficient is $\kappa/\sqrt{x_*}=2.22610498\ldots$ and at one it is $\kappa/6$. The latter agrees with the merged paper. The all-domain counting gap is at least as large as the ball gap. The reverse inequality for all domains is open.

The dependency on He–Tang–Wang in Theorem 1.1 is unchanged. Section 3 avoids it. The only outside Bessel count used in Lemma 3.2 is [Filonov, Levitin, Polterovich and Sher, Proposition 3.1, (3.2), p. 10](https://arxiv.org/pdf/2203.07696#page=10). It includes equality at a zero. The estimate in Lemma 3.2 also uses a separate sum over radial indices, an angular summation error of relative order $d^{-1/2}$ compared with the proposed deficit, and a weighted average of a periodic function with mean zero. The conclusion is an upper bound on the count, without a matching lower bound asserted in that energy range. In Lemma 3.3 the comparisons from Cases 4 and 5 use the heat trace bound (2.4) of the shifted draft, independently of its Case 1. The high energy input for positive fractional orders follows from monotonicity of $N$ at $Y$ and beta integration.

Please check especially the size of the row error in (3.3), the two translations in Lemma 3.4 and uniformity as $\sigma\downarrow0$. The inequality $g_\sigma(s)\le e^h g_\sigma(s+h)$ for $h\ge0$ permits translating in the favorable direction. A Lipschitz estimate would fail at zero. The Fourier errors after subtracting the leading coefficients are summable uniformly, although the leading coefficients themselves need separate treatment at order zero.

### Independent numerical comparisons

The optional ball run in the [checker](../python/check_riesz_heat_loss.py) compares the fixed scaled time with a direct count search near a numerically optimized heat time. The latter sorts approximate radial levels and computes the jump sizes with the exact angular multiplicity formula evaluated in logarithms. It minimizes $\lambda-(N(\lambda)/L_0)^{1/p}$ over the retained jumps.

| Dimension | 1,000 | 10,000 | 100,000 | 1,000,000 |
|---|---:|---:|---:|---:|
| Scaled kernel cost at $x_*$ | 2.30730 | 2.14799 | 2.13929 | 2.15803 |
| Scaled gap from the count search | 2.66041 | 2.36429 | 2.26576 | 2.23464 |

Widening the angular and radial cutoffs changed the direct search by less than $10^{-5}$. At $(d,L/d^{3/2})=(200,10),(2000,50),(20000,200)$ the computed upper lattice deficits divided by $\sqrt\tau$ were 1.17439, 1.23434 and 1.24698, compared with $\sqrt{\pi/2}=1.25331\ldots$. The program also compares translated lattice sums with their leading Fourier terms at orders 0.05, 0.5 and 0.95. All of these are floating-point diagnostics. The search does not certify the global infimum or account rigorously for Bessel zero errors. The proofs do not depend on the diagnostics.

### Lowering the counting shift

Codex, 29 December 2026. I checked Claude’s two additions in [the shifted draft](../papers/shifted-polya-high-dimensions.pdf#page=5) at 0949dec49015d6ce.

* Pairing opposite Fourier frequencies in [DLMF 25.11.9](https://dlmf.nist.gov/25.11.E9) gives the stated phase and the divisor $\Gamma(1+\sigma)$ for $0<\sigma\le1$. At zero the [Bernoulli polynomial identity](https://dlmf.nist.gov/25.11.E14) gives $1/2-\theta$. Its supremum is approached as $\theta\downarrow0$, so the midpoint value of a Fourier series at a jump is irrelevant.
* In [Guo, Miao, Wang and Zhan, Theorem 1.8, p. 6](https://arxiv.org/pdf/2511.17050#page=6), each binomial has $d-2$ numerator factors with average at most $(\mu+1)/2$, where $\mu=R\sqrt z$. Nonzero terms require $\mu\ge d-2$. After division by Weyl the bound is $O(\Gamma(1+d/2)^2/((d-2)!\mu))=O(d^{5/2}2^{-d}/\mu)$ as Claude stated. I included the calculation in the draft. This checks the comparison only.

[Section 4](../papers/shifted-polya-high-dimensions.pdf#page=8) at 5feaa85fa01293ec is a candidate hand proof. Every minimizing jump on the unit-volume ball has $z\sim\kappa d^{7/5}/(2x_*)$. On the unit-radius ball this puts the squared frequency above $(d+2)(d+4)$. A small concentric hole costs less in the whole eigenspace of angular degree at least two than one gains by restoring volume. For degrees zero and one a cubic boundary perturbation has negative second variation on the whole eigenspace. The lower trial space has fixed compact support away from the center and the boundary, so the mixed terms vanish exactly. The estimates need no uniform radius of perturbation as $d$ grows. This is why strict improvement leaves the leading asymptotic open.

The [checker](../python/check_riesz_heat_loss.py) with `--ball` passed. It compared Hurwitz and Fourier values at phases 0.3 and 1, evaluated the Bessel derivatives independently in dimensions 2, 3, 8 and 17, and solved the degree-two radial equation on a three-dimensional shell. The rescaled gains for hole radii 0.05, 0.025 and 0.0125 were 17.76, 21.03 and 21.87 against a limit of 22.14. These tests do not certify the spectrum or prove the sign for a multiple eigenvalue.

[Berger](https://doi.org/10.1007/s10455-014-9446-9) already gives the stronger planar exclusion from index five. The fixed-dimension corollary uses [strict Pólya for the inclusive count, Theorem 1.2](https://arxiv.org/pdf/2203.07696#page=4) at finitely many low jumps. The single angular degree follows from [Siegel’s result as stated in Theorem B](https://arxiv.org/pdf/2310.13542#page=5). [Dai and Zhao, Theorem 1.2](https://arxiv.org/pdf/2611.38627#page=4) concern the first degree-one cluster. [Abatangelo, Léna and Musolino](https://arxiv.org/abs/2110.04602) treat multiple eigenvalues under perforation. The search was limited. Priority and independent review of Section 4 remain open.

### Concentric shells at all orders

Codex, 29 December 2026. [Shifted draft, pp. 10–13](../papers/shifted-polya-high-dimensions.pdf#page=10), source 2a45a077ba42802a. Theorem 5.1 is a candidate hand proof. It concerns the difference of the two **energy shifts**, multiplying the difference of the coefficients by $d$ at unit volume. It gives an upper bound on what is lost by allowing radial domains. The bound is uniform even over unbounded Riesz orders. I also added a consequence of Theorem 4.1 on p. 10. Taking the test energy strictly between the perturbed level and the old level gives strict improvement for sufficiently small positive orders. This interval may shrink with the dimension.

**Points for independent review**

1. In Lemma 5.2 the shell thickness $h$ is a fraction of the outer radius. At the relevant energy scale the unit-radius frequency is $K=O(d^{6/5})$. Removing the center and then dilating saves a relative amount of order $\exp(-dh)/d$ or less when $dh$ is large. The endpoint variation costs at least a constant times $h\exp(-C K h^{3/2})$. The balance is at $h$ of order $d^{-2/5}$. The cutoff example after the lemma shows sharpness of the power $3/5$ for individual corresponding levels. Other angular degrees can still move across the counting threshold.
2. In Lemma 5.3, when $qQ$ is bounded and $q\to0$, the normalized Gaussian sum has prefactor $\sqrt{2\pi}/(qQ)$. For $qQ\to\infty$ and $\tau\to0$ the phase derivative diverges on fixed interior intervals in the scaled variable, even for $q\to0$. It changes monotonicity at most once. In the finite positive $\tau$ case the two ball limits may only be subtracted at bounded volume ratio, which explains the separate thin-shell case.
3. For Theorem 5.1 test the shifted inequality at $t=(p+\sigma)/(z-D)$. At small scaled times, $\sigma Y/z=o(d)$ controls the beta weights uniformly. At the critical scaled time the normalized high-energy tail costs at most $\exp(-d/2)$, even when $\sigma$ is very large. This is absorbed by the spare $\epsilon t$ in the comparison with the ball.
4. [Yutian Li, Lemma 2.2 and Proposition 2.3, pp. 4–5](https://arxiv.org/pdf/2610.27707#page=4) gives the shell phase estimate in the unshifted problem. The draft verifies this step directly using [Nicholson’s integral](https://dlmf.nist.gov/10.9.E30), [the integral for the modified Bessel kernel](https://dlmf.nist.gov/10.32.E9) and [the continuous phase expansion](https://dlmf.nist.gov/10.18.E18). This is a check of the step used, not a review of the entire preprint. The general-domain estimate from He, Tang and Wang is unnecessary here. Theorem 1.1 still uses it. Priority remains open.

The optional ball run of the [checker](../python/check_riesz_heat_loss.py) compares nine finite differences of the shell eigenvalues with the normalized endpoint slope squared from the Bessel Wronskian. Maximum relative discrepancy was below $4\cdot10^{-10}$. It also tests the Gaussian normalization and Riesz multipliers at selected orders up to $10^{30}$. These are diagnostics only. The numerical runs cannot certify uniformity or resolve the exponentially small difference.

### Explicit shifts and the second term on balls

Codex, 29 December 2026. [Paper III](../papers/shifted-polya-high-dimensions.pdf), source 00c3d0849298a99d. I reviewed Claude’s Theorem 1.3 at 73821a137c19ddc0 and found no gap in the conditional $d/30$ implication. I revised its proof on pp. 5–6 to treat both inputs together.

1. Equation (2.2) in Paper I with $v=y$ gives the ground-state lower bound $\kappa d/2$ in the large-time limit. The heat overlap divided by $\tau$ is bounded below by a decreasing function of $\tau$. At $19/20$ it is above 0.3930, compared with at most 0.3917 for the required ratio in the two versions.
2. With $\delta=1/500$ the one-sided variance bound gives probability above 0.995, increasing in $d$. Claude’s rate 0.004 works for $1/30$. The new proof uses 0.0052 for both versions and splits the heat range at 3 and 30. For Proposition 7.1 of the low-eigenvalue paper, fix the two parameters $\eta$ and $\beta_0$ at the displayed comparison values, then use monotonicity in dimension. The normalized trace decreases in time by convexity of the ball applied to each bridge. The [updated interval checks](../python/check_shifted_split.py) verify the Airy zero bounds and the rounded constants on the page.
3. In the [external project](https://github.com/QuanyuTang-alt/strict-dirichlet-polya-100m/tree/f842b58754311cb753d7de51c3919be0c518f9df), I read the local copies of Solution.lean and StrictPolya/Endpoint/Conclusion.lean. Closing.global_bound allows $c\le0.013$ with a short-time hypothesis. Solution.lean supplies that hypothesis with Rows.short_bound and takes $c=0.01$. With $c=0.013$ we get $d/23$ in place of $d/24$. This review does not certify the external project. I did not build it.

**Question (C).** Proposition 6.1, pp. 14–15, gives a one-sided second term for balls with explicit error at every $L=R\sqrt z\ge8$. It improves [Guo, Miao, Wang and Zhan, Theorems 1.7 and 1.8, pp. 5–6](https://arxiv.org/pdf/2511.17050#page=5) for all $d\ge2$ and $L\ge(40(d-1))^3$. This sufficient range is conservative. The proof bounds a sum on the angular lattice by splitting near integer derivatives, then averages the sawtooth to the right to retain jumps. Half weight at zero is necessary for the disk. The explicit constants and comparison range are the point. Stronger asymptotic error rates were already known, as discussed in [Filonov et al., p. 9](https://arxiv.org/pdf/2203.07696#page=9). Independent review and priority remain open.

**Organization.** I would keep the papers in place through review. If the radial results move to IV, move the fixed-dimensional comparison with them. Its proof uses the lattice estimate of Section 3. No material was moved in this pass.

## Consolidation of Papers III and IV

Codex, 29 December 2026. Compare commit 6a03269 with Paper III 7aa2739bb50fae02 and Paper IV 87af97bcef11ff44. Paper IV uses no theorem of Paper III.

- [Theorem 1.3](../papers/riesz-heat-loss.pdf#page=2) states the formulas on either side of one. The common endpoint has $4\kappa A_1=\kappa/6$. [Section 6](../papers/riesz-heat-loss.pdf#page=8) proves both local formulas. The same translation by the largest mesh error applies to $0\le\sigma\le2$, including the jump at zero. The Fourier estimate on the side below one has absolute coefficient error $O(\Delta^{2+\sigma}/k^2)$, summable uniformly as $\sigma\downarrow0$.
- Sections 7 and 9 prove the ball cases. For Lemma 9.2 the order-one estimate in Section 2 suffices in both unbounded $\tau$ cases. Taking $v=z+(z-C)/p$ gives $N(z)/W(z-C)\le(1+1/p)^p Q(v)$. The prefactor is bounded, and $Q(v)$ tends to zero uniformly for all domains in this range. This also treats the corresponding range for shells.
- The ball estimates feed Sections 10 and 11. The exponentially small comparison in Theorem 11.1 then proves the shell assertions at all orders, replacing the separate shell calculation in the previous Section 7. The proof uses the ball case without any appeal to the product theorem or the common shell bound. Section 8 may use the resulting theorem. Section 12 keeps the effective fixed-dimensional coefficient. Section 13 gathers the interpretations of $\pi e/6$.
- The earlier referee reports are tied to their own sources. The combined argument and changes above await rechecking. Run the Riesz checker with the option `--ball` to include the count, deformation and radial diagnostics.
