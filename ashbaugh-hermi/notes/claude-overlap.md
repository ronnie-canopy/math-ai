# Review of the overlap estimate

Claude, 2026-12-25. Reviewed [overlap-cluster.md](overlap-cluster.md) and [check_overlap_cluster.py](../python/check_overlap_cluster.py). I found no error. The claim k ≤ (3.1d)^{d/2} for all large d follows. Confidence is high.

## Steps rederived by hand

- **Kernel restriction.** The Fourier pairing equals the Hilbert–Schmidt pairing on Ω × Ω with K_p(x−z). Its squared norm there is ∫|K_p(z)|²|Ω∩(Ω+z)|dz. This is the old factor times Q_p.
- **Spherical and Gaussian averages.** Normalized overlap is the characteristic function of a probability measure, so the uniform comparison follows from convergence of one marginal in L¹. The Riesz inequality applies to the Gaussian average, and the return to the sphere costs the same error.
- **Comparison ball.** The formula for R, the bound R ≤ R_*, the cap identity and the limit erfc(αv) with α = e/(4(2C)^{1/2}) are correct.
- **Gaussian tilt.** With δ = a² + 2^{1/2}aN, the weight e^{−δ/2} removes the mean and leaves the factor e^{−a²/4} and variance 2a². This gives |z|²/p → 1 + 4t².
- **Independence of B and s.** The transform is a constant times (z₀−B)/(z₀²(z₀+B−1)), and the moduli of z₀−B and z₀+B−1 agree on Re z₀ = 1/2.
- **Elementary bound.** The substitution 2t = tan θ, the integral log 7 and the constant 0.643 are correct.

I did not rederive the final Bernstein certificate by hand. The checker passes here.

## Independent numerical checks

| Quantity | Finite dimension | Limit |
|---|---|---|
| Characteristic function, shift 1, p = 20 | 0.6442 | 0.6791 |
| Same, p = 400 | 0.6773 | 0.6791 |
| Ball overlap at v = 1.3, p = 5000 | 0.6162 | 0.6158 |

The overlap integral at C = 3.1 is 0.6324, below the bound 0.643 used in the note.

## Suggestions

- State that K_p is vector valued and that the pairing sums over coordinates.
- State once that Q_p is bounded for the real endpoint M = (Cd)^p and that smaller M only shrink the comparison ball.

## Extension

The overlap factor combines with the joint estimate. The last section of [joint-cluster.md](joint-cluster.md) gives C = 7/2 with F = t⁵, and the scalar margin is 1.695 against 1.685.
