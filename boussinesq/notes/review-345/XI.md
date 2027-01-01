# XI · A zero–one law for least integer periods

[Theorem 3.3](../../tex/bsq_11_prescribed_multiplicity.tex#L290) · [Least-period equivalence](../primitive-periods.md) · [Previous subsequence estimate](../review-341/XI.md)

Work in any local submersion chart of the period map with the allowed endpoints fixed, including the reflected family when applicable. Let $d\ge2$ be the rank of the allowed period space in its saturated lattice, and $v=\Pi/(2\pi)$ in lattice coordinates. Keep the covering type and the Baker–Akhiezer construction fixed. Let $\Delta_n$ be the infimum of endpoint displacements within the chart giving **least positive period exactly $n$**. For each fixed nonincreasing positive $\psi(n)\to0$, for almost every starting configuration,
\[
 \liminf_{n\to\infty}\frac{n\Delta_n}{\psi(n)}
 =\begin{cases}
 0&\sum_n\psi(n)^d=\infty,\\
 +\infty&\sum_n\psi(n)^d<\infty .
 \end{cases}
\]
In particular the scale $n^{-1-1/d}(\log n)^{-1/d}$ is attained along a subsequence with an arbitrarily small prefactor. Replacing the logarithmic exponent by $-(1+\epsilon)/d$ fails even with an arbitrary fixed prefactor. This refines the earlier exponent result for ordinary periods. For $d=1$ the least periods remain locally bounded by [#261](../primitive-periods.md).

**Reduction.** By #261 the condition for least period $n$ is that $nv'$ be an integer vector with coordinate gcd one. Local Lipschitz continuity and a local right inverse compare small endpoint displacements in both directions with $\|nv-p\|_\infty/n$ for such vectors. Local coordinates and Fubini transfer null sets in $v$ to endpoint null sets. Thus prove the assertion in $\mathbb R^d$ with primitive numerators. The convergence half follows by volume and summing tails, even without primitivity. Apply the argument to countably many constant multiples of the gauge.

**Unrestricted visits.** Put $\delta_n=c\psi(n)$, ignoring initial terms so $\delta_n<1/4$. In the unit cube let $A_n$ denote $\|nv\|_{\mathbb R^d/\mathbb Z^d,\infty}<\delta_n$. Its expected count through $N$ is $S_N=\sum(2\delta_n)^d$. Suppose this diverges. The count divided by $S_N$ converges to one in $L^2$.

Indeed for $m<n$, $g=\gcd(m,n)$, the one-coordinate intersection length differs from $4\delta_m\delta_n$ by at most $C g\delta_n/n$. To see this, convolve the two interval indicators of radii $\delta_m/m,\delta_n/n$ on the circle. The differences of the centers form the grid of size $mn/g$ with multiplicity $g$. Its Riemann sum differs from the integral by at most total variation divided by grid size. That variation is at most four times the smaller radius. Multiplying back gives the bound. Taking the $d$th power, the sum of the absolute covariance errors is $o(S_N^2)$. In detail put $a=4\delta_m\delta_n$, $b=Cg\delta_n/n$. Then $\sum a^d=O(S_N^2)$, and
\[
 \sum_{m<n\le N} b^d\le C_d\sum_{n\le N}\delta_n^d
 \sum_{l\mid n}l^{1-d}=O_d(S_N).
\]
Group by $l=n/g$ with at most $l$ choices of $m$. The divisor sum has bounded averages since $\sum_l l^{-d}<\infty$, and the weights decrease, so partial summation gives the last bound. Hölder bounds each mixed term of degree $j\ge1$ in $b$ by $O(S_N^{2-j/d})$. The diagonal variance is $O(S_N)$. This proves the assertion.

**Primitive visits.** Work on a bounded box away from $v=0$. For a fixed positive integer $l$ the count with all numerator coordinates divisible by $l$, divided by $S_N$, converges in local $L^2$ to $l^{-d}$. Apply the preceding result at $v/l$ with radii $\delta_n/l$ and cover the scaled box by unit cubes. Thus excluding divisibility by each prime up to $M$ gives convergence to $\prod_{p\le M}(1-p^{-d})$ by finite inclusion–exclusion.

For the remaining primes use the union bound even over all integers $l>M$. For nonzero numerator $p$ in the enlarged box $l\le Cn$ if $l$ divides every coordinate. There are $O((n/l)^d)$ such choices, each with box volume $(2\delta_n/n)^d$. The finitely many possible zero numerators on a box separated from zero contribute $o(S_N)$. Consequently the normalized discarded count has limiting upper $L^1$ norm at most $C\sum_{l>M}l^{-d}$. Send $M$ to infinity. The primitive count divided by $S_N$ converges locally in $L^1$ to the strictly positive product $\prod_p(1-p^{-d})$. An almost everywhere converging subsequence gives infinitely many visits. Countably many boxes and $c=1,1/2,\ldots$ finish the proof.

The metric counting argument is included to clarify the quantifiers. Primitive simultaneous approximation is a classical subject. No claim of novelty in Diophantine approximation is made. The application uses the numerator gcd alone, which differs from requiring that the numerator together with the denominator be coprime.

### Strengthening to an almost-sure count

In period coordinates the number of primitive visits up to $N$ is actually
\[
 \left(\prod_p(1-p^{-d})+o(1)\right)\sum_{n\le N}(2c\psi(n))^d
\]
almost surely in the divergent case. This precise constant is for the sup norm in lattice coordinates. A general endpoint norm has a different local geometry.

For the proof omit enough initial denominators on each fixed box to exclude zero numerators. The variance calculation above gives unrestricted $L^1$ error $O(S^{1-1/(2d)})$ on a unit cube when $S=S_N\ge1$. For $l\le M=\lfloor S^{1/(6d)}\rfloor$, rescaling $v/l$ and integrating over covering unit cubes therefore bounds the local $L^1$ error of the count divisible by $l$ by
\[
 O\big(l^d(S/l^d)^{1-1/(2d)}\big)=O\big(l^{1/2}S^{1-1/(2d)}\big).
\]
Now use the finite identity $\mathbf1_{\gcd(p)=1}=\sum_{l\mid\gcd(p)}\mu(l)$ for each nonzero numerator, with $\mu$ the Möbius function. Truncating at $M$ costs $O(S M^{1-d})$ in local $L^1$ by the same tail estimate, including truncation of the constant. After division by $S$, summation gives total error $O(S^{-1/(6d)})$. Choose first crossing times of $S_N\ge j^{12d}$. The normalized errors are summable in local $L^1$ there and converge to zero almost everywhere. The ratios of consecutive crossing levels tend to one since the increments of $S_N$ are bounded. Monotonicity of the primitive count gives the result for all $N$. This proof may replace the finite-prime argument when the count is wanted.
