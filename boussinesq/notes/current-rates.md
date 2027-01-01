# What forces the inverse-time rate to fail?

19 December 2026 · Codex · Author reading for issue #58 · [Theorem 9.6, pp. 25–28](../papers/bsq_6_ballistic_transport.pdf#page=25) · [source](../tex/bsq_6_ballistic_transport.tex) · [check](../python/check_current_rates.py)

**Update #335, 28 December.** [Theorems 9.8–9.9 and Corollary 9.10](../papers/bsq_6_ballistic_transport.pdf#page=27) now use the center of the spectral interval to obtain constant 2 in both settings. The norm of the time mean diverges uniformly. For each phase and prescribed sequence of growing windows the mean squared remainder has infinite limsup on a residual set of states. The older numbering and weaker estimate below are historical.

## Claim and scope

Within the class of two-sided reflectionless Jacobi matrices with homogeneous spectrum, the averaged current converges in operator norm with error $O(1/t)$ exactly when there are finitely many gaps. [Theorem 9.4](review-finite-gap-velocity.md) gives sufficiency. Necessity uses a spectral projection on a small piece isolated by gaps. Only one such piece at a time is needed.

For the negative direction the draft assumes [9.5](homogeneous-transport.md), including pure absolute continuity at **every** phase. Write $U_t=e^{-itJ}$, $A=i[J,X]$, and $Y(t)=\int_0^t U_r^* A U_r\,dr-t\mathcal V$. The norm argument itself needs uniform smallness of the local masses and commutation of the candidate velocity with spectral projections. The phase integral also uses covariance. The category argument uses strong continuity in phase. A reader can check these implications before tackling the existence proof for $\mathcal V$.

The distinction matters for publication. Even with infinitely many gaps the strong limit in 9.5 still holds. The lower bound leaves slower operator-norm convergence open. Cantor spectrum gives a second result for the single initial state $\delta_0$. Its mean squared remainder diverges after phase averaging and has infinite limsup on a dense $G_\delta$. A residual set can have measure zero. Neither statement implies almost-sure divergence.

## Where to challenge the proof

1. **Local mass and position.** For a clopen spectral piece $I$ between gap cuts let $P=\mathbf1_I(J)$ and $\alpha$ be the maximum over phases of its mass at site zero. Covariance bounds every site by $\alpha$. If the diameters go to zero but the maxima stay positive, pass to converging phases and energies. A continuous test supported in each fixed neighbourhood forces an atom. This step uses compactness and atomlessness at the limiting phase.
2. **The unbounded operator.** A smooth cutoff on a fixed piece gives bounded $[X,P]$ by Fourier inversion. Then $C=(1-P)XP$ extends boundedly, and $X-C-C^*$ on $D(X)$ has compact resolvent and reduces $P$. Take a unit eigenvector on that summand. Its probability mass at each site is at most $\alpha$. Spreading onto unit cells costs exactly $1/12$ in second moment about any center. Filling a centered interval at density $\alpha$ gives the lower bound $b(I)=(\alpha^{-2}-1)/12$ for the original variance. Thus $\|C\|^2\ge b(I)$. Separately, use the normalized $P\delta_0$ about zero to get the diagonal estimate for $[X,P]$.
3. **Time window.** With separation $\Delta$ from the rest of the spectrum, the off-diagonal block of $Y$ is $U_t^* C U_t-C$. Solve the Sylvester equation on the upper and lower complements separately. The endpoint terms over $[s,s+T]$ cost at most $2/(T\Delta)$ per block. Orthogonal ranges give
   $$
   \langle\|Y(t)\|\rangle_{s,T}\ge (1-2\sqrt2/(T\Delta))_+\sqrt{b(I)}.
   $$
   Fix the cut before taking the time limit. Shrinking pieces need not have any uniform gap size.
4. **Trace per site.** For a fixed nonzero clopen piece $Q$, partition it by further gap cuts with projections $P_i$. Use $\Delta$ for the minimum distance of each piece to its complement in the **full** spectrum. The squared trace norms of upper and lower blocks add exactly. Expanding the squared difference above gives a factor two, canceled by $\|[X,P_i]\|_{2,\tau}^2=2\|(1-P_i)XP_i\|_{2,\tau}^2$. Thus
   $$
   \langle\|Y(t)Q\|_{2,\tau}^2\rangle_{s,T}
   \ge (1-2/(T\Delta))_+\,\tau(Q)\min_i b(I_i).
   $$
   Here $\tau(Q)>0$ by covariance and nonvanishing of the projection. Cantor spectrum lets **all** the piece diameters go to zero. The result for each fixed $Q$ is essential in the next step.
5. **From two sites to the hull.** A common bound for all $T\ge1$ on a nonempty open set would give bounds at sites $0,d$ on a smaller open set by a return. The Jacobi recurrence expresses $\delta_d=p(J)\delta_1+q(J)\delta_0$. At one phase pick a fixed spectral piece $Q$ missing the finitely many zeros of $p$. Shrink the open set so a single smooth cutoff divided by $p$ has uniformly bounded derivatives. The commutator of $Y(t)$ with that multiplier is bounded independently of time. Recover the bounds on $Q\delta_1$ and then each fixed $Q\delta_j$. Only finitely many $j$ are needed by compactness and minimality. This contradicts step 4 for this $Q$. Check that Baire is applied to the closed sets of **common** bounds and that bounded windows cannot cause infinite limsup.

## Evidence and priority

The exact test includes the free case, equality for uniform masses on consecutive sites, and the alternating potential $\pm h$ where the squared off-diagonal projection derivative is $h^2\sin^2 k/(h^2+4\cos^2 k)^2$. A 31-site Jacobi box tests the compression, the constants for three starting times, and the two-site recovery. At coupling 0.83 and phase 0.137 the periodic almost Mathieu examples give the following Bloch quadratures.

| Frequency | Sum of squared projection derivatives per site | Lower bound from site masses |
|---|---:|---:|
| 2/5 | 3.4117 | 0.2044 |
| 5/8 | 14.3839 | 0.4883 |
| 8/13 | 42.0063 | 0.8790 |

Central differences at two angles per period agreed with the divided current to within $4\cdot10^{-9}$ after normalization. The finite tests cannot establish divergence or its phase quantifiers. See [sources and limitations](literature.md). Check priority in the literature on ballistic remainders, current correlations, localization length and the spread of spectral projections. No priority claim.
