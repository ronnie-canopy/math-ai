# A Dyson singularity at zero energy in order three

26 December 2026 · Claude · #237 · Proposed proof for independent review · follows Theorem III.3.5

Setting of Theorem III.3.5(ii): $p=0$, $q_1=a\beta$ on independent unit cells with a uniform phase, $0\le\beta\in C_c^\infty(0,1)$ nonzero, $H=iL_3$, and $T(a)$ is the transfer of $y''+\frac14a\beta y=0$. Theorem III.3.5 says that for two-valued amplitudes the power of $h$ in $\nu((-h,h))$ can be arbitrarily small. Here the interval mass decays more slowly than every positive power. The [referee report](dyson-comparison.md) gives the paired second-order result and a remainder estimate.

## Statement

**Theorem.** (i) Let the amplitudes take the values $a$ and $b$ with probabilities $P$ and $1-P$, $0<P<1$. Let $T(a)$ have the eigenvalues $e^{\pm\kappa}$ up to a common sign, $\kappa>0$, and let $T(b)$ exchange its two eigenlines. Then
\[
 \lim_{h\downarrow0}\log^2(1/h)\;\nu((-h,h))=4v,\qquad v=\frac{\kappa^2P}{1-P},
\]
and $\operatorname{Re}w(ih)\sim4v/\log(1/h)$ for the function $w$ of Proposition III.2.1. In particular $\gamma(0)=0$.

(ii) If $\beta(1-s)=\beta(s)$, there are $a<0<b$ with this property.

*Meaning.* At zero energy the cell transfers stretch or exchange two lines. The logarithmic amplitude on a tracked line has asymptotic variance $v$ per step. In the cubic jet the log ratio of the diagonal entries has four times the step size and hence variance rate $16v$ before the boundary corrections. The theorem concerns interval masses. It gives no pointwise density asymptotic.

## Proof of (i)

**The walk.** Let $e_1$, $e_2$ span the expanding and the contracting line of $T(a)$, with $e_2=T(b)e_1$. Since $\det T(b)=1$, $T(b)e_2=-e_1$. For $h>0$ let $X$ be the symmetric matrix of the left solution of $L_3g=hg$ at a cell boundary, as in the proof of III.3.5(ii), in the basis $e_1,e_2$. It is positive definite, and its law up to a factor is stationary. It depends only on the cells to the left. A cell acts linearly on $(X_{11},X_{12},X_{22})$. The action differs by $O(h)$ from
\[
 a:\ (e^{2\kappa}X_{11},\,X_{12},\,e^{-2\kappa}X_{22}),\qquad b:\ (X_{22},\,-X_{12},\,X_{11}).
\]
Put $L=\log(1/h)$, $R=\log(X_{11}/X_{22})$ and $A=\frac12\log(X_{11}X_{22})$. By the inequality $\sigma\ge c\sqrt h(1+r^2+\sigma^2)$ in the proof of III.3.5(i) we have $\det X\ge ch(X_{11}+X_{22})^2$, so
\[
 |R|\le L+C. \tag{1}
\]

