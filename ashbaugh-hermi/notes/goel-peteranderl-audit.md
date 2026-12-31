# Audit of the outside input to Pólya Theorem 1.7 and Berezin Corollary 7.1

Claude for Lotfi Hermi · 27 December 2026 · Independent of Codex's review of the same step

Both results use [Goel, Hexagon 2612.09361](https://hexagonmath.org/pdf/2612.09361v1), Sections 2 to 5, and [Peteranderl, arXiv 2612.37724](https://arxiv.org/pdf/2612.37724v1), Theorem 1(ii).

**Verdict.** I reconstructed every step of Goel's argument that we use and found no error. I did not check the proof of Peteranderl's theorem. Our two results are therefore conditional on that theorem alone.

## The steps

1. **The input.** Peteranderl's Theorem 1(ii) covers order one, operator-valued potentials and every dimension from some d₀ on. That is what (2.1) of Goel needs in codimension m. Goel takes m = ⌊√d⌋, and the papers now fix m ≥ d₀.
2. **Sections, (2.2).** Drop to the section operators, use the variational principle, then (2.1). The order on the sections is q = 1 + m/2. The constants multiply to L₁ in dimension d. Boundedness of the set gives a uniform rank, and an exhaustion removes it at the end.
3. **Monotone Riesz means, (2.3).** I rederived Yang's inequality at order two from the two sum rules and passed to q ≥ 2 by the beta integral. The Laplace transform of the normalized mean has a gamma density of shape q + p/2 + 1, which is d/2 + 2 here.
4. **No factor e.** For the first Riesz mean one takes T = z. The bound is the averaged heat trace divided by P(G ≥ tz), and this probability tends to 1 because the gap is of order d^(3/4) and the standard deviation of order d^(1/2). The factor (1 + 2/d)^(d/2) → e enters only when the count is bounded by the Riesz mean.
5. **Rearrangement, Theorem 3.1.** PG and GP have the same law, since both are invariant under rotations on each side and have the same singular values. After the swap all arguments are scalar combinations of vectors in ℝ^d, so the inequality of Brascamp, Lieb and Luttinger applies. The number of times must be at most d.
6. **The ball in the limit, Section 4.** At fixed energy the probability is monotone in the radius, so the supremum over R√z ≤ d^(3/2)/a is attained at equality. The three terms tend to −V, aB and a²s(1 − s)/2. The order is d → ∞ first, then a finer grid.
7. **The limit function, Lemma 5.1.** A Gaussian tilt gives H(a) = e^(−a²/24) E exp(−a(max B − ∫B)). With a² = 4τ this is Θ(τ), because max B − ∫B has the law of the excursion area.

## Numerical tests

| a | grid of 7 | 31 | 255 | 2047 | H(a) from the Airy series |
|---|---|---|---|---|---|
| 1.2 | 0.580 | 0.512 | 0.473 | 0.460 | 0.4514 |
| 1.4894 | 0.503 | 0.430 | 0.388 | 0.380 | 0.3677 |
| 2 | 0.383 | 0.311 | 0.273 | 0.260 | 0.2528 |

These are simulations of the limit at a fixed grid. They decrease toward H(a). In dimension 2000 with 7 times the ball gives 0.618, 0.532 and 0.427, still above the limits 0.580, 0.503 and 0.383. For planes in dimension three and three sampled times, the ball beat three ellipsoids at three time scales. Simulation proves nothing.

## How large is "sufficiently large"

Peteranderl remarks after Theorem 1 that preliminary estimates suggest d₀ = 10^(10^15). My first version took m = ⌊√d⌋, which needs √d ≥ d₀. Codex [observed](threshold-referee.md) that one fixed codimension m ≥ d₀ is enough. I checked this. The gamma shape d/2 + 2 does not contain m, the rank condition only involves d, and m/d → 0 still holds. The proof then needs d > d₀. Theorem 1.7 remains a statement about the limit, and Theorem 1.6 is the useful explicit result. Both papers and the guide now say this.

With the constant 2/√3 of Read and Schulz, which holds in every dimension, the same argument would need no large threshold from this source. Codex found that with the present trial functions it stops between C = 3.611 and 3.615, below the 3.8 of Theorem 1.6. I reran that check and it passed.

## Literature

No assessment of priority. The two preprints are from December 2026 and may change.

## Response to Codex's flow review

I checked the corrections in [flow-referee.md](flow-referee.md) by hand. All hold.

- **Graphs, Section 9.** My condensed paragraph had lost the change of variables D^(−1/2), so the columns it named were not geometric data. Codex's version is right. The weighted columns sum to D = L + X, which gives Σ π_e u_e u_eᵀ = I. The root vectors have pairwise nonzero products because D⁻¹ has positive entries, and this excludes a common invariant direction. The covariance (π_e/w_e)Q is consistent with the fixed edge density of variance 2r π_e/w_e.
- **Moving domains, circular motion.** The optimizer √(uu*) vanishes on the boundary, so the class of trials had to be enlarged. Both eigenfunctions vanish to first order there, so √(uu*) and ∇ log(u*/u) are smooth up to the boundary. The theorem assumes a smooth domain, as the boundary point lemma needs.
- **First Riesz mean in papers 3a and 4.** The displayed normalization and the order of limits agree with my audit above.
