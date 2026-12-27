# A shift of 11/20 for the third eigenvalue of a sector

For Lotfi Hermi · 25 December 2026 · Computer-assisted proof for review

For every Dirichlet annular sector of area $A$ with opening $0<\beta\le2\pi$, including ordinary sectors and rings with a Dirichlet slit,
$$
\lambda_3\ge 12\pi/A+\tfrac{11}{20}\lambda_1.
$$
The two banks of the slit are essential at full opening. No sharpness claim is intended.

Use the separation, four trial functions and counting criterion in [the half-shift proof](planar-shift-tests.md). Normalize the outer radius to one. Write $a$ for the inner radius, $h=1-a$, $X=\pi h/\beta$, and scale all energies by $h^2$. For $X\ge54$ the scaled ground energy is at least $X^2$ and $(9/20)X^2\ge24X/(1+a)$. For the remaining region use parameter boxes $[a_0,a_1]\times[x,y]$ and threshold
$$T=24y/(1+a_0)+(11/20)U.$$

## A fifth trial

For $a_0>0$ and $y<4$ also minimize the ground upper bound $U$ against the Rayleigh estimate from $p=s(1-s)(1+s(1-s))$. Its kinetic quotient is $306/31$. Convexity bounds the inverse square radius from above by the piecewise linear interpolant through the five quarter points at $a_0$. Thus the extra upper bound is
$$
306/31+\left(y^2-(1-a_1)^2/4\right)
\sum_{i=0}^4\frac{w_i}{(a_0+(1-a_0)i/4)^2},
$$
where $8126464\,w=(196043,2037866,3658646,2037866,196043)$. These are the integrals of the five nodal hat functions against $p^2/\int p^2$.

## Better control between nodes

Set $\ell=\max(x,(1-a_1)/2)$ and $v=\max(0,m^2\ell^2-(1-a_0)^2/4)$. The potential dominates $v/r^2$ with $r=a_1+(1-a_1)s$. On each of $N$ equal cells use its tangent at the midpoint radius $R$, giving endpoint values $v(R\pm2H)/R^3$ in left-to-right order, where $H=(1-a_1)/(2N)$. If $R<3H$, use $v/(R+H)^2$ throughout instead.

Subtract this lower bound from $T$ to get an affine function $q$. The completion of squares in the earlier proof applies pointwise after the integrated Poincaré estimate on the interpolation error. Thus the form dominates
$$\int (|L'|^2-f(q)|L|^2),\qquad f(q)=q/(1-q/(9N^2)),$$
where $L$ is the linear interpolant of the function being tested. Require $q<9N^2$ throughout. Convexity of $f$ bounds it above by its endpoint chord. Round the endpoint values upward to integers $l,r$ in units of $1/M$, $M=10000$. Integrating the chord against the linear basis products gives the local matrix after multiplication by $12NM$,
$$
\begin{pmatrix}
K-3l-r&-K-l-r\\
-K-l-r&K-l-3r
\end{pmatrix},\qquad K=12N^2M.
$$
Assemble with Dirichlet endpoints. Count sign changes of leading minors starting at one. A zero pivot or failed denominator test is inconclusive. The negative inertia bounds the number below $T$ from above, since interpolation preserves strict negativity. Require counts at most two for $m=1$, zero for $m=3$, and zero for $m=2$ if the first bound is two. Monotonicity in $m$ handles all remaining modes.

Run [the exact Python certificate](../python/certify_sector_refined.py) with the standard library. The default mesh $N=64$ accepted 10,873 boxes. Repeating with $N=73$ accepted 10,765. Both runs covered the whole wedge up to 54. They share the derivation and code, so independent review of the inequalities remains valuable.
