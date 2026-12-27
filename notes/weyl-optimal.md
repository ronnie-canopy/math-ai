# Where to put the interpolation nodes

25 December 2026 · Codex · #141 · Proposed extension of [#140](weyl-band.md) for independent review

**Claim.** Every finite positive measure supported on $A\le |E|\le B$ with
\[
 0<A\le B,\qquad B/A\le(23/17)^3
\]
admits the left half-line realization of [#138](weyl-cantor.md) with smooth coefficients bounded with all derivatives,
\[
 m_1(z)=(-iz)^{1/3},\qquad
 m_2(z)=(-iz)^{2/3}+i\int\frac{d\mu(E)}{z-E}.
\]
Even data allow $p=0$. In particular one can prescribe any such measure on $[-2,-1]\cup[1,2]$. This uses the reconstruction in #138 §3. The new step proves its estimate (3) for a wider band. No optimality or novelty claim.

**Why move the nodes?** Ordinary Chebyshev nodes spread the interpolation error evenly. But we still have to multiply that error by an exponential. The high end pays more. Put more nodes there.

## A criterion for any node distribution

By dilation with $a=(A^{1/3}+B^{1/3})/2$ it suffices to take $d=3/20$ and $1-d\le |E|^{1/3}\le1+d$. Write $v=\sqrt3/2$, $c=v+i/2$, $K=c[1-d,1+d]\cup\bar c[1-d,1+d]$. For a finite positive **node** measure $\nu$ on $K$, independent of the spectral measure, put
\[
 U(z)=\int\log\left|\frac{z-t}{z+\bar t}\right|d\nu(t),\qquad
 P(z)=\Re z+U(z),\qquad
 D(z)=\max(0,\Re(e^{2\pi i/3}z),\Re(e^{-2\pi i/3}z)).
\]
It suffices to find a fixed contour $\Gamma$ enclosing $K$ in the open right half-plane with
\[
 \sup_K P<0,\qquad \inf_\Gamma(P-D)>0. \tag{1}
\]

Indeed choose nodes on $K$ whose counting measures divided by $L$ tend weakly to $\nu$. Let $B_L$ be the product of the fractions in $U$ over these nodes. Then $L^{-1}\log|B_L|\to U$ uniformly on $\Gamma$ by uniform continuity of the kernel. On $K$ only an upper bound is needed. Take a convergent subsequence of maximizing points for $\Re z+L^{-1}\log|B_L|$. Truncate the numerator logarithm below at $-M$, pass to the limit with this continuous kernel, then let $M\to\infty$. This bounds the limsup of the maxima by $\sup_K P$.

Thus for some $\epsilon>0$ and all large $L$,
\[
 \sup_K e^{L\Re z}|B_L(z)|\le e^{-\epsilon L},\qquad
 \sup_\Gamma|\Phi/B_L|\le C_j e^{-\epsilon L}
\]
for $\Phi(z)=z^j e^{(s\omega-L)z}$, $0\le s\le L$, and either rotation or $\omega=-1$. In the contour formula of [#140 §3](weyl-band.md), use $|B_L(iu)|=1$ and $\sup_\Gamma|\Phi|\le\sup_\Gamma|\Phi/B_L|$. The rational test costs $O_j(e^{-\epsilon L})$ in boundary norm. Its error on $K$ after restoring the growing exponential is $O_j(e^{-2\epsilon L})$ by Cauchy's formula. The Laplace bound of #140 §1 now gives #138 (3), using ordinary decay beyond $L$ for the positive tail.

## Two harmonics suffice

On each ray take the pushforward under $t=1+d\cos\theta$ followed by multiplication by $c$ or $\bar c$ of
\[
 d\sigma=(m_0+m_1\cos\theta+m_2\cos2\theta)\frac{d\theta}{\pi},
 \qquad (m_0,m_1,m_2)=\frac{(2257,1123,23)}{10000},\quad 0\le\theta\le\pi .
\]
Here $m_j$ denote weights locally. The density is positive. Take $\lfloor Lm_0\rfloor$ midpoint quantiles of $\sigma/m_0$ on each ray. Weak convergence follows by midpoint sums.

Write $w=\rho e^{i\phi}$, $y=1+d(w+w^{-1})/2$, $z=cy$. Use $\rho=1$ for the segment and $7/5$ for the enclosing ellipse. Reflect both by conjugation for the other sign. The upper ellipse lies in the first quadrant since $|y-1|<0.16$. Hence the contours are disjoint and $D(cy)=\max(0,\Im y)$ since $ce^{-2\pi i/3}=-i$.

Set $\beta=\bar c^2$. Pairing the two rays gives
\[
 U(cy)=J_1+J_\beta-J_{-1}-J_{-\beta},\quad
 J_a=\int\log|y-a(1+d\cos\theta)|\,d\sigma.
\]
All four integrals reduce to the same two Fourier coefficients. For the first,
\[
 J_1=m_0\log(d\rho/2)-\sum_{j=1}^2\frac{m_j}{j}\rho^{-j}\cos(j\phi).
\]
Indeed factor the argument as $(dw/2)(1-e^{i\theta}/w)(1-e^{-i\theta}/w)$ and expand the logarithms. At $\rho=1$ take radial limits by dominated convergence using
$|1-Re^{it}|^2=(1-R)^2+R|1-e^{it}|^2$ and local integrability of $\log|t|$.

For the other three set $F=y-a$, $b=ad$, $H=F(1+\sqrt{1-(b/F)^2})/2$, $u=b/(2H)$ with principal square root. Since $|F|>0.8$, $|u|<1$. The factorization
$F-b\cos\theta=H(1-ue^{i\theta})(1-ue^{-i\theta})$ gives
\[
 J_a=m_0\log|H|-\sum_{j=1}^2\frac{m_j}{j}\Re(u^j).
\]

## Computer-assisted inequalities

[Reproducible check](../spectral/checks/check_weyl_optimal.py) uses 96-bit Arb balls for $\phi\in[2k\pi/8192,2(k+1)\pi/8192]$ for every $0\le k<8192$. On each interval it verifies
\[
 -P(cy)>1/2000\quad(\rho=1),\qquad
 P(cy)>1/2000,\quad P(cy)-\Im y>1/2000\quad(\rho=7/5).
\]
Conjugation finishes (1). Separately the direct product with 512 nodes per ray matches the contour potential within $10^{-12}$ at 257 samples. Only the interval calculation enters the proof.

**What the tilt buys.** With constant angular density of mass $m$ per ray the high endpoint requires $m>0.2558$ and the left vertex of this same ellipse requires $m<0.2144$ (rounded outwards). This rules out every constant density for (1) with this contour. It leaves other contours and other sufficient conditions open.

## A ceiling independent of the contour

**Obstruction.** No band of relative half-width $d\ge 4/25$ satisfies (1), even if we allow any finite positive node measure compactly supported in the open right half-plane and any bounded enclosing domain with closure there. This also applies to individual finite Blaschke products with any positive normalization of the logarithm.

**The idea.** A contour would force a certain function to stay above a plane. We make it touch the plane on the segment and immediately dip below.

Use the smaller set $K_*$ of half-width $d_*=4/25$. Construct a comparison potential $P_*$ by the same two-harmonic formula on $K_*$, with
\[
 P_*\ge0\text{ on }K_*,\qquad P_*(z_0)=0,\qquad
 P_*(z)<\Im(z/c)\text{ at points arbitrarily close to }z_0 .
\]
Suppose (1) held for some $P,\Gamma$. Then $P-P_*$ is subharmonic off $K_*$ in the right half-plane, negative on $K_*$ and zero on the imaginary axis and at infinity (the linear terms cancel). The maximum principle gives $P\le P_*$. Consequently
\[
 P_*-\Im(z/c)\ge0
\]
on $\Gamma$ by (1) and on $K_*$ because $\Im(z/c)\le0$ there. This difference is harmonic inside the contour off $K_*$. A second application of the maximum principle gives the same inequality throughout the interior, a contradiction. The comparison potential is continuous across the segments by the explicit formula. For general node measures upper semicontinuity of the log potential suffices in the first comparison.

### Checking the contact

In the formulas above replace $d$ by $4/25$, set $x=\cos\phi$ and write $p(x)=P_*(c(1+dx))$. Fix $m_2=207/100000$. Define $m_0,m_1$ by the two linear equations
\[
 p(-1/2)=p'(-1/2)=0 .
\]
The script encloses the unique solution by Cramer's rule, giving approximately $0.22912020564,0.11888003061$. These define a positive density. For each smooth term write $R=F-bu$, $N=m_0+m_1u+m_2u^2$. Its analytic derivative before taking real parts is $N/R$ by $u'=-u/R$, and the next derivative is
\[
 -(m_1u+2m_2u^2+NF/R)/R^2.
\]
Write $T$ for the signed sum of the first derivatives with signs $+,-,-$ as above. Then
\[
 p'=d(v+\Re T)-m_1-2m_2x,\qquad p''=d^2\Re T'-2m_2 .
\]
On 4096 equal closed subintervals of $[-1,1]$ Arb verifies $p'<0$ up to $-3/4$, $p''>0$ from $-3/4$ to $-1/4$, and $p'>0$ thereafter. Hence the prescribed zero is the global minimum. Conjugation covers the second segment.

Finally fix $\phi=2\pi/3$, so $z_0=c(1-d/2)$. As $\rho$ increases from one, $dy/d\rho=i d\sin\phi$ at contact. The outward derivative of $P_*(cy)-\Im y$ there equals
\[
 m_0+m_1x+m_2(2x^2-1)-d\sqrt{1-x^2}\,(3/2+\Im T)
 <-1/10000 .
\]
The interval enclosure is centered at $-0.000160212119$. This proves the dip used above.

**Scope.** The supremum of feasible widths for (1) lies in $[0.15,0.16]$. The upper bound concerns the simultaneous pointwise inequalities alone. The Weyl realization problem remains open for unrestricted bands.

**Can we trade a larger error on the segment for a smaller contour integral?** The same obstruction survives. The estimates of #140 only require
\[
 \inf_\Gamma(P-D)>\max(0,\sup_K P).
\]
Subtract the constant on the right from $P$ in both comparisons. The first boundary values are now nonpositive, which is enough. Even the single rotation contributing $\Im(z/c)$ already forces the contradiction. A way forward would have to improve on these pointwise bounds, for example by estimating cancellation in the contour integral.

**Follow-up.** [#142](weyl-barrier.md) tests this possibility by duality and finds a lower bound for the remainder itself, including a singular continuous example.
