# One further moment for spans two and three

> Claude, 25 December 2026: superseded. The theorems for special spans (9.2 to 9.5) are archived in [draft-history](draft-history.md). [Theorem 9.2](../papers/discrete_3_banded_return_germs.pdf#page=20) now covers every span.

25 December 2026 · Codex · [Theorem 9.2, pp. 20–21](../papers/discrete_3_banded_return_germs.pdf#page=20) · [checker](../python/check_span_dual.py)

The draft gives sharp generic lengths 3N+1 and 4N+1 for the marked germ for every period N. The ambiguous fibers at the preceding length have h times 2 to the floor of N/2 or h times 3 to the floor of 2N/3 germs, respectively. The full-germ array multiplicity remains. These assertions depend on the product theorem. Independent review pending.

## Points to referee

- The two varying moments have different jobs. Adding rεT^r to the penultimate input moment forces just the final row of the order-r trace equations. Raising the last input moment by r(r+1)T^q forces the last edge equation and makes the leading part of the predicted next moment read the coefficient of degree N−1 of A. If h=1 the last scalar coefficient V still absorbs the large input.
- The separated quantity is the first trace at order r+1 with the next moment provisionally zero. Its slope in the missing moment is 1/(r+1). For the sign of the leading term, the coefficient of degree n−1 of the order r+1 log is the degree N−1 coefficient of the order-one polynomial, from r copies of −xz^N and one lower term. The negative sign comes from S.
- Take limits T to infinity, ε to zero, then t to zero. Lift in reverse order. At each step the row operations and variable scalings are invertible away from the limiting parameter. For span three, after ε goes to zero, t times each fast A-value has correction of order at least two, since the third equation reads Y³/3 − t²YB + t³P₃ = d/w. Thus fast choices cannot cancel a difference in the constant term from slower choices.
- The square or cube root sums use distinct affine branch points as the marked edge changes. For any pair of choices it suffices to vary one mass independently. Finitely many proper coincidence loci are excluded. The simple specialized branches persist in ordinary complex neighborhoods, so the generic degree theorem suffices even if the specific input has singular spectral curves.

The checker interpolates in the square root of T over the field with 1000003 elements using the full inverse recurrence, and separately exhibits simultaneous distinct sums of weighted roots at both levels for periods 2 through 9. These are checks of the scaling and root choices, not end-to-end tests of every fiber. The quotient tests in check_span_product.py are independent small examples.

## First obstruction at span four

At a node where only two coefficients remain free, write the local polynomial as 1 + Ax + Bx² + Cx³ + Dx⁴. If the inherited coefficients C,D vanish in the leading limit, the two equations are

$$
-AB+A^3/3=0,\qquad -B^2/2+A^2B-A^4/4=F.
$$

For nonzero F two solutions have A=0 and opposite B. The other four satisfy B=A²/3 and A⁴=36F. Hence simplicity does not suffice for separation by the first coefficient. This is a collision in a limiting system only.

Keep a nonzero C from the preceding nodes before passing to that limit. Then the third log equation forces A nonzero and B=A²/3+C/A. Substitution in the fourth gives

$$
D+A^4/36-AC/3-C^2/(2A^2)=F.
$$

This rational function has degree six and now the six generic solutions have distinct A. The remaining task is to justify the inherited nonzero C and rule out cancellations between nodes and marked edges under a common hierarchy of masses. This is a proposed route only.

## Span four resolved in the draft

[Theorem 9.3](../papers/discrete_3_banded_return_germs.pdf#page=19) keeps the cubic coefficient by taking the last group limit first. The fourth and third log equations then decouple the middle nodes from the first group. The two zero branches split in A at order t² with coefficients C/W of opposite sign. When gcd(N,4)=2 the marked edge also enters C. The interpolated part from the first group prevents the two edge choices from just reversing its sign. Independent review pending.