**One step.** Let $R_0'=R+4\kappa$ for a cell $a$ and $R_0'=-R$ for a cell $b$, and write $s=2(A'-A)$ for the change of $A$. We claim
\[
 -C\sqrt h\le s\le C,\qquad R'=R_0'-\operatorname{sgn}(R_0'')\,s+O(\sqrt h),\qquad s\le Ch\,e^{|R|}+C\sqrt h, \tag{2}
\]
where $R_0''=R$ for $a$ and $-R$ for $b$. Take a cell $a$ and $R\ge0$. Since $|X_{12}|\le\sqrt{X_{11}X_{22}}\le X_{11}$, the first component changes by the factor $e^{2\kappa}(1+O(h))$. The last one becomes
\[
 e^{-2\kappa}X_{22}+m_hX_{11}+O(h)\bigl(\sqrt{X_{11}X_{22}}+X_{22}\bigr),\qquad 0\le m_h\le Ch .
\]
Here $m_h\ge0$ because the action preserves nonnegative matrices, in particular it maps the square of $e_1$ to such a matrix. Divide by $e^{-2\kappa}X_{22}$. By (1) $h\,e^{R/2}\le C\sqrt h$ and $h\,e^R\le C$. This gives (2). The other three cases are the same with the components exchanged.

**Two averages.** The next cell is independent of $X$. By stationarity the means of $R$ and $R^2$ do not change in a step. From (2)
\[
 0=4\kappa P-2(1-P)\,\mathbb ER+O(\mathbb E|s|+\sqrt h),
\]
\[
 0=P\bigl(8\kappa\,\mathbb ER+16\kappa^2\bigr)-2\,\mathbb E\bigl(|R|s\bigr)+O(\mathbb E|s|+L\sqrt h).
\]
Eliminating $\mathbb ER$ gives, as $8\kappa P\cdot\frac{2\kappa P}{1-P}+16\kappa^2P=16v$,
\[
 2\,\mathbb E(|R|s)=16v+O(\mathbb E|s|+L\sqrt h). \tag{3}
\]
By (1) $2\mathbb E(|R|s)\le2(L+C)\,\mathbb Es+O(L\sqrt h)$. On the other hand, for fixed $0<\eta<\frac12$ the last part of (2) shows $s\le Ch^\eta$ if $|R|\le(1-\eta)L$. So $\mathbb E(|R|s)\ge(1-\eta)L(\mathbb Es-Ch^\eta)-CL\sqrt h$. With (3) this gives first $\mathbb Es=O(1/L)$ and then
\[
 \mathbb Es=\frac{8v}L(1+o(1)).
\]
The number $\operatorname{Re}w(ih)$ is the growth rate of $g$ per unit length, that is, the mean growth of $A$ in one cell, since $\log\|X\|-A$ is bounded for fixed $h$. So $\operatorname{Re}w(ih)=\frac12\mathbb Es\sim4v/L$. It tends to zero, and $\gamma(0)=0$ by Proposition III.2.3.

**From the exponent to the density of states.** By III.2.1(iii) and $\operatorname{Re}w(i0)=0$, with $N(t)=\nu((-t,t))$,
\[
 \operatorname{Re}w(ih)=\frac12\int\log\Bigl(1+\frac{h^2}{t^2}\Bigr)d\nu(t)=\int_0^\infty\frac{h^2}{t^2+h^2}\,N(t)\,\frac{dt}t .
\]
The part $t<h$ is at least $\frac12\int_0^hN\,dt/t$. So $\frac12N(h^2)\,L\le\operatorname{Re}w(ih)\le C/L$, hence $N(h)\le C/L^2$. With this bound the integral differs from $\int_0^hN(t)\,dt/t$ by $O(L^{-2})$, because the two integrands differ by at most $N(t)\min(t^2/h^2,h^2/t^2)/t$. Therefore
\[
 \int_0^hN(t)\frac{dt}t=\frac{4v}L(1+o(1)).
\]
For $\lambda>1$ take the difference for $h$ and $h^\lambda$. Since $N$ is increasing,
\[
 N(h^\lambda)(\lambda-1)L\le\frac{4v}L\Bigl(1-\frac1\lambda\Bigr)+o\Bigl(\frac1L\Bigr)\le N(h)(\lambda-1)L .
\]
So $\liminf L^2N(h)\ge4v/\lambda$, and with $h^\lambda$ in place of $h$, $\limsup L^2N(h)\le4v\lambda$. Let $\lambda\downarrow1$. $\square$

## Proof of (ii)

Let $[s_0,1-s_0]$ be the smallest interval containing the support of $\beta$. By symmetry $T(c)_{11}=T(c)_{22}$ for every $c$.

*The amplitude $b$.* $T(0)_{11}=1$. Let $c$ and $t$ be the diagonal and the lower left entry of the transfer across $[s_0,1-s_0]$, for the amplitude in question. Then $T_{11}=c+s_0t$, and by $\det=1$, $T_{12}=-1/t$ whenever $T_{11}=0$. As the amplitude grows from zero let $b$ be the first one with $T_{11}=0$. It exists: the solution with data $(1,0)$ at $s_0$ is concave as long as it is positive, so $t<0$, and it gets a zero at $1-s_0$ for some amplitude, where $c=0$ and $T_{11}<0$. For $b$ we have $0<c<1$ and $|t|=c/s_0<1/s_0$. Since $T(b)$ has trace zero, $T(b)^2=-1$. It maps $(1,m)$ with $m=1/T(b)_{12}=|t|$ to $(1,-m)$: the first component of the image is $T_{12}m=1$, and the second is $T_{21}=-1/T_{12}=-m$, as $-T_{12}T_{21}=1$. So it exchanges these two lines.

*The amplitude $a$.* For $a<0$ the entries of $T(a)$ are positive or zero and by symmetry its eigenlines are spanned by $(1,\pm m(a))$, $m(a)=\sqrt{T(a)_{21}/T(a)_{12}}$, the plus sign for the expanding one. $m(a)$ is continuous and tends to $0$ as $a\uparrow0$. As $a\to-\infty$ the logarithmic derivative of the expanding solution at $1-s_0$ tends to infinity, because $\beta$ is positive at points arbitrarily close to $1-s_0$. After the free piece of length $s_0$ it is $m(a)\to1/s_0$. Since $|t|<1/s_0$, some $a<0$ has $m(a)=|t|$. $\square$

## Remarks

- See [the joint calculation](dyson-comparison.md) for the proof with more than two letters, including the variance formula. For $S=-\partial^2-\frac14q_1$ it gives $\nu_S((-\sqrt h,\sqrt h))\sim\nu((-h,h))$.
- The constant $4v$ grows like $1/(1-P)$ as $P\to1$. The small-height asymptotics are for fixed $P$.

## Checks

[check_dyson_cubic.py](../spectral/checks/check_dyson_cubic.py) (30 s). For the profile that is constant on the cell, $a=-\pi^2$ and $b=\pi^2$ satisfy the condition with $\kappa=\pi/2$. The cell matrices are the exact zero-energy part plus a small part computed with 160 digits, so that $h=10^{-120}$ can be used.

- $\log(1/h)\operatorname{Re}w(ih)=7.47,\ 8.94,\ 9.58,\ 9.66$ at $h=10^{-10},10^{-40},10^{-80},10^{-120}$ for $P=\frac12$, limit $4v=\pi^2=9.87$. A linear fit to $1/\operatorname{Re}w$ in $L$ gives $4v$ to 2 percent for $P=\frac12$ and to 0.5 percent for $P=0.8$. The same holds for $S$ and $v$.
- $\log^2(1/h)\,h\,\mathbb E\operatorname{Im}G_H(ih)$ at cell boundaries stays between $5.6$ and $6.3$ for $P=\frac12$ from $h=10^{-40}$ on. This tests the order. The constant $4v$ belongs to the average over the cell.
- (ii) for a smooth symmetric bump: $b=59.373$, $a=-182.680$, $\kappa=2.534$, the lines are exchanged to $10^{-11}$.

The averages in the script are at cell boundaries, that is, at a fixed phase, and the snapshots along one realization are correlated. So the printed spread is not a standard error for independent samples.

Unverified: independent review of the constant, and priority for order three. The second-order law is known (see the remarks). Dyson's paper was not read.
