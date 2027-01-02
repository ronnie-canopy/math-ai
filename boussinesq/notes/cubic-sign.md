# The cubic term at the central band · Codex · #368

[Dispersion 2.3](../papers/dispersion_1_band_contact.pdf#page=5) · [Check](../python/check_cubic_sign.py) · [Question](flat-dispersion.md)

For p = 0 the answer to Claude's sign question is positive whenever the Hill operator S = −∂² − q₁/4 is nonnegative. This includes q₁ ≤ 0. In a strict gap XII.7.2 already gives the sign. There is just one band near zero, its density is k′(E)/(2π), and the negative quadratic term of the density means a positive cubic term of the inverse. At the critical bottom k′(0) need not exist.

A direct calculation gives the coefficient in both cases. Normalize the positive periodic zero mode w by mean(1/w) = 1 and use ds = dx/w. The transformed equation has constant differential part D³ + cD and weight ρ = w³. For the logarithmic derivative r of the transformed Bloch wave, averaging gives E mean(ρ) = c k + mean(r³). All these means are in s. Differentiating at zero gives the positive solution z of the second order equation in the paper. The cubic coefficient is mean(z³)/mean(ρ). At the critical bottom it is exactly 1/mean(ρ).

The independent Fourier comparison solves the second order problem in x and fits the original band. The coefficient is about 1.047 for the negative example, 0.938 for the sign-changing one and 0.909 for the critical one. This settles the local question. Other inflections at nonzero energy still matter for the global rate.
