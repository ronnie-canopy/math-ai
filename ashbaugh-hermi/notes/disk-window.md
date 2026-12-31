# The disk threshold through 445 spectral levels

Prepared for Lotfi Hermi · 25 December 2026 · Candidate computer-assisted theorem for review

Consider the Dirichlet Riesz sum $\sum_j(z-\lambda_j)_+^\sigma$ on area-preserving smooth deformations of the unit disk. Write $a<b<c$ for its first three distinct eigenvalues, $g=b-a$, and define
$$
R=\frac{2b^2}{g\,a(a-2)},\qquad
R\left(\frac{t_*}{1+t_*+g/4}\right)^{t_*}=1.
$$

**Claim.** Among orders $\sigma\ge2$, a positive second variation occurs at some regular energy $z\le3600$ exactly for $\sigma<2+t_*$. Here $2.3372315<2+t_*<2.3372317$. Only the second Fourier mode can contribute positively in this range of energies. At the threshold, apart from translations and the empty spectrum, the only degeneracy is that mode at
$$z=b+\frac{t_*g}{1+g/4}.$$

This extends the [first gap calculation](riesz-threshold.md) to a continuous energy window. The endpoint 3600 is a computational cutoff. The test leaves higher energies, finite deformations and the higher variations at equality open.

## The quadratic coefficient

Put $x=k^2$ with $J_m(k)=0$, $m\ge0$, and $h_m=1+\mathbf1_{m>0}$. For normal speed $f=\cos n\theta$, $n\ge2$, set
$$
D_q=kJ'_q(k)/J_q(k)\quad(q\ne m),\qquad D_m=1,\qquad
B_{x,n}=h_m x\left(1+\frac{D_{m+n}+D_{|m-n|}}{2}\right).
$$
Here $D_m$ is a bookkeeping convention for splitting. $B$ sums the quadratic coefficients of the whole cluster.

To verify the convention use radius $(1+\varepsilon f)/\sqrt{1+\varepsilon^2/2}$ and wavenumber $k+\varepsilon u+\varepsilon^2v$. In the angular eigenspace choose a unit vector $Y$ diagonalizing compressed multiplication by $f$. Write $P$ for projection onto that space. The first boundary equation gives $P(fY)=-uY/k$. Only $n=2m$ gives nonzero $u$, namely $\pm k/2$. For a complementary angular harmonic of frequency $q$, the first correction has radial part
$$-kJ'_m(k)J_q(kr)/J_q(k)$$
times the corresponding coefficient of $fY$. Projecting the second boundary equation onto $Y$ gives
$$
v=k/2+u^2/(2k)+k\sum_{q\ne m}D_q\|P_q(fY)\|^2.
$$
Indeed $J_m''(k)/J_m'(k)=-1/k$, the radius contributes $-k/4$, and $\|fY\|^2=1/2$ for the cosine and sine basis. In an unsplit cluster take the trace of the second equation, which permits either basis. In $2kv+u^2$ the extra $2u^2$ thus supplies exactly the missing resonant weight. Taking the trace in the complex exponential basis gives weight $1/4$ for each shift by $\pm n$ per basis vector, including coincident absolute frequencies. This proves the formula. The boundary expansion can equivalently be obtained by differentiating the regular interior Helmholtz equation on the disk twice, so no expansion outside the disk is required.

Write $t=\sigma-2$. The quadratic coefficient divided by $\sigma$ is
$$
Q_{n,t}(z)=\sum_{x<z}\left[(1+t)\mathbf1_{n=2m}x^2(z-x)^t-B_{x,n}(z-x)^{1+t}\right].
$$
The disk is stationary under the area constraint by rotation invariance. Hence the constrained Hessian depends only on the speed. Rotation invariance diagonalizes it in Fourier modes, with equal values for sine and cosine. The mean vanishes by the area constraint and mode one is translation. Smooth Fourier truncation suffices by continuity of the finite cluster derivatives, obtained by pulling the Dirichlet forms back to the disk and using isolated spectral projections.

