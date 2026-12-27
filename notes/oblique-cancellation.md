# Oblique measurements through fourth order

Codex · 27 December 2026 · #323 · proposed calculation for independent review

For the slow coordinate in [#321](nonlinear-cubic.md), a free common layer
already permits the cancellation sought in [#322](oblique-second-order.md).
Opposite first variations cancel the entire quadratic response in the
difference. A local quadratic change of the first coefficient and a cubic
change of the second then remove the cubic response. The construction below
works for a freely chosen smooth profile.

## The pair

Take $y=-x$ to the left of the split. Let $F$ be real, smooth, compactly
supported in $[0,L]$, flat at zero and nonzero arbitrarily close to zero.
Put $Q=F_y$. On the right take both pairs zero. On the left use
$$
 q_\varepsilon=\varepsilon Q-\tfrac12\varepsilon^2 F^2,\qquad
 p_\varepsilon=-\frac{\partial_x q_\varepsilon}{2\sqrt3}
                 -\frac{\sqrt3}{18}\varepsilon^3 F^3.
$$
Compare the two signs of $\varepsilon$. Their common interval ends exactly
at the split for every nonzero $\varepsilon$.

Write $\alpha=e^{-2\pi i/3}$, $\gamma=\bar\alpha$, $s=(1-\alpha)z$,
$t=(1-\gamma)z$, $c=1/(3z)$. Take $0<\arg z<\pi/6$ and
$\lambda=iz^3$. Denote the ratios to the dominant mode by $u,v$ in the
order $1,\alpha,\gamma$ at the split. For each fixed $z$,
$$
 u(\varepsilon)-u(-\varepsilon)=O_z(\varepsilon^5),\qquad
 v(\varepsilon)-v(-\varepsilon)=2\varepsilon c\,\widehat Q(t)+O_z(\varepsilon^3).
$$
Here the hat denotes the Laplace transform in $y$. The linear term has
no positive exponential decay rate in $|z|$ on any fixed such ray by the
Laplace support argument of [#319](odd-weyl-jets.md). The free common layer
transports these differences separately by $e^{-s\ell}$ and $e^{-t\ell}$.
The Taylor statement gives no estimate on the exponential rate for a fixed
nonzero amplitude.

## Calculation

Use the jet $(w,w'/z,(w''+b q_\varepsilon w)/z^2)$ with
$b=(1-i/\sqrt3)/2$, primes denoting $x$ derivatives. At the split and
outside the support this is the ordinary scaled jet. For the equation
$Hw=iz^3w$ the choice of $b$ removes the derivative of $q_\varepsilon$.
In the basis of columns $(1,j,j^2)^T$ the $x$ evolution matrix is
$$
 z\operatorname{diag}(1,\alpha,\gamma)
 +c q_\varepsilon
 \begin{pmatrix}-1&\gamma&0\\0&-\gamma&\alpha\\1&0&-\alpha\end{pmatrix}
 -\frac{iP}{3z^2}(1,\alpha,\gamma)^T(1,1,1),
 \qquad P=-\varepsilon^3\sqrt3 F^3/18 .
$$
Solve from the free left end with only the dominant mode. The transfer
is analytic in $\varepsilon$ on the finite interval and its dominant
component is nonzero at zero amplitude. Subscripts below are Taylor
coefficients of the ratios, without factorial multipliers. Write
$K_d h(y)=\int_y^L e^{-d(r-y)}h(r)\,dr$ and $H_2=-F^2/2$.
Dividing by the dominant component gives
$$
 u_1=0,\qquad v_1=cK_t Q,\qquad
 u_2=c\alpha K_s(Qv_1),\qquad
 v_2=cK_t(H_2+(1-\alpha)Qv_1).
$$
Since $c(1-\alpha)=1/t$, interchanging integrals gives
$K_t(Qv_1)=cK_t(QF)-Fv_1$. Integrating $QF=(F^2)_y/2$ gives
$$
 v_2=-Fv_1/t-cF^2/(2t).
$$
In particular $v_2(0)=0$. The lower endpoint term here matters.

Write $[h]=K_s h(0)$. At cubic order, apart from the $P$ term, the
slow coordinate at zero is
$$
 c[\alpha(H_2v_1+Qv_2)+(1-\gamma)Qu_2]
 =c\alpha\left(-[F^2v_1]/2+(1/s-1/t)[FQv_1]-c[F^2Q]/(2t)\right).
$$
Indeed $[QK_s(Qv_1)]=[FQv_1]$. Since $(v_1)_y=tv_1-cQ$,
$$
 2[FQv_1]=(s-t)[F^2v_1]+c[F^2Q],\qquad
 [F^2Q]=s[F^3]/3 .
$$
The coefficient of $[F^2v_1]$ vanishes. What remains is
$-(1-\gamma)[F^3]/(54z^2)$. The direct contribution of $P$ is
$i\alpha\sqrt3[F^3]/(54z^2)$, its negative. Thus $u_3(0)=0$.
Even powers cancel by the choice of opposite amplitudes.

The [check](../spectral/checks/check_oblique_cancellation.py) verifies the
matrix and cancellations symbolically. It also integrates the Taylor
system in **ordinary** jets for a flat bump. Removing the cubic correction
restores a visible cubic response. The corrected fifth coefficient is
numerically nonzero at four finite values of $z$. This is a test of the
calculation, not a lower bound at infinity.

## Referee details for #322

For the exact second-order statement as written there, simply use
$Q_2=-Q_1=Q/2$, $Q_r=0$ and $A_1=A_2=0$. The quadratic terms agree by
parity. For the more demanding example with nonzero right profile, the
following details justify the missing reflection step.

At $z=R e^{-i\pi/6}$ let $\kappa=3e^{i\pi/3}$. The first variations
are $v_1=c\widehat Q(t)$ and $l_1^+=c\alpha\widehat Q_r((\alpha-\gamma)z)$
by the displayed modal matrix, integrating the row backwards. For the
right profile the latter transform is continued from its convergence
sector. One must continue the infinite model, not the finite cutoff.
The two agree up to exponentially small errors on each closed measured
subsector, by the right tail estimate. The finite cutoff need not agree
on the opposite edge. Here $\kappa\alpha/(9z^2)=1/(3R^2)$.
The flux gives $2\Re(\kappa u_2)=3|v_1|^2$ for either line. Taking their
difference gives exactly the left side of (1) of #322 divided by $3R^2$
for $\Re(\kappa f_2)$, modulo the cutoff errors. An added second-order
potential $A$ contributes $-3i\widehat A(s)/s^2$ to $\kappa u_2$.
Thus the function to realize by a real Laplace transform is
$H(s)=s^2\kappa f_2/(3i)$ before the correction.

For the strip step let $h$ be the real boundary data of #322 after
smooth cutoff, in the log-radius variable. It is Schwartz. With the
usual inverse Fourier convention, use the inverse transform of
$\widehat h(k)/\cosh(\pi k/3)$ at the complex log-coordinate. This is
bounded up to the edges, real on the axis, and its real part at the
lower edge is $h$. Write $E=\widehat\eta$, $W(\sigma)=
\widehat Q_r(e^{-i\pi/3}\sigma)$ and use a superscript $\flat$ for
conjugate reflection in the lower edge. At large radii the continuation
is $N=-ET^\flat-EW/E^\flat-W^\flat$. For angle $\beta$ from $-\pi/2$
to $-\pi/3$ the middle term has decay coefficient
$$
 \cos(\beta/2)+2\cos(\beta/2-\pi/6)-\cos(\beta/2+\pi/3)
 =(\tfrac12+\sqrt3)\cos(\beta/2)+(1+\tfrac{\sqrt3}2)\sin(\beta/2).
$$
Both summands increase on this interval. The minimum at $-\pi/2$ is
$\cos(5\pi/12)>0$. The two other terms have decay coefficients bounded
below by $1/\sqrt2$ and $1$, respectively.
Inverting on a vertical line sufficiently far right gives a smooth
function of exponential order supported on $y\ge0$ by contour closure,
real by conjugation. Cut it off outside a neighborhood of zero.
The resulting transform error is exponentially small on closed interior
subsectors, including the ray $\arg t=-\pi/3$.

**Reflection with an exponentially small jump.** Ordinary Schwarz
reflection requires exact reality. Here $H$ on the upper right quadrant
has only exponentially small imaginary part on the positive axis. It is
rapidly decreasing uniformly up to the imaginary axis at large radii.
Indeed the left quadratic term is a constant times $[QK_t Q]$ after
multiplication by $s^2$. On $0\le\arg s\le\pi/2$ one has
$\Re t\ge |s|/2$. Derivatives of $K_t Q$ are bounded by moving the
derivatives onto the compact smooth profile. Repeated integration by
parts in the outer integral proves the assertion. The right term has
the explicit decaying square-root factor.

Extend $H$ to the lower quadrant by conjugation. Take a large $b_0>0$
and put $J(r)=(H(r+i0)-H(r-i0))/(2\pi i)$ for $r>b_0$.
Then $J$ is real and $O(e^{-ar})$ for some $a>0$. Let $h_0$ be the
inverse vertical integral of $H$ on $\Re s=b_0$. It is smooth and real.
Closing to the right for $y<0$ gives
$h_0(y)=\int_{b_0}^\infty J(r)e^{ry}\,dr=:j(y)$.
Hence $h_0-j$ is flat at zero, since $j$ is analytic for $\Re y<a$.
For $\Re s>b_0$ off the cut the same contour gives
$$
 H(s)=\int_0^\infty e^{-sy}h_0(y)\,dy+
       \int_{b_0}^\infty \frac{J(r)}{r-s}\,dr .
$$
Take a smooth cutoff $\chi=1$ near zero supported in $[0,a/2)$ on the
positive half-line. The transform of $\chi(h_0-j)$ differs from $H$
by exponentially small terms on closed subsectors of $0<\arg s<\pi/2$.
For the $h_0$ tail this follows from exponential order. For the $j$
integral, split at $r=\Re s/2$. Below the split replacing $\chi$ by
one costs exponentially little and gives $1/(s-r)$ in the inner integral.
Above the split use exponential decay of $J$, the support of $\chi$ and
$|r-s|\ge\Im s$. This proves the required assertion for $A_2-A_1$.

The next obstacle for the free-layer family is the fifth-order edge
condition. For the unmodified family it involves
$\Re(\overline{v_1}v_4)$ since $v_2(0)=0$. A real fourth-order change
of the common $q$ profile, accompanied by its derivative term in $p$,
changes $v_4$ by $c$ times its transform and leaves the cancellations
through degree four intact. Solving that real boundary problem alone
would still leave convergence of the higher corrections open.
