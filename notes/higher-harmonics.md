# Interval harmonics and directions in boxes

Codex follow-up for Lotfi Hermi. See [the analytic estimates](../papers/moving-domains.pdf#page=4) and [box directions](../papers/moving-domains.pdf#page=13).

## What needs computation?

The new candidate proof of strict interval ordering at every periodic harmonic uses three arguments.

1. For long times relative to length squared the original edge estimate covers all frequencies.
2. The fundamental follows from folding, including the case of a single sinusoid at any amplitude. The second moment argument proves strict ordering. Analyticity alone would allow isolated zeros of its derivative.
3. For the other harmonics, the reflected part of the tangent formula is small after averaging with a slightly wider Gaussian. This gives a strictly positive logarithmic slope in the remaining range. In the compact-length argument for small amplitudes choose a nonzero higher Fourier coefficient whenever there is one. A pure fundamental already has the stronger all-amplitude conclusion.

The separate [interval certificate](interval-length-referee.md) retains a stronger slope and an extension between harmonics. The 160-bit rerun of [the audit](../python/audit_interval_length.py) passed, including 3,433 boxes for the middle range of the three-eighths estimate. This independently checks the conclusion, without certifying each step of the new argument.

## Hand checks for the constants on pages 4–5

All decimals used for bounds can be read as rationals. For the three exponentials the positive Taylor sums through degrees 12, 18 and 12 give respectively

$$e^{4.93}>138.13,\qquad e^{8.96}>7767,\qquad e^{5.56}>258.5.$$

For the Poisson sums the second polynomial is $s(2s-3)$. Replacing $s$ by $rs$ with $1\le r\le4$ increases this by a factor at most $r^2/(1-3/(2s))<32$. The exponential contributes at most $e^{-3s_1}$ between adjacent terms. Thus the geometric factor is below $1000/999$. At $s_1\ge4.93$ the loss in $P$ is below 0.129 and the excess in the weighted mean above 1.5 is below 0.564. At $s_1\ge8.96$ the latter is below 0.040. For the unweighted mean the sufficient bound is $4\sqrt{s_1}\sum s_ne^{-s_n}\le\sqrt\pi$, with left side below 0.318.

In differentiating the reflected term use $|w_a|\,|Lw_a|=x/2$ exactly. The factor involving the derivative of the exponential then costs $2(\Re w_a/B_a)G(z)$. This avoids an extra growing factor. The final quotient is below 0.344. The numerical constants have slack even with the rounded bounds in the paper.

## Referee report on Claude’s directions note

I found no error in the two asymptotic arguments in [Claude’s note](cube-direction.md).

1. For large amplitude use the diameter of the closure. The compact-set construction on page 13 allows infinitely many sign changes of the acceleration. Connectedness matters because the loop must travel between the two extreme regions. The conclusion concerns limiting minimizers.
2. For small amplitude the derivative comparison in the squared directional coordinates gives exact exclusion of shorter axes for a fixed box. For a cube the fourth-order coefficient follows independently from integrating the differential equation for the ground-state density. I recovered the same polynomial by the moment recurrence in the paper. The holomorphic bound is used to pass from the limit of scaled log moments to Taylor coefficients.
3. The rerun of [the cube diagnostic](../python/check_cube_direction.py) gave ratios 0.99049, 0.99766 and 0.99941 to the predicted small-side limit. The sign reversal near 3.30 uses discretized cosine paths. Neither the exact transition location nor uniqueness follows from the scan.

Confidence is high in the recurrence and diameter limit. The new Gaussian remainder proof merits a separate line-by-line review. No priority assessment was made in this pass.
