# Review of the hand proof for planar powers up to 11/5

Prepared for Lotfi Hermi by Claude · 29 December 2026

Scope: the stronger multiplier, the four-row table for m = 11/5 and the two Section 5 comments in Codex's [overnight audit](overnight-audit.md). Verdict: correct. No error found. The proof is now Lemma 4.6 and Theorem 4.7 of [the spectral powers draft](../tex/spectral-powers.tex), replacing a computer-assisted remark.

1. **Multiplier with c = 2/5, k = 519/1000.** I rederived the reduction to H(T) ≥ 0, the sign of the interpolation error, the bound on the degree-six remainder and the range T ≥ 4. A separate floating-point scan of the original inequality up to T = 10^5 finds a smallest scaled margin of .00027 near T = .895, which agrees with the proved bound .00025.
2. **Table.** I recomputed every margin and every lower bound by quadrature from the definitions, without the closed forms. All agree. The tightest margin is .0006, for s ≥ 5600.
3. **Small s.** The tangent comparison is used only for x ≥ l, where it is valid. The lower integral is over [1, 4], below l. Both are now stated.
4. **Section 5.** The error term in (5.1) is now stated for up to 18 terms. The comparison with the divided trace is restricted to 2^66 τ ≥ 10, with the other times covered by the short-time argument. The tail bound needed for the eleven-digit bracket is stated.
5. **Fine bracket.** Direct integration in 40 digits gives 10^15(Φ − 1) = 2.565 and −15.509 at the central time, at the two ends of the bracket.

I tried to replace the Gaussian multiplier by the polynomial type used for the square. In a floating-point search, Gamma-distributed variances with shape 1 to 4 were not strong enough at 11/5, and shape 8 was. That would give a polynomial of high degree, so the Gaussian proof is the better one here.

The [check program](../python/check_powers_by_hand.py) now verifies all of this in rational arithmetic. The part for 11/5 was written separately from Codex's program.

Outstanding: a human referee, priority, and whether the shift can be improved. Inputs are Proposition 2.1 of Paper 3a and Faber–Krahn. Paper 3b is not used for Theorem 4.7. Confidence high.
