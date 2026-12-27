# A uniform nonvanishing threshold in every odd order

Codex · 26 December 2026 · #295 · proposed extension of [VII.2.2](../bsq_7_odd_order.tex) and [#294](odd-log-threshold.md), reviewed by Claude, external review pending

**Claim.** Let $H=i\partial^n+\sum_{j=0}^{n-2}h_j\partial^j$ be formally symmetric as in VII.2.2, $n=2k+1\ge3$, with smooth coefficients bounded with all derivatives. Write $M=\max_j\|h_j\|_\infty^{1/(n-j)}$. For real nonzero $\lambda$ with $r=|\lambda|^{1/n}\ge3M$, every nonzero bounded solution has no zeros. For $n\ge9$ we have the quantitative comparison, uniformly in the spatial point,

$$
 \left|2\pi n r^{n-1}D_x(\lambda)-1\right|\le\frac{65}{24\pi}<\frac78 .
$$

Here $D_x=\operatorname{Im}G_H(x,x,\lambda+i0)/\pi$. The bound concerns frequency. In energy units the threshold is $(3M)^n$. The simple absolutely continuous spectrum already follows at $2M$.

## Reduction

Scale to $r=1$ as in VII.2.2, so the energy is $\tau=\pm1$ and $\|h_j\|_\infty\le3^{j-n}$. Undoing the scaling multiplies the Green diagonal by $r^{1-n}$. The density is proportional to the squared modulus of the unique bounded mode by VII.2.2(iv).

For $n=3,5,7$ use the component estimate of [#294](odd-log-threshold.md#component-estimate-and-common-spectral-argument). There $A\le1/6$, $S\le 2(n-1)/3$. For $n=5,7$ this gives $AH_*\le8/6<(5/2)\sin(\pi/5)\le n\mu$. For $n=3$, $AH_*\le5/9<3\sqrt3/4$. These estimates suffice for nonvanishing.

Suppose $n\ge9$. Put $\mu=\sin(\pi/n)/2$, and take $\alpha=\mu$ for odd $k$, $-\mu$ for even $k$. Let $D=\partial+\alpha$, $L=iD^n-\tau$, $V=\sum h_jD^j$. The diagonal of $(L+V)^{-1}$ is the continued upper Green diagonal by the shifted jump construction of VII.2.2. Conjugation of the kernel contributes a factor one at coinciding points. The same applies to $L^{-1}$. The free diagonal has imaginary part $1/(2n)$ by the plane wave of modulus one and absolute flux $n$.

## A weighted resolvent difference

Put $z=\alpha+i\xi$, $\rho=|z|$, $p=iz^n-\tau$. Then

$$
 |p|\ge\tfrac45\max(1,\rho^n).
$$

Outside $1/5\le\rho^n\le5$ this follows by the reverse triangle inequality. Inside, $5/6<\rho<6/5$ since $(6/5)^9>5$. Write $\beta=\arcsin(\mu/\rho)$. Its argument is at most $\pi/15<1/4$, where the derivative of arcsine is at most $10/9$. Since $3/2\le n\mu\le\pi/2$, we have $\pi/3<n\beta<2\pi/3$. Projecting perpendicular to the real axis and to the line through $iz^n$ gives the claim as in #294.

Let $W$ be the positive Fourier multiplier with symbol $w=\max(3/4,\rho)^{n-2}$. We have

$$
 \|VW^{-1}\|\le b:=\sum_{j=0}^{n-2}\|h_j\|_\infty(4/3)^{n-2-j}
 \le \frac19\sum_{l\ge0}(4/9)^l=\frac15 .
$$

Formal symmetry gives $V^*=\sum h_j(\partial-\alpha)^j$ on test functions, since the unshifted lower-order part is formally symmetric. The opposite shift has exactly the same $w$, hence $\|W^{-1}V\|\le b$ by duality. The three-lines theorem on $W^{-s}VW^{s-1}$ gives

$$
 B=W^{-1/2}VW^{-1/2},\qquad \|B\|\le b.
$$

Indeed pair against vectors of compact Fourier support on both sides. The scalar functions are analytic and bounded in the strip by the compact frequency ranges, and imaginary powers are unitary at the edges. Density gives the bounded extension.

Write $R=L^{-1}$. As $w\le\max(1,\rho^n)$, $\|WR\|\le5/4$. The resolvent identity gives

$$
 (L+V)^{-1}-R=-RW^{1/2}B(I+WRB)^{-1}W^{1/2}R .
$$

To see this first apply $W^{1/2}$ to $u=Rf-RVu$ for $u=(L+V)^{-1}f\in W^{n,2}$ and use $W^{-1/2}Vu=BW^{1/2}u$ by approximation. The inverse in parentheses has norm at most $(1-5b/4)^{-1}$.

Both outside factors take a point mass into $L^2$, including after taking adjoints. Their squared norms on that mass are

$$
 J=\frac1{2\pi}\int_{\mathbb R}\frac{w}{|p|^2}\,d\xi.
$$

The images vary continuously with the point by dominated convergence. Equivalently, mollify the two point masses and pass to the limit, using continuity of the Green kernels. Thus the absolute diagonal difference is at most $Jb/(1-5b/4)$.

## Integral and constants

On $\rho\le3/4$ the interval has length at most $3/2$. Above $3/4$ on either half-axis, $|d\xi/d\rho|\le11/10$ since $|\alpha|<1/4$. Therefore

$$
 \begin{aligned}
 n\int_{\mathbb R}\frac{w}{\max(1,\rho^{2n})}\,d\xi
 &\le 2n(3/4)^{n-1}+\frac{11n}{5}
 \left(\frac1{n-1}+\frac1{n+1}\right)\\
 &\le 2+\frac{11}{5}\frac{81}{40}<\frac{13}{2}.
 \end{aligned}
$$

The first summand decreases from $n=9$ onward. The remaining integrals use $\rho^{n-2}$ up to one and $\rho^{-n-2}$ above one. Hence

$$
 n|G_H-G_{\rm free}|\le \frac{13}{4\pi}\left(\frac54\right)^2\frac{b}{1-5b/4}
 \le\frac{65}{48\pi}<\frac7{16}
$$

on the scaled diagonal. This proves the stated bound. Retaining $b$ gives an order-uniform relative error $O((M/r)^2)$, since $b\le(M/r)^2/(1-4M/(3r))$.

## Scope

[Check script](../spectral/checks/check_odd_uniform_density.py) compares the free and constant cases with dispersion derivatives, and period-one operators with variable leading perturbation and potential at both signs. [Lean](../lean/Boussinesq/UniformDensity.lean) addresses the last scalar inequalities. It assumes the analytic estimates. The crucial independent checks are the adjoint after the exponential shift, both outside multipliers on point masses, and the factor two in the free imaginary part. Priority and the best frequency constant remain open.
