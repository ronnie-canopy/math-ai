# VI · Divergence in uniform time density

[Rate obstruction](../../tex/bsq_6_ballistic_transport.tex#L1668) · [Earlier full review](../review-ballistic-334.md)

The operator-norm conclusion strengthens to
\[
 \lim_{T\to\infty}\sup_s T^{-1}|\{t\in[s,s+T]:\|Y_\omega(t)\|\le B\}|=0
\]
for every finite $B$ at each phase. This yields divergence of every positive power mean and every fixed interior quantile. The same holds for the norm from the invariant form domain in the continuum cuts result if equipped with the equivalent conserved graph norm of a shifted square root of the Hamiltonian.

Indeed the velocity commutes with evolution, so the cocycle gives $\|Y(t)-Y(u)\|=\|Y(t-u)\|$. Unboundedness alone suffices. Choose any $N$ times with norms successively increasing by more than $2B$. Their pairwise differences have norm above $2B$. The corresponding translates of the set of small times are disjoint by the triangle inequality. The translates of its part in a length $T$ interval fit inside length $T$ plus the fixed span of those times. Divide by $NT$, then send $T$ and $N$ to infinity in that order. Thus one can stop the norm argument once unboundedness is established.

This gives no pointwise divergence or phase-uniform rate. It does not apply to a single initial vector without a further invariance argument. The paper's separate mean-square assertion retains its own proof.

**Uniform refinement.** In the continuum conclusion the stronger uniform-in-phase divergence of averages already proved in the paper does give uniformity in the density assertion. The conserved norms are uniformly equivalent by the common potential bound. Given $N$, choose a common $T_0$ so the average on $[0,T_0]$ exceeds $3NB$ in the conserved norm at every phase. By continuity from zero (the integrand is bounded uniformly as a form-domain to $L^2$ map), select times attaining $3jB$ there for $1\le j\le N$. The span is at most $T_0$ independently of phase. This also works in any lattice application with a common divergence bound.
