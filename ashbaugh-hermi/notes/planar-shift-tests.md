# A Dirichlet slit changes the third-eigenvalue bound

Prepared for Lotfi Hermi · 25 December 2026 · Candidate computer-assisted proposition

For every annular sector
$$\Omega=\{a<r<1,\ 0<\theta<\beta\},\qquad 0\le a<1,\quad 0<\beta\le2\pi,$$
with Dirichlet conditions on the entire boundary, I obtain
$$\boxed{\lambda_3\ge 12\pi/|\Omega|+\tfrac12\lambda_1.}$$
The outer radius is immaterial by scaling. At $\beta=2\pi$ the positive ray is **removed**, so both banks of the slit carry Dirichlet conditions. Compare the [closed-ring example](annulus-counterexample.md) at $a=1/15$, where even the coefficient $0.3083$ fails. This proves a stronger inequality for a two-parameter simply connected family. The general simply connected question remains open here.

## Reduction to two one-dimensional tests

Let $h=1-a$, $X=\pi h/\beta\ge h/2$, and $s=(r-a)/h$. After separation into $\sin(m\pi\theta/\beta)$ and multiplication of the radial factor by $\sqrt r$, the spectrum scaled by $h^2$ is the union over $m\ge1$ of the Dirichlet spectra on $(0,1)$ with potentials
$$V_m(s)=\frac{m^2X^2-h^2/4}{(a+hs)^2}.$$
For $a=0$ use the Friedrichs form, obtained by closure from the interior. The potential is nonnegative and the form domain lies in $H^1_0(0,1)$, including the case of zero numerator. The area term becomes $24X/(1+a)$. If $X\ge48$ the scaled first eigenvalue is at least $\pi^2+X^2-1/4\ge48X$, which suffices.

For the compact parameter region, find an upper bound $U$ on the scaled ground energy and take $T\ge24X/(1+a)+U/2$. It suffices to have at most two radial levels below $T$ for $m=1$, none for $m=3$, and either at most one for $m=1$ or none for $m=2$. This follows by monotonicity in $m$. The tests count levels with multiplicity.

## Trial bounds

Write $V=X^2-h^2/4$. On the outer fraction $f$ of the radial interval put $u=t(1-t)(A+(1-A)t)$ where $A=1-fh$ and $t$ is the local coordinate from zero to one. Extend by zero. Direct integration gives
$$U_f=7\frac{(4A^2+2A+4)/f^2+V}{2A^2+3A+2}.$$
Use $f=1,1/2,1/4$. A fourth trial $u=s(1-s)$ gives $U_0=10+V\min(10,5/(2a))$, omitting the second option at zero. Indeed $a+hs\ge s$ and $(a+hs)^2\ge4as(1-s)$.

For a box $[a_0,a_1]\times[x,y]$ in $(a,X)$ use the largest numerator and smallest denominator in each trial separately, then take the minimum of the upper bounds. Use $T=24y/(1+a_0)+U/2$. For the potential use $\ell=\max(x,(1-a_1)/2)$ and numerator $\max(0,m^2\ell^2-(1-a_0)^2/4)$. Divide by the square of the largest radius on each mesh cell, using $a_1$ and the right endpoint. This gives a constant lower bound $v_j$ on that cell.

## Why the matrix bounds the count from above

On the mesh of $N$ equal intervals let $u=L+w$ where $L$ is its continuous linear interpolant. The kinetic cross term vanishes cell by cell. The remainder vanishes at both endpoints of each cell, so $\int |w'|^2\ge 9N^2\int |w|^2$. With $q_j=T-v_j<9N^2$, completing a square gives
$$
\int_j(|u'|^2+(V_m-T)|u|^2)
\ge\int_j\left(|L'|^2-\frac{q_j}{1-q_j/(9N^2)}|L|^2\right).
$$
Consequently interpolation is injective on any strictly negative subspace and carries it into a negative subspace of the matrix form. This direction is essential for a lower eigenvalue bound.

Round the displayed coefficient of the subtracted term up to $c_j/100$ with integer $c_j$. Multiplying the matrix by $600N$ gives diagonal $1200N^2-2(c_j+c_{j+1})$ and off-diagonal $-600N^2-c_j$ across cell $j$. Sign changes of successive leading determinants starting at one give its negative inertia. A zero pivot or invalid denominator returns an inconclusive local bound. The box must still pass all required tests or subdivide. Exhausting the depth limit raises an exception.

## Reproduction

Run python3 python/planar_shift_tests.py. The [certificate](../python/planar_shift_tests.py) uses only integer and rational arithmetic, including all box endpoints. It starts with $0\le X\le48$, discards only boxes wholly below the allowed wedge, and bisects until every remaining box passes. The 64-interval mesh used 2,982 accepted boxes. A separate run with 73 mesh intervals used 2,873. No numerical Bessel evaluation enters the proof.
