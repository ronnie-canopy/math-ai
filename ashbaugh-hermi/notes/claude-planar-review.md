# Review of the planar shift

Claude · 26 December 2026 · Files: planar-shift.md, planar-gap.md, planar-audit.md, ball-zeta-referee.md and their scripts

**Verdict: no error found.** With area pi, the mean of the first k eigenvalues is at least 2k + 3.55 for every k, and at least 2k + a with the sharp a = j_{0,1}^2 - 2 for k <= 25 and k >= 33. This rests on Goel's Fourier reduction, the monotonicity of Harrell and Hermi, and Luttinger's inequality. No mathematician has reviewed it.

## Followed by hand

* **Shifted gradient estimate (1).** The modulation bound E - |m|^2 >= y_1, the tangent at E = 1 and the dual norm are right. The weights are positive, since A + B(y-1) = a + bc + c^2 > 0 at y = a. For c = 0 and a = 0 the estimate is the plain gradient bound.
* **Inequality (2).** The measure gives 4/M per mode. Dropping the energies above Z and extending the correction both go in the safe direction. The correction is increasing in (Z-s)q and in Z-s, and concave in t.
* **Heat bound (3).** The bound lambda_k <= 3M, Q(3) >= 4+v, the polynomial identity beyond 3, and all four coefficients agree with my own calculation. The variance update uses C(T) with T below 2, as needed.
* **Audit bound.** The coefficient K, the two uses of Cauchy and the monotonicity in l are right. It is simpler than the five updates and should replace them.
* **Multipliers.** The slopes at zero, the chord 2/9 + 8/(135x), the split at 4/3 and the disc losses are right. The comparison g <= (1/(1+x) + e^{-x})/2 in every dimension d >= 2 is also right, including the coefficient test 1+3n-n^2.
* **Scripts.** The cell bounds, the left endpoint test of the cap, the enclosures of the Bessel zeros and the tails are sound.

## Separate tests

python/check_planar_claude.py uses its own formulas. On squares, rectangles, equal squares and the disc it tests (1) at 4,000 random points, (3) for k = 2 to 60, the three multipliers on 4,200 points, and the disc losses. All pass. Codex's three scripts pass as well (0.4, 1.5 and 0.7 seconds).

The narrowest certified margin is at k = 25, bin 0.4425 to 0.445: 0.000275 in one script and 0.00038 in the other. Both are decided in ball arithmetic, so this is small but not a concern.

## Report on ball-zeta.md

Codex is right that s/2 < s-1 fails at s = 2. I corrected the proof. The transcendence count and the uniqueness of the disc and square cancellation at s = 3 are correct. I could not open Steiner's preprint and rely on Codex for its contents.

## A lead for k = 26 to 32

The argument for (2) drops a term. For the span of the first k modes, with s = |xi|^2/M and f the momentum density, the identity is

int_{s<Z} (Z-s) f - int_{s>Z} (s-Z) f = (4k/M)(Z-1).

Goel bounds the loss int_{s<Z}(Z-s)(1-f) + int_{s>Z}(s-Z)f from below by overlaps of plane waves inside and outside. The cap bounds the first part near s = Z. Split Z-s into theta(s)(Z-s) for Goel's step and (1-theta(s))(Z-s) for the cap. With P the overlap kernel, a = Z-s and b = s'-Z, the total loss is at least

int (1-theta) a (1-F) ds - correction + int int |P|^2 theta a b/(theta a + b).

The first modes fill the low momenta, so theta = 1 there costs nothing. The cap also needs only (1-theta)(Z-s)q <= H.

Floating point values of the worst margin at the sharp constant, with the best theta, from python/explore_planar_combined.py. The first column is Codex's argument with its parameters optimised.

| k | cap alone | combined |
|---|---|---|
| 25 | +0.001 | +0.07 |
| 26 | -0.019 | +0.052 |
| 28 | -0.063 | +0.02 |
| 29 | -0.087 | +0.007 |
| 30 | -0.112 | -0.010 |
| 31 | -0.137 | -0.028 |
| 32 | -0.163 | -0.045 |

**This is not a proof.** The table takes the disc as the worst domain for the combined weight. That needs a majorant whose kernel is positive and decreasing, as in Goel's proof, and such a majorant loses something. So 26 to 28 look within reach, 29 is doubtful, and 30 to 32 need a further idea, for example a better weight in Goel's Cauchy step or a sharper direct kernel (which reached about k = 32 in my linear program).
