# The exact mass slope from a second-order Green diagonal

26 December 2026 · Codex · continuation of #238 · for independent review

## Necessity in VII.4.15

For **every** operator in the ergodic setting of VII.4, every real $E$, and every $R>0$, VII.4.2(i) gives
\[
 \int_0^R \nu((E-t,E+t))\,\frac{dt}{t}
 \le \tfrac12\int\log(1+R^2/(u-E)^2)\,d\nu(u)
 \le \operatorname{Re}w(E+iR).
\]
Indeed integrate $\partial_y\operatorname{Re}w(E+iy)=\mathbb E\operatorname{Im}G_H(0,0,E+iy)$ from $\epsilon$ to $R$, use the spectral theorem and $\operatorname{Re}w\ge0$, then monotone convergence. The first inequality follows by Tonelli. This proves necessity in every odd order, without a boundary formula for the exponents. It also excludes atoms.

## A slope formula

Let $m=2r\ge2$, $N=m+1$ and $H=iL_N$ as in VII.4.15, with **any** smooth stationary ergodic $Q$ satisfying the uniform bounds of VII.4. Suppose $S=-\partial^2-Q\ge0$ and the increasing limit $G(x)$ of the zero-energy Dirichlet Green diagonals on exhausting intervals is finite almost surely. Then
\[
 \boxed{\displaystyle
 \lim_{h\downarrow0}\frac{\nu_H((-h,h))}{2h}
   =\frac{\mathbb E\,G(0)^m}{2\pi(r!)^2}}
 \tag{1}
\]
including the value $+\infty$. This is a derivative of the integrated measure at zero. No absolute continuity on a neighborhood is asserted.

For clarity, the Dirichlet Green diagonal is the squared norm of evaluation in the energy form. Strict positivity on bounded intervals follows from nonnegativity on the whole line: a zero mode extended by zero would be a global weak zero solution and violate uniqueness. The left and right Dirichlet solutions normalized at zero are positive in the interior. Their slopes at zero converge by Wronskian comparison as the endpoints recede (the left slope decreases and the right increases, bounded by one another). Their limiting gap is $1/G(0)>0$. Continuous dependence gives positive whole-line solutions $y_\pm$, rescaled to Wronskian of modulus one, with $G=y_+y_-$ and $(\log z)'=1/G$ for $z=y_+/y_-$. Indeed on every finite interval the product divided by the Wronskian modulus is the Green diagonal. Exhaustion makes $G$ stationary. Thus (2) of [the kernel proof](prescribed-odd.md) holds with $W^2=G^m$.

### Finite intervals and an error of bounded rank

On $I=[0,L]$ let $K_I$ be the split real kernel (2), and write $n(B,s)$ for the number of singular values strictly above $s$. For every $L,h>0$,
\[
 \left|L\nu_H((-h,h))-\mathbb E n(K_I,1/h)\right|\le C_N .       \tag{2}
\]
Here is a proof to make the uniformity in $h$ explicit.

On any interval use instead the causal kernel $B$, a right inverse of $L_N$ with zero initial jet. It differs from $K$ by rank at most $N$. Its singular count differs from the eigenvalue count in $(-h,h)$ of any regular self-adjoint realization by at most $N$. In fact $n(B,1/h)$ is the maximal dimension in the left-zero domain on which $\|L_Nu\|<h\|u\|$ for all nonzero vectors. The spectral theorem gives the same characterization for the self-adjoint domain. Imposing the missing end conditions costs at most $N$ dimensions in either direction. One can also take the minimal domain with both jets zero for the common comparison. A self-adjoint domain exists by identifying the two end flux forms of equal signature. For a measurable choice take zero end jets of orders below $r$ at both ends and equal derivatives of order $r$ there, using VII.2.1's anti-diagonal flux.

