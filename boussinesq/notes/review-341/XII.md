# XII · Exact exponential growth of the gap coefficients

[Gap Taylor theorem](../../tex/bsq_12_cells_zero_energy.tex#L1513) · [Initial radius argument](../review-338/10.md)

Assume $S\ge\delta>0$. There is a deterministic $0<L<\infty$ with
\[
 \lim_{j\to\infty} C_j^{1/j}=L,\qquad
 \lim_{j\to\infty} (K^{j+1}(0,0))^{1/j}=L\quad\text{almost surely}.
\]
Thus even and odd subsequences have a common rate. This also gives the imaginary-axis obstruction in the earlier note.

Write $A_n(x)=K^n(x,x)$ in one sample. The identity
\[
 G(x,t)^2/(G(x)G(t))=\exp(-|\int_x^t G(v)^{-1}dv|)
\]
follows by differentiating the log ratio of the two positive solutions with Wronskian one. The diagonal $G$ is bounded above by the gap estimate and below by the bounded logarithmic derivatives of the globally positive solutions. Thus moving either argument by distance at most one changes $K$ by a factor bounded above and below uniformly. Indeed the polynomial factor of $B$ is comparable to its argument by its positive derivative at zero and positivity elsewhere. The complementary factor is between one half and one. Switching sides of the diagonal over this distance keeps the argument bounded away from zero.

The comparison passes to the first and last arguments of every power by positivity. In the composition integral restrict the joining variable to $[x,x+1]$. This gives $A_{m+n}(x)\ge c A_m(x)A_n(x)$ with a common $c>0$. The exponential bound on the conjugated kernel gives a uniform exponential upper bound, and $A_1$ is uniformly positive. Superadditivity of $\log(c A_n)$ gives a positive finite root limit equal to $\sup_n(c A_n(x))^{1/n}$. Comparison at fixed distance by finitely many steps makes it independent of $x$. Stationarity and ergodicity make it deterministic almost surely.

In particular $A_n(0)\le L^n/c$ simultaneously almost surely. Conversely for $0<\epsilon<L$ the probability of $A_n(0)\ge(L-\epsilon)^n$ tends to one. Taking expectations gives the claimed root limit since $C_j=\mathbb E A_{j+1}(0)$. This last upper bound addresses the possible discrepancy between typical growth and growth of expectations. A samplewise limit alone would be insufficient.

For the density series set $u=-E^2$. Its nonnegative coefficients have radius $L^{-2}$. If analytic at the positive radius, monotone convergence of each derivative from below would identify all Taylor coefficients there with their termwise sums. Taylor expansion a small positive distance farther and summation by positivity would contradict the radius. Thus the density germ has singularities at both $\pm i/L$. This concerns the continued density, not the physical upper-half-plane resolvent. No conclusion for gaps with sign-changing kernels is used.
