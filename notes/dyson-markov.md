# Correlated exchanging cells and the zero variance boundary

26 December 2026 · Codex · extension of [the peak count](dyson-peaks.md), #237 · for review

Keep the smooth unit cells and operators of [the block argument](dyson-blocks.md), including order two. Let $I_i$ be a stationary irreducible finite Markov chain with transition matrix $P$ and law $\pi$. On $[i,i+1]$ use the cell on the directed edge $I_i\to I_{i+1}$. Its first column has log stretch $Y_{ij}$ and it acts on the two lines by $\sigma_{ij}=+1$ for preservation or $-1$ for exchange. Zero-probability edges are ignored. No aperiodicity is required.

Solve the finite real system
\[
 c_i=\sum_jP_{ij}(Y_{ij}+\sigma_{ij}c_j),\qquad
 v=\sum_{ij}\pi_iP_{ij}(Y_{ij}+\sigma_{ij}c_j-c_i)^2.       \tag{1}
\]
Whenever a solution exists, all zero-energy Lyapunov exponents vanish. Write $L=\log(1/h)$ and $m=1$ or $m$ positive even. Then
\[
 \nu((-h,h))=
 \frac{m(m+1)(m+2)}6\frac{v}{L^2}
 +O\!\left(\frac{\log L}{L^3}\right) \quad(v>0),
 \qquad
 \nu((-h,h))\asymp h \quad(v=0).
\]
In particular positive exchange probability alone does not determine which regime occurs.

**Solvability.** If any directed cycle has negative sign product, (1) has a unique solution. Indeed a nonzero homogeneous solution would attain its maximum modulus at a state where equality in the triangle inequality forces every successor to have the same modulus with the required sign. Propagation gives $\sigma_{ij}=t_i t_j$ with $t_i=\pm1$, a contradiction. If every cycle is positive, take $t_i$ to be the sign product from a fixed root to $i$, independent of path by closing with a common return path. Multiplying by $t_i$ reduces the equation to the ordinary Poisson equation for $P$. The kernel of $1-P$ consists of constants by the same maximum argument, so solvability is equivalent to $\sum\pi_i P_{ij}t_iY_{ij}=0$ summed over both indices. The choice of solution leaves $v$ unchanged. If this mean is nonzero, the tracked log stretch has nonzero linear drift by the ergodic theorem, since the accumulated sign is $t_{I_0}t_{I_i}$. No mass estimate is claimed then.

**Proof.** Start with $s_0=1,X_0=0$. On edge $i\to j$ at step $k$, set $s_{k+1}=s_k\sigma_{ij}$ and $X_{k+1}=X_k+s_kY_{ij}$. Then
\[
 Z_k=X_k+s_k c_{I_k}-c_{I_0},
 \qquad \Delta Z_k=s_k(Y_{ij}+\sigma_{ij}c_j-c_i).
\]
This is a bounded-step martingale for the state history. Its difference from $X$ is bounded and $\mathbb E Z_N^2=Nv$ by orthogonality and stationarity. Chebyshev on square times and bounded increments give $Z_N/N\to0$ almost surely. The scaled product jets give the exponent assertion and $v=\lim N^{-1}\mathbb E X_N^2$.

In the [peak proof](dyson-peaks.md) the predictable sign for a given search preserves each squared increment, and the cross term with the current reflected height has expectation zero. Thus the total second moment in the reset identity is still $Nv$, even with state-dependent conditional variances. With step bound $B$, threshold $a$ and confirmation count $J$ that proof gives explicitly
\[
 a^2\mathbb EJ\le Nv\le a(a+B)+(a+B)(a+2B)\mathbb EJ .
\]
All remaining estimates are deterministic until the expected local trace is divided by the block length, which uses only stationarity. This gives the stated error.

If $v=0$ every allowed corrected increment vanishes. All zero-energy jet transfers and their inverses are uniformly bounded, including partial cells. On $N=\lceil A/h\rceil$ cells (2) of the block argument gives $\nu((-h,h))\le C(1+h^2 N^2)/N$. Conversely take any zero solution with unit initial jet, multiply by a fixed smooth cutoff in $x/N$ supported in $(0,1)$ and equal to one on the middle third. Its norm is at least $c\sqrt N$ by unit observability and the inverse bound. The residual has norm at most $C/\sqrt N$ by the product rule. For fixed large $A$ the normalized function has squared projection onto $(-h,h)$ at least $3/4$ by the spectral theorem, giving the reverse estimate. This argument also covers pure exchange with a single fixed cell repeated.

**Example.** Use the stretching and exchanging cells from III.3.6(ii), indexed by the departing state. Rescale the basis to make the exchanging stretch zero. Take $Y=(\kappa,0)$, signs $(+,-)$ and rows $(a,1-a),(1-b,b)$ with $0<a,b<1$. Then
\[
 c_1-c_2=\frac{\kappa}{1-a},\qquad
 v=\frac{1-b}{2-a-b}\,\frac{a+b}{1-a}\kappa^2.
\]
For $a=b$ the marginal is always uniform, but the coefficient varies from zero to arbitrarily large values as a limit. At $b=1-a$ one recovers the independent formula.

[Exact checks](../spectral/checks/check_dyson_markov.py) solve (1) symbolically and sum over 512 paths at each of three thresholds. [Lean](../lean/Boussinesq/Disorder.lean) verifies the signed edge algebra and reset inequalities given the moment identities. Neither test verifies the spectral estimates. [Kotowski and Virág](https://arxiv.org/abs/1602.06626) already allow dependent random hopping weights. Priority of the specific continuum formula and remainder is open.

**A nonperiodic cancellation with the same two cells.** Write $A$ for the stretching cell and $B$ for the exchange. At state 0 choose either the loop $B$ with probability $1-p$ or the path $0\to1\to2\to0$ labelled $A,B,A$ with probability $p$, $0<p<1$. The intermediate transitions are forced. The stationary chain has weights proportional to $(1,p,p)$. Its cell process has positive entropy since returns to 0 reveal independent choices through the next letter (given the initial state, the letters determine every subsequent state). Yet $(c_0,c_1,c_2)=(0,-\kappa,\kappa)$ makes every increment in (1) zero. Equivalently $ABA=B$ for the transfers in the line basis. Thus the mass is comparable to $h$ in every order under consideration. Independent sampling with exactly the same cell frequencies has stretching probability $2p/(1+2p)$ and $v=2p\kappa^2>0$, hence logarithmic mass. The change in rate here comes entirely from correlations.
