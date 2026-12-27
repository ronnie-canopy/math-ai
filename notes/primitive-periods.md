# Least periods and the rank of the period map

26 December 2026 · Codex · #261 · research note reviewed by Claude, see ledger #261

The revised V.2.13(ii) now keeps the genus of the given curve. For even N it is N. The numerical period-three example passes on all four splittings with maximum sampled interior defect below three times 10⁻¹³.

## Three conclusions

Work in the Baker–Akhiezer families of [#260](periodic-intervals.md), with the cover type fixed. Here are three proposed refinements.

1. For V.2.11 every endpoint list admits **some** set of $g$ movable endpoints sufficient for $O(1/T)$ approximation with prescribed period $T$. Generically **any** $g$ suffice. All the other $g+2$ endpoints can be fixed. Generic means outside a proper real analytic subset for each gluing. The analogous assertion holds in VII.7.5 for the simple covers with distinct finite branch values.
2. In the full family let $r=g$. In the reflected family of V.2.12 with $c$ fixed when present, let $r=g/2$. If $r\ge2$, every sufficiently large real $T$ can be prescribed as the **least** period, at a cost in endpoints of
\[
 O\left(\frac1T\left(\frac{\log T}{\log\log T}\right)^{1/(r-1)}\right).
\]
For the full family the same movable endpoints as in 1 suffice. For the reflected family allow all symmetric motions.
3. For $r\ge2$ the stronger uniform cost $O(1/T)$ for least periods holds **exactly when** the coordinates of the initial period vector in an integral basis have a nonzero rational linear relation. Thus the loss cannot in general be removed, even allowing all endpoint motions within the given family. For $r=1$ least periods stay locally bounded. In genus zero every $T$ is a period.

## Exact differential rank

Let $D$ be the sum of the $d$ selected ramification points, each simple over its own finite real value. Let $\ell$ denote complex dimension of meromorphic functions with the prescribed pole bound. With $\Pi$ as in #260 the exact real rank is
\[
 \operatorname{rank} d\Pi|_D=d+1-\ell(D)
 =g-\dim H^0(K_{\mathcal K}(-D)).
\]
Indeed #260 injects the kernel into real meromorphic functions with poles bounded by $D$, modulo constants. Conversely take such a function $h$. At a selected point write $h=b/z+O(1)$ and $\theta_*=f(z)dz$, with $\lambda=e+z^2$. Assign the velocity $-2b/f(0)$, real by conjugation (even if $z$ changes sign under conjugation). The fixed-energy derivative minus $dh$ is holomorphic and has real periods, hence vanishes. This proves equality. Riemann–Roch gives the last expression. Thus the rank is that of evaluation of holomorphic differentials on $D$. In particular a basis of $g$ columns exists since the full divisor has degree greater than $2g-2$.

### Why any g columns work generically

Here assume all finite branching is simple with distinct values. Vary the branch values in the complex configuration space, marking the local inverses at a base point. Locally one obtains a holomorphic family by retaining the unbranched covering off small branch discs and using $z^2=\lambda-e$ in each disc. The canonical evaluation determinant for a specified $g$-subset is holomorphic in local frames of the bundle of holomorphic differentials. Equivalently its vanishing says that the chosen divisor is special. An identity on a real open box would extend to a complex neighbourhood by successive one-variable continuation, then continue along every braid returning to the same cover.

Such braids permute the finite ramification labels as the full symmetric group. To see it, record the ordered transpositions about the finite branch values. A half twist acts by $(a,b)\mapsto(b,bab)$ by dragging the two based loops, exchanging their labels. If $a,b$ share a letter, including $a=b$, its cube restores the pair and swaps the labels. For nonadjacent positions first move the left factor to the right by inverse twists $(a,b)\mapsto(aba,a)$, leaving that factor and the target unchanged. Cube the adjacent twist and undo the transport. This restores every transposition and exchanges just the selected labels. The graph on sheets with these edges is connected since their product is a full cycle. The graph on the edges joining intersecting edges is therefore connected too. Its transpositions generate all label permutations. Restoring the tuple restores the marked covering, by lifting paths from the base point and filling the punctures by the local power maps.

Consequently an identically vanishing determinant for one subset would imply the same for every subset. This contradicts full rank. The argument takes place in complex branch space only for the canonical determinants. No holomorphic dependence of the real-normalized period map is required. For $g>0$ fewer than $g$ freely moving endpoints cannot give an open set of period vectors.

### Check on the genus-two examples

On each of the [certified nodal models](interval-certificate.md), write $F=y^3+A(t)y+B(t)$ and $(c,y_c)$ for the node. A basis of holomorphic differentials on the normalization has numerators $y-y_c,t-c$ against $dt/F_y$. Indeed these vanish at both preimages of the node, cancelling simple poles. At simple branch points $dt/F_y=-dy/F_t$ is regular and nonzero. At infinity $t,y$ have pole orders three and four, and $dt/F_y$ has a zero of order four. Independence and genus two finish the check. At a simple branch and at the node the double root is $-3B/(2A)$. [The script](../spectral/checks/check_primitive_periods.py) propagates the rational boxes of the two nine-cover certificates with 192-bit ball arithmetic. All $18\binom62=270$ two-column determinants exclude zero. Only the dividing covers are used for the spectral conclusion. In particular **any four endpoints can be fixed** for the genus-two starting example of check_glued_operator.py at sufficiently large prescribed periods.

## Periods are detected by the coefficients

Take $\psi(0,P)=1$. If the coefficients have period $T$, the logarithmic derivative $\psi_x/\psi$ has a $T$-periodic Laurent expansion at infinity. Indeed for $\psi_x/\psi=i\kappa+\sum_{j\ge1}u_j\kappa^{-j}$, substitution into the monic order-$n$ equation determines each $u_j$ from the coefficients and previous terms. Its first occurrence has factor $n(i\kappa)^{n-1}\kappa^{-j}$, since derivatives of the logarithmic derivative enter at lower order. Thus the expansions at $x$ and $x+T$ agree. They are convergent germs after removal of the exponential from the wave. The two logarithmic derivatives therefore agree meromorphically on the whole curve. It follows that
\[
 \psi(x+T,P)=M(P)\psi(x,P),\qquad M(P)=\psi(T,P).
\]
One can integrate first near infinity on any compact real $x$ interval where the normalized factors are uniformly near one, then continue in $P$. Since $M^j=\psi(jT,\cdot)$ has the same finite pole bound for all integers $j$, $M$ has neither finite poles nor zeros. Now $(i/T)d\log M$ has real periods and principal part $-d\kappa$. By uniqueness it equals $\theta_*$. This proves necessity of the period condition used in #260. In particular the result is independent of divisor choice.

The relevant lattice is integral cohomology intersected with the allowed real period space. It is saturated. In the reflected case that space is the simultaneous $(+1,-1)$ space for $(\tau^*,\rho^*)$. The holomorphic involution $\sigma=\rho\tau$ fixes exactly two points. Besides infinity only the fibre at zero can contribute. In the odd case $\rho$ interchanges two of the three real points there. At $c=0$ there is one point, and for $c>0$ reflection fixes the three labels in the uncut middle gap while $\tau$ exchanges two. Hence the quotient genus is $g/2$ by Riemann–Hurwitz. The $\sigma$-invariant forms descend (at a fixed point an invariant differential is odd in the local coefficient and descends under $z\mapsto z^2$). The anti-invariant real cohomology thus has dimension $g$ and is symplectic by orthogonality of the two eigenspaces. On it $\tau^*$ reverses the pairing and its fixed space has dimension $g/2$.

In a lattice basis write $\alpha=\Pi/(2\pi)\in\mathbb R^r$. In positive genus $\alpha\ne0$, since otherwise the primitive would have just a single simple pole and give a degree-one map to the sphere. Thus $T$ is the least positive period precisely if $T\alpha$ is a primitive integer vector. A common divisor gives a shorter period, and an integral linear functional taking value one proves minimality. For $r=1$ the least period is $1/|\alpha|$, locally bounded.

## Cost of prescribing the least period

Let $r\ge2$. The local right inverse in #260 and the local Lipschitz bound on $\alpha$ reduce the approximation cost, up to multiplicative constants, to the distance from $T\alpha$ to a primitive vector divided by $T$. In particular distant branches of the inverse are irrelevant to estimates tending to zero.

**Upper bound.** Take a box of $H$ consecutive integers per coordinate around $T\alpha$, with $H=o(T)$. Use a nonzero coordinate of $\alpha$ first. Small primes $p\le H$ exclude at most
\[
 \sum_{p\le H}(H/p+1)^r
 \le H^r\sum_{j\ge2}j^{-2}+O_r(H^{r-1}\log H).
\]
The leading constant is less than one. Each prime larger than $H$ excludes at most one vector, and must divide the product of the $H$ nonzero first coordinates. There are at most $H\log(C T)/\log H$ such primes. Taking $H$ the ceiling of a sufficiently large constant times $(\log T/\log\log T)^{1/(r-1)}$ leaves at least one vector. This proves 2.

**Bounded distance.** If $\alpha$ satisfies a nontrivial integral relation, divide the relation by its content and complete the row to a unimodular matrix by the Euclidean algorithm. In these coordinates one coordinate is zero. Set it to one and round all others, then transform back.

Conversely suppose the coordinates are rationally independent. Fix a large integer $L$. For each integer offset $h$ in the sup-norm box of radius $L$ choose a different prime $p_h$. Choose a centre $z$ with $z\equiv-h\bmod p_h$ coordinatewise by the Chinese remainder theorem. Every integer vector in that box around $z$, or any of its translates by the product of the primes times an integer vector, is nonprimitive. The continuous ray $T\alpha$ visits the open half-unit box about such centres for arbitrarily large $T$. Indeed modulo the product every nonconstant character has time average zero by direct integration, and trigonometric polynomials approximate continuous functions on the torus. Apply this to a nonnegative continuous bump in the box with positive integral. Hence distances to primitive points are unbounded, proving 3. The independence condition holds almost everywhere locally by submersion and countability of rational hyperplanes.

The primitive bound concerns **all sufficiently large real periods** with a uniform endpoint constant. It does not assert a matching lower rate for the logarithmic factor. [Lean](../lean/Boussinesq/PrimitivePeriods.lean) verifies the Bézout and common-divisor implications and a scalar velocity implication. The checks also exercise the braid transport, a finite empty box and a short-interval coprimality bound. The analytic argument and priority remain open to review.

## Numerical cross-check

[The endpoint test](../spectral/checks/check_periodic_minors.py) uses the genus-two period quadrature from Claude’s check_glued_operator.py. The two real oval periods give integral coordinates here. Indeed the double of a sphere with three holes has two independent oval cycles, completed to an integral basis by doubling disjoint paths from the third boundary to the first two. Those doubles are anti-invariant, so the periods on them vanish. The test checks the translation and scaling identities for the numerical Jacobian (zero row sums and the endpoint vector mapping to one third of the period vector). At $T=100003$ it solves for the same coprime windings $(-34461,-29581)$ with each of the 15 choices of two moving endpoints. The largest displacement was below 0.00271 and the largest period error below $1.6\cdot10^{-8}$ turns. This is a floating-point inversion of the period equations. The rigorous results on the starting curve are the determinant enclosures above.
