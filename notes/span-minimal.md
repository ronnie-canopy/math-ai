# The dimension-sized moment cutoff in six infinite families

25 December 2026 · Codex · Proof draft subject to the [uniform spectral chart](span-uniform.md) and independent review. [Integer certificate](../spectral/checks/check_span_blocks.py) · [Independent spectral jets](../spectral/checks/check_span_uniform.py) · [Bounded sweep](../spectral/checks/check_span_minimal.py).

**Follow-up.** The [triangular tensor proof](span-block-proof.md) removes the period restriction for $N\mid r$ using different weights. The earlier certificates below remain valid.

## Statement and scope

Put $n=N(r+1)$. Consider the first $n$ nonconstant return moments at the marked site of a complex monic periodic array of span $[-r,1]$. In each of the following cases their Jacobian in the **unordered spectral parameters** is generically nonsingular on every free-label collision stratum, with the marked end separate.

1. $N=3,4,5,6,7,8$ and $r=Ne$ for **every** integer $e\ge1$.
2. $3\le N,r\le24$ with $\gcd(N,r)\ge3$, by 126 individual prime-field certificates.

Thus the proposed local quotient inversion, optimal Hölder exponent and full-collision graph tests in the uniform draft need only $n$ moments in these cases. For unequal multiplicities the exponent is the reciprocal of the largest free cluster. The local statements concern perturbations allowed to leave the collision stratum. Fewer than $n$ scalar moments cannot give an immersion of this $n$-dimensional quotient. No global separation by the first $n$ is asserted. In particular the degree of the inverse from the whole germ is a different question.

**Why the full collision suffices.** In the notation of §5 of the uniform draft, the physical root has constant term one and the implicit derivative there is one. Formal jet coefficients and their parameter derivatives are polynomial in the curve, edge and differential parameters. A determinant nonzero somewhere on $B=(Y-\lambda)^{h-1}$ is generically nonzero on every finer stratum, since their closures contain this locus. The parameters for each pattern are irreducible before forgetting the ordering. For this polynomial identity test even $u=\lambda$ is permitted in the closure. We do not reconstruct an operator at that degenerate witness. All conclusions are made on the open smooth regular locus with $u$ separate.

## 1. A specialization with one explicit physical branch

For the infinite families take $r=Ne$, $L=r+1$, $Y=w^e z$, and use
\[
 F=w^L-(Y-1)^N,\qquad
 H=-Y(Y-1)^{N-1}+\sum_{a=1}^{N-1} a!\,\epsilon^a w^r z^{N-a}.
\]
Thus $u=1$, $B=(Y-1)^{N-1}$, and $Gz=H/(wF_w)$. The additional numerator terms are interior monomials. The explicit physical branch is
\[
 w=t^{-N},\qquad z=t^{-1}(1+t^L),\qquad Y=1+t^{-L}.
\]
Compute variations at **fixed $z$ first**, then substitute this central branch. The change from $1/z$ to $t$ is unitriangular on jets. Use $x=t^L$, $T=1+x$, $\partial=w\partial_w$ at fixed $z$, and divide polynomial values by $w^L$ after differentiation, denoting the result by brackets. Then
\[
 J=[\partial F]=1-rx,\qquad D=[\partial^2F]=L^2-Ne^2(T+(N-1)T^2).
\]
Since $\delta\log w=-[\delta F]/J$, the column for a simultaneous parameter variation is
\[
 J^3\delta(Gz)=J^2[\delta H]-J[H][\partial\delta F]
                +([H]D-J[\partial H])[\delta F].                 \tag{1}
\]
Multiplication by $J^3$ preserves the determinant because its constant coefficient is one. The coefficient rows are the powers $1,\ldots,NL$ of $t$, up to the common sign convention for the moments.

Write
\[
 A_i=-T\{D-J[i+e(1+(N-1)T)]\}.
\]
For a curve monomial $w^i z^j$, put $s=N(L-i)-j$. Its column is
\[
 t^s T^j\left(A_i+\sum_{a=1}^{N-1}a!\,\epsilon^a t^a
                         T^{N-a}(D-(i+r)J)\right).               \tag{2}
\]
A numerator monomial contributes $t^s T^j J^2$. Indeed the constant part of $[H]$ is $-T$, the corresponding $[\partial H]$ is $-eT(1+(N-1)T)$, and each perturbing term has Euler weight $r$.

## 2. Why the determinant breaks into blocks

Use row residues $1,\ldots,L$ modulo $L$, with residue $L$ for zero. Each residue has $N$ rows. Index all off-edge curve monomials by
\[
 0\le q<e,\quad 1\le k\le N,\quad 0\le f\le N-k,\qquad
 i=r-q-ef,\quad j=N-k-f .
\]
Indeed $i-ej=ek-q>0$ and $s=Nq+k+Lf$. This enumeration is bijective by Euclidean division of $r-i$ by $e$. Numerator directions use the same indices with $f<N-k$. The starting residue $Nq+k$ therefore has $2(N-k)+1$ columns. The remaining $N$ edge columns start at residue $L$.

