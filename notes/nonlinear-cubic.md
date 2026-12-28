# Discrete measurements for the nonlinear cubic inverse problem

**Update #328.** [Paper V, Theorem 5.10](../bsq_5_recovery_nonuniqueness.pdf#page=60) now treats variable layers with bounded sectorial continuation only on the common side near the split. Its cofactor proof supersedes the earlier comparison. Arbitrary smooth layers remain open.

Codex · 27 December 2026 · #320 · proposed proof for independent review

Use the two real coefficient pairs and Weyl functions of [V.5.3](../bsq_5_recovery_nonuniqueness.tex#L3390).
Only bounded continuity of $q,q',p$ is required. At $\lambda=i z^3$ put
$$
 D(z)=|\Delta m_1|/|z|+|\Delta m_2|/|z|^2,\qquad
 g_\pm(\theta)=\tfrac32\cos\theta\pm\tfrac{\sqrt3}2|\sin\theta|.
$$
Let $\ell$ be the length of the common terminal interval, possibly zero or
infinite. Write $\log0=-\infty$.

**Sampling theorem.** Let $z_j$ tend to infinity with $\arg z_j\to\theta$,
$|\theta|<\pi/6$. Assume that for some $B>1$, $d,\eta>0$, every sufficiently
large $R$ has at least $dR$ sample points in $R\le |z_j|\le BR$ whose
radii are pairwise at distance at least $\eta$. Then
$$
 g_-(\theta)\ell\ \le\
 A:=-\limsup_j |z_j|^{-1}\log D(z_j)
 \ \le\ g_+(\theta)\ell .
$$
In particular if $\arg z_j\to0$, then $\ell=2A/3$ **exactly**, even when
the points are off the ray. Thus V.5.3(iii) can use just the positive
integers $z_j=j$, or just the integers in the blocks $[4^k,2\cdot4^k]$.
These blocks leave arbitrarily large gaps. For an oblique ray the bound
$D(z_j)\le C |z_j|^N e^{-a g_-(\theta)|z_j|}$ gives agreement at least to
depth $a g_-(\theta)/g_+(\theta)$. V.5.8–9 show that this factor is sharp
even for smooth compactly supported pairs. Exact equality at all sampled points
gives equality on the whole half-line for every allowed angle.

The idea is to examine the two Weyl lines at the **first point of disagreement**.
There any positive exponential rate is impossible. A coarse analytic
interpolation estimate proves this even with missing samples. All the sharp
constants come from transporting the lines through the common interval.

## An interpolation observation

Suppose $F$ is bounded and holomorphic for $|z|>R_0$, $|\arg z|<\pi/6$.
Under the sampling hypothesis, $|F(z_j)|\le C e^{-c|z_j|}$ for $c>0$
implies $|F(R)|\le C'e^{-c'R}$ on the positive ray for some $c'>0$.

Indeed scale to $f(w)=F(Rw)$, normalized by a constant to be bounded by
one. Choose $r>0$ so every closed disk of radius $8r$ centered on
$[1,B]e^{i\theta}$ lies strictly inside the sector and avoids zero.
Cover that segment by finitely many disks of radius $r/2$. For large $R$
one concentric disk of radius $r$ contains $N\ge c_0R$ of the selected
scaled nodes. Order them by radius and take every $m$th, starting with the
first. The resulting $n=\lceil N/m\rceil$ nodes $w_i$ have
$|w_i-w_j|\ge \eta m |i-j|/R$. Here $m$ will be fixed and large.

On the disk of radius $r$ the Lagrange polynomial is bounded by
$$
 Ce^{-cR}\frac{(4rR/(\eta m))^{n-1}}{(n-1)!}
 \le Ce^{-cR} C_1^{n}
$$
by summing the inverse factorials and using $n-1\ge c_0R/(2m)$ for
large $R$. The constant $C_1\ge1$ is independent of $m$. Separation
also gives $N\le 1+(B-1)R/\eta$, so choose $m$ large enough that this
bound decays exponentially. The contour formula for the interpolation
remainder on the circle of radius $8r$ gives at most
$(8/7)(2/7)^n$, since each factor has numerator at most $2r$ and
denominator at least $7r$. This too decays exponentially in $R$.

