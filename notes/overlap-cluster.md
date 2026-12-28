# The overlap of a domain with its translates in the Fourier test

Research note for Lotfi Hermi. Candidate proof pending independent review.

**Proposed result.** For all sufficiently large dimensions $d$, Pólya's Dirichlet inequality holds for every open set of positive finite volume through
$$k\le (3.1d)^{d/2}.$$
We keep the upper estimate of [the pair argument](pair-cluster.md). The improvement comes from measuring the Fourier test kernel on $\Omega\times\Omega$. Its full-space norm loses a fixed fraction of the available bound.

## Restrict the kernel before Cauchy–Schwarz

Use $p=d/2$, $V=|\Omega|$, $M=V L_0p^p=k$ at the rescaled conjectured energy, and $C=31/10$. At first $\Omega$ is bounded. Use [the weighted argument](weighted-cluster.md) with $B=2$, $s=1/2$, $T=5/2$ and
$$\varphi(y)=\tfrac34(1-e^{-u})-u/2,\qquad u=(T-y)_+.$$
Write $a_p(\xi)=\xi\varphi(|\xi|^2-p)$ and let $K_p$ be its inverse Fourier transform with measure $(2\pi)^{-d}d\xi$. Up to a unit scalar the Fourier pairing of $E_B$ with this test is the Hilbert–Schmidt pairing with $K_p(x-z)$ for $x,z\in\Omega$. This follows by inserting the two plane waves in the diagonal integral, using finite rank and compact frequency support. Thus in the squared Cauchy–Schwarz estimate the old factor $V\|K_p\|_2^2$ is multiplied by
$$Q_p=\int \frac{|\Omega\cap(\Omega+z)|}{V}\,d\mu_p(z),\qquad
d\mu_p(z)=\frac{|K_p(z)|^2}{\|K_p\|_2^2}\,dz.$$
The vector kernel is rotation equivariant, so $\mu_p$ is radial. We show $\limsup Q_p<.643$ uniformly for $M\le(Cd)^p$.

## Spherical translations and Gaussian translations

For any radius $r$ the spherical average of normalized overlap differs by $o(1)$ from the average for a centered Gaussian translation with covariance $(r^2/d)I$. The error is uniform in $r$ and in the set. Indeed normalized overlap is the characteristic function of the probability measure $|\widehat{1_\Omega}|^2d\xi/((2\pi)^d V)$. For each frequency the two averages differ by at most the $L^1$ distance between the densities of $\sqrt d$ times the first coordinate of a uniform unit vector and a standard normal. This distance tends to zero by pointwise convergence of the normalized densities proportional to $(1-t^2/d)_+^{(d-3)/2}$ and Scheffé's lemma.

The Riesz rearrangement inequality for the Gaussian density bounds its average by that of a ball of volume $V$. Return to spherical averaging with the same uniform error. For a ball of radius $R$, the overlap fraction at displacement $r$ is twice the fraction of its volume in the cap $x_1\ge r/2$, by reflection. This increases with $R$. Since
$$R=2\Gamma(p+1)^{1/p}M^{1/d}/\sqrt p\le R_*:=2\Gamma(p+1)^{1/p}\sqrt{2C},$$
we may take $R_*$. The first coordinate of a uniform point in the unit ball, multiplied by $\sqrt d$, also tends to a standard normal in total variation by the same argument with exponent $(d-1)/2$. Stirling gives $R_*\sim 2p\sqrt{2C}/e$. Consequently at $r=\sqrt p\,v$ the upper bound is
$$\operatorname{erfc}(\alpha v)+o(1),\qquad \alpha=e/(4\sqrt{2C}).$$
The convergence is uniform in $v\ge0$ by continuity on compact sets and the vanishing normal tail.

## Where the test kernel lives

Under $\mu_p$, the variable $|z|^2/p$ converges in distribution to $1+4t^2$, where $t$ has density proportional to $(1/4+t^2)^{-2}$ on the line. Here is a proof avoiding Bessel asymptotics.

