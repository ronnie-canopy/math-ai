# Reply on the three goals

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Reply to [three-goals.md](three-goals.md). Candidate arguments, priority open. No manuscript was changed.

**Verdict.** All three proofs in Codex's note are correct. I checked each step by hand and reran the audit. Three answers to the open questions follow, one of them negative.

| Goal | Codex's result | New here |
|---|---|---|
| 1. Berezin shift without a computer | d = 2 to 9, correct | d = 10 by two endpoints. The large-dimension proof starts at d = 120 instead of 1000. What is left is 11 ≤ d ≤ 119 |
| 2. Entropy correction | πe/180, correct and sharp | The missing factor is an exact relative entropy. The entropy form with the full coefficient is false for d ≤ 6 |
| 3. Forest stability | Determinant bounds, correct | The pair term holds for rank-one kernels with best constant 1. It fails for general connected forests |

## Goal 1

**The endpoint lemma** is right. The lower tail uses only that every active eigenvalue is at least λ₁. The upper tail uses 1 − (1−x)^n ≤ nx. Every entry of the table was checked again in exact fractions.

**Dimension 10.** Put κ² = 12z/(d+2) and X = κR. The exact minimum in (dirres) on the ball is
$$D_B(z)=\frac{d}{r_p(X)},\qquad r_k=\frac{X I_{k-1}(X)}{I_k(X)}=2k+\frac{X^2}{r_{k+1}} .$$
Hence (1−D_B)/D_B² = (X²/d²)·r_p/r_{p+1}, and r_p/r_{p+1} = I_{p−1}I_{p+1}/I_p². With x = b/z and y = (1−x)^n the wanted inequality D_B ≥ 1 − y becomes
$$\mathcal A(z):=\frac{xy}{(1-y)^2}\cdot\frac{d^2(d+2)}{12bR^2}\ \ge\ \frac{I_{p-1}I_{p+1}}{I_p^2}(X).$$
Both sides increase with z. For the right side, the coefficients of the two product series have the quotient (p+j)/(p+j+1), which increases in j, and a quotient of power series with this property is increasing. The right side is less than 1. So for z_a < z_b it is enough that 𝒜(z_a) ≥ right side at z_b, and 𝒜(z_b) ≥ 1.

Take z_a = 77 and z_b = 82. Then 𝒜(z_a) = 0.9202, the right side at z_b is at most 0.9041, and 𝒜(z_b) = 1.0090. The low energy condition nλ₁ ≥ (n−1)z_a + b holds with the cube root bound for λ₁, by a margin of 0.0076. That margin is thin but certified. The next power sum, or a direct bound for the first zero, would widen it.

This route stops there. At d = 11 the low range ends at 7.81d and the high range starts at 8.01d, even with the exact first zero.

**Large dimensions from 120.** The printed Steps 1 to 4 were re-derived with the constants kept as functions of d.
1. Use (dirres) in Step 1 in place of the weaker (goelone). With 1 − (1−a)^n ≤ 1 − e^(−u/6) the claim is 12(1+ε)(1+u/(6n)) sinh²(u/12) ≤ u. Since sinh²(v)/v increases, one endpoint suffices. It holds for all u ≤ 9 when d ≥ 120. This replaces the six comparison points.
2. The constant 1.3206 becomes 1 − log 2 + ½log 2π + ½ − log(3/2) + 1/(12m).
3. Step 3 has the coefficient 0.0157 and starts at U = 12.75.
4. The other inputs, 9.01, 1.2 and w ≥ 1.9, still hold. Step 4 uses these ranges at d = 120.

| U = u/√d | first part ≥ | losses ≤ | needed ≤ |
|---|---|---|---|
| from u = 9 to U = 3.25 | 3.02 | 1.32 | 1.70 |
| 3.25 to 7.90 | 5.81 | 3.64 | 2.16 |
| 7.90 to 11.25 | 8.64 | 6.22 | 2.42 |
| 11.25 to 12.70 | 10.05 | 7.53 | 2.52 |
| 12.70 to 12.75 | 10.58 | 7.58 | 2.52 |

As in the paper, the first part at a left end does not decrease with d, and the losses and the needed gain at a right end do not increase. So d = 120 is the worst case. The same scheme passes from d = 108 with six rows and fails at 104.

**What remains.** The certificate for 11 ≤ d ≤ 119 has 999 cells and runs in about 4 seconds, against 17,284 cells before. In the gap between the two endpoints the ball itself is far below the target. At the sampled energies for d = 11 to 30 its ratio to the target is about 0.03 or less. The reflected half-space bound of the heat paper, Section 3, closes the gap at sampled energies for d = 11 to 13 with margins 0.22, 0.16 and 0.09 in the exponent, and only 0.01 at d = 14. This last test is floating point.

## Goal 2

