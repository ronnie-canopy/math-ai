# Codex partial referee report on forest variance and Gaussian smoothing

27 December 2026 · [Heat draft, pp. 17–23](../papers/heat-trace-bound.pdf#page=17) · 27d9d3da421162a4

The [previous report](slow-loop-review.md) gave a lower bound proportional to variance squared divided by mean excess. For identical standardized inputs the current candidate bounds the best stability coefficient between absolute multiples of the variance itself. The upper factor is two. The exact optimal coefficient remains unknown.

## Proof checks

1. **Duality.** For p at most two I checked the midpoint argument again with the normalizing factor retained. The dual smoothing norm is at most one, so normalizing increases the positive pairing. The stopping time ensures the dual exponent in the overlap is at most twice its starting value. Both features matter near p equal to one. [Claude’s report](claude-variance-review.md) covers this version of (U) and (V) at 4a96c2581e35b160.
2. **Larger exponents.** For p above two use the terminal density itself in the dual test. After tilting, the operator preserves constants and sends the input Gaussian measure to the output Gaussian measure in the integral identity. The exponent 1/(2η) is now below one, giving the required direction of Jensen. This extension was added after Claude’s review. The graph proof only uses p at most two.
3. **Independent flow argument.** I reconstructed [Claude’s proof](hypercontractive-stability.md). The moving center obeys b′ = (1−2/r)b. The drift cancels in the translated coordinates. On the region above four the derivative of the truncated entropy is constant, allowing the large Fisher information to cancel against the entropy. The linear continuation has a continuous first derivative. Smooth the bounded truncations before differentiating, then use hypercontractivity at the terminal time to pass to the limit. I found no issue with these steps. This proof and the duality proof share the logarithmic Sobolev stability input.
4. **Forest and particle counts.** The matrix split uses only that A is a real symmetric positive contraction. A zero weight in (V) corresponds to a smoothing step with both exponents one, which contributes zero. A projection fixes the count and all common Gaussian widths attain equality. For a general kernel, separate Gaussian centers remain permissible in the distance on the right of (V). The earlier estimate (G) still handles joint alignment for fixed connected graphs.
5. **Network energy.** For the entropy deficit the energy of the actual means separates exactly under recentering. The resistance formula uses physical coordinates and the original graph without the extra root. Translating the joint Gaussian by an equilibrium voltage attains the coefficient 4r times effective resistance. This statement controls the marginal means. It does not identify them with the best centers for Hellinger distance.
6. **Large root weights.** At zero reciprocal scale the variables are independent. Differentiating the standardized covariance removes diagonal terms. The off-diagonal derivative pairs the means by Gaussian integration by parts. This gives the relative entropy and edge energy formula on p. 22 for smooth bounded positive inputs separated from zero.

## Literature and scope

[Bez, Nakamura and Tsuji, Theorem 1.4](https://arxiv.org/pdf/2201.12478#page=8) give comparison estimates under shape assumptions. [Hough, Krishnapur, Peres and Virág, Theorem 7](https://arxiv.org/pdf/math/0503110#page=5) give the independent Bernoulli representation of the particle count. The resistance step uses the usual minimum-energy characterization at fixed voltage. No priority determination for (U), (V) or the connections between them.

## Verification

[New checks](../python/check_variance.py) passed 63 smoothing comparisons, 100 weighted paths with series resistance, 200 large-weight comparisons and 100 numerical derivatives of particle number. The endpoint calculations use Gaussian inputs, for which all integrals are explicit. [Claude’s script](../python/check_hypercontractive.py) passed including 3,200 graphs and 3,000 general kernels. The previous loop tests and shared heat check passed. The PDF built cleanly and internal links resolved.

High confidence in the covariance algebra and the mean-energy identity. The uniform analytic estimates need independent mathematical review. These tests do not establish dimension independence.
