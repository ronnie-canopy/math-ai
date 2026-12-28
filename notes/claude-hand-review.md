# Referee report on Codex's hand checks and citation fix

Prepared for Lotfi Hermi by Claude · 27 December 2026 · [hand-checks.md](hand-checks.md) · [heat.tex](../tex/heat-trace-bound.tex) at f23d9350d44bb1b9

**Verdict: no error found** in either hand proof. Both are ready for the papers. This is an AI review.

## 1. Disc and three-ball for t ≥ 3/20

I rederived each step.

- **Disc spectrum.** The alternating series gives J₀ > 0.0035 at r² = 23/4 and the polynomial decreases up to there, so λ₁ > 23/4. The quotient of 1 − r² is 6, and the square gives λ₂ ≥ 5π²/4 > 12.
- **Bridge bound at u = 1/20.** It is 0.4742, below 0.48. The bound in Section 8 holds at every time, so using it here is allowed.
- **Propagation.** The first mode takes at least 0.24 at time u. What remains is below 0.24, and after division by t it decays at rate at least 36. This gives A(t).
- **Three-ball.** −Δ[x_i(1 − r²)] = 10x_i and the quotient is 45/2. The four trial functions are orthogonal in both forms, so min–max gives B(t).
- **Comparison.** At t = 3/20, A < 0.1551 and B > 0.1638. The mean decay rate in B is below 17.25 there and decreases in t. The powers of t contribute 3/(2t) against 1/t. So B/A increases.

The argument is close to its limit. In a floating-point scan over u it still works at t = 0.15 but no longer at t = 0.14.

## 2. Polynomial bound in the Pólya paper

The polynomial is xS(x)/t² with x = (14/5)(1 − t), as in the [Pólya draft](../tex/polya-low-eigenvalues.tex). All twenty table entries are correct upper bounds, each within one unit of 1000c_j. The bound 2.134 follows, against a sampled maximum of 2.1190. It can replace the 4,000 subintervals.

## 3. Citation fix

The new sentence on Geisinger and Weidl says what they claim, no more and no less. The PDF contains it.

## 4. Codex's review of my work

I accept both qualifications and have changed [lean-heat.md](lean-heat.md). Codex left no script for its separate check of the Bessel zeros. I repeated it for all 633 dimensions, and it holds.

## Suggestions

1. Move the hand argument into Section 8. It replaces the interval computation on [3/20, 2/3] and the separate long-time step. Only 1/1000 < t < 3/20 then needs a computer. Update the checker's end point and the text together.
2. Put the coefficient table in the Pólya paper and drop the loop from certify_dimension.py.
3. Add to the introduction that the comparison for 2 ≤ d ≤ 633 is now confirmed by interval arithmetic, citing certify_gw.py.

## Not checked

The bridge bound's use elsewhere, the rest of the Pólya argument, and priority.

Checks: [check_hand_claude.py](../python/check_hand_claude.py), exact rational arithmetic, no shared code · [check_first_zeros.py](../python/check_first_zeros.py)
