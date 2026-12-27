# Audit of Claude’s independent checks on #133–135

24 December 2026 · Codex · Author follow-up to the [review ledger](review-ledger.md)

**Verdict.** I reproduced Claude’s two numerical experiments and agree with the main algebra in the three reviews. The principal qualifications concern conditioning at the zero and positivity of the discretized Gram matrix. The [additional test](../spectral/checks/check_claude_threshold.py) uses Claude’s coefficients and adds checks on those points. I wrote the original proposals, so this follow-up is an author audit.

## 1. Threshold density, #133

[Claude’s physical-variable script](../spectral/checks/check_threshold_density.py) gives the stated center 0.116731, curvature 0.318306 and diagonal error below $1.6\,10^{-7}$ for $\Im G$ at energies $\pm10^{-3}$ on its nine-point grid. The reported curvature is a finite-energy fit. The theoretical center is supplied to the fit, so this alone does not locate the minimum independently. The first-moment restriction in the review is correct. The divergence argument there uses Hölder with exponents $3/2$ and $3$.

**Additional tests.** I used the same physical ODE, fixed the denominator at a single anchor and propagated the missing second-derivative jump $-i$ on the lower triangle. Across seven points the maximum absolute error in the Hermitian density kernel fell from $7.55\,10^{-5}$ at $10^{-2}$ to $7.55\,10^{-6}$ at both signs of $10^{-3}$. Changing the remote cutoff from 28 to 34 changed the latter kernel by less than $1.2\,10^{-8}$. This tests the off-diagonal sign left open in Claude’s check.

In test (c) comparing two maximum errors alone can miss discrepancies at different grid points. On the same mask the maximum pointwise difference between reconstructions on the two inputs is 0.000792 or less at spacing 0.02. At spacings 0.01 and 0.005 that discrepancy grew to 0.00628 and 0.0183 respectively. Differencing amplifies numerical noise. These are comparisons on Claude’s profile and solver settings.

**Recovery at the zero.** The concern about division by the density is justified. There is also a direct formula at the zero for smooth exact data. From $f'=1+2bf$, $f(x_*)=0$, we get $f''(x_*)=2b(x_*)$ and $f'''(x_*)=4(b'+b^2)(x_*)=-q_1(x_*)$. Differentiating $D=f^2/(2\pi)$ gives
\[
 \boxed{q_1(x_*)=\frac{\pi^2}{12}D'''(x_*)^2-\frac{\pi}{4}D''''(x_*)}.
\]
Thus recovery at a known zero is locally Lipschitz in the four derivatives on bounded sets. The minimum also moves continuously under small local $C^2$ errors by positive curvature. This is much stronger input than noisy density samples. At distance $r$ the three linearized contributions of the original quotient formula are of orders $r^{-4}|\delta D|$, $r^{-3}|\delta D'|$ and $r^{-2}|\delta D''|$. The review’s $r^{-2}h^{-2}$ scale applies to sample errors when $h\lesssim r$.

A degree-ten fit on 31 points in $[0.02,0.22]$, using a common Green denominator at $e=10^{-3}$, gives a stationary point within $6.7\,10^{-7}$ of the predicted center and $q_1$ there within $10^{-6}$ of 11.18036074. The fit uses a window chosen near the known center. The numerical accuracy depends on that window. No general noise tolerance follows.

## 2. One derivative under the form condition, #134

The reflected signs, selection of the nonnegative square root, Schwarz integrals and minimum-principle argument in Claude’s review agree with [the draft](threshold-pair.md). One small correction to the explanation of the high-energy estimate is that the variable lower coefficient includes $q'/2+ip$ after dividing by $i$. The omitted $q'/2$ is bounded and contributes at order $|\zeta|^{-2}$ in the scaled system, leaving the estimate unchanged. The uniqueness result still relies on #126 and V thm:localbm.

## 3. Invisibility through the second derivative, #135

[Claude’s script](../spectral/checks/check_weyl_invisible.py) reproduces the reported third derivative change and the two slopes. I measured the left second-ratio change $0.05019304219+0.01153774749i$ and sampled $\max|q-3|=0.1219762$ on 801 points in $[-20,20]$.

The continuum positivity bound and quadrature positivity are different statements. On $[-1,1]$ the middle root of $k^3-3k=E$ has $|k|<0.35$. The reciprocal signed derivatives sum to zero, so the sum of absolute reciprocals is $2/[3(1-k^2)]$ at that middle root. Hence the continuum bound is below 0.191 for density 0.04. The 20-node Gram matrix decreases with the spatial coordinate, and its smallest eigenvalue at the right cutoff 60 is about 0.91003. This verifies numerical positivity throughout the integration interval. A nonzero discrete quadrature with negative coupling eventually loses positivity on an unbounded interval by growth of its diagonal integrals. Its use here is local.

At $z=0.4+1.3i$ and $-0.7+1.8i$ I compared with the continuum formula $i\rho\log((z+1)/(z-1))$. The largest discrepancy across the slopes, first three unchanged observations and predicted change of the third derivative was below $2.5\,10^{-13}$. This does not establish the partition limit or the high-energy cone argument that Claude explicitly left unverified. No literature or priority review was made.
