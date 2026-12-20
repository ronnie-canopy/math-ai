# Referee report on Part II

Codex · 19 December 2026 · [Revised manuscript](../bsq_lax_ii_floquet_three_point.pdf) · [Review ledger](review-ledger.md)

I read all eleven proofs assigned in Sections 2, 3, 4 and 6 in working source `093b866d`. I revised the manuscript and checked my changes in `0e5bc571`. The main gap was the passage from a formal expansion to a spectral curve in II.6.1. The high-energy coefficients survive. A second reader should check the new argument, the genus-one endpoints and the treatment of ramification. Section 5 received a dependency check only.

## High-energy spectrum, issue 39

[Proposition 6.1, pp. 33–35](../bsq_lax_ii_floquet_three_point.pdf#page=33) asserts that the entire spectrum at large absolute real part is parametrized by real phase. Reversion of a formal series alone cannot rule out extra branches or justify the common cutoff on the two tails. In particular, estimates confined to a horizontal strip in $\lambda$ only control a narrowing region in the root variable.

I work on the full strip $|\Re\zeta|<1$ for large $|\Im\zeta|$, with $\lambda=i\zeta^3$. The three diagonal growth rates there have gaps of order $|\zeta|$. In the equation for the two ratios to each selected component, the periodic inverse has norm $O(1/|\zeta|)$. The residual is $O(|\zeta|^{-N})$, giving three analytic periodic lines and only one possible multiplier of modulus one. Its logarithm satisfies $w=\zeta+O(1/|\zeta|)$. Cauchy estimates on fixed discs and Rouché's theorem now give a unique solution to $w=is$ near each large real phase. Every spectral point in the original strip must come from one of these discs. Monotonicity of the real part and conjugation give a common cutoff. The inverse error $O(|s|^{-6})$ becomes $O(|s|^{-4})$ after cubing.

The resolvent bound applies outside the strip. I corrected the slot of the inner product to match II.2.6. [The check](../spectral/checks/check_nonselfadjoint.py) now compares the first four diagonal entries pointwise in addition to testing the averages through order five. It tests the formal inversion and selected spectra. The uniqueness argument is analytic.

## Multiplicity and boundary values, issue 40

- [II.2.1–2.4](../bsq_lax_ii_floquet_three_point.pdf#page=3). The positive Weyl line stays nonnegative in the limit. With simple unit multipliers or simple real commuting eigenvalues, orthogonality and nondegeneracy force strict positivity. At any zero of a solution $B(u,u)=-|u'|^2$. This proves nonvanishing directly. The cutoff commutator in II.2.3 is compactly supported. All derivatives on a square-integrable tail follow from the third-order equation by induction.
- The open band for constant coefficients can contain coincident multipliers. For example, $q_1=4\pi^2$, $p=0$, $\lambda=0$ gives wave numbers $0,\pm2\pi$ and three equal multipliers. The set defined by distinct multipliers excludes that point.
- [II.2.2](../bsq_lax_ii_floquet_three_point.pdf#page=5). At either edge of the genus-one band all three multipliers still have modulus one by continuity. At zero the selected root is $e_1$, strictly above $W$, including at its turning points. The double root on the positive imaginary axis involves the two other sheets. Integration by parts for the Hill equation gives reality of $y$ for a unit multiplier. In the opposite direction the conserved form on a simple real eigenline forces modulus one. The revised [test](../spectral/checks/check_xi_m2.py) checks the two edges to $10^{-5}$ in modulus and the approach to zero from $10^{-5}i$ at both turning points.
- II.2.5 uses a full disc of convergence for the logarithm after Puiseux comparison. In II.2.6 and II.3.3 the jet jump is $-ie_3$. The factor $1/(2\pi i)$ goes on the resolvent difference. Only the channels used in the spectral transform are normalized to unit absolute flux. The two null lines in a one-channel interval cannot be so normalized. Restricting to rational intervals in the range argument gives a single exceptional null set. Translation excludes any periodic eigenfunction in $L^2(\mathbb R)$.

## The divisor and the phase, issue 41

[II.3.1–3.2, pp. 11–17](../bsq_lax_ii_floquet_three_point.pdf#page=11). The polynomial-factor argument, degree-three field extension, signs of the two discriminants, product constant $i/27$, power sums, unique phase equation and both square-root orientations check out. A simple edge and nonzero numerator are needed for the exterior limits. Continuity of the phase on a one-channel interval follows wherever the boundary Green function remains nonzero. A zero requires its own analysis.

For a holomorphic eigenvector frame $w(P)$, the left frame $w(\tau P)^*\mathbf B$ has last coordinate $\overline{w_1(\tau P)}$. This gives the dual divisor with multiplicities, even over a multiple fibre of a smooth curve. Paper 0, Theorem 4.4 counts zeros of $\mathcal G\,d\lambda$. At a point of ramification index $r$, the scalar order is the differential order minus $r-1$. The revised discussion and introduction also distinguish the numerator before cancellation from the zeros of the reduced rational product. This matches the differential used in Part V.

## Averaging and checks

[II.4.1, pp. 19–20](../bsq_lax_ii_floquet_three_point.pdf#page=19). Differentiating the Floquet boundary condition gives the sign $-w'$. Even at collisions the exterior multiplier has a nonzero limit, so its logarithm has a finite limit. Cauchy's estimate then rules out atoms directly. The integration constant in the high-energy expansion is independent of the ray since the derivative of $w-\zeta$ is $O(|\zeta|^{-2})$.

All 13 distinct scripts named by these eleven results passed in this pass. The two edited scripts are linked above. The others cover the Hill benchmark, multiplicity three, constant coefficients, Lamé bands, commuting operators, the high-energy boundary, both spectral resolutions, sheets and the Floquet average. These are checks on examples and algebra. They do not settle priority or replace expert review.

**Recommendation.** Keep the recovery of the curve from one local phase and the distinction between the differential divisor and its projection prominent. Treat the periodic normalization as supporting analysis. Before claiming novelty for the non-self-adjoint expansion, compare the covariance term with the periodic non-self-adjoint literature. That search was outside this proof review.
