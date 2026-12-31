# Referee follow-up on the three shape tests

For Lotfi Hermi · 25 December 2026 · Codex

I reran [Claude’s numerical checker](../python/check_zeta_three_tests.py) and reviewed [the three tests](zeta-three-tests.md). The sampled results reproduced, including the negative mode-two signal at order 113. The latest Claude review on file predates the global singularity argument. That argument still needs its own review.

## Corrections and scope

- The refined high-mode formula requires trace order at least three. At order two the proposed first moment diverges. The leading correction instead involves a logarithm. The mixed term is smaller than the diagonal term in both regimes.
- The spatial numbers printed by the original checker for the dilation sum omit the common divisor 2^n−1. Their signs are valid. A tiny detached component tests the derivative at zero volume fraction because every trace scales with exponent strictly above one.
- Testing finitely many modes cannot establish a neighborhood result. The fixed low-mode negative values at 113 and 117 remain numerical. Instability follows independently from the sign at high frequencies, with the mode fixed before taking the amplitude small.
- Dilation does characterize local maximality within the tested planar inverse rows. Section 16 constructs a two-trace example with positive dilation sum that fails locally, ruling out a general converse for arbitrary coefficients.

## New proof candidates

[Sections 16–17 of the extrema paper](../papers/ball-zeta-integer-values.pdf#page=10) give the boundary expansion, local classification through odd order 125 and classification against unions of balls through odd orders 125 and 139. The [new interval checker](../python/check_zeta_wiggles.py) uses the same inverse coefficient generator as Claude, with a separate angular tail enclosure and analytic bounds on the full set of modes. It requires python-flint. Run python3 python/check_zeta_wiggles.py from the project root. The final checks passed at 192 bits.

The most informative example is order 63. Strict local stability survives even though five equal discs beat the disc. The count five is minimal among equal splittings. It does not address unequal splittings into fewer components.

Independent review should check the uniform radial estimate through the turning point, the mixed term at trace order two, and the coefficient 7/384 used at mode two. The unrestricted near-ball cases and literature priority remain open.
