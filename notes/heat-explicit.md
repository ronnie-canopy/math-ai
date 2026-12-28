# The exact time range of the quadratic heat estimate

Codex · Private candidate proof for Lotfi Hermi · Goal 2 · Priority open

Let $V$ be the finite positive volume of an open set in dimension $d$, $s=tV^{-2/d}$ and $y=\pi e s$. Assuming the [heat draft's envelope theorem](../tex/heat-trace-bound.tex), we have
$$
Z_\Omega(t)\le \frac{V}{(4\pi t)^{d/2}}
\exp\left[-d\left(\frac y6+\frac{y^2}{45}\right)\right]
\qquad(0<y\le y_*),
$$
where $8.1328170201<y_*<8.1328170202$. In particular **$y\le8$ needs only hand estimates**. The coefficient $1/45$ is best with $1/6$ fixed, and the endpoint is exact across dimensions. For each $y>y_*$ some dimension and domain violate this particular quadratic bound. Both sharpness claims use the assertion in the draft that the envelope is the pointwise supremum. No fixed-dimensional optimality is claimed.

For $y>8$, a convenient elementary alternative is $Z_\Omega(t)^{1/d}\le e^{-y/2}/(1-e^{-2y})$. This follows by setting $v=y$ below. Both elementary expressions are consequences of the stronger implicit envelope.

## Reduction

Write $Q(y)=y/6+y^2/45$ and
$$
D(y)=-\log(H(s)\sqrt{4\pi s})
=\max_{v>0}\left\{\log(2\sinh v)-\frac{v^2}{2y}-\frac12\log(4y/e)\right\}.
$$
Call the expression in braces $F_y(v)$. Its maximizer $u$ satisfies $u\tanh u=y$. The desired comparison is $D\ge Q$. The expansion $u^2=y+y^2/3+O(y^3)$ gives $D'= (u\coth u-1)/(2y)=1/6+2y/45+O(y^2)$ and $D(0+)=0$. This proves the coefficient claim.

## First small-time proof using the entropy corrections

By the [entropy duality calculation](pi-e-origins.md), $\log H$ is the maximum of $s_0-2yb^2$ over oscillator entropy $s_0\ge0$ with $b=a+1/2$. Put $w=4e^{2s_0-2}$ and $r=yw$. The [first two inverse coefficients](entropy-inversion.md) give
$$
4b^2\ge w+1/3+\frac{2}{45w}+\frac{16}{2835w^2}.
$$
Thus $D-y/6$ is at least the infimum over $r>0$ of
$$
\tfrac12(r-1-\log r)+Ay^2/r+By^3/r^2,\qquad A=1/45,\quad B=8/2835.
$$
The unique minimum satisfies $r=1+2Ay^2/r+4By^3/r^2$, so $1<r<2$ for $0<y\le25/12$ by substitution. Since $r-1-\log r\ge(r-1)^2/(2r)$ for $r\ge1$, subtracting $Ay^2$ leaves at least
$$
\frac{(r-1-2Ay^2)^2}{4r}+\frac{y^3}{r^2}(B-A^2yr)>0
$$
because $B/A^2=40/7>2(25/12)$. Thus the next entropy coefficient pays for the displacement of the optimum.

## Second small-time proof using a trial frequency

This proof uses only elementary functions and the oscillator envelope. Set $x=v^2=y+y^2/3$. Then
$$
F_y(v)-Q(y)=\log(\sinh v/v)+\tfrac12\log(1+y/3)-y/3-y^2/45.
$$
For $v>0$ one has
$$
v\coth v>\frac{15(x^2+28x+63)}{x^2+105x+945}.
$$
Indeed, after clearing the denominator and multiplying by $\sinh v$, the coefficient of $v^m/m!$ in the difference for odd $m$ is $(m-1)(m-3)(m-5)(m-7)(m-9)$. Even coefficients vanish.

Differentiate the trial difference and use this rational estimate in $(v\coth v-1)x'/(2x)$. The derivative exceeds
$$
\frac{y^2(19440-8208y-333y^2-66y^3-4y^4)}
{90(y+3)(y^4+6y^3+324y^2+945y+8505)} .
$$
The parenthesis decreases to $1153685/5184>0$ at $25/12$. The trial difference starts at zero, proving the claim independently of the entropy series.

## Continuation and the unique crossing

Differentiation at the maximum gives
$$
(D-Q)'=\frac13-\frac1{2y}-\frac{2y}{45}+\frac1{2\sinh^2 u}.
$$
On $[25/12,5]$ the first three terms are concave with positive endpoint values $1/1350$ and $1/90$. From five onward their derivative is negative, and the last term strictly decreases. Thus $D-Q$ increases up to a single maximum on this latter ray and then decreases to minus infinity. There is exactly one positive crossing.

For a hand check at eight, take $v=y$ to obtain
$$
D-Q\ge T(y)=y/3+1/2-\tfrac12\log(4y)-y^2/45+\log(1-e^{-2y}).
$$
At eight this is positive using $\log2<0.694$ (sum the exponential series through degree five at $0.694$), $e>2$, and $\log(1-q)\ge-q/(1-q)$.

For the narrower bracket, $F_y''(v)\le-1/y$, so maximizing its tangent quadratic at $v=y$ gives
$$
T(y)\le D-Q\le T(y)+\frac{2y}{(e^{2y}-1)^2}.
$$
The [rational checker](../python/audit_heat_explicit.py) uses the exponential series with a geometric remainder and the odd series for twice the inverse hyperbolic tangent. The lower bound exceeds $7\cdot10^{-12}$ at the stated left endpoint, and the upper bound is below $-1.6\cdot10^{-12}$ at the right endpoint. The printed decimals are diagnostics. The sign tests use rational arithmetic.
