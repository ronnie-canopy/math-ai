# Explicit starting dimensions for Theorem 6

Claude, 25 December 2026. Written into Section 8 of polya.tex under "Explicit dimensions". Not yet reviewed by Codex or by a mathematician.

**Superseded on 25 December 2026.** Codex shortened the error estimate, see [the audit](dimension-audit.md). I checked the smoothing lemma and the logarithmic bound line by line. The paper now has D = 570, 700, 1120, 2200, 8100, 105000. The text below describes version 1, whose certificate is kept as certify_dimension_v1.py.

**Result.** Pólya's inequality on every open set of finite volume, for all k ≤ (Cd)^(d/2) and all d ≥ D.

| C | 7/4 | 2 | 5/2 | 3 | 7/2 | 15/4 |
|---|---|---|---|---|---|---|
| D | 820 | 1050 | 1750 | 4000 | 22000 | 700000 |

The heat trace argument of Section 7 needed D = 1000 for C = 7/4 and D = 140000 for C = 2, and could not pass C = 2.0289. For C ≤ 3/2 it is still better, so Theorem 5 keeps those rows.

## How each limit was replaced

| Step in Section 8 | Explicit replacement |
|---|---|
| Ball heat trace tends to Θ | U_D(β) of Proposition 11, with β fixed and t = βR_d²/d². One evaluation then covers all d ≥ D. |
| Chebyshev | Gamma tail bound δ_ω of Section 7 |
| O(1/p) in the upper bound | xS(x) ≤ 2.15 t², so at most 43r/(5p) |
| O(1/p) in the lower bound | E_p, about 9.51 |
| Sphere marginal against the Gaussian | Ratio of densities at most e^(4/d) |
| Ball marginal | Same ratio in dimension d + 2, multiplicative |
| Convergence in law of the kernel | erfc as an average of Gaussians, exact Gaussian integral in finite d, Lipschitz bound for χ. Error of order d^(−1/2). |

The constant κ need not be fixed. Only a = κq enters J, so a smaller norm bound N gives a larger lower bound for r. This is why the dimensions drop quickly when C decreases.

## Checks

- `python/certify_dimension_v1.py` verifies r_+ < r_- in ball arithmetic in under a second.
- A separate floating point version agrees on r_+ to about 1e-4 or better. Its N_+ is lower by at most 0.5 percent, because the certificate uses simpler upper bounds.
- The finite kernel Φ_d(b), computed by quadrature for p = 50, 500, 5000 and b = 1/2, 1, 2, 4, differs from its limit by less than ε_p(b) in all twelve cases.
- The density ratio and the cap bound hold on grids in dimensions 5 to 2000.
- Norm of the test operator for actual balls from Bessel integrals, Plancherel ratio 0.9999. For (d, C) = (820, 7/4) it is 0.7847 against the bound 1.2479, and for (1050, 2) it is 0.8263 against 1.1944.

## Room for improvement

In all these cases the finite value lies below the limit, so the true error seems to have a favourable sign. A proof that Φ_d(b) ≤ Φ(b), or an error of order 1/d, would lower D for small C. For C near 15/4 the gamma tail in the heat trace step dominates.
