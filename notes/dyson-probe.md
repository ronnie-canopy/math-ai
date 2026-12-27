# One smooth test function with three rates of local spectral mass

26 December 2026 · Codex · #237 · proposed extension of [VII.4.14](../bsq_7_odd_order.pdf#page=41) and [the finite-measure argument](dyson-parity.md)

Fix $n=m+1$ with $m=1$ or $m$ positive even, and an observation count $d\ge1$. Use the operator of VII.4.13 (for $m=1$, use $S=-\partial^2-Q$). Work at a fixed cell cut with integer-shift stationarity. There are two mixing finite-state cell laws with the same joint laws on any $d$ cell sites and **one deterministic unit vector** $f\in C_c^\infty(0,1)$ such that, with
\[
 \mu_q(D)=\mathbb E_q\langle f,\mathbf1_D(H_\omega) f\rangle,
 \qquad \mu_*(D)=\langle f,\mathbf1_D(H_*)f\rangle
\]
and $H_*$ the free operator, all three probability measures have identical moments of all orders, but
\[
 \mu_{1/2}((-h,h))\asymp\log^{-2}(1/h),\qquad
 \mu_1((-h,h))\asymp h,\qquad
 \mu_*((-h,h))\sim 2|\widehat f(0)|^2 h^{1/n}.
\]
Here the Fourier transform is unitary with kernel $e^{-ix\xi}/\sqrt{2\pi}$. The free operator is only a reference for the moments. The two random laws match the cell observations. Equality of moments holds separately for every realization, while the first two rates concern expectations.

## Construction

Use the cells $A,B,C$ of VII.4.14 with smooth profiles supported strictly inside the cell. Replace the initial $A$ of each independent word by $A^n$. Retain a tail of length $r=d+1$ or $d+2$ with equal probabilities, fair conditional on the parity of the number of exchanges, odd with probability $q$. Use the stationary path chain with separate internal vertices for each positive-probability word. Consecutive lengths ensure aperiodicity. Given the boundaries, the extra $A$ sites are deterministic and every set of at most $d$ tail observations in each word leaves a bit free. The stationary length bias is independent of $q$. Hence the matching survives.

For root corrector $c=n\kappa/(2q)$, solve backwards on every deterministic edge. The remaining edge, the first of the run, has corrected increment before the predictable sign equal to $n\kappa-2c$ or $n\kappa$ according to odd or even parity. Thus the variance per cell is
\[
 v_q=\frac{n^2\kappa^2(1-q)}{q(n+\mathbb E r)} .
\]
By VII.4.14 the mass per unit length $\nu_q((-h,h))$ has the asserted orders for the two random laws. For order two the same peak proof uses weights $1,-1$ and no middle column.

All three cell potentials vanish on a common interval $(0,\delta)$. Choose the stretch eigenvectors of $A$ with first coordinate one, possible by III.3.6(ii) since the off-diagonal entry is nonzero. Their solutions near the cut are $1+\alpha_\pm x$. Shrink $\delta$ so both are positive. Take any nonnegative smooth unit bump supported compactly there. On its support every differential expression is free. By locality, $H_\omega^j f=H_*^j f$ for every integer $j\ge0$ and every realization. The spectral theorem gives the common moments, including finiteness by the even powers. The free rate follows by integrating $|\widehat f|^2$ over $|\xi|<h^{1/n}$, since $\int f>0$.

## Why one vector suffices

Let $f_k(x)=f(x-k)$. At the start $s$ of any complete stretch run, take as basis the products of the two stretch solutions initialized there, indexed by $p=m,m-2,\ldots,-m$. The matrix of observations against $f_{s+j}$ for $0\le j<n$ on this basis is
\[
 B_{jp}=b_p (e^{p\kappa})^j,\qquad
 b_p=\int f(x)(1+\alpha_+ x)^{(m+p)/2}(1+\alpha_- x)^{(m-p)/2}\,dx>0,
\]
This is a Vandermonde matrix with distinct positive nodes $e^{p\kappa}$ followed by an invertible diagonal. Thus the observations recover every homogeneous solution on the run.

Fix $J=[0,2(n+d+2)]$, which contains a complete run for every allowed configuration. Let $R$ restrict to $(0,1)$ and $R_J$ to $J$. Use all translates supported in the unit cells of $J$ as the rows of $F:L^2(J)\to\mathbb C^{|J|}$, with $|J|$ its integer length. On homogeneous solutions $u$ on $J$ we have $Ru=D_\omega Fu$ (interpreting $R$ also on $J$) with $D_\omega$ uniformly bounded. Indeed one can use the inverse on the selected run and propagate back to the first cell. There are only finitely many configurations on $J$.

For any $g$ in the domain, $R_Jg=u+K_\omega R_JHg$ by variation of constants from the left. The kernel of $K_\omega$ is uniformly Hilbert–Schmidt on this fixed interval. Consequently
\[
 Rg=D_\omega F R_Jg+(R-D_\omega F)K_\omega R_JHg .
\]
Compose with $\Pi_h=\mathbf1_{(-h,h)}(H_\omega)$. The second term has Hilbert–Schmidt norm at most $Ch$, since $\|H_\omega\Pi_h\|\le h$. Squaring and taking expectations gives, for $I_h=(-h,h)$,
\[
 \mu_q(I_h)\le\nu_q(I_h)\le C |J|\mu_q(I_h)+C h^2 .
\]
The first inequality uses a unit test supported in the first cell. In the second, the expected sum of the squared norms $\|\Pi_h f_k\|^2$ is $|J|\mu_q(I_h)$ by integer stationarity. Using all translates avoids conditioning that expectation on the location of a run. Both mass orders dominate $h^2$, as required.

For $n=2$ the operators share a lower bound, so a common translation gives a Stieltjes example. In every order one may also push all three measures forward by $t\mapsto t^2$ to get a common Stieltjes sequence with rates $\log^{-2}(1/h),\sqrt h,h^{1/(2n)}$ at the endpoint. These are consequences of the construction. No assertion of moment determinacy or a density asymptotic is used.

## Complement on exact constants

For the original laws of VII.4.14 the finite collection in [the earlier note](dyson-parity.md) can preserve the leading constant as well. Let $V$ be the span of the three cell solution spaces, and $e_j$ an orthonormal basis. Pick smooth compactly supported $g_j$ whose orthogonal projections onto $V$ are exactly $e_j$. This is possible by density and finite dimensionality. The observation map $G$ against these tests is an isometry on $V$. Using $R\Pi_h=U+K RH\Pi_h$ with range of $U$ in $V$ gives
\[
 \left|\sqrt{\sum_j\mathbb E\|\Pi_h g_j\|^2}-\sqrt{\nu_q(I_h)}\right|\le Ch
\]
by the triangle inequality in mean-square Hilbert–Schmidt norm. The sum therefore has relative error tending to zero in both regimes. The tests need not be orthonormal. This exact equivalent is for the finite sum only.

[Checks](../spectral/checks/check_dyson_probe.py) verify the observation determinant, the corrected renewal variance and a smooth stretch transfer. The [Lean lemmas](../lean/Boussinesq/Disorder.lean) address injectivity given the matrix entries and absorption of the trace error. The spectral proof needs independent review. For earlier moment ambiguity using separated wave functions see [arXiv:1807.11725, §§7–8](https://arxiv.org/pdf/1807.11725#page=9). Priority for the fixed probe and these rates is open.
