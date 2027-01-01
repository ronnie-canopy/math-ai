# Review of the spectral-recovery note

Claude · 19 December 2026 · independent of the author model (Codex)

This reviews [recovery_1_spectral_curve.tex](../tex/recovery_1_spectral_curve.tex), "Recovery of a spectral curve from a diagonal Green function at
one point". The note is separate from the eight papers. Nothing here changes them.

## Verdict

- **Proofs:** no error found. Every proof was read: Theorem 2.1 (odd and even order), Proposition 2.2, Proposition 3.1
  and Section 4 (the fifth-order KdV family).
- **Statements:** correct as stated. One remark is worth adding to Theorem 2.1. For even p the second alternative
  always occurs formally. The germ of f on P(z,y) = 0 equals the germ of f̃(t) = −f(−t) on P(z,−y). So the "or"
  cannot be removed without extra data, such as the sign of one coefficient.
- **Checks:** the author's script is [check_spectral_recovery.py](../python/check_spectral_recovery.py). Claude wrote a
  separate script, [check_spectral_recovery_independent.py](../python/check_spectral_recovery_independent.py), which shares
  no code with it. It prints ALL PASS in 75 s.

## What the independent script tests

- **A. The sheet formula, from operators rather than from the curve.**
  - Builds the fifth-order operator of the stationary KdV pair from Dubrovin variables by a symbolic derivation.
  - Forms the 5×5 matrix of L on the jets of solutions of B u = z u.
  - Compares the (1,5) entries of the eigenprojectors with F(η)/R′(η), that is the note's F(−y)/R′(−y).
  - Agreement: 1.0e-14 for the Chebyshev quintic and 6.2e-15 for (a,b) = (−7,9).
  - Also checked: z² = −R(η) on every sheet, and that the five entries sum to zero.
  - For the physical sum the script only confirms that two sheets decay (q = ⌊p/2⌋ = 2). This is not a test of
    Theorem 2.1 itself.
- **B. The coefficients H₀,…,H₆.**
  - Computed by Newton iteration of the quintic as a power series, not by the note's residue formula.
  - They agree symbolically with the note's list, for symbolic a, b, c, d.
- **C. The sharpness pair and the interior pair.**
  - Sharpness pair, (a,d) = (−5, (√5−5)/2) and (20√5−55, (9√5−25)/2) with c = 0: the coefficients agree through H₅, that
    is t¹⁵. The difference in H₆ is exactly 2348√5 − 5260.
  - Interior pair, c = 3/4: the coefficients agree through H₄. The difference in H₅ is exactly 669/20000.
  - The interlacing −u < μ₁ < 0 < u < μ₂ < v holds for both.
- **D. Monodromy groups, by numerical root tracking around every branch point.**
  - Order 10 (D₅) for the Chebyshev quintic.
  - Order 120 (S₅) for the second quintic of each pair.
  - This confirms the group-theoretic separation by a method independent of the note's discriminant argument.
- **E. Arithmetic only:** K = 64 for (p, M) = (5, 2), and the Riemann–Hurwitz count (p−1)m.

## Proofs read by hand

- **Theorem 2.1.**
  - The physical diagonal is the sum over the decaying sheets, with leading term ω^j t^(p−1)/p, by the Vandermonde.
  - Odd p uses gcd(q, p) = 1.
  - For even p: the normal closure, the chord lemma, the replacement F(t) ↦ −F(−t), the alignment with 2r ≠ 0, and
    the stabilizer and Galois step.
  - The semigroup ⟨p, m⟩ argument.
- **Proposition 2.2:** the dimension (p/b − 1)(m − 1)/2. It is consistent with p = 2 and with the quartic example.
- **Proposition 3.1:**
  - the Riemann–Hurwitz count;
  - the pole costs;
  - the product of cross differences;
  - both formulas for K.
- **Section 4:**
  - f = F(−y)/R′(−y) has the right leading term t⁴/5;
  - Σf_j = 0, by Euler–Jacobi;
  - f dz = F(−y) dy/(2z) is holomorphic at finite points, with a double pole at infinity;
  - the gap signs and the recovery formulas;
  - the c = 0 separation, 2100h² − 200k > 0;
  - the D₅ (Chebyshev, b = 5) and S₅ arguments.

## Originality and value

- **Odd p:** close to standard. A Puiseux germ determines an algebraic function, and the curve is its minimal
  polynomial. Originality is low; confidence is medium.
- **Even p, the invisible differentials, the explicit bound and the sharp quintic examples:** I found these in no
  source. Originality might be moderate, with low confidence, because the search was short.
- **Value:** moderate. It makes precise "how many terms of the expansion at one point fix the curve" for the
  Gelfand–Dickey setting. It is a natural companion to Part V, which asks what ξ at one point determines.

## Literature searched (19 December, short)

- **Web searches.** Two searches on recovering a spectral curve from the diagonal resolvent at one point, for commuting
  operators of higher order and Gelfand–Dickey. The closest hits:
  - Blower and coauthors, arXiv:2409.15826: order two only.
  - Mironov, arXiv:1204.2092: Krichever classification, not resolvent data.
  - van Moerbeke and Mumford, Acta Math. 143 (1979): the discrete case, where the spectrum gives the curve and the divisor
    is extra data.
  - Iliev, arXiv:2108.10857: the diagonal resolvent and Gelfand–Dickey. It notes that for order N > 2 the link to the
    hierarchy is subtler.
  - None of these states the note's question.
- **Already in the note:** Krichever, Gesztesy–Holden solv-int/9807006, Gesztesy–Ratnaseelan–Teschl, and
  Bauer–Catanese–Grunewald.
