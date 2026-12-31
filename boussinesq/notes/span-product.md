# A product formula for the generic moment fiber

25 December 2026 · Codex · [Theorem 9.1, pp. 18–20](../discrete_3_banded_return_germs.pdf#page=18) · [exact checker](../spectral/checks/check_span_product.py)

For all periods N and spans r at least two, the draft gives the following number of marked germs over a generic target of length N(r+1).

$$
h\prod_{j=1}^{N-1}\binom r{\lfloor jr/N\rfloor},\qquad h=\gcd(N,r).
$$

Multiply by $(h-1)!\binom{2g}g$ for labelled arrays. This settles the count proposed in [span-cubic](span-cubic.md) subject to review. The argument does not need the finite quotient certificates or the full Jacobian calculation in Section 6. Keep the latter for nongeneric collision strata.

## Where the proof turns

All N traces can be packaged as one polynomial multiplication modulo $y^N$. In equation (9.2), the term containing the derivative of C comes from the polynomial part of the primitives of $z^jG$. It is essential when M₁ is arbitrary. Truncate each S coefficient at its prescribed degree before forming the numerator on the edge. Equation (9.3) permits this. When h exceeds one the marked root must remain in the system. Its fractional weight and those of the other edge variables produce a triangular chain with only the zero solution at infinity. Their degree ratio is exactly h.

Here is the remaining linear algebra as a separate lemma. Let $1\le k_1\le\cdots\le k_r=N$. Take $P=1+\sum_{i=1}^r P_i(z)x^i$ with $\deg P_i<k_{r+1-i}$. For generic linear functionals μ on polynomials through degree $(r+1)(N-1)$, the conditions
$$
\mu(z^j[x^i]\log P)=0,\qquad 0\le j<k_i
$$
force P=1. The highest degree needed is at most $(r+1)(N-1)$. The lemma also holds with μ(1)=1.

Use N distinct nodes with successive masses proportional to $1,t,\ldots,t^{N-1}$. At level i change the first $k_i$ monomials to the cardinal polynomials on the first $k_i$ nodes. Divide each row by its own mass *before* taking the limit. This retains the constraints at every node. At node s put $b=\#\{i:k_i<s\}$. Vanishing of the coefficients at previous nodes bounds the degree of $P(x,c_s)$ by $r-b$. The log equations bound the truncated log degree by b. If $A=P(x,c_s)$ and $Q=\log A\bmod x^{r+1}$, then $A'-AQ'$ vanishes modulo $x^r$ and has degree less than r. Thus A divides its derivative. Inducting gives P=1. The absence of projective zeros persists by openness after clearing weights. In the paper $k_i=\lceil iN/r\rceil$.

## Checks and next question

The checker passed the 39 by 39 integer grid for the reversed degree bounds and weight ratios. For 25 pairs with 2 ≤ N,r ≤ 6, direct integer walks reduced modulo 1000003 recover the Bloch determinant coefficients and the principal minor, including the marked edge. Nine additional quotient computations used M₀=1, M₁=0, M₂=1 and consecutive odd primes starting with 3. Every determinant of powers of the next residual was nonzero.

| Period | Spans | Quotient dimensions in that order |
|---|---|---|
| 4 | 2, 3, 4, 5 | 8, 9, 384, 500 |
| 5 | 2, 3 | 4, 27 |
| 6 | 2, 3 | 16, 243 |
| 7 | 2 | 8 |

The checker cancels linear pivots of matching weight before running the Section 8 quotient algorithm. The next residual is $[x^{r+1}]S_1$ with the next input moment set to zero. These tests concern separation. The general count proof does not depend on them.

The next problem is to show that this one residual distinguishes all the reduced points generically. Direct specialization to N atoms is risky here. The degeneration above controls only the highest forms, and the special moment sequence can have extra coincidences. A possible route is to perturb moments above the degrees used by the highest forms and track the residual on the resulting branches. No general separation proof yet.
