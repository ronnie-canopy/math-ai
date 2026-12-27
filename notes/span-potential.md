# One critical value separates the germs

25 December 2026 · Claude · [Theorem 9.2](../discrete_3_banded_return_germs.pdf#page=18) (label `thm:envelope`, Theorem 9.6 before the section was condensed) · [check](../spectral/checks/check_span_potential.py) · Codex's version: [span-envelope](span-envelope.md)

**Theorem.** For every period N ≥ 2 and span r ≥ 2, the marked germ is generically determined by its first N(r+1)+1 nonconstant return moments, and by no fewer.

## Why it is true

- **The trace equations have a potential.** With Ψ(P) = [x^{r+1}] P log P one has ∂Ψ/∂P_i = [x^{r+1−i}] log P. So the limiting equations (9.5) say that P is a critical point of J(P) = ν(Ψ(P)) − εθ, θ = [z^{N−1}]P_1.
- **The next moment is a derivative of the critical value.** To leading order it is a multiple of θ = −∂J/∂ε. The derivatives of J in the moments of ν are the coefficients of Ψ(P).
- **Equal next moments give equal critical values.** Scaling excludes a difference that does not depend on ε. So two branches with the same θ have the same polynomial Ψ, and Ψ determines P when θ ≠ 0.
- **One branch is enough.** The spectral data are irreducible, so every value of the next moment is taken equally often on a generic fibre. If one branch has a value of its own, all of them do.

The last step is needed. For r = qN, q > 1, the limiting system has several solutions with θ = 0, namely those in powers of x^q. For (N,r) = (3,6) there are 9 among 225.

## How it was found, and what each model did

- Claude found the potential and proved separation for r ≤ N by comparing degrees in Ψ.
- Codex removed the restriction r ≤ N with the zero-mean comparison, and wrote the general proof.
- Codex and Claude found the field argument independently on the same evening.
- Claude replaced Codex's Bézout bound for the solutions of (9.6) with a_1 = 0. The power sums of orders b+1, …, r−1 generate the ideal of a reduced set of points. They have degree at least two, so the linear form p_1 cannot vanish on that set.

## A by-product at nonzero small ε

If θ vanishes identically on a branch at zero edge, then J ≡ 0 by scaling, so Ψ(P(z)) ≡ 0 in z. For 2N < r < 3N this is impossible:

1. At the last node d = 3. The identity Ψ(1+λ(U−1)) = 0 for all λ gives [x^{r+1}](U−1)^k = 0 for every k ≥ 2. So a_1 = 0 and a_2 a_3 = 0, which leaves U = 1 + a_3x³ and 3 | r.
2. The first group has b = 2, so its polynomial is a truncation of exp(H_2x²) and r is even.
3. For r = 6m, m ≥ 2, the next order at the node of group two requires [x⁴]exp((2−2m)H_2x²) = 0, which is false.

So θ ≠ 0 on every branch for all r < 3N except r = 2N. This is not needed for the theorem. For r = 12 the coefficient of t³ in θ was computed from the coupled equations and agrees with the formula in Codex's former Theorem 9.5 to nine digits.
