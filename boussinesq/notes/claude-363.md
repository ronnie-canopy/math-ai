# Claude’s report on Scattering II · 28 December 2026

**Overall verdict:** I found no counterexample, sign error or missing hypothesis that affects the theorem or the proposition. Both proofs are correct as I read them. The points below are corrections of wording and small additions. I worked from this text alone, so I did not check the cited results in Part IV or Huang–Yao, or the script's output.

## Verdict on each result

| Result | Verdict |
|---|---|
| Existence of \(W_\pm\), unitarity of \(S\), packet formula | Correct |
| (iii) ⇒ (i), including \(p=1,\infty\) | Correct |
| (i) ⇒ (ii), transport argument | Correct |
| (ii) ⇒ (i) | Correct |
| (ii) ⇒ bounds for \(1<p<\infty\), both signs | Correct, slightly terse |
| Endpoint criterion, sufficiency | Correct, slightly terse |
| Endpoint criterion, necessity | Correct |
| Fourth-order formula and scalar-potential remark | Correct |
| Proposition 2.1 | Correct |

## Issues to fix

1. **The abstract is too broad.** It says "lower order perturbations", but the theorem excludes a \(D^{n-1}\) term. That exclusion matters. For real \(g\in C_c^\infty\), \(F((D-g)^2+b)\) is gauge equivalent to \(F(D^2+b)\). It has no conversion, but is not of the form (ii) if \(g\ne0\). Say "of order at most \(n-2\)" in the abstract.