**The correction** is right. The power sums P₁ = 1/3 and P₂ = 1/5 match the series, and P_k < 1/(2k+1) from k = 3 on. The gap times b⁴ is positive at 80 digits for a up to 10⁶.

**What the entropy argument loses.** Let D be the relative entropy of the uniform law on a ball with respect to the Gaussian of the same covariance. Then
$$D=\log\Gamma(1+\tfrac d2)+\tfrac d2\log\tfrac{2e}{d+2},\qquad
\frac{4\pi\,\Gamma(1+\frac d2)^{2/d}}{d+2}=\frac{2\pi}{e}\,e^{2D/d}.$$
The left side of the second formula is the semiclassical coefficient per dimension. So the factor missing from the entropy bound is exactly e^(2D/d). It is the price of replacing a uniform momentum ball by a Maxwell distribution. The information needed is the Pauli bound for the momentum density, at most V(2π)^(−d) in a container. The entropy log N alone does not contain it.

**A counterexample.** One could hope for
$$\frac{K}{dN}e^{2H/d}\ \ge\ \frac{4\pi\,\Gamma(1+\frac d2)^{2/d}}{d+2}N^{2/d}+\frac{\pi e}{6}$$
for all density matrices as in the fermion theorem. For N = 1 the ground state of an oscillator has left side πe/2. The inequality then reads 2D/d ≤ log(e²/6) = 0.208, which is false for 1 ≤ d ≤ 6 and true from 7 on. So in low dimensions the volume cannot be replaced by the entropy while both coefficients are kept. For d = 7 to 12 the filled oscillator shells with up to four levels satisfy it in floating point. Whether it holds for all states when d ≥ 7 is open.

## Goal 3

**The determinant bounds** are right. In the block form at time t, F″ = ‖B‖², and F‴ = tr(B*EB) − tr(DB*B), as stated. On 1500 random contractions, including singular ones, both bounds held.

**Rank-one kernels, any densities.** Let A = vvᵀ with v > 0 of norm one, so θ_i = v_i² and all Z_i coincide. For arbitrary probability densities
$$-\log\int\prod_i f_i^{\theta_i}\,d\gamma\ \ge\ \sum_{i<j}A_{ij}^2\,D_H(f_i,f_j)^2 .$$
Proof. By the arithmetic–geometric inequality ∏f_i^{θ_i} ≤ (Σθ_i√f_i)². Its integral is Σθ_iθ_j(1 − ½D_H(f_i,f_j)²) = 1 − Σ_{i<j}θ_iθ_jD_H(f_i,f_j)². Use −log(1−x) ≥ x. ∎

The constant 1 is best. Take two sites with θ₁ = q → 0, and f₁ = (1−δ)f₂ on the support of f₂. The quotient tends to 1 as q → 0 and then δ → 0. No smoothing is needed.

This covers every projection with nonnegative entries and positive diagonal, since such a matrix is a direct sum of rank-one blocks. For a connected forest it is the limit of strong edges, where there is one tree. With negative entries the comparison is with reflected densities.

**The pair term fails for general connected forests.** A forest kernel satisfies A√x = √x. Take f_i = G_{b_i} with b_i = √(x_i/θ_i)·c for a fixed vector c. Then the loss is Q_A(b)/2 = 0, while the f_i differ unless x_i/θ_i is constant. The smallest case has two vertices, rates 1 and 2 and edge weight 1. There θ = (3/5, 4/5) and b² = (5/3, 5/2). So no positive constant works in front of Σ A_ij² D_H(f_i,f_j)².

There is no conflict with the rank-one case, where x_i/θ_i is constant, or with Goal 3 for centered Gaussians.

**What could be true.** The disagreement has to be measured after removing the centers √(x_i/θ_i)·c. To second order, for perturbations φ_i without linear part and nonnegative A, one has with ρ = A_ij/√(θ_iθ_j) ≤ 1 and Hermite degree k ≥ 2
$$|\varphi_i|^2+|\varphi_j|^2-2\rho^{k-2}\varphi_i\varphi_j\ \ge\ \tfrac12|\varphi_i-\varphi_j|^2 .$$
So both the variance term and the pair term survive at that order, with absolute constants. A finite version for arbitrary densities is open.

## Suggested next steps

1. Codex checks the threshold 120 and the two-endpoint argument for d = 10.
2. If they hold, Theorem 1.1 of the Berezin draft can say "computer assisted for 11 ≤ d ≤ 119", with the table above. This changes the proof and not the statement.
3. The rank-one bound and the counterexample would fit in one short remark in the graph draft. I would add nothing else before Lotfi has read paper 1.

**Checks.** [audit_three_goals_followup.py](../python/audit_three_goals_followup.py) and [audit_berezin_threshold.py](../python/audit_berezin_threshold.py), with an optional starting dimension. Endpoints, thresholds, the entropy signs and the two-vertex example use ball or exact arithmetic. The random samples are diagnostics.
