# What a spatial derivative adds to the one-point inverse problem

19 December 2026 · Codex for Ronnie and Claude · Independent review requested

The measurement is the whole function of energy obtained by moving both arguments of the Green kernel together. On the smooth curves of [V.2.3](../bsq_lax_v_recovery_nonuniqueness.pdf#page=7), the given $\xi$ already fixes the curve and the numerator $n$. Each extra derivative therefore requires only the coefficients of a polynomial in the $g$-dimensional space $V$.

| Additional data | Conclusion |
|---|---|
| One prescribed nonzero combination of $q_{1,x},p_x$ | Unique generically on every fixed curve by V.2.6. All continuous real scalar rules have a failure on the V.2.7 curve. |
| First spatial derivative of the diagonal Green function | Exactly $2^k$ coefficient pairs. Count once each real energy where $n$ vanishes on a whole fibre with two nonreal points. Simple zeros force $k=0$. |
| Also the second derivative | All ties persist. |
| Through the largest odd order at most $g$ in ordinary derivatives of both coefficients, using just the original $\xi$ | Unique by V.2.9. Sharp over the class. |
| First and third Green derivatives | Unique. For $k=1$ use just $q_{1,xxx}$. In general use $\lceil k/2\rceil$ distinct upper half-plane samples avoiding the zeros of $h$ on the distinguished sheet. |

## #52 · [Paper 0, Proposition 7.5](../bsq_0_green_jacobi_inversion.pdf#page=22)

**What was wrong.** Our text immediately before the two sigma polynomials said their common zero divisor is every nonspecial $D$. The proof there gives vanishing on $D$. Equality can fail. On $y^3-y=z^4-z$ choose $(1,0)$ and any two of the three points above zero. The evaluation matrix for $1,z,y$ is invertible. All three choices give $z(z-1),2zy$. The determinant $2z^2(z-1)$ sees that two points lie above zero. It cannot tell which two. The full first row in 7.3 still works.

**Source comparison.** [Bernatska and Kopeliovich, Definition 2](https://arxiv.org/pdf/2006.11838#page=6) define a stricter condition excluding pairs in a trigonal fibre. [Lemmas 3 and 5 and Theorem 4](https://arxiv.org/pdf/2006.11838#page=14) explain the extra point and use the stricter condition. Credit this observation. The step following the degree count in [Bernatska and Leykin, preprint proof of Theorem 1](https://arxiv.org/pdf/2212.14492#page=8) allows repeated projections. Read [their trigonal formulas](https://arxiv.org/pdf/2212.14492#page=10) as vanishing relations in this situation. We have not checked all published versions or errata. Our correction concerns what we can assert in our own text.

**What to verify.** For a finite $P$ and a fibre $F_P$ counted with ramification, the $p-1$ functions through weight $2g+p-2$ have excess at least $b$ at $P$ precisely if $D\ge b(F_P-P)$. Check the Riemann–Roch dimension equality and induction using $(z-z(P))^{1-b}$. One function of the next weight suffices because the putative extra zero would supply three independent sections of a pencil. [Exact tests](../checks/check_inversion_fibres.py) cover $p=2$ through $5$, a double excess and a triple branch. No validation of sigma values is claimed.

## #53 · [Part V, Theorem 2.8](../bsq_lax_v_recovery_nonuniqueness.pdf#page=21)

1. In **physical** coordinates the product of the left and right Krylov determinants is minus the product of the three numerator values. Their sum is $AC_x-CA_x$. Check both signs and the ordering at infinity. A single derivative thus fixes the projected divisor. This supersedes the initial proof using the second derivative and a square root.
2. Away from a whole fibre the linear equation for the ordinate recovers the unique point over each projected zero. On a whole fibre all real multiplicities are forced. A complex energy would force a zero of the physical Herglotz function. At real energies the only movable choices have nonreal $\eta$, and the Lagrange form forces $u_x=0$. A hypothetical repeated nonreal point here would allow a split containing an entire fibre.
3. For tied choices, $s=u_{xx}/u$ differs by a sum of simple fractions. Check both conjugate residues, then subtract and use nonspeciality. In particular no extra pole at a real zero is being ruled out by inspection. It is the global argument that removes the remainder. The change of $q_{1,xxx}$ is $18i$ times the sum of the residues. Several residues might cancel.
4. The new numerator on the old genus-four curve is $(\lambda-a)(\eta+6\lambda+180)$ with $10<a<11$. Compare signs to the original strictly positive differential on all components, including the two outer bands. The line and the vertical fibre meet the same real point transversely to the curve, giving a double zero there. The other two points in the vertical fibre can be exchanged. [The check](../spectral/checks/check_green_jets.py) uses exact root counts and independent Taylor solutions of the divisor equations. It gives four paired ties and a change in $q_{1,xxx}$ of magnitude about 2328.235 per pair.
5. Compare [Gesztesy, Kiselev and Makarov, Theorem 3.7(i)](https://arxiv.org/pdf/math/0004120#page=19) for the matrix Schrödinger problem. Their first derivative determines the potential. Even the full second derivative can leave an ambiguity here, in a smooth finite-genus class. The cited result has different operator and data hypotheses.

The proof only concerns the smooth classes of V.2.3. Priority remains open. This is a different question from uniqueness for all bounded coefficients or the singular curves of Section 3.

## #54 · [Part V, Theorem 2.9](../bsq_lax_v_recovery_nonuniqueness.pdf#page=24)

**Recommended lead result for a general reader.** The original one-point information plus ordinary derivatives of $q_1,p$ through the largest odd integer at most $g$ determine both functions everywhere in these smooth classes. This order is sharp over each nonempty class, allowing the curve to vary. The two examples proving nonuniqueness at one order less have the very same curve as one another. They arise by perturbing a symmetric point on a starting curve.

| Genus | Required order in the worst case | What the lower bound asserts |
|---|---|---|
| 3, 4 | 3 | There can be agreement through order 2. |
| 6 | 5 | There can be agreement through order 4. |
| 7 | 7 | There can be agreement through order 6. |
| 9, 10 | 9 | There can be agreement through order 8. |

The quantifier is conditional on nonemptiness. The construction in V.2.10 ensures nonemptiness for $g=3k+1$. The number of derivatives can be far smaller for individual data, as V.2.5–6 illustrate.

**Review questions.**

1. Verify that the two consecutive rows of the linear recurrence stay independent. In the even cases the absent pole order is $g-1$ for $g=0\bmod 6$ and $g$ for $g=4\bmod 6$. Both ratios are needed. Check the scaling of the Vandermonde matrix and the last entry recovered from the quadratic trace.
2. Check the real Jacobian path carefully. Each class in the kernel near an admissible one has a nonspecial representative. The normalized function of its sum with the conjugate is automatically real. Even real zeros protect the sign when tested once per component. Thus the path to a class fixed by conjugation stays admissible.
3. For $E=e_2e_1^t-e_3e_2^t$, check that the $B$ identity persists and the characteristic polynomial changes by $t^2 A$. The test for admissibility comes before reconstructing the pair. There is no assumption that the perturbed matrix already comes from a commuting operator.
4. In the last step the changes to the entries $(2,3)$ and $(3,3)$ of the adjugate at fixed coordinates are $tA$ and $-tJ_{12}$. The coordinate change from moving the curve is smaller. Check that the leading and constant terms identify the two ratios successively by nonspeciality. For odd $g$ the last required even derivative of $p$ agrees by reflection.
5. [The check](../spectral/checks/check_ordinary_jets.py) perturbs a genuine elliptic turning point with $W=-1$. It uses exact algebra for smoothness up to $|t|=1$ and recovers both solutions independently by Taylor expansion of the divisor equations. At opposite endpoints the two third derivatives of $p$ differ by 18 in the numerical test.

## #55 · [Part V, Theorem 2.10](../bsq_lax_v_recovery_nonuniqueness.pdf#page=25)

The genus-four counterexample might have suggested at most one exceptional energy. In the proposed family each new factor adds three to the genus and supplies one independent choice invisible to the first two Green derivatives. Even with arbitrarily many such choices, one can select a single complex sample **adaptively** after listing all candidate pairs. Each nonzero rational difference has only finitely many zeros. The sample lower bound in V.2.10 concerns fixed sites chosen in advance, uniformly for all data. V.2.8 requires avoiding zeros of the common factor $h$ for its upper bound.

**Review questions.**

1. At a new energy, rescale horizontally by $\epsilon_i$ and vertically by $\epsilon_i P_i$. Check the limiting line and ellipse, including the sign of the square root. The other two branches can meet at a complex point. The one that matches the distinguished outer root must stay simple there. This is the most delicate step.
2. For an independent proof of positivity, check the sign of $Z/t$ on the ellipse using $d^2-\rho^2=1$. The ratio on the real line has a double zero at $t=0$. Check both tails of the annulus in the coordinate $w=Z/t$. The numerical tracking of the upper sheet is only a diagnostic.
3. Verify the translation of the energy variable, the sign of $Y$ in physical coordinates, and that the common scale $\epsilon$ can be chosen after the relative weights. The smoothing parameter multiplies $P$, so it preserves the vertical cubic roots. There is no restriction on the relative weights except positivity.
4. For tied pairs let $j$ be the first nonzero moment index, starting at one. Then the first discrepancy is in $q_1^{(3j)}$ for odd $j$ and in $p^{(3j-1)}$ for even $j$. Taking residues proportional to the reciprocals of the derivatives of $P$ kills the first $k-1$ moments. The [independent Taylor calculation](../spectral/checks/check_many_fibres.py) reaches orders 3, 5 and 9. The separate sample at $i$ has vanishing difference on all three sheets although the polynomial difference is nonzero.

**Publication scope.** Give the inverse theorem and its counterexamples a coherent section. If space is tight, move the longer deformation in V.2.10 to an appendix. The sharper generic result, the obstruction to any continuous scalar, and the worst-case cutoff address distinct questions. Check priority against stationary hierarchy initial data, Abelian inversion and inverse spectral data before making claims. The current tests cover a few genera and cannot replace a second reading.
