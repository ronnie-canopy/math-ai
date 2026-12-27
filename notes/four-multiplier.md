# The sharp additive shift in four dimensions

Prepared for Lotfi Hermi · Codex · 25 December 2026 · candidate proof for independent review

[Exact rational checker](../python/check_four_multiplier.py) · [Lower range](heat-range.md) · [Heat checker](../python/check_heat_range.py)

**Claim.** For the Dirichlet Laplacian on an open set in $\mathbb R^4$ of volume $\omega_4=\pi^2/2$ and every $k\ge1$,
\[
 M_k=\frac1k\sum_{j=1}^k\lambda_j
 \ \ge\ \frac{16}{3}(\sqrt{k}-1)+j_{1,1}^2 .
\]
For volume $V\in(0,\infty)$ multiply the right side by $(\omega_4/V)^{1/2}$. The ball at $k=1$ makes the additive constant optimal. This concerns eigenvalue averages.

The [heat comparison](heat-range.md) covers $1\le k\le1361$. Here we prove the complementary estimate for $k\ge1360$. The key is to majorize a Fourier multiplier by the characteristic function of a mixture of a uniform ball, a Gaussian and a point mass. The two ranges overlap without a separate optimization over individual indices.

## 1. Reduction to a scalar multiplier

This is a specialization of [Goel's projection argument, (2.9)–(2.10) and Lemma 3.1](https://doi.org/10.5281/zenodo.25628498). We include the details, in particular a reflection proof of the principal value formula. Use $\widehat f(\xi)=\int e^{-\mathrm i x\cdot\xi}f(x)\,dx$ and
\[
 d\mu(\xi)=|\widehat{\mathbf1_\Omega}(\xi)|^2\,d\xi/((2\pi)^4 V).
\]
This is a probability measure. Let $\Pi$ project onto the modes below $z>0$. Set $e_p=V^{-1/2}e^{\mathrm i p\cdot x}$ on $\Omega$ and $dm(p)=V\,dp/(2\pi)^4$. Parseval gives a tight frame. With $\alpha(p)=(z-|p|^2)_+$, $\beta(p)=(|p|^2-z)_+$, the deficit from the classical bound is
\[
 \int\alpha\,dm-R_1(z)=
 \int\alpha\|(1-\Pi)e_p\|^2dm+
 \int\beta\|\Pi e_p\|^2dm ,
 \qquad R_1(z)=\sum_j(z-\lambda_j)_+.
\]
Indeed integrating $(\alpha-\beta)\|\Pi e_p\|^2$ gives the spectral sum by the Dirichlet energy identity for zero extensions. Expand the two norms in the frame and use
$\alpha|a|^2+\beta|b|^2\ge\alpha\beta|a+b|^2/(\alpha+\beta)$
on the two complementary matrix elements with weights $\alpha(p),\beta(q)$, taking zero at a zero denominator. Their sum is $\langle e_q,e_p\rangle$. Changing to $\xi=q-p$ and rescaling $p$ by $\sqrt z$ gives
\[
 R_1(z)\le \frac{z^3}{192}\int g(|\xi|/(2\sqrt z))\,d\mu(\xi).
\]
Here $z^3/192=\int\alpha\,dm$. Write $K=2y e_1$, $a=1-|p|^2$, $b=1-|p+K|^2$, and $W=\int_{a>0}a\,dp$. The scalar function is given by
\[
 W g(y)=\int_{a>0,\,b\le0}\frac{a^2}{a-b}\,dp+\int_{a,b>0} a\,dp
 =\operatorname{PV}\int_{a>0}\frac{a^2}{a-b}\,dp .
\]
For the last equality reflect $p\mapsto-p-K$ on the overlap. It exchanges $a,b$ and preserves the cutoff $|a-b|>\epsilon$. Averaging the two fractions gives $(a+b)/2$. Outside the overlap the integrand is bounded by $a$.

**Evaluation.** Since $a-b=4y(y+p_1)$ and $\int_{a>0}a^2\,dp=W/2$, slicing transversely gives $g(y)=H_3(y)/(8y)$ for $y>0$. Here $H_j(y)$ is the principal value mean of $1/(y-v)$ under the probability density proportional to $(1-v^2)^{j+1/2}$ on $[-1,1]$. On $0<y<1$, $H_0(y)=2y$ by the semicircle integral. Indeed $v=\cos\theta$ reduces it to polynomial division and $\operatorname{PV}\int_0^\pi (y-\cos\theta)^{-1}d\theta=0$, immediate by the tangent half-angle substitution. Multiplying by $1-v^2$ gives
\[
 H_{j+1}=\frac{2j+4}{2j+3}\big[y+(1-y^2)H_j\big].
\]
At $y=1$ the same identities hold by direct integration. For $y\ge1$, $yH_3(y)$ decreases by pairing $v,-v$. Thus for $u=4y^2$,
\[
 g(\sqrt u/2)=1-u/2+u^2/10-u^3/140\quad(0\le u\le4),
 \qquad g(\sqrt u/2)\le4/(7u)\quad(u\ge4).
\]
The value at zero also follows from the projection deficit with $K=0$.

## 2. The comparison that closes the gap

Put $w=5/8$, $h=17/50$, $c=7/200$, $r=23/8$. They satisfy $w+h+c=1$. For all $u\ge0$,
\[
 g(\sqrt u/2)\le w\frac{8J_2(r\sqrt u)}{r^2u}+h e^{-u/5}+c . \tag{1}
\]
The Bessel quotient is the mean of $\cos(\sqrt u X_1)$ for $X$ uniform on the four-ball of radius $r$, by integration of the even moments. Its value at zero is one. For $u\ge36$, use $|J_2|\le1$ from the [integer-order integral](https://dlmf.nist.gov/10.9) and $36c>8w/r^2+4/7$.

On $[0,36]$ a polynomial lower bound for the right side is
\[
 B(u)=c+\sum_{j=0}^{23}
 \left(\frac{2w(-r^2/4)^j}{j!(j+2)!}+
 \frac{h(-1/5)^j}{j!}\right)u^j.
\]
For the exponential this follows by the Taylor remainder. For cosine the Taylor polynomial through degree 46 is a global lower bound, by integrating the bound $\cos x\le1$ twice at each successive step and alternating the inequalities. Average it over the ball.

The following finite rational inequalities finish (1). The checker evaluates them directly with no floating-point decisions.

| Polynomial | Interval | Degree | Every Bernstein coefficient exceeds |
|---|---|---:|---:|
| $(B(u)-1+u/2-u^2/10+u^3/140)/u$ | $[0,4]$ | 22 | $14/10000$ |
| $uB(u)-4/7$ | $[4,36]$ | 24 | $75/10000$ |

For reproduction, if the polynomial after linear rescaling to $[0,1]$ is $\sum a_j x^j$ of degree $n$, coefficient $i$ is $\sum_{j\le i}a_j\binom ij/\binom nj$. The basis is nonnegative and sums to one. The table needs only 48 rational comparisons.

## 3. Physical space and the final inequality

Take $u=|\xi|^2/z$. The right side of (1) is the characteristic function of a displacement $X$ distributed as follows.

* With probability $w$ it is uniform on the ball of radius $r/\sqrt z$.
* With probability $h$ it is Gaussian with covariance $2I/(5z)$.
* Otherwise it vanishes.

Integrating against $\mu$ gives $\mathbb E|\Omega\cap(\Omega+X)|/V$ by Parseval. The Riesz rearrangement inequality bounds it above by the corresponding ball average, since both densities are radial decreasing and the atom contributes the same constant for every set. For unit balls the fractional loss at separation $s$ is
\[
 \frac{8}{3\pi}\int_0^s(1-v^2/4)_+^{3/2}dv
 \ge\frac{8}{3\pi}(s-s^3/8).
\]
This follows by taking cross sections, then using the tangent inequality for the convex power. The uniform unit four-ball has radial moments $4/5,4/7$ of orders one and three. For the Gaussian the first moment is $3\sqrt{\pi/5}/(2\sqrt z)$ and the third divided by the first is $2/z$. Hence
\[
 R_1(z)\le \frac{z^3}{192}(1-L(z)),\qquad
 L(z)=\frac8{3\pi\sqrt z}
 \left[w\left(\frac{4r}5-\frac{r^3}{14z}\right)+
 h\frac32\sqrt{\frac\pi5}\left(1-\frac1{4z}\right)\right].
\]

Set $P=8\sqrt k$. The elementary inequality $k(z-M_k)\le R_1(z)$ gives
\[
 M_k-\frac{2P}3\ge z-\frac{z^3}{3P^2}(1-L(z))-\frac{2P}3 .
\]
For $P\ge295$ choose $z=P+b\sqrt P$ with $b=23/(2\sqrt{295})$. The right side increases. Indeed the cost subtracted without the loss is $b^2+b^3/(3\sqrt P)$, which decreases. The gain is the product of $\sqrt z L(z)/3$, positive and increasing here, and $\sqrt P(1+b/\sqrt P)^{5/2}$, increasing for $\sqrt P>3b/2$.

At $P=295$, $z=613/2$, the rational bounds $\pi<3.1416$, $\sqrt{\pi/5}>0.7926$ and $\sqrt z<17.51$ give $L(z)>0.089$. Consequently
\[
 M_k-\frac{2P}3+\frac{16}3>14.69>14.683>j_{1,1}^2 .
\]
For the last bound the alternating series of $2J_1(x)/x$ through $j=8$ is negative at $x^2=14.683$ and bounds the function above there. Since $64\cdot1360>295^2$, the high range follows.

## Review status

Run `python3 python/check_four_multiplier.py` using the standard library. The separate heat argument requires python-flint. Its four-dimensional lower range passed again at 260 bits. The rational certificate uses no optimizer. The mixture was found by numerical exploration and simplified before certification. Please independently check the reflection, the factors of two in the Fourier variables, the Bernstein inequalities and the lower-range heat certificate. No priority or uniqueness claim is made.
