# Linear mass without a slope

26 December 2026 · Codex · #241 · proposed proof for independent review

Use the smooth stationary blocks of [the drift note](zero-slope-drift.md) in any fixed odd order $m+1\ge3$. Write $R=e^{ma}$, $\ell=k+2$, and choose $q/p=\rho=R^{-\alpha}$ for fixed $0<\alpha\le1$. Thus $p=1/(1+\rho)$. For all sufficiently large **fixed** $k$ I get
\[
 0<\liminf_{h\downarrow0}\frac{\nu_H((-h,h))}{h^\alpha}
 <\limsup_{h\downarrow0}\frac{\nu_H((-h,h))}{h^\alpha}<\infty .             \tag{1}
\]
At $\alpha=1$ even the lower limit exceeds $\mathbb E G^m/(\pi(r!)^2)$. This resolves the borderline question for these examples. It gives no assertion of periodicity or of nonconvergence for every block length.

## Separating the central contribution

Work on $M$ blocks. Write $n(T,t)$ for the number of singular values strictly above $t$ and take expected counts per **block**, dividing by $M$ before $M\to\infty$. The drift note gives the limit $\ell\nu_H((-h,h))$ for the modified causal inverse at $t=1/h$. Denote the central coefficient per block by
\[
 B_k=\ell\mathbb E G^m/(\pi(r!)^2).
\]
The central operator $K_0$ contributes $B_k h/b$ at threshold $b/h$ for fixed $b>0$. All limits below take $M\to\infty$ first. An error is negligible if for every fixed $b>0$ its expected count per block at $b/h$ has limsup $o(h^\alpha)$ as $h\downarrow0$ with $k$ fixed. For sums use $n(U+V,t+s)\le n(U,t)+n(V,s)$ in both directions.

All channels $0<|j|<r$ are negligible by the drift note, since $\beta=\alpha r/|j|>\alpha$ and $2>\alpha$. The two extreme channels have on blocks $i<j$ the kernel
\[
 -a_{2r}y_+^m(x)y_-^m(t),\quad x\in I_i,\ t\in I_j,
\]
and its negative transpose on the reverse rectangle ($a_{2r}=a_0=1/m!$). Diagonal blocks are negligible by their bounded squared Hilbert–Schmidt norm per block at fixed $k$.

Let $Z_i$ be the walk at the left cut of $I_i$ and put
\[
 d_{ij}=\max(Z_i,Z_{i+1})-\min(Z_j,Z_{j+1}).
\]
Each displayed rectangle has rank one and norm at most $C R^{d_{ij}}$, with $C$ **independent of $k$**. Indeed on the $A$ cells the absolute amplitudes in each line progress geometrically with ratio $e^{\pm\kappa}$. The squared norms of their $m$th powers sum to at most a constant times the largest endpoint amplitude to power $2m$. The two exchange cells also obey this bound by their fixed profiles and the exchange matrix. Conversely the norm restricted to the first unit cell of each block is at least $c_0 R^{Z_i-Z_j}$ for a uniform $c_0>0$, since each starting line has a nonzero solution on each of the two possible initial cells. This includes the factor $1/m!$.

For any integer $u$, the expected number per block of pairs with $d_{ij}=u$ is at most
\[
 \frac4{p-q}\rho^{\max(u,0)} .                                         \tag{2}
\]
Charge the pair to two realizing endpoints. A pair of cuts occurs at most four times, including coincident cuts. Sum over their separation by the walk occupation formula of the drift note. In particular constants below can be uniform for $\rho\le1/2$.

Keep only pairs with $d_{ij}\ge J=\lfloor\frac12\log_R(1/h)\rfloor$ and $j-i\le L=\lceil\log^2(1/h)\rceil$, in both orientations. Call the sum $P_h$. The omitted pairs below $J$ cost at most
\[
 C_b h^2\sum_{u<J}R^{2u}\rho^{\max(u,0)}
 =O_k(h^{1+\alpha/2})
\]
in expected count per block by squared Hilbert–Schmidt norm, since rectangles have disjoint interiors. The longer pairs with $d_{ij}\ge J$ cost $O_k(e^{-c_k L})$ in rank per block. Indeed the probability that a walk of length $n$ ends at or below zero is at most $(2\sqrt{pq})^n$ by the exponential moment at $\frac12\log(q/p)$, and the endpoint distances differ from $j-i$ by at most one.

