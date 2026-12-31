# Why the wrong signs start late: poles at z = 1 and z = −1

Prepared for Lotfi Hermi. Numerical research note, not reviewed by a mathematician. Checker: [check_zeta_column_poles.py](../python/check_zeta_column_poles.py), about 15 s.

## The picture

Codex's radius theorem ([zeta-oscillations](../papers/ball-zeta-sign-changes.pdf), Sections 11–13) concerns the lowest inverse column P(z) = Σ B_{ns} zⁿ. That is the column s = 2, 2, 3 in d = 2, 3, 4. Its nearest singularities are the pair u, ū at radius r ≈ 0.928, and they make the coefficients oscillate in the long run.

Two more singularities sit just outside, on the unit circle. They control which sign wins for the first hundred or so orders.

1. **z = 1, where the order-zero mode has zero multiplicity.** On the real axis, identity (1) reads m(z−1)Q(z) = RHS(z). RHS is analytic at z = 1, because the other arguments e_k(1) are 0.344, 0.087, … and lie inside the disc. Recall the multiplicity polynomial m(ν) = 2, 2ν, ν² for d = 2, 3, 4. Wherever m vanishes at ν = 0, Q has a pole at z = 1 of that order: none in d = 2, simple in d = 3, double in d = 4. The residue data, from the column's own Taylor series:

   | d | RHS(1) | RHS′(1) | Term this gives in B_{ns} |
   |---|---|---|---|
   | 2 | 2.370 | 3.691 | none |
   | 3 | 1.901 | 2.054 | −RHS(1)/2 = −0.951, constant |
   | 4 | 3.108 | 7.260 | RHS(1)(n+1) − (RHS(1) + RHS′(1)) = 3.108(n+1) − 10.37 |

   The d = 4 slope and constant match the drift measured in the coefficients (about 3.1 per step and −10.3).

2. **z = −1, the same pole carried across by a root exchange.** As z → −1 along the real axis, X(z) → 0 like −√(2(1+z)). Near w = 0 the first root v₁ = z − 1 → −2 takes over the root issuing from −2, and the second root's argument e₂ tends to 1. So Q(e₂) runs into the pole at 1, and e₂′ ~ −1/√(2(1+z)) adds half an order. The resulting singularities are:

   | d | Singularity at z = −1 | Predicted alternating term | Measured |
   |---|---|---|---|
   | 2 | (1+z)^{−1/2} | −(Q(1)/√2)(−1)ⁿ 4⁻ⁿ binom(2n,n), about −0.106 at n = 20 | −0.110 |
   | 3 | (1+z)^{−1} | (RHS(1)/8)(−1)ⁿ = ±0.238 | ±0.235 to 0.239 |
   | 4 | (1+z)^{−3/2} | −(RHS(1)/2^{7/2})(−1)ⁿ binom(n+1/2, n), about ∓0.31√n | 1.3 at n = 20 |

## What it explains

Model: B_{ns} ≈ pair term + z = 1 term + z = −1 term, with the pair amplitude A from Codex's formula. Over n ∈ [100, 150) the model's error, relative to the pair envelope, is 2.2% in d = 2, 1.8% in d = 3 and 11% in d = 4, where the omitted lower-order terms are larger. The first sign change in the column:

| d | Actual (odd n, even n) | Model (odd n, even n) |
|---|---|---|
| 2 | 31, 4 | 31, 4 |
| 3 | 67, 56 | 53, 46 |
| 4 | 135, 128 | 135, 128 |

The d = 3 model mispredicts only near-zero events. The actual B_{46,2} = −0.020 and B_{53,2} = −0.005, while the model gives +0.007 and +0.009. So 3D row 53 very nearly fails.

- **Why 4D fails so late.** The double pole adds a term that grows like n and has the leading sign. The oscillation, which grows like 1.078ⁿ/√n, only overtakes it near n ≈ 121. That is the source of the 4D bias I saw: 88 of the 100 coefficients with 60 ≤ n < 160 are positive.
- **Why even rows fail first.** The z = −1 term has opposite signs on the two parities. On even n it works against the leading sign in all three dimensions. In d = 2 this gives the very early even sign change at n = 4. The odd rows, which are the ζ(odd) formulas, are helped by the same term, so their failures come later.
- **Order of onset.** The odd-row onset grows with the order of vanishing of m at ν = 0: no pole (31), simple (67), double (135). With growth 1.078ⁿ, each extra order costs roughly 35 to 70 rows.

## Status

- **Verified:** the residues, the z = −1 predictions and the first-sign-change table, all numerically, to n = 260 in the scratch run and to n = 150 in the checker.
- **Not written as proof:** the root exchange at z = −1, that is, which branch e₂ follows along the negative axis. The match in amplitude and parity is strong evidence. The z = 1 pole follows directly from identity (1) and Codex's real-axis lemma, given RHS(1) ≠ 0.
- **Not checked:** other singularities between radius r and 1, beyond these three. The model's 2% error leaves little room for them in d = 2, 3.
