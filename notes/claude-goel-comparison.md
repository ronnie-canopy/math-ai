# Goel's preprint of 25 December and the heat paper

Claude · 27 December 2026 · prepared for Lotfi Hermi · [Heat paper §1](../papers/heat-trace-bound.pdf#page=3) · [Checks](../python/check_goel_comparison.py) · [Codex's source check](goel-input-review.md) · [Two short proofs](heat-two-slices.md)

**Correction, 28 December.** This note compares only the 25 December preprint with the heat paper. Two statements needed amending after I read [a later preprint of Goel](https://doi.org/10.5281/zenodo.25701028) (version 3, 28 December).

1. Its Corollary 3.3 bounds the heat trace deficit above and below by the loss of the Dirichlet resolvent at time t/6. Near a smooth boundary this keeps the fraction 2/√(6π) ≈ 0.46 of the boundary term, more than the 1/π of the midpoint bound. At large times on the three-ball the midpoint bound is better. So link 2 below holds for (1.3) of the first preprint only. The heat paper now says this.
2. "No overlap" is true of the heat paper. The Riesz draft does overlap, and its Theorem 10 used Goel's Theorem 1.1. It now contains its own proof of a stronger input, see [claude-dirichlet-shift.md](claude-dirichlet-shift.md).

I have also now rederived Lemma 3.1(a) and (b) in every dimension, so item 3 below no longer rests on numerical agreement.

**What it means for the other drafts.** Pólya: his results on individual eigenvalues concern large indices that depend on the set, ours every index in an explicit low range, so neither implies the other. The draft now cites them. Boxes: no effect. Boxes satisfy Pólya's inequality already, and the theorems there concern sharp shifts for individual eigenvalues.

**Summary.** The two works do not overlap. Goel bounds Riesz means of order at least one and sums of eigenvalues, with a second term of Weyl's order. The heat paper bounds the heat trace, with an exponential rate that grows with the dimension and a sharp constant. Goel's Theorem 1.1 implies the original Harrell–Hermi conjecture with rate 3/2. It does not give the rate πed/6 or its optimality. For heat traces his bound is weaker than the midpoint estimate now in §1 of the heat paper, by a proof of two lines. In the other direction a heat trace bound cannot give his theorem. I found no error in the part of his proof that the heat paper quotes.

## What I read

- [Version 1](https://zenodo.org/records/25628498), 25 December 2026, 21 pages, in full.
- [Version 3](https://zenodo.org/records/25678838), 27 December 2026, 25 pages, by comparison with version 1. Theorem 1.1, Sections 2 and 3 and the proof in Section 4.1 are the same word for word, apart from reference numbers. Version 3 adds three figures, a summary table, a discussion with two conjectures and three open questions, and a link to Lean source. It also cites two further preprints by the same author. One is said to contain an earlier bound of the same order without explicit constants. The other is said to raise the Dirichlet perimeter factor from 1/4 to 1 and to reach Riesz orders from 19/20. I have not read either of them, the Lean source, or version 2.
- Both versions state that the work "was done overwhelmingly by AI models" under the author's supervision. This is the reason the heat paper says "if his estimate holds".

## What the preprint claims

For every open set O of finite volume in dimension at least two, with R the radius of the ball of the same volume:

1. **Theorem 1.1.** For σ ≥ 1 the Riesz mean is at most the Weyl term times ⟨1_O, (1 − (d+2)Δ/(12Λ))⁻¹ 1_O⟩/|O|, and this factor is at most 1 − d/√((d+1)² + 48ΛR²/(d+2)).
2. **Theorem 1.4.** The sum of the first n Dirichlet eigenvalues is at least the sum of the first n Pólya numbers, for every n.
3. **Theorem 1.3.** As Λ → ∞ the deficit contains at least one quarter of Weyl's perimeter term.
4. Neumann counterparts (Theorems 1.2 and 1.5), a magnetic bound (Theorem 6.1) and a short proof of a lattice theorem of Freericks, Lieb and Ueltschi (Theorem 1.8).

## What I checked

Scope: the chain that leads to (1.3) at order one, which is all that the heat paper and the [Riesz draft](../papers/berezin-volume-shift.pdf) use.

1. **Proposition 2.1.** Rederived. With γ the spectral projection, the identity (2.5) is exact, γ ≥ γ² and Plancherel on L²(O) give the two lower bounds, and the two matrix elements add up to ⟨u_p, u_q⟩. Cauchy's inequality (2.3) finishes it.
2. **Corollary 2.3, (2.10).** Rederived, including the factor (2π)^{-2d} and the scaling in Λ.
3. **Lemma 3.1(c).** The comparison argument is correct given the differential equation (b). I verified (b) by hand for d = 2 from the closed form g(y) = 1 − 4y²/3 + 8y⁴/15. For d = 2 the claim reduces to k² ≤ 7 on 0 ≤ k ≤ 2. I did not rederive (a) and (b) in general. Instead the [script](../python/check_goel_comparison.py) computes W by direct integration of its definition (2.9) for d = 2,…,7 at fifteen momenta from 0.1 to 10 and confirms W(k)/W∞ ≥ τk²/(1+τk²). The smallest gap on the grid is 7.7·10⁻⁶, at small k where both sides agree to leading order.
4. **Section 4.1.** The constant τ = (d+2)/12 and the passage to the resolvent are correct. The identity L_{1,d} = (2π)^{-d}·2ω_d/(d+2) makes the leading terms match.
5. **Lemmas 5.1 and 5.2.** The ball formula d·I_{d/2}K_{d/2} and the Bessel product bound were checked numerically in the [earlier review](claude-split-review.md). I read the proof of Lemma 5.2 and found no gap.
6. **Order σ > 1.** The Aizenman–Lieb step needs the scalar product to increase with Λ, which it does.

Not checked: the Neumann results, Theorem 1.3, the small cases of Theorem 1.4 (Lemmas 5.3 to 5.5), the magnetic and lattice sections, and everything outside this preprint.

**Mathematical verdict.** No error found in items 1 to 6. Confidence is high for items 1, 2, 4 and 6 and moderate for item 3 in general dimension, where the closed form rests on numerical agreement. Codex reached the same conclusion [independently](goel-input-review.md).

## How the two works compare

| | Goel, Theorem 1.1 | Heat paper, Theorem 1 |
|---|---|---|
| Object | Riesz means of order σ ≥ 1, eigenvalue sums | Heat trace at every time |
| Gain over the classical bound | Relative deficit of order (ΛR²)^{-1/2}, the order of the boundary term | Factor exp(−(πe/6) d t V^{-2/d}) |
| Sharpness | Order is sharp. The constants are not | πe/6 is the best constant across dimensions |
| Dependence on dimension | Explicit constants at each fixed d | Rate proportional to d, uniform in d |
| Method | Plane waves inside and outside the Fermi ball are not orthogonal in L²(O) | Cartesian powers and an oscillator, or Gaussians on a cycle |
| Symmetrization used | Riesz rearrangement for a resolvent kernel | Luttinger's inequality, or none in the cycle proof |
| Dimension one | Not covered | Covered |

A heat trace is an average of Riesz means of order one over the energy. So his theorem implies heat bounds, and no heat bound implies his.

## Four links between them

**1. His bound implies the original conjecture.** Averaging (1.3) against t²e^{−tΛ}dΛ gives the rate 3/2 for d ≥ 2. This deduction was already in [§1](../papers/heat-trace-bound.pdf#page=2).

**2. The midpoint bound has the same form and is stronger for heat traces.** With V = 1 and A(t) = (4πt)^{d/2}Z(t), the semigroup law and domination by the free kernel give

$$
A(t)\le\langle 1_\Omega,e^{(t/4)\Delta}1_\Omega\rangle
=\int|\widehat{1_\Omega}(k)|^2e^{-t|k|^2/4}\frac{dk}{(2\pi)^d}.
$$

The average of the first line of (1.3) is the same expression with e^{−x/4}, x = t|k|², replaced by

$$
m_G(x)=\mathbb E\,\frac{U}{U+(d+2)x/12},\qquad U\sim\mathrm{Gamma}(2+d/2).
$$

Since v ↦ 1/(1+cv) is convex and E(1/U) = 2/(d+2), Jensen gives m_G(x) ≥ 1/(1+x/6) > e^{−x/4}. So the midpoint bound is below the heat form of his bound for every set, every time and every dimension. The Gaussian kernel replaces his Yukawa kernel. The script confirms the inequality on a grid for d = 1,…,12.

Sample values for the unit-volume disc, where "midpoint" is the largest value of the right side over all sets by Riesz rearrangement:

| t | Powers, H(t)^d | Midpoint and Young | Midpoint, ball | Goel (1.3), heat form | Reflection |
|---|---|---|---|---|---|
| 0.005 | 0.9858 | 0.9894 | 0.9294 | 0.9521 | 0.7936 |
| 0.05 | 0.8600 | 0.8991 | 0.7786 | 0.8532 | 0.4546 |
| e/(4π) | 0.4489 | 0.6472 | 0.5564 | 0.7220 | 0.1884 |

At short times the midpoint bound for the ball (fourth column) beats the paper's envelope H, because its deficit is of order √t. After Young's inequality (third column) it no longer does. At the cutoff e/(4π) the envelope wins over both. The reflection bound, which needs Luttinger, is the best of all in low dimensions.

**3. Fractions of the boundary term.** For a set of finite perimeter the deficit in the midpoint bound is P√(t/(4π))(1+o(1)) by [Miranda, Pallara, Paronetto and Preunkert, Theorem 3.3](https://doi.org/10.5802/afst.1142). The true coefficient for a smooth domain is P√(πt)/2. So the midpoint bound keeps the fraction 1/π ≈ 0.318 for every set of finite perimeter. Goel's Theorem 1.3 keeps at least 1/4. The volume line of (1.3) keeps between 0.2165 (d = 2) and 0.2256 (d = 10) in heat form. The reflection bound keeps the full term, for the ball only. The same paper recalls ((1.1) to (1.5)) that Ledoux derived the isoperimetric inequality from the comparison ⟨1_E, e^{tΔ}1_E⟩ ≤ ⟨1_B, e^{tΔ}1_B⟩. So the midpoint bound sits between the heat trace and the isoperimetric inequality.

**4. The heat trace enters his proof, and reflection shortens it.** For d = 2 and 3 ≤ n ≤ 12 his Lemma 5.5 uses Luttinger's inequality and a table of 40 eigenvalues of the disc. The closed reflection bound for the disc of area π,

$$
Z(t)\le\frac{1}{4t}\Bigl(1-\sqrt{\pi t}\,\operatorname{erf}(t^{-1/2})+t(1-e^{-1/t})\Bigr),
$$

and his convexity step give the Pólya sum 2n(n+1) for every n from 1 to 12, without Bessel zeros and without the Faber–Krahn and Krahn–Szegő inequalities. It stops exactly where his Theorem 1.1 begins: at n = 13 it gives 361.9 against 364. The margin at n = 12 is small, 312.76 against 312. This is a numerical observation at sampled times, not a certified proof.

## Literature assessment

- The preprint does not mention heat traces beyond Luttinger's inequality in Lemma 5.5, and does not mention Harrell and Hermi's conjecture, Kac's bound or rates that grow with the dimension. A text search of both versions confirms this.
- The midpoint estimate uses only the semigroup law, kernel domination and the sharp Young inequality of Beckner and of [Brascamp and Lieb](https://doi.org/10.1016/0001-8708%2876%2990184-5). One web search for the inequality between the heat trace and the Euclidean heat content at time t/4 returned adjacent work of van den Berg and of Geisinger and Weidl and no statement of it. One search settles nothing. Priority is open, and I would expect the first display to be known.
- The Riesz draft already cites this preprint and uses Theorem 1.1 at high energies. Nothing there needs to change for version 3.

## Outstanding questions

1. Does the second preprint cited in version 3 (full perimeter coefficient, orders from 19/20) hold? If so its heat form would give the full boundary term for all sets of finite perimeter, which the midpoint bound does not.
2. Is there a heat argument that sees more than one intermediate time and still keeps the perimeter of the set itself, between the midpoint bound (fraction 1/π, any set) and the reflection bound (fraction 1, ball only)?
3. Can the observation in link 4 be certified with interval arithmetic? It would be a small remark for the author of the preprint.
