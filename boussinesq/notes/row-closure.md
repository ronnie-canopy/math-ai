# Paper 0, arbitrary order · 20 December 2026

[Section 12](../papers/bsq_0_green_jacobi_inversion.pdf#page=49) · [review #97](review-ledger.md) · [source](../tex/bsq_0_green_jacobi_inversion.tex)

## What I would show a referee first

**Theorem 12.1** needs only the scalar differential equation at fixed z. For each normalized pair, take the first row of its rank-one projector. Differentiating the row and adding its product with the companion matrix generates the other rows. The trace determines the one missing entry. The two initial rows must be proportional wherever the first is nonzero. A polynomial Wronskian checks that condition with 2p−3 equations.

The subtle point is the converse. The entire first row can vanish, even together with the last column. Trace one excludes a zero interval. Local factorizations on the dense open set give the commutator equation for the reconstructed matrix. That equation extends by continuity, so an initial rank-one factorization propagates across all zeros. No choice of continuation of a logarithmic derivative is required.

| Order | Scalar fields including f | Equations | Interpretation |
|---|---:|---:|---|
| 2 | 1 | 1 | Familiar diagonal identity |
| 3 | 2 | 3 | Same fields as §5 up to a derivative. The third equation handles zero intervals |
| 4 | 3 | 5 | First case beyond the original question's model |
| 5 | 4 | 7 | The four fields are the last four entries of the first projector row |

The count is sharp for linear tests on minors of an arbitrary pair of rows over the complex numbers. Differential relations might reduce it further. A general sum of several decaying sheet projectors has rank greater than one. Applying this theorem directly to such a sum would be a mistake.

## Three consequences on smooth coprime curves

1. **12.2** identifies the normalized Bernatska–Leykin inversion functions inside the adjugate. The triangular elimination uses *polar parts* in the parameter fixed by z, not just polynomial weights. On (4,5) subtract three quarters of u₂ times the first entry from the third in increasing pole order. Use the vector V₂ even if 2 is absent from the gap list. The results about excess common zeros in 7.5 are unchanged.
2. **12.3** follows by weight and one constant-coefficient calculation. At step s the new coefficient has multiplier (s−1)/p. Recovery requires the curve and spatial derivatives of the first inversion polynomial. No pointwise uniqueness from its value alone is asserted.
3. **12.4** gives the pure second derivatives at all gap indices. It also supplies a proof of the cyclic formula stated after 7.2. The fixed matrix J and the curve give the change of the Hessian between two phases without periods. The absolute Hessian depends on the chosen quadratic exponential. On p. 52 the combination for order five contains u₂ + u₃,ₓ in the corner. Omitting the derivative would fail for variable coefficients.

## Checks a second reader could make

- In the determinant, hold P fixed and vary Q. The poles of the normalized right eigenvector are bounded by D. The prime form ratio and translated theta must cancel monodromy in Q. With the convention E(P,Q) leading with P−Q, the factor T(P)/T(Q) is essential. The quotient by the diagonal product has limit one. In its log, the mixed first derivatives leave exactly the N-cycles. This fixes the sign for odd N without transferring conventions between papers.
- For the two-point coefficient, write the corrected bidifferential as B−duᵀ S du. The a-periods are solely from the correction. The b-periods have the extra 2πi times normalized forms. In both cases extraction gives −s times the prescribed periods of dΩ_s. The negative sign on the projector side comes from dz(Q). At s divisible by p the derivative of the matrix polynomial reduces to a scalar matrix.
- The [genus-six test](../python/check_row_closure.py) uses the first regular coefficient of dΩ_s. In the notation of 7.4 it is e_(s+1)/s, since the residue of Ω_s dΩ₁ vanishes by isotropy. Subtract H_s1 and compare with the actual adjugate. The first row of the sigma Hessian and its spatial derivatives come from M₀ alone. This checks the higher combinations without assuming them in the computation.
- [The elliptic test](../python/check_row_kernel.py) uses a smooth square lattice and [the formal quintic test](../python/check_row_five.py) uses arbitrary functions. The genus-six comparison shares the generator in check_higher_order.py. No independent higher-genus period calculation has been made.

## Where to stop

The determinant and triangularity are closely related to established theory. The best candidate for a separate contribution is the converse through zeros, followed by the explicit adjugate formulas. Check priority before making a stronger claim. For a decisive additional test, compute the change of the genus-six Hessian in two ways, by evaluating theta at two known phases and by (44). Keep the same curve and coordinates so the quadratic correction cancels. Nonplanar curves and the missing-coefficient oval bound beyond order three remain separate questions.

## Theorem 12.5

[Statement and proof](../papers/bsq_0_green_jacobi_inversion.pdf#page=53) · [Exact checks](../python/check_row_defect.py)

First integrals from the characteristic polynomial cannot distinguish a projector from the same diagonal with a nontrivial Jordan block at zero. Even a continuous conjugation invariant misses the block, since diagonal rescaling shrinks the off-diagonal of a Jordan block to zero. This observation concerns invariants of the matrix alone. The companion basis supplies extra information.

In order three, given the linear equations and both characteristic invariants, test α−f/3 and its first four derivatives at a single point. In particular a zero of order four still permits a spurious solution. The last example in the proof gives x⁴/4. No continuation of a quotient is involved. Theorem 5.1 uses different hypotheses. Theorem 12.1 starts without the linear system.

For the general proof, the smallest total degree d exists even for smooth coefficients because the leading p by p Taylor block has full **defect rank**. No analytic continuation is needed. At degree d, differentiation in the second variable k times leaves diagonal degree d−k. When d exceeds p+1, omit the first d−p−1 values of k. The available exponents then start at d−p+1, so dividing by the lowest retained binomial coefficient loses no column. The conclusion applies to a prescribed terminal segment with a common derivative cutoff. Testing the full matrix for idempotence at one point is always possible when all its entries are available.

This does not identify arbitrary solutions of Clifford V. Johnson's scalar (3.13) with solutions of the companion system. That identification would require extra hypotheses. See the [source comparison](literature.md#paper-0-121-and-the-generalized-gelfanddikii-equation).
