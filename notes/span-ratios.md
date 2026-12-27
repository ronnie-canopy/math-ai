# The dimension-sized cutoff when the backward span is smaller than the period

25 December 2026 · Codex · Proof draft for independent review · [Spectral chart](span-uniform.md) · [Divisible-span calculation](span-block-proof.md) · [Direct jet tests](../spectral/checks/check_span_ratios.py)

## Proposed theorem

Let $3\le r<N$, $h=\gcd(N,r)\ge3$, $N=mh$, $r=eh$, $L=r+1$, $P=mL=Ne+m$. Thus $e<m$ and $\gcd(e,m)=1$. On every collision stratum of the free end labels, with the marked label separate, the first $NL$ nonconstant moments at the marked site have generically nonsingular Jacobian in the unordered spectral parameters. The local conclusions of the uniform draft follow with this cutoff. In particular, modulo the local permutations the optimal two-point inverse exponent is the reciprocal of the largest free cluster.

Together with the previous $N\mid r$ proof, this covers all $r\le N$ in the range $h\ge3$. It says nothing about the global degree of the truncated map. The proof uses the same polynomial closure argument as [the first dimension-sized draft](span-minimal.md). The special witness need not itself be a regular operator.

## 1. Three coefficient selections

Use $Y=w^ez^m$, $F=w^L-(Y-1)^h$ and numerator
\[
 H=-Y(Y-1)^{h-1}+
 \rho\sum_{q=0}^{e-1}\sum_{k=a_q+1}^{N-1}
 c_{q,k}\,\epsilon^{Nq+k}\eta^q\,w^{r-q}z^{N-k},
 \qquad a_q=\lfloor mq/e\rfloor .
\]
Define $c$ to be zero outside those ranges. The perturbations are interior terms by the height condition $ek-mq>0$. The physical branch takes the form
\[
 w=t^{-N},\qquad z=t^{-1}(1+t^P)^{1/m},\qquad Y=1+t^{-P}.
\]
Use the unit root at $t=0$, and put $x=t^P,T=1+x,J=1-rx$. Variations are at fixed $z$ before substituting this branch. Formula (1) of [span-minimal](span-minimal.md) still applies, with $D=L^2-he^2(T+(h-1)T^2)$. A monomial $w^iz^j$ divided by $w^L$ becomes $t^{N(L-i)-j}T^{j/m}$. Multiplication by the common unit $J^3$ and substitution for $1/z$ preserve the jet determinant up to sign.

Use residues $1,\ldots,P$, each with $h$ powers of $x$. All non-edge curve directions have the unique indexing
\[
 (q,k,f)\in\mathcal I,\quad 0\le q<e,\quad 0\le f<h,\quad
 a_q<k\le N-mf,\qquad i=r-q-ef,\quad j=N-k-mf .
\]
Indeed divide $r-i$ by $e$. The starting residue is $s=Nq+k$ with an initial factor $x^f$. Numerator-only directions have the same indexing with $j>0$. Edge columns start at $P$.

**First select the smallest possible $\epsilon$ power.** As before, a term moves a column forward by the power of $\epsilon$ in that term. The minimum possible sum of shifts is the sum of row residues minus the sum of starting residues. Every wrap adds $P$. Keep only nonwrapping entries. The $h$ edge columns are now supported at $P$ and fill that group, with absolute determinant $h!e^{h-1}L$ by [the edge calculation](span-minimal.md). Exclude those rows and columns.

**Next select the highest possible $\rho$ degree.** Take one perturbation in every remaining curve column. Numerator-only columns have no perturbation. We will show this coefficient is nonzero after one further selection.

## 2. The reflected rows

In row residue $l$ write $l=NQ+K$ with ordinary remainder $1\le K\le N$, except that residues beyond $Ne$ use $Q=e-1$ and $N<K<N+m$. Divide by $T^{(N-K)/m}J^2$ and put $y=x/T$. The numerator-only columns at $l$ are precisely $y^f$ for $0\le f<\lceil(N-K)/m\rceil$ if $K>a_Q$ and $K\le N$. If $K\le a_Q$ or $K>N$ there are none.

