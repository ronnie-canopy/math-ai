# Can finite observations miss the exponent of a Dyson singularity?

Earlier fixed-length draft · 28 December 2026 · #329. The [manuscript proof, XII.5.3](../papers/bsq_12_cells_zero_energy.pdf#page=18) uses two consecutive lengths for mixing and divides by the mean length under the block law.

**Claim.** Fix $d\ge1$. There is a family of stationary ergodic sequences of three smooth unit cells, with the same joint distribution at any $d$ sites for the entire family, for which every exponent $s>1$ and every leading coefficient $C>0$ occur in
$$
 \nu_S((-h,h))\sim C\log^{-s}(1/h).
$$
For the same cell process, in each symmetric power of positive even degree $m$ from [Paper XII](../tex/bsq_12_cells_zero_energy.tex#L978),
$$
 \nu_m((-h,h))\sim C\log^{-s}(1/h)\sum_{p=m,m-2,\ldots,2}p^s .
$$
All Lyapunov exponents at zero vanish. For example, the cubic to second-order mass ratio tends to $2^s$. The finite observations are of **cells**, not arbitrary spectral data. The process need not be Markov. A uniform spatial shift of the origin gives a stationary ergodic continuum family.

[Proposition XII.5.2](../tex/bsq_12_cells_zero_energy.tex#L1076) already hides the coefficient at $s=2$ and includes a linear regime. Section 6 realizes general mass orders up to constants. The proposed combination here is a common finite alphabet, matched finite observations, zero exponents and an asymptotic equivalent. [Kotowski–Virág](https://arxiv.org/abs/1602.06626) is a precedent for counting wells of a limiting path. No priority determination.

## 1. A signed walk that tracks fractional Brownian motion

Let $H=1/s$, let $B$ be standard two-sided fractional Brownian motion with stationary increments of variance $|t-u|^{2H}$ and $B(0)=0$, and fix $b>0$. Put
$$
 X_i=bB(i),\qquad L_i=\inf_{j\in\mathbb Z}(X_j+|i-j|),\qquad
 M_i=i+2\left\lfloor (L_i+U-i)/2\right\rfloor,
$$
where $U$ is independent and uniform modulo two. The infimum is finite since $X_j=o(|j|)$ almost surely by Gaussian tails. The envelope is 1-Lipschitz. Rounding down to alternating parity gives $M_{i+1}-M_i=\pm1$, since $L_{i+1}-L_i-1\in[-2,0]$. Write $\xi_i=M_{i+1}-M_i$.

This sign process is stationary and ergodic. The shift on the underlying data replaces $X_j$ by $X_{j+1}-X_1$ and $U$ by $U+X_1-1$ modulo two, shifting $M$ up to an additive constant. This skew product is mixing. Test correlations on exponentials of finite linear combinations of increments times circle characters. Integration in $U$ kills unmatched frequencies. At frequency zero use decay of increment covariances, by the second difference of $|n|^{2H}$. For a surviving nonzero frequency the Gaussian phase contains $\pi k X_n$ plus terms of bounded standard deviation. Its standard deviation tends to infinity by the reverse triangle inequality. The expectation therefore tends to zero. Density of these tests follows from Fourier uniqueness on finite-dimensional marginals and cylinder approximation.

For $u\ge1$,
$$
 \Pr(X_i-L_i>u)\le 2\sum_{j\ge1}\exp(-(u+j)^2/(2b^2j^{2H}))
 \le C_1 e^{-c u^{2-2H}}.
$$
For the last step bound the exponent below by a positive constant times $u^{2-2H}+j^{2-2H}$. Consequently on any horizon polynomial in $\lambda=\log(1/h)$, the linear interpolation of $M-M_0$ differs from $bB$ by at most $O(\sqrt\lambda)$ outside an event smaller than every power of $1/\lambda$. For the unit-interval oscillations use the Gaussian supremum tail, or sum the dyadic increment bounds at thresholds proportional to $\sqrt\lambda\,2^{-Hj/2}$ at level $j$.

## 2. Encode the sign without exposing it at any d sites

Use the three cells $A,B_0,C_0$ of XII.5.2(iii). In the invariant basis their transfers are a stretch $\operatorname{diag}(e^\kappa,e^{-\kappa})$, an exchange squaring to $-I$, and $-I$. For each step put a word of $r=d+1$ letters from $B_0,C_0$ on each side of one $A$. Choose each word independently conditional on the sign, uniformly with even exchange parity for $+1$ and odd for $-1$. The total transfer is $\pm A^{\xi_i}$ in matrix notation. The block length is $D=2r+1$.

Conditional on all signs, seeing at most $d$ letters of either word gives independent fair letters, since there is still one free letter to enforce parity. Hence even conditional on the block alignment the law at any $d$ sites is independent of $b,H$. Take a uniform offset modulo $D$. Ergodicity follows from the ergodic block shift with independent word innovations and the cyclic tower over it. Inside a block the deviation of the tracked logarithm from its initial value is bounded independently of the number of blocks, since there are only finitely many possible prefixes. At block boundaries the logarithm is $Z_i=\kappa(M_i-M_0)$. Sublinear growth in both directions proves the assertion about zero exponents by the symmetric-power frame in XII.5.1.

## 3. A turning count with a genuine limit

Let $K_a(f,T)$ be the largest number of time-ordered, interior-disjoint intervals in $[0,T]$ carrying alternately a rise and a fall of at least $a$, starting with a rise. The first-hit rule of XII.5.1 gives this number by choosing the earliest possible completion successively. Allowing the other initial direction changes it by at most one. At a time cut, concatenation can lose at most one interval. Splitting an optimal list discards at most one straddling interval and possibly one more to start the second list with a rise. Thus the expected count for $B$ at height one is additive up to a bounded error by stationarity of increments. It follows that
$$
 k_H=\lim_{T\to\infty} T^{-1}\mathbb E K_1(B,T)\in(0,\infty).
$$
Indeed on unit intervals the count has all finite moments by the $H/2$-Hölder seminorm, whose moments follow from the dyadic Gaussian bounds. Use subdivision for a linear bound on the expectation and apply subadditivity after adding two. For positivity count disjoint unit blocks on which a rise then a fall both exceed one, an event of positive probability by nonsingularity of the two successive Gaussian increments. These pairs concatenate without loss. No independence assumption enters.

Take $N=\lceil\lambda^P\rceil$ blocks with $P>s$. If $a\sim c\lambda$, $c>0$, then
$$
 \mathbb E K_a(\pm Z,N)\sim k_H N (\kappa b/a)^s .
$$
Here use linear interpolation, whose turns at positive thresholds can be counted at vertices by extending alternating extrema to segment ends. Sandwich the count between the continuous Gaussian counts at heights $a\pm O(\sqrt\lambda)$ by the uniform approximation. The discrete count is at most $N$. The Gaussian counts have polynomially bounded second moments by subdivision into unit intervals, so the exceptional event contributes negligibly by Cauchy–Schwarz. Self-similarity gives the displayed limit. The constant here is defined by alternating turns, with no identification assumed with a level-crossing or truncated-variation constant.

## 4. Spectral normalization

Apply the deterministic upper and lower arguments of [XII.5.1](../tex/bsq_12_cells_zero_energy.tex#L1024) on $N$ whole blocks. Their jet and observation estimates hold on each block by the finite alphabet and invertibility of the block frame. In the tracked basis the column of weight $p$ has size factor $e^{p Z_i}$ throughout block $i$, with bounded invertible remaining frame. Thus the same proof works with block endpoints as cuts and smoothing in the first and last block of each complete basin. The expected localized trace is $ND\nu((-h,h))$ because averaging over the $D$ offsets is exactly the average of the unit-cell traces in a block.

Use thresholds $(\lambda\mp J\log\lambda)/|p|$ with $2J>P+s$. The upper kernel bound is $O(h^{-1}\lambda^{-J})$, so the squared Hilbert–Schmidt error divided by $N$ is $O(N\lambda^{-2J})=o(\lambda^{-s})$. Lower trial vectors lose $O(\lambda^{-2J})$ in relative projected mass. Incomplete basins and the zero-weight column cost $O(1/N)$ per block. Each nonzero weight contributes half the corresponding turn count up to bounded endpoint errors. Pairing opposite weights gives the claim with
$$
 C=k_H(\kappa b)^s/D .
$$
This explains why the fixed powers 3 and 6 in the original argument must be adjusted for large $s$. The positive free parameter $b$ supplies any prescribed constant. The endpoint $s=1$ is excluded by the logarithmic integral in XII.6.

[Finite checks](../python/check_fractional_cells.py) exhaust short paths, the bounded error on cutting a count, parity rounding, reindexing and masks through $d=5$. They verify transfer identities on exact rational matrices. They do not verify Gaussian limit theory, ergodicity or the spectral comparison. Review those three steps first.
