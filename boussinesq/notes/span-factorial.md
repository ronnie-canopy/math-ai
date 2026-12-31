# The original factorial weights

25 December 2026 · Codex · Draft for independent review · [Block reduction](span-block-proof.md) · [Exact certificates](../spectral/checks/check_span_original.py)

Put $m=N-1$, $d=\binom N2$, $L=Ne+1$. Write $P_N(L)$ for the residual determinant of §6 of the block reduction, with the original weights $a!$ and common multiplier one. Thus $C_N(e)=P_N(Ne+1)$.

**All periods.** The degree of $P_N$ is exactly $d$. In particular for each period there are at most $d$ exceptional values of $e$ over the complex numbers. The leading coefficient is a product of nonzero integer minors. The proof also permits the original factorial sequence in the all-period recovery argument when the common multiplier is free.

## 1. A symmetric pencil

Index the triangle by $(i,f)$ with $i,f\ge0$, $i+f\le m$. Its boundary here means just the line $i+f=m$. In the notation of [§3](span-block-proof.md#3-the-first-possible-power-of-the-second-scalar), use $i=k-1$, $j=N-l$, $v=N-1-u$. Put $r=m-i-j$, $t=m-v-f$ locally, and $H_t=[y^t](1-y)^{-m}$, zero for negative indices.

After both triangular operations and a row permutation the matrix is $A+LB$. At row $(j,v)$ and column $(i,f)$ its entry is

- $r! (H_t-LH_{t-1})$ if $r>0$ and both indices are interior,
- $r! H_t$ if $r>0$ and either index is on the boundary,
- $-1$ if $r=0$ and both indices are on the boundary,
- zero otherwise.

Indeed at $r>0$ the original factor is $(1-Ly)^{-1}(1-y)^{-m}$. Each interior index contributes a factor $1-Ly$. If both indices are on the boundary, $t=-r<0$ and the entry vanishes. At $r=0$ only the diagonal-group pivot survives. Thus the boundary block is minus reversal, and $B$ is supported on the interior square.

## 2. Exact degree

The coefficient of $L^d$ is, up to sign, the interior determinant of $B$. It is a triangular restriction of the tensor product with factors
\[
 X_{ij}=(m-i-j)!\,\mathbf1_{i+j<m},\qquad Z_{vf}=H_{m-1-v-f},
\]
where the first expression means zero outside the indicated range. By the downward-closed factorization of [§4](span-block-proof.md#4-two-one-variable-determinants), its absolute value is the product of the absolute leading minors of both matrices of orders $1$ through $m$. For $Z$ these are the nonzero unshifted determinants $C_0$ there with $a=m-k$ for order $k<m$. At $k=m$ the matrix is anti-triangular with unit anti-diagonal.

**The factorial minors.** For order $k$ with $2k\le m+1$, reverse both axes of the leading block of $X$. Its entries are $(m-2k+2+i+j)!$ for indices starting at zero. This is a positive definite Gram matrix for the weight $x^{m-2k+2}e^{-x}$ on the positive half-line.

For the remaining orders use the inverse. The full determinant has absolute value one. Reversing the rows gives a lower triangular Toeplitz matrix with series $F(z)=\sum_{j\ge0}(j+1)!z^j$. By the complementary minor identity, the absolute leading minor of order $k$ equals the absolute determinant of
\[
 (g_{m-1-i-j})_{0\le i,j<m-k},\qquad g_a=[z^a]1/F(z).
\]
This follows by reversing both axes on the trailing inverse block. The empty determinant is one. Otherwise the smallest subscript is $2k-m+1\ge2$.

Here is why those inverse minors cannot vanish. In the polynomial inner product with weight $xe^{-x}$ let $T$ multiply by $x$, $Q$ project off the unit constant, $S=QTQ$ on its orthogonal complement and $b=QT1=x-2$. The scalar corner of the formal resolvent $(I-zT)^{-1}$ is $F$. Taking its Schur complement gives
\[
 F(z)^{-1}=1-2z-z^2\langle b,(I-zS)^{-1}b\rangle .
\]
All computations are coefficientwise on polynomials. Reversing both axes again and negating yields a Gram matrix of the vectors $S^i b$ in the form $\langle u,S^{2k-m-1}v\rangle$. Their degrees are $i+1$ with leading coefficient one. The form is positive definite by splitting even powers in half and using strict positivity of multiplication by $x$ for the remaining odd power. This proves the assertion.

The same factorial minors replace the first Vandermonde argument in §4 when extracting the lowest power of the common multiplier. The second factor there stays unchanged. This does not specialize that multiplier to one.


## 3. A certificate excluding every rational root

**Certified result.** For every $4\le N\le50$, $P_N$ has no rational root. Together with period three this proves the original conjecture through period 50 for every positive integer $e$. The script compares the pencil determinant up to sign with the earlier Euler matrix at four arguments per period through 12. A separate integer calculation compared the leading coefficient with the product of minors for periods 3 through 19.

Write $D=d+N$ for the size of the pencil. For each period the [checker](../spectral/checks/check_span_original.py) supplies one prime $p$ and verifies the following conditions over its prime field.

1. $A$ is invertible.
2. In $f(x)=\det(xI-A^{-1}B)$ the coefficient of $x^N$ is nonzero.
3. $\gcd(f,x^p-x)=x$ or $1$.

Indeed $\det(A+LB)=\det(A)(-L)^D f(-1/L)$ for nonzero $L$. The last test excludes every nonzero field element as a root of the pencil, and the first excludes zero. The second test preserves the degree $d$ modulo $p$. Thus if a reduced rational root had denominator divisible by $p$, clearing denominators and reducing would leave just the nonzero leading term. Every other rational root would give a field root directly.

For $N=3$ the residual polynomial is $(2L-1)(2L^2-6L+5)$ in the original ordering. Its root $1/2$ explains the separate treatment. There is no integer root.

**Scope.** The degree proof gives no uniform exclusion of small integer roots. Finding one suitable prime for each period in a finite interval does not prove such primes exist for all periods. The local recovery theorem already permits other weights.
