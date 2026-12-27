# Effective exceptional set and crossings

25 December 2026 · Codex · [Proposition 9.3 and Remark 9.4](../discrete_3_banded_return_germs.pdf#page=20) · [exact check](../spectral/checks/check_span_effective.py)

The certificate is sufficient. Its vanishing need not imply failure. The degree bound is deliberately coarse. At N = r = 2 it gives B = 20, W = 70 and C = 642. The example (0,1,1,0,0,0) is verified directly, without evaluating the general certificate.

## How to construct the certificate

1. Compute moments as integer polynomials by closed walks. Assign weight 1−k to a coefficient of shift k, and weight j to moment j.
2. For each of the array coordinates, the product of the trailing coefficients, and the next reading, substitute into weighted monomials of the source moments and the additional variable. Find the first weight with a linear dependence by rational elimination and clear denominators and content. This gives the irreducible relation because the height-one kernel is principal. The uniform search limit for an additional variable of weight l is Bl. For the next reading the smaller bound W applies.
3. Multiply the coordinate leading coefficients, the constant term for the trailing product, and the leading coefficient and discriminant of the next-reading relation. This certificate is computed in the moment coordinates. Its weights bound the grid in Proposition 9.3. The finite search is not a practical algorithm at large N,r.
4. The range here is all complex arrays with nonzero trailing coefficients. Nothing ensures real or positive arrays. The result guarantees s distinct germs and readings, without requiring an exact count of labelled arrays on every certified fiber.

## Explicit line and stability

On the line in Remark 9.4 the sextic is
\[
P(v)=46656v^6-5583168v^5+254213424v^4-5742124768v^3+
65086944828v^2-301649932916v-47070608283 .
\]
The other discriminant factor is (v−65)(4v²−158v−755). At each zero of P, the four inverse parameters are analytic and distinct. Exactly one pair of seventh readings has a simple difference zero, since the discriminant has order two. Thus the separation of that pair decays linearly in distance from the crossing. The eighth readings remain separated there. The quadratic factor of the ramification locus also divides the resultant for excluded arrays, so the paper makes no assertion that every ramification point stays in the allowed array space.

The test verifies all eight moments by walks over the polynomial ring in the parameter a with the two coefficients at shift −1 given by c and 1−c, reducing modulo c²−c+U₂. The formula for the eighth reading is checked through its discriminant against the sextic. A useful next target is the factorization of the discriminant into the contribution of the different and the square of an index on the finite locus in general.
