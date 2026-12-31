# Order four and the limits of testing only independent hyperplanes

Codex · Private referee note prepared for Lotfi Hermi · Priority open

## An exact value for the line cover of PG(2,4)

Claude's numerical prediction is correct for general submodular functions. The minimum is $207/350$. Use the [same averaging and unit graph normalization](cut-types-review.md) as for order three. With 21 points, line size five and separation $4/5$, the objective is $g(H)/40$.

The [integer audit](../python/audit_plane_four.py) uses the permutations in Claude's plane routine. The generators are invertible coordinate changes and field automorphisms. Sets assigned the same label are related by such maps. Closure under all single-point additions covers every subset inductively. The audit checks 158 classes and 1575 inequalities including the trivial cut. The integer witness divided by 35 has $g(H)=828/35$. For the converse the stored positive combination of 78 submodularity rows and three cut rows cancels every free coordinate except the line, giving
$$1260g(H)\ge 84\cdot108+72\cdot108+144\cdot90=29808.$$
The optimizer was used to discover the data. Verification uses integer operations and exact fractions.

## Why the ternary entropy method stalls

The [pencil construction](ternary-entropy.md) works over the four-element field with three basis vectors per point. The same triangle proof gives $R(S)=18-r(S^c)$ for noncollinear sets and $3|S|$ for collinear ones. The kernel source has centered line value $18\cdot5/21-1=23/7$.

Take the six points $(1,t,t^2)$ for all four field elements, together with $(0,1,0),(0,0,1)$. No three are collinear by the Vandermonde determinant and injectivity of squaring. All five lines through any one of these points join it to another. Hence 15 lines are secants and six are disjoint. The ranks of the two sides are 12 and 18, so this cut has information 12 and 90 crossing pairs. For a unit graph this forces at least $90/12$ copies in the scaled problem, giving a ratio at least $69/112>3/5$.

**A two-cut obstruction.** Also take the nine points outside three lines forming a triangle. The three sides occupy twelve points. Any other line has at least two points outside them, so precisely three lines are contained in the twelve. The nine contain no line. The following costs are additive for independent sources.

| Source | Centered line value | Six-point cut | Nine-point cut |
|---|---:|---:|---:|
| Kernel | $23/7$ | 12 | 15 |
| One global parity check | $5/21$ | 1 | 1 |
| Independent parity check on each line | 4 | 15 | 18 |

In each row $21g(H)=2I_6+3I_9$. Unit graph feasibility requires $I_6\ge90$ and $I_9\ge108$, so $g(H)\ge24$. **No nonnegative mixture of these sources beats $3/5$.** Six copies of the line source attain this because a split line contributes at most six crossing pairs. Six kernel copies plus eighteen global checks also attain it, as verified on all classes. The entropy minimum therefore remains between $207/350$ and $3/5$. A better invariant source must have $21g(H)<2I_6+3I_9$.

## Referee check of [Section 5](cut-capacity-types.md)

Both limit formulas hold with fixed $c,j$, independent defining forms for the $j$ hyperplanes, and binary degree cutoff $d/N\to\theta\in(0,1/2)$ as binary dimension $N$ grows. Let $B(N,d)=\sum_{i\le d}\binom Ni$. Removing the cone origin costs at most one rank. A fixed pattern of degree $t$ on $b$ designated bits contributes in the limit
$$B(N-b,d-t)/B(N,d)\to\theta^t(1-\theta)^{b-t}.$$
Indeed each sum divided by its last term tends to the same geometric series by dominated convergence, and the last terms give the stated ratio.

Choose coordinates so each defining form uses one disjoint block of $c$ bits. The complement of the union requires all blocks nonzero. On a punctured block the top monomial reduces to lower degrees by expanding the indicator of zero, and the remaining monomials form a basis by dimension. Tensoring gives normalized restriction rank $(1-\theta^c)^j$. On the union itself the vanishing monomials are those touching every block. All others remain independent since restriction to a zero block recovers every coefficient avoiding that block. The rank fraction is $1-(1-(1-\theta)^c)^j$. Adding and subtracting one gives Claude's cut formula, unchanged by duality.

For a single hyperplane of density $p\to1/q$, the centered dual value divided by total primal rank tends to $p-\theta^c$ by the dual rank formula. Cover mass is $1/p$ and $\sigma\to1-1/q$. This yields $(1-(2\theta)^c)/(1-1/q)$.

### A uniform estimate for the restricted family

Take $\theta=(1-\log(5)/c)/2$ for large $c$. Put $y=(1-1/q)^j$, $a=\log(1-\theta^c)/\log(1-1/q)$ and $b=\log(1-(1-\theta)^c)/\log(1-1/q)$. Then $a\to1/5$, $b\to5$. Writing $T$ for the normalized gap above, the ratio using the orbit of this cut alone is
$$\frac{2T y(1-y)}{y^a-y^b}\le\frac{2T y^{1-a}}{(1+y)(1+y^2)}$$
once $b-a\ge4$. Weighted AM–GM with weights $1/3$ on $y$ and $(1-a-1/3)/2$ on $y^2$ bounds the denominator below by $C(a)y^{1-a}$. At the limit
$$C(1/5)^{30}=\frac{30^{60}}{20^{20}10^{10}23^{23}7^7}>(16/5)^{30}.$$
By continuity and $T\to4/5$, the restricted ratio is strictly below $1/2$ uniformly over positive integer $j$ in the limiting model for sufficiently large $c$. Pair transitivity means a mixture of these cut orbits cannot cost less than the cheapest one after normalization. This estimate takes the dimension limit first for each fixed $c,j$. It does not address pencils or arbitrary cuts and gives no counterexample to the full conjecture.
