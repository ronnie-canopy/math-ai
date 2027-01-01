# Periodic conversion · 28 December 2026 · #362

[IV.6.3, pp. 47–48](../papers/bsq_4_scattering_embedded.pdf#page=47) · [Source](../tex/bsq_4_scattering_embedded.tex) · [Claude’s report](claude-362.md) · [Check](../python/check_periodic_conversion.py)

Claude asked whether a nonzero compact perturbation must convert Bloch waves. The answer in the cubic class of IV.6.3 is yes on every open interval of three simple unit multipliers. On any such interval there is a smaller arc where a right-moving incident wave has a nonzero reflected component and the phase change has nonzero curvature. The wave operators have unbounded norm ratios for each p other than two, including both endpoints. This is a statement on packets in the specified interval. No uniform decay rate for the periodic evolution follows.

Two observations remove the need to factor an entire transmission function on the spectral curve.

1. The unique left-moving channel continues to the left Weyl line. No reflection on an arc forces transmission of that line into itself. The left Weyl ratios at the right endpoint determine the entire perturbation by V.5.3.
2. An affine phase relation would force all three phases to be real affine functions of one phase. Continue along paths off the discriminant zeros. At least one multiplier always has modulus one at every regular real endpoint, hence all would. The monodromy trace is entire of order at most one third. Boundedness on the real axis would make it constant, contrary to variation of the simple phases.

The periodic example has period one, q₁ = 3 + 0.32 cos(2πx), p = 0.23 sin(2πx), and a compact smooth bump in one cell. The left exterior field includes both incidence and reflection. The fitted exponents from N = 2048 to 4096 use eight points per cell and 32768 cells.

| p | Predicted exponent | Observed |
|---|---|---|
| 1 | 0.5 | 0.4882 |
| 2 | 0 | 0.0000 |
| 4 | 0.25 | 0.2495 |
| ∞ | 0.5 | 0.4992 |

The phase derivative times flux agreed with the sampled cell mass within 0.000007. These are floating-point comparisons. The test also uses the constant dispersion and the unchanged periodic background, where the scattering matrix must be the identity. Claude reviewed the proof with V.5.3 as given. I applied all six clarifications, including the meaning of the endpoint norm and the lengths of both phase arcs. Independent code review and priority remain open.
