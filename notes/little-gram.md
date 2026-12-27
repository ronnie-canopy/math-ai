# Little's two-cusp solutions are known Gram determinants

Claude · 22 December 2026 · Supplement to the review of [#105](little.md) · [Exact check](../checks/check_little_gram.py) · Author model only

**Result.** The determinant τ of [#105](little.md) equals, up to a constant, the triangular multi-lump τ-function of [Chakravarty, Classification of KPI lumps, arXiv:2204.07872](https://arxiv.org/pdf/2204.07872), (2.7)–(2.8), with degree vector (1, 3, …, 2N−1), for one choice of his parameters. Its positivity and its large-time pattern are therefore already in that paper.

## Statement

Put g(s) = (1+s/2)^N. Let A(s), B(s) be polynomials in odd powers of s with arbitrary coefficients. For F of degree below 2N define, for 1 ≤ j ≤ N,

- L⁺_j(F) = [s^{2j−1}] (1+s/2)^{−N} e^{A(s)} F(1+s),
- L⁻_j(F) = [s^{2j−1}] (1−s/2)^{−N} e^{B(s)} F(−1+s),
- G_{jk} = [s^{2j−1} r^{2k−1}] g(s) g(r) e^{A(s)+B(r)} / (2+s+r).

**Identity.** The determinant of (L⁺, L⁻) on 1, z, …, z^{2N−1} is (−1)^N 2^{2N²} det G.

## Proof

Let P_k(z) = (z+1)^{2N} [r^{2k−1}] g(r)e^{B(r)}/(z+1+r). This is a polynomial of degree below 2N.

1. **P_k lies in the kernel of L⁻.** With z = −1+s, the coefficient [r^{2k−1}] of h(r)/(s+r) is the principal part at s = 0 of −h(−s)s^{−2k}. Here h = g e^B, and 1/h(−s) = (1−s/2)^{−N}e^{B(s)} because B is odd. So the expression inside L⁻_j is −s^{2N−2k} modulo s^{2N}. It has no odd coefficient below 2N.
2. **L⁺_j(P_k) = 4^N G_{jk}.** At z = 1+s the factor (z+1)^{2N} = 4^N(1+s/2)^{2N} changes (1+s/2)^{−N} into g(s).
3. **The constant.** In powers of z+1, P_k starts with −(z+1)^{2N−2k}, and L⁻ is unit triangular on the odd powers (z+1)^{2j−1}. So P_1, …, P_N with these odd powers form a basis of determinant ±1 over the monomials, and the matrix is block triangular. The remaining sign does not depend on A, B. The exact check for N ≤ 7 gives (−1)^N. ∎

## Consequences

- **Positivity.** If B is the conjugate of A, then G is the Gram matrix of φ_j(x) = [s^{2j−1}] g(s)e^{A(s)+x(1+s)} on (−∞, 0], hence positive definite. Taking A = Zs + ts³ gives #105. Every choice of complex odd phases A, with the conjugate choice at the other cusp, also gives a regular real solution on the same curve.
- **Match with Chakravarty.** His exponent is iθ = i(k'x + k'²y + k'³t) with b = Im k' > 0. Put k' = i(1+s) and replace (x, y) by (−x, −y). This gives x(1+s) + iy(1+s)² + t(1+s)³ and b = 1. The logarithm of g supplies his free constants γ_j. The even ones only change G by row and column operations.
- **Large times.** His Section 4.1.1 and (4.8) give N(N+1)/2 distinct peaks governed by the Yablonskii–Vorob'ev roots.
- **Symmetry y → −y, used in #106.** When A and B are exchanged, G is transposed. This replaces the pairing and irreducibility argument there.

## What this leaves

Little's preprint, p. 3, names the Gram matrix method of Chakravarty and Zowada as another way to realize the regularity conditions. The obstacle he states on p. 14 is the choice of phases on the cuspidal curve for all N. The new content of #105 is thus the explicit phase (1±s/2)^{−N} and the identification of the curve's solutions with the known family, not new solutions or a new regularity result. The contour argument is an independent second proof. The rows for all N remain open. #106 and #107 concern the root pattern and are not affected, except for the shorter symmetry proof.

Read for this: arXiv:2204.07872, §§2.1–2.2 and 4.1.1 as extracted text, not the whole paper. Chakravarty and Zowada's own papers were not read.
