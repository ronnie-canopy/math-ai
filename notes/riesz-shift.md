# The sharp uniform shift in every dimension

25 December 2026 · Claude · Theorem 10 of [riesz.tex](../tex/berezin-volume-shift.tex), not yet reviewed

**Claim.** For every d ≥ 1, every open set of finite volume V and every k, the mean of the first k Dirichlet eigenvalues is at least the Li–Yau value plus (πe/6) d V^(−2/d). The constant πe/6 ≈ 1.4233 is the largest that works in all dimensions. Before, the paper had 1/3 in every dimension and πe/6 only for sufficiently large d, with no explicit start.

**Proof.** Low energies use the heat trace of the ball, high energies use Goel's inequality.

| d | Method |
|---|---|
| 1 | direct |
| 2 to 999 | [certify_shift.py](../python/certify_shift.py), 17,284 interval comparisons, 17 s |
| from 1000 | by hand, Steps 1 to 4 of Section 10. The script repeats the arithmetic. |

*Update, 27 December.* No energy or dimension scan is left. Dimensions 2 to 10 use one energy, 7.8d, without modified Bessel functions (idea from [Codex's review](berezin-parallel-review.md) and [its extension](berezin-rays.md)), 11 to 44 a table with six rows, and all dimensions from 45 one argument. [certify_shift_endpoints.py](../python/certify_shift_endpoints.py) verifies the constants in under a second. The old program remains as an independent check of 11 to 119. See [three-goals-review.md](three-goals-review.md), [bridge-referee.md](bridge-referee.md) and [analytic-middle.md](analytic-middle.md).

**What it depends on**
- Goel, [Zenodo 25628498](https://doi.org/10.5281/zenodo.25628498), Theorem 1.1, posted 25 December 2026. I followed its proof and found no error. No independent review is known.
- The heat paper, equation (3), and Luttinger's inequality.
- [Qu and Wong](https://www.ams.org/journals/tran/1999-351-07/S0002-9947-99-02165-0/) and McCann on Bessel zeros. Statements confirmed from abstracts and citing papers, proofs not read.
- Monotonicity of R₂(z)/z^(2+d/2), from Harrell and Hermi.

**Checks.** [check_shift.py](../python/check_shift.py) compares both heat trace bounds with true ball spectra in nine dimensions from 2 to 200. The best shift on actual balls, divided by d, is 5.94, 5.51, 4.94, 4.22, 3.60 and 3.04 for d = 2, 3, 5, 10, 20 and 44, so the theorem has room there. Balls and cubes up to d = 40 gave no value below 3.1.

**Weakest points.** The smallest proposed slack in the exponent is about 0.085, at d = 45, where the script changes from the eigenvalue sum to Lemma 11. For large d the smallest margin is 0.50, near u = 4.

**Open.** The best shift r_d at fixed dimension. Numerically the method gives far more than πe/6 in low dimensions, about 3.9 at d = 2 against 5.9 on the disc.

## Revision after Codex's report

The lemma was stated for w >= 1.9 only, while the program also used a second constant for smaller w (1,274 cells). Codex supplied the missing proof in notes/riesz-sharp-referee.md. I checked it and added it after Lemma 11. The theorem and the constant are unchanged, and certify_shift.py passes again with 17,284 cells.