**Order propagation.** For $\alpha>0$, integration of $Q_{n,t}(u)$ against $(z-u)^{\alpha-1}$ from zero to $z$ gives $\mathrm B(t+2,\alpha)Q_{n,t+\alpha}(z)$ by the beta integral. This identity propagates a sign valid on the entire initial energy interval. At order two use one-sided gap values in the integral.

## All modes except two

For $n\ge121$, $k<60$ implies $m<60$ and both shifted orders exceed $k$. For $q>0$, $J_q$ and $J'_q$ are positive up to $q$ by integrating $(rJ_q')'=(q^2/r-r)J_q$ from zero while $J_q>0$. Thus $B>0$ and splitting is impossible.

For $3\le n\le120$ use $t=0$. Between successive levels the sum is affine,
$$Q_{n,0}(z)=\sum_{x<z}(B_{x,n}x+\mathbf1_{n=2m}x^2)-z\sum_{x<z}B_{x,n}.$$
The [checker](../python/certify_disk_window.py) verifies strict negativity at both ends from within every gap, except the first left endpoint where the sum vanishes. This includes the last interval ending at 3600. Order propagation finishes these modes.

## Mode two

The Bessel recurrences at $J_m(k)=0$ give
$$
B_{x,2}=\begin{cases}
x^2/2-x&m=0,\\
x^2/4&m=1,\\
-2x-x^2/(m^2-1)&m\ge2 .
\end{cases}
$$
In particular $D_{m+2}=x/[2(m+1)]-(m+2)$ and for $m\ge2$, $D_{m-2}=m-2-x/[2(m-1)]$.

Below $b$ the ground state alone gives the sign. For $b<z<c$ put $y=(z-b)/(z-a)$. Dividing $Q$ by $B_{a,2}(z-a)^{1+t}$ gives
$$-1+Ry^t[(1+t)-(1+t+g/4)y].$$
For $t>0$ the maximum on $[0,1]$ occurs at $y=t/(1+t+g/4)$. The maximum decreases strictly with $t$ by $\log(1+v)>v/(1+v)$ for $v>0$. The [rational bounds](../python/check_riesz_threshold.py) bracket its zero. For $0<t\le t_*$ the maximizing energy lies below $c$ since $5<a<6$, $14<b<15$, $c>26$. At $t=0$ take $z$ just above $b$.

For $c\le z\le3600$ it suffices to prove negativity at $t=t_*$, since the entire interval below $c$ has already been treated at that order. Here is the useful simplification. Each summand with $m\ge2$ is convex in the gap, so its chord bounds it above. For $m=0,1$ the summand is concave since $0<t_*<1$, so its midpoint tangent bounds it above. The sum of these lines is affine. Check its two endpoint values and bisect only if necessary. This works even at the left endpoint of a newly split cluster where the derivative is infinite. The checker uses 448 pieces for the 443 intervals starting at or above $c$, with at most three pieces per interval. It encloses the whole rational bracket for $t_*$ in this step.

## Reproduction and scope

Run python3 python/certify_disk_window.py with SciPy and python-flint. The script uses 160-bit Arb arithmetic. SciPy proposes roots. Each isolating interval has opposite endpoint signs, and every intervening segment is checked by same-sign steps of length at most two. To see completeness, $\sqrt r J_m(r)$ solves the scalar equation with coefficient $1+(1/4-m^2)/r^2$. For $m\ge1$ consecutive zeros are at least $\pi$ apart by Sturm comparison. For $m=0$ the alternating series is positive through 2 and the coefficient thereafter is at most $17/16$, giving spacing at least $4\pi/\sqrt{17}$. The first-zero lower bound for positive $m$ was proved above. The resulting 445 intervals are disjoint across all angular orders.

The certificate checks the finite inequalities. The analytic reduction, particularly the resonant trace and the constrained shape derivatives, merits independent review. The earlier [sample scan](disk-scan.md) is unnecessary for the proof.
