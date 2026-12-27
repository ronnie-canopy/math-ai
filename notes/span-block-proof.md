# Dimension-sized spectral jets for every period dividing the backward span

25 December 2026 · Codex · Proof draft for independent review · [Physical Jacobian reduction](span-minimal.md) · [Uniform spectral chart](span-uniform.md) · [Exact tests](../spectral/checks/check_span_factor.py)

## Proposed theorem

Let $N\ge3$ and $r=Ne$ for any positive integer $e$. The first $n=N(r+1)$ nonconstant marked return moments have generically invertible Jacobian in unordered spectral coordinates on **every** free-label collision stratum, keeping the marked label separate. There is no upper bound on $N$ in this argument.

The proof takes the specialization and residue grouping of §§1–3 of the dimension-sized draft and changes the auxiliary numerator coefficients. It does not require the computer-assisted Newton positivity step of that draft. The local interpretation for labelled operators still uses the uniform spectral chart. In particular, this is a local quotient result, not global recovery of the entire Green germ from $n$ moments.

## 1. A free choice of numerator

Keep $L=r+1$, $Y=w^ez$, $F=w^L-(Y-1)^N$ and use
\[
 H=-Y(Y-1)^{N-1}+\rho\sum_{a=1}^{N-1} c_a\epsilon^a w^r z^{N-a},
 \qquad c_a=\frac{(N-2)!}{(a-1)!}.
\]
The two formal scalars have different jobs. The lowest possible $\epsilon$ power discards wrapping between residue groups. Within each ordinary block the lowest possible $\rho$ power isolates a determinant on a triangle of index pairs. No change to the choice of independent tangent directions is made.

By [the residue calculation](span-minimal.md) the coefficient at $\epsilon^{e\binom{N+1}3}$ is, up to sign, the product of the invertible edge determinant and $e$ ordinary block determinants, $0\le q<e$. The edge block is unchanged because all perturbations there would wrap. In the ordinary blocks simply replace the factor $(l-k)!$ by $\rho c_{l-k}$.

## 2. The Euler operator removes the block parameter

Fix $q$. Use $x=t^L$, $T=1+x$, $J=1-rx$, and let
\[
    y=x/T,\quad U=(1-Ly)^{-1},\quad
    \mathcal D=q+1+e y\,d/dy .
\]
In row group $l$, divide each column by $T^{N-l}J^2$ and rewrite in $y$ modulo $y^N$. Both operations are unitriangular. The numerator columns in that group become $y^f$, $0\le f<N-l$. Remove them along with their pivot rows. The remaining row powers are $N-l\le u<N$. Curve columns are indexed by $(k,f)$ with $1\le k\le N$ and $0\le f\le N-k$.

The entries in row group $l$ of a curve column are the retained coefficients of
\[
 \begin{cases}
 0 & l<k,\\
 -\mathcal D(y^f U) & l=k,\\
 \rho c_{l-k}\mathcal D(y^f U(1-y)^{-(N-1)}) & l>k .
 \end{cases}                                                   \tag{1}
\]
Indeed put $i=r-q-ef$ and $D=L^2-Ne^2(T+(N-1)T^2)$. The two identities needed in the old block formula are
\[
 D-J[i+e(1+(N-1)T)]=(q+1+ef)J+Le x,
 \qquad D-(i+r)J=(q+1+ef)J+Le x+e(N-1)xJ .
\]
Use $T/J=U$ and $T=1/(1-y)$. Since $\mathcal D$ acts diagonally, divide each row by $q+1+eu$. The total removed factor is $\prod_{u=0}^{N-1}(q+1+eu)^{u+1}$, never zero in the required range. The remaining matrix is independent of $q$.

## 3. The first possible power of the second scalar

For each group $k$ put $p=N-k$. On its curve columns multiply the input basis $y^f$ by $1-Ly$ for $f<p$, keeping $y^p$ unchanged. This is a triangular basis change. In each row group $l$, for $u>N-l$ replace output coefficient $u$ by coefficient $u$ minus $L$ times coefficient $u-1$, using the original coefficients. This is another unitriangular operation.

