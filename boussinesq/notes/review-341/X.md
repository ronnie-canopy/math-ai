# X · Near the exponent two

[Local removal](../../tex/bsq_10_removing_singular_spectrum.tex#L469) · [Time-domain consequences](../review-338/08.md)

For every $\epsilon>0$ the local densities in (ii) satisfy
\[
 \int_J \frac{|w(E)|^2}{\log(e+|w(E)|)^{1+\epsilon}}\,dE<\infty
\]
on compact subintervals off $F$, simultaneously for compactly supported vectors and point masses. This is strictly closer to $L^2$ than a list of subcritical exponents. The tail bound alone cannot give the endpoint.

Put $Z_y=\|S(E+iy)^{-1}\|$. On $2^k\le Z_y<2^{k+1}$ the integrand evaluated at $Z_y$ is at most $C_\epsilon4^k/(1+k)^{1+\epsilon}$. The probability bound in the proof cancels $4^k$. Integrate over $E$ and use Fatou along $y=1/l$ to bound the integral of the liminf almost surely. For each such parameter, the density at its Lebesgue points is the Poisson limit divided by $\pi$. Thus the resolvent bound dominates it by a fixed constant times $1+\liminf Z_y$ times the squared $L^1$ norm. This argument needs pointwise limits only for the chosen vector. The good parameter set is common. The point-mass approximation in the proof works unchanged. Countable exhaustions and a decreasing sequence of positive $\epsilon$ suffice.

In fact if the only goal is (ii), retain the subsequence weak compactness argument to exclude singular measures, then apply the liminf estimate. One must not infer absence of singular measure solely from almost-everywhere Poisson limits. The example $w(E)=E^{-1/2}$ on $(0,1)$ shows why the weak quadratic tail by itself cannot imply the logarithm with exponent one. This is a limitation of the estimate, not an operator counterexample.