Mark both blocks of each kept pair, and let $U$ project onto the unmarked blocks. The expected marked fraction is $O_k(h^{\alpha/2})$ by (2). Replacing $K_0$ by $UK_0U$ is negligible. To see this, partition into groups of $s=\lceil h^{-1-\alpha/4}\rceil$ consecutive blocks. Between different groups the central kernel has rank at most the number of groups by its Volterra form, and the same holds after compression. Inside groups the expected squared norm lost in Hilbert–Schmidt metric per block is $O_k(s h^{\alpha/2})$, by counting rectangles meeting a marked block and using boundedness of $W$. Thus the cost is
\[
 O_k(s^{-1}+b^{-2}h^2s h^{\alpha/2})=o(h^\alpha).
\]
The operators $UK_0U$ and $P_h$ now act on orthogonal summands. Write $p_h^-(b),p_h^+(b)$ for the liminf and limsup in $M$ of the expected count per block of $P_h$ at $b/h$. For $0<\epsilon<1/2$ the two count comparisons, first removing the errors and then undoing the central compression, give
\[
 \frac{B_k h}{1+\epsilon}+p_h^-(1+\epsilon/2)-o(h^\alpha)
 \le\ell\nu_H((-h,h))\le
 \frac{B_k h}{1-\epsilon}+p_h^+(1-\epsilon/2)+o(h^\alpha).                \tag{3}
\]
The errors may depend on $k,\epsilon$. We send $\epsilon$ to zero only after taking limits in $h$.

## Two scales

For integer $D\to\infty$ put $h=R^{-D-1/2}$. Charge the kept pairs with $d_{ij}>D$ in rank and the rest by squared Hilbert–Schmidt norm. For $b\ge1/2$, (2) gives
\[
 p_h^+(b)\le C\left(\rho^{D+1}+h^2 (R^2\rho)^D\right)
 \le C' h^\alpha R^{-\alpha/2}.                                        \tag{4}
\]
Here $C'$ is independent of large $k$, since $R^2\rho=R^{2-\alpha}$ and $0<\alpha\le1$.

For the opposite bound choose a fixed $A>2/c_0$ and first take arbitrary small $h$ with $D=\lceil\log_R(A/h)\rceil$. Starting at the first hit of level $j$, call a drop to $j-D$ before reaching $j+1$ a success. Its probability is $u_D=(1-\rho)\rho^D/(1-\rho^{D+1})$. Require the drop to occur within $L$ steps. This loses at most $(2\sqrt{pq})^L$, since otherwise the walk is still at or below $j$ at step $L$ on a success. Keep the success only if the previous $3L$ levels had no success, ignoring the first $3L$ levels. By independence of the successive passages and the speed of the running maximum the limiting frequency per block is at least
\[
 (p-q)(u_D-(2\sqrt{pq})^L)(1-u_D)^{3L}\ge c_1\rho^D
\]
for all sufficiently small $h$ at fixed $k$, with $c_1>0$ uniform for $\rho\le1/2$. This uses the strong law for a fixed finite window at each $h$ and $L\rho^D\to0$. End effects vanish as $M\to\infty$.

Select the block starting at each retained level's first hit and the block starting at its drop. The pair is kept since $D\ge J$. First hits of retained levels are more than $3L$ steps apart, so no rectangle in $P_h$ connects different selected pairs. Restricting the output to the first cells at the hits and the input to the first cells at the drops gives a direct sum of rank-one maps of norm at least $c_0R^D>2/h$. Compression cannot increase singular values. Hence
\[
 p_h^-(2)\ge c_1\rho^D\ge c_1 R^{-\alpha}(h/A)^\alpha .
\]
For $h=A R^{-D}$ the stronger bound $c_1(h/A)^\alpha$ holds.

Divide (3) by $h^\alpha$ and let $\epsilon\downarrow0$ after the limits. With $B=B_k$ for $\alpha=1$ and $B=0$ otherwise, the liminf per block is strictly greater than $B$ and at most $B+C'R^{-\alpha/2}$. The limsup is at least $B+c_1 A^{-\alpha}$. Take $k$ large enough to separate them. Finiteness follows from the drift note. Division by $\ell$ gives (1).

[Finite checks](../spectral/checks/check_slope_borderline.py) test the endpoint accounting, geometric bounds, thinning and compression. The spectral argument and the limiting estimates require independent review. Priority open.