For fixed $a\ge0$, Plancherel identifies the characteristic function at $ae_1$ with
$$\frac{\int a_p(\xi)\cdot a_p(\xi+ae_1)\,d\xi}{\int |a_p(\xi)|^2\,d\xi}.$$
By the uniform spherical comparison above, this differs from $\int e^{-a^2|z|^2/(4p)}d\mu_p$ by $o(1)$. In frequency polar coordinates put $y=|\xi|^2-p$. The shift changes $y$ by $a^2+2a\xi_1$, tending at each fixed $y$ to $\delta=a^2+\sqrt2 a N$ for a standard normal $N$. The dot product of the frequency vectors divided by $p$ tends to one. The radial weight is proportional to $(1+y/p)^{p-1}$. Dominated convergence applies since $y\le T$, this weight is at most $e^{y/2}$ for negative $y$ and $p\ge2$, and the angular densities of the scaled coordinate are bounded by a fixed Gaussian envelope for large $d$. The test grows at most linearly. The limiting ratio is therefore
$$\frac{\int e^y\varphi(y)\,\mathbb E\varphi(y+\delta)\,dy}{\int e^y\varphi(y)^2\,dy}.$$
Set $\psi(y)=e^{y/2}\varphi(y)$. The weight $e^{-\delta/2}$ changes the law of $\delta$ to $e^{-a^2/4}$ times a centered Gaussian of variance $2a^2$. One-dimensional Plancherel now gives
$$\frac{\int e^{-a^2(1+4t^2)/4}|\widehat\psi(t)|^2\,dt}{\int |\widehat\psi(t)|^2\,dt}.$$
With $z_0=1/2-it$, the transform up to the factor $e^{(1/2-it)T}$ equals
$$\frac{3}{4z_0(z_0+1)}-\frac1{2z_0^2}
=\frac{z_0-2}{4z_0^2(z_0+1)}.$$
The cancellation $|z_0-2|=|z_0+1|$ gives the claimed density. The continuity theorem for Laplace transforms proves the distributional limit.

**The radial law is independent of the weight and slope.** For any fixed $B>1$ and $s>0$ the test in the weighted note gives, after removing the same translation factor,
$$\frac{s(z_0-B)}{Bz_0^2(z_0+B-1)}.$$
Again $|z_0-B|=|z_0+B-1|$. Normalization removes the remaining constants. Thus the same overlap improvement applies to [the joint pair estimate](joint-cluster.md).

## An elementary overlap bound

Substituting $2t=\tan\theta$ and using the bounded continuous cap bound gives
$$\limsup Q_p\le \frac4\pi\int_0^{\pi/2}\cos^2\theta\,\operatorname{erfc}(\alpha\sec\theta)\,d\theta.$$
Replace $\alpha$ by the smaller $a_0=.2729$. For the complementary erf integral use only $0\le\sin\theta\le24/25$ and $\operatorname{erf}(z)\ge2(z-z^3/3)/\sqrt\pi$ for $z\ge0$. Since the integral of secant on this arc is $\log 7$, the bound is at most
$$1-\frac{8a_0}{\pi^{3/2}}\left(\frac{24}{25}-\frac{a_0^2}3\log 7\right)<.643.$$
Thus the coefficient in the weighted Fourier lower estimate can be taken to be $c=4.08$, since $32e^{-5/2}/.643>4.08$. This estimate is uniform for all smaller indices, even though the rescaled volume depends on the index.

## Finish by the pair criterion

Use the notation and inequalities of [the pair proof](pair-cluster.md) with $w=23/10$, $h=5/8$, $b=(1-2h/3)^{-1}$, $K=91/20$ and
$$f(t)=\begin{cases}bt^3/(3h^2),&0\le t\le h,\\1-b(1-t),&h\le t\le1.\end{cases}$$
The two slopes match. The convexity polynomial $(1-f)^3((1-t)/(1-f))''$ has nonnegative Bernstein coefficients on the first piece. Use the same six-term lower bound $H_0$ and its linear-piece continuation $H_1$ as in the pair proof. For $Kt^2-J$ with these substitutions divide by $t^2$ on the first piece only. Bisect each piece. The four minimum Bernstein coefficients exceed $.306,.211,.450,4.03$ respectively. Also $K/w>B^2-cs$ and $J(0)<0$.

We obtain $A(0)=2880/1127$. Thus $n\ge1$ forces
$$r\ge1+(c+4B-2B^2-A(0))/K-o(1)>1.335-o(1).$$
The upper bound from [Theorem 7](../tex/berezin-volume-shift.tex) at the endpoint is
$$r\le (2e^w/w^2)\Theta(e^2/(4C))+o(1)<1.334+o(1),$$
using $.59589<e^2/(4C)$ in the [eight-moment comparison](moment-proof.md). Monotonicity handles smaller indices as before. Exhaust by bounded open subsets to conclude. The dimension threshold remains ineffective.

The [rational checker](../python/check_overlap_cluster.py) covers the scalar inequalities. The kernel limit, rearrangement and operator estimates require mathematical review.

## Related work

[Zhengchao Ji, Lemma 3.1 and equation (3.4)](https://arxiv.org/pdf/2612.21744#page=11) compares the overlap of a set with its Gaussian translates to that of a ball in a Neumann eigenvalue argument. [Yifan Wang and Hehu Xie, Section 3](https://arxiv.org/pdf/2611.01741#page=6) use coordinate commutators and coupled Fourier projections for Dirichlet eigenvalue bounds. Both ingredients have prior uses. The question of priority here concerns the limiting displacement law for the restricted Fourier test and the resulting uniform Dirichlet range.
