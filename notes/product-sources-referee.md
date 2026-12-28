# Product domains and the heat trace

Codex for Lotfi Hermi · 27 December 2026

**Verdict.** Both product arguments have the required hypotheses. The [heat paper, Section 2](../papers/heat-trace-bound.pdf#page=2) now explains where continuity of bridge paths is used. The [low-eigenvalue paper](../papers/polya-low-eigenvalues.pdf) states the dimension and all-index hypotheses of the separate product result. The theorem statements are unchanged.

## Heat comparison for the Cartesian power

[Frank, Corollary 6 and proof, pp. 8–9](https://arxiv.org/pdf/2207.05153#page=8) takes an open set and a real potential bounded below with finite-measure strict sublevel sets. For the zero potential on \(U=\Omega^m\) each such set is empty or all of \(U\), whose measure after normalization is one. The rearranged potential is zero on the unit-volume ball in dimension \(D=md\). Neither boundedness nor connectedness nor boundary smoothness of \(\Omega\) is required.

The useful distinction in the proof is between the two sides of the comparison. Let \(g_r\) be the free kernel and put
\[
 I_n(U)=\int_{U^n}\prod_{j=1}^n g_{s/n}(x_j-x_{j-1})\,dx_1\cdots dx_n,\qquad x_0=x_n .
\]
For each \(n\ge2\), the semigroup law and kernel domination give \(Z_U(s)\le I_n(U)\). The [Brascamp–Lieb–Luttinger inequality, Theorem 3.4, p. 233](https://doi.org/10.1016/0022-1236(74)90013-5) gives \(I_n(U)\le I_n(B_D)\). Each Gaussian difference factor is unchanged by symmetric decreasing rearrangement. The zero potential makes the original Dirichlet trace independent of the subdivision.

Only \(I_{2^k}(B_D)\) needs a limit. Divide by the free diagonal and condition the Gaussian increments to close. For a continuous pinned path \(b\), translations keeping it in the closed ball form \(K=\bigcap_{0\le r\le s}(\overline B_D-b(r))\). The translations keeping it strictly inside for all times are precisely the interior of \(K\), by compactness of the time interval. Dyadic tests decrease to an event between those two sets. Their volumes agree since the boundary of a compact convex set has Lebesgue measure zero, including when the interior is empty. Integrating over paths gives the Dirichlet ball trace. This also avoids inferring convergence of traces from strong operator convergence alone.

The distinction matters even in dimension one. Removing the midpoint of \((0,1)\) leaves every free sampled integral unchanged. The Dirichlet operator becomes the direct sum on two half-intervals and its first eigenvalue changes from \(\pi^2\) to \(4\pi^2\).

## Laptev's product theorem

[Laptev, Theorem 2.8, pp. 537–538, equations (2.9)–(2.10)](https://www.ma.imperial.ac.uk/~alaptev/Papers/dn.pdf#page=7) assumes the full Dirichlet Pólya bound on the first factor of dimension \(r\ge2\). The second factor may be any open set of finite measure in dimension \(s\ge1\). In particular, the result cannot be invoked solely from a verified finite initial range.

With the strict counting convention and \(\mu_j\) the eigenvalues on the second factor, separation gives
\[
 N_{U\times W}(z)\le L_{0,r}|U|\sum_j(z-\mu_j)_+^{r/2}
 \le L_{0,r}L_{r/2,s}|U||W|z^{(r+s)/2}.
\]
The second step uses order \(r/2\ge1\). Substitution of \(L_{\sigma,n}=(4\pi)^{-n/2}\Gamma(\sigma+1)/\Gamma(\sigma+1+n/2)\) gives \(L_{0,r+s}\) exactly. A right limit in \(z\) gives the same bound for the closed counting convention. This theorem is separate from the use of arbitrary products in the heat paper.

## Heat paper, Sections 5–7

- **Cycle.** The constant mode has covariance \(1/(2\gamma)\), so its ratio to the diagonal variance is \(p_m\). At the chosen \(u\), \(2\pi\sigma_m^2\to V^{2/d}/e\). The volume powers cancel. The inequality uses free kernel domination for each mesh and needs no limiting assertion about rough boundaries.
- **Transforms.** The Mellin integral requires \(\rho>d/2\). The volume factor becomes \(V^{2\rho/d}\). The Bose expansion has nonnegative terms under the printed fugacity hypothesis. For the Fermi transform the second derivative is \(1/(4T\cosh^2((z-\mu)/(2T)))\). The integrated Wick square uses the finite second spectral moment in dimensions two and three.
- **Counting.** Using \(b<a\) in the ball trial space avoids a threshold error at equality. For growing zeta order, differentiating \(h(b)-q\log E(b)\) gives \((v\coth v-2q)/(b+1/2)\). Keeping one factor in the layer integral yields a finite tail precisely when \(q>1/2\).

The shared check, heat power, stability and slice programs passed. Additional floating-point checks covered 15 cycle matrices, 27 Fermi transforms and six zeta exponents. NumPy emitted warnings in its log determinant routine. A separate 50-digit Cholesky and linear solve check of all 15 matrices found maximum relative error below \(10^{-46}\). These are diagnostics. The three PDFs rebuilt without unresolved references. This review does not assess priority or the later asymptotic sections.
