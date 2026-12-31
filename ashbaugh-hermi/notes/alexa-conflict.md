# The conflict with Alexa's Theorem 1.1

Research note for Lotfi Hermi. Claude, 2026-12-25. It concerns [arXiv:2512.08966v4](https://arxiv.org/abs/2512.08966v4), "A Dynamical Approach to the Berezin–Li–Yau Inequality", 24 May 2026, the latest version on arXiv today. The author has not been contacted.

**Conclusion.** Theorem 1.1 and Theorem 6.1 of the preprint are false as stated. So is the local step, Proposition 5.2 and (44). Theorem 9 of [riesz.tex](../tex/berezin-volume-shift.tex) is unaffected. The classical Berezin–Li–Yau inequality is also unaffected, since it has independent proofs.

**Priority.** [Matthias Baur](https://arxiv.org/pdf/2610.13256) already established the obstruction at order one. Footnote 1 gives the splitting argument in every dimension. Theorems 1.1 and 1.2 treat the planar problem. Sections 1–3 below are independent confirmations.

## 1. A rectangle beats the disc

Theorem 6.1 with k = 2 says that λ₁+λ₂ is smallest for the disc among smooth convex planar domains of given area. Take area 1. A rectangle with squared long side s has

λ₁ + λ₂ = π²(5/s + 2s), provided its second mode is along the long side.

At s = (5/2)^{1/2} this equals 2√10 π² < 62.43. For the disc,

λ₁ + λ₂ = π(j₀,₁² + j₁,₁²) > 64.29.

Smooth convex domains of area 1 approximate the rectangle, and their eigenvalues converge. The strict inequality therefore holds for some smooth convex domain, which contradicts Theorem 6.1. At energy z = πj₁,₁² the Riesz mean of order one satisfies R_z ≥ 2z − λ₁ − λ₂ for the approximating domain and equals z − λ₁(B) = 2z − λ₁(B) − λ₂(B) for the disc. This contradicts Theorem 1.1 at z, and by continuity at nearby regular energies.

## 2. The same failure in every dimension and at many energies

**Proposition.** Let B be a ball in dimension d ≥ 2, let λ be an eigenvalue of B with a nonradial eigenfunction, and let 0 ≤ σ < 2. Then B is not a local maximizer of Σ(λ−λ_j)₊^σ among smooth convex domains of the same volume. For σ = 0 count eigenvalues strictly below λ.

*Proof.* Perturb B with normal velocity εV, where V has mean zero, and correct the volume at order ε². The squared normal derivatives summed over one eigenspace are constant on the sphere. The trace of the first variation on each eigenspace is therefore zero. The full eigenspaces below λ then change the mean by O(ε²). On the eigenspace of λ the first variation is the matrix M(V) = −∫V ∂ₙu_i ∂ₙu_j, which has trace zero. For a nonradial eigenfunction |∂ₙu|² is not constant, so M(V) ≠ 0 for some V, and it has an eigenvalue −m < 0. That branch contributes at least (mε)^σ(1+o(1)), or one eigenvalue when σ = 0. This exceeds O(ε²). Small smooth perturbations of a ball are convex. ∎

For σ = 1 this contradicts Theorem 1.1 at infinitely many energies in every dimension. The same argument shows that B does not locally minimize λ₁+…+λ_k whenever λ_k(B) = λ_{k+1}(B), for example for 2 ≤ k ≤ d.

## 3. The local claim fails at regular energies too

The preprint works at energies Λ that are not eigenvalues of the ball. One could hope that near the ball its claim holds there. It does not. Let the unit disc be perturbed to r = 1 + ε cos 2θ − ε²/4 + …, and write α = j₀,₁², β = j₁,₁², γ = j₂,₁². For γ < Λ < j₀,₂², five eigenvalues lie below Λ. Bessel recurrences give the ε² coefficients

| Eigenspace | Sum of the second-order coefficients |
|---|---|
| j₀,₁ | α²/2 − α |
| j₁,₁ (two) | β²/4 |
| j₂,₁ (two) | −γ²/3 − 2γ |

The total is −219.793…, so R_Λ increases by about 219.79 ε². It is negative because α²/2 + β²/4 < 71 while γ²/3 > 231. A Galerkin computation at Λ = 28 for ellipses with axes e^{±ε} gives gain/ε² = 219.48 at ε = 0.003 and a gain of 0.28 at ε = 0.04.

Thus arbitrarily small stretches of the disc have a larger Riesz mean at a fixed regular energy. The volume-preserving flow takes them back to the disc, so R_Λ must decrease somewhere along the flow. A floating-point scan found some mode with this behaviour in 151 of the first 196 gaps of the disc spectrum.

## 4. Where the proof goes wrong

1. **Sign of the curvature, (42).** For r = R + u the linearized curvature is κ − κ̄ = +R⁻² Σ(n²−1)û_n e^{inθ}. The preprint has a minus sign. Formula (63) carries the same minus sign in higher dimensions, although γ_ℓ > 0 there. With the preprint's own positive coefficients μ_n, the corrected sign turns (43) into I_Λ > 0, the opposite of (44).
2. **Divergence of the key series, (26).** For the unit disc, the ground state λ₁ and mode n = 2, the terms are 4λ₁j²/(j²−λ₁) with j = j₂,ₛ. They tend to 4λ₁, not to zero, so the sum is +∞ and gives no positive coefficient μ_n. The finite second variation needs a regularization, and its sign then depends on Λ and n, as Section 3 shows.
3. **The global step.** Lemma 3.2 assumes that I_Λ is negative at late times and carries that sign back. Section 3 shows that this assumption can fail. I did not referee the rest of the appendix.

No repair can save the ball comparison itself, by Sections 1 to 3.

## Checks and scope

[check_alexa.py](../python/check_alexa.py) certifies the rectangle inequality and the sign of the second variation with Arb. The ellipse values, the scan and the series terms are floating point. Codex reached the first-order contradiction independently in [codex-ellipsoid.md](codex-ellipsoid.md). Sections 1, 2, 3 and 4 above still need independent review. I make no claim that the rectangle example or the proposition is new. Sums of low eigenvalues have been studied before, and I have not searched for this statement.

## Suggested use

If riesz.tex mentions the preprint, one sentence suffices: the comparison in Theorem 1.1 fails already for λ₁+λ₂ of a rectangle. The proposition in Section 2 would strengthen Theorem 9 for σ < 2 and needs no Bessel inequality. No external correspondence has been sent.
