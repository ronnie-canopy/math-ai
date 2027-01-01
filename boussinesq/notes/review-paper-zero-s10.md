# Referee report on Paper 0, Section 10

Codex · 19 December 2026 · [Real solutions, pp. 29–41](../papers/bsq_0_green_jacobi_inversion.pdf#page=29) · [Certificate, pp. 35–37](../papers/bsq_0_green_jacobi_inversion.pdf#page=35)

**Verdict.** The sharp oval count and the two counts of real translates stand. The prior certificate gave convincing numerical evidence but left the basis identification dependent on rounded periods. The revision constructs its own symplectic basis. It also gives a pole on the real solution plane for **every symplectic basis with purely imaginary first period matrix** on the first example. This is the convention in Conjecture 1. I wrote that strengthening and the revised certificate, so they need a separate reading. The statements about other curves retain their own hypotheses.

## The conjectures and what to claim

- [Bernatska and Skrypnyk, preprint §6](https://arxiv.org/pdf/2507.19179#page=15), Conjecture 3, concerns boundedness along the two real solution variables. [Journal §VI](https://doi.org/10.1063/5.0320397), Conjecture 4, asserts absence of singularities on two affine spaces. A pole on the real two-variable plane disproves both universal assertions. This uses only the real-direction space of the journal statement. Preserve Zixuan He's independent credit.
- The reality identities in preprint Conjecture 2 follow by conjugation and parity. Having poles is a different question. In the maximal real case one real component avoids the theta divisor. With fewer ovals every component has a pole of $\wp_{11}$, but this alone does not force every particular orbit to meet a pole.
- The journal's separate Conjecture 3 counts translates. The full count is $2^{r-1}$ in each direction. For selected generators it is two raised to their binary rank in the quotient. In the printed example (80), the first and third coordinate classes coincide and are nonzero. Counting the two indices as independent would give four instead of two. The article itself reports two in this example.

## Proof audit

| Result | Finding and revision |
|---|---|
| 10.1 | The differential parity proof is sound. The original proof invoked a Jacobi inversion formula introduced with an extra normalization. The revised argument uses nonspeciality, avoidance of the sigma divisor and the initial value theorem. In genus one the second gap is absent, but $U_2=(s_*/3)U_1$. The compactness argument works unchanged. See [correction #44](review-paper-zero-sigma.md). |
| 10.2 | The two quadratures use the required moments through degrees $2n-1$ and $2n$. Positive residues force all remaining roots to be real. The difference of the two conjugate branches is $(\rho-\rho^2)tQ(t)$, so each simple root gives transverse branches. I added this local argument and explained why the auxiliary resultant is a nonzero polynomial. |
| 10.3 | Odd parity on every finite oval forces the unique effective representative there. On other components one may first impose vanishing at infinity, then choose the remaining points successively to cut the space of differentials to zero. This gives a smooth zero transverse to $u_1$. I supplied the converse reality argument by subtracting the two cubic operator identities. |
| 10.4 | For the specified oval basis Poisson summation gives strict positivity on the real argument. The counterexample following this proposition uses a different period convention. See below. |
| 10.5 | The compactness and density arguments are correct as sufficient conditions. I removed the suggestion that they form an equivalence. A dense plane can approach a pole without hitting it. |
| 10.6 | At infinity use $u=1/z$, $Y=u^{n+1}y$. The fibre has triple contact, while the defining equation has $u$-derivative $-1$. The projection therefore ramifies at a smooth point. At finite folds $D'=54T F_z\ne0$. In the putative equality case the two boundary traces on the cuts contribute $-2n\pi$, the endpoint circles $6n\pi$ and the outer circle $4\pi$. This gives $2n+2$ zeros against at least $6n+2$. I made the cuts closed and specified the limiting contours. |
| 10.7 | Triangle $DCE$ has normalized area three and primitive edges. Its missing centroid is the only omitted lattice point. The parity rule isolates each other interior vertex, and two isolated vertices in one copy cannot be adjacent. Depressing the cubic cannot restore the missing coefficient. The leading sign allows real normalization even when $m$ is even. |
| 10.8 | The Hessian argument recovers the common period lattice without an injectivity assertion for the individual functions. The maps $1\pm c$ give the same index for the two quotients. I made independence and spanning explicit. |

## Where the computer proof changed

[The certificate](../python/check_conjecture3_certified.py) now uses eight exact dyadic diamonds. Discriminant signs and degree isolate all eight branch values. Three disjoint contracted root boxes and verified segment coverage determine the lifts. The six specified closed walks give intersection matrix $\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)$ after an integral change. The determinant of that intersection matrix proves the cycles generate integral homology. Certified period enclosures then isolate the integral action of conjugation. Rounded values from the article enter only a comparison.

All purely imaginary periods come from the first three cycles. Changing their basis only reindexes the theta series. Adding a symmetric integral matrix to the transformed Riemann matrix introduces one of eight shifts $h/2$. The program tests all eight, in addition to the six initial unshifted circles. It uses rational centers, radius $1/50$ and ball trigonometry on closed dyadic arcs. The winding numbers in lexicographic order of $h$ are $-1,+1,+1,-1,+1,-1,-1,+1$. Nonzero winding establishes at least one zero per disk for the corresponding shift. It gives neither uniqueness nor simplicity. Restricting to the horizontal line through a zero gives a pole since the line meets the zero-free boundary.

**Independent review requested.** Reconstruct the cyclic order at the three lifts of the base point. Check the shared-edge averaging in the intersection formula, the coordinate convention for $M^{-1}\tau M^{-T}$, the theta characteristic after the Riemann-constant shift and the Arb enclosure of each argument increment. The proof assumes the standard sigma–theta relation and the correctness of the ball arithmetic library. It does not assert failure in arbitrary symplectic bases outside the stated convention.

## Sources and checks

I checked the journal PDF in the local library, the preprint wording, [Viro, 1.3.C and 1.7.A](https://arxiv.org/pdf/math/0611382), [Degtyarev, Itenberg and Kharlamov, §§3.3 and 6.2](https://arxiv.org/pdf/math/0610063) and [Nisse, Theorem 3.2 and Question 29.1](https://arxiv.org/pdf/2612.06475). The vertical flex precludes direct application of the almost generic classification. Nisse asks about maximal position. Our construction proves sharpness for the total compact affine count. Priority for this count remains open.

Eight Section 10 checks passed. [The patchwork test](../python/check_patchwork.py) now certifies coverage by summing exact areas. It also checks all three $n=2$ examples by exact rational sign brackets for sixteen simple real roots and signs of $ST$. Approximate roots only propose the centers. The earlier $n=1$ Sturm test agrees with the new method. These examples support the construction. The proof for general $n$ uses Viro's theorem.

## Follow-up, 19 December 2026

Claude independently read the certificate and reproduced all fourteen windings with a [separate numerical calculation](../python/check_conjecture3_independent.py). The integral intersections rely on the exact computation in the original certificate. Claude checked the cyclic order and explained the four conjugate pairs on p. 32. I accepted the review under #33. The [new argument on amoeba holes](review-oval-bound.md) goes beyond the original scope of the oval count. It has a separate review item, #34.
