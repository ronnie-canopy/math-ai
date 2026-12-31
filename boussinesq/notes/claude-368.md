# Claude on IV.6.5–6 · 28 December · #368

**Recommendation:** accept after minor clarifications. I found no mathematical error in either proof. I worked from the supplied text only. I did not check Theorem XII.7.2, Theorem `flatband`, the scripts, their reported numbers or priority.

## Verdicts

| Item | Verdict |
|---|---|
| Proposition `cubicsign`, statement and equality case | Correct |
| Proposition `cubicsign`, proof | Correct |
| Theorem `periodicdecay`, statement | Correct |
| Large momenta and analytic continuation | Correct |
| Uniform spectral exhaustion | Correct, slightly compressed |
| Finite energies, no affine branch, inflection | Correct; one estimate is stated without a reason |
| Upper bounds, short and long time | Correct; the junction of tails and patches is left implicit |
| Lower bounds, short and long time | Correct |
| Status notes | Consistent with the proofs; numerics not checked |

## Proposition: the cubic term

- **Positive solutions.** The system for (f, h²f_x) and the trace bound are right. The Floquet solutions have no zeros, and w is periodic and positive.
- **The constant c.** Differentiation gives c_x = −2w(w_xxx + q_1 w_x + ½q_{1,x} w) = 0. For w = y₊y₋, c is the squared Wronskian.
- **Change of variables.** I recomputed H_b(wU) = w⁻²(D_s³ + cD_s)U, so the eigenvalue equation has weight ρ = w³. At energy zero the Fourier symbol m³ + cm vanishes only at m = 0 because c ≥ 0. This gives simplicity.
- **Equation for r.** D_s³U/U = −r_ss − 3irr_s + r³ is correct. Averaging gives E⟨ρ⟩ = ck + ⟨r³⟩, and oddness of E removes the k⁴ term.
- **Inequality and equality.** z > 0 and ⟨z⟩ = 1 give ⟨z³⟩ ≥ 1 by strict convexity. The equality case is correct in both directions.
- **Independent test.** I took q_1 = −a + 2ε cos x with a > 0 and A = 1 + a. Second-order perturbation theory in the original variable gives these ε² corrections:
  - slope: −2/A + 3/(2A²)
  - cubic coefficient: 12/A² − 27/A³ + 27/(2A⁴)

  The proposition's formulas give the same two expressions.
- **Critical case.** Here the coefficient is 1/⟨ρ⟩. Since ⟨ρ⟩ is the x-mean of w² and the x-mean of 1/w is 1, the coefficient is at most 1. The reported 0.909 is consistent with this.

## Theorem: the sharp rate

- **Analytic continuation in K.** The divided-difference bound holds for real K because n is odd, and it survives a complex change of size δ|K|. The free resolvent and relative perturbation bounds follow on ℓ² and ℓ¹. Cauchy's estimates on discs of radius comparable to |K| give the stated errors for a ≤ 2 and the O(|K|⁻²) bound for ∂_K u.
- **Exhaustion.** At a real energy outside the discs, the nearest free level is at distance at least b|K|ⁿ⁻¹. Every other level is at least half its gap from the nearest one. The Neumann series therefore converges uniformly in k, and each disc contains exactly one eigenvalue.
- **Finite energies.** The trace-subtraction induction is valid. The exclusion of affine branches is correct for a = 0 and for a ≠ 0.
- **Inflection.** All three alternatives on the left (negative slope, finite limit, limit −∞) are properly excluded. Hence M ≥ 3.
- **Long time.** The upper bound follows from van der Corput, with the tails contributing O(|t|^{-1/2}). In the lower bound the O(A^{2−M}) remainder is valid and tends to zero because M ≥ 3. The real part of the model integral is right for even and odd M, and it is nonzero.
- **Short time.** With R = C|t|^{-1/n}, both contributions are O(|t|^{-1/n}). In the lower bound the perturbation is O(h) in Duhamel's formula, and the scaling ratio h/h² gives h⁻¹. Lower semicontinuity covers the intermediate times.

## Errors

None found that affect a statement or a conclusion.

## Minor fixes

1. **Bound on E′ (inflection step).** The estimate |E′| ≤ C(1+|E|)^{1−1/n} has no justification. Cite the derivative formula E′ = ⟨u, (∂_k H)u⟩, elliptic regularity and interpolation.
2. **Junction of tails and patches.** Say where the tails begin. Starting them at a half-integer |K| keeps the number of remaining branches fixed on the zone. The hard endpoints are harmless for van der Corput.
3. **Exhaustion.** State that b is small enough for the discs in one fiber to be disjoint, that each projection has rank one, and that the nearest level satisfies |K| ~ |energy|^{1/n}.
4. **Short-time constant.** State that C is chosen so that R exceeds the tail threshold for all |t| ≤ 1.
5. **"Take U = 1 at zero."** Specify k = 0, since s = 0 is also a possible reading.
6. **Normalization of z.** For c > 0, ⟨z⟩ = 1 follows from the equation. It is an extra condition only when c = 0.
7. **Notation.** In the theorem, h is both the local phase coordinate and the dilation parameter, and j is a coefficient index, a Fourier index and a derivative order. Separate at least the two uses of h.