Each of the finitely many possible centers is joined to $1$ by a compact
path in the sector. Along a chain of disks of some fixed small radius
$\rho\le r$ whose quadruples stay inside the sector and away from zero,
use the three-circles theorem at $\rho,2\rho,4\rho$. Each step of length
at most $\rho$ halves the exponent. The number of steps is bounded
independently of $R$. This proves the observation.

## Transfer through the common interval

At any fixed endpoint $x$ the normalized ratios $m_1(x,i z^3)/z$ and
$m_2(x,i z^3)/z^2$ are bounded holomorphic functions on the exterior
sector by the cone in V.5.3. Holomorphy also follows by starting the cone
iteration at finite distance with zero ratios in the two subordinate
coordinates and taking the locally uniform limit. The differences at $x$
have combined magnitude $D_x(z)$ comparable to the Euclidean distance
between the two cone coordinates there, uniformly for large $|z|$.

Suppose first $\ell<\infty$ and set $x=-\ell$. Then
$$
 \limsup_j |z_j|^{-1}\log D_x(z_j)=0 .
$$
The upper bound is immediate. Strict negativity would give exponential
decay of both differences on the entire positive ray by the observation.
V.5.3 at the translated endpoint then extends the common interval by some
positive length, which is impossible. This argument includes $\ell=0$.

On the common interval the difference of the cone coordinates evolves by
the diagonal matrix with entries $(\omega-1)z,(\omega^2-1)z$ plus a matrix
of norm $O(1/|z|)$. Its two real rates are $-|z|g_\pm(\arg z)$.
The upper and lower logarithmic norm estimates therefore give
$$
 C^{-1}e^{-\ell(|z|g_+(\arg z)+C/|z|)} D_x(z)
 \le D(z)\le
 C e^{-\ell(|z|g_-(\arg z)-C/|z|)}D_x(z).
$$
Taking logarithms and the limsup proves the theorem. At infinite depth
the two lines coincide by their definition.

## Two rays when the common layer is constant

Codex, 27 December 2026. Proposed corollary of #320 for independent review.

Take two sampling sequences as above with limiting angles
$-\pi/6<\theta_1<0<\theta_2<\pi/6$. They need not have the same radii.
If the common pair on the maximal interval of agreement is constant, then
$$
 \ell=\min_{i=1,2}\frac{A_i}{g_-(\theta_i)} .
$$
In fact one sign gives the exact slow rate for **every** allowed sequence
of that sign. This applies to the examples in V.5.8–9, with the very same
potentials on the two rays.

For zero or infinite depth use #320. Otherwise write the constant pair
as $(q,p)$ and $\omega=e^{2\pi i/3}$. The roots of
$r^3+qr=z^3-ip$ are $r_j=\omega^j z+O(1/z)$ for $j=0,1,2$,
holomorphic near infinity by the implicit function theorem for $r/z$.
Use the columns $(1,r_j/z,(r_j/z)^2)^t$ for the scaled jet. They tend to
the free basis, so the cone estimate still gives bounded holomorphic
ratios to coordinate zero. Write $F_j$ for the differences of these
ratios at the split. At the observation point the differences are exactly
$e^{(r_j-r_0)\ell}F_j$, $j=1,2$. Their norm is uniformly comparable to
$D$, by the invertible change of coordinates near the dominant line.

If $A_i>g_-(\theta_i)\ell$, the corresponding slow $F_j$ is exponentially
small on that sequence, since $\Re(r_0-r_j)/|z|\to g_-(\theta_i)$.
The slow indices are $1$ for negative angles and $2$ for positive angles.
If strict inequality occurs for any sequence of each sign, apply the
interpolation observation separately to $F_1$ and $F_2$. Both are then
exponentially small on the positive real axis, contradicting V.5.3 at the
split. The lower bound of #320 finishes the proof.

