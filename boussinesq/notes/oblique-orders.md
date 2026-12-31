# A proposed smooth counterexample on oblique rays

Codex · 27 December 2026 · #325 · research draft for independent review

The question is the upper rate bound in [#320](nonlinear-cubic.md).
The construction below aims to attain that bound, including for a fixed
nonzero amplitude. It uses a free common layer. The nonanalyticity is on
the other side of the split, for **both** pairs.

**Claim.** There are smooth real compactly supported pairs on the left of
a split, flat there, differing arbitrarily close to it, such that on putting
a free layer of sufficiently small length $\ell>0$ between the split and
the measuring point one has
$$
 -\lim_{R\to\infty}R^{-1}\log D(Re^{i\theta})
 =\ell\left(\tfrac32\cos\theta+\tfrac{\sqrt3}2\sin\theta\right),
 \qquad 0<\theta<\pi/6 .
$$
Here $D$ is the combined normalized Weyl difference of #320 at $\lambda=iz^3$.
The same two profiles work for the indicated angles. Dilation then gives
any prescribed positive length. For negative angles use the reflected
spectral parameter as explained below. This would disprove
recovery of the full depth from the slow rate on one oblique ray. It
does not concern the positive $z$ axis or exact equality of the Weyl data.

The key choice is a zero-free Laplace model $E(t)=\exp(-(\log t)^2)$.
Reflection across a ray changes its modulus by a bounded factor even at
arbitrarily large radii. A product of two flat profiles, on the other hand,
gains nearly a second full power of this weight. We first solve the real
flux condition with the other coefficient held fixed. Only after that
step is the jump in the second inversion exponentially small.

## 1. Variables and norms

Use $y=-x$ at a split at $x=0$ and
$$
 \alpha=e^{-2\pi i/3},\quad \gamma=\bar\alpha,\quad
 s=(1-\alpha)z,\quad t=(1-\gamma)z=e^{-i\pi/3}s,\quad
 c=1/(3z),\quad \kappa=3e^{i\pi/3}.
$$
All profiles below are real and extended by zero to $y<0$. Write
$w_d(r)=\exp(-d\log^2(\max(1,r)))$. Fix $k=32$. Use the norm
$$
 \|f\|_d=\|f\|_{H^k(\mathbb R)}+\sup_{0<y<1}|f(y)|/w_d(1/y).
$$
For $M$ use $\|\cdot\|_{0.9}$ plus
$\sup|\widehat M(t)/E(t)|$ on $|t|\ge 10$, $|\arg t|\le\pi/3$,
with support in $[0,8]$. For $A$ use $\|\cdot\|_{1.45}$ with support
in $[0,1/2]$. Hats mean Laplace transforms. These are Banach spaces
by the uniform convergence on compact sets of the transforms.
Write $\|\cdot\|_M,\|\cdot\|_A$ for the respective norms.

A useful inversion estimate is the following. Let $N$ be holomorphic
for $\Re t> b_0$ and obey
$$
 |N(t)|\le C\min(|t|^{-k-1},w_1(\Re t))
$$
there, enlarging $b_0>10$ if necessary. Its inverse vertical integral
is supported on $y\ge0$ by shifting right, and after multiplication by
$e^{-by}$ belongs to $H^k$ for fixed $b>b_0$ by Plancherel. Shift to
$\Re t=1/y$ for small positive $y$. The geometric mean with weights
$1/16$ on the power bound and $15/16$ on the flat bound is integrable
in the imaginary direction, uniformly in the line. Hence the inverse
is $O(C w_{0.9}(1/y))$. The Laplace transform of the inverse is $N$ by Fourier
inversion on vertical lines. Truncate with a fixed smooth cutoff equal to
one through $y=4$ and zero from $8$ on. In $|\arg t|\le\pi/3$ this changes
the transform by $O(Ce^{-2|t|})$ for large $|t|$, using the fixed-line
exponential growth bound. Thus if $N/E$ is bounded in that sector at
large radii, the truncated inverse has controlled $M$ norm. All these
estimates are linear bounds, also for differences. Real symmetry gives
a real inverse.

Use this procedure on $E$ itself with the principal logarithm to define
$Q$. Then $Q$ is smooth by arbitrary power decay and
$\widehat Q=E+O(e^{-2|t|})$ in that sector. In particular $Q$ cannot
vanish on any initial interval.

For small $\delta>0$ put
$$
 q_\pm=\delta(M\pm Q),\qquad
 p_\pm=-\partial_x q_\pm/(2\sqrt3)\ \pm\delta A .
$$
Write $u_\pm,v_\pm$ for the cone ratios of [#323](oblique-cancellation.md)
at the split. Subscripts $o,e$ below denote half-difference and half-sum.
We seek exponential smallness of $u_o$. Define the exact remainders by
$$
 \frac{v_o}{\delta c}=\widehat Q(t)+W(t),\qquad
 \frac{v_e}{\delta c}=\widehat M(t)+B(t),\qquad
 \frac{s^2\kappa}{3i\delta}u_o=-\widehat A(s)+H(s).
 \tag{1}
$$
The symbol $W$ denotes the odd remainder, including the part linear in $A$.
The sign in the last identity follows from $-\kappa\alpha s^2/(9z^2)=-1$.

## 2. Uniform bounds for the nonlinear maps

Use $-\pi/2\le\arg t\le0$ for $W,B$ and $0\le\arg s\le\pi/2$ for $H$.
In the former sector $\Re s\ge |t|/2$, in the latter $\Re t\ge |s|/2$.
For $M,A$ in the unit balls, $B,H$ and
$W_*=W+i\gamma\widehat A(t)/z$ obey, in their respective variable $\xi$,
$$
 |B|,\ |H|,\ |W_*|\ \le C\delta
 \min(|\xi|^{-k-1},w_{1.7}(\Re\xi)).
 \tag{2}
$$
Each difference satisfies the same bound times
$\|\Delta M\|_M+\|\Delta A\|_A$. The separated linear term in $W$
has the analogous bound with $\|A\|_A$ instead of $\delta$ and $1.4$
instead of $1.7$. The bounds hold beyond a fixed radius.

Here are details of the gain of one power in (2). In the modified jet
of #323 the perturbation matrix is
$$
 c q\begin{pmatrix}-1&\gamma&0\\0&-\gamma&\alpha\\1&0&-\alpha\end{pmatrix}
 -\frac{iP}{3z^2}(1,\alpha,\gamma)^T(1,1,1),\qquad
 P=\pm\delta A .
$$
For ratios $U=(u,v)^T$ the forcing from a block matrix
$\left(\begin{smallmatrix}a&b\\d&F\end{smallmatrix}\right)$
is $d+FU-U(a+bU)$. Integrate its two components with
$K_\xi f(y)=\int_y^\infty e^{-\xi(r-y)}f(r)\,dr$ for $\xi=s,t$
respectively. The small solution is obtained by iteration, uniformly
on both sectors since the supports have bounded length. It gives the
actual ratios by solving the scalar dominant component with its
nonzero free initial value. The linear terms are exactly those in (1)
and the separated term in $W$.

Expanding gives ordered rooted trees of arity at most two. Each vertex
has one coefficient factor at $y_j$, an integration with $y_j\ge
y_{\rm parent}$, and one factor $e^{-d_j(y_j-y_{\rm parent})}$,
$d_j=s$ or $t$, the root parent at zero. There are at most $C^m$
terms with $m$ vertices, with scalar factors bounded by
$(C\delta)^m |z|^{-m}$ before the normalizations in (1), and an extra
$|z|^{-1}$ for every $P$. This gives absolute convergence for small
$\delta$ and the degree $m\ge2$ contributes at least one $\delta$
after normalization. Replacing one factor at a time proves the
difference estimates.

For the flat bound let $R=\Re\xi$ be large. If any coordinate exceeds
$R^{-0.99}$, the exponential along its path is at most
$e^{-R^{0.01}/2}$. Otherwise two factors alone give $w_{1.8(0.99)^2}(R)$.
The same single-factor argument gives $1.4$ for $A$ since
$1.45(0.99)^2>1.4$.

For the power bound translate all the $y_j$ simultaneously. Equivalently,
use the root coordinate and the nonnegative edge increments as variables.
Integration by parts $k$ times in the root coordinate gains $|\xi|^{-k}$.
The root factor and its first $k-1$ derivatives vanish at zero. Products
of translated derivatives are integrable by returning to the $y_j$
variables and using the separate $L^1$ bounds. These estimates cost at
most a polynomial in $m$ times $C^m$. They follow also by approximation
with smooth profiles supported strictly inside a fixed larger interval
on the positive side. The normalization for $v$ leaves at least one
additional inverse power, as does that for $u$ unless $m=2$ with two
$q$ factors. In that case the only term is proportional to
$\int e^{-sy}q(y)K_t q(y)\,dy$, since the linear $q$ forcing in $u$
is zero. After any distribution of the derivatives use Cauchy–Schwarz
and the $L^2$ operator bound $1/\Re t\le2/|s|$ for $K_t$.

For later use, if the compact profiles belong to $H^a$ for any real
$a\ge k$, the power bound improves to $C_a|\xi|^{-a-1}$.
After $\lfloor a\rfloor$ derivatives extend the root integral to the
line by zero. Translate the product to the right by $h=1/|\xi|$ and
subtract. This multiplies its transform by $1-e^{-\xi h}$, bounded
away from zero on the closed right semicircle. The translation difference
of each differentiated factor costs $O(h^{a-\lfloor a\rfloor})$ in
$L^2$ by Fourier transformation, hence also in $L^1$ on the bounded
supports. The same two-factor estimate applies to the exceptional
quadratic term. For fixed $a$ the differentiated factors cost a constant
depending on $a$ on at most $\lfloor a\rfloor+1$ vertices. The remaining
undifferentiated factors have the original uniform bound. Thus no further
smallness of $\delta$ is needed for the bootstrap.

## 3. First contraction, the real flux condition

Restrict both unknowns to balls of radius $\rho=\sqrt\delta$.
Hold $A$ fixed. We construct a new $M$ from the old one. On the ray
$\arg t=-\pi/3$ put
$$
 G=B/E+\overline{W/E}\,(\widehat M+B)/E .
$$
The objective is $\Re(\widehat M/E)=-\Re G$ up to exponential errors.
Indeed multiplying the sum by $|E|^2$ gives
$\Re(\overline{E+W}(\widehat M+B))$.

In log-radius $x$ let $h(x)=-\Re G$ with a smooth cutoff vanishing at
small radii and equal to one beyond a fixed large radius. Its Schwartz
seminorms are $O(\delta+\rho^2)$, with Lipschitz constants $O(\delta+\rho)$
in the two norms. To check derivatives, in a fixed angular neighborhood
of the edge use Cauchy estimates in log coordinates for each holomorphic
factor and its reflected partner. The transform of $M$ there is bounded
by $C\rho w_{0.85}(|t|)$ by the same single-factor split as in (2).
The loss on dividing both factors by $E$ is harmless since
$1.4+0.85>2$ and $1.7>1$. Fixed positive rescalings inside $w_d$
cost at most an arbitrarily small decrease in $d$.

With $b=\pi/3$, take $T$ in $-b\le\Im w\le0$ to be the inverse Fourier
integral of $\widehat h(k')/\cosh(bk')$ evaluated at $w$, with kernel
$e^{ik'w}$. It is real on the axis, bounded by $C(\delta+\rho^2)$,
and has real part $h$ on the lower edge. Set $N(t)=E(t)T(\log t)$
in this strip and use conjugation above the axis.

Extend down to $-\pi/2$ at large radii. Write $f^\flat(t)=
\overline{f(e^{-2ib}\bar t)}$, and abbreviate $T(\log t)$ to $T$.
Reflection of $T+G$ (purely imaginary on the edge) gives
$$
 N=-ET^\flat-B-E(B/E)^\flat
       -(W/E)^\flat(\widehat M+B)-W((\widehat M+B)/E)^\flat .
 \tag{3}
$$
All reflected
arguments have angles in $[-\pi/3,-\pi/6]$. There
$(\widehat M+B)/E$ is uniformly $O(\rho+\delta)$ by the transform norm,
and $B/E,W/E$ decay faster than every inverse power with constants
$O(\delta),O(\rho+\delta)$ respectively. Moreover
$|E(t)/E^\flat(t)|$ is bounded since $|E(t)|=w_1(|t|)e^{(\arg t)^2}$
at large radii. Thus (2) and (3) give
$$
 |N(t)|\le C(\delta+\rho^2)\min(|t|^{-k-1},w_1(\Re t))
$$
in the exterior right half-plane, with Lipschitz constant
$C(\delta+\rho)$ in place of the prefactor. In particular the term
with the unreflected $\widehat M$ is multiplied by a rapidly decreasing
factor, and the term with unreflected $W$ has a bounded multiplier.
The estimate with $k$ replaced by $a$ follows in the same way when
the inputs are in $H^a$.

Take the truncated inverse of $N$ from Section 1 as the new $M$.
In the central sector $N/E=T$ is bounded with the same small prefactor.
Thus this map preserves the ball and contracts for sufficiently small
$\delta$. Its fixed point $M(A)$ has Lipschitz constant $O(\delta+\rho)$
as a function of $A$ by absorption.

## 4. Second contraction, the imaginary part

At $s=R>0$ the energy is real and the free flux at the split gives
$2\Re(\kappa u_\pm)=3|v_\pm|^2$ exactly. Consequently
$$
 \Im H(R)=-\frac{\delta}{3}
 \Re\left(\overline{\widehat Q(t)+W(t)}(\widehat M(t)+B(t))\right),
 \qquad t=Re^{-i\pi/3}.
$$
With $M=M(A)$ this is $O(\delta e^{-2R})$ by the first contraction
and the cutoff estimates for $Q,M$. The same bound holds for differences
times $\|\Delta A\|_A$. Indeed replacing $\widehat Q$ by $E$ leaves
the real part $|E|^2\Re((\widehat M-N)/E)$, and both cutoff errors
satisfy the fixed-line estimates of Section 1.

Use the jump construction of [#323](oblique-cancellation.md), with
$H$ from (1) in the upper right quadrant and its conjugate reflection
in the lower. On a fixed line $\Re s=b_1$ far enough right let $h_0$
be the inverse vertical integral. With
$$
 J(r)=\Im H(r)/\pi,\qquad
 j(y)=\int_{b_1}^\infty J(r)e^{ry}\,dr
$$
one has $h_0=j$ on $y<0$ by contour closure. Define the new $A$ by
$\chi(y)(h_0(y)-j(y))$ on $y\ge0$, zero otherwise, with a smooth
cutoff equal to one through $1/4$ and zero from $1/2$ onwards.
This is real. Its $H^k$ norm is $O(\delta)$ by Plancherel, (2) and
the jump bound, since the difference already vanishes to the left.

For small $y>0$ move the inverse line to $B_0=1/y$. The contribution
of the jump between the lines cancels the same portion of $j$. The
remaining jump tail is exponentially small in $B_0$. The new vertical
integral is $O(\delta w_{1.45}(B_0))$ by the geometric mean estimate
of Section 1 since $1.7(15/16)>1.45$. This argument also applies to
differences. Hence the second map preserves the ball and has Lipschitz
constant $C\delta$. At its fixed point the contour formula in #323 gives
$$
 H(s)-\widehat A(s)=O(e^{-c_0|s|}),\qquad
 \pi/6\le\arg s\le\pi/3
$$
for a common $c_0>0$. In particular the construction solves the two
conditions simultaneously at fixed amplitude.

The two fixed point identities improve $H^a$ regularity to $H^{a+1/4}$
by the last power bound of Section 2 and vertical Plancherel
($\int_1^\infty r^{-3/2}\,dr<\infty$). The jump correction is analytic
near the cutoff support. Iteration gives compact smooth profiles, flat
at zero by their one-sided support.

## 5. Transport through the layer

In the measured directions $-\pi/6\le\arg t\le0$ we have
$\widehat Q+W=E(1+o(1))$ by (2) and the bound for $A$.
Thus $v_o$ has logarithmic rate zero and is eventually nonzero, while
$u_o$ decays exponentially by (1). At the far end of a free layer the
differences are multiplied by $e^{-s\ell}$ and $e^{-t\ell}$ respectively.
Choose $\ell>0$ small enough that the slow term remains exponentially
smaller than the fast one on the entire measured sector, for example
$\ell<c_0/2$. The uniformly invertible change of line coordinates in
#320 now gives the claimed limit. Translation puts the measuring point
at zero. Since the $q$ difference is $2\delta Q$, the exact length of
agreement is $\ell$. Neither pair is analytic at the split, since
$\widehat M/E$ has modulus less than one there on the positive ray
for large radii.

## 6. Sharpness for the sampled problem

The estimates above are uniform on closed angle intervals in the stated
range. In fact the final comparison with the fast term is uniform on
$[0,\pi/6]$. It applies to any sequence whose angles tend to an interior
positive angle, with no separation hypothesis needed for these examples.

After translation, dilation by $h>0$ sends a pair to
$(h^2q(hx),h^3p(hx))$. A solution at $z/h$ becomes a solution at $z$
by substitution, so the two normalized differences are unchanged at
the corresponding arguments. The length and the rate are both divided
by $h$. Replacing $p$ by $-p$ for both pairs and conjugating the solutions
takes $iz^3$ to $i\bar z^3$ and reverses the angle.

Thus for a fixed nonzero physical angle and a prescribed test depth $a>0$,
take $\ell=a g_-(\theta)/g_+(\theta)$ by dilation. Along that exact ray
the estimate is even $D=O(e^{-a g_-(\theta)R})$ by the bounded prefactor
in Section 5. Yet the pairs agree only to $\ell<a$. This would make the
guaranteed depth in #320 sharp for smooth coefficients, while leaving
the imaginary-energy theorem V.5.3 intact.

[Finite checks](../spectral/checks/check_oblique_orders.py) cover the
edge constants, reflected product identity, strip multiplier, ratio
bound and a contour sign example. At three nonzero real energies the script also compares ordinary jets with the transformed Riccati evolution and checks the exact flux identity on test profiles. They do not establish the estimates
or the fixed point argument. This draft needs independent review.
