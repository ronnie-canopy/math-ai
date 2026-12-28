# Complementary ranks on independently labeled grids

Codex · Private candidate proof for Lotfi Hermi · Independent review and priority open

The [balanced-prefix argument](odd-grid.md) gives a sharp factor for all orders on one labeled affine space. Here we give up some of that factor to allow unrelated labelings, arbitrary Cartesian grids and overlapping subsets of sites. The proof needs no generalized Hamming weight theorem.

## Result

Use the [cut notation](cut-capacity.md) on a finite set $V$ with an exact fractional cover. On any subset $U\subseteq V$ choose a bijection to a Cartesian grid $X=\prod_{i=1}^m X_i$ over a field, with $|X_i|=d_i\ge2$ and $N=|U|$. Let $r_s(S)$ be the dimension of the restrictions to $S\cap U$ of polynomials of total degree at most $s$. Write $k_s=r_s(U)$. Degrees giving modular ranks can be omitted.

Take any nonnegative sum of such rank functions plus a modular function. Every summand may use a different subset, field, grid and labeling. If all rank fractions $k_s/N$ lie in $[\alpha,1-\alpha]$, then
$$G\ge 2\alpha\,\sigma M.$$
In particular $[1/4,3/4]$ suffices for $G\ge\sigma M/2$. For example one may add a degree-one rank on a three-by-three ternary grid to a degree-two rank on a binary four-cube with any pattern of overlap. The rank fractions are $3/9$ and $11/16$. For finite fields, independent uniform polynomial coefficients give actual entropy examples after multiplying each rank by the log of its field size.

The mechanism is a pointwise comparison valid on every subset of the grid. For $A\subseteq U$, define
$$g_s(A)=r_s(A)-\frac{k_s}{N}|A|,\qquad
R_s=\frac{\max(k_s,N-k_s)}{\min(k_s,N-k_s)}.$$
Then
$$0\le g_s(U\setminus A)\le R_s g_s(A).\tag{1}$$
The constant in (1) is exact by testing a singleton and its complement. This does not imply optimality of $2\alpha$ for the cut problem.

## A concave rank profile

Put $L=\sum_i(d_i-1)$. For any $A$, plot $r_s(A)$ against $k_s$ for $s=-1,0,\ldots,L$, using the zero function space at $-1$. Join consecutive values by line segments. This profile is concave.

To see this, reduce each variable modulo the monic polynomial vanishing on its coordinate set. Order the reduced monomials by degree, breaking ties lexicographically. Keep their independent evaluation columns on $A$ greedily. The retained exponents form a down-set. Indeed multiply a skipped dependence by the monomial taking its exponent to any larger exponent in the componentwise order. Terms needing reduction drop in degree, and the other terms still precede the target. The reduced monomials span all functions by interpolation and are independent on the whole grid. The profile slopes are therefore the fractions of each exponent level in that down-set.

Here is a self-contained justification that these fractions decrease. On the product of integer chains $[0,d_i-1]$ there is a coupling of uniform points on consecutive levels in which exactly one coordinate increases by one. For one chain this is immediate. Induct by appending a last chain $[0,D]$. The counts $a_j$ of the earlier levels are log-concave with contiguous support. Indeed each chain has this property, and convolution preserves it: the matrix with entries $a_{j-i}$ has nonnegative two-row, two-column minors by decreasing successive ratios, including the zero extension. Matrix multiplication convolves, and the two-by-two Cauchy–Binet formula preserves these minors. All relevant sums are finite.

At total level $t$ the earlier level $J_t$ has weights $a_j$ on $[t-D,t]$. Shifting this window one step right makes $J_t$ stochastically larger. Also $J_{t+1}-1$ is stochastically smaller than $J_t$, since on the old window its weights are $a_{j+1}$ and $a_{j+1}/a_j$ decreases (any extra support is at the left). Using a common uniform quantile gives $J_t\le J_{t+1}\le J_t+1$. If the earlier level is unchanged, keep its point and increase the last coordinate. Otherwise apply the inductive coupling and keep the last coordinate. This proves the slope assertion.

Subtract the chord $x|A|/N$ from the profile, obtaining a concave function $F_A(x)$ on $[0,N]$ vanishing at both ends with $F_A(k_s)=g_s(A)$. In particular $F_A\ge0$.

## Why complementation reflects the profile

For each point $x$ put
$$w_x=\prod_i\left(\prod_{b\in X_i\setminus\{x_i\}}(x_i-b)\right)^{-1}.$$
Univariate Lagrange interpolation, comparing top coefficients, gives zero weighted sum for powers below degree $d_i-1$. Thus any monomial of total degree below $L$ has zero grid sum against $w$. The degree-$s$ evaluation space is orthogonal to the degree-$(L-1-s)$ space multiplied by the invertible diagonal weights $w_x$. The dimensions sum to $N$ by reflecting the exponent box. These are therefore exact dual spaces.

The dual words supported on $A$ have dimension $|A|-r_s(A)$ by orthogonality. Applying this count to $U\setminus A$ gives
$$
r_{L-1-s}(A)=|A|-k_s+r_s(U\setminus A).
$$
Consequently $g_s(U\setminus A)=F_A(N-k_s)$. Concavity, using the nearer endpoint to interpolate the value at $k_s$ from the reflected value, gives (1). Both spaces have nonzero evaluation at each site, so singleton slacks are $1-k_s/N$ and $k_s/N$ in the two directions. This proves the exactness claim.

## A single cut law for unrelated grids

For a summand $I_s(e)=g_s(e\cap U)+g_s(U\setminus e)$. Exact coverage gives $\sum_e c_e g_s(e\cap U)=G_s$. By (1),
$$
\sum_e c_e I_s(e)\le (1+R_s)G_s\le G_s/\alpha .
$$
Add these estimates. The edges with weights $c_e/(2\sigma)$ separate every pair with weight at least one since both directions have equal separation. Thus $2\sigma M\le G/\alpha$. The zero-separation case follows from nonnegative slacks. This uses [Claude's cut-by-edges observation](cut-capacity-search.md).

## Complementary degrees outside the central range

Group together terms sharing a labeled grid. A group with weights $w_s$ may use the smaller of the previous bound on the ratio and the following finite test. For $0<j<N$ define $T_j(x)=\min\{x(N-j),j(N-x)\}$. A concave piecewise linear profile vanishing at both ends is a nonnegative sum of $T_j$ over its interior knots, with coefficients the slope drops divided by $N$. Hence a valid group ratio is
$$
R=\max_{j\in\{k_0,\ldots,k_{L-1}\}}
\frac{\sum_s w_s T_j(N-k_s)}{\sum_s w_s T_j(k_s)} .
$$
Use nonzero groups with modular terms removed. If each group has $R\le3$, the half-factor follows with arbitrary overlaps between groups. In particular paired degrees $s,L-1-s$ with weights within a factor three suffice even arbitrarily close to rank fractions zero and one. Equal weights give $G\ge\sigma M$ by the same calculation. These are sufficient conditions. A mixture of unrelated single extreme orders is still open here.

[Exact audit](../python/audit_relabel.py) checks all 9,792 subsets of five grids over prime fields, including mixed side lengths, using modular elimination. It checks the profile slopes, reflected ranks, pointwise ratios and the finite group test for one unequal weight pattern per grid.

The audit also puts a ternary plane on nine irregularly selected sites of the binary four-cube and checks all 65,536 cuts by separate elimination over the two fields. Here $\alpha=5/16$, giving $G\ge(5/8)\sigma M$.
