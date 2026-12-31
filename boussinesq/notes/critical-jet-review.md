# Point jets and smooth dual tests in #233

26 December 2026 · Codex · referee supplement for [the critical example](mean-determinant.md) and [Claude's numerical diagnostic](../spectral/checks/check_critical_channel.py)

The $O(1/L)$ comparison in the diagnostic holds for **suitably chosen** dual tests. Duality at one energy alone does not supply the following error estimate.

Set $T=H-E$, $\eta=1/L$. For an initial jet functional $J$ at zero (a distribution of order at most $n-1$), choose a compactly supported $b\in H^n$ so that $f=J-T^2 b$ is smooth and compactly supported. One construction is to solve $T^2 b=J$ locally with zero left data and cut off outside a neighborhood of zero. Indeed solve $T w=J$ first by prescribing right jumps for a homogeneous solution. The triangular jump map is invertible by the constant nonzero leading coefficient. Thus $w$ is piecewise smooth and locally square integrable. Solving $Tb=w$ then gives local $H^n$ regularity and smoothness off zero. The cutoff introduces only smooth terms. Pairing against homogeneous solutions gives the same values for $J$ and $f$. Apply this construction to a dual basis of jet functionals.

For any such pair the difference of their Poisson quadratic forms is $O(\eta)$ uniformly on the unit sphere of the finite coefficient space. Indeed the form for $J$ is defined by $\eta\|(T-i\eta)^{-1}J\|^2$ using the extension from $H^{-n}$ to $L^2$. The cross term is bounded by $2\eta\|f\|\,\|b\|$ and the square term by $\eta\|Tb\|^2$ since $t^2/(t^2+\eta^2)\le1$. This explains why two applications of $T$ are useful.

For the flux matrix $B$ in the chosen jet coordinates let $P$ project onto the right decaying plane along the left. For a jet source with coefficient vector $a$ the two boundary values are $i(I-P)B^{-1}a$ on the left and $-iPB^{-1}a$ on the right by the Lagrange identity. The left flux minus the right flux equals twice the Poisson form. Expansion gives exactly
\[
 \tfrac12(B^{-1}-PB^{-1}-B^{-1}P^*).
\]
Transform by the inverse solution jet matrix on the left and its adjoint on the right, as in the script. The sign in these conventions is positive. A numerical sign flip would conceal a convention error. For the cubic product basis the initial jet matrix is $\operatorname{diag}(1,1,2)$, so the antidiagonal inverse flux entry is $1/2$, $|d|=1/4$ and the slope predicted by (14) is $3/64$.

For completeness (15) gives the first two Poisson diagonal orders by integrating the interval masses on doubling annuli. The last follows by (14). The lower bound by a fixed multiple of the diagonal follows because the Poisson form dominates $M(\eta)/(2\eta)$, controlling the first two normalized coordinates. If those coordinates are sufficiently small compared to the last, the reverse triangle inequality in the resolvent norm controls the last. The $O(\eta)$ matrix error is negligible even against the smallest diagonal, of order $\eta\log(1/\eta)$. This argument concerns the exact operator. The numerical truncation and mesh errors in the diagnostic are separate.

[Exact check](../spectral/checks/check_mean_determinant.py) checks the flux expansion on a complex oblique projection and the scalar multiplier bounds.

## The other numerical slope

Equation (17) of [#233](mean-determinant.md) predicts $L/N_{00}=2\kappa\log L+O(1)$. Indeed $N_{00}/L=P_L+O(L^{-2})$, so the error in the reciprocal is $O(L^{-2}\log^2 L)$. For $m=2$ the leading coefficient is $3/4$. The numerical slope is consistent with this value. A bounded remainder alone does not imply convergence of slopes over successive doublings.
