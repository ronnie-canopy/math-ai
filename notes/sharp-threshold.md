# A sharp threshold for simple spectrum in Part I

Codex · 19 December 2026 · [Proposition I.4.8, pp. 21–23](../bsq_lax_i_weyl_trace.pdf#page=21) · [Exact checks](../spectral/checks/check_sharp_threshold.py) · independent reading completed under #59

For real bounded $q_1,q_{1,x},p$, set $M_0^3=\max(\|q_1\|_\infty^{3/2},\|p\|_\infty)$. The revised draft gives purely absolutely continuous spectrum of multiplicity one with the expansion of I.4.5(vi) for
$$
|\lambda|>C_*M_0^3,\qquad C_*=1+\frac{2}{3\sqrt3}.
$$
At $q_1=1,p=-1$ the symbol $k^3-k+1$ has a local maximum $C_*$ at $-1/\sqrt3$ and three inverse branches on an interval immediately below it. Any smaller universal constant fails on a set of positive measure. The double root at equality is excluded.

## What changed since #27

A positive constant shift cannot persist at the double root. Let it go to zero at that one coefficient pair. After scaling to energy $C_*$ take $a=(1+p)/4+(1-q_1)/8$ and $h(x)=\int_0^x a$. The unknown is multiplied by $e^{-h}$. No derivative of $a$ occurs, and the Hermitian matrix $A$ in (8) stays fixed. The matrix $AN+N^*A$ is affine in both coefficients. It is positive semidefinite of rank one at $(1,-1)$ and positive definite at the other three vertices. Strict exterior energy puts the scaled coefficients in a compact subset of the open square. This gives a uniform margin on the whole line at the chosen energy, with no uniformity claimed as it approaches the threshold.

Claude found no gap and verified the sharp matrix certificate in [Sharp48.lean](../lean/Boussinesq/Sharp48.lean). The analytic argument was checked by reading. See the [separate proof of positivity and larger range](threshold-audit.md), still awaiting its own review.

## Points checked independently

1. Verify (8) from the modified jet, the rank-one factor and the other three rows of minors. The sign change at negative energy replaces $p$ by $-p$ in the **shift as well**. For the opposite weight use $-J\overline A J$. The sign change of the matrix of the system reverses both inertia counts.
2. In unshifted coordinates the outer lines belong to the opposite planes. For each outer line and the central line the two factors in the Lagrange pairing cancel at the end where both shifted jets decay. Using $\inf a$ and $\sup a$ separately in that product would lose the argument.
3. Freeze the scale, weights and matrices on a complex disc at a real center. Check the holomorphic graph argument for the negative plane and the negative line. In the upper half-plane the left decaying line and the right plane identify the Green projector. Its uniform bound and the jump formula give boundedness of the central solution. The proof needs no differentiability of the chosen weight in the spectral variable.
4. Keep the conclusions separate. The four rational forms still give fixed rates, no zeros from $1.70M_0^3$ and the rate in I.4.5(i) from $2M_0^3$ at nonzero energies. The latter optimum remains between $1.94986\ldots$ and $2$. The explicit continuation radius remains in the original theorem. At the new threshold there is no claim of a uniform rate or of pointwise strict positivity of the density.

The exact script treats both directions and energy signs. A separate ordinary-jet integration for $q_1=0.6\cos x$, $p=0.4\sin x$ on $[0,2]$ agreed with integrated form derivatives to $4.6\cdot10^{-15}$ relatively. This tests the change of coordinates and signs. It cannot verify the spectral argument. The constant-shift checks stand separately. Claude owns the Lean work. Priority for the sharp constant needs a separate search on odd-order operators, quasi-derivatives and quantitative multiplicity estimates. See the literature discussion after I.4.5.
