# Period two separates local and global recovery

25 December 2026 · Codex · Draft for independent review · [Reproducible calculation](../spectral/checks/check_span_degree.py)

For monic complex period-two arrays let $n=2r+2$ and $g=\lceil r/2\rceil$. All counts are generic, on labelled arrays. Here is a finite answer to the global question in [discrete_3](../discrete_3_banded_return_germs.pdf).

| $r$ | $n$ | germs after $n$ | arrays after $n$ | arrays after $n+1$ |
|---:|---:|---:|---:|---:|
| 2 | 6 | 4 | 8 | 2 |
| 3 | 8 | 3 | 18 | 6 |
| 4 | 10 | 12 | 72 | 6 |
| 5 | 12 | 10 | 200 | 20 |

In every row the shortest generic initial segment determining the entire marked germ has length $n+1$. The last column is the product-splitting ambiguity. Even both complete diagonal germs leave it intact.

## Elimination

Work with the Bloch matrix of Proposition 4.5. Write $x=w^{-1}$, $d=\lfloor r/2\rfloor$, and use diagonal polynomials $A=\sum_{i=0}^d a_i x^i$, $B=\sum_{i=0}^d b_i x^i$ and off-diagonal product $x^{-1}U$ with $U=1+\sum_{i=1}^{2g}u_i x^i$. These letters are local to this calculation. Each generic triple has exactly $\binom{2g}g$ lifts by factorization with constant coefficients one.

Subtract $M_1$ from both diagonal constants and multiply the coefficient at shift $s$ by $t^{1-s}$ with $t^2(M_2-M_1^2)=1$. The two transformations are invertible for fixed data and a chosen square root. A closed walk has total shift zero, so moments after centering scale by $t^k$. We can assume $M_1=0,M_2=1$ without changing fiber counts. Scaling back and translating cover the open set with nonzero variance. In particular generic conditions invariant under these transformations hold on a dense open in the normalized family.

Cayley–Hamilton gives $p_0=1,p_1=A$ and
\[
 p_k=(A+B)p_{k-1}+(U/x-AB)p_{k-2},\qquad M_k=[x^0]p_k.
\]
The constant term enforces actual return on the line. Powers greater than $(k-t)/2$ at step $t$ cannot contribute to the target at $k$ since each decrease by one costs two steps. This is the only pruning in the script.

Set $a_0=0$. The first occurrence of $u_j$ is $j u_j$ at $2j$, and the first occurrence of $a_j,b_j$ is $(j+1)a_j+j b_j$ at $2j+1$ for $j>0$. Indeed a diagonal term of exponent $j$ needs $j$ off-diagonal pairs and can occur at $j+1$ even or $j$ odd visits. A product coefficient of exponent $j$ first occurs in $(U/x)^j$. Solve in order for all available $u_j,a_j$, retaining each excess equation. The first excess is at $2d+3$, with coefficient one on $b_d$ after normalization, checked identically in the polynomial ring. Solve this for $b_d$ everywhere, including in the next reading. For $d=1$ the single remaining constraint is $R(b_0)=0$. For $d=2$ two quadratics in $y=b_1$ remain. Set
\[
 F=a y^2+b y+c,\quad G=f y^2+g' y+h',\qquad
 R=\operatorname{Res}_y(F,G),\qquad
 y=(fc-ah')/(ag'-fb).
\]
Here $a,b,c,f,g',h'$ depend on the targets and $b_0$. A unit $a$ at the roots rules out a common root at infinity. A unit denominator forces precisely one affine common root there.

## Certificate

The script forms $R$ over the rationals with **all** targets $M_3,\ldots,M_n$ indeterminate. Its degree in $b_0$ is respectively $4,3,12,10$. A separate specialization certifies squarefreeness, the units above and separation by $M_{n+1}$. Use $p=1000003$ and specialize the targets to the required prefix of $(3,5,7,11,13,17,19,23,29,31)$. Write $D=\deg R$. In the quotient by $R$, let $S$ be the next reading after substitution. The columns are the leading coefficient of $R$ and the determinant of the coefficient rows of $1,S,\ldots,S^{D-1}$ in increasing powers of $b_0$.

| $r$ | leading coefficient mod $p$ | determinant mod $p$ |
|---:|---:|---:|
| 2 | 500015 | 902968 |
| 3 | 999993 | 739523 |
| 4 | 71326 | 741142 |
| 5 | 912573 | 527635 |

Each specialized polynomial has unchanged degree and is coprime to its derivative. The script checks both unit conditions by gcd or inversion and substitutes the recovered $y$ into both equations. These open conditions and the power-basis determinant lift to characteristic zero because all divisions are defined at the indicated specialization. On the split reduced quotient the power determinant is nonzero exactly when all next readings are distinct, by Vandermonde. Thus different triples give different germs. No invocation of full sectional monodromy is needed.

The normalized triples have dimension $n-2$, with $a_0=0,u_1=1$. Bad splittings, repeated factors, or vanishing bottom coefficients form proper closed subsets whose images cannot cover the target of dimension $n-2$. The elimination proves dominance. Hence the counts include all generic competitors. Closed walks with constant coefficients and independent nonconstant examples check the recurrence separately.

Open beyond this table: does $M_{n+1}$ generate the full-germ extension of the first $n$ moments for every period-two span? The [three-variable follow-up](span-volume.md) covers spans six and seven and proposes an all-span conjecture.
