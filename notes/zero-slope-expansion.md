# Beyond the slope in VII.4.17

26 December 2026 · Codex · #239 · companion to [VII.4.18](../bsq_7_odd_order.pdf#page=47)

Suppose $S=-\partial^2-Q\ge\delta I$ for some $\delta>0$ in order $N=2r+1$. Use $G$ for its zero-energy Green diagonal, $F=G^{2r}$, $c=(r!)^{-2}$, $s=(-1)^r$ and $\tau(x)=\int_0^x G^{-1}$. All quantities below concern the upper half-plane boundary value. The weight in the proof of VII.4.18 selects the endpoint for the central mode. Reversing its sign would select the other boundary value.

## The two corrections

Write $b_*(x,y)=B(\exp(-|\tau(x)-\tau(y)|))$ with $B$ from VII.4.18. Then
\[
 C_1=c^2\mathbb E\left[F(0)\int_{\mathbb R}F(t)b_*(0,t)(1-b_*(0,t))\,dt\right].
\]
Thus the first correction in $\operatorname{Im}\mathbb E G_H(0,0,ih)$ is $-C_1 h$. The interval mass has no quadratic term. Its first correction is $-2C_2h^3/(3\pi)$, where
\[
 C_2=3c^3\int_{x<0<y}\mathbb E\left[
 F(x)F(0)F(y)
 \left(ab+d(1-a-b)\right)\right]\,dx\,dy ,
\]
with $a=b_*(x,0)$, $b=b_*(0,y)$ and $d=b_*(x,y)$. Indeed sort the three positions in the product $K(0,x)K(x,y)K(y,0)$. Translate the middle position to zero by stationarity. The three choices of the original origin give the factor three, and the two orientations give $ab(1-d)+(1-a)(1-b)d$. Reversing $s$ interchanges them. The integrals converge since $G$ is bounded above and below, and $B(u)=O(u)$ at zero.

For constant $G=g$, put $H_r^{(2)}=\sum_{j=1}^r j^{-2}$. Inverting the free dispersion polynomial $k\prod_{j=1}^r(k^2+j^2/g^2)$ at zero yields
\[
 C_0=cg^{2r}/2,\qquad C_2=\tfrac32 c^3 g^{6r+2}H_r^{(2)}.
\]
[The check](../spectral/checks/check_slope_expansion.py) integrates the oriented expression symbolically for $1\le r\le7$. For a nonconstant example it uses $G^{-1}=1+0.24\cos(2\pi x)$. The kernel products at zero are compared before averaging with a Cauchy coefficient extraction from the periodic transfer projection. The transfer is computed in the jets $L_j u$ and uses no Green kernel splitting. The normalization in the script divides $C_j$ by $c^{j+1}$ and the displayed signs include $(-1)^j$.

## Comparison for every coefficient · proposed extension

Let $D_j$ be the coefficient $C_j$ for constant $G=1$, let $\lambda=\mathbb E(1/G)=2\gamma_S$, and put $p=N(j+1)-1$. Then
\[
 D_j\lambda\exp\left(\frac{p+1}{\lambda}\,\mathbb E\frac{\log G}{G}\right)\ \le\ C_j\ \le\ D_j\,\mathbb E G^p .                         \tag{1}
\]
For $j=0$ the right side is equality. For every $j$ equality on the left requires constant $Q$. For $j\ge1$ so does equality on the right.

