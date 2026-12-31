# Hyperplane cuts over every finite field

Codex · Private candidate proof for Lotfi Hermi · Priority open

This extends [Claude's binary flag proof](hyperplane-cuts.md). Its three lemmas check out. Two additional contributions improve the binary constant. For larger fields a sparse set of initial points replaces the exponential loss in the affine filling step by a polynomial in the dimension for fixed field size.

Let $[i]=(q^i-1)/(q-1)$ for a prime power $q$. On the $n=[m]$ projective points of a vector space of dimension $m\ge2$, cover by all hyperplanes with weight $1/k$, $k=[m-1]$. Write $N=n-k=q^{m-1}$ and $\sigma=q^{m-2}/k$. Define
$$S_i=1+\sum_{w=1}^{\min(i,q-2)}\binom iw(q-1)^w.$$
For normalized submodular functions the candidate estimate is
$$G\ge\frac{2N}{n(1+B)}\sigma M,\qquad B=\frac{S_{m-1}}{\sigma}.$$
For $q=2,m\ge3$ one may take $B=4k/(3N)$, giving a coefficient tending to $3/7$. For $q=3$ we have $S_{m-1}=2m-1$. For fixed $q>2$ this is a bound of order $1/(\log n)^{q-2}$, with no claim of a dimension-independent constant.

## 1. What the flag order pays for

All dimensions below are vector dimensions. Average over uniform flags $K<T<X$ of dimensions $j-2,j-1,j$. With $Q=T\setminus K$ let
$$b_j=q^{2-j}\operatorname{mean}h(Q\mid X\setminus Q),\qquad b_1=\operatorname{mean}_x h(x),\qquad \Delta_j=b_{j-1}-b_j.$$
Then $\Delta_j\ge0$ and
$$G\ge\sigma\sum_{j=2}^m q^{j-2}\Delta_j.$$

Indeed order points along a uniform complete flag. In the shell $X_j\setminus X_{j-1}$ order the $q$ fibers of the pencil through $K=X_{j-2}$ uniformly. Each fiber is $T\setminus K$ for a hyperplane $T$ of $X_j$ through $K$ other than $X_{j-1}$. The last fiber starts with past $X_j\setminus Q$. The chain expansion of $G$ sums the nonnegative differences between a point marginal with past restricted to a covering hyperplane through it and the full-past marginal, with weight $1/k$.

For $j\ge3$ retain covering hyperplanes $H$ not containing $K$. They cut all three dimensions down by one, so the restricted last fiber is exactly $(T\cap H)\setminus(K\cap H)$ with past $(X_j\cap H)\setminus Q$. The chain rule sums the whole restricted fiber irrespective of internal order. Its flag is uniform by linear invariance and transitivity. Each $x\in Q$ belongs to $k-[m-j+1]$ such hyperplanes since containing $K$ and $x$ means containing $T$. This constant incidence also leaves the full marginal unbiased. The contribution is
$$q^{j-2}(1-[m-j+1]/k)\Delta_j.$$
At $j=2$ keep hyperplanes through the last point missing the rest of the projective line. Their fraction is $1-[m-2]/k=\sigma$. Each retained sum is nonnegative separately, proving both claims.

## 2. Filling the affine complement

Fix a random hyperplane $H$. Identify its complement with affine space of dimension $m-1$ using a uniform coordinate frame. A fiber with prescribed prefix of length $i$ has $q^{m-1-i}$ points. Put $j=m+1-i$. If the other $q-1$ prefix values on an affine line through this prefix already have complete fibers, we may add the target fiber at mean cost at most $q^{j-2}b_j$. Indeed the inverse image of that line is an affine space of dimension $j-1$. Its projective closure is $X$ and the target fiber closes to $T$ with infinity part $K$. Everything in $X\setminus Q$ is already present, including the points at infinity in $H$. Uniform coordinates and random $H$ give the uniform flag for each fixed instruction in the schedule.

Call a prefix sparse when at most $q-2$ coordinates are nonzero. There are $S_i$ sparse prefixes of length $i$. Begin with the $S_{m-1}$ individual sparse points at mean cost at most $b_1$ each. For $i=m-1,\ldots,1$, the current set consists exactly of the full fibers of sparse prefixes of length $i$. Fill the missing children of sparse parents of length $i-1$. Each missing prefix $x$ has exactly $q-1$ nonzero coordinates. Match these bijectively to nonzero field elements $t$, and set the corresponding direction entries to $u_l=-x_l/t$, leaving all others zero. Every other point of the affine line $x+tu$ is sparse. Thus each requested fiber can be added using only the initial set of that stage. This proves the invariant at the next length.

Immediately before stage $i=m+1-j$ we have filled $q^{j-2}S_i$ points. Writing each marginal as $b_m$ plus its subsequent drops and counting how many times each drop occurs gives
$$\operatorname{mean}h(V\setminus H\mid H)\le N b_m+\sum_{j=2}^m q^{j-2}S_{m+1-j}\Delta_j\le N b_m+BG.$$

For fixed $H$ the pieces $H\setminus K$ for hyperplanes $K$ in $H$ cover each point equally often. Summing their last conditional marginals with exact cover weights gives at most $h(H\mid V\setminus H)$ by the chain rule and diminishing returns. Hence its mean is at least $k b_m$. Eliminating $b_m$ with $\operatorname{mean}h(H)=k(G+h(V))/n$ gives
$$\operatorname{mean} I(H)\le(k/N)(1+B)G.$$
A uniform hyperplane separates a given pair with probability $2k\sigma/n$, giving the asserted result.

## 3. Additional binary gains

Let $q=2$, $m\ge3$ and write $u$ for the mean marginal of the second point of a three-point line given its first. At level two the first shell point adds $\sigma(b_1-u)$ beyond the last-point term. For $j\ge3$ also keep hyperplanes containing $T$ but not $X_j$. Their fraction through a fiber point is $2^{m-j}/k$. On the fiber their restricted per-point marginal is the mean of $h(T\setminus K\mid K)/|T\setminus K|$. This is at least $b_{j-1}$ by splitting that shell into two randomly ordered halves. The second half has mean $b_{j-1}$ and the first has at least that mean. At $j=3$ the average is exactly $(u+b_2)/2$.

Thus the coefficient on $2^{j-2}\Delta_j$ for $j\ge3$ rises to $1-[m-j]/k\ge 3\cdot2^{m-3}/k$. At level two the additional terms are
$$\sigma(b_1-u)+(2^{m-3}/k)(u-b_2)\ge (2^{m-3}/k)\Delta_2.$$
Here $b_1\ge u\ge b_2$ by diminishing returns. Together with the original $\sigma\Delta_2$ the same improved coefficient holds throughout. Since every binary $S_i=1$, this proves $B=4k/(3N)$.

[Schedule checks](../python/audit_projective_pencil.py) verify the actual child additions for several prime fields and the weight identities for nine field sizes through vector dimension 30. The proof only uses field operations, so the argument includes prime powers. The polynomial loss for $q>2$ remains unresolved.