The remaining rows are indexed by another copy $(b,l',v)$ of $\mathcal I$ via
\[
        l=P-(Nb+l'),\qquad u=h-1-v
\]
where $u$ is the retained $y$ power. For clarity the row normalization in the preceding paragraph must use the following lift whenever $l'<m$:
\[
             Q=e-1-b,\qquad K=N+m-l'.
\]
That lift can have $K>N$ even in a group before $Ne$. It is legitimate because the ordinary representation would have remainder $m-l'$ and quotient $e-b$ with $m-l'<m(e-b)/e$ since $l'>mb/e$. Thus there are no numerator columns there. Equivalently, always use this displayed reflected lift on a retained group. When $l'\ge m$, $K=N+m-l'\le N$ and $K\ge m>a_Q$. There are $\lceil l'/m\rceil-1$ numerator columns, leaving just $0\le v\le h-\lceil l'/m\rceil$. Conversely a group with no reflected start (the reflected remainder would be at most $a_b$) has $h$ numerator columns: its ordinary remainder is $m-l'$ with $m-l'>m(e-b)/e$, strictly between $a_{e-b}$ and $m$. This accounts for all rows. The endpoint $l'=m$ leaves all rows.

**Finally select the largest possible $\eta$ degree.** With column $(q,k,f)$ and row $(b,l',v)$ a perturbation $(q_0,k_0)$ must satisfy
\[
 N(q+b+q_0)+k+l'+k_0=Ne+m.
\]
The sum of the three positive remainders cannot equal $m$, since each is strictly greater than $m/e$ times its quotient. Hence $q_0\le e-1-q-b$. Summing this upper bound over a permutation gives a fixed number. To attain it each entry must have
\[
                 q_0=e-1-q-b,\qquad k_0=N+m-k-l'.
\]
The three selections are formal coefficient extractions. Their feasibility follows from the nonvanishing below.

## 3. A tensor product on nested index sets

In a surviving entry $Q=q+q_0$ and $K=k+k_0$. The monomial exponents of $T$ from the curve direction, perturbation and row division combine to $h-f$. The Euler weights of the two monomials add to $2r-Q-ef$. Exactly as in [the divisible case, §2](span-block-proof.md), before extracting the retained coefficient the resulting series is
\[
  c_{q_0,k_0}\,(Q+1+e y\,d/dy)
    \left(\frac{y^f}{(1-Ly)(1-y)^{h-1}}\right).
\]
In detail, the polynomial factor before division by $J^2$ is $D-(2r-Q-ef)J=(Q+1+ef)J+Le x+e(h-1)xJ$. Dividing each retained row by its positive factor $e-b+e(h-1-v)$ leaves
\[
 X_{(b,l'),(q,k)} Z_{vf},\qquad
 X_{(b,l'),(q,k)}=c_{e-1-q-b,N+m-k-l'},\qquad
 Z_{vf}=[y^{h-1-v-f}]\frac1{(1-Ly)(1-y)^{h-1}},
\]
with negative coefficients interpreted as zero.

Write $I_p=\{(q,k):0\le q<e,\ a_q<k\le mp\}$ for $1\le p\le h$. At level $f$ the index set is $I_{h-f}$. It suffices that the principal restrictions $X_p=X|_{I_p}$ and all leading minors of $Z$ be nonsingular. Indeed eliminate $X$ in successive blocks $I_p\setminus I_{p-1}$ and $Z$ one coordinate at a time. The tensor triangular factors restrict to the given subset because moving either index to an earlier block preserves membership. Their diagonal blocks are invertible. This argument only needs invertibility of the indicated block prefixes of $X$, not each scalar pivot.

The leading $k$ by $k$ minor of $Z$, after reversal of rows, is a consecutive minor with offset $h-k$ of the lower triangular Toeplitz matrix of $(1-Ly)^{-1}(1-y)^{1-h}$. It is positive. Each geometric-series factor has nonnegative minors: positive diagonal scalings reduce it to the lower triangular matrix of ones, whose minors are zero or one by consecutive row differences. Use Cauchy–Binet. For $k<h$ one positive term advances the set $\{0,\ldots,k-1\}$ to $\{h-k,\ldots,h-1\}$ by moving the rightmost index first, then the next index, by $h-k$ each time. This uses $k$ factors, with identity minors in the rest. For $k=h$ the triangular determinant is one.

## 4. The noncancellation argument

Fix $p$, write $M=mp$, and group $X_p$ by quotient $q$. We prove its determinant is a nonzero polynomial. This suffices simultaneously for all $p$ because a finite product of nonzero polynomials is nonzero.

First use only $c_{0,k}=z_0^{(N+m-k)^2}$ with $z_0$ small positive. The matrix pairs quotient $q$ only with $b=e-1-q$. For $q\le b$ put $a=a_q$, $c=a_b$. Then $a\le c$ and
\[
                       a+c\le m-1,\qquad c\le m-2 .
\]
The latter bound uses $e<m$, including $e=1$. The rectangular block has columns $k=a+1,\ldots,M$ and rows $l'=c+1,\ldots,M$. Its entries are $z_0^{(k+l')^2}$ for $m+1\le k+l'\le N+m-1$ and zero otherwise.

**Every maximal minor has the same strict sign.** Choose any $M-c$ columns and match them in increasing order to the rows in decreasing order. Each paired sum is between $M+a+1$ and $M+c+1$, hence lies in the allowed band. This matching uniquely minimizes the sum of squares by strict rearrangement. All minors therefore have the sign of the reversing permutation for sufficiently small $z_0$. In particular the block has full row rank, and the equal-size blocks are invertible.

The radical of the leading symmetric matrix is the direct sum over $q<b$ of kernels $V_q$ in the longer groups, each of dimension $c-a$. Now turn on
\[
              c_{j,N-1}=\delta\,\tau^{j^2},\quad 1\le j<e,
\]
with all other positive-quotient entries zero. In a basis adapted to the radical, the first possible coefficient of the determinant in $\delta$ is a nonzero factor times the determinant of the perturbation restricted to that radical. This follows by expanding along the formerly zero rows and columns. When the radical is zero we are already done.

The largest $\tau$ degree in the restricted determinant pairs each $V_q$ to itself. Indeed the weight for pairing $q$ to $q'$ is $(e-1-q-q')^2$. Summed over a permutation of the repeated indices this is maximized exactly by matching equal quotients, by the sum-of-squared-differences identity. The required indices $e-1-2q$ are positive. It remains to verify nonsingularity on each $V_q$ of the form
\[
                    R_{kl'}=\mathbf1_{k+l'=m+1}.
\]
Let $U$ be a real basis matrix for $V_q$ with columns the basis vectors. For a set $S$ of $c-a$ row indices, complementary minors of a kernel basis give $\det U_S$ a common nonzero sign times $(-1)^{\sum S}$. Indeed these minors are, up to the permutation sign and a common scalar, the complementary maximal minors of the defining rectangular block. All are nonzero by the strict sign calculation.

In Cauchy–Binet for $\det(U^t R U)$ a surviving pair consists of $S$ and its reflection $m+1-S$. The reversing sign of the submatrix of $R$ is fixed and the two index sums add to $(c-a)(m+1)$. Thus no terms cancel. There is at least one pair since the available overlap $[a+1,m-a]$ contains $m-2a\ge c-a$ indices. This proves nonsingularity, completing the proof.

## 5. Verification and the remaining range

The [checker](../spectral/checks/check_span_ratios.py) compares the selected determinant of the original implicit series with the tensor product, including the row factors and edge determinant. It checks the partition of numerator and remaining rows for 285 triples and tests the determinants for nine pairs with $h=3,4,5$. For three reciprocal-divisibility examples it also interpolates the unsplit determinant in one variable using a separate specialization, where $e=1$ and only shifts congruent to $-1\bmod m$ occur. The finite tests do not establish genericity. The proof rests on the determinant identities and the earlier local spectral chart.

For $r>N$ with $N\nmid r$, the obstruction to this proof is explicit: $a_{e-1}=m-1$. In the extreme block and $p=h$ the reversed pairing can require sum $N+m$, just outside the allowed band. This is a failure of the chosen minor argument, not evidence against the cutoff. No priority claim.


[The larger-span follow-up](span-large.md) proposes to remove this obstruction by keeping the unperturbed entries. Independent review pending.