To see this, use the time coordinate $\tau$. Its stationary probability is $dP_*=(\lambda G(0))^{-1}dP$. Indeed for fixed $u$ the translation $x\mapsto x'$ defined by $\tau(x')=\tau(x)+u$ preserves $dx/G(x)$ and has bounded displacement. Integrate a bounded observable in that measure over $[0,L]$, shift by $u$, take expectations and divide by $L$. The endpoint error tends to zero, proving invariance. Write $G_u=G(\tau^{-1}(u))$. The kernel $K$ is the product of $W(x)W(t)$ and a fixed function of $\tau(x)-\tau(t)$, with $W=G^r$. In a cycle of $j+1$ factors change all $j$ integration variables to this coordinate. Each vertex acquires the power $G^N$, including the vertex at zero by the change of probability. Thus
\[
 C_j=\lambda D_j\int \mathbb E_*\!\left[\prod_{\ell=0}^j G_{u_\ell}^{N}\right]dP_j(u_1,\ldots,u_j),\qquad u_0=0,
\]
where $P_j$ has the strictly positive cycle product for constant $G=1$ divided by its integral $D_j$. Finiteness follows by the exponential conjugation in VII.4.18. Hölder bounds the expectation by $\mathbb E_* G^{p+1}=\mathbb E G^p/\lambda$. Jensen bounds it below by $\exp((p+1)\mathbb E_*\log G)$. Since $P_j$ has full support and all sample paths are continuous and bounded, equality in the lower estimate would force the product to be deterministic for every tuple, in particular for all $u_\ell=0$. Thus $G$ is constant. Equality in the upper estimate for $j\ge1$ forces equality of the identically distributed factors at every tuple, so $G$ is constant along each orbit and then by ergodicity. Theorem VII.4.17 identifies the resulting constant potential.

The geometric lower bound need not recover the stronger slope estimate of VII.4.17 at $j=0$. In fact convexity of $t\log t$ gives $\mathbb E_*\log G\le-\log\lambda$. Replacing the geometric mean by $1/\lambda$ in the lower bound would require another argument.

The coefficient comparison is in this note only. The weighted resolvent argument and these estimates await independent review. Priority is open.

## A sharp lower bound for the first correction

For $j=1$ the stronger bound does hold:
\[
 C_1\ \ge\ \lambda D_1 (\mathbb E_* G^N)^2
     =D_1(\mathbb E G^m)^2/\lambda
     \ \ge\ D_1\lambda^{1-2N}.
\]
The last inequality is strict for nonconstant $Q$ by Jensen applied to $G$ under $P_*$, where $\mathbb E_*G=1/\lambda$. Thus among gapped potentials with the same $\gamma_S$ the constant minimizes the magnitude of the first correction.

In the time coordinate the density of $P_1$ is proportional to
$k(t)=B(e^{-|t|})(1-B(e^{-|t|}))$. We show that $k$ has nonnegative Fourier transform. Write $b_p=-a_{r+p}/a_r$ and $f(t)=\sum_{p=1}^r p b_p e^{-p|t|}$. In the convention $\widehat f(\xi)=\int e^{-it\xi} f(t)\,dt$,
\[
 \widehat f(\xi)=\sum_{p=1}^r\frac{2p^2 b_p}{p^2+\xi^2}
 =\prod_{p=1}^r\frac{p^2}{p^2+\xi^2}.
\]
For the last equality match the partial fractions in $\xi^2$ at each pole. In particular $\widehat f$ is positive, even and strictly decreasing on the positive axis. For $t>0$,
\[
 -k'(t)=2f(t)\int_0^t f(v)\,dv,\qquad
 \int_0^t f(v)\,dv=\frac1\pi\int_0^\infty\widehat f(u)\frac{\sin(ut)}u\,du.
\]
Integration by parts and the sine product identity give for $\xi>0$
\[
 \widehat k(\xi)=\frac1{\pi\xi}\int_0^\infty
 \frac{\widehat f(u)}u\,[\widehat f(\xi-u)-\widehat f(\xi+u)]\,du>0 .
\]
The interchange is justified by $|\sin(ut)|/u\le t$ and exponential decay in $t$. Consequently the covariance of the stationary observable $G^N$ integrated against $k$ is nonnegative. Indeed integrate the quadratic form of convolution by $k$ on the centered path restricted to $[0,T]$, take expectations and divide by $T$. Plancherel gives nonnegativity, and dominated convergence removes the factor $(1-|t|/T)_+$. Apply this in the cycle formula for $j=1$.

The [symbolic check](../spectral/checks/check_slope_expansion.py) verifies the product identity through $r=7$. No analogous higher-cycle correlation inequality is assumed.
