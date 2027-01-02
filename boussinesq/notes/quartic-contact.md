# The least genus for contact beyond three · #376 · 28 December 2026

[Paper Dispersion 4.2](../papers/dispersion_1_band_contact.pdf#page=16) · [Check](../python/check_quartic_contact.py) · [Claude's review](claude-376.md)

For real smooth self-adjoint periodic cubic operators commuting with a differential operator of coprime order, the minimum genus of the normalized curve allowing M > 3 is two.

1. At genus zero the degree argument gives M = 3. At genus one the multiplier involution separates the elliptic curve. On a rectangular torus the pole orders and the real periods fix the velocity up to the two coefficients in the Wronskian calculation of Dispersion 4.1. This works also when the chosen commuting operator has order greater than two.
2. Start with [Claude's second example](flat-dispersion.md#a-second-example-with-p-not-zero), with q₁ of mean 1/4 − ηε² and p of first harmonic ε cos x. Close both complex intersections for each mode spacing m ≥ 2. The two coefficients needed per index are the Fourier coefficients of q₁ and of p divided by m. The latter normalization keeps the Jacobian uniformly invertible.
3. At the half-period momentum the mean and momentum tune the upper band to contact four. The Jacobian is −162 at scaled momentum −1/9 and η = 5/18. The leading fourth derivative is 54/ε. The correction from the second harmonic only changes an affine term of the leading expansion. Curvature at the transition on the √ε scale and compactness on the remaining bands rule out higher contact.
4. Four simple branch values split from zero and two continue from the extrema of the cubic. The other double points stay unramified. The continuation argument of II.5.9 applies to nonzero p. The genus follows from the degree-three energy map.

The test covers the constant case, symbolic reductions, simultaneous tuning with four pairs of complex closures in finite Fourier sections and comparison with the differential equation. The proof supplies the infinite closure and global count. The construction allows p ≠ 0. It settles neither the p = 0 minimum nor the maximum possible contact for genus two. Whether the two-pole family in II.4.6 can give contact four remains a separate question.