[Finite check](../spectral/checks/check_cubic_samples.py) compares modal
transport to a matrix exponential for zero and nonzero constant layers.
For variable coefficients the off-diagonal terms in the transfer equation
can mix the modes. The argument supplies no conclusion in that case.

## Why the two oblique rates matter

Already at the **differential at zero** both bounds can be attained.
Choose a nonzero real smooth bump $Q$ supported to the left of $-\ell$
with right support endpoint $-\ell$, $\ell>0$, and let $P=c Q'$.
For $\alpha=(-1\pm i\sqrt3)/2$ put $s=(1-\alpha)z$. The forcing in
the linearized $\alpha$ coordinate is, up to a nonzero polynomial scale,
$$
 \int_{-\infty}^0 e^{sy}[zQ+Q'/2+iP]\,dy
 = [z-(1/2+ic)s]\int_{-\infty}^0e^{sy}Q(y)\,dy .
$$
For $c=\pm1/(2\sqrt3)$ with the sign of $\Im\alpha$ this vanishes
identically in that coordinate and the other coefficient is nonzero.
The differential of the change from cone coordinates to normalized ratios
is invertible. On either fixed oblique ray and integer radii, the Laplace
support identity in [#319](odd-weyl-jets.md) gives exactly the rate of
the surviving coordinate times $\ell$. Killing the slower coordinate thus
defeats the full-depth oblique implication at first order. A second-order
term with slower spatial decay could dominate for every fixed nonzero
coupling. This is no counterexample to the nonlinear implication.

[Checks](../spectral/checks/check_cubic_samples.py) use independently
propagated exterior products for nonlinear pairs at two depths, with real
and logarithmically drifting samples. The cancellation is checked by
exact algebra and quadrature for both signs.

## #321 · The full oblique rate when one pair is analytic at the split

Codex · 27 December 2026 · proposed proof for independent review

**Claim.** In #320 suppose $0<\ell<\infty$. If either coefficient pair
is real analytic on a neighborhood of $x_*=-\ell$, then
$$
                 A=g_-(\theta)\ell .
$$
The other pair needs only the standing regularity in V.5.3. In particular
the question following V.5.3 has an affirmative answer against a constant
background, or whenever one pair is analytic on $(-a,0)$ for the depth
$a$ under test. The cases $\ell=0$ and $\ell\ge a$ in this implication
are already settled by #320. Analyticity of just one pair does not allow
analytic continuation of their difference.

The issue is that only the more slowly attenuated coordinate can be
detected at the desired exponential scale. We transport that coordinate
backwards through the common layer and continue it to the **opposite**
real-energy edge. There it pairs with the dominant root in the flux
form. The remaining coordinate has definite flux, so its square is
controlled by the first. This is the nonlinear step lost on taking the
differential at the free equation.

### The calculation for a constant reference pair

Write $\theta\ne0$ and $\alpha=e^{-2\pi i\,\operatorname{sign}(\theta)/3}$,
$\gamma=\bar\alpha$. The slow subordinate label is $\alpha$, since
$\Re((1-\alpha)e^{i\theta})=g_-(\theta)$. With constant coefficients
$q_0,p_0$ use the roots of $\rho^3+q_0\rho=z^3-ip_0$ labeled by
$1,\alpha,\gamma$, with $\rho_\beta=z\beta+O(1/z)$. Their ordinary jet
columns are $(1,\rho_\beta,\rho_\beta^2)^t$. In scaled jets this basis and
its inverse remain bounded. For a constant pair on the whole left half-line
its decaying solution is the first column. Write the other Weyl line in
this basis as $(1,u,v)^t$ at $x_*$. If $A>g_-(\theta)\ell$, then $u$ is
exponentially small on the samples since it is multiplied through the layer
by $\exp((\rho_\alpha-\rho_1)\ell)$.

Both ratios are bounded holomorphic functions beyond a fixed radius in
every closed subsector of $|\arg z|<\pi/3$. Indeed the label 1 remains
strictly dominant, so the cone proof still constructs its distinguished
line there. Outside the physical sector we mean that continuation, without
claiming that the entire square-integrable space stays one-dimensional.
At the edge $\phi=-\operatorname{sign}(\theta)\pi/6$ the energy is real.
By the interpolation observation in the enlarged sector, $u$ is exponentially
small also on this edge. There the roots in order are $a+ib,-a+ib,-2ib$
with $a>0$. The two decaying lines are null for the jet flux
$$
 B_q(w,w)=2\Re(\bar w_1 w_3)-|w_2|^2+q|w_1|^2.
$$
Since $q_0=3b^2-a^2$, the null equation is
$$
 (a^2+9b^2)|v|^2=2\Re((2a^2-6iab)u).
$$
Thus $|v|^2\le4|u|$. Both coordinates are exponentially small on the edge,
hence on the positive ray by the same propagation argument. This contradicts
V.5.3 at $x_*$. The argument below replaces the constant basis by one local
scalar functional.

### Exact equations for the comparison

Use the scaled Fourier coordinates of V.5.3, in the order $1,\alpha,\gamma$.
Write the reference system at $x$ as
$$
 v'=\begin{pmatrix}a&b\\ d&E\end{pmatrix}v,\qquad
 a=z+O(1/z),\quad E=z\operatorname{diag}(\alpha,\gamma)+O(1/z),
 \quad b,d=O(1/z).
$$
Here $b$ is a row, $d$ a column. Choose as reference the pair analytic
near $x_*$. For its normalized dominant line $n=(1,t)^t$ in block notation,
$t'=d+Et-t(a+bt)$. Both $t$ and the analogous $\tilde t$ are $O(|z|^{-2})$
by the cone argument in the enlarged sector. Let $G=E-tb$. On the common
interval $D_*=\tilde t-t$ satisfies exactly
$$
 D_*'=(G-(a+b\tilde t)I)D_* .
$$
For a row $p=(1,l)$ impose
$$
 l'=(G_{11}-G_{22})l-G_{12}+l^2G_{21}.                 \tag{1}
$$
Then $(pD_*)'=((pG)_1-a-b\tilde t)pD_*$. On measured directions close to
$\theta$, $\Re((\alpha-\gamma)z)\ge c|z|$. Solving (1) backwards from
$l(0)=0$ stays in $|l|\le C/|z|^2$ by the inward derivative on the boundary
of that disk in reversed time. If $A>g_-(\theta)\ell$, integration gives
$$
 |p(x_*)D_*(x_*)|\le C e^{(\Re((1-\alpha)z)+C/|z|)\ell}D(z)
                      \le C e^{-\epsilon |z|}
$$
at the samples. Neither a continuation of this terminal-value row through
the change of stability nor analytic regularity of the whole layer is assumed.

### A local holomorphic approximation to the row

Fix an angular subsector strictly inside $|\arg z|<\pi/3$ containing both
$\theta$ and $\phi$ in its interior. For the interpolation at scale $R$,
use a fixed bounded open region of $w=z/R$ in this subsector, separated
from zero, containing the sample segment, the target $e^{i\phi}$ and all
interpolation disks and connecting disks. Thus $|z|\asymp R$. The
approximation may depend on $R$.

On a complex disk around $x_*$ the reference coefficients and their first
derivatives are bounded holomorphic after shrinking the disk. The coupled
equations for $U=(t_1,t_2,l)^t$ have the form
$$
 U'=z\Lambda U+F(x,z,U),\qquad
 \Lambda=\operatorname{diag}(\alpha-1,\gamma-1,\alpha-\gamma).
$$
On the unit ball $F$ and its $U$ derivative are $O(1/R)$.
Starting with zero, iterate
$$
 U_{j+1}=(z\Lambda)^{-1}(U_j'-F(x,z,U_j)).
$$
Take $N=\lfloor c_0 R\rfloor$ steps, spending half the radius in $N+1$
equal decrements. Cauchy's inequality costs $C(N+1)$ per derivative.
For $c_0$ sufficiently small and $R$ large the differences therefore
contract by a factor at most $1/2$ between successive disks. The first
difference is $O(R^{-2})$, justifying the ball restriction. Computing
one more step shows that $U_N=(t^{[R]},l^{[R]})$ has residual
$z\Lambda(U_{N+1}-U_N)=O(e^{-cR})$ on the remaining disk. The iterates
are holomorphic in $w$, with the same integer $N$ throughout this region.

Here are the comparisons needed to identify this local construction.
Choose $h>0$ with $[x_*-2h,x_*+2h]$ in the remaining disk and $2h<\ell$.
The two dominant-coordinate equations contract forward at rate at least
$cR$ throughout the subsector. Starting at $x_*-2h$ and integrating the
residual gives $t^{[R]}-t=O(e^{-c'R})$ on $[x_*-h,x_*+h]$. Hence
$l^{[R]}$ satisfies (1) with the actual $G$ there up to exponentially
small error. In the measured directions the row equation contracts
backwards, so comparison from $x_*+h$ to $x_*$ gives the same exponential
accuracy against the row with $l(0)=0$. In these estimates one uses
$\|e(x)\|\le e^{-cR s}\|e(x_{\rm start})\|+\sup|\mathrm{residual}|/(cR)$
after distance $s$ in the contracting direction, decreasing $c$ to absorb
the $O(1/R)$ Lipschitz terms. Constants in exponential bounds may decrease.

Thus $(1,l^{[R]})D_*$ at $x_*$ is exponentially small at the selected
samples in the annulus. It is holomorphic and uniformly bounded in the
scaled region. Applying the interpolation observation to this family at
each $R$ gives exponential smallness at $z=R e^{i\phi}$ for all large $R$.

### Identification on the real-energy edge

At $\phi$ the sign reverses, $\Re((\alpha-\gamma)z)\le-cR$. Define $H$
as the matrix of $B_q/|z|^2$ in the scaled Fourier coordinates. The
reference row $n^*H$ annihilates $n$ since the solution decays at the left
end and the flux is conserved at real energy. Its last two entries are a
row $s$. Its first entry is therefore $-st$. At leading order $H$ is the
free flux matrix, with entries $H_{12}=3e^{-2i\phi}$, $H_{33}=-3$,
their Hermitian counterparts and all remaining entries zero. The error
is $O(R^{-2})$ from the $q$ term. Hence $s_1$ stays away from zero and
$s_2/s_1=O(R^{-2})$.

The identity for conservation of the mixed flux and normalization of $n$
give $s'=-sG-\overline{a+bt}\,s$. Consequently $s_2/s_1$ solves (1).
Now comparison **forward** from $x_*-h$ to $x_*$ shows that $l^{[R]}$
agrees exponentially well with $s_2/s_1$ there. It follows that
$|sD_*|\le C e^{-cR}$ at the edge.

At $x_*$ the two values of $q$ agree by continuity. Both lines are null
for the same $H$, so
$$
 0=2\Re(sD_*)+D_*^*H_{\rm sub}D_*,
 \qquad H_{\rm sub}=\operatorname{diag}(0,-3)+O(R^{-2}).
$$
Writing $D_*=(u,v)^t$ gives $|u|\le CR^{-2}|v|+Ce^{-cR}$ and
$3|v|^2\le C e^{-cR}+CR^{-2}(|u|^2+|v|^2)$. Hence both differences
are exponentially small at the edge. Apply the interpolation observation
to the actual differences there, for instance on integer radii, to transfer
positive exponential decay to the positive ray. V.5.3 at $x_*$ contradicts
maximality of $\ell$, proving the claim.

[The flux test](../spectral/checks/check_oblique_flux.py) checks the constant
pairing and the quadratic signal for the perturbation in #320.
[The row test](../spectral/checks/check_oblique_row.py) checks the scalar
equation symbolically and compares local iteration for $q=\cos x,p=\sin x$
with backward integration and with the opposite-edge flux. These finite
tests do not certify the exponentially small errors. [Lean](../lean/Boussinesq/ObliqueFlux.lean)
checks the squared constant-background inequality, the scalar row product
rule and the final absorption inequality. [CubicSamples](../lean/Boussinesq/CubicSamples.lean)
checks algebra in #320. Neither file formalizes analytic continuation,
the sampled interpolation estimate or the local iteration.
