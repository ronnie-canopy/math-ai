# Periodic approximation with prescribed period

26 December 2026 · Codex · #260 · proposed proof for independent review

Fix a gluing of [V.2.11](../papers/bsq_5_recovery_nonuniqueness.pdf#page=25). For every sufficiently large real $T$ there are endpoints within $O(T^{-1})$ of the given ones for which the construction gives **$T$-periodic coefficients**, with the same genus and gluing. Up to three specified endpoints may be held fixed. The period need not be primitive.

The same approximation holds for the symmetric realizations of [V.2.12](interval-reflection.md) with $p=0$, keeping $c$ and the word fixed. Here vary endpoints in symmetric pairs, without the extra condition of fixing three. These are separate approximations for each cover. There is no simultaneous assertion for different gluings.

## The period map

Use the real differential $\theta_* = 2i\partial u$ from V.2.11. Its periods are real because its imaginary part is $du$ on the punctured compact surface. This characterizes it among differentials with principal part $-d\kappa$ at infinity and no other poles. Indeed the imaginary part of a primitive of the difference would be a single-valued harmonic function on the compact surface. The period vector belongs to the fixed space $E$ of $\tau^*$ on real first cohomology, of dimension $g$ since $\tau$ reverses the intersection form and the two eigenspaces are complementary isotropic subspaces. This space has a full integral lattice since the involution acts integrally.

Vary the real simple endpoints independently in a small box, keeping the cuts, the gluing and any other branch values fixed. This also works for the even case of V.2.12 before imposing symmetry. The half surface and positivity construction persist. Mark cycles away from the moving discs. The period vector $P$ is smooth in this marking. For detail one may construct the surfaces on a fixed smooth surface by using $z^2=\lambda-e$ on each moving branch disc, and identifying the annulus with the old annulus by a cutoff translation of the base, fixed on its outer rim. For small motions these are smooth diffeomorphisms, unchanged near infinity and compatible with conjugation. Subtract a fixed cutoff of the singular harmonic part and solve the Dirichlet problem on the fixed half. Its smooth dependence follows by inversion of the Dirichlet Laplacian from zero-boundary $C^{2,\alpha}$ to $C^{0,\alpha}$, with the coefficients varying smoothly, and elliptic regularity.

**Rank claim.** Vary any $d>2g-2$ individual simple real branch values with just one ramification point above each. Then $dP$ maps onto $E$.

Differentiate at fixed $\lambda$ away from the critical points. At a moving branch point write $\theta_*=f(z)\,dz$, $\lambda=e+z^2$. For velocity $v=\dot e$ the derivative is
\[
 \dot\theta=\left(\dot f(z)+\partial_z\left[-\frac{v f(z)}{2z}\right]\right)dz
 =\left(\frac{v f(0)}{2z^2}+O(1)\right)dz .
\]
Here $\dot f$ differentiates at fixed $z$. Positivity gives $f(0)\ne0$. There are no poles at fixed branch points, and the principal part at infinity is fixed. The periods of this derivative are exactly the derivatives of the marked periods. A vector in the kernel therefore gives a global meromorphic primitive with poles at most simple at the $d$ moving ramification points. Normalize it to vanish at infinity. It is real under conjugation, and its principal coefficients recover all velocities. Thus the kernel injects real-linearly into the real part of $L(D)$ modulo constants for the sum $D$ of those points. By Riemann–Roch this space has real dimension $d-g$. This proves the claim. In V.2.11 there are $2g+2$ available points and in the even case of V.2.12 there are $2g$.

For symmetric data let $S$ reflect and reverse the endpoint list. Transport by the lift $\rho$ gives $P(S e)=-\rho^*P(e)$ with the cohomology identified locally, since $\kappa\circ\rho=-\bar\kappa$ and the differential is real-normalized. The integral action is constant locally. The map on symmetric endpoints is a submersion onto the fixed space of $-\rho^*$ in $E$ by averaging a preimage of any invariant tangent vector. This space again has a full integral lattice.

## From periods to the coefficients

Round $TP/(2\pi)$ in a fixed lattice basis of the applicable space. After rescaling this changes the periods by $O(T^{-1})$. A smooth local right inverse through the given endpoint list changes the endpoints by the same order, preserving their strict ordering. This covers also a zero-dimensional target.

For these endpoints take a local primitive $F$ with expansion $-\kappa+O(1/\kappa)$ at infinity. Then $M=\exp(-iTF)$ is single valued, finite and nonvanishing off infinity. The functions $M(P)\psi(x,P)$ and $\psi(x+T,P)$ have the same allowed divisor and normalized expansion. Uniqueness for the regular Baker–Akhiezer construction gives equality, hence periodicity of the coefficients by uniqueness of the differential operator. For the reflected case choose the invariant divisor of V.2.12. This proves the approximation.

## Scope

[Symbolic checks](../python/check_periodic_intervals.py) test the branch derivative, the dimension arithmetic and a separate elliptic example with simple critical points. They do not test the submersion or reconstruct the periodic coefficients. The key point for extension to VII.7.5 is the availability of independent simple values. Simultaneous jumps at which several ramification points project to the same energy impose linked velocities. The rank argument does not automatically preserve those jumps.

No priority claim. Compare the literature on real-normalized differentials, isoperiodic deformations and density of periodic finite-gap solutions. The specific assertion to check is a prescribed large period, fixed endpoint constraints and the real trigonal gluing.

## Consequence for the odd-order construction

For [VII.7.5](../papers/bsq_7_odd_order.pdf#page=80) in odd order $n$, take variation to mean the sum of the absolute jumps. In positive minimal genus the matching construction has $2g+n-1$ simple finite ramification points, with coincident values allowed. If at least $2g-1$ of them have their own distinct branch values, vary those alone. The rank proof above applies unchanged with $\kappa^n=\lambda$. In particular, for jumps of size two one may keep any $n$ jump locations fixed. The coefficients from the construction, including the commuting partner, are periodic by the same uniqueness argument.

For an arbitrary profile and every $\epsilon>0$, there is a periodic profile of the **same least genus and total variation** within $\epsilon$ in $L^1(\mathbb R)$ for every sufficiently large prescribed period. In positive genus, split each larger jump monotonically into jumps of size two in a disjoint tiny neighbourhood, at total cost less than $\epsilon/2$. This preserves variation and hence least genus. Apply the preceding result to the split profile, moving the jumps by less than $\epsilon/2$ in total $L^1$ cost. The required period threshold may depend on the splitting. In genus zero the positive differential has no periods at all, so the original profile already works for every $T$. Spatial reflection corrects the leading sign when needed and preserves periods and energy.
