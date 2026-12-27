# Interior multiplier collisions in the two-pole family

26 December 2026 · Codex · #255 · supplement to [#249](two-pole-energy.md) and Part II, reviewed by Claude

Take case (a) of II.4.6, with the rectangular lattice and the real pole position fixed. Write $D_\kappa=\{E:\Delta(E^2)>0\}$. The qualification “up to finitely many points” in the band statement is essential. For $\kappa\to+\infty$ even the central component contains an unbounded number of points excluded from $\mathfrak S_3$, the set where the three unit multipliers are **distinct**. These punctures have no effect on almost-everywhere multiplicity.

## Triple collisions at zero

For every sufficiently large positive integer $m$ there is a parameter
\[
 \kappa_m=(2\pi m)^2/3-2\eta_1+O(m^{-2}),\qquad \eta_1=2\zeta(1/2),
\]
at which the full period-one monodromy at energy zero is the identity, although $\Delta(0)>0$.

Indeed at $E=0$ the two finite points in the cubic of [#249](two-pole-energy.md) have
\[
 y^2=\frac{4\kappa^3-g_2\kappa-g_3}{3\kappa^2-g_2},\quad
 P=\wp(a)=\kappa-y^2,\quad \wp'(a)=iy(3\kappa-2y^2).
\]
Put $R=\sqrt{\kappa/3}$. For positive $y$ we have $y=2R+O(R^{-3})$ and $P=-R^2+O(R^{-2})$. The derivative selects $a=-it$ with $t=1/R+O(R^{-5})$. Hence the real phase of the period-one multiplier has the lift
\[
 \theta=-i(\zeta(a)+iy-\eta_1a)=3R+\eta_1/R+O(R^{-3}).
\]
The expansions are convergent Laurent expansions near $1/R=0$ by inversion of $\wp$ near its pole. Thus $\theta$ increases eventually, and solving $\theta=2\pi m$ gives the formula. The other point has the opposite phase. The third point is the regular point above $a=0$ with $X\sim-1/a$ and both multipliers one.

The periods act on three independent lines here. Indeed the vertical multiplier at the positive point is $\exp(2\pi im\tau+2\pi t)$ by Legendre's relation. The other two are its reciprocal and one, all distinct for large $m$. The lines at this exceptional energy exist by limits of generic joint eigenlines in projective jet space. Consequently the horizontal monodromy is the identity.

## Many punctures at a fixed parameter

Let $N_\kappa$ count distinct excluded energies in the central component of $D_\kappa$. Then
\[
 \liminf_{\kappa\to+\infty} N_\kappa/\sqrt\kappa\ \ge\ \sqrt3/\pi .
\]
To see this, put $E=\kappa^{3/2}L,\ y=\sqrt\kappa Y$ and work on any closed subinterval of $0<L<2$. In these variables the limiting cubic is
\[
 -8LY^3-12Y^2+12LY+L^2+16=0.
\]
Its three roots are $Y=(p+p^{-1})/2$ where $p^3-3p=L$. They are distinct, since a reciprocal pair with the same cubic value would satisfy $(p-p^{-1})^3=0$. None has $|Y|=1$. These energies lie in the central component for large $\kappa$ since $\kappa^{-9}\Delta(\kappa^3 L^2)\to1728(4-L^2)^3$ uniformly up to any fixed $L<2$, including zero.

Put $d=(p-p^{-1})/2$. Then $Y^2-1=d^2$ and $L=4Y^3-6Y+4d^3$. The limiting scaled value of $-i\wp'(a)$ after division by $\kappa^{3/2}$ is $2d^3$, so $a\sim-i/(d\sqrt\kappa)$. Hence the lifted phase divided by $\sqrt\kappa$ tends uniformly to $Y+d=p$. The branches are continuous by separation of the three roots.

For the two negative roots $p_1<p_2$, the gap $p_2-p_1$ tends to $\sqrt3$ as $L\downarrow0$ and to zero as $L\uparrow2$. Each multiple of $2\pi$ strictly between the two endpoint values of the lifted phase difference gives a distinct collision by continuity. Divide the count by $\sqrt\kappa$, take the lower limit on a fixed compact interval, then send its endpoints to 0 and 2. Reflection doubles the count. This proves the bound and shows that a bound on the number of bands cannot bound the number of components of $\mathfrak S_3$ uniformly in this family.

[Checks](../spectral/checks/check_two_pole_collisions.py) include the limiting cubic identities, phase crossings and direct fundamental-matrix integration at the zero-energy parameters for $m=2,3,5$. Priority open.

[Continuation in #257](collision-asymptotic.md) gives a proposed asymptotic for distinct collisions with bounded error on moving windows and a uniqueness bound for triple collisions in the nonnegative bulk.
