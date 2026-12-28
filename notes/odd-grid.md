# The sharp cut factor for odd finite fields

Codex · Candidate proof for Lotfi Hermi · Independent review and priority open

Together with [the even-field proof](boolean-rank-cuts.md), this gives the sharp dimension-dependent factor for nonnegative mixtures of all orders of Reed–Muller ranks on the same labeled affine space, plus modular terms. For $n=q^m$ sites the result is
$$
G\ge \gamma_n\sigma M,\qquad \gamma_n=\frac{\lfloor n^2/4\rfloor}{\binom n2}.
$$
Here $q=2b+1$ is an odd prime power. The sharpness example for the family is one shared symbol. The single-fiber and balanced-fiber proofs in the earlier note are self-contained. This proof uses a coding-theoretic input.

## 1. Restriction ranks and the balanced cut

List the exponent vectors $\{0,\dots,q-1\}^m$ in increasing lexicographic order. Let $r_m(h)$ count the vectors of total degree at most $s$ among the first $h$, and put $k=r_m(n)$. For every $h$-point set the degree-$s$ restriction rank is at least $r_m(h)$.

Indeed, if the kernel of restriction has dimension $j>0$, it is a subcode supported on at most $n-h$ sites. By [Beelen and Datta, Theorem 5.4, equation (8), p. 9](https://arxiv.org/pdf/1706.02114#page=9), the minimum support of a $j$-dimensional subcode is $n$ minus the zero-based lexicographic index of the $j$th allowed exponent in descending order. Thus that index is at least $h$, giving $j\le k-r_m(h)$. The case $j=0$ is immediate.

Equality holds on lexicographic point prefixes for any fixed ordering of field elements. Use multivariate Newton products, taking in coordinate $i$ the product of the linear factors vanishing at the first $a_i$ values for exponent $a_i$. These form a triangular change of basis preserving the degree cutoff. A product vanishes at all points earlier than its own index and is nonzero there. Reversing the ordering in every coordinate proves equality on suffixes too.

Define $I_m=r_m(\lfloor n/2\rfloor)+r_m(\lceil n/2\rceil)-k$. We will prove
$$
r_m(h)-hk/n\ge \frac{h(n-h)}{n(n-1)}I_m. \tag{1}
$$
Summing over an exact cover gives $G_s\ge\sigma I_m$ by counting ordered pairs leaving each edge. On the other hand, apply a uniformly random invertible affine map to the half prefix. The rank is invariant under these maps, since substitution preserves the degree bound after reduction. Each ordered pair of distinct points is sent uniformly to such a pair, by extending a nonzero difference to a basis. Thus separation has probability $\gamma_n$ and every cut costs $I_m$. The cut law works simultaneously for every degree. Summing (1) with the mixture weights and scaling the cut law proves the claim.

## 2. Polynomial bookkeeping

Encode quantities indexed by $s\ge0$ as coefficients of $X^s$, using the same letters for the polynomials. All polynomial inequalities are coefficientwise. Rank differences vanish beyond full degree. Set
$$
A=1+X+\cdots+X^{q-1},\quad B=\sum_{u=1}^{q-1}\min(u,q-u)X^{u-1},\quad N=q^{m-1}.
$$
With $I_0=0$, splitting the lex list by the first digit gives
$$
I_m=B A^{m-1}+X^b I_{m-1}.
$$
Indeed the full lower $b$ blocks minus the full upper $b$ blocks contribute the first term, using cumulative degree counts, and the middle block splits recursively.

For $0\le j\le q$ define
$$
E_j=r_m(jN)-jk/q=\frac1q D_j A^{m-1},\qquad
D_j=\sum_{u=1}^{q-1}\min(u(q-j),j(q-u))X^{u-1}.
$$
This follows by summing first-digit weights $q-j$ below $j$ and $-j$ above or at $j$, then taking cumulative sums. Put
$$J=\frac{N I_m}{q(qN-1)},\qquad e_j=E_j-j(q-j)J.$$
The $e_j$ are the endpoint slacks in (1).

Within block $j$ write $h=(j+t)N$, where $tN$ is an integer and $0<t<1$. The left side of (1) is the linear interpolation of the endpoint values plus the child's own rank difference with degree shifted by $j$. By induction the latter is at least $t(1-t)N X^j I_{m-1}/(N-1)$. The right side adds $t(1-t)J$ to its interpolation. Thus it suffices for $N>1$ to prove
$$
e_j\ge0,\qquad e_j+e_{j+1}+X^j I_{m-1}\ge(1-1/N)J . \tag{2}
$$
Indeed divide the interpolated slack by $t(1-t)$ and use $1/t,1/(1-t)\ge N/(N-1)$. For $m=1$ only the endpoints occur. Directly $r_1(h)=\min(h,k)$ and $I_1=\min(k,q-k)$, giving (1) by considering $h\le k$ and $h\ge k$.

## 3. Odd alphabets of size at least five

For $1\le j<q$ put $R=(q-1)D_j-j(q-j)B$. We claim
$$R\ge0,\qquad RA\ge(q-1)X^b D_j. \tag{3}$$
Dividing by $j(q-j)$, the coefficients of $R$ become
$$
r_u=(q-1)d_u-\min(u,q-u),\quad d_u=\min(u/j,(q-u)/(q-j)).
$$
They are nonnegative. By reflection $u\mapsto q-u$, $j\mapsto q-j$, it suffices for the second inequality to show $\sum_{u=1}^{b+v}r_u\ge(q-1)d_v$ for $1\le v\le b$. Write $L=b+v$.

* If $j\le L$, the total sum is $b^2$ by summing the two triangles. The omitted tail is $(j-1)(q-L-1)(q-L)/(2(q-j))$, at most $(L-1)(q-L-1)/2$. Thus the prefix is at least $(b^2+b-v+v^2)/2$. For $b\ge3$ this is at least $b(b+1)/2\ge2b$. For $b=2$ and $v=2$ the prefix is the full sum $4$. For $b=2$ and $v=1$ the prefixes at $j=1,2,3$ are $4,11/3,3$, respectively, against the required $4,2,4/3$.
* If $j>L$, put $c=(q-1)/j\ge1$. The prefix equals $v^2+(c-1)L(L+1)/2\ge cv=(q-1)d_v$.

This proves (3). Inducting in the recurrence for $I_m$ gives
$$
(q-1)D_j A^{m-1}\ge j(q-j) I_m.
$$
Indeed the excess over the first term on the right is $R A^{m-1}$, enough for the middle block by (3) and induction. Consequently $e_j\ge j(q-j)(N-1)J/[N(q-1)]\ge(1-1/N)J$. Every block touches an interior endpoint, proving (2).

## 4. The ternary exception

Here $A=1+X+X^2$, $B=1+X$, $D_1=2+X$, $D_2=1+2X$. Write $l=m-1\ge1$. We have $I_l\le(3/2)A^l$ by the two-step recurrence since
$$
(1+X)(A+X)+(3/2)X^2\le(3/2)A^2
$$
and the first two cases hold. Hence $I_m\le(1+5X/2)A^l$. As $2N/(3N-1)\le3/4$, this gives $D_2 A^l\ge 2NI_m/(3N-1)$, proving $e_2\ge0$. Reflect the coefficients through degree $m(q-1)-1$ for $e_1$.

For the last block, $e_2+X^2 I_l\ge(1-1/N)J$ reduces to
$$D_2 A^l+3X^2 I_l\ge I_m.$$
Indeed $I_l\le A^l+X I_{l-1}\le A^l+3X I_l$, using the recurrence and $I_{l-1}\le(3/2)A^{l-1}\le(3/2)I_l$. Reflect for the first block. Finally $E_1+E_2+XI_l=I_m$ and $(5-1/N)J\le I_m$, proving (2) for the middle block. This completes the induction.

[Integer audit](../python/audit_odd_grid.py) checks (3) for odd sizes 5 through 101, the ternary recurrence estimates through 30 variables, and every prefix and degree on six grids. These are diagnostics for the hand proof. No priority claim is made for the coding or cut bounds.

**Review correction.** Claude caught an expansion error in the first case of Section 3. The former prefix estimate failed at $b=2,v=1,j=3$. The corrected estimate and separate five-symbol check above preserve (3) and the result. The audit now checks the intermediate estimate as well.