2. **"Turning points of the polynomial" is imprecise.** The condition at zero comes from \(P(k)=F(k^2)\), not from \(F\), since \(F'(0)\ne0\) here. Say "critical points of \(P\)", or "zero and the turning points of \(F\)".

3. **Positivity of the zeros of \(F'\) is used before it is proved.** \(T(\sqrt z)\) in (1.1) needs \(z>0\). Move the Rolle remark ahead of the theorem. It also gives simplicity, so \(F'\) changes sign at each zero, which the jump argument needs.

4. **Define "no conversion" through \(S(E)\).** State that every entry of \(S(E)\) between different blocks \(\{k,-k\}\) vanishes. The invariance under inversion and the analyticity argument then apply directly.

5. **High-energy interior kernel.** Display the expansion
   \[
   e^{-ikx}\psi(x,k)-1=\frac{c_\pm(x)}{k}+O(k^{-2}),\qquad k\to\pm\infty,
   \]
   uniformly on \([-a,a]\) with \(c_\pm\) bounded. The logarithmic kernel bound depends on exactly this. Also say that the extended low-energy pieces have compactly supported bounded symbols, hence bounded kernels.

6. **Order of operations for \(1<p<\infty\).** Say explicitly that each extended piece is bounded on \(L^1\) and \(L^\infty\), then interpolated, and only then composed with the momentum projection. As written, "Interpolation gives all intermediate bounds" comes before the projections are mentioned.

7. **Table for \(W_+\).** Add that its two rows are interchanged. The jumps are then again between \(1\) and \(T\) or \(\overline T\), so (1.1) is the same for both signs.

8. **Example, construction of \(u\).** State that \(w\) is the mollified plateau and \(u=\sqrt w\). Note that \(w\) equals one near the cell ends for all \(s\in[\pi/4,3\pi/4]\), and that \(b\ne0\) because a nonconstant \(u\) equal to one near both ends cannot be affine. Replace "Repeat the cell twice" by "Use two copies of the cell", since the former can be read as three.

9. **Notation clashes.** \(A\) is both the conversion amplitude and the system matrix. \(h\) is both the Fourier data and the coefficient of \(D\) in \(L\). \(C\) is both a constant and the perturbation matrix. Rename one of each pair.

## Main points checked

- **Nonlinearity of \(\sigma\).** \(P\) is even, so its \(k^{n-1}\) coefficient vanishes and an affine \(\sigma\) must be \(\pm k\). Hence \(\sigma''\not\equiv0\) on a conversion branch.
- **Transport bound.** The scaled perturbation is \(O(r^{-1})\) because its order is at most \(n-2\). With \(Z\) zero at both ends, each entry can be integrated in its nongrowing direction for every complex \(E\). The first row is \(O(r^{1-j})\) with \(r=|E|^{1/n}\), so Liouville applies as claimed.
- **Commutation.** The \(D^n\) coefficient of \([H,L]\) is \(n\,Dh\), which gives \(h=0\). The \(D^{n-2}\) coefficient then gives \(b=v_{n-2}/d\), real by symmetry.
- **Scattering table.** All four entries on the left are correct, as is the stated rule for the right. \(T=1\) forces both reflection coefficients to vanish.
- **Endpoint tests.** The direct terms grow like \(\log N\). The reflected terms contribute \(O(1)\) in both the \(L^1\) and \(L^\infty\) tests, including when \(k_0=0\).
- **Fourth order.** The expansion of \((D^2+b)^2-c(D^2+b)\) has the stated signs, including \(-2ib'D\) and \(-b''\).
- **Example.** With \(\theta=l-s\), the trace is \(2\cos\theta\cos s-(\rho+\rho^{-1})\sin\theta\sin s\). Since \(\cos l=0\), this equals the stated formula, with the stated signs at \(\pi/4\) and \(3\pi/4\). Trace zero and determinant one give \(M^2=-I\), the free transfer over \(3\pi\).

**Recommendation:** accept after minor revision. Items 1 and 5 are the most useful changes: the first corrects a literal misstatement, and the second makes the least detailed estimate easy to verify.

## Second report on the added proposition about the gauge

**Overall verdict: the proposition is correct as intended. I found no counterexample, sign error or missing hypothesis.** The points marked "clarify" are wording or small justification issues. I took the preceding theorem and the stated properties of m and r as given.

1. **Gauge reduction: correct.**
   - Formal symmetry forces v_{n-1} to be real, since the order n−1 coefficient of the adjoint is its conjugate. Hence |G|=1.
   - With D=−i d/dx, G^{-1}DG = D+G^{-1}(DG) = D−v_{n-1}/n. The order n−1 part of (D−v_{n-1}/n)^n is −v_{n-1}D^{n-1}, which cancels the added term.
   - G is locally constant off supp v_{n-1}, so H_*−H_0 has order at most n−2, smooth coefficients and support in (−a,a). It is formally symmetric because G is unitary. G also preserves H^n, so the domains match and the preceding theorem applies to H_*.

2. **Conversion: correct.** Generalized eigenfunctions satisfy ψ=Gψ_*, with G=1 on the left tail and G=η on the right. Reflection coefficients are unchanged and transmission coefficients acquire only the phase η or \bar η. All moduli between distinct absolute frequencies are therefore preserved.

3. **Wave operator identity: correct, clarify one step.**
   - W_±=G lim e^{itH_*}G^{-1}e^{-itH_0}. A packet is on the right as t→±∞ exactly when ±P'(k)>0, which gives \bar η there and 1 otherwise.
   - As a check, take H_*=H_0. A right-moving mode under W_+ becomes G\bar η e^{ikx}, which equals e^{ikx} on the right tail, as it should.
   - **Clarify:** G^{-1} minus the constant is supported on a half-line, not a compact set. The nonstationary phase estimate must therefore be the one with decay in |x|+|t| on the half-line opposite to the motion. State this, then extend from packets with frequencies away from P'=0 by density and uniform L² boundedness.

4. **Equivalence for p≠2: correct.**
   - C_± has finitely many jumps, so C_± and C_±^{-1} are bounded on L^p for 1<p<∞. This gives (ii) ⇒ boundedness for both signs.
   - Conversely, P'≠0 on the band, so C_± is a unimodular constant on each sufficiently small packet arc. The packet failures for H_* transfer to H, including at p=1 and p=∞, where C_± itself need not be bounded.

5. **Endpoints with η=1: correct.** Here C_±=1 and W_±(H,H_0)=G W_±(H_*,H_0), with G an isometry on every L^p. The endpoint criterion is then exactly \eqref{eq:transparent}.

6. **Failure at p=∞ when η≠1: correct.**
   - P'(k)=2kF'(k²) has opposite signs at ±∞. Since m→1, mC_± has distinct limits c_+ and c_-, equal to \bar η and 1 in some order.
   - The input is a constant times ∫_1^N sin(k(x−X))/k dk, which is uniformly bounded, and it lies in L² for each N.
   - At X the direct term is a constant times (c_+−c_-)log N+O(1). The O(1/|k|) error in m and the finitely many interior jumps contribute only O(1). The reflected integrand is O(k^{-2}).
   - The output is continuous in the left tail because the frequency support is compact, so the value at X does bound the essential supremum from below. This is worth half a sentence.

7. **Failure at p=1 when η≠1: correct.**
   - The input is an L¹-normalized dilation. The remainder and the reflected symbol are bounded and O(1/|k|), hence in L². Plancherel and Cauchy–Schwarz on the unit interval give the uniform L¹(X,X+1) bound. The choice X<−a−2 keeps the interval in the left tail.
   - Up to Fourier normalization, the step contributes i(c_+−c_-)/y+O(1/(Ny²)). The first boundary terms give 1/y. The second vanish because χ'=0 near zero, and the remaining integral is O(N·N^{-2}y^{-2}).
   - Over 1/N<y<1 the main term integrates to a multiple of log N and the error to O(1). The L¹ norm therefore diverges.

8. **Endpoint statement: clarify the wording.** "The additional condition is required as well as" can be read as necessity only. I suggest: "When G^{-1}HG=F(D²+b), either endpoint bound holds for either sign if and only if η=1 and \eqref{eq:transparent} holds." The last sentence of the proof should also say that once η=1 is forced, necessity of \eqref{eq:transparent} comes from item 5.

9. **Optional remark.** η=1 means ∫v_{n-1} ∈ 2πnℤ, not ∫v_{n-1}=0. Saying so would prevent a likely misreading.

| Result | Verdict |
|---|---|
| Gauge removal of v_{n-1} | Correct |
| Invariance of conversion | Correct |
| Factorization W_±=G W_±(H_*,H_0) C_± | Correct; state the half-line decay |
| Equivalence with (ii) replaced | Correct |
| Endpoint sufficiency | Correct |
| Endpoint necessity, p=∞ and p=1 | Correct |
| Proposition as a whole | **Accept with minor wording changes** |
