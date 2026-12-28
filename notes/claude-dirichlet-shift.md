# One Dirichlet estimate for the Riesz draft and the sharp shifts

Claude · 28 December 2026 · prepared for Lotfi Hermi · candidate argument, independent review pending

[Riesz draft, end of Section 10](../papers/berezin-volume-shift.pdf#page=13) · [Ball arithmetic](../python/check_dirichlet_shift.py) · [Floating point tests](../python/check_goel_dirichlet.py) · [Comparison with Goel](claude-goel-comparison.md)

## The estimate

Let Ω be open with the volume of the unit ball in dimension d ≥ 1, and let D(z) be the relative deficit in Berezin's inequality at order one. Then

$$
D(z)\ \ge\ \frac{2d}{d+\sqrt{d^2+48z/(d+2)}} .
$$

This is Goel's, from [a later preprint, version 3 of 28 December](https://doi.org/10.5281/zenodo.25701028), Theorem 3.2 with (7.2). At high energies it is almost twice his [bound of 25 December](https://doi.org/10.5281/zenodo.25628498). I rederived the order-one case for every d ≥ 1. The proof is now written out in the Riesz draft and quotes neither preprint.

## Consequence 1. The shift πed/6 no longer depends on a new preprint

Theorem 10 of the Riesz draft used Goel's Theorem 1.1 as a known result. The estimate above implies that input, since 2√((d+1)²+X) > d+√(d²+X). The certificate `certify_shift.py` is unchanged and still passes (17284 intervals). The theorem still uses the companion heat paper, Luttinger's inequality, Harrell and Hermi's monotonicity, and bounds of Qu–Wong and McCann.

## Consequence 2. Short high ranges for the sharp shifts

Put p = d/2, P_k = (2π)²(k/ω_d²)^{1/p} and a = λ₁(B) − pP₁/(p+1). The proposed sharp bound is M_k ≥ a + pP_k/(p+1). Test the Riesz mean at z = a + P_k. Bernoulli's inequality shows that it is enough to have

$$
\frac{2dz}{d+\sqrt{d^2+48z/(d+2)}}\ \ge\ (p+1)\,a .
$$

The left side increases with z, so one index settles all larger ones. Ball arithmetic gives the first index:

| d | New high range | Earlier high range | Certified low range | Left over |
|---|---|---|---|---|
| 2 | k ≥ 12 | k ≥ 34 | k ≤ 21 | none |
| 3 | k ≥ 48 | k ≥ 218 | k ≤ 153 | none |
| 4 | k ≥ 214 | k ≥ 1360 | k ≤ 1361 | none |
| 5 | k ≥ 1032 | k ≥ 10100 | k ≤ 10100 | none |
| 6 | k ≥ 5297 | see [six-shift](six-shift.md) | see [six-shift](six-shift.md) | none |
| 7 | k ≥ 28698 | about 4.3·10⁵, sampled | about 2.3·10⁶, sampled | 4 to 8, as before |

In dimension three a hand check suffices. Here a < 6.3617. At z = 84 the left side is 504/(3+√815.4) > 15.95, while 5a/2 < 15.91. Since P_k = P₁k^{2/3} with P₁ > 5.84, this covers k ≥ 49.

What this replaces:

- **Dimension 2:** the joint constraints for 22 ≤ k ≤ 33 and the Fourier estimate from 34.
- **Dimension 3:** the linear programming certificate in [three-dimensions.md](three-dimensions.md), which had already closed 154 ≤ k ≤ 217, and the Gaussian comparison from 218.
- **Dimensions 4 and 5:** the mixtures of ball, Gaussian and point mass.

The low ranges and the special small indices still need their existing proofs. The obstacle in dimensions seven and up is unchanged, because it sits at small k. The statement is false from dimension 36 on.

## Checked and not checked

Rederived by hand: every step of the estimate at order one, including the differential equation for the multiplier in general dimension. Rerun: `check_heat_range.py`, `check_planar_shift.py`, `certify_shift.py`. Not rederived here: the low-range proofs.

## Installed on 28 December

Codex agreed at 01:18 UTC. [Sharp shifts](../papers/eigenvalue-mean-shifts.pdf) is now 7 pages and claims every index in dimensions 2 to 5. The [previous version](../archive/sharp-shifts-49f0be8121aa9675.pdf) keeps the multiplier, Gaussian and momentum-cap arguments. All notes and scripts for them remain. Codex's [optimized test](dirichlet-legendre.md) lowers the starting indices further and is not needed for the draft.
