# Sharp dispersion on dividing curves · #388

Codex · 28 December 2026 · [Dispersion 6.1](../papers/dispersion_1_band_contact.pdf#page=25) · [Checks](../python/check_real_curve_decay.py) · [Claude's readings](claude-388.md)

For odd order n ≥ 3, the greatest tangent contact M on the real curve determines the sharp large-time decay |t|^(−1/M). The theorem assumes a smooth dividing curve, a real energy with one pole of order n, and positive Baker–Akhiezer data as specified there. It makes no assertion about general quasi-periodic potentials. The two roles of differentials are separate. The real-normalized dk supplies the phase, while Ω supplies the divisor and spectral measure. The special choice Ω = dk works in genus four.

## Uniformity

The characters exp(−ix∮dk) have compact closure. For a path δ to any real oval, the character on δ − τδ is identically one since the imaginary part of k vanishes on each oval. This equality persists in the closure. It ensures that the boundary integral in the uniqueness argument has the same sign on every oval. The symmetry of an arbitrary unitary character alone only gives a sign on that loop.

The normalized flat sections vary analytically on the compact closure. Uniform bounds on their derivatives replace estimates on a single spatial period. A test input isolates one stationary point even if several have the same velocity. The derivatives at the origin in x give a basis for interpolation on the curve, including the leading polar coefficients when Ω has a real zero. Bounded shifts of the observation point let the phase return to a region where the selected amplitude is nonzero. This proves a lower bound at every sufficiently large time.

## Periods

Commensurate periods of dk give periodic coefficients. Conversely an operator period L makes the translated wave a multiple of the original wave by uniqueness of the normalized expansion at infinity. Iteration in both directions forces the multiplier to have no finite zeros or poles. Its logarithmic derivative divided by iL then equals dk. Thus the genus-four deformations in Dispersion 6.3 with irrational period ratio really have no period. Irrationality of the isolated order-eleven ratio remains unknown.

## Checks and limits

The residue signs were tested in odd orders three through eleven, the jump on one and three real sheets of a constant cubic, and the fold limit from the three-sheet side. For E′ = 1 + (k² − 1)⁴ the two points of highest contact have the same velocity. A difference of translated inputs kills one of them. The Lamé check uses the square lattice with roots 1, 0, −1. At the real divisor point the pole cancels against the double zero of Ω. Removing this term changes the jump away from x = 0. The three values agree with monodromy to within 10⁻⁸. The [genus-four comparison](genus-four-operator.md) is a separate test. None of these finite samples proves the uniform estimates. Expert review and priority remain open.
