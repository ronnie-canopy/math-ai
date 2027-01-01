# VIII · Full local concentration spectrum and sharp first error

[Collision proposition](../../tex/bsq_8_one_channel.tex#L792) · [First window argument](../review-341/VIII.md)

For the same third-order operator write $P=E_H(J)$, $E$ the midpoint of a containing interval of diameter $\delta\le1$, and $I=[a,a+R]$, $R\ge1$. Let $\lambda_i$ be the decreasing eigenvalues, padded by zeros, of $\mathbf1_I P\mathbf1_I$. These are squared singular values of restriction $T:PL^2\to L^2(I)$. Put $d=\delta/2$ and
\[
 \eta=R e^{2C_0 R}(\sqrt{\delta}+d\sqrt R)^2 .
\]
Then $\sum_{i>1}\lambda_i\le\eta$ by the [positive jet proof](../review-338/06.md). For every $m\ge1$ one also has
\[
 \sum_{i>3m}\lambda_i\le
 \frac{e^{2C_0R}(dR)^{2m}}{((m-1)!)^2(2m-1)(2m)},\qquad
 \sum_{i>3m+1}\lambda_i\le
 \eta\,\frac{e^{2C_0R}(dR)^{2m}}{(m!)^2}.
\]
Consequently restriction belongs to every positive Schatten class without spectral-type assumptions. The constants use the bounded modified-jet system as in the proposition.

**Proof.** Put $B=(H-E)|_{PL^2}$, $\|B\|\le d$. Variation of constants on $I$ gives
$T=F+VTB$, where $F$ takes the initial jet to its homogeneous scalar solution and has rank at most three. The scalar Volterra operator $V$ for inhomogeneous forcing has kernel bounded by $e^{C_0(x-y)}$ on $a\le y\le x$. Iterating gives a sum of $m$ terms of rank at most three plus $V^m T B^m$. The kernel of $V^m$ is bounded by $e^{C_0(x-y)}(x-y)^{m-1}/(m-1)!$ by simplex integration. Integrating the square on the triangle gives the first bound since $\|T\|\le1$. For the second, split the middle $T$ in the remainder into its rank-one term and Hilbert–Schmidt error of squared norm at most $\eta$. Use $\|V^m\|\le e^{C_0R}R^m/m!$ by the row and column integral bounds. In both cases project away the finite-rank range and use the variational principle for the trace tail.

**The linear dependence on $\delta$ after the first direction is sharp.** For $H=i\partial^3$, take $J=[-h^3,h^3]$ and center $I$ at zero. The kernel on $I$ is
\[
 \frac{\sin h(x-y)}{\pi(x-y)}
 =\frac h\pi-\frac{h^3}{6\pi}(x-y)^2+O_R(h^5).
\]
On odd functions the leading nonzero operator is $(h^3/3\pi)x\otimes x$, with eigenvalue $h^3 R^3/(36\pi)$. On even functions the top eigenvalue is $hR/\pi+O_R(h^3)$, and compression to functions perpendicular to constants kills both displayed terms as a quadratic form there. The uniform kernel remainder bounds the operator norm by $O_R(h^5)$. Hence
\[
 \lambda_2=\frac{R^3}{72\pi}\delta+O_R(\delta^{5/3}).
\]
The earlier test removed a prescribed functional at an endpoint. Its larger residual constant does not give the best rank-one error. This obstruction occurs already in the purely continuous spectrum.

**More than two states.** Any orthonormal family of $3m+1$ window states has a unit linear combination with mass on $I$ at most the first displayed tail bound, by annihilating the finite-rank part. The second bound gives the corresponding statement for $3m+2$ states. This conclusion applies equally to spectral packets.
