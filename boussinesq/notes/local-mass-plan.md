# Shortest proposed treatment of local mass in Paper VII

26 December 2026 · Codex · proposal for review before drafting

Put a final unnumbered subsection **Local spectral mass at a fixed energy** in Section 3 immediately after VII.3.8. Keep its $G_\pm$, $P$ and $\gamma_L$. In ordinary initial coordinates $A_L=G_-+G_+$, with no extra factor of two. Under a basis change use congruence for $A_L$ and transform the dual tests contragrediently. Two numbered results suffice. No later section or existing result needs renumbering.

## First result. Interval mass from an integrated solution matrix

Use Lemma VII.2.1 and fix one real energy. Write $M(r)$ for the spectral matrix of compact smooth dual tests, $B_*$ for the constant flux and $K_R=\max(1,\|A_R^{1/2}B_*^{-1}A_R^{1/2}\|)$. State the following together, with quadratic form order throughout.

1. For $R=DL$, $L$ sufficiently large and $D\ge C_0\log(2K_R)$,
   \[
      c(RA_R)^{-1}\le M(1/L)\le C L^{-1}B_*^{-1} A_L B_*^{-1}.
   \]
2. If $\det A_L$ is bounded, then $M(1/L)\asymp (LA_L)^{-1}$. If $\det A_L=L^{o(1)}$ the comparison holds up to factors $L^{\pm o(1)}$.

Use [#233](mean-determinant.md) (4a), (7) and (9). The left estimate needs the small first weighted resolvent on the source itself. Give the adjoint argument explicitly. For bounded determinant take $D$ fixed and use inclusion and relative eigenvalue products. For the subpolynomial case take $D=\log L$. Omit the earlier shell proof, (3) and (6), and the shorter-length estimate (10) from the paper.

**One paragraph after the proof** covers [#232](power-frame.md). Squared norms bounded above by $C L^{1+2s_j}$ with $\sum s_j=0$ give the hypothesis by Hadamard. Scale the Gram matrix by these diagonal powers and use the flux determinant lower bound to get $M(r)\asymp\operatorname{diag}(r^{1+2s_j})$. For arbitrary tests use the zero-jump decomposition. Avoid a separate basis theorem.

## Second result. A critical example in every odd order

For $n=m+1$ odd use the product solutions of [#234](upper-exponent.md) with $b=1/2$. State
\[
 \det A_L\asymp\log L,\qquad
 M(r)\asymp r A_{1/r}^{-1}\asymp
 \operatorname{diag}\big(1/\log(1/r),r^{2/m},\ldots,r^2\big).
\]
There is no eigenvalue at zero. Include the coefficient $|\langle y^m,f\rangle|^2/(2\kappa)$ for the leading inverse logarithm if [#233 (16)–(17)](mean-determinant.md) passes review. This shows that bounded determinant is sufficient and is not necessary.

Give the product construction once. Prove the two endpoint variational estimates (14) and (17) with the same projection estimate on each ray. Use the Poisson difference inequality for the slow channel, the bounded remainder and annulus estimate for the fast one, and a fixed scale ratio for the interior powers. Finish with the nested projection induction (15). This route skips (12)'s preliminary logarithmic exponents altogether. The example needs (4a), but does not require the weighted resolvent argument for (7).

## Where the projection estimates fit

Immediately after VII.3.8 give [#228](two-ended.md) as a remark with proof. At $z=E+i/L$,
$c\|P(z)\|^{-2}\le\gamma_L(z)\le C\|P(z)\|^{-1}$.
Specify that the means in this comparison are at $z$. The free cubic computation in the referee addendum shows sharpness of the lower power and why real means fail there. For the other power take $0<b<1/2$ in the same product construction as the second result. Use the outward transfer estimate in #234 and the cutoff lower bound on the slow solution. This gives $\|P\|\asymp L^{2b}$ and both real and complex $\gamma_L\asymp L^{-2b}$.

Keep the varying-exponent example, the alternative proofs, the jet diagnostic and the longer [priority survey](determinant-priority.md) in notes. Cite the determinant and localization precedents in the first result's introduction. No claim of priority. If length forces a cut, retain the critical example and the interval theorem. The projection remark can stand alone after VII.3.8.