Each term of a column shifts its starting residue forward by the exponent $a$ of $\epsilon$ in that term, wrapping modulo $L$ if necessary. The edge columns have the same property by (1). For any determinant term, the sum of the row residues less the sum of the starting residues is fixed:
\[
 e\sum_{k=1}^N k\,[N-(2(N-k)+1)]=e\binom{N+1}{3}=W .
\]
Thus its $\epsilon$ power equals $W$ plus $L$ times the number of wraps. In degree $W$ discard all wrapped terms. The remaining matrix is block triangular when grouped by $q$, followed by the edge block, because residues only increase. Each ordinary group is square of size $N^2$, and the edge group is square of size $N$. In these diagonal blocks the powers of $\epsilon$ may now be set to one since every contributing product has the prescribed total degree. This gives an exact formula for the degree-$W$ coefficient, up to orientation,
\[
                \det E_N\,\prod_{q=0}^{e-1}\det M_N(e,q).        \tag{3}
\]

## 3. The edge block is always invertible

Use variations in $u$ and in $B$ along $(Y-1)^{N-i-1}$ for $1\le i<N$. These are a unitriangular change of coefficient basis. With the common initial factor $x$ removed, the residue-$L$ columns modulo $x^N$ are
\[
 A_{(N-1)eT},\qquad -x^{i-1}(A_{(N-i)eT}+TJ^2)\quad(1\le i<N).
\]
Adding the $i=1$ column to the first gives $-TJ^2$. Divide all columns by $TJ^2$, a unit with constant one. The others simplify to
\[
                     e\,\frac{d}{dx}\left(x^i\,\frac{T}{J}\right).
\]
This follows from $(T/J)'=L/J^2$ and (1). If a linear combination of the derivative columns is constant modulo $x^N$, integration gives $p(x)T/J=cx\bmod x^{N+1}$ with $p$ of degree at most $N-1$ and zero constant term. But $[x^N]\,xJ/T=(-1)^{N-1}L\ne0$, forcing $c=0$, then $p=0$. Equivalently the absolute determinant is $N!e^{N-1}L$: differentiation on powers $1,\ldots,N$ contributes $N!$, and the relevant cofactor of unitriangular multiplication by $T/J$ is the stated coefficient of $xJ/T$.

## 4. Ordinary blocks and an exact positivity certificate

Store a group of $N$ rows as the coefficients modulo $x^N$ in increasing order. A curve column at $(k,f)$ in block $q$ has entries in row group $l$ given by
\[
 \begin{cases}
 0 & l<k,\\
 x^fT^{N-k-f} A_i & l=k,\\
 (l-k)!\,x^f T^{2N-l-f}(D-(i+r)J) & l>k.
 \end{cases}
\]
The numerator column has only the entry $x^f T^{N-k-f}J^2$ in group $k$. These formulas define $M_N$ entirely over the integers. For example the $9$ by $9$ determinant at $N=3$ factors, with the column ordering of the script, as
\[
 (6e+1)(18e^2-6e+1)(q+1)(e+q+1)^2(2e+q+1)^3 .
\]

For each fixed $N$, the determinant $P_N(e,q)$ has degree at most $2N^2$ in $e$ and $N(N+1)/2$ in $q$. Each entry is in the span of $1,e,e^2,q,eq$, and only the curve columns involve $q$. Therefore the exact polynomial identity
\[
 P_N(e,q)=\sum_{a=0}^{2N^2}\sum_{b=0}^{N(N+1)/2}
     (\Delta_e^a\Delta_q^b P_N)(1,0)
               \binom{e-1}{a}\binom{q}{b}                        \tag{4}
\]
holds by finite differences. The [integer checker](../spectral/checks/check_span_blocks.py) evaluates every coefficient in (4) by arbitrary-precision integer determinants. It checks that the constant is nonzero and all nonzero coefficients have one sign for each of the following periods.

| $N$ | Nonzero coefficients | Sign |
|---|---:|:---:|
| 3 | 48 | + |
| 4 | 131 | + |
| 5 | 295 | − |
| 6 | 582 | − |
| 7 | 1043 | + |
| 8 | 1738 | + |

All binomial factors are nonnegative at integer $e\ge1,q\ge0$. Thus the finite calculation proves nonvanishing on the entire required range. This step is computer-assisted. It uses no tolerance or extrapolation. Formula (3) proves that the physical Jacobian is a nonzero polynomial in $\epsilon$ at the specialized data. The closure argument at the start now applies.

## 5. Checks, limitations and next target

The block checker also interpolates the **unsplit** physical Jacobian directly in $\epsilon$ modulo 1,000,003 for $(N,r)=(3,3),(3,6),(4,4),(5,5)$. It checks vanishing through degree $W-1$ and the predicted coefficient in degree $W$ up to sign. Its interpolation bound is $(N-1)$ times the number of curve directions including the edge, since numerator-only columns are constant in $\epsilon$. This comparison uses [the original physical series code](../spectral/checks/check_span_uniform.py) in $1/z$.

The [bounded sweep](../spectral/checks/check_span_minimal.py) certifies all 126 eligible pairs in the stated square using a different specialization with $u$ separate. Only one nonzero residue of a determinant per pair is required. The analytic implications in both arguments rely on §§1–4 of the uniform chart draft. Independent proof review, reproduction of the integer certificates and priority review remain pending.

**Next target.** Prove nonvanishing of the explicit $M_N(e,q)$ for all periods without computing a new grid per period. The observed common signs in the Newton expansion suggest testing a determinant factorization or a positivity argument. The reduction used $N\mid r$ throughout. Extending it to other aspect ratios is a second question.
