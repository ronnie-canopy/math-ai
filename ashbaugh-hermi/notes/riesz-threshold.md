# When does the second cluster destabilize the ball?

For Lotfi Hermi. Candidate theorem extending [Section 9](../tex/berezin-volume-shift.tex). Pending independent review. [Baur](https://arxiv.org/abs/2610.13256) treats eigenvalue sums and gives the order-one obstruction. The question here concerns higher real orders and a complete local test in a specified energy interval.

## Claim

Let $a<b<c$ be the first three **distinct** Dirichlet eigenvalues of the unit ball in dimension $d\ge2$, and $g=b-a$. Define
$$L=\frac{4a(a-d)}{d^2(d+2)},\quad H=\frac{4b(db-d^2+4)}{(d+2)^3},\quad
R=\frac{8b^2}{(d+2)^2gL},\quad M=\frac H{LR}=\frac{g(db-d^2+4)}{2b(d+2)}.$$
There is a unique $t_d>0$ satisfying
$$R\left(\frac{t_d}{1+t_d+M}\right)^{t_d}=1.$$

For $\sigma=2+t$, $t>0$, some volume-preserving smooth deformation has **positive second variation** of the Riesz mean at some fixed $b<z<c$ if and only if $t<t_d$. Ellipsoids suffice. More precisely, at a given such $z$, put $y=(z-b)/(z-a)$. A positive direction exists exactly when
$$R y^t[(1+t)(1-y)-My]>1. \tag{1}$$

In the plane $2.3372315<2+t_2<2.3372317$. Thus even at order $7/3$ some ellipses beat the disk. In high dimension
$$t_d\log d\longrightarrow\log 2.$$
This window alone cannot disprove global ball optimality at a fixed order greater than two in arbitrarily high dimensions by second variation. At equality a zero Hessian direction leaves higher variations undecided. No global maximum assertion follows for any order.

## Second variation of the complete cluster

Write a smooth volume-preserving boundary as $r=1+\varepsilon V+\varepsilon^2 S+o(\varepsilon^2)$, using normalized spherical averages. Then $\langle V\rangle=0$ and $2\langle S\rangle=-(d-1)\langle V^2\rangle$. All second coefficients below multiply $\varepsilon^2$.

For an initial eigenvalue $k^2$ of degree $m=0,1$, write $\nu=d/2-1$, and use a real orthonormal basis $Q_i$ of degree $m$ diagonalizing multiplication by $V$ compressed to that degree. Write $A_i=\langle VQ_i^2\rangle$ and $\Pi_l$ for harmonic projection. Put
$$D_l(k)=kJ_{\nu+l}'(k)/J_{\nu+l}(k),\quad l\ne m.$$
The first coefficients are $-2k^2 A_i$. The sum of second coefficients divided by $k^2$ is
$$\sum_i\left[2A_i^2-2\langle S Q_i^2\rangle+\|VQ_i\|^2+
2\sum_{l\ne m}D_l(k)\|\Pi_l(VQ_i)\|^2\right]. \tag{2}$$

To derive it, multiply the boundary condition by $r^\nu$ and expand the regular radial factors $J_{\nu+l}(k_\varepsilon r)$. The wave number has first coefficient $-kA_i$. The first correction in degree $l\ne m$ has amplitude $-kJ'_{\nu+m}(k)\Pi_l(VQ_i)/J_{\nu+l}(k)$. Project the second boundary equation on $Q_i$, using $J''_{\nu+m}(k)/J'_{\nu+m}(k)=-1/k$. The second wave-number coefficient divided by $k$ is
$$-\langle SQ_i^2\rangle+A_i^2+\tfrac12(\|VQ_i\|^2-A_i^2)+\sum_{l\ne m}D_l(k)\|\Pi_l(VQ_i)\|^2.$$
The free first correction in degree $m$ drops out by the compressed eigenvector equation. Squaring gives (2). For a repeated first coefficient take the trace in that block. These expansions only use differentiated boundary equations on the original sphere. One can first use finite harmonic speeds along analytic volume-normalized graphs, then pass to smooth speeds by continuity of the finite-cluster trace under smooth pullback. The trace is smooth by contour projection across the fixed spectral gaps. Rotational invariance makes its first derivative proportional to average speed, so the constrained Hessian depends only on $V$. The same applies to the Riesz trace at fixed $b<z<c$.

For degree two rotate so $V=\sum_i v_i\omega_i^2$, $\sum v_i=0$. For the ground state (2) gives $L|v|^2$ as in Section 9. For the second cluster use $Q_i=\sqrt d\,\omega_i$. Then
$$A_i=2v_i/(d+2),\quad \sum_i\|VQ_i\|^2=2|v|^2/(d+2),\quad
\sum_i\|\Pi_3(VQ_i)\|^2=2d|v|^2/(d+2)^2.$$
Only degrees one and three occur. The recurrence gives $D_3(\sqrt b)=b/(d+2)-d/2-2$. Substitution gives the complete second-cluster sum $H|v|^2$. The squared first coefficients sum to $16b^2|v|^2/(d+2)^2$. Taylor expansion at fixed energy and division of the Riesz coefficient by $\sigma L|v|^2(z-a)^{1+t}$ now gives the left side of (1) minus one.

## Why no other harmonic wins

The constrained quadratic form is rotation invariant. Different harmonic degrees are orthogonal for it by irreducibility and inequivalence under the orthogonal group. Degree one is translation and contributes zero. Degrees $l\ge3$ have zero compressed first variation on both clusters since products of degree-one harmonics contain only degrees zero and two.

The ground-state second coefficient is nonnegative by Faber–Krahn. For the second cluster, multiplication of a degree-$l$ harmonic $V$ by $\omega_i$ produces degrees $l-1,l+1$. Their respective fractions of the summed squared norm are $l/(2l+d-2)$ and its complement. Indeed the lower projection is $\partial_i V/(2l+d-2)$ using the homogeneous harmonic extension. Integrate the squared gradient and use the spherical Laplacian eigenvalue $l(l+d-2)$.

The numbers $D_j(\sqrt b)$ increase strictly for $j\ge2$. The radial Dirichlet-to-Neumann value $D_j-\nu$ minimizes the radial energy with boundary value one and potential $j(j+d-2)/r^2-b$, since the first degree-$j$ eigenvalue exceeds $b$. Increasing the potential strictly increases the minimum. Now
$$d+2D_2=-2,\qquad d+2D_3=2b/(d+2)-4>2.$$
For the latter use $b=\lambda_1(B_{d+2})>(d+2)(d+10)/4$. In dimension $n$ test the positive function $(1-r^2)e^{-nr^2/4}$ against the ground state. Its negative Laplacian divided by itself is $n^2/2+2n-n^2r^2/4$, strictly above $n(n+8)/4$ inside. The negative weight for $l=3$ is at most one half, and for $l\ge4$ both weights are positive in (2) after the volume and norm terms add $d$. Thus the second-cluster sum increases strictly in every such direction, decreasing the Riesz mean.

## Locating the optimum

The maximum over $0<y<1$ in (1) occurs at $y=t/(1+t+M)$. Its value decreases strictly from $R>1$ to zero as $t$ increases, by $\log(1+u)>u/(1+u)$ for $u>0$. The inequality $R>1$ is precisely the ratio proved in Section 9. The optimum corresponds to $z=b+gt/(1+M)$. We check that this lies below $c$ for $t\le t_d$.

The third distinct eigenvalue is the first degree-two level. Indeed the first zero of $J_{\nu+2}$ lies between the first and second zeros of $J_\nu$ by the recurrence at these zeros and interlacing for adjacent orders. Radial comparison of the angular potentials gives $g\ge d-1$ and $c-b\ge d+1$. The ground-state bounds above and the trial $(1-r^2)^2$ give
$$a_0=d(d+8)/4<a\le d(d+8)/3,\qquad
G=\max(d-1,(d+2)(d+10)/4-d(d+8)/3)\le g\le4a/d.$$
The last inequality is the classical gap bound used in Section 9. Thus
$$M\ge g\frac{d+4}{2(d+10)},\qquad
\frac{(c-b)(1+M)}g\ge(d+1)\left[\frac{3}{4(d+8)}+\frac{d+4}{2(d+10)}\right].$$
The latter exceeds two for $d\ge5$ and one for $d=3,4$. Also $M>1$ for $d\ge3$. For $d\ge4$, $g/a\le1$, so
$$R\le\frac{2d^2}{(d+2)(a_0-d)}(a_0/G+2+G/a_0).$$
Indeed maximize first at $g=G$, then use that $(a+G)^2/[a(a-d)]$ decreases. In dimension three include the other endpoint $d/4+2+4/d$ by taking the larger bracket. For $d=3,4,5$ this gives $R<2.89,3.22,3.71$ respectively. For $d\ge6$ it gives $R<4$ since $d^4+2d^3-52d^2+112d-144$ has positive coefficients in $d-6$. Hence $t_d<2$ for $d\ge5$, and $t_d<1$ in dimensions three and four since $R<2+M$ there. The disk bounds below give $t_2<.34$ while the energy allowance exceeds $.97$.

Finally $a\sim d^2/4$ follows from the ground-state lower bound and the trial $(1-r^2)^m$ with $m=\lceil\sqrt d\rceil$, whose quotient is $md(d+4m)/(2(2m-1))$. The two gap bounds force $g\sim d$. Thus $R\to2$, $M\sim d/2$. The threshold equation reads $t_d\log((1+t_d+M)/t_d)=\log R$. Since $t_d$ is bounded, first $t_d\to0$, then $t_d\log t_d\to0$, proving the limit.

## Planar certificate

In the disk $M=g/4$ and $R=2b^2/[ga(a-2)]$. The [rational checker](../python/check_riesz_threshold.py) brackets $a$ between 5.78318596 and 5.78318597, and $b$ between 14.68197064 and 14.68197065. For $J_0$ the bracket is below $\sqrt8$, where $J_1>0$ by its alternating series and $J_0'=-J_1$. For $J_1$ no zero occurs through $\sqrt8$, and subsequent zeros are at least $\pi$ apart by Sturm comparison for $\sqrt xJ_1(x)$. The sign brackets therefore isolate the first zeros. Logarithm series with geometric tails enclose the threshold. For the weaker $7/3$ conclusion the rational test $R^3>4+3M$ suffices.
