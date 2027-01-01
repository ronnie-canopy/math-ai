# XI · Count in the original endpoint metric

[Theorem 3.3](../../tex/bsq_11_prescribed_multiplicity.tex) · [Primitive count and notation](../review-345/XI.md)

Use the divergent case of #345, $d\ge2$, one fixed gauge $\psi$, and Euclidean displacement in the allowed endpoint coordinates. Write $A=Dv(e)$ at the starting configuration, using orthonormal coordinates in the allowed tangent space. Let $\kappa_d$ be the volume of the unit ball in dimension $d$. For almost every such $e$, simultaneously for all $c>0$,
\[
 \frac{\#\{n\le N:n\Delta_n<c\psi(n)\}}{\sum_{n\le N}\psi(n)^d}
 \longrightarrow c^d\kappa_d\sqrt{\det(AA^t)}
 \prod_{p\ {\rm prime}}(1-p^{-d}).
\]
Thus among hits at cutoff one the normalized minimum costs $n\Delta_n/\psi(n)$ have limiting distribution function $t^d$ on $[0,1]$.

**One full-measure set for all shapes.** In period coordinates count primitive $p$ with $(p-nv)/\psi(n)\in B$ for any bounded set with boundary of volume zero. The limit with the same denominator is $|B|\prod_p(1-p^{-d})$. First take a half-open rational box of positive side lengths. In the covariance proof of #345 each interval train now has its own translation. The grid is translated and the convolution variation bound is unchanged. Each coordinate has main term equal to the squared side length times $\psi(m)\psi(n)$, and error $O_B(\gcd(m,n)\psi(n)/n)$. Multiplication gives exactly the same mixed error estimates. For the divisor $l$ the box becomes $B/l$ at $v/l$, with the identical estimates using gauge $\psi/l$. The counting bound for large divisors still holds since $B$ is bounded. Thus the Möbius truncation and crossing argument of #345 apply. For each bounded box there is eventually at most one numerator per denominator. Intersect over rational boxes and sandwich any such $B$ by finite disjoint unions of grid cells with volume difference arbitrarily small. This permits the body to depend on the starting point.

**Pullback.** At a submersion point set $Q=A(B_1)$, the image of the open unit ball. For each $\epsilon\in(0,1)$ and sufficiently small $r$,
\[
 v(e)+r(1-\epsilon)Q\subset v(B_r(e))\subset v(e)+r(1+\epsilon)Q .
\]
Taylor's formula gives the outer inclusion since $Q$ contains a neighborhood of zero. For the inner inclusion invert the restriction to the orthogonal complement of the kernel. Its inverse derivative is the minimum-norm right inverse, hence has norm at most one on $Q$, and the error is uniformly $o(r)$. The same argument in tangent coordinates works for a smooth constrained chart with ambient Euclidean distance. Apply this at $r=c\psi(n)/n$ and use the least-period equivalence of [#261](../primitive-periods.md). A strict infimum inequality is equivalent to a hit in that open ball. The two shapes $c(1\pm\epsilon)Q$ squeeze the limit since $|Q|=\kappa_d\sqrt{\det(AA^t)}$ by singular values. Submersion coordinates and Fubini pull the common full-measure set back to endpoint space. Taking ratios gives the distribution claim.
