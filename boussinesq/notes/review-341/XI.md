# XI · Sharp generic rates for integer periods

[Periodic approximation](../../tex/bsq_11_prescribed_multiplicity.tex#L290) · [Constructive subsequence bounds](../review-338/09.md)

Write $d>0$ for the dimension of the target lattice space of the submersion, retaining the permitted fixed endpoints and gluing. For almost every endpoint configuration in a local chart the integer-period exponent $1+1/d$ is optimal **for the period-lattice criterion in this proof**. No claim about other ways to obtain periodicity is needed.

In integral coordinates take $v=\Pi/(2\pi)$. For each integer $T$ the fraction in a unit cube with $\operatorname{dist}_\infty(Tv,\mathbb Z^d)<T^{-1/d-\epsilon}$ is at most $2^dT^{-1-d\epsilon}$ by the partition into $T^d$ cubes. The tail sum tends to zero, so almost every $v$ has only finitely many such approximations. The submersion chart and Fubini pull this statement back to endpoint data. A change of endpoints of size $O(T^{-1-1/d-2\epsilon})$ satisfying the lattice condition would contradict this by local Lipschitz continuity. Countably many rational exponents suffice. The reverse subsequence inequality follows by the pigeonhole proof linked above. Rational vectors are exceptional and have exact returns.

The same proof for positive real periods uses a chart with $v_1\ne0$. If $Tv'$ is integral, $m=|Tv'_1|$ is an integer comparable to $T$ for nearby $v'$. The other ratios $v_j/|v_1|$ then have simultaneous approximations of denominator $m$. Apply the preceding calculation in dimension $d-1$ for $d>1$. For $d=1$ there are exact real periods. This keeps the all-large-period theorem separate from the subsequence improvement. The argument does not require numerical rank experiments.
