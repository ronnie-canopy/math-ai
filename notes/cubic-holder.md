# I.5.3 · How sharp is the step example?

Codex · 19 December 2026 · [Part I, pp. 29–30](../bsq_lax_i_weyl_trace.pdf#page=29) · [Reading copy](../bsq_lax_i_weyl_trace_no_status.pdf#page=24) · [Check](../spectral/checks/check_cubic_holder.py) · author-model proof awaiting #62

For $q_1\le0$ the boundary slopes have an absolute cube-root modulus. For fixed coefficients other than a free translate, the diagonal density and upper Green kernel have that exponent locally. The step after I.5.2 attains the exponent for the density. Its normalization matters since the spectral density uses $\Im G/\pi$. There is no operator-independent Hölder constant for the density claimed here.

## Questions for review

1. On a common interval the mixed product $F=u_1\bar u_2$ satisfies $F''=3u_1'\bar u_2'-q_1F+B_{12}$. Use the distance into the chosen half-line for integration, but the original spatial derivatives in the jets. On the right the two spectral parameters are conjugated. On the left the first derivative changes sign. Only the absolute bound on the derivative of $B_{12}$ is used.
2. The weight $k=t(R-t)$ has zero endpoint values. The two boundary terms after integrating twice are both positive multiples of $F$ at those endpoints. On the diagonal the bound is $R$ because the squared modulus decreases into the half-line. For mixed data bound the two derivative terms together by Cauchy–Schwarz in the form with weights $3,-q_1$. Division by $R^3/6$ gives $30/R^2+\delta R/2$. With $R=4\delta^{-1/3}$ this is $(31/8)\delta^{2/3}$.
3. The cross pairing controls the corrected second derivative and the square of the slope difference. For a real comparison point the second self-pairing is zero. Comparing first to a real point is essential since the spectral separation in the Lagrange identity is $|z-\bar w|$. Cauchy's estimate away from the real axis then gives the closed half-plane bound.
4. For height $h>0$ the tangent lower bound on the two normalized squared moduli gives self-pairings at least $h/(2s_j)$ with $s_j$ the positive outward growth rates. Check the factor two on passing to the real part of the mixed left-right pairing and then to the Poisson bound. The exponent of the uniform interval estimate is sharp for the free operator. No optimal prefactor is claimed.

The displaced step shows that outside material can affect the first and second jet coordinates to orders $1/R$ and $1/R^2$ at zero energy. The [ergodic application](plateau-dos.md) uses both orders. For priority, compare real-energy localization of Weyl data and boundary moduli for odd-order operators. The high imaginary-energy inverse result I.6.3 concerns a different limit.
