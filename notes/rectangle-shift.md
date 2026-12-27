# Sharp shifts on rectangles and a dimension-free method for boxes

Prepared for Lotfi Hermi · 25 December 2026 · Candidate results for review

Write $P_k=4\pi\Gamma(1+d/2)^{2/d}(k/V)^{2/d}$ and let $\lambda_k$ be Dirichlet eigenvalues with multiplicity. The [proposed shift](shifted-polya.md) fails on a planar annulus. For rectangles one can optimize the coefficient exactly, at every index.

## Results

**1. Exact coefficient at index $k$.** Every rectangle satisfies
$$
\lambda_k\ge 4\pi k/V+c_k\lambda_1,\qquad
c_k=\frac{k^2+1-\sqrt{(k^2-1)^2+16k^2/\pi^2}}2.
$$
Equality holds precisely at aspect ratio $2k/[\pi(1-c_k)]$ up to scaling and interchange of sides. The coefficients increase strictly from $1-2/\pi$ to $c_\infty=1-4/\pi^2$. At index three this gives $0.5674428\ldots$.

**2. Sharp diameter remainder.** With $D$ the diagonal length, every rectangle satisfies
$$
V\lambda_k-4\pi k\ge b D\sqrt{\lambda_k}.
$$
The best universal $b$ is $\pi-2$, attained only by the square at $k=1$. Restricting to $k\ge2$, the best $b$ is $(5\pi-12)/\sqrt{10}$, attained only by the square at $k=3$.

**3. All boxes.** Every rectangular box in dimension $d\ge2$ satisfies
$$
\lambda_k\ge P_k+C_d\lambda_1,\qquad
C_d=\frac{2c_1+(d-2)c_\infty}{d}>1-\frac1{W_d},
\qquad W_d=\frac{j_{d/2-1,1}^2}{4\Gamma(1+d/2)^{4/d}} .
$$
The same bound holds for countable disjoint unions of boxes of finite total volume. For planar unions $C_2$ is sharp at every index by taking $k$ equal squares. No optimality in higher dimensions is claimed.

## The transverse sum

Scale the rectangle to sides $1,1/t$ with $t\ge1$. Write $\lambda_k=\pi^2 r^2$, so $r^2$ is the $k$th value of $i^2+t^2j^2$ with $i,j\ge1$. Put $y=r/t$. Counting every point in a tie and dropping the floors gives
$$
k\le r\sum_{1\le j\le y}\sqrt{1-j^2/y^2},\qquad
d(y)=\frac{\pi y}4-\sum_{1\le j\le y}\sqrt{1-j^2/y^2}.
$$
We use the following bounds:
$$
d(y)>.38\quad(1\le y<2),\qquad
d(y)>.41\quad(2\le y<3),\qquad
d(y)\ge5/12\quad(y\ge3).
\tag{1}
$$
For $y\ge8$ let $m=\lfloor y\rfloor$, $h=y-m$, $f(s)=\sqrt{1-s^2/y^2}$. On $[0,m]$ the integral dominates the trapezoidal sum by concavity. On $[m,y]$ we have $f(s)\ge f(m)\sqrt{(y-s)/h}$ when $h>0$. Thus
$$d(y)\ge\tfrac12-(\tfrac12-2h/3)f(m)\ge\tfrac12-\frac1{3\sqrt{2y}}.$$
For the last step use $f(m)\le\sqrt{2h/y}$ when the factor is positive and maximize at $h=1/4$. This also covers $h=0$ by continuity.

On each $[m,m+1]$ the function $d$ is convex since every summand subtracted is concave. One tangent suffices. The following strict lower bounds hold at both ends of each tangent line, using the formula with $m$ summands.

| $m$ | Point of tangency | Minimum exceeds |
|---|---|---|
| 1 | 1.273 | .38 |
| 2 | 2.286 | .41 |
| 3 through 7 | $m+.29$ | .42 |

The [rational checker](../python/check_rectangle_shift.py) verifies the fourteen substitutions by integer square roots with outward rounding and Machin's formula for $\pi$. No spectral approximation is needed.

## Proof of the sharp shift

In a single occupied row $r^2=k^2+t^2$. The optimal lower bound on
$$\frac{k^2+t^2-4kt/\pi}{1+t^2}$$
is the smaller eigenvalue of the matrix with diagonal $k^2,1$ and off-diagonal $-2k/\pi$. Equivalently the remainder after subtracting $c_k(1+t^2)$ is $(1-c_k)(t-2k/[\pi(1-c_k)])^2$. The equation $(1-c_k)(1-c_k/k^2)=4/\pi^2$ shows strict increase and the stated limit. The minimizing $t$ is at least $k$, so $k^2+t^2<1+4t^2$ there. This proves attainability.

We exclude a better competitor with more rows. For $y\ge3$ the counting inequality and (1) give
$$
\frac{r^2-4kt/\pi}{1+t^2}\ge\frac{4t^2 y d(y)}{\pi(1+t^2)}
\ge\frac{2y d(y)}{\pi}>c_\infty.
$$

