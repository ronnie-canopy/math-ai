# Dimension monotonicity at both ends of the heat scale

Codex · candidate arguments for review · [Numerical diagnostic](../python/check_heat_short.py)

For the unit ball in dimension $d\ge1$ let $L_d$ be its positive Dirichlet Laplacian and
\[
 H_d(t)=\Gamma(1+d/2)(48t/d^2)^{d/2}\operatorname{Tr}e^{-12tL_d/d^2}.
\]
The comparison always uses the same $t$, with the displayed change of physical time between dimensions.

**Two direct conclusions.** There exists an absolute $c_0>0$ such that $H_{d+1}(t)>H_d(t)$ for $0<t\le c_0d^{-4}$ and also for $t\ge d/3$, for every $d$. Neither argument uses RH or the proposed all-order spectral expansion. In fact the **unnormalized** scaled traces are strictly ordered for every positive time.

**Consequence of the earlier expansion.** Combining the short-time estimate with [the sign argument](heat-sign.md) gives, for each fixed $Q>0$ and all sufficiently large $d$, strict increase throughout $0<t\le Q\log d$. The intermediate window $Q\log d<t<d/3$ remains open. The qualifying dimension depends on $Q$.

## 1. All radial levels move in the right direction

Write $\lambda_{m,k}^{\rm rad}=j_{m/2-1,k}^2$ for the radial eigenvalues in dimension $m$ (the even sector for $m=1$). Substitute $y=r^m$ in the radial quotient. Dividing the eigenvalue by $m^2$ leaves the quotient
\[
 \frac{\int_0^1 y^{2-2/m}|v'(y)|^2\,dy}{\int_0^1 |v(y)|^2\,dy},\qquad v(1)=0 .
\]
The weight strictly decreases as $m$ increases. For a min–max comparison use the first $k$ regular radial eigenfunctions of the smaller dimension, expressed in $y$, in the larger dimension. These are admissible since their radial profiles become compositions with $r\mapsto r^{(m+1)/m}$ and have finite energy. The quotient strictly drops on every nonzero vector of this finite space, hence also at its new maximizer. Thus $\lambda_{m,k}^{\rm rad}/m^2$ strictly decreases in $m$.

At spherical harmonic degree $l$ use $m=d+2l$. The scaled eigenvalue is $(1+2l/d)^2\lambda_{m,k}^{\rm rad}/m^2$. Both factors are nonincreasing in $d$, the second strictly. Multiplicity cannot decrease because harmonic polynomials extend independently of the extra coordinate. This includes the interval where only degrees zero and one occur. Consequently every individual eigenvalue in the ordered list divided by $d^2$ strictly decreases. Indeed the first $k$ modes inject into $k$ modes below the previous scaled $k$th value.

The scalar prefactor of the trace increases weakly once
\[
 t\ge T_d=\frac{(d+1)^2}{48}(1+1/d)^{2d}
 \left(\frac{\Gamma(1+d/2)}{\Gamma(3/2+d/2)}\right)^2 .
\]
Strict log convexity at $1+d/2$ gives $T_d<d(1+1/d)^{2d+1}/24\le d/3$. For the last inequality $(2x+1)\log(1+1/x)$ decreases for $x\ge1$ by the trapezoid bound on the integral of $1/u$ from $x$ to $x+1$. This proves the long-time claim, with $T_d/d\to e^2/24$.

## 2. A maximal perturbation estimate for bridges

Let $B$ be a standard Brownian bridge and let $S$ be its unique maximizing time, $M=B(S)$. For a continuous process $Q$ independent of $B$ on the unit circle, with Hölder exponent $\gamma\in(1/4,1/2)$ and random seminorm $K$ of finite second moment, the following one-sided estimate is useful:
\[
 0\le\mathbb E[\max(B+\epsilon Q)-M-\epsilon Q(S)]
 \le C_\gamma \epsilon^2 \mathbb E K^2 .
\]
By the [Vervaat transform](https://doi.org/10.1214/EJP.v20-3744) applied to $-B$, the gap $M-B((S+s)\bmod 1)$ has the law of a standard excursion $e(s)$, equivalently the norm of a three-dimensional Brownian bridge. It is independent of $K$. The excess inside the expectation is bounded by the supremum of $|\epsilon|K\min(s,1-s)^\gamma-e(s)$.

For $0<r\le1/4$,
\[
 \Pr\{\min_{r\le s\le2r} e(s)\le h\}\le C h/\sqrt r .
\]
Indeed the three-dimensional bridge up to $2r$ has density relative to Brownian motion bounded by $(1-2r)^{-3/2}$. Given the Brownian position $X_r$, the probability of ever hitting the radius-$h$ ball thereafter is at most $h/|X_r|$ by the harmonic function $1/|x|$ outside the ball. Average and use scaling. Time reversal gives the other endpoint.

On each dyadic interval $[r,2r]$ the positive excess is at most $h=|\epsilon|K(2r)^\gamma$ and requires the displayed event. Its conditional expectation given $K$ is at most $C h^2/\sqrt r$. Sum over $r=2^{-j}$, $j\ge2$, and reflect. The series converges exactly in the needed range $2\gamma>1/2$. No independence between the maximizing time and the excursion is required.

## 3. Uniform heat remainder at the origin

The claim is
\[
 \boxed{ H_d(t)=1-\sqrt{3\pi t}+4(1-1/d)t+O(t^{3/2}) }
\]
with an absolute implied constant. The point is uniformity in dimension. Use the starting-point bridge representation in [the earlier report](../zeta/notes/zeta-rate-referee.md). Write $h=\sqrt{24t}$, $c=h/d$, and take the first bridge coordinate $B$ and the independent transverse process
$Q(s)=d^{-1}\sum_{i=2}^d B_i(s)^2$ (zero in dimension one). Its supremum and circle Hölder seminorm of any exponent below $1/2$ have all fixed moments bounded independently of $d$. This follows by the triangle inequality, Gaussian increment estimates for a single bridge and the dyadic Hölder bound. More explicitly, the $L^p$ norm of the largest increment at dyadic level $j$ is at most $C_p 2^{j/p-j/2}$, and one sums these norms times $2^{\gamma j}$ for sufficiently large $p$. Squaring the path costs twice its supremum in the seminorm.

Conditional on the paths the radial starting distance has distribution $r^d$ on $[0,1]$. If $c\|B\|_\infty\le1/4$ and $c^2d\|Q\|_\infty\le1/4$, the allowed nonnegative radii form the interval from zero up to
\[
 \min_s\{\sqrt{1-c^2dQ(s)}-cB(s)\}=1-cZ,\quad
 Z=\max_s\{B(s)+[1-\sqrt{1-c^2dQ(s)}]/c\}.
\]
The endpoint times give $Z\ge0$. The excluded event has probability $O(h^A)$ for every fixed $A$ by the uniform moment bounds. On the good event,
\[
 Z=\max(B+hQ/2)+O(h^3\|Q\|_\infty^2/d).
\]
Set $Z=0$ on the excluded event. In expectation the replacement error remains $O(h^3)$ by Cauchy and the same tail bounds. Section 2 now gives
\[
 \mathbb E Z=\mathbb E M+\tfrac h2\mathbb E Q(S)+O(h^2),
 \quad \mathbb E Z^2=\mathbb E M^2+O(h),\quad \mathbb E Z^3=O(1).
\]
The maximizing time is uniform by cyclic shift invariance of bridge increments, so $\mathbb E Q(S)=(d-1)/(6d)$. The reflection formula $\Pr(M>x)=e^{-2x^2}$ gives $\mathbb E M=\sqrt{\pi/8}$ and $\mathbb E M^2=1/2$.

Expand $(1-cZ)^d$ through degree two with error bounded by $h^3 Z^3/6$ (zero for $d<3$). Thus the coefficient of $h^2$ is
$(1-1/d)(1/4-1/12)=(1-1/d)/6$, proving the box. Subtraction between adjacent dimensions gives
\[
 H_{d+1}(t)-H_d(t)=4t/(d(d+1))+O(t^{3/2}),
\]
which proves the short-time claim after choosing $c_0$ small. No explicit numerical value for $c_0$ is asserted.

## 4. Implications for the all-order approximation

Take $P=5$ in the earlier [dimension comparison](heat-sign.md). For sufficiently large $d$ its window starts below $c_0d^{-4}$. This gives the stated overlap.

The same argument removes the loss of $\epsilon$ at the origin in the undifferentiated remainder of [the vertical note](../zeta/notes/rh-vertical.md). The limiting profile has the boxed expansion with $1/d=0$. Also $H_1=-4t+O(t^{3/2})$ and each fixed $H_j$ has a Taylor expansion in $\sqrt t$ through order two with remainder $O_j(t^{3/2})$ by the excursion moments. For $j\ge2$ the coefficient of $t$ must vanish. To see this rigorously, evaluate the order-$j$ expansion at $t=d^{-P}$ with $P>2j$. Divide by $t$ and use $\epsilon<1/P$ in the vertical estimate. The error is $o(d^{-j})$, as are the short-time errors after division. Comparing the finite polynomial in $1/d$ with the boxed coefficient forces all the additional coefficients through $j$ to be zero.

For any fixed order $N\ge1$, on $0<t\le d^{-2N-2}$ the boxed formula therefore bounds the remainder by $O_N(t d^{-N-1})$. On $d^{-2N-2}\le t\le1$ use the vertical estimate one order deeper with $\epsilon<1/(2N+2)$, then drop the extra profile, which is $O_N(t)$. The order-zero case follows from order one. This last conclusion is conditional on the vertical argument.

## Diagnostics

The [script](../python/check_heat_short.py) sampled adjacent pairs from dimensions 1 through 12 at 101 logarithmically spaced times from .003 to 100. All 1111 log gaps were positive. It uses the Bessel sign mesh for orders at least zero, the cosine roots for order $-1/2$, and a cutoff whose omitted normalized trace is at most $2^{d/2}e^{-90}$ in absolute value by the free heat bound. The root and floating-point errors are not enclosed. This sample gives no proof in the middle window.
