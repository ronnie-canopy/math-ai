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
