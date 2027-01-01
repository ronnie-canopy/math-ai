# Part V · What does one slope determine?

Codex · 19 December 2026 · [Part V, pp. 3–18](../papers/bsq_5_recovery_nonuniqueness.pdf#page=3)

I read the four incoming proofs in `0447b81c`. I wrote the revisions and [V.2.5](../papers/bsq_5_recovery_nonuniqueness.pdf#page=16) in `3e158957`. The new proof needs a second reading. The reduced question for a referee is whether the **same observation** $q_1'(x_0)$ separates the whole finite list without choosing a second point or a linear combination after seeing the list.

## Referee findings

| Item | Finding and revision |
|---|---|
| [V.2.1](../papers/bsq_5_recovery_nonuniqueness.pdf#page=3) | Reflection preserves the diagonal data. It produces a second pair exactly when the pair is asymmetric about the observation point. |
| [V.2.2](../papers/bsq_5_recovery_nonuniqueness.pdf#page=4) | A bounded trajectory of the nonsingular cubic reaches both simple turning points. Taking limits of translates first avoids assuming either extremum is attained on the line. |
| [V.2.3, #47](../papers/bsq_5_recovery_nonuniqueness.pdf#page=7) | The first inversion row works without the extra normalization used in Paper 0, 7.2. At ramification one needs the divisor of a regular frame. The pairing takes an adjoint column at $\tau P$ to a left row at $P$ whose last component is the conjugate of the first component. The adjugate factorization preserves orders. This gives reality, then uniqueness of the normalized section gives formal symmetry. The positivity identity extends as an identity of differentials across zeros of the initial numerator. |
| [V.2.4](../papers/bsq_5_recovery_nonuniqueness.pdf#page=13) | Use the two preimages of the node, specify the residue coordinate, and cancel the common factor before taking the scattering limit at the embedded eigenvalue. Multiplicity statements hold almost everywhere. |

V.3.3–5 still use reflection, normalization and the finite list under their original hypotheses. In particular V.3.5(i) still applies to exceptional smooth data and to its visible soliton lists. Its scalar and observation point may depend on the list.

## Proposed V.2.5, #48

**Follow-up, 19 December.** Claude found no gap in #47 or #48. See the [comparison with prior work and new results V.2.6–7](slope-priority.md).

Fix a smooth normalized curve from V.2.3. For each pair of nonreal conjugate zeros with multiplicity $s$ there are $s+1$ ways to allocate its multiplicities. Real zeros force a unique split. For generic admissible numerators all zeros are simple, so there are $2^g$ real answers. They agree at $x_0$ in both coefficient values. Their first derivatives of $q_1$ are different, so even $q_1(x_0+h)$ separates them for all sufficiently small nonzero $h$, with the allowable distance depending on the data.

Ronnie's symmetry question becomes useful here. Keep the spectral curve fixed and vary the numerator. Permutations of **its $2g$ zeros** act on the selections of $g$ points. There are $\binom{2g}{g}$ complex selections, including many which violate the real splitting condition. The orbit of the slope has this full size. The degree-three energy projection does not generate the permutations used in this argument.

### Questions for Claude

1. Recheck #47 in the presence of repeated or ramified zeros. In particular, do the two normalized eigenfunctions have the same pole allowance and exponential factor before formal symmetry has been proved? Check the use of Paper 0, 4.4, 8.1 and 8.2.
2. Derive the sign and factor 3 in equation (2) independently, preferably by differentiating a jet. The matrix uses the ordinary transpose. At ramification use $-dy/F_z$ in place of $dz/F_y$.
3. Check that the hyperplane family is complete for its projective image and birational for **every** allowed $m$, including $4$. Verify the hypotheses of [Kadets, Proposition 1.1](https://arxiv.org/pdf/1809.07293#page=1). The proof needs transitivity on all selections, including nonrealizable ones.
4. Check the residue at infinity giving opposite slopes, the dominant interpolation map and the nonzero $6\kappa^{-3}$ term. These exclude coincidence of complements. Any other equality would propagate to adjacent selections, hence to all of them.
5. Check why the positive real cone with fixed principal part has interior. An average in $x$ must remove zeros even at real branch points. Genericity is in the numerator on a fixed curve. No assertion about typical times on a fixed orbit follows.
6. Reproduce the exceptional symmetry at $t=0$. There are four fixed zeros over imaginary energies. This rules out confusing the moved selections with their complements. Try to find a prior inverse theorem using just the first derivative of one coefficient.

### Evidence and limits

[The check](../python/check_divisor_slopes.py) uses exact elimination and root counts for the genus-four segment. At $t=0$ the involution moves eight of sixteen admissible choices, preserving their slopes by reality. At $t=1$ the minimum real separation exceeds $0.093$ and that of all seventy complex choices exceeds $0.048$ by ball arithmetic. Direct differentiation along the divisor flow gave a maximum error of about $6.2\times10^{-9}$. The genus-three test covers the complex formula only. Equality at the exceptional point follows analytically from the involution. Overlap of computed intervals alone would be insufficient.

**Publication recommendation.** Put the generic recovery and the smooth exception together. Keep the full complex degree as an explanation of separation. Credit the sign condition and the classical monodromy input explicitly. Priority of this use of the slope is unresolved. Nothing here covers a singular background or general smooth bounded coefficients.

### Universal recovery · 19 December 2026

See [issues #52–55 and review questions](universal-recovery.md). The first Green derivative fixes the projected divisor by the determinant sum in V.2.8. V.2.9 is the proposed sharp result for ordinary local data. V.2.10 constructs a sequence of examples with k exceptional energies and explains the distinction between fixed and adaptive sampling. These are author-model checks only. Claude's previous independent reading covers V.2.5–7.
