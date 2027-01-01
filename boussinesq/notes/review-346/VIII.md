# VIII · Third-order factorial bound and free asymptotics at every fixed rank

Use $T,B,V,F,d,R,\eta,\lambda_i$ of [#345](../review-345/VIII.md) for [the collision proposition](../../tex/bsq_8_one_channel.tex). With $C$ bounding the norm of the homogeneous modified jet matrix, one has
\[
 \sum_{i>3m}\lambda_i\le
 \frac{d^{2m}e^{2CR}R^{6m}}{((3m-1)!)^2(6m-1)(6m)},\qquad
 \sum_{i>3m+1}\lambda_i\le
 \eta\,\frac{d^{2m}e^{2CR}R^{6m}}{((3m)!)^2}.
\]

**Proof.** The scalar forcing kernel takes the last coordinate to the first, up to a unit scalar. In the ordered series for propagation the terms of degree zero and one vanish in this entry. Since $e_1^t A(x)=e_2^t$ and $A(y)e_3=e_2$, every product of $l\ge2$ matrices has this entry bounded by $C^{l-2}$. Summing gives $|K(x,y)|\le t^2e^{Ct}/2$ for $t=x-y$. Beta integration gives
$|K_{V^m}|\le e^{Ct}t^{3m-1}/(3m-1)!$.
Integrating its square or applying the row and column integral test to the remainder $V^mTB^m$ gives the two claims exactly as in #345.

**Free example.** For $i\partial^3$, $J=[-h^3,h^3]$, fixed $R$ and every fixed integer $l\ge0$,
\[
 \lambda_{l+1}\sim\frac{h^{2l+1}}{2\pi(l!)^2}
 \prod_{L\in\{R,2\}_{\rm list}}
 \frac{L^{2l+1}}{(2l+1)\binom{2l}{l}^{2}}
 \quad(h\downarrow0).
\]
Take both factors also when $R=2$. This gives $\lambda_2\sim h^3 R^3/(36\pi)$.

Indeed restriction after Fourier scaling has kernel $\sqrt{h/(2\pi)}e^{ihxu}$ on $I\times[-1,1]$. Remove the prefactor. The Taylor series is an absolutely norm-convergent sum of rank-one operators with factors $x^k,u^k$ and coefficient $(ih)^k/k!$. Its $j$th exterior power sums over increasing lists of $j$ distinct degrees by multilinearity, with the two wedges as factors. Absolute convergence follows by bounding each wedge by the product of norms. The unique least total degree uses $0,\ldots,j-1$, so its nonzero rank-one norm gives the leading constant. By orthogonalization each wedge norm is the product of the monic orthogonal polynomial norms. On an interval of length $L$ their squares are the displayed factors by scaling Legendre polynomials. Divide consecutive exterior norms, which are products of the largest singular values, restore the prefactor and square. This calculation gives no uniformity as $l$ grows.

## Sharp large-rank exponent

For fixed $R$ and fixed positive window width, the first tail bound with $m=\lfloor(n-1)/3\rfloor$ gives
\[
 \log\lambda_n\le -2n\log n+O(n)
\]
with $\log 0=-\infty$. The leading constant **two is best possible**, already on a fixed free window. This assertion requires a separate lower bound since the preceding fixed-rank expansion is not uniform.

Rescale the free transform to $[-1,1]$ on both sides and ignore a fixed positive prefactor. Its kernel is $e^{icxu}$ with $c=hR/2>0$ after translation and unitary modulation. For any polynomial $p$ of degree at most $k$ the sum of the absolute monomial coefficients is bounded by $C^{k+1}\|p\|_2$. Indeed the Legendre recurrence bounds the coefficient sum of the ordinary Legendre polynomial of degree $j$ by $3^j$ by induction. Normalization costs only $\sqrt{j+1/2}$ and Cauchy–Schwarz finishes the estimate.

Take any unit polynomial $f$ of degree below $n$. Since $\int\bar f f=1$, at least one moment $\int u^j f(u)\,du$, $0\le j<n$, has modulus at least $C^{-n}$. The Taylor polynomial in $x$ through degree $2n$ of its transform therefore has a coefficient of modulus at least $C^{-n}\min(1,c)^n/n!$. By the same polynomial inequality its norm is at least $C_c^{-n}/n!$ for a fixed enlarged constant. The discarded tail has norm at most $2e^c c^{2n+1}/(2n+1)!$, uniformly in $f$, hence less than half the lower bound for large $n$. Apply the singular-value min–max principle on this $n$-dimensional input space and square. Stirling gives the reverse inequality up to $O_c(n)$ in the logarithm. This proves optimality of the exponent in the universal bound, without assuming a prolate eigenvalue formula.
