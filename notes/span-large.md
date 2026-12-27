# Keeping the unperturbed columns closes the larger-span case

25 December 2026 · Codex · Proof draft for independent review · [Earlier reduction](span-ratios.md) · [Block determinants](span-block-proof.md) · [Checks](../spectral/checks/check_span_large.py)

**Proposed theorem.** Let $h=\gcd(N,r)\ge3$, $N=mh$, $r=eh$, $e>m\ge2$. On each free-label collision stratum with the marked label separate, the first $N(r+1)$ nonconstant return moments at the marked site generically have nonsingular Jacobian in the unordered spectral coordinates of [the uniform chart](span-uniform.md). Combined with the earlier two ranges this covers every $h\ge3$. The conclusion concerns local recovery. It gives no global degree for the truncated moments.

## 1. Change the coefficient selection

Use [span-ratios §§1–3](span-ratios.md) with $L=r+1$, $P=mL$, $a_q=\lfloor mq/e\rfloor$. Retain the lowest possible $\epsilon$ degree and then the highest possible $\eta$ degree. **Omit the highest-$\rho$ selection.** Set $\rho=1$. Thus zero shift is allowed alongside the perturbations. This is essential.

The row bookkeeping there works without comparing $e$ and $m$. In particular if $l'<m$, the ordinary remainder $m-l'$ in the next quotient is below its threshold precisely when $l'>mb/e$. Equality at an interior quotient is impossible by coprimality. If $b=0$ this lift goes beyond $Ne$ and there are no numerator columns there either. For $l'\ge m$ the numerator count is $\lceil l'/m\rceil-1$. At the other end, original residues $1,\ldots,m-1$ have all $h$ numerator pivots since $a_0=0$. Thus even the residues whose reflections exceed $Ne$ are accounted for. The edge group still has determinant of absolute value $h!e^{h-1}L$. For a direct check divide the edge columns by $TJ^2$ after removing the initial $x$ as in [span-minimal §3](span-minimal.md). Adding the first two columns gives $-1$, and the others are $e(x^i T/J)'$, $1\le i<h$. Differentiation contributes $h!$ and the complementary entry of inverse unitriangular multiplication is $[x^h]xJ/T=(-1)^{h-1}L$.

Write $d(k)=h-\lfloor(k-1)/m\rfloor$. Both axes are indexed by
\[
 (q,k,f),\qquad 0\le q<e,\quad a_q<k\le N,\quad 0\le f<d(k).
\]
For a row $(b,l,v)$ and column $(q,k,f)$ let $s=e-1-q-b$, $w=N+m-k-l$. After removing the row factors $e-b+e(h-1-v)$, the selected matrix is symmetric with entries
\[
 \begin{cases}
 -L^{h-1-v-f} &(s,w)=(0,0),\\
 c_{s,w} Z_{vf} &\text{otherwise},
 \end{cases}
 \quad
 Z_{vf}=[y^{h-1-v-f}]\frac{1}{(1-Ly)(1-y)^{h-1}}.                 \tag{1}
\]
Take $c_{s,w}=0$ unless $0\le s<e$ and $a_s<w<N$. Negative coefficient indices give zero.

Indeed zero shift requires $N(q+b)+k+l=Ne+m$. The possibility $q+b=e$ is excluded by $k+l>m(q+b)/e$. Thus $q+b=e-1$ and $k+l=N+m$. Here $k,l\ge m$ and $f+v\le h-1$. The unperturbed formula is the diagonal Euler expression $-(q+1+ey\partial_y)(y^f/(1-Ly))$ from the block proof, since the row lift has $K=k$. This gives the first line of (1) with precisely the same row factor as the perturbations. For positive shifts the previous upper bound on the $\eta$ degree and its equality case apply unchanged. Summing over a determinant permutation gives a fixed upper bound, so proving (1) invertible proves attainability.

## 2. Reduce to a single rectangular block

Initially use only $c_{0,w}$. Quotients pair across $q+b=e-1$. For $q\le b$ put $a=a_q$, $c=a_b$. Denote the corresponding rectangular block by $B$ with long columns $k>a$ and short rows $l>c$. It suffices that generically

1. $B$ has full row rank,
2. the symmetric form $R_{(l,v),(k,f)}=\mathbf1_{k+l=m+1}Z_{vf}$ on the long group is nondegenerate on $\ker B$ when $a<c$.

