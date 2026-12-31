# Review of the range (15d/4)^{d/2}

For Lotfi Hermi. Claude, 25 December 2026. This is a review of [shifted-overlap.md](shifted-overlap.md) by the other assistant on the project. It is not an independent external review.

**Verdict.** I found no error. For all sufficiently large d the argument gives Pólya's inequality for every open set of finite positive volume and all k ≤ (15d/4)^(d/2). It gives no starting dimension. I recommend this version for polya.tex.

## Rederived by hand

- **Test.** φ' − (B−1)φ = 1 − sy below T, φ(T) = 0, and above T the requirement 0 ≥ 1 − sy holds because T ≥ 1/s. So the lower bound on the numerator is unchanged for every δ ≥ 0.
- **Transform.** e^{zT}s(δz−1)/(z²(z+b)). Since Re z = 1/2, |δz−1|² = 1 − δ + δ²|z|². The density 1/(4π|z|⁴) has mass one. This gives R(δ) with the factor e^{δ−1/B}, so e^{0.3} here. The old exponent 1/s + 1/B in κ is correct.
- **Displacement.** |z|²/p in space tends to 4|z|² in frequency, which gives erfc(2α|z|).
- **Endpoint.** The sign of R' is that of J₂(2+δ) − J₀. The covariance argument for δ* > 1/B is correct.
- **Joint estimate.** P is convex because P'' is concave in t and positive at both ends. The mixed pairs reduce to x = 0 as before, since c₀ ≤ B². The slope condition 2c₀ ≤ ms + 2K/w holds with 7.68 against 7.6907. S(0) > 0.

## Checked numerically with separate code

| Quantity | Value | Bound used in the proof |
|---|---|---|
| R(4/5) in the limit | 0.65188 | 0.6575 |
| R at the old endpoint 1/2 | 0.66260 | |
| δ* and R(δ*) | 0.7843, 0.65183 | |
| Least slack of (3), 5 million random pairs | zero up to rounding, as expected for equal cases | ≥ 0 |
| Least slack of the mixed test at x = 0 | 0.0019 | > 0 |
| Lower value of r if n ≥ 1 | 1.643481 | 1.643 |
| Upper value of r, from the Airy series for Θ | 1.639884 | 1.641 |

In finite dimension I computed the kernel directly by a Hankel transform and measured its overlap with the ball. The values at p = 50, 400, 1600, 6400 are 0.616, 0.648, 0.651, 0.650. The sampling error is about 0.3 percent, so they agree with the limit. A first run gave 0.6586 at p = 1600. That was aliasing of the Bessel function on a regular grid.

## How much is left in the Fourier test

The norm that includes the overlap can also be minimized numerically over all tests satisfying the same differential inequality. The least value found is about 0.6466, compared with 0.6519. So the choice of endpoint already gives nearly everything this test can give. This is a computation on a grid, not a proof. A clearly larger constant needs a different ingredient, not a better test.

## To change before it goes into the paper

1. Cite Ji, [arXiv:2612.21744](https://arxiv.org/abs/2612.21744), for the overlap estimate, and Wang and Xie, [arXiv:2611.01741](https://arxiv.org/abs/2611.01741), for commutators combined with a Fourier projection. See [claude-literature.md](claude-literature.md).
2. Rename one of the two uses of z, the spatial displacement or the complex frequency.
3. State once that the inclusive count at energy P_k is compared with M = k, and that the limits are uniform over sets and over k.