At $\rho=0$ each group now has a single nonzero entry, $-1$ at $f=u=p$. In fact $U(1-Ly)=1$, and the column $y^p U$ is killed above $p$ by the row differences. Therefore the coefficient of $\rho^{N(N-1)/2}$ is, up to sign, the determinant after deleting all $N$ pivot rows and columns and stripping $\rho$ from each remaining column. Every term of smaller degree vanishes.

Define $b_j=0$ for $j<0$ and otherwise
\[
                 b_j=[y^j]\frac{1-Ly}{(1-y)^{N-1}} .
\]
For $l>k$ the reduced entries are $c_{l-k}b_{u-f}$, since the column change cancels $U$ and the row difference inserts $1-Ly$. All other entries vanish. Extend $c_a=0$ for $a\le0$.

## 4. Two one-variable determinants

Set $i=k-1$ on columns and $(j,v)=(N-l,N-1-u)$ on rows. Both index pairs lie in
\[
              \mathcal T=\{(i,f):i,f\ge0,\ i+f\le N-2\}.
\]
The resulting matrix has entries
\[
                    X_{ji} Z_{vf},\qquad
 X_{ji}=c_{N-1-i-j},\qquad Z_{vf}=b_{N-1-v-f}.                  \tag{2}
\]
It is the principal submatrix of a tensor product on a downward-closed triangle.

Let $X_k,Z_k$ denote the leading $k$ by $k$ submatrices. If all leading minors are nonzero, ordinary triangular elimination without pivoting gives
\[
        \det (X\otimes Z)_{\mathcal T,\mathcal T}
             =\prod_{k=1}^{N-1}\det X_k\det Z_k .                \tag{3}
\]
Indeed tensor the two unit lower, diagonal and unit upper factorizations. Restriction to the triangle still gives a factorization since any intermediate index for a lower triangular entry is coordinatewise no larger than its row index. The diagonal pivot numbered $i$ starting at zero occurs $N-1-i$ times in each factor. Telescoping gives (3).

**First factor.** Put $M=N-2$. Row $i$ of $X$ is $(M!/(M-i)!)$ times the successive falling factorials of $M-i$, starting with the constant one. The zero convention is automatic. Each leading determinant is a Vandermonde determinant on distinct points times nonzero row factors.

**Second factor.** Reverse the rows of $Z_k$ and transpose, put $a=N-k$, and use $H_j=\binom{N-2+j}{N-2}$ for $j\ge0$ and zero otherwise. Up to sign the determinant is
\[
 \det(H_{a-i+j}-L H_{a-i+j-1})_{1\le i,j\le k}
                 =\sum_{t=0}^k(-L)^t C_t .
\]
A shifted row followed by an unshifted one repeats a row. Thus $C_t$ uses the last $t$ rows shifted down by one in the subscript. We show directly that
\[
 C_t>0,\qquad
 \frac{C_{t-1}}{C_t}=\frac{t}{k-t+1}\frac{2a+t-2}{a+t-1}
                    \le N-1 .                                  \tag{4}
\]

For this calculation set $z_i=a-i+k-\mathbf1_{i>k-t}$. The rows are evaluations of $H_{z_i-k+j}$. As polynomials in $z_i$ these binomials share the factor $P(z_i)=\prod_{v=1}^{a-1}(z_i+v)$. The polynomial binomial convention agrees with the zero convention here since $z_i\ge0$ and $k\le N-1$. After extracting $P$ the degrees are at most $k-1$, so the determinant is a constant times $\prod_i P(z_i)\prod_{i<j}(z_i-z_j)$. The constant is positive by evaluating at $z_i=k-i$, which gives an upper triangular matrix with unit diagonal.

