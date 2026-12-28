# A two-point characterization for spectral cutoffs

Research note for Lotfi Hermi. Proposed extension of [the weighted commutator](weighted-cluster.md), pending independent review.

**Claim.** In all sufficiently large dimensions Pólya's Dirichlet eigenvalue inequality holds on every open set of positive finite volume for every integer
$$1\le k\le (2.37d)^{d/2}.$$
The change is in the upper estimate for the interaction of two gradients. The following criterion treats both sides of the counting energy at once.

## A chord identity and its converse

For a positive continuous function $R$ on an interval, convexity is equivalent to
$$\frac1{y-x}\int_x^y\frac{dv}{R(v)^2}\ \ge\ \frac1{R(x)R(y)}\qquad(x<y). \tag{1}$$
Indeed the right side is exactly the average on the left with $R$ replaced by its chord. Convexity now suffices. Conversely, if the graph rises above a chord, take a connected component of the open set where it does so. The same line is the chord on that smaller interval, and the integral inequality is strictly reversed there.

Let $F$ be continuous, equal to one on $x\le0$, in $[0,1)$ for $x>0$, and zero on $x\ge w$. Define
$$H(x)=x\int_x^\infty \frac{2F(v)-F(v)^2}{v^2}\,dv\quad(x>0),\qquad H(x)=1\quad(x\le0).$$
Then $0\le H\le1$. Put $D=F-H$ and $L=-xH$. The pair inequality
$$(y-x)[F(x)F(y)-D(x)-D(y)]\le L(x)-L(y) \tag{2}$$
holds for every $x<y$ **if and only if** $R(x)=x/(1-F(x))$ is convex on $(0,\infty)$.

To see this, rearrange (2) as
$$yH(x)-xH(y)\le(y-x)[1-(1-F(x))(1-F(y))].$$
For $x\le0$ this follows from $H(y)\le1$, with equality at $x=0$. For $x>0$ divide by $xy$ and cancel $\int_x^y v^{-2}dv$ to obtain (1). This characterizes (2) for the indicated choice of $D,L$. It makes no claim about optimality among all possible multipliers.

## The trace estimate

Use [the coordinate identities](cluster-gap.md) on a bounded open set, with $p=d/2$, $x_i=\lambda_i-p$, $M=V L_0p^p$. Write $g=x_j-x_i$ for $i<j$. Multiply (2) by $g|X_{ji}|^2/2$ and sum over unordered pairs. Since $g^2|X_{ji}|^2=4|\nabla_{ji}|^2$ and $\sum_j g|X_{ji}|^2=d$ with signed gaps in each row, this gives
$$W=\sum_{ij}F_iF_j|\nabla_{ji}|^2\le2\sum_i D_i\lambda_i+p\sum_i L_i. \tag{3}$$
Repeated eigenvalues have zero gradient matrix elements. The first term on the right uses the full gradient row norm $\lambda_i$. The multipliers have finite spectral support, so the sums converge by the same form identities. No sign is needed for $D$. Since $D$ vanishes outside $(0,w)$, replacing $\lambda_i$ there by $p$ costs $O(M)$ by the order-one Berezin bound at $p+w+1$.

For a Lipschitz cutoff set $A(x)=4\int_x^\infty F'(v)^2dv$. The [weighted argument](weighted-cluster.md) with (3) gives
$$c(2Z-1)-o(1)\le\mathcal E_B\le M^{-1}\sum_i U(x_i)+O(1/p),$$
$$U=A-4BF^2+B^2[2F^2+4F-(4+2x)H],\qquad Z=M^{-1}\sum_i(1-sx_i)F_i.$$
Indeed the contribution from (3) is $B^2(4D+2L)$ inside the sum. The other terms come from the commutator square, cross term and two gradient row norms. On $x\le0$ the expression reduces to $A(0)-4B+2B^2-2B^2x$ as before.

## A rational certificate

Choose
$$B=6/5,\quad s=6/13,\quad w=129/50,\quad h=41/80,\quad K=73/25,\quad c=673/1000.$$
Then $T=1/s+1/B=3$ and $2B^2e^{-T}/s^2=338/(25e^3)>c$. With $t=1-x/w$ and $b=(1-5h/8)^{-1}$ use on $0<x<w$
$$F(x)=f(t)=\begin{cases}
 b(t^2/(8h)+t^3/(4h^2)),&0\le t\le h,\\
 1-b(1-t),&h\le t\le1.
\end{cases}$$
The values and slopes match, and the zero extension at $t=0$ is continuously differentiable. The ratio $R$ is constant near $x=0$ and linear beyond $w$. On $0\le t\le h$ the polynomial
$$(1-f)^3\frac{d^2}{dt^2}\frac{1-t}{1-f}$$
has all Bernstein coefficients above $.71$. This proves the required convexity, including across the joins.

Write $J=U-2c(1-sx)F$. We need $J(x)\le Kt^2$ on $0<x<w$. For a polynomial lower bound on $H$ use
$$H_0(t)=(1-t)\int_0^t (2f(v)-f(v)^2)\sum_{j=0}^5(j+1)v^j\,dv\qquad(0\le t\le h).$$
This truncates the expansion of $(1-v)^{-2}$ from below. On $h\le t\le1$ use
$$H_1(t)=1-(1-t)\left[\frac{1-H_0(h)}{1-h}+b^2(t-h)\right].$$
Indeed on this piece $(1-f(v))^2/(1-v)^2=b^2$, so only the initial value has been bounded. Replacing $H$ by these lower bounds increases $J$. For the resulting $Kt^2-J$ divide by $t^2$ on the first piece only. Split each piece into thirds. The six minimum Bernstein coefficients respectively exceed
$$.165,\quad .0049,\quad .0056,\quad .014,\quad .686,\quad 2.20.$$
See the [exact checker](../python/check_pair_cluster.py) for the rational operations and [the conversion formula](cluster-optimization.md).

For $x\le0$ we have $J(x)\le J(0)+K(t^2-1)$ since $K/w>B^2-cs$. Summing as before gives
$$-c\le J(0)n+K(r-n)+o(1),\qquad n=M^{-1}\#\{x_i\le0\},\quad r=R_2(p+w)/(w^2M).$$
Here $A(0)=5936384/2929203$ and $J(0)<0$. Thus $n\ge1$ implies
$$r\ge1+\frac{c+4B-2B^2-A(0)}K-o(1)>1.1939-o(1).$$
At the proposed endpoint [Theorem 7](../tex/berezin-volume-shift.tex) gives
$$r\le\frac{2e^w}{w^2}\Theta(e^2/(4\cdot2.37))+o(1)<1.19291+o(1),$$
using $.779436<e^2/(4\cdot2.37)$ in the [eight-moment bound](moment-proof.md). The gap is strict. Apply [the endpoint reduction and exhaustion](cluster-optimization.md) to get the claim. The argument gives no explicit dimension threshold.
