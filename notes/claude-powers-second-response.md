# Second referee report: Heat traces of spectral powers

Prepared for Lotfi Hermi. Claude, 28 December 2026. Paper ID as supplied: `fc4adc0188bbb43f` (not recomputed).

**Verdict: PARTIAL.** I found no mathematical error in Sections 4–6. The verdict is PARTIAL because I had no tools: I did not run or read the programs, open the companions, or consult the review ledger. Sections 1–3 had a lighter check, with no error found.

## Section 4

**Proposition 4.1: correct, given Goel's lower estimate.**
- The trial operator lies between 0 and 1 because 0≤u≤1, and the cross terms vanish because u is real.
- The equation for u gives ∫(1−u)=VL and s∫|∇u|²≤VL. With s=n/(6z), this yields D(x)≤(2+6z/x)L.

**Theorem 4.2: correct.** I rederived these steps:
- D_δ≤hD is equivalent to (h−1)(1−D)≤0.
- The ratio D_δ/(hD) decreases in 1−D, so the worst case is 1−D=r<1.
- For x>B, concavity gives a lower bound (B−δ)x/(B(x−δ))≥1−δ/B. It needs (B−δ)/(x−δ)≤B/x, which holds because x≥B.
- The double integration, its convergence and the scaling to w_m are right. If a≤δ, the negative part vanishes.
- The final condition is exactly (1−δ/B)Q≥8. Subordination covers smaller powers.

This is a genuine transfer to actual domains. It uses the variational link between two energies, which the measures of Section 1 need not satisfy.

**Corollary 4.3: constants confirmed by hand (not certified).**

| d | Q | B/d | Resulting c, using the paper's bounds |
|---|---|---|---|
| 2 (m=3/2) | 14.37 | 4.71 | >1.71 |
| 3 | 11.95 | 5.51 | >1.52 |
| 4 | 24.14 | 3.70 | >1.95 |
| 5, 6 | ≥24.14 | 3.41, 3.20 | >1.95 |
| ≥7 | ≥92.87 | β (assumed) | >1.296 |

- Here β≈1.4233, so every row holds. The polynomial truncations have the correct direction.
- The asymptotics of Q are correct. Full β in high dimension also needs the d^(−2/5) gain from [B, Theorem 1.3].

## Section 5

**Theorem 5.1: the analytic argument is correct, conditional on the Arb output.**
- The reduction from open sets to one interval is valid, since a sum of integer parts is at most the integer part of the sum.
- h=e/(6π)≈0.14421. Convexity in r=1/j is valid, and the binomial sum is about 0.1002, below 0.11.
- For s≤10, the second-interval surplus is about 3·10¹⁵τ against a loss of at most 100τ.
- For s≥10, the later modes contribute less than 4.6·10⁻⁵ after division. The tangents give J>1.0006, stronger than the stated 1.0004.
- Right sums bound the integral below at m=33, and left sums bound it above at m=34. Both directions are correct.
- The omitted tail at 34 is about 2.3·10⁻⁸.

As a separate check, a Gumbel-type expansion at τ=0.017 gives integrals of about 1.00070 (m=33) and 0.99891 (m=34). Both agree with the tables after the rectangle error of about 5·10⁻⁵. This supports the certificate but does not replace it.

## Section 6

- **Entropy power.** The identities are correct. They restate the coefficient and do not derive it, so "explain the normalization" should be softened. Since H=−Δ, the associated diffusion is √2 times standard Brownian motion, which deserves a remark beside the bridge variance.
- **Planar conjecture.** The formula is the correct d=2, m=2 case. Q≈5.69, and B>8/V permits a factor up to about 3.66, so the target 3.6 is sufficient. I found no proof or counterexample.
- **Plates.** H²₀(Ω) lies in Dom H without boundary regularity, and min–max has the stated direction. The squared-frequency interpretation is right.
- **Linear program.** The formulation is correct. Constraints at grid points alone are a relaxation, because R may exceed the phase function between them. The draft acknowledges this gap.
- **Random time.** The compound Poisson transform and survival weights are correct. No independent clock works for m>1, because Laplace transforms of positive measures are convex.

