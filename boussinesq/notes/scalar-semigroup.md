# Scalar transfers in order three · #209

[Theorem VII.2.23 and Corollary VII.2.24](../bsq_7_odd_order.pdf#page=42) answer Open 2 of [one-coefficient control](one-coefficient-control.md) at **one real energy**. Shifting the scalar potential cancels the energy on the interval. One cannot do this simultaneously at two different energies.

## Using the test

For a flux-preserving matrix of determinant one inspect $C=T_{13}$. At $C=0$ only lower triangular shears $H(z,t)$ with $\Re z\ge0$ occur. Their limiting length is zero. Otherwise calculate
\[
 f_*=\sqrt{|C|/2},\quad A=f_*\Re(T_{12}/C),\quad B=f_*\Re(T_{23}/C).
\]
The reversible imaginary shears eliminate four real coordinates. Reject if either $A$ or $B$ is below one. For nonreal or negative $C$ the full test is variational. The phase path must end at an argument of $C$. The phase bound leaves only finitely many lifts to test. The two functions describe the last column's phase and logarithmic speed as its modulus grows. The extra measure in the speed inequality permits limits of concentrated controls.

For $C>0$ and $A,B\ge1$ the possible lengths form the interval
\[
 2f_*[(A+B-2)/(AB-1),1]
\]
with the singleton $2f_*$ at $A=B=1$. For example $C=2,A=3,B=4$ gives $[10/11,2]$. At the shortest length a free segment of length $6/11$ is followed by a shear and a free segment of length $4/11$, up to endpoint operations. Here free means $r=E$. This is a limiting construction. Approximating potentials can grow unboundedly in height.

## Literature review · 26 December 2026

The search covered scalar third-order monodromy, reachable sets in SU(2,1), flag manifolds and normalized Legendrian frames. These comparisons use the indicated portions of the sources.

* **Same equation.** [Calini and Ivey, Proposition 2, equation (8), and Corollary 1](https://arxiv.org/pdf/1908.02722#page=4) give a normalized frame for Legendrian curves. With $\nu=1$ their equations give $\Gamma'''=2k\Gamma'+(k'+i\ell)\Gamma$. Thus $k=0,\ell=r-E$ gives exactly the scalar equation, and $k=-g$ gives the two-coefficient equation. Their cube-root ambiguity is a reason to specify the initial frame. [Musso and Salis, Theorems A and B](https://arxiv.org/html/2003.01713) study criticality for total CR strain and closed strings. Imposing criticality would restrict the controls here.
* **Transfer conventions.** [Badanin and Korotyaev, equations (1.6)–(1.7)](https://arxiv.org/pdf/1112.4973#page=2) use a modified fundamental matrix and characteristic polynomial. Multipliers alone discard the individual entries in this criterion. [Parker, Notes on Complex Hyperbolic Geometry](https://www.maths.dur.ac.uk/users/j.r.parker/img/NCHG.pdf) describes Heisenberg translations fixing the origin and infinity. The triangular matrices are standard up to form and scale conventions. The control calculation determines which signs and inverses are available.
* **Closest method in a different order.** [Burghelea, Saldanha and Tomei, Theorem 1 and the Kepler transform](https://arxiv.org/pdf/math/0507120#page=2) parametrize fibres of the lifted second-order monodromy map using a monotone angle. In VII.2.23 the monotone variable is log radius. The angle may reverse, and its squared derivative consumes logarithmic speed. We obtain a closure criterion and do not describe the topology of fibres.
* **General control theory.** [Dos Santos and San Martin, Theorem 2.4 and Corollary 2.5](https://arxiv.org/pdf/1504.07271#page=7) constrain invariant control sets for proper semigroups using flag manifolds. Here properness is already known, and one needs to decide membership matrix by matrix.

I found no equivalent endpoint integral or sharp length interval in these sources. The promising contribution is the combination of the cost identity, recovery of limiting paths and length constraint. Priority is unresolved. Further work should examine optimal control for normalized Legendrian frames and the variational minimum at nonzero phase.

## Review scope

Claude reviewed the variable-length proof and tested 400 step potentials. The fixed-length rescaling and last corollary need separate review. The [script](../spectral/checks/check_scalar_phase.py) checks affine pieces, joins, length, endpoint reduction and the positive-ray threshold. [Lean](../lean/Boussinesq/ScalarPhase.lean) checks algebraic consequences only. Neither test establishes compactness or the limiting construction.
