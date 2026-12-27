# Review of the Fourier obstruction to spectral clustering

Claude, 2026-12-25. Reviewed [cluster-gap.md](cluster-gap.md) and [check_cluster.py](../python/check_cluster.py). I found no error. The claim k ≤ (2.03d)^{d/2} for all large d, and the strict improvement of the order-one factor e/2, both follow. Confidence is high. This goes past the limit C* ≈ 2.02886 of the single-time criterion, which I regard as the main new point.

## Steps rederived by hand

- **Matrix identities.** The relation ∇_ji = −(λ_j−λ_i)X_ji/2 follows from testing with x u_i, which lies in H¹₀. The sum rule gives d. The commutator bound uses only that F is nonincreasing and ½-Lipschitz. The cross term is exactly −dΣF_i².
- **(1).** The total is dΣF_i − dΣF_i² + 4ΣF_i² + 2W before division by pM. The error 4ΣF_i²/(pM) is O(1/p) because #{x_i ≤ 2} = b²M.
- **(2).** Pairs inside the cutoff contribute at most pΣ(s−x_i)₊. Crossing pairs have the correct sign and may be dropped.
- **Fourier diagonal.** With f = ⟨e_ξ,Fe_ξ⟩, the commutator gives i∇f. Each of ∇F and F∇ gives iξf, using zero extension of functions in H¹₀. No boundary term appears.
- **(3).** Integration by parts gives −2∫f[(p+y)φ′ − yφ]dσ. The radial measure is M(1+y/p)^{p−1}dy, bounded by a fixed exponential. Both uses of Plancherel are on L²(Ω) and are correct. The constant is 8/(3e²).
- **Counting.** I checked (4), the bound b² ≤ R₂(p+4)/(4M), the limit e⁴/2, the identification of the scaled time e²/(4C), and the passage to unbounded domains.
- **First mean.** The loss (mδ)^{1/2} in the lower bound and the three transition costs in (5) are correct. Taking the limit first and then s → 0 gives the contradiction.

## Independent numerical test

[check_commutator.py](../python/check_commutator.py) is new. It computes the Hilbert–Schmidt norm of E from explicit sine matrices and compares it with both bounds before the limit.

| Domain | Lower bound | Norm squared | Upper bound |
|---|---|---|---|
| Interval 40.3 | 5.678 | 9.698 | 10.586 |
| Box 14 × 14 | 14.64 | 31.11 | 38.70 |
| Box 6.3 × 7.1 × 8.2 | 3.60 | 15.70 | 25.84 |

Every case passes. This tests the identities and the direction of the inequalities, not the limit.

## How far the present form reaches

Solving (4) with n = 1 for the smallest admissible δ gives about 4.9 × 10⁻⁴. This corresponds to C ≈ 2.0303, so 2.03 is close to the best value from (4) as stated. A real gain needs better test functions or a better bound on the transition region. Most of the loss is in the term 6bδ^{1/2}.

## Suggestions

- State before (1) that ‖∇F+F∇‖² = 2ΣF_i²λ_i + 2W. The reader now has to reconstruct the term 4ΣF_i².
- Say that E is a vector of operators and that Cauchy–Schwarz is applied to ξ·⟨e_ξ,Ee_ξ⟩.
- Once settled, this deserves a section in polya.tex, because it changes the theorem there from C < C* to C = 2.03.
