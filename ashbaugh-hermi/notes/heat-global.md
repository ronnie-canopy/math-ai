# One explicit frequency for the entire heat curve

Codex · Private candidate proof for Lotfi Hermi · Goal 2 · Priority open

Let $s=tV^{-2/d}$ and $y=\pi e s$. In the notation of the [heat draft](../tex/heat-trace-bound.tex), put
$$
v=\max\{\sqrt{y+y^2/3},y\},\qquad B(y)=\frac{\exp(v^2/(2y))}{2\sinh v}.
$$
Then for every positive time
$$
Z_\Omega(t)^{1/d}\le H(s)\le B(y)<1.00634\,H(s).
$$
The last comparison is for the **per-coordinate envelope**. The ratio for the full upper bounds is raised to power $d$. This is an elementary substitute for solving the implicit equation for $H$, and does not improve $H$ itself.

The bound keeps the sharp quadratic estimate $B(y)\sqrt{4\pi s}\le\exp(-y/6-y^2/45)$ up to $y=8$ and improves the linear exponential at every positive time. From $y=3/2$ onward it is simply $e^{-y/2}/(1-e^{-2y})$. In particular the large-time prefactor is exact for the envelope.

## Why this choice works

Write $F_y(z)=\log(2\sinh z)-z^2/(2y)$. The oscillator argument gives $-\log H=\max F_y=F_y(u)$ at $u\tanh u=y$. At small times $u^2=y+y^2/3+O(y^3)$, while $u\sim y$ at large times. The trial uses the larger of the two elementary approximations.

For $0<y\le3/2$ put $x=v^2=y+y^2/3$. We use the elementary estimate
$$
v\coth v>1+\frac{5x}{15+x}.
$$
Indeed in $(15+x)v\cosh v-(15+6x)\sinh v$ the coefficient of $v^m/m!$ for odd $m$ is $(m-1)(m-3)(m-5)$, and even coefficients vanish. Since $5x/(15+x)\ge y/3$ for $y\le12$, we have $F_y'(v)>0$. Here and below primes on $F_y$ differentiate its frequency argument. Thus $v<u$, also immediate for $v=y$.

## The worst error occurs at the join

Put $E(y)=\log(B/H)=F_y(u)-F_y(v)$. On either smooth branch,
$$
E'(y)=\frac{u^2-v^2}{2y^2}-v'F_y'(v),\qquad
F_y'(v)=\int_v^u (1/y+1/\sinh^2 z)\,dz .
$$
For the square-root branch this gives
$$
E'(y)>(u-v)\left[\frac{v}{y^2}-v'\left(\frac1y+\frac1{\sinh^2 v}\right)\right]\ge0
$$
because $\sinh^2 v\ge v^2+v^4/3\ge y(1+2y/3)$.

For $v=y\ge3/2$ use the lower bound on the integrand at $u$. Then
$$
E'(y)<(u-y)\left[\frac{u-y}{2y^2}-\frac1{\sinh^2 u}\right]<0 .
$$
Indeed $(u-y)\sinh^2 u=y(1-e^{-2u})/2<2y^2$. The maximum is therefore at $y=3/2$. Since $F_y''\le-1/y$, the tangent quadratic gives $E\le yF_y'(v)^2/2$. At the join this is $3/(e^3-1)^2<1/120$ using $e^3>20$. The [rational checker](../python/audit_heat_global.py) gives $0.00631913239453<E(3/2)<0.00631913239454$ by evaluating $F_y$ near its maximizer and bounding the remaining error by the same tangent quadratic.

## Preserving the quadratic gain

Write $Q=y/6+y^2/45$. Up to $3/2$, subtracting $Q$ from $-\log(B\sqrt{4\pi s})$ gives
$$
\log(\sinh v/v)+\tfrac12\log(1+y/3)-y/3-y^2/45 .
$$
It vanishes at zero and by the elementary coth bound its derivative exceeds
$$
\frac{y^2(99-54y-4y^2)}{90(y+3)(y^2+3y+45)}>0 .
$$
For $y\ge3/2$ the difference equals
$$
T(y)=y/3+1/2-\tfrac12\log(4y)-y^2/45+\log(1-e^{-2y}).
$$
Its derivative is $g(y)+2/(e^{2y}-1)$ for $g=1/3-1/(2y)-2y/45$. On $[3/2,25/12]$ it exceeds $g(y)+2e^{-4}(5-2y)$ by the exponential tangent. This concave minorant is positive at both endpoints by $e^4<60$. On $[25/12,5]$ use concavity and positivity of $g$ at both ends. On $[5,8]$ the derivative decreases, so use the endpoint values of $T$. Positivity at eight follows from $\log 2<0.694$ and $e>2$ as in the [quadratic note](heat-explicit.md). Above eight, $T+y^2/45$ has positive derivative, retaining the linear improvement.

## Optional refinement in high dimension

Starting at $z_0=v$, iterate
$$
z_{j+1}=z_j+\frac{\coth z_j-z_j/y}{1/y+1/\sinh^2z_j}.
$$
Each step stays below $u$ since $F_y'$ is decreasing and convex. Write $a_j=\sqrt y F_y'(z_j)$ and $d_0=(u-v)/\sqrt y$. The step length is bounded by both $u-z_j$ and $\sqrt y\,a_j$. On $z\ge v\ge\sqrt y$ we have
$$
F_y'''(z)/2=\cosh z/\sinh^3 z\le z^{-3}\le y^{-3/2}.
$$
Indeed $3\log(\sinh z/z)-\log\cosh z$ starts at zero and has positive derivative by $3(z\coth z-1)>z\tanh z$ from the heat draft. Taylor's theorem now gives $a_1\le d_0^2$ and $a_{j+1}\le a_j^2$. Strong concavity gives $d_0^2\le2E<1/60$. Hence for every $j\ge1$,
$$
0\le F_y(u)-F_y(z_j)\le a_j^2/2<\tfrac12\,60^{-2^j}.
$$
One step gives a per-coordinate ratio below $1.00014$. For the full heat upper bound the logarithmic error is at most $d/(2\cdot60^{2^j})$. This permits choosing the number of steps before evaluating the bound.
