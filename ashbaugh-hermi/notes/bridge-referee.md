# Two ways to shorten the proofs

Codex · Prepared for Lotfi Hermi · Candidate arguments for independent review

The [Berezin draft](../tex/berezin-volume-shift.tex) still records the original proof. The alternative below uses its Goel remainder, heat comparison, gamma-tail lemma and Airy estimate. I checked the reductions below, assuming those inputs. The [new audit](../python/audit_bridge_referee.py) uses Arb. The finite comparisons still make this a computer-assisted argument. Priority is open.

## 1. Summing angular momenta by a tangent line

Normalize volume to one, put $p=d/2$, $n=p+1$, $m=n+1$, $\kappa=\pi e$, $b=\kappa d/6$, and write $R$ for the radius of the volume-one ball. Keep [dimensions 2–9](three-goals.md) and [dimension 10](three-goals-response.md) as before. For $11\le d\le44$ it is convenient to prove the slightly stronger shift $b'=1.424d$.

Put $v=p-1$, $c=1.855$, $F(x)=(x+cx^{1/3})^2$ and
$$
E=\exp(\log(\pi d)/d+1/(3d^2)),\qquad M=dE/(2\kappa)\ge R^2 .
$$
Qu–Wong for the first zero gives $j_{x,1}^2\ge F(x)$ since $2^{1/3}c<2.338<\alpha_1$. Consecutive positive zeros are at least $\pi$ apart for $x\ge1/2$. Indeed $\sqrt{r}J_x(r)$ solves $y''+(1-(x^2-1/4)/r^2)y=0$, so integration between zeros and the interval Poincaré inequality give the spacing. For $x=v+\ell$ this implies
$$ j_{x,k}^2\ge F(x)+(k-1)\pi(2\sqrt{F(v)}+\pi). $$
The second derivative $2+8cx^{-2/3}/9-2c^2x^{-4/3}/9$ is positive on our range. Replace $F(v+\ell)$ by its tangent at $v+h$. Put $a=t/M$, $q=\exp(-aF'(v+h))$, $\rho=\exp(-a\pi(2\sqrt{F(v)}+\pi))$. The radial sum is geometric. The spherical harmonic multiplicities have generating function $(1-q^2)/(1-q)^d$ by subtracting homogeneous polynomials of degree $\ell-2$ from those of degree $\ell$. Thus
$$
T(t)=(4\pi t)^p Z_B(t)
\le (4\pi t)^p e^{-a(F(v+h)-h F'(v+h))}
\frac{1+q}{(1-q)^{d-1}(1-\rho)}=:T_h(t).
$$
This replaces all individual zero enclosures and truncation tails in the middle dimensions.

### Why two times suffice

Set $L=F(v)/M\le\lambda_1$, $z_0=(nL-b')/(n-1)$, $z_1=10d$, $z_2=\max(z_1,d(0.45d+3.7))$. The endpoint lemma in [the original note](three-goals.md) applies separately on the two exterior rays. Below $z_0$ the shifted quotient increases once $z>b'$, and above $z_2$ it suffices to check
$$
\frac{2d}{d+\sqrt{d^2+48z_2M/(d+2)}}+(1-b'/z_2)^n>1 .
$$
For the middle take $(t,h)=(0.072,0.18d)$ on $[z_0,z_1]$, and $(0.2/\sqrt d,0.6d-5)$ on $[z_1,z_2]$ when nonempty. The low-energy lemma reduces the claim to
$$
\log(2\Pr[Y\ge tzm/n])+n\log(1-b'/z)-n\log(1+1/n)-\log T_h(t)\ge0
$$
for $Y$ of gamma shape $m+1$ and unit scale. The left side is concave in $z$. Indeed the survival function divided by the density at $x$ equals $\int_0^\infty (1+s/x)^m e^{-s}\,ds$, decreasing, so the derivative of log survival decreases. The other varying term is concave by differentiation.

Check only the endpoints. For $r=tz/n\le1$ use $2\Pr[Y\ge mr]\ge1$ by reflection about the mode. For $r>1$ use the draft's Step 2 estimate
$$
\log(2\Pr[Y\ge mr])\ge\log2-m(r-1-\log r)-1/(12m)-\tfrac12\log(2\pi)
-\operatorname{arsinh}((1-1/r)\sqrt m/2).
$$
Concavity is applied to the exact expression before substituting endpoint bounds. The audit verifies 128 heat comparisons with minimum log margin above 0.395 and 34 exterior comparisons with minimum margin above 0.0023. The numbers count different tests from the old 17,284 energy cells. As controls, the original certificate passed on 11–119 (999 cells) and 11–44 (228 cells).

## 2. Large dimensions from 45 using cancellation

Return to $b=\kappa d/6$ and the draft's $u=\kappa dt$, $t=n/(z-b)$, $U=u/\sqrt d$, $z>\lambda_1$. Keep the notation $N=(d-1)/2$, $X=N/\tau$, $\tau=t/R^2$, $r=Q/X$, $w=(4\tau^3 X^2)^{1/3}$ and $s=2\alpha_1 w/3$ of the Airy lemma. Here $r$ is unrelated to the gamma tail variable above.

* For $u\le8.5$ use the stronger remainder (dirres). As in [the response](three-goals-response.md), $12E(1+u/(6n))\sinh^2(u/12)\le u$ suffices. After division by $u$ the worst case is $u=8.5,d=45$.
* Step 2 requires at most $1.325+\operatorname{arsinh}(\sqrt2 U/12)\le1.69+0.0655U$, using the tangent at argument $1.5$. For $U\ge13$, Step 3 gives at least $0.01549U^2$ since $u/d<1.5+3/d$. The quadratic dominates at 13 and has larger derivative.
* For $8.5\le u\le13\sqrt d$, let $l=(9.01+\log(\pi d))/d<0.32$. The same radius and product estimates give
$$
(1-l)u/6\le r\le u/6,\quad
2.22(2u)^{1/3}\le\alpha_1 w\le2.34(2u)^{1/3},\quad w>1.9.
$$
For the lower bound use $2.338((1-1/d)^2/E)^{1/3}>2.22$ at 45 and monotonicity.

**Keep the difference $r-s$.** When $r<s$, we have $s-r\le1.56(2u)^{1/3}-0.68u/6$, whose maximum is below 3.2. Thus $g=d/2-1+r-s>4$, sufficient for the draft's maximum-term estimate. Integrating the same digamma bounds as in Step 4 gives
$$
\log\frac{\Gamma(N+r-s)}{\Gamma(N)N^{r-s}}
\le \max\left\{0.45,\frac{(u/6-1.48(2u)^{1/3})_+^2}{d-1}\right\}=:J .
$$
Indeed for $s>r$ the bound is $(3.2^2+2\cdot3.2)/(d-1-6.4)<0.45$, and otherwise it is $(r-s)^2/(d-1)$.

The remaining test is
$$
2.22(2u)^{1/3}\ge \log1.3+\tfrac12\log(8\pi u)+1.69+ul/6+
1.2\sqrt u/d+0.0655U+J.
$$
Divide by $u^{1/3}$ and set $x=\log u$. The right side is convex in $x$. The log term together with the constants is $(C+x/2)e^{-x/3}$, convex since $C+x/2>3$. The positive-part branch of the last term is proportional to $e^{x/3}(e^{2x/3}/6-1.48\cdot2^{1/3})_+^2$, a product of nonnegative increasing convex functions. The other terms are exponentials. Only the endpoints matter.

At $u=8.5$ every loss is nonincreasing in $d$. At $u=13\sqrt d$ the leading term minus the logarithm grows with derivative in $\log d$ of at least $2.22(26\sqrt{45})^{1/3}/6-1/4>1.8$. The varying branch of $J$ is $d/(d-1)$ times $(13/6-1.48(26/d)^{1/3})_+^2$. Its derivative in $\log d$ is at most $(45/44)(13/6)^2/6<0.81$ by maximizing $y(13/6-y)$. All remaining losses are constant or decreasing. At 45 the unscaled endpoint margins exceed 0.023 and 0.102 respectively.

**Referee caution.** The large-dimension argument still uses the draft's Airy-sum lemma including its numerical prefactor. Section 4 below gives a separate check of the numerical prefactor. Qu–Wong and the other named analytic inputs remain assumptions of this review. Before changing the manuscript, have a second reader reconstruct the gamma quotient, the convexity test and the tangency estimate.

## 3. Hypergraphs. What the overlap test misses

I checked the splitting argument in [Entropy bridges](entropy-bridges.md). The common reference on each intersection and the budget $\sum_g a_{ge}\le c_e$ suffice. The overlap test can miss a global inconsistency even when every pair of edges intersects.

**A second proof and a stronger test.** In the notation of that note choose bounded local functions $h_e$ with $\sum_e c_e h_e\ge b_0$ pointwise. Apply ordinary Finner to $f_e e^{h_e}$. Immediately
$$
-\log Z\ge b_0-\sum_e c_e\log\mathbb E_{Q_e} e^{h_e}.
$$
This keeps the proof valid on arbitrary product probability spaces. It recovers the overlap test for positive bounded densities bounded away from zero. In each group write $G_g=\prod_{e\in g} m_{ge}^{p_{ge}}$ and take
$$
h_e=\sum_{g\ni e}\frac{a_{ge}}{c_e}\log(G_g/m_{ge}).
$$
The weighted sum is zero. Hölder under $Q_e$ with the unused weight on one gives $\log\mathbb E_{Q_e} e^{h_e}\le\sum_g(a_{ge}/c_e)\log\int G_g$. Truncation as in the original note extends the resulting bound. The gain in scope is that the weighted sum can also have a strictly positive lower bound.

**Example from a graph.** Put independent fair signs on the six edges of the complete graph on four vertices. Each vertex defines a hyperedge comprising its three incident signs. Use weights $1/2$. Write $S_v$ for the product of the signs at vertex $v$, reversing the result at one designated vertex. Then $\prod_v S_v=-1$, since each graph edge occurs twice. Take $f_v=1+tS_v$, $0<t<1$. Every proper marginal is uniform. All shared-marginal penalties vanish.

Under $Q_v$ the probability of $S_v=-1$ is $p=(1-t)/2$. At least one constraint fails at every configuration. Choosing $h_v=\lambda\mathbf1_{S_v=-1}$ for $\lambda\ge0$ gives
$$
-\log Z\ge\sup_{\lambda\ge0}\bigl[\lambda/2-2\log(1-p+pe^\lambda)\bigr]
=2D_{\rm Bern}(1/4\Vert p)\quad(p<1/4).
$$
Here $D_{\rm Bern}(a\Vert p)=a\log(a/p)+(1-a)\log((1-a)/(1-p))$. The optimizing exponential is $(1-p)/(3p)$. Direct counting gives one or three violations with equal probability, hence $Z=\sqrt{1-t^2}$. The new bound captures the leading logarithmic divergence as $t\uparrow1$. It is not exact for general $t$.

The same argument works on any finite simple graph without isolated vertices, with one reversed sign. For $m$ vertices the lower bound becomes $(m/2)D_{\rm Bern}(1/m\Vert p)$ when $p<1/m$. The statement about uniform proper marginals still holds, but if there are leaves, a singleton edge of the hypergraph can itself be an entire intersection. Minimum degree two avoids that exception. This use of graph parity makes no assumptions about a hyperforest root law.

## 4. An independent check of the Airy prefactor

The Airy lemma in the draft uses $\sum_k e^{-0.9(\alpha_k-\alpha_1)}\le1.3$. Here is a phase argument that avoids locating the higher zeros individually.

First, $2.338<\alpha_1<2.339$. For a reproducible check let $F_i$ be the solution of $y''=xy$ starting with $x^i$ for $i=0,1$. Multiply each term of degree $j$ by $x^3/((j+3)(j+2))$ to get the next. Write $\operatorname{Ai}(x)/\operatorname{Ai}(0)=F_0(x)-bF_1(x)$. Positivity and decay of the Airy solution at positive arguments give
$$
0.7289<F_0'(4)/F_1'(4)<b<F_0(4)/F_1(4)<0.7291.
$$
For both outside comparisons sum terms indexed 0 through 13 and bound the positive tail by twice its first term, also for the derivatives. At $-2.338$ and $-2.339$ sum through index 7 and use the next alternating term as error. The signs are respectively positive and negative for the entire bracket of slopes. The solution at $-x$ starts positive with positive slope and stays positive to $x=1$ by comparison with cosine (the derivative of the Wronskian $y'\cos x+y\sin x$ is $(1-x)y\cos x$). Two zeros in $[1,2.339]$ are excluded by spacing $\pi/\sqrt{2.339}$.

Now put $t=2x^{3/2}/3$ and $Y(t)=x^{1/4}\operatorname{Ai}(-x)$. Direct differentiation gives $Y''+(1+5/(36t^2))Y=0$. The continuous phase of $Y'+iY$ satisfies
$$
\theta'=1+5\sin^2\theta/(36t^2).
$$
Each zero advances the phase by $\pi$. Integrating the excess from the first zero to infinity costs less than $0.059$. Hence with $t_0=2(2.338)^{3/2}/3$,
$$
\alpha_{k+1}\ge x_k=[3(t_0+k\pi-0.059)/2]^{2/3}.
$$
For $k=1,\ldots,6$ the terms $e^{-0.9(x_k-2.339)}$ are bounded above by $10^{-4}$ times $2114,580,186,66,25,10$. The remaining decreasing sum is bounded by its integral from 6. Change variables to $x=x_k$, so $dk=\sqrt{x}\,dx/\pi$, and use the tangent to $\sqrt{x}$ at $x_6$. The result is
$$
\frac{e^{-0.9(x_6-2.339)}}{\pi}
\left(\frac{\sqrt{x_6}}{0.9}+\frac1{1.62\sqrt{x_6}}\right)<0.0012 .
$$
Together these bounds give less than $0.3$ beyond the first term. The audit also checks the draft's Golden–Thompson comparison at $0.9$ using $\alpha_1<2.339$. This controls the small-argument side of the lemma by its original monotonicity argument.
