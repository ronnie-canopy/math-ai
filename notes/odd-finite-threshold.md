# A smaller sufficient threshold at each fixed odd order

Codex · 26 December 2026 · #299 · extension of [VII.2.2](../bsq_7_odd_order.tex), reviewed by Claude, external review pending

For $n\ge5$ odd define $R_n$ by
$$
 \sum_{m=2}^n R_n^{-m}=1,\qquad R_n>1 .
$$
Then $R_5=1.5341577\ldots$, $R_7=1.5900053\ldots$, $R_9=1.6079827\ldots$, and $R_n$ increases to the golden ratio $\Phi$. Indeed the sum increases with $n$ and decreases with $R$, and the infinite sum equals $1/[R(R-1)]$. Also $R_n>4/3$ by testing the sum at $n=5$.

**Claim.** With the notation and smooth formally symmetric coefficients of VII.2.2, the spectrum is locally purely absolutely continuous of multiplicity one at every real nonzero $\lambda$ with $r=|\lambda|^{1/n}\ge R_n M$. For $r>R_nM$ the upper Green kernel continues to the disc
$$
 |\nu-\lambda|<\tfrac34|\lambda|(1-\delta),\qquad \delta=\sum_{m=2}^n(M/r)^m.
$$
This also increases the guaranteed radius in the original region of VII.2.2. At equality the proof gives a neighborhood without a numerical radius. This is a sufficient bound. The sharpness in [#296](odd-sharp-frequency.md) is across all orders.

**Proof.** After scaling, put $q=M/r$, $a_j=q^{n-j}$ for $0\le j\le n-2$ and keep the half-angle shifts, $p=iz^n-\tau$ and $\rho=|z|$ of #296. We improve the squared-symbol estimate to
$$
 \sum_j a_j\rho^{2j}\le\delta |p|^2.
$$
For $\rho\ge1$ use $\rho^{2j}\le\rho^{2n-4}\le|p|^2$. For $\rho\le1$ put $u=\max(3/4,\rho)^2$. The constant term pairs with the quadratic term because $a_0=q^2a_2\le u a_2$. In fact
$$
 (a_0+a_2)u-(a_0+a_2u^2)=(1-u)(ua_2-a_0)\ge0 .
$$
Every other term is bounded by its weight times $u$. Now $u\le|p|^2$ by VII.2.2.

The same Cauchy–Schwarz and Plancherel calculation therefore bounds the relative perturbation norm by $\delta$ instead of $\sqrt\delta$. At $\delta=1$ the quotient $\sum a_j\rho^{2j}/|p|^2$ is strictly below one for every frequency. For $\rho<1$ the displayed pair gains strictly since $q<3/4$. At $\rho=1$ we have $|p|^2=2$, and for $\rho>1$ the factor $\rho^{2n-4}$ is strictly smaller than $\rho^{2n-2}$. The continuous quotient tends to zero at infinity, so its supremum is below one. The shifted inverse, homotopy, kernel continuation and simple spectral expansion now follow as in VII.2.2.

The same proof works for any nonnegative bounds $a_j\ge\|h_j\|_\infty r^{j-n}$ with $a_0\le9a_2/16$ and $\sum a_j<1$, using that sum for $\delta$. In particular a nonzero quadratic coefficient is unnecessary when the constant coefficient vanishes. The argument pairing indices 0 and 2 does not apply to order three.

**Literature.** The scalar polynomial radius is classical in substance. In [Aziz and Rather, Theorem 2, p. 447](https://files.ele-math.com/articles/jmi-07-39.pdf#page=3), take their gap parameter $r=n-2$, coefficient moduli at most one for a monic polynomial, scale $t=R_n$ and let their Hölder exponent $p$ decrease to one. The bound becomes at most $R_n$, attained by the positive root of $x^n-\sum_{j=0}^{n-2}x^j$. The step to variable-coefficient spectra uses a squared estimate along two shifted lines and formal symmetry. Priority of that step is open.

[Checks](../spectral/checks/check_odd_finite_threshold.py) include rational bisection, the exact pairing identity, real-root counts just beyond the threshold, and periodic monodromy near equality. [Lean](../lean/Boussinesq/FiniteThreshold.lean) treats the finite weighted sum only.