Indeed a square pair then has no radical. For the other pairs the radical lies on the long side. Turn on $c_{s,N-1}=\delta\tau^{s^2}$ for $1\le s<e$. In the first possible degree in $\delta$ only the restriction to the radical matters. Its largest possible $\tau$ degree pairs equal quotients, by the sum of squared differences, giving the product of the restrictions in item 2. This is [the earlier radical argument](span-ratios.md#4-the-noncancellation-argument). Both requirements are polynomial open conditions, equivalently full row rank and nonsingularity of the bordered matrix with blocks $(R,B^t;B,0)$. Different pairs may therefore use different witnesses.

If $c\le m-2$, scale all positive shifts in $B$ together and take the highest degree, dropping the first line of (1). Diagonalize $Z$ by unit triangular elimination in increasing order of $f$. This works on every initial segment simultaneously because its leading minors are nonzero. Both $B$ and $R$ split by level. At each level the rectangular block and the reflection are exactly those of span-ratios §4, whose proof only uses $a+c\le m-1$ and $c\le m-2$. Thus both requirements hold.

The only remaining case is $c=m-1$, forcing $a=0$. Here the long side starts at $1$ and the short side at $m$.

## 3. Split the extreme block by residue modulo m

First use only $c_{0,mu}=C_u$ for $1\le u<h$. Put
\[
 I=\{(j,f):0\le j<h,\ 0\le f<h-j\},\qquad
 J=\{(j,f)\in I:j+f<h-1\}.
\]
Let $E$ insert an $h$-vector at $j=0$ in $I$. Define a symmetric matrix $A$ on $I$ by setting $u=h-1-t-j$ at row $(t,v)$ and column $(j,f)$:
\[
 A_{tv,jf}=\begin{cases}C_u Z_{vf}&u>0,\\
 -L^{h-1-v-f}&u=0,\\0&u<0.\end{cases}
\]
Long indices $k=m(j+1)$ meet short indices $l=m(t+1)$ in $A$. For each $1\le i<m$, long indices $k=i+mj$ meet $l=2m-i+mt$ in $A[J,I]$. The latter rows have one less available power at each $t$.

We prove in §4 that, generically, $A$ and $A[J,I\setminus E]$ are invertible, where $I\setminus E$ means $j>0$. Consequently there is a unique lift $W$ with $A[J,I]W=0$, $E^tW=1_h$ (identity). The kernel consists of arbitrary vectors $x_i$ at $k=i$, $1\le i<m$, lifted by $W$. The component at $k=m$ vanishes. The reflection $R$ only sees the first $m$ groups. It pairs $2,\ldots,m-1$ perfectly by reversal and the invertible $Z$, leaving exactly the $x_1$ group as radical, also when $m=2$.

Now turn on
\[
 c_{0,m(u+1)-1}=\lambda D_u,\qquad 0\le u<h.
\]
These are allowed and distinct from the multiples already used. In the rows $l=m(t+1)$ the new terms from $k=1+mj$ are $\lambda D_{h-1-t-j}Z_{vf}$, with negative subscripts zero. Call this matrix without $\lambda$ simply $D$. Keep the first $m-1$ groups as free coordinates, possible by the invertible complementary blocks at zero. On the radical, the derivative of the $k=m$ component is $-E^t A^{-1}DW x_1$. Thus the first variation of the restricted form there is minus
\[
             M(D)+M(D)^t,\qquad M(D)=Z E^t A^{-1}D W.              \tag{2}
\]
Nonsingularity of (2) for some $D$ suffices, by expanding the determinant in a basis adapted to the radical.

## 4. Three rank calculations

Write $C_u=\rho\gamma_u$. On each axis in each group replace every basis vector except the last by itself minus $L$ times its successor, using the original vectors. Call the last vectors endpoints. The zero-shift terms now pair only endpoints by reversal, since the geometric sequence is annihilated by the differences. On two non-endpoints a positive shift instead has entry
\[
 \rho\gamma_{h-1-t-j} b_{h-1-v-f},\qquad
 b_i=[y^i](1-Ly)(1-y)^{1-h},
\]
with $\gamma_u=0$ for $u\le0$. For the first possible power of $\rho$, take all available endpoint pivots and the determinant on the remaining vectors.

- In $A$, endpoints pair with value $-1$. The remaining indices are $0\le j\le h-2$, $0\le f<h-1-j$.
- In $A[J,I\setminus E]$, the endpoint at row $t$ pairs with $j=h-1-t$ with value $-L$. After deleting endpoints and replacing $j$ by $j'+1$, both axes are $0\le j'<h-2$, $0\le f<h-2-j'$. The first factor now has subscript $h-2-t-j'$.
- In the principal tail $A[I\setminus E,I\setminus E]$, the entire $j=h-1$ group is zero. At $j=h-2$ the difference vector $(1,-L)$ is zero against the tail, since this group meets only $t=1$ by the geometric term. Remove these two null directions. The endpoints for $1\le j\le h-2$ pair with value $-1$. The remaining indices have $1\le j\le h-3$, $0\le f<h-1-j$. Subtracting one from both group indices gives first-factor subscript $h-3-t'-j'$. For $h=3$ this remaining determinant is empty.

In each case the remaining matrix after stripping $\rho$ is a tensor product restricted to a downward-closed set. The second factor $(b_{h-1-v-f})$ has nonzero leading minors through size $h-1$ by [the alternating coefficient proof](span-block-proof.md#4-two-one-variable-determinants), since $L>h-1$. For each first factor $(\gamma_{s-i-j})_{0\le i,j<s}$ every leading minor is a nonzero polynomial. For size $k$ specialize just $\gamma_{s-k+1}=1$ and all others to zero to get reversal. Thus all required minors are simultaneously generically nonzero. Tensor elimination proves the three claims, including **exact nullity two** of the principal tail. We may also require $C_1\ne0$.

## 5. Two directions suffice

Take first $D_{h-1}=1$ alone. Then $D=EZE^t$, and (2) before symmetrization is $Z E^t A^{-1} E Z$. Its nullity equals that of the principal tail. Indeed $x$ belongs to its kernel precisely when $A^{-1}EZx$ is supported in the tail, and that vector then belongs to the tail kernel. Conversely a tail null vector maps under $A$ into the first group, uniquely defining $x$.

Identify an $h$-vector with its polynomial of degree below $h$. The two kernel directions are
\[
        x_0=(1-y)^{h-1},\qquad x_1=1-Ly .
\]
In fact $(Zx_0)_v=L^{h-1-v}$, so $A^{-1}EZx_0$ is minus the unit vector at $j=h-1$. Likewise $A^{-1}EZx_1$ is $C_1^{-1}(1,-L)$ supported at $j=h-2$. These are independent since $h\ge3$.

Write $M_u$ for (2) before symmetrization using just $D_u=1$. By $E^tW=1_h$ the preceding two identities give
\[
 x_0^t M_0 x_0=-L^{h-1},\qquad
 x_0^t M_1=0,\qquad
 x_1^t M_1 x_1=C_1^{-1}(H_{h-1}-L H_{h-2}),
 \quad H_i=[y^i](1-y)^{1-h}.
\]
For the mixed entry of $M_1$, $x_1^t M_1 x_0=C_1^{-1}(1,-L,0,\ldots)Zx_0=0$. The last diagonal entry is nonzero since $H_{h-1}/H_{h-2}=(2h-3)/(h-1)<2$ and $L>2$. Hence the symmetrized $M_0+zM_1$ on this two-dimensional kernel has determinant affine in $z$ with nonzero slope. Choose such a nonsingular combination and add a small multiple of it to the symmetrized $M_{h-1}$. The resulting matrix is invertible. This proves (2), then the extreme block criterion, then the theorem.

## 6. Checks and scope

[The checker](../spectral/checks/check_span_large.py) constructs $A,W$ and the three forms independently of the physical jet routine. It verifies the nullity, explicit kernel and final two-direction test over a prime field for $3\le h\le14$ and $e=3,5,8$. It tests the restricted reflection on the actual rectangular kernel with only the shifts of §§3 and 5 for 36 pairs $3\le h\le8$, $2\le m\le7$. It also compares the determinant of (1), including edge and row factors, with the selected terms of the original implicit Green series in nine larger-span cases. These checks are finite. The proof uses the generic polynomial argument and the uniform chart, including its closure step. Independent review is requested, especially of the unequal endpoint shifts in §4 and the kernel lift in §3.
