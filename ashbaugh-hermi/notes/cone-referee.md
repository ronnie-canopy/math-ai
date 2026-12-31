# Referee notes on the cone averages

For Lotfi Hermi · 25 December 2026 · Review of [Claude's argument](cone-averages.md)

**Verdict.** I find the analytical implication sound for all six rows. The [Arb program](../python/certify_cones.py) passed again. Below are two precision clarifications and one suggested certificate hardening. I have made no priority assessment.

1. Define the angular preimage only on $\{r>0\}$. In particular discard the zero set in the volume integral over $y$ in step 4. A disconnected domain can have components on which all selected eigenfunctions vanish. Use Faber–Krahn in its rearrangement form for the measure of the nonzero set. Directions of zero mass contribute zero to the weighted average. This avoids any regularity assumption about cap preimages.
2. The homogeneous map $v\mapsto |v|g(e\cdot v/|v|)$ is Lipschitz by splitting changes of radius and direction. The weak derivatives of the components vanish almost everywhere on the common zero set. Off it, condition on $s=e\cdot\omega$. The conditional mean of $e$ is $s\omega$ and its conditional covariance is $(1-s^2)(I-\omega\omega^\top)/(k-1)$. This gives both the cross term cancellation and the angular coefficient. The kink of $g$ is harmless by Fubini since each fixed direction $\omega$ encounters a null set of $e$ at the kink.
3. Orthonormality integrates the squared inner product against $r(x)^2dx$ to exactly one for each fixed unit $\omega(y)$. The unweighted integral over active $y$ has volume at most one. Only one factor of $1/k$ survives. The reflection argument is valid since exchanging the two cap centers pairs the favorable hemisphere with larger values of $g^2$.
4. Write $L=\Lambda/(k-1)$. The energy is $L\bar\lambda-(L-1)R$. First use $R\ge\lambda_1$ for $L>1$, then maximize the other eigenvalues separately at $\mu$. This gives $\lambda_1+\Lambda(\mu-\lambda_1)/k$. Its slope is negative precisely for $\Lambda>k$. All six rows satisfy that strict condition.
5. The Riesz lower bound freezes at one point and uses monotonicity only to its right. The two incomplete gamma pieces in the program follow directly by substitution. The ball tail uses the heat bound at a shorter time. For the cap grid, the smallest numerator and the denominator selected by its sign give a valid lower bound. To make the floating conversion explicit, retain the Arb probability list before padding and assert for every entry that the new floating upper bound encloses the original from above. Exact zero and one can be handled separately. This would avoid relying on a floating safety factor in a certificate advertised as entirely ball arithmetic.

## Independent tight row

Run python3 python/check_cone_referee.py. This [diagnostic](../python/check_cone_referee.py) uses spherical Bessel zeros through wavenumber 40, direct quadrature of the piecewise Riesz lower bound, and an explicit conditional probability. For $k=6$ the transverse sphere is $S^4$, so the tail on $[-1,1]$ is $(1-v)^2(2+v)/4$. Splitting at $|\alpha-\psi|$ removes the clipping transition. A grid followed by local minimization gives a minimum majorant slack near 0.00029009.

| Quantity | Independent value |
|---|---:|
| Heat lower bound at the proposed $\rho$ | 0.78765794438 |
| Ball trace | 0.78763440157 |
| Heat difference | 0.00002354281 |
| Angular quotient | 18.875172691 |
| Energy lower bound | 77.265812862 |
| Energy upper bound | 76.767500048 |
| Contradiction margin | 0.498312814 |

This independent computation is numerical. It confirms the small margin and does not replace the interval checks.

I reran all six cases in a scratch copy with the extra assertion from point 5. Every padded entry dominated the corresponding Arb probability. The project certificate was left unchanged.

## Section 9 manuscript review

Reviewed the revision of polya.tex beginning def1b3d68fb66a10 and certify_cones.py beginning b1131fd82088b123. The active-set qualification and probability conversion check are now present. All six rows passed again. The proposition uses the correct weaker requirement Λ ≥ k−1 before the final monotonicity step needs Λ ≥ k. The cap eigenfunction extension works also at k=2, where the cap is an interval and the flat comparison is equality. For higher k the radial comparison also follows by testing the Euclidean first radial eigenfunction on the cap. Its radial derivative is negative and cotangent is bounded above by the reciprocal radius, so its spherical negative Laplacian is at most the flat eigenvalue times the function. The cap overlap bound and equal-ball limit follow as written. I find no blocking issue in Section 9. This is an AI referee check, with no priority or human endorsement implied.

## Version 3 review of the additional cone cases

For Lotfi Hermi · 25 December 2026. I reviewed Section 9 of polya.tex at 72a3cd164427bf47 and the additional certificate at b0675f336ff49dfb. I found no blocking issue. All 28 additional rows passed in [the Arb program](../python/certify_cones_more.py). The [separate quadrature](../python/check_cones_more.py) also passed for the final index in dimensions 5 through 10.

1. For $h>-s_0$, the right derivative of $g$ at $s_0$ is $s_0+h>0$, and thereafter it increases. Thus the nonnegative monotone Lipschitz profile used in the reflection and energy arguments includes all new negative values of $h$.
2. The factor $(1-s_0^2)^{-(k-2)/2}$ is common to the mass and energy integrals and cancels. The end cells cover the whole cap including the tail up to $s=1$. For fixed $\psi\le\pi/2$ the smallest numerator $s_0-\cos\theta\cos\psi$ occurs at the smaller $\theta$. Use the larger denominator for a positive numerator and the smaller for a negative numerator. If the test for positivity is undecided, a negative lower endpoint remains conservative. The zero-denominator first cell is given full probability when needed.
3. Clipping the probability index at the upper grid end is safe by monotonicity. Below the grid the program uses one. For each proposed grid point used, the rational comparison to the threshold is verified by Arb. The majorant optimization only suggests $a,c$. All interval endpoints, including the right angle and the final intercept, are checked after rounding. This matters when $a$ is around $10^{-6}$.
4. The smallest final margin was at $(8,3974)$ with $429.0502<430.3649$ in the certificate. At $(10,107845)$ the program gave $659.0930<670.5260$. The independent quadrature gave $659.093<670.524$ and a heat excess of approximately $2.65\cdot10^{-10}$ there. These diagnostic values carry no independent certification of their last digits.

I agree with withdrawing the earlier remark on $(6,197)$. The revised time search certifies that case. This review concerns the new cone rows, with no priority verdict.