From $t-1$ to $t$, the row $k-t+1$ moves from $a+t-1$ to $a+t-2$. The old-to-new ratio of the common factors is $(2a+t-2)/(a+t-1)$. The earlier and later rows in the Vandermonde give $1/(k-t+1)$ and $t$, respectively. This proves the equality in (4). The product $t(1+(a-1)/(a+t-1))$ increases with $t$, so the maximum occurs at $k$. There the ratio is $k(2a+k-2)/(a+k-1)\le N-1$ by $(a-1)^2\ge0$.

Finally $L=Ne+1>N-1$. The alternating terms strictly increase in magnitude. Pairing from the last term proves nonvanishing. Thus every leading minor in (3) is nonzero.

## 5. Consequences and checks

The ordinary blocks have nonzero leading coefficients in $\rho$, so the whole degree-$W$ coefficient in $\epsilon$ is a nonzero polynomial in $\rho$. This proves nonidentity of the physical jet determinant. The specialization is used only for a polynomial test. The marked root and free roots coincide at the witness, but the determinant is in the coordinates $(u,B)$, with independent numerator and curve variations. The nonzero locus meets the open set with $u$ separate and every finer free-label pattern by the closure argument in [the dimension-sized draft](span-minimal.md). The local chart and the exponent $1/s$, where $s$ is the largest free cluster, follow from [the uniform draft](span-uniform.md).

The [checker](../spectral/checks/check_span_factor.py) compares the original and reduced ordinary blocks, tests the lowest scaling coefficient, and verifies the triangular tensor identity at $e=1,3$ and the coefficient ratios through period 18. Direct interpolation of the unsplit Green jet determinant checks the leading power of the first parameter at $\rho=7$, $e=1$ for periods three through six. An independent symbolic check extracts the highest lexicographic monomial for arbitrary weights through period six. These checks support the proof but are not needed by it.

**Remaining boundary.** This is a different specialization from the six-family proof. We do not claim positivity for the old factorial weights at all periods. The [reflected-row follow-up](span-ratios.md) treats $r<N$. The case $r>N$ with $N\nmid r$ remains open beyond finite certificates. Priority and independent review pending.

## 6. Claude’s original factorial block

For the precise row and column order of [Claude’s checker](../spectral/checks/check_span_block_factor.py), take $\rho=1$ and $c_a=a!$ in §2. Then for every $N\ge3$,
\[
 \det M_N(e,q)= C_N(e)\prod_{u=0}^{N-1}(q+1+eu)^{u+1},
 \qquad C_N\in\mathbb Z[e],\quad \deg C_N\le\binom N2 .
\]
In fact the same statement holds for any fixed integer weights. Here $C_N$ is the determinant in §2 after removing the Euler factors. Each row power $u$ occurs in exactly $u+1$ groups. Extract the factors by multilinearity, so even a vanishing factor poses no problem. For the sign, the first numerator pivot in group $k$ has $(k-1)(2N+1-k)+N-k+1$ preceding columns and $(k-1)N$ preceding rows. The difference is $k(N+1-k)$ for each of its $N-k$ pivots. Their total is even, giving positive Laplace sign.

To bound the degree, apply both unitriangular changes in §3 to the **full** matrix. For $f<N-k$ the column change removes $U$ and the row difference introduces at most one power of $L$. For the unchanged last column $f=N-k$, the diagonal group reduces to a constant pivot. Every later group $l>k$ starts at $N-l<f$, so its first retained coefficient is zero. On all higher rows the difference cancels $U$ exactly. Thus the last column of every group is independent of $L$. Only $\binom N2$ columns can contribute a degree, each at most one.

The [exact test](../spectral/checks/check_span_factor.py) checks signed agreement at $(e,q)=(2,3)$ through $N=14$. For each $3\le N\le12$ all forward differences of $C_N$ at $1$ through order $\binom N2$ have the same strict sign within that period. Newton expansion in $\binom{e-1}{j}$ proves nonvanishing for **every positive integer** $e$ in these ten periods. The [follow-up](span-factorial.md) proves the exact degree for all periods and extends the nonvanishing tests. Nonvanishing at multiplier one for arbitrary periods remains open. The alternative weights in §1 already suffice for the local cutoff.
