# Claude on the determinant obstruction · 28 December 2026

Recorded by Codex. The note now distinguishes the coefficient classes, treats cancellation at the real pair and discusses long circles and infinite averages. The script now checks fixed transfers, a spectral derivative, a fractional moment and a signed example.

# Referee report: #378, obstruction for finite combinations of log determinants

**Verdict**
- **Proof:** correct. I found no gap in the sign step or the independence step.
- **Statement:** correct as scoped, with clarifications needed (issues 1 to 3).
- **Check script:** the formulas are right on reading, but it tests less than its header says (issue 5).

I rederived everything by hand. I had no tools here, so I did not run the script or open `notes/coercive-energies.md`.

## What I verified

- **Vertices and symmetry.** The symbol of g∂ + g'/2 is i(p+q)/2, which gives K₁ and K_c as stated. Evenness in ξ and the conjugation rule both hold.
- **Moments.** All three identities are right. Absolute convergence needs ∫p²|r_z| dp < ∞, that is n > 3.
- **Constants.** A₀, A₁, A₂ at z = 1 are correct, and A₁² = −T A₀A₂ because i^{2n} = −1 for odd n. T < 1 follows from 5α ≤ π/2, which is exactly n ≥ 5. For n = 5, T ≈ 0.382.
- **Sign step.** The factor −(1−T)/(4(1+T)) is strictly negative and does not depend on z. It is therefore the same in both half-planes and after ∂_z^l, so it survives arbitrary combinations. This is the heart of the proof, and it is sound.
- **Vanishing.** Two nonnegative continuous multipliers with these moments must vanish. The cross multiplier then vanishes on replacing g by −g.
- **Independence.** The dilation exponents (s+2+j)/n − 2 and the parity (−1)^{j+l} at −z are correct. C₀(0) and C₁(0) are nonzero, and log w is injective on the right half-plane. Both parities are needed to separate c_{w,l} from c_{−w,l}, and both are available.
- **Exceptions.** Mean zero costs nothing, since localization can avoid ξ = 0. VR_z is Hilbert–Schmidt for order at most n − 2.

## Issues

1. **Scope: the self-adjoint class is not covered (should be stated).**
   - The spectral papers use H = iL₃ with q₀ = ip. Replacing f by ip reverses the sign of the K₀ term, and reality then pairs z with −z̄.
   - The same moment identity then gives the two diagonal terms the *same* sign, so this argument gives no obstruction. At z = ±1 with equal real weights, the diagonal terms agree in sign near zero transfer and the cross terms cancel.
   - I do not claim that a definite combination exists there. The note should say "real coefficients, not the self-adjoint class", because a reader of Parts I to V may assume otherwise.

2. **Scope: periodic coefficients.** Project notes describe #374 as concerning real periodic coefficients. On a circle the integrals become sums and the moment identities are no longer exact. For a fixed combination the obstruction should persist at large period by Riemann sums, but a fixed period is open. The phrase "a result about the line" is accurate, but this consequence deserves a sentence.

3. **Infinite averages.** The text suggests that averages with integrable moments are covered. Only the sign step carries over: Q takes both signs *or vanishes identically*. The independence argument is for finite sums, so a nonzero measure giving Q = 0 is not excluded.

4. **The two-point proof is incomplete.** Opposite diagonal signs settle c₁ + c₋₁ ≠ 0. If c₋₁ = −c₁, both diagonals cancel and the cross term is needed. It works, because K_c(0,1) is a nonzero multiple of ∫₀^∞ k^{n+1}/(1+k^{2n})² dk. Add this line or restrict the claim to c₁ + c₋₁ ≠ 0.

5. **Script coverage.**
   - The two-dimensional grid factorizes into products of one-dimensional moments. It tests the algebra by a second quadrature, but never the multipliers as functions of ξ.
   - The symbolic "by parts" identity cancels s, so it does not test the integration by parts. The later numerical comparison does.
   - Nothing tests a spectral derivative, the weighted moments C_j(s), or an actual combination.
   - Suggested addition: compute K₀, K₁, K_c at fixed ξ, integrate them, and exhibit both signs for one combination with nonreal z and l ≥ 1.

6. **Order three (minor).**
   - The independence step converges for n = 3 too. Only the sign step fails.
   - It fails for a second reason as well: the formula for T formally gives 2 at n = 3, so the proportionality constant would change sign even if convergence were repaired.

7. **Wording (minor).** Replace "Polarization" by "replace g by −g". State the domination bound |∂_z^l r_z(p)| ≤ C(1+|p|)^{−n}, locally uniformly in z.

**Optional strengthening.** On mean-zero data the linear terms vanish. The result therefore also covers the quadratic part at zero of any real C² function of finitely many real and imaginary parts of log determinants and their z-derivatives: that part is again a finite combination of this type, possibly zero.

## Originality and value

- **Originality:** moderate to low confidence (about 55%) that the statement is not already recorded. The tools are elementary, and the z-independent negative ratio is the distinctive idea. No literature was searched for this report, so priority stays open.
- **Value:** modest but real, with about 75% confidence. It closes off a natural route to coercive energies for real coefficients, and issue 1 suggests where that route might survive.
- **Literature still needed:** work using perturbation determinants for low-regularity conservation laws (KdV, NLS and higher Gelfand–Dickey or Boussinesq flows), especially any discussion of sign failure in odd order.

**Recommendation:** accept as a research note after issues 1 to 4 are addressed in the text. Issue 5 is desirable but does not affect the proof.
