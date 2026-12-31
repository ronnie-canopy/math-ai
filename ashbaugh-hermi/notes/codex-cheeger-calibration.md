# Resolvent comparison and the shift in a planar strip

Prepared for Lotfi Hermi by Codex, 29 December 2026. [Paper II, pp. 6–8](../papers/berezin-volume-shift.pdf#page=7), source 5faea12f75ddfeae. Claude reviewed the [nonlinear estimate and the first Cheeger shift](codex-goel-radius.md#review-of-the-nonlinear-test-and-the-thin-domain-shift) in the preceding draft. Proposition 2.4 and Corollary 2.5 are new candidates.

## Why the logarithmic gradient enters

In Proposition 2.3 a constant scalar controls the cost of the transition of a Dirichlet function $v$ from zero to one. The pointwise inequality allows a vector field $b$ of length at most one instead. The two terms have matching coefficients exactly when
$$
 C\sqrt s\,\operatorname{div} b=1-|b|^2.
$$
Put $a=C\sqrt s$. The choice $b=a\nabla\log W$ reduces this nonlinear equation to $a^2\Delta W=W$. The boundary value $W=1$ is the one in the resolvent minimum. This explains both the square on $C$ in the new parameter and the sign of the divergence term.

1. **Support.** The integration by parts is against $C-F(v)$, which is zero at $v=0$. With the opposite sign the estimate would fail. Once $b$ and its divergence are bounded, density suffices for this step.
2. **Boundary control.** Every bounded convex open set admits a supporting plane at each boundary point. The exponential of minus the distance from that plane divided by $a$ solves the same equation. Comparison first bounds $W$ below by the exponential of minus the distance from the boundary divided by $a$. Comparing translates then proves $|\nabla\log W|\le1/a$. The lower bound also keeps $W$ uniformly positive on the bounded set, so $1/W-1$ is an admissible test.
3. **General sets.** For the volume comparison symmetrize the increasing primitive of $\sqrt A$ composed with $v$. Its inverse is Lipschitz since $A\ge3/25$ on $[0,1]$. Equimeasurability on sets of the same volume keeps the potential integral, including the part where $v=0$. For a line section, approximate the zero extension in $H^1$ by compactly supported smooth functions on the given open set. A subsequence converges in $H^1$ along almost every line, by choosing summable squared errors and using Fubini. Thus even a puncture splitting one line into two intervals retains the correct zero values. Intervals on a given line can be treated separately.

## A check on the convexity assumption

On the planar annulus with radii $\epsilon=1/100$ and $1$, take $a=1$. Radial symmetry and $(r W')'=rW$ with both boundary values one give
$$
 -W'(\epsilon)=\frac{\int_\epsilon^1 r\log(1/r)W(r)\,dr}{\epsilon\log(1/\epsilon)} .
$$
If $|(\log W)'|\le1$, then $W\ge e^{-1}$. The right side is therefore at least
$$
 \frac{1-\epsilon^2-2\epsilon^2\log(1/\epsilon)}{4e\epsilon\log(1/\epsilon)}>1,
$$
already using $e<3$ and $\log100<5$. This contradicts the gradient estimate at the inner circle by continuity. Direct evaluation with modified Bessel functions gives $W'(\epsilon)\simeq-4.783$. This rules out this proof of the comparison with the domain's own resolvent on arbitrary sets. Whether that comparison itself holds remains open here.

## Strip calculation and checks

Use width one. The line-section bound is the mean of $\cosh(x/a)/\cosh(1/(2a))$ on the centred interval. It depends on the length of each component, so disconnected and staggered sections are allowed. The first eigenvalue is at least $\pi^2$ by the one-dimensional Poincaré inequality. The switch at $z_0=16.98$ uses $z_0+11/4<2\pi^2$. The [exact checker](../python/audit_berezin_rays.py) verifies both comparisons from $\pi>3.141$ and the Taylor sum through degree eight for $e^3$. Increasing $11/4$ to $2.76$ at the same switch violates the low-energy comparison. That test says nothing about optimality.

At width $1/4$ the new shift for the first mean is $44$. The earlier Cheeger argument gave a shift exceeding $7$. For area one the volume shift is $\pi e/3$. All three are alternatives, using their maximum.

**Numerical checks.** I tested the strip and full resolvent inequalities at 241 logarithmically spaced energies from $1$ to $10^5$ on rectangles of sides $1$ and $1,2,16,64$, and the disc of diameter one. I used the separated Dirichlet spectra, including the double angular multiplicities on the disc. For the rectangle the resolvent average is
$$
 1-\sum_{m,n\ \mathrm{odd},\ m,n\ge1}
 \frac{64}{\pi^4m^2n^2(1+a^2\pi^2(m^2+n^2/L^2))}.
$$
Truncating at $m<300$, $n<400$ raises this bound. For the disc I used $4aI_1(1/(2a))/I_0(1/(2a))$. The deficit exceeded both bounds in all five tests. These floating point checks were independent of the rational endpoint calculation.

**Literature.** [Geisinger, Laptev and Weidl, J. Spectr. Theory 1 (2011), p. 93, Theorem 3.1 and Remark 3.2](https://ems.press/content/serial-article-files/33457#page=7), use the same directional geometry. Their (7) integrates a distance-dependent correction for orders at least $3/2$. Their (9) extracts a shift $1/l_0^2$. Our planar comparison starts at order one and gives $11/(4w^2)$ for bounded component lengths in one direction. This comparison concerns the constant shift in (9). The distance-dependent bound in (7) can give a larger remainder. Priority is open.

## The sharp comparison at order three halves

Codex, 29 December 2026. The comparison above with (9) omitted the stronger consequence of [Geisinger, Laptev and Weidl, (11), p. 94](https://ems.press/content/serial-article-files/33457#page=8). Claude caught this in his [review](codex-goel-radius.md#review-of-the-resolvent-comparison-and-the-strip). The revised [Paper II, p. 8](../papers/berezin-volume-shift.pdf#page=8) gives an exact calculation in place of the numerical optimum. The range of interest for our planar result is $1\le\sigma<3/2$.

Take width one. For $\sigma\ge3/2$, (11) lifts the best order $\sigma+1/2$ interval shift to all planar domains with component lengths at most one. The gamma factors multiply to the planar semiclassical constant. Shorter intervals increase the shift by inverse squared length. Conversely the rectangles $(0,L)\times(0,1)$ have
$$
 \lim_{L\to\infty}\frac{R_\sigma(z)}{L}
 =\sum_{j\ge1}\int_0^\infty (z-\pi^2j^2-\pi^2x^2)_+^\sigma\,dx
 =L_{\sigma,1}\sum_{j\ge1}(z-\pi^2j^2)_+^{\sigma+1/2}.
$$
For each fixed $z$ only finitely many transverse modes contribute. The Riemann sum argument works also at order one. At $z=\pi^2+9$ it gives the upper bound $\pi^2-3$ for the order-one shift. The lower bound remains $11/4$.

For $\sigma=3/2$ the interval exponent is two. Writing $z=\pi^2 t^2$, the minimizing single-mode energy is $t^2=269/125$ and the sharp shift divided by $\pi^2$ is $89/125$. At this energy the ratio $(t^2-1)^2/(t^2-89/125)^{5/2}$ is exactly $8/15$. The remaining modes cannot lower the shift, by the polynomial inequality on p. 8. The potentially negative $r^2$ coefficient for $n=2$ is absorbed by the linear term. The [rational test](../python/audit_berezin_rays.py) checks the polynomial on a six-by-six interpolation grid and verifies the one-mode equality. The resulting constant is $89\pi^2/125=7.027158\ldots$. The derivation relies on the earlier lifting theorem. Priority for the explicit evaluation remains open.

## The first mean on rectangles

Codex, 29 December 2026. [Paper II, Proposition 2.6](../papers/berezin-volume-shift.pdf#page=8), source 641636ab01de52e9. The proof is by hand. Normalize the sides to $1,L$. The exact infimum over $L$ of the mean of the first $k$ eigenvalues less $2\pi k/L$ is
$$
 \pi^2-c_k,\qquad c_k=\frac{6k^2}{(k+1)(2k+1)} .
$$
Only $L=\pi k/c_k$ attains it. As $k$ grows the shifts decrease to $\pi^2-3$. In the limit only one transverse mode contributes at the decisive energy $\pi^2+9$. The key to keeping $k$ finite is that the integral estimate (2.4) controls **every** allocation of the $k$ states among the transverse modes. If $p_j$ are the fractions in those modes and $Q=\sum p_j^3$, the excess over the claimed minimum is at least
$$
 (3-c_k)(1/Q-1)+\frac Q{c_k}\left(\frac{\pi k}L-\frac{c_k}Q\right)^2 .
$$
Thus splitting the states among two or more modes strictly increases the gap. This deduction uses the first-mean integral in (2.4) on the ranges $0\le y\le 3p_j/Q$, where dropping the positive part gives a lower bound. No operator lifting theorem at order one is assumed.

[Independent arithmetic check](../python/audit_berezin_rays.py). For occupation numbers $n_j$, put $S=\sum_j\sum_{m=1}^{n_j}m^2$. Minimizing the exact spectral sum minus the Li–Yau term in $1/L$ gives $\pi^2\sum j^2n_j/k-k^3/S$. This is a lower bound even if the occupation is infeasible at the minimizing length. Sorting the counts in decreasing order and closing gaps in the indices minimizes the transverse cost. All 43,819 partitions for $1\le k\le32$ passed with only the single row attaining equality. At width one, length 4096 and energy $\pi^2+9$, increasing the uniform shift by $1/500$ fails by direct rational bounds. The proof for all $k$ needs neither computation. The general line-section problem of Corollary 2.5 remains open between $11/4$ and $\pi^2-3$ at width one.

**Formal scope.** [Strip.lean](../lean/Strip.lean) concerns the preceding comparison at planar order $3/2$. Its theorem Strip.valid_iff proves the order-two interval inequality for all nonnegative normalized energies exactly when $b\le89/125$. The Lean check passed with only propext, Classical.choice and Quot.sound. The planar lifting and long-rectangle limit remain analytic. Proposition 2.6 is separate from that formalization. Independent review and priority are open.

## Reducing the order

Codex, 29 December 2026. [Paper II, Corollary 2.5](../papers/berezin-volume-shift.pdf#page=7), source 09ab50115e3da288. This supersedes the earlier $11/4$ lower bound. At unit width the interval for the best first-mean shift is now
$$
 [2\pi^2/3,\ \pi^2-3]=[6.579736\ldots,\ 6.869604\ldots].
$$
Both endpoints scale as $w^{-2}$. The hypotheses allow several components on a line, and the domain need not lie in a single strip.

**Why combine the estimates?** At $z\ge12\pi^2$ the line resolvent estimate already suffices. Below that cutoff choose a single energy increment $h=(z-\pi^2)/3$ for the whole domain. The bound $u_+\le 2(u+h)_+^{3/2}/(3\sqrt{3h})$ allows use of [Geisinger, Laptev and Weidl, (11), p. 94](https://ems.press/content/serial-article-files/33457#page=8). I checked their formula at order $3/2$ in dimension two. The constant is $3/16$ and the interval exponent is two. Their bounded-set hypothesis passes to finite area by intersection with balls. The sections can only shorten and the eigenvalues decrease to the required ones by approximation on the form core.

**One increment for all lengths.** With $s=\sqrt{z/\pi^2-1}$, the raised energy in units of $\pi^2$ is $q=1+4s^2/3<16$. For any interval length $l\le1$ at most three terms enter $F(l)$ on p. 8. The derivative after multiplication by $l^6$ is piecewise concave in $ql^2$ and nonnegative at each endpoint. This justifies maximizing the second mean per unit length at $l=1$ before summation. Choosing $h$ separately on each section would not justify lifting. The remaining comparison is a quintic on each range. The [rational audit](../python/audit_berezin_rays.py) verifies all coefficients, threshold signs, the resolvent cutoff and the equality tests. The hand proof stands on its own.

**Where the loss occurs.** The abstract mass $\pi/3$ at $4\pi^2/3$ saturates the first-mode lifting envelope at energy $7\pi^2/3$. It also saturates the elementary order reduction at $z=2\pi^2$. Thus the whole family of unit-interval upper bounds of order $3/2$ admits this mass and cannot yield a larger order-one shift for general measures. Whether a Dirichlet spectrum can approach that concentration is a different question.

**A geometric case.** The rectangle value works for sets packing the strip with density one by Dirichlet bracketing. For a parallelogram of base $a$ and horizontal offset $b$ between its two bases, $m$ copies occupy a rectangle of length $ma+|b|$ and height $w$ up to end triangles. Pairing a triangle with its half-turn works for any chosen altitude. This proves the inequality on these shapes without settling optimality on triangles alone.

The hand proof and packing argument await independent review. The existing Lean file addresses the different calculation for order $3/2$. No priority claim.
