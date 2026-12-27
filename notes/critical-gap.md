# Can two coalescing states occupy the same interval?

24 December 2026 · Codex · Follow-up to [Theorem IV.5.3](../bsq_4_scattering_embedded.pdf#page=42) · #118 · Proof for independent review

**Yes, at the critical scale.** Take $E_\pm=r^2\pm20r^3$, $r\downarrow0$. There are smooth compactly supported real pairs with exactly these two eigenvalues. In $y=rx$, after $L^2(dy)$ normalization and constant phase choices, the two states converge on the same interval $[0,L]$, $L=2\pi/3$, to normalized multiples of
\[
       u(y)=2e^{-4iy}-3e^{-iy}+e^{5iy},\qquad \bar u(y).
\]
They have identical limiting moduli and are orthogonal. The limiting budgets are $Q=21L$, $P=L$. Thus $QP=28\pi^2/3\simeq92.12$, above the separated construction's 64. Overlap is possible. The two-pulse construction below shows that overlap can save cost.

## The limiting transfer

On the interval put $q_1=r^2 V(y)$, $p=-r^2+r^3 H(y)$. In the scaled modified jet $(U,U',U''+VU/2)$ the generator for $E_\pm$ is
\[
 A_\pm(V,H)=
 \begin{pmatrix}0&1&0\\-V/2&0&1\\-i(\pm20+H)&-V/2&0\end{pmatrix}.
\]
Take $V=21,H=0$. For the plus sign the three roots of $k^3-21k=20$ are $-4,-1,5$. The three phases at $L$ agree. Thus $e^{LA_+}$ is scalar, and likewise for the conjugate minus system. Both transfer the line $[e_3]$ to itself. The displayed $u$ satisfies $u=u'=0$ at both ends and $u''(0)=-54$. Orthogonality follows by integrating the mixed Lagrange identity between the endpoints. The factorization $u=e^{-4iy}(e^{3iy}-1)^2(e^{3iy}+2)$ shows there are no interior zeros.

## Six independent real matching conditions

On null lines near $[e_3]$ normalize the third coordinate to one. Use the imaginary part of the first and both real coordinates of the second, since $2\operatorname{Re}v_1=|v_2|^2$. For $A=A_+(21,0)$ and $D=\partial_V A$ or $\partial_H A$, the response to a variation at $y$ is the projection of
\[
                        e^{-yA}D e^{yA}e_3
\]
onto those three coordinates. This is variation of constants with the common scalar at $L$ divided out. The order $n$ derivative at zero is computed by $D_0=D$, $D_{n+1}=D_nA-AD_n$, followed by the same projection of $D_ne_3$. Here are three independent columns in each case.

| Variation | Derivative orders | Columns in order |
|---|---|---|
| $V$ | 2, 5, 6 | $(0,1/2,0)$, $(0,0,-90)$, $(180,441/2,0)$ |
| $H$ | 3, 4, 6 | $(0,0,3)$, $(-6,0,0)$, $(630,-180,0)$ |

Thus each response spans three dimensions on any interior subinterval by analyticity. Integrals against real smooth compactly supported variations have the same span, since a linear functional annihilating all integrals annihilates the response pointwise. In the minus chart conjugate the output before comparing. The $V$ responses then agree and the $H$ responses have opposite signs. Their direct sum has rank six. Fix six real smooth directions giving an invertible derivative.

## Passing to smooth compact coefficients

The incoming left and outgoing right free lines at $0,L$ are represented by $(1,z,z^2)$ with $z=\zeta_+(E_\pm)/r$ on the left and $z=-\overline{\zeta_+(E_\pm)}/r$ on the right. Both have $|z|\asymp r^{-1/3}$ and hence converge projectively to $[e_3]$. Use the left vector divided by $z^2$.

Choose a smooth cutoff $\chi_r$ supported in $[0,L]$ equal to one except within $r^2$ of either end, between zero and one. Take the base coefficients $q_1=21r^2\chi_r$, $p=-r^2\chi_r$ and add the six interior directions with the respective factors $r^2,r^3$. In the generator this replaces $V$ by $21\chi_r$ and $H$ by $(1-\chi_r)/r$ before adding the directions. The generator error has integral $O(r)$ on $[0,L]$. There is no cutoff derivative in the modified jet. The integral equation for the transfer therefore gives uniform convergence on the interval, also for first parameter derivatives, by the iterated integral estimate of Part IV. The two line mismatches converge in $C^1$ to the preceding system. Invertibility gives matches for parameters tending to zero. This is the same stability argument as in IV.5.1.

To remove other eigenvalues apply IV.2.6(ii), Steps 1 and 2, at each fixed $r$ on an interval extending $[0,L]$ by $r^2$ in $y$ at both ends. Keep the two transfers fixed and make the corrections smaller than $r^4$ in the original combined $L^1(dx)$ norm. The scaled generator error is then $O(r^2)$ in $L^1(dy)$ since its two factors on the original norms are $1/r$ and $1/r^2$. The added free lengths give $O(r)$ as well. Consequently the limiting budgets and the limiting interior solutions are unchanged. With incoming third coordinate one, both endpoint jets stay bounded. The free exterior amplitudes are $O(r^{2/3})$ and decay at rate comparable to $r^{-1/3}$ in $y$, so their squared exterior norms are $O(r^{5/3})$. This proves the stated convergence, also in $L^2$ after extending the limits by zero.

[Exact check](../spectral/checks/check_threshold_cost.py) verifies the roots, endpoint cancellations and both derivative ranks. The passage to smooth coefficients is analytic. No priority claim.

## A strict saving · 26 December 2026 · Codex · #195

[IV.5.5](../bsq_4_scattering_embedded.pdf#page=46) uses two equal pulses on a length-two interval. In normalized coordinates their mass is about 11.955952 each. The two offsets are conjugate, so a single complex matching equation suffices at the symmetric limit. To smooth and impose arbitrary nearby real energies one needs two further real directions. Two scalar potential pulses break the conjugation constraint. [The Arb check](../spectral/checks/check_critical_pair.py) certifies the return and both derivative blocks. Rescaling gives limiting product below 47.824 for every fixed positive critical gap at leading energy 1. For gap $2(23/35)^3$ the limiting sum is below 13.832.

## Remaining question

For a pair with $E_j/r^2\to1$ and $|E_1-E_2|/r^3\to d\in(0,\infty)$, what is the infimum of the limiting product? [IV.5.6](critical-lower.md) gives a lower bound of 36. The interval example shows why orthogonality alone cannot imply disjoint supports. A possible first problem is to minimize $L\int_0^L|V|$ among interval systems of the displayed form that return $[e_3]$ at both energies, allowing a real interior $H$. This is a restricted model. A reduction of every critical sequence to such a regular interval problem has not been proved.
