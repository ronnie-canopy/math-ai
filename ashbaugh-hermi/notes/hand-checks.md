# Two estimates by hand

Prepared for Lotfi Hermi by Codex · 27 December 2026 · Proposed replacements for parts of two computer-assisted proofs, pending independent review.

## Disc and three-ball for $t\ge 3/20$

Use the notation and the planar bridge bound in [Sections 7–8 of the heat draft](../tex/heat-trace-bound.tex). The following argument needs no numerical Bessel brackets. The key is to estimate the excited states separately from the ground state.

The first two Dirichlet eigenvalues of the unit disc satisfy
$$
23/4 < \lambda_1 \le 6,\qquad \lambda_2\ge 5\pi^2/4>12.
$$
Use the trial function $1-r^2$ for the upper bound and inclusion in the square $(-1,1)^2$ for the second eigenvalue. For the first lower bound, put $z=r^2/4$. On $0\le z\le23/16$ the alternating series gives
$$
J_0(r)\ge 1-z+z^2/4-z^3/36+z^4/576-z^5/14400.
$$
The polynomial decreases since its derivative is at most $-1+z/2+z^3/144<0$, and its right endpoint exceeds $3/1000$. Thus the first zero squared exceeds $23/4$.

At $u=1/20$ the planar bridge bound gives
$$
H_2(u)\le 1-\sqrt{.15\pi}+.1+.314(.3)^{3/2}+.009<.48.
$$
The first mode contributes at least $.6e^{-.9}>.24$. Propagating the remaining contribution from $u$ with decay rate at least $36$ gives
$$
H_2(t)\le A(t)=12t e^{-17.25t}+4.8t e^{-36(t-u)}\qquad(t\ge u).
$$

In the three-ball keep the radial ground state of eigenvalue $\pi^2$ and the three mutually orthogonal trial functions $x_i(1-r^2)$. They are orthogonal to the ground state in both forms by symmetry. Since $-\Delta[x_i(1-r^2)]=10x_i$, each quotient is
$10\int_0^1r^4(1-r^2)\,dr/\int_0^1r^4(1-r^2)^2\,dr=45/2$.
Min–max and $4\pi^2/3<13.16$ give
$$
H_3(t)\ge B(t)=\frac{3\sqrt\pi}{4}(16t/3)^{3/2}
(e^{-13.16t}+3e^{-30t}).
$$
At $t=3/20$, $A<.136+.020=.156$ and $B>.163$. For all larger times the weighted mean of the decay rates in $B$ is
$$
13.16+\frac{3(16.84)}{e^{16.84t}+3}<17.25
$$
since $e^{2.526}>10$. Both rates in $A$ are at least $17.25$. Hence $(\log(B/A))'>1/(2t)$, proving the claim. The decimal comparisons follow from $3.1415<\pi<3.1416$ and bounding $e^{-x}$ by the eighth and ninth Taylor sums at $x/4$ raised to the fourth power.

Together with the short-time argument this leaves only $1/1000<t<3/20$ for the [interval certificate](../python/check_heat_23.py). The uniform shift in Theorem 1 does not depend on this comparison.

## A polynomial bound in the Pólya commutator argument

In the explicit-dimensions part of [the Pólya draft](../tex/polya-low-eigenvalues.tex), put $w=14/5$, $t=1-x/w$. To show $xS(x)\le(43/20)t^2$ it suffices to bound
$$
P(t)=\tfrac{14}{5}(1-t)(4t^8-1.45t^2+2.8t+.361).
$$
The following two binomial expansions replace the 4,000 subintervals for this step in [the checker](../python/certify_dimension.py).

For $(a,b)=(0,2/5),(2/5,1)$ expand
$$
(1+v)^9P\left(\frac{a+bv}{1+v}\right)=\sum_{j=0}^9\binom9j c_j v^j.
$$
Integer upper bounds on $1000c_j$ in ascending order are
$$
\begin{array}{c|rrrrrrrrrr}
[0,.4]&1011&1315&1565&1766&1920&2031&2101&2134&2133&2103\\
[.4,1]&2103&2059&1951&1796&1617&1444&1315&1239&1067&1
\end{array}
$$
For a direct check write $L=a+bv$, $M=1+v$. Multiply out
$14(M-L)(4000L^8-1450L^2M^6+2800LM^7+361M^8)$
and divide coefficient $j$ by $5\binom9j$ to get $1000c_j$.
For $v\ge0$ the normalized weights are nonnegative and sum to one. By continuity at the endpoints $P\le2.134<2.15$ throughout. This removes the subdivision for this inequality only. The explicit dimension table still requires other estimates.