For $2\le y<3$ write $m,n$ for the two row counts. We have $m+n\ge k$ and
$$r^2\ge\tfrac12(m^2+n^2+5t^2)\ge k^2/4+5t^2/2.$$
For $k\ge4$ completing the square gives a strict bound above $c_\infty$ because
$$
\frac14-\frac{c_\infty}{k^2}-\frac4{\pi^2(5/2-c_\infty)}>0.
$$
It suffices to check $k=4$, where the left side exceeds $0.00011$. For $k=3$ an occupied second row forces $r^2\ge1+4t^2$, and
$$
\frac{1+4t^2-12t/\pi}{1+t^2}\ge(5-12/\pi)/2>.57>c_3
$$
by monotonicity for $t\ge1$. For $k=2$ one always has $r^2=4+t^2$ and the single-row algebra applies even at a tie. The first eigenvalue always comes from $(1,1)$.

## Proof of the diameter constants

The dimensionless remainder equals
$$B_k=\frac{\pi r^2-4kt}{r\sqrt{1+t^2}}\ge\frac{4d(y)}{\sqrt{1+t^{-2}}}.$$
For $k=1$ this is exactly $\pi-4t/(1+t^2)$ before applying the inequality. For $k\ge2$, (1) gives a strict bound above $(5\pi-12)/\sqrt{10}$ in each of the following ranges:
- $y\ge3$ for every $t$,
- $2\le y<3$ and $t\ge21/20$,
- $1\le y<2$ and $t\ge5/4$.

If $y<2$ and $t<5/4$ then $i\le t\sqrt3<3$ in the only row. If $2\le y<3$ and $t<21/20$ then $i\le t\sqrt8<3$ in both rows. Hence only $k=2,3,4$ remain. For $k=2$, $r^2=4+t^2$ gives $B_2\ge\pi\sqrt{89/41}-8/3$ using $t\le5/4$ and $(4+t^2)(1+t^2)\ge9t^2$. For $k=3,4$ the remaining range has $t<21/20$, and the only possible points lie in the two-by-two square of indices. At $k=3$, $r^2=1+4t^2$, giving
$$B_3=\pi\sqrt{\frac{1+4t^2}{1+t^2}}-\frac{12}{\sqrt{4t^2+5+t^{-2}}}.$$
Both terms increase strictly for $t\ge1$. At $k=4$ we have $r^2=4+4t^2$ and $B_4\ge2\pi-4$. This proves both assertions.

## Adding perpendicular sides

For $u\ge0$,
$$
\sum_{j\ge1}(u-j^2)_+^{1/2}\le\frac\pi4(u-c_\infty)_+ .
\tag{2}
$$
Below one this is immediate. From one to four it is the tangent bound on $\sqrt{u-1}$ at $u=1+4/\pi^2$. Above four the integral deficit $\sqrt u\,d(\sqrt u)$ is at least $2(.41)>\pi c_\infty/4$ by (1). Integrating (2) against the positive beta kernel gives for $p>1/2$
$$
\sum_{j\ge1}(u-j^2)_+^p\le\frac12\mathrm B(1/2,p+1)(u-c_\infty)_+^{p+1/2}.
$$

Let $e_i=\pi^2/L_i^2$ for side lengths $L_i$, ordered increasingly. In dimension two the counting bound is $N(z)\le V(z-c_1(e_1+e_2))_+/(4\pi)$. Add one side at a time by summing the old count at $z-e_j l^2$ for $l\ge1$. The last display gives the next Weyl coefficient and adds $c_\infty e_j$ to the shift. Thus the final shift is at least
$$c_1(e_1+e_2)+c_\infty\sum_{i=3}^d e_i\ge C_d\sum_i e_i.$$
Since $\sum e_i=\lambda_1$, this proves the claimed bound. For disjoint unions decrease every component's shift to $C_d$ times the common infimum of its ground energies and add the counts.

## Comparison with the ball coefficient

Write $p=d/2$. The radial trial $(1-r^2)^s$ in the unit ball gives
$$j_{p-1,1}^2\le\frac{2sp(p+2s)}{2s-1},\qquad s>1/2.$$
Taking $s=(1+\sqrt{1+p})/2$ gives $p(1+\sqrt{1+p})^2$. For integers $2\le d<128$ the checker verifies
$$[(1-C_d)p(1+\sqrt{1+p})^2/4]^d<\Gamma(1+p)^4$$
using the integer and half-integer gamma formulas. For $p\ge64$ use $s=4$ and $\Gamma(1+p)>(p/e)^p$. Since $1-C_d$ decreases,
$$(1-C_d)j_{p-1,1}^2/p^2\le(1-C_{128})(8/7)(9/8)<4/e^2.$$
This proves strict comparison in every dimension.

## Literature boundary

The transverse sum above appears in [Blanchi, Section 2, equation (6)](https://lucablanchi.it/ai-math/narrow-passages), which studies a sharp stretched-domain asymptotic. [Liu's preprint](https://hexagonmath.org/pdf/2612.06638v1#page=1) states a positive diameter remainder for convex planar domains. [Gittins and Larson](https://arxiv.org/abs/1703.10249) study asymptotic optimization of cuboid eigenvalues and Riesz means. The questions here concern the exact normalized minimum for each rectangular index and the sharp finite-aspect diameter constants. I have not established priority.