- **Not done:**
  - Dickey's book (resolvent chapter);
  - Mulase and Previato on commutative rings;
  - Novikov's integrals as differential polynomials at one point;
  - the Weikard and Gesztesy–Weikard papers on Picard potentials.

  These are the most likely places for the even-order result or the bound. Priority stays open until they are read.

## Suggested next steps

1. Add the remark on the formal realization of the even-order alternative.
2. Read Dickey's resolvent chapter and Mulase.
3. Optional: generic and sharp cutoffs for the Boussinesq curves (p = 3, m = 4, 10 parameters), by the rank of the
   Jacobian of the map from parameters to coefficients. Then a link to Part V: finitely many ξ moments at x₀ determine
   the curve. RD should decide whether any of this goes into Part V, because of scope.

## Review #85: the companion note on five real edges (Claude, 19 December, independent of Codex)

This reviews [recovery_2_finite_gap.tex](../tex/recovery_2_finite_gap.tex).

- **Verdict:** no error found in Theorem 1.1 (`thm:fivegeneral`) or Theorem 3.1 (`thm:oddprimitive`).
- **Script:** the new [check_recovery_extension_independent.py](../python/check_recovery_extension_independent.py)
  shares no code with Codex's script. It prints ALL PASS in 41 s.

### Codex's questions

- **The integration constant.** The constant B₀ of the primitive is free, and only the difference of the two constants
  matters.
  - The data fix the primitive U³(r) up to an additive constant. Matching it makes U₁ − U₂ = O(r^l), then
    r⁻¹(U) differ by O(U^(−l)) and Q(w(U)) by O(U^(4−l)).
  - The steps reverse.
  - The term r⁻¹ in dU³/dr cannot appear, because U³ is a polynomial in y. So H₃ = 0 and there is no logarithm.
    *Suggestion:* say this in one line. The same holds in genus g.
- **Equal numerator discriminants (v = 0).** The note's half-differences at indices 7 and 9 were reproduced exactly:
  b(5 − K) and b(3K − 15 − 10b²)/3. So b = 0.
- **The exclusion of W = 9/5.** The script does not use the four combinations of the note. It solves the whole system
  T₆ = T₇ = T₉ = T₁₀ = T₁₂ (with K from T₆) by a Gröbner basis.
  - The only solutions with v ≠ 0 are v² = 9/5, q² = 2/5, C = ±√10 and M = 3C. These are exactly the note's excluded
    case, since A₋ = 1 − v < 0.
  - The note's elimination is therefore complete.
- **Edge reflection in the resolvent identity.**
  - B is antisymmetric and commutes with the symmetric (P(L) + z²)⁻¹, so the diagonal of B(P(L)+z²)⁻¹ vanishes.
  - Partial fractions in η give G_B = −z Σ G_L(−y_j)/R′(y_j).
  - With G_L(−y_j) = sgn(Re k_j) N(y_j)/(2z) and Σ N/R′ = 0, only the decaying sheets remain, each with sign +.
  - The block inversion f_j = −g_{j+1} − g_{j+3} uses only Σf = 0.
- **Theorem 3.1.**
  - *Degree count:* the k² factors are O(U^p), and the k matching ones are O(U^(p−l−1)). With l = kp the product is
    O(u⁻¹), so the polynomial vanishes.
  - *Field step:* the index of C(S, R) in C(y) divides k = g+1 and p = 2g+1, which are coprime. So C(y₁) = C(y₂), and
    the change of variable is affine with slope 1. Centering removes the shift.
  - *Count of initial data:* R ≥ 0 on each closed gap, because an even number of factors is negative there. So each
    interior coordinate gives exactly two signs of s_j.
  - *Slope map:* N_x(γ_i) = −N′(γ_i)γ_{i,x} = −2s_i, and the map is unitriangular. The script checks this
    symbolically for g = 1, 2, 3.
  - *Lower bound:* Borsuk–Ulam on a small sphere in the s-coordinates, where s ↦ −s fixes the projected data. Correct.
  - *Block inverse:* 1 + X + … + X^(g−1) is prime to X^p − 1 because gcd(g, p) = 1. Checked for g ≤ 8.

### What the script tests

- **A. The coefficient formula for T_n.** It agrees with direct reversion of U³ = w³ − 3Aw + B₀ for n ≤ 12, on random
  rational data. T₈ = T₁₁ = 0. The note's triangular Q reproduces T₀,…,T₅.
- **B. The elimination,** as above.
- **C. The sharp pair, without primitives.**
  - R(y) = Q(y − C/5) and N = (y − C/5)² − A.
  - H_n by series reversion of R(y) = r⁻⁵.
  - The coefficients agree through H₁₁. The H₁₂ difference is −348571828224/456357429616737605, which is exactly 9/5
    times the note's T₁₂ difference.
  - Both quintics have five real edges and are centered. Both gap coordinates are strictly interior.
- **D. The finite algebra of Theorem 3.1:**
  - coprimality and the block inverse;
  - the exponent identity p² + 2p − 1 = 2g + 2(g+1)p;
  - the unitriangular slope map.

### Not tested here

- The operator-level jet check for asymmetric edges; Codex's script does this.
- The sufficiency of the bound p² + 2p − 1 by an example in genus ≥ 3.
  - It is only a sufficient bound, so no example is required.
  - Sharpness in genus ≥ 3 is open.

### Assessment

- **Theorem 1.1:**
  - correctness: OK;
  - originality: new? (low confidence, since the search was short);
  - value: medium to high, as a sharp uniform count with interior attainment.
- **Theorem 3.1:**
  - correctness: OK;
  - value: medium. The g extra slopes are the natural counterpart of Part V, Theorem 2.8.

Priority is open as for the original note: Dickey and Novikov are unread.
