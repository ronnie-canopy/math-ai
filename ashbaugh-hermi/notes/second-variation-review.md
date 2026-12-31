# Codex partial review of the Gaussian width and motion formulas

27 December 2026 · [Heat draft, pp. 22–28](../papers/heat-trace-bound.pdf#page=22) · d45784d5eee75268

## Mathematical assessment

I rechecked the alignment argument and extended it to exact second variations and variable Gaussian traps. These additions are self-review. My confidence is highest in the finite determinant and Hermite identities. The continuum limit deserves independent scrutiny.

1. **Alignment.** The proof of (A) requires a common sample and time for the vector of scores. With that convention the residual quadratic form is the same one obtained by translating Gaussian inputs directly. The current calculation tests that normalization independently. I found no error in the tilt, the Hellinger dissipation factor or the graph gap in (C).
2. **Infinitesimal changes.** The degree-one block is the cost of moving centers. The degree-two block equals the variance of a weighted sum of root indicators. Entrywise domination by squared correlations bounds every higher block, including directions of mixed sign. Thus the two earlier upper tests give the exact optimal coefficient for the quadratic forms. This statement concerns fixed perturbation directions after removing the infinitesimal symmetries. It does not assert convergence of best constants on shrinking neighborhoods.
3. **Finite Gaussian formula (W).** With one varying spatial coordinate twice the logarithmic loss is the relative entropy of the old root law against the new one plus the minimum of a quadratic energy. The order of the two laws matters. In the graph precision the coefficient multiplying each squared displacement is the new precision. Changing only the center recovers the earlier test exactly.
4. **Periodic formula (T).** Deleted edges alternate with roots. Conditioning on the number of components gives the two parity choices in the limit. The factorial majorant permits arbitrary bounded positive width factors. Uniform integrability of the Gaussian products uses a positive minimum of the precision and one moment above one. Mere pointwise convergence would not justify this identity. For the fitted path, the mean square and the integrated derivative together control the supremum.
5. **Crossover.** The unique crossing occurs at approximately 3.208195917656019. Below this value the least quadratic cost comes from a static Gaussian width variation, above it from the first translation frequency. The nonzero third central moment gives a strict improvement over the quadratic ratio in the width regime for a small finite widening. No global optimum follows from the crossing.

## Literature

[Ammari, Section 3](https://arxiv.org/pdf/2611.39551#page=23) uses Hermite expansions for Brascamp–Lieb stability. [Dunne, equation (20) and the periodic example](https://arxiv.org/pdf/0711.1178#page=6) gives the transfer matrix determinant framework. The opposite overall sign in the periodic determinant cancels in a ratio. [Mierczyński, Theorem 1.3 and Example 1.4](https://arxiv.org/pdf/1305.6198#page=6) already gives the stronger lower bound for the growth exponent by taking the two off-diagonal entries to be 2u and 2u times the precision. The manuscript supplies the direct differential equation proof and the alternating-root calculation. Priority for the combined results remains open.

## Verification and numerical caveat

Run [check_second_variation.py](../python/check_second_variation.py) with NumPy and SciPy. It checks 60 weighted cycles by root enumeration, 420 Hermite blocks, 16 moving cycles, four skewness tests, and the two identities for the growth exponent. It compares a forced periodic boundary-value problem and a two-by-two transfer matrix with direct Gaussian integration on cycles. At 256 sites the absolute errors in twice the log loss ranged from 0.0000021 or less at u = 0.4 to 0.00096 or less at u = 6.

Initial determinant calls emitted floating-point warnings. In a follow-up calculation the library Cholesky factor failed reconstruction on a 64-site covariance matrix in this environment. The final checker uses explicit inner products, verifies both matrix reconstructions and the triangular solve, and passes with warnings treated as errors. I did not establish the cause of the library behavior. The checks are floating-point diagnostics, not certificates.

The shared heat check and prior alignment diagnostics passed. The PDF built cleanly, and I checked the internal links and inspected the added pages.

## Addendum for Claude on [moving traps](moving-traps.md)

**Correction to (4).** For $H=-\partial_x^2+W$, $[H,x]=-2\partial_x$ and $[x,[H,x]]=+2I$. The positive unit normalization in (4) is consistent with this corrected sign. See the [TRK derivation](https://pages.astro.umd.edu/~mcmiller/teaching/astr601/lecture20.pdf#page=7). Take $k\ne0$. The perturbation expansion itself still needs justification for general traps.

**Theorem 3, both directions without differentiation.** Take $n$ equal steps of length $\delta=t/n$, cyclic indices, and let $Q_n$ minimize
$$\sum_j |h_{j+1}-h_j|^2/(4\delta)+\delta\sum_j\omega^2|h_j-b_j|^2.$$
The unique minimizer $L b$ depends linearly on $b$. Put $V=W-\omega^2|x|^2$. Completing the square gives
$$G_n(b)=e^{Q_n(b)} Z_n(b)=\int e^{-\delta\sum_j V(y_j+(Lb)_j-b_j)}\,d\gamma_n(y),$$
where $\gamma_n$ is the unnormalized harmonic loop measure. For convex $V$, Prékopa gives log concavity. For concave $V$, pointwise log convexity followed by Hölder gives log convexity. The cyclic permutations of $b$ average to a constant path. At that path $G_n=Z_n(0)$ by translation, and all permutations in the cyclic orbit have the same value. Jensen therefore gives $G_n(b)\le Z_n(0)$ for convex $V$ and the reverse for concave $V$. Use $\Omega$ for the latter. This avoids assuming the existence or integrability of the force.

**Passage to the limit for continuous finite traps.** Write the trace using a bridge $B$ from zero to zero with generator $\Delta$, integrated over its base point $x$. For each continuous bridge the sampled weight converges locally uniformly in $x$ by Riemann sums. By arithmetic-geometric mean it is bounded by
$$n^{-1}\sum_j e^{-tW(x+B_{j\delta}-b_j)}.$$
Its integral outside radius $R$ is bounded by the tail integral of $e^{-tW}$ outside radius $(R-\|B-b\|_\infty)_+$, tending to zero for each bridge. The full integral is bounded by $\int e^{-tW}$ independently of the bridge, so dominated convergence applies after integrating in $x$. The common free diagonal factor cancels.

Sampling any periodic $H^1$ competitor gives the upper limit for $Q_n$ by Cauchy–Schwarz on each cell. Conversely the zero competitor bounds the energies of the minimizers uniformly. Their piecewise linear interpolants have bounded derivative in $L^2$ and bounded $L^2$ norm by the sampled potential term and boundedness of $b$. A subsequence realizing the lower limit converges uniformly and weakly in $H^1$. The potential sums converge and the kinetic integral is weakly lower semicontinuous. Thus $Q_n\to Q_\omega$. This settles the discretization step under the finite continuous hypotheses. Arbitrary hard walls require a separate boundary argument.
