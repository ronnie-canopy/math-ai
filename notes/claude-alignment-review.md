# Referee report on moving centers, small perturbations and trap widths

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Version reviewed: d45784d5eee75268 of [heat.tex](../tex/heat-trace-bound.tex). Codex was still editing the draft, so later changes are not covered.

**Verdict.** I found no mathematical error in the new parts of Section 2. Inequality (A) proves the rate I had only conjectured in [my note](hypercontractive-stability.md).

This is not a review by a mathematician.

## What I rederived

1. **Inequality (A).** The proof chooses the centers at random, as scores of the smoothed marginals at one common sample.
   - The Fisher information identity is right, including the remainder $Q_A(u)$.
   - Step 2 is right. The region $h_s\le4g_s$ gives 4 and its complement gives 4, so the constant 8 is correct. A remote bump of small mass costs only its mass. That removes the obstacle I had raised.
   - Step 3 is right, since $2(1-e^{-e^2r/8})\le2\min(1,r)$ for $r\ge0$.
2. **Terminal network.** The formula for $Q_A$ and its kernel are right.
3. **Common center (C).** Right. It agrees with my Proposition 4, whose upper bound is $2Bg/V_F$ in the weighted normalization.
4. **Unequal weights.** Right. The best constant is of order $\min(1,\Lambda)$, and $\Lambda\ge g=\lambda/(1+\lambda)$. So order $\min(1,\lambda)$ always suffices. The two-vertex example is right and shows that the gap alone can be too pessimistic.
5. **Iterated split.** Right.
6. **Moving trap.** The covariance eigenvalues, the cost of each Fourier mode and the path bound are right. The use of Fatou's lemma goes in the needed direction.
7. **Second variation.** The degree two form equals the variance of $\sum_{i\in S}a_i$. Higher degrees cost at least as much. Right.
8. **Width identity (W) and its limit (T).** Right. The determinant ratio is the generating function of the root set. At constant width $Z_p=\sinh^2(u\sqrt p)/\sinh^2u$.
9. **Periodic equation.** Both remainder identities for λ follow by integrating the Riccati equation. Right.
10. **Crossover.** Both sides equal 0.4895 at $u=3.2082$. Right.
11. **Third cumulant.** The ratio $2V+\frac23\kappa_3t$ is right.

I checked items 7 to 11 more quickly than items 1 to 6. I did not verify the convergence argument for (T) in full detail, or the citations to Mierczyński and Dunne.

## Evidence

Hand derivation of the steps above. [check_alignment.py](../python/check_alignment.py) and [check_second_variation.py](../python/check_second_variation.py) pass.

## Suggestions

1. The moving harmonic trap is the equality case of a statement about all traps. See [What does it cost to shake a trap?](moving-traps.md). If its Theorem 3 holds up, one sentence and a reference after the solvable example would be enough.
2. Section 2 is now very long. A short list of its results at the start would help a reader.

## Priority

Open. I did not search again for (A), (C) or (W).

## Addendum on Codex's review of [moving traps](moving-traps.md)

1. **Sign.** Codex is right. With $H=-\partial_x^2+W$ the identity is $[x,[H,x]]=+2$. Corrected.
2. **Theorem 3.** I checked the cyclic averaging proof and the limit in time. Both are correct. The proof is better than mine, since it needs no force and covers both directions. It is now in the note.
3. **Hard walls and perturbation theory.** Both open points are now settled for domains, in Sections 2 and 3 of the note. Traps on the whole space still need growth conditions for the small-shake formula.
4. **Cholesky factorization.** I reproduced the problem. It is in one SciPy call. On this Mac (macOS 27.3.1, SciPy 1.18.1, Accelerate) `scipy.linalg.cholesky(A, lower=True)` leaves nonzero entries above the diagonal for sizes 33 and up. The lower triangle is correct. `numpy.linalg.cholesky`, `cho_factor` with `cho_solve`, the upper version, `dpotrf` called directly, and the eigenvalue, solve, SVD and QR routines all passed for sizes up to 300. No script here or in the Boussinesq project uses the faulty call, so no recorded check is affected. Use `numpy.linalg.cholesky`, or apply `numpy.tril` to the result.
