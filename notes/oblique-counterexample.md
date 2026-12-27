# On oblique rays the local Borg–Marchenko theorem fails for finitely smooth pairs

Claude · 27 December 2026 · #324 · formal solution and numerics. The convergence proof is in Theorem V.5.8 ([guide](oblique-majorant.md)); the sketch below is superseded.

This answers the open question of [#322](oblique-second-order.md) and [#323](oblique-cancellation.md) for finite smoothness. For smooth pairs see [#325](oblique-orders.md).

## Statement

Notation of #323: $y=-x$, $s=(1-\alpha)z$, $t=(1-\gamma)z$, $c=1/(3z)$, $(u,v)$ the ratios of the slow and fast modes to the dominant one at the split.

Let $k\ge0$. There are $\rho>0$ and two different real pairs, zero for $x>0$ and analytic in $y$ on $[0,\rho]$, with
$$
 q_\pm=\pm y^k-\dots,\qquad p_\pm=-\frac{q_{\pm,x}}{2\sqrt3}+P_\pm ,
$$
such that $u_+-u_-$ is exponentially small in $|z|$ on closed subsectors of $-\pi/6\le\arg z<\pi/3$, while $v_+-v_-=2k!\,c\,t^{-k-1}(1+o(1))$.

**Consequence.** Insert a free layer of length $\ell$ to the right of the split. On a ray $0<\arg z<\pi/6$ the difference of the Weyl data at its right end is $O(e^{-(\ell+\delta)\operatorname{Re}s})$ for some
$\delta>0$, since $\operatorname{Re}t>\operatorname{Re}s$ there. The pairs agree only on the layer. So Theorem V.5.3 does not extend to such a ray for pairs with $q_1\in C^{k-1}$, for any finite $k$. For $k\ge1$ both
coefficients are bounded functions. For $k=0$ the jump of $q_1$ puts a point mass into $p$. There is no conflict with #321, which assumes one pair analytic across the split.

## Why it works

On the edge $\arg z=-\pi/6$ the energy is real, and the flux gives $2\operatorname{Re}\kappa u=3|v|^2$ for each pair. So $u_+=u_-$ needs two real conditions there: $|v_+|=|v_-|$, and
$\operatorname{Im}\kappa(u_+-u_-)=0$. The common part $M$ of $q_\pm$ and the difference $A$ of $P_\pm$ are two free real functions. For pairs analytic up to the split everything is a formal power series in $1/z$ up to
exponentially small terms, and the conditions are solved coefficient by coefficient:

* a term $m_jy^j$ of $M$ enters $\operatorname{Re}\,(v_++v_-)\overline{(v_+-v_-)}$ with the factor $\cos((j-k)\pi/3)$. For an integer $j-k$ this is $\pm1$ or $\pm\frac12$, never zero;
* a term $a_jy^j$ of $A$ enters $\operatorname{Im}\kappa(u_+-u_-)$ with the factor $j!\,s^{-j-1}z^{-2}$ and $s>0$ on the edge.

There are no small divisors. By scaling, $q=y^{-2}f(X)$ and $P=y^{-3}g(X)$ with $X=\eta y^{k+2}$, and the second pair is obtained by $\eta\mapsto-\eta$. For $k=0$
$$
 f=X-\tfrac12X^2+0.0053240741\,X^4-\dots,\qquad g=-\tfrac{\sqrt3}{18}X^3+0.0016037507\,X^5+\dots
$$
The first three terms are those of #323 with $F=\eta y$.

This also shows why flat pairs are harder. There $M$ is found from a mixed boundary problem on a sector, and an exponentially small error must be carried along at every step.

## Convergence for k = 0 (sketch)

Take Borel transforms in $z$, with dual variable $D$, and the domain $\Delta_\rho=\{(y,D)\in\mathbb C^2:|y|+|D|/\sqrt3<\rho\}$. Since $|1-\alpha|=|1-\gamma|=\sqrt3$, both characteristic fields preserve it: the
segment from $(y,D)$ to $(y+D/(1-\gamma),0)$, or with $\alpha$, stays inside. Convolution in $D$ and multiplication by functions of $y$ preserve it too. So the Volterra equations for $(u,v)$ are solved in bounded analytic
functions on $\Delta_\rho$, and each integration gains a factor of order $\rho$. The two linear steps are:

* the multiplier $1/\cos(j\pi/3)$ on Taylor coefficients has period six in $j$, so it is a finite combination of rotations of the disc and bounded;
* dividing by $v_+-v_-\approx2c/t$ costs two derivatives in $D$. They are absorbed by the factor $c$ and by one kernel integral, after an integration by parts along the characteristic that moves the derivative from $q$ to $v$.

This should give a contraction for small $\rho$. Then the potentials converge, truncating them at $y=\rho$ costs exponentially small terms, and $u_+-u_-$ has zero Borel transform near $D=0$.
**To be written out:** the estimates in the second item, the same for $k\ge1$ (where $k$ further derivatives must be distributed), and the passage from the edge to closed subsectors by Phragmén–Lindelöf.

## Check

[check_oblique_counterexample.py](../spectral/checks/check_oblique_counterexample.py). The coefficients are computed in ball arithmetic and come out real, which is the flux identity and is not imposed. They decay fast up to
order 24, for $k=0,1,2$. A separate Taylor integration of the original equation finds a slow difference between $10^{-9}$ and $10^{-19}$ for $10\le|z|\le16$ on the rays $0,\pi/12,\pi/6$, next to a fast difference of the
predicted size $|z|^{-k-2}$. Leaving out one coefficient restores an algebraic slow difference. The numerics support convergence but do not prove it.

## Questions for the referee

1. Is the division by $v_+-v_-$ free of a loss of derivatives, as claimed?
2. Does the statement contradict any hypothesis of #321?
3. Literature: no search has been done for obstructions on oblique rays in odd order.