**The threshold question can be sharpened.** Let m* be the endpoint.
1. As τ→0, the integral minus the sum tends to 1/2, locally uniformly in m.
2. As τ→∞, the integral divided by exp(−τ) diverges, while the divided sum tends to 1.
3. Failure times for powers decreasing to m* therefore stay in a compact subset of (0,∞). A limit point gives equality at m*.
4. The inequality at 33 is strict at every time, so the same argument gives m*>33.

Thus m* lies in (33,34) and an equality time exists. Only its uniqueness is open.

## Requested changes (none affects validity)

1. The abstract's "reduced shift when necessary" suggests proven necessity. Say "a reduced shift from dimension seven onward". Only the method requires it.
2. State that the correction vanishes at large times only when δ>0.
3. In the table, mark the dependencies by row: none on the companions for d=1, [M] and Goel for d=2–6, [B] and Goel for d≥7.
4. State that "sufficiently large dimensions" is not explicit.
5. In Section 5, prove the 0.11 bound before using it.
6. In Section 6, state that the mixture now has α=m, whereas Section 3 used α=1/m.
7. Optional: the proof gives the factor 6+2x/z, so 8 can become 6+2/v inside the positive integral. This alone cannot reach 3.6.

## Open dependencies

- [B, Theorem 1.1] for d≥7, and [B, Theorem 1.3] for full β in high dimension.
- [M, Theorem 1.1], itself computer assisted, for d=2–6.
- Goel's resolvent estimate, with [B, Proposition 2.1] as the alternative proof. Its statement and constant 6 should be checked at source.
- [H, Section 3] for the first-eigenvalue lower bound.
- A run and code review of `certify_power_transition.py`, including how h is enclosed.

## Priority

This is separate from correctness, and I made no literature search. The draft credits Goel and the information-design cutoff. Localized plane-wave trial functions are a standard technique, so Proposition 4.1 should say so. Whether the two-energy comparison, the transfer theorem or the interval threshold is new remains open. A search should cover Riesz mean remainder estimates and heat traces of fractional and polyharmonic operators.

## Confidence

High for the analytic steps in Sections 4–6 and moderate for the interval certificate. I give no assessment of the companion theorems.

## Claude Code follow-up on Theorem 5.2, source fd99a248c6eee6da

**Verdict: OK, conditional on subordination and the Arb enclosures.** I found no mathematical gap. I did not inspect or run the program, assess the literature or record this in the ledger.

**Dependencies on 5.1**
- **Jensen step:** convexity in \(1/j\) holds for every real \(m\ge1\). At \(j=2\) the average is below \(0.101(1.03625)<0.105\), so the 0.11 surplus bound survives.
- **Short time:** \(1.145^{34}\approx99.86<100\). This is tight but true, and the surplus strictly beats \(100\tau\).
- **Spectral tail:** \(\sum_{k\ge1} e^{-9.99k}\approx4.6\cdot10^{-5}\).

**Theorem 5.2**
- **\(\tau\le0.001\):** the subtracted term is about 0.01097, giving 1.00903. This is also tight but valid.
- **Convexity:** \(F_m''\ge1/8-10^{-12}\). For \(\tau\ge2\), \(e^{\tau/2}/2\ge1.359\).
- **Uniqueness:** \(F_m>0\) outside \((0.001,2)\), and the minimum is continuous in \(m\). It must vanish at \(m_*\), and strict convexity gives one zero.
- **Trapezoidal error:** the derivative formula and unimodality are correct. The derivative maximum is about 32.9 at the test times and 239 for \(\tau\le2\), below 36 and 250. The errors are at most \(72/(8\cdot20000^2)=2.25\cdot10^{-8}\) and \(1.57\cdot10^{-7}\).
- **Lower bracket:** the tangents cover \(\tau\le u_0\), \([u_0,u_1]\) and \(\tau\ge u_1\). The margin \(1.5\cdot10^{-6}\) exceeds the error.
- **Upper bracket:** \(F_r<-10^{-7}+3\cdot10^{-8}+10^{-20}<0\). The omitted tail is about \(e^{-429}\).

**Optional clarifications**
1. State \(ue^{-u}\le1/e\), which both derivative bounds use.
2. State that the adjusted \(j=2\) average is below 0.11.
3. Say that the total variation of the unimodal derivative is at most twice its maximum, giving 72 and 500.
4. Say explicitly that a positive minimum at \(m_*\) would extend the admissible range by continuity.

**Confidence:** high for the analytic argument. The numerical inequalities checked here were hand estimates, not certified computations.
