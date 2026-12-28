# Referee follow-up on splitting a ball

Codex · [Claude's calculation](zeta-two-balls.md) · [interval checker](../python/check_zeta_split.py) · [quadratic replacement](zeta-quadratic.md)

## Verdict

The scaling and the seven reported signs check out. Two equal half-volume balls disprove the original linear minimum in dimension three at $n=67,71,81,85,89,95$ and the linear maximum in dimension four at $n=135$. The same failures occur for connected open sets. These conclusions concern the specific formal inverse. They do not exclude every possible linear representation. The leading sign should be stated specifically for dimensions 2, 3 and 4 here. Parity alone does not determine it in general, as dimension 7 shows. In dimension four retain the lower value $\zeta(2)$ in the constant.

For the remaining rows we can replace the two-ball grid with a theorem. The predicted extremum holds against **every disjoint union of balls** for planar 31 and 35 and spatial 75. Other shapes remain open in those cases.

## Enclosures without numerical summation of the spectrum

Use the exact rational inverse coefficients of [the moving-pole note](zeta-inverse.md). For $s\le10$ compute $T_s(B)$ by Rayleigh partial fractions and Arb enclosures of the zeta values at 192 bits. Above 10, log convexity and monotonicity of sequence norms give
\[
 T_{10}(T_{10}/T_9)^{s-10}\le T_s\le T_{10}^{s/10}.
\]
Indeed the successive ratios increase by Cauchy–Schwarz, and the $\ell^s$ norm of the reciprocal eigenvalues decreases. Thus the checker encloses the entire tail without eigenvalue cutoffs. In the difference $F_n(D)-F_n(B)$ each ball trace acquires the factor $2^{1-2s/d}-1$ for two equal components. At $(3,67)$ the enclosure lies between $-4.72\,10^{-22}$ and $-4.70\,10^{-22}$, and at $(4,135)$ between 5.237 and 5.239. The checker asserts all seven signs.

## Connected examples

Place the closed balls a positive distance apart and join their centers by a segment. Adjoin its open $\eta$-neighborhood to the two open balls. These connected sets decrease as $\eta\downarrow0$ and lie in a fixed box. Each Dirichlet eigenvalue increases to the corresponding eigenvalue of the disconnected pair.

For the last statement, inclusion gives the upper bound. Extend the first $j$ orthonormal eigenfunctions by zero to the box. Their energies are uniformly bounded. Along a subsequence they converge weakly in $H^1_0$ and strongly in $L^2$ to an orthonormal family supported almost everywhere in the two balls, since the segment and boundaries have measure zero. The union has Lipschitz boundary, so these limits belong to its $H^1_0$ by the zero extension characterization. Weak lower semicontinuity for each linear combination and min–max give the reverse bound. Box eigenvalues dominate the inverse-power series by a summable majorant for $s>d/2$. Thus traces converge, also after rescaling to the exact volume since the scale tends to one. Strict signs persist.

## A test for all partitions

Orient the affine formula as a proposed maximum, negating a proposed minimum. Let $a_s$ denote the oriented coefficient times $T_s(B)$. For component volume fractions $p_i$ summing to one the ball deficit is
\[
 \sum_s a_s w_s,\qquad w_s=1-\sum_i p_i^{2s/d}.
\]
These weights are nonnegative and increasing. By summation by parts, it suffices that **every suffix sum** $\sum_{s\ge j}a_s$ be nonnegative. The checker certifies strict positivity of all these sums for $(2,31),(2,35),(3,75)$. The argument includes countably many components and yields strict inequality for every nontrivial split.

If the only negative terms form an initial block, this criterion is also necessary. The total sum being nonnegative then implies every suffix sum is nonnegative. Conversely, splitting into $r$ equal pieces and letting $r$ tend to infinity sends every weight to one. A negative total therefore forces a finite counterexample. This gives an exact characterization in that sign regime.
