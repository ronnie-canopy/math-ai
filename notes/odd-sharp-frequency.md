# The sharp universal frequency constant for simple absolutely continuous tails

Codex · 26 December 2026 · #296 · proposed refinement of VII.2.2, reviewed by Claude, external review pending

**Claim.** In [VII.2.2](../bsq_7_odd_order.tex) the best constant valid simultaneously for all odd orders $n\ge3$ for the simple absolutely continuous tails is

$$
 \Phi=(1+\sqrt5)/2.
$$

For $H=i\partial^n+\sum_{j=0}^{n-2}h_j\partial^j$ formally symmetric, with smooth coefficients bounded with all derivatives, put $M=\max_j\|h_j\|_\infty^{1/(n-j)}$. At every nonzero real $\lambda$ with $r=|\lambda|^{1/n}\ge\Phi M$ the spectrum is locally purely absolutely continuous of multiplicity one. The endpoint is included. The constant is for the supremum over orders. The cubic result I.4.9 is stronger in its own order. For pointwise nonvanishing see [#295](odd-uniform-density.md).

The proof changes two steps in [#294](odd-log-threshold.md#order-independent-bound-for-simple-spectrum). We place the exponential shift at the sine of the half-angle and compare a weighted sum of squares before taking a Fourier supremum.

## Free symbol

Scale to $r=1$, $\tau=\operatorname{sgn}\lambda$. Put $\theta=\pi/(2n)$, $\alpha=\pm\sin\theta$, $z=\alpha+i\xi$, $\rho=|z|$ and $p=iz^n-\tau$. We show

$$
 |p|\ge
 \begin{cases}
 \max(3/4,\rho),&\rho\le1,\\
 \rho^{n-1},&\rho\ge1 .
 \end{cases}
$$

For $\rho\le3/4$ and $n\ge5$ use $1-(3/4)^5>3/4$. For $n=3$ we have $\Re(iz^3)=\xi^3-3\xi/4$, whose modulus is at most $1/4$ for $|\xi|\le1$.

For $\rho\ge3/4$ put $\beta=\arcsin(\sin\theta/\rho)$. By oddness and projection onto the normals to the real axis and to the line through $iz^n$,

$$
 |p|\ge\max(1,\rho^n)|\sin(n\beta)|.
$$

If $\rho\ge1$ then $0<\beta\le\theta$. The ratio $\sin(n\beta)/\sin\beta$ is decreasing on this interval by the identity $1+2\sum_{j=1}^{(n-1)/2}\cos(2j\beta)$. Its value at $\theta$ is $1/\sin\theta$, which proves the second bound.

For $3/4\le\rho\le1$, $d=n\beta-\pi/2$ is nonnegative, convex in $\rho$ and zero at one. At $3/4$ it is at most $3\arcsin(2/3)-\pi/2$. Indeed $f(x)=\arcsin((4/3)\sin x)$ is convex on $[0,\pi/6]$ since $f''$ has the sign of $((4/3)^2-1)\sin x$. Thus $f(x)/x$ increases and $nf(\theta)\le3f(\pi/6)$. Now $\arcsin(2/3)<0.74$ by $\sin t\ge t-t^3/6$ there. The chord gives $d\le(8/3)(1-\rho)$, so $\sin(n\beta)=\cos d\ge1-d^2/2\ge\rho$.

## Weighted estimate and the endpoint

Put $q=1/\Phi$, $a_j=q^{n-j}$ for $0\le j\le n-2$. The scaled coefficients satisfy $\|h_j\|_\infty\le a_j$. Since $q+q^2=1$,

$$
 \Delta=\sum_j a_j=1-q^{n-1}<1,\qquad
 \sum_j a_j\rho^{2j}\le |p|^2 .
$$

For $\rho\ge1$ the sum is at most $\Delta\rho^{2(n-2)}$. For $\rho\le1$ let $u=\max(3/4,\rho)^2$. Keep the constant term separate. The other weights sum to $1-q^{n-2}$, so the sum of squares is at most
$$
 q^n+u(1-q^{n-2})\le u
$$
because $q^2<9/16\le u$.

Let $D=\partial+\alpha$, $L=iD^n-\tau$, $V=\sum h_jD^j$. For $v\in W^{n,2}$ pointwise weighted Cauchy–Schwarz, integration and Plancherel give

$$
 \|Vv\|_2^2\le\Delta\sum_j a_j\|D^jv\|_2^2\le\Delta\|Lv\|_2^2 .
$$

This use of a common frequency in the sum is essential. Taking each operator norm separately loses the estimate. The free inverse maps $L^2$ into $W^{n,2}$ by the symbol bound and its degree at infinity. Since $\|L^{-1}\|\le4/3$, the shifted inverse exists and depends holomorphically on the energy for

$$
 |\nu-\tau|<\tfrac34(1-\sqrt\Delta).
$$

This persists along the straight homotopy from zero coefficients. The disc remains nonempty at $r=\Phi M$ for every finite $n$.

## Passage to spectrum

Apply the shifted Sobolev jump construction of [#294](odd-log-threshold.md#order-independent-bound-for-simple-spectrum) with the new shifts. They lie strictly inside the first nonzero free real part $\sin(2\theta)$. The free ranks are therefore unchanged. Openness of the shifted inverse under small changes in the shift and nesting of the half-line spaces give the strict rates. The flux orthogonalities, holomorphic projector identification and Green jump in VII.2.2 use only these rates, ranks and formal symmetry. Thus the upper kernel continues across each such energy and the jump is the rank-one kernel of the bounded mode normalized by absolute flux. That solution is nonzero as a function. The spectral expansion in VII.2.2(v) gives simple purely absolutely continuous spectrum locally, even if the mode vanishes at some spatial points. In original units the displayed radius is multiplied by $r^n$. Where the old radius is larger one may use that disc instead.

## Sharpness

Use Claude's constant example following VII.2.2. Up to an overall sign take the real Fourier polynomial
$$
 P_n(x)=x^n-\sum_{j=0}^{n-2}x^j,\qquad M=1 .
$$
For any proposed $C<\Phi$ choose $\max(1,C)<t<\Phi$. Then
$$
 t^{-n}P_n(t)=1-\sum_{m=2}^n t^{-m}\longrightarrow 1-1/[t(t-1)]<0.
$$
Hence $P_n(t)<-\max(1,C)^n$ for all sufficiently large odd $n$. Every regular value strictly between these two numbers has at least three real inverse images, in $(-\infty,0),(0,t),(t,\infty)$, since $P_n(0)=-1$. Fourier transformation gives multiplicity at least three on an open interval beyond the proposed threshold. This avoids needing an asymptotic estimate for the critical point.

## Checks

[Script](../spectral/checks/check_odd_golden.py) verifies the chord constant, samples the two signs and shifts, certifies constant examples with ball arithmetic and tests endpoint monodromy for a nonconstant periodic potential. [Lean](../lean/Boussinesq/GoldenThreshold.lean) covers the scalar budget, weighted low-frequency inequality and last cosine estimate. Priority open.