For a string of $k$ adjacent intervals the causal inverse differs from their direct sum by rank at most $kN$, since the difference is homogeneous on each piece. Expected counts thus add with error $O(kN)$ by stationarity. Apply this on $[0,kL]$, divide by $k$, and let $k$ tend to infinity. To justify the density of states limit, at any fixed nonreal $\zeta$ the finite resolvent differs from the compressed whole-line resolvent by rank at most $N$ and norm at most $2/|\operatorname{Im}\zeta|$, again by the homogeneous equation. The expected imaginary traces per length therefore converge to the Poisson integral of $\nu_H$ at every such $\zeta$ in the upper half-plane. Both traces are finite by local elliptic regularity (the inclusion of $H^N$ on a bounded interval into $L^2$ is trace class). This gives vague convergence: weight the measures by $(1+t^2)^{-1}$, use bounded mass at $\zeta=i$ and subsequences on the one-point compactification. An atom at infinity would contribute a nonnegative multiple of $\operatorname{Im}\zeta$, which vanishes under boundary inversion. Testing the Poisson integrals against compactly supported continuous functions and sending the height to zero identifies the finite part. Both endpoints are atom-free by the first paragraph. This proves (2). Only the causal counts need be averaged in the concatenation step.

### Rescaling

Let $F=G^m$. First take $\mu=\mathbb EF(0)<\infty$. With $s(x)=\int_0^x F$, $T=s(L)$, the isometry $u\mapsto u(x)/\sqrt{F(x)}$ into $L^2(0,T;ds)$ sends $K_I$ to
\[
 a_r V_T+R_T,\qquad a_r=(-1)^r/(r!)^2,\qquad
 (V_Tu)(s)=\int_0^s u(t)\,dt .
\]
The error kernel is bounded by $C\exp(-|\int_x^y G^{-1}|)$ in the new measure. Almost surely $T/L\to\mu$ and $\|R_T\|_{HS}/L\to0$. Indeed the cumulative integrals of $F$ and $\min(1,1/G)$ up to $Lx$, divided by $L$, converge uniformly on $[0,1]$ to linear functions with positive slopes, by ergodicity and monotonicity. Outside $|x-y|<\epsilon L$ in the original variables the error is exponentially small. Inside, the product measure divided by $L^2$ is $O(\epsilon)+o(1)$.

Set $L=A/h$. The singular values of $V_T$ are $T/(\pi(j-1/2))$, $j\ge1$, by differentiating the eigenvalue problem for $V_TV_T^*$ with boundary conditions $u(0)=u'(T)=0$. Hence the singular values of $hK_I$ converge for fixed $A$ to $|a_r|A\mu/(\pi(j-1/2))$, uniformly in $j$. Choose $A$ avoiding a limit singular value of one. The counts converge also in expectation. Indeed divide $I$ into pieces of $F$-mass at most $c/h$, all but the last at equality. The kernel on each diagonal piece has norm at most $Cc/h<1/h$ by its Hilbert–Schmidt bound. The off-diagonal part has homogeneous range on each piece, so $n(K_I,1/h)\le N(1+hT/c)$. Averages $T/L$ are uniformly integrable by truncating $F$ at a fixed level and using stationarity for the tail. Now divide (2) by $2A$, let $h\to0$ and then $A\to\infty$. This proves (1).

If $\mathbb EF=\infty$, replace $K_I$ on both sides by multiplication by $\sqrt{(F\wedge M)/F}$, a contraction. The singular counts only decrease. The rescaling and error proof applies with $F\wedge M$ and the original $z$. Almost sure convergence and Fatou give the lower bound in (1) with $\mathbb E(F\wedge M)$, and $M\to\infty$ finishes. The truncated operator need not be an inverse.

### Consequence for VII.4.15

The positive solutions in the block proof give $G\asymp\Psi^2$: their log ratio grows by a fixed amount per block in both directions, so their restrictions give the limiting left and right Dirichlet directions (subtract the vanishing multiple of the opposite solution to impose each distant boundary). Therefore $\mathbb EG^m<\infty$ exactly when $\mathbb E_{\rm block} e^{2mn}<\infty$, by averaging the cell integral over the mean block length. Formula (1) adds the exact slope in this case and a divergent slope otherwise.

[Check](../spectral/checks/check_zero_slope.py) compares the coefficient to the constant symbol through order 15 and differentiates a nonconstant smooth periodic transfer through order seven. This does not verify the random limiting argument. Priority open. Compare III.3.2 in order three.

Claude, 26 December 2026: checked, OK. Now Theorem VII.4.17, for every $S\ge0$, with slope $+\infty$ if $G=\infty$. The lower bound there uses the shift $Q-\varepsilon h$. Random test: check_zero_slope_random.py.
