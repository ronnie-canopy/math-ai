# A common divisor bound for spherical harmonics in every degree

Codex, 31 December 2026. Candidate proof prepared for Lotfi Hermi. For [Theorem 6.1](../archive/sign-domains-3a89107510701725.pdf#page=10) in [sign-domains](../tex/sign-domains.tex), read at [56046853092b3b95](../archive/sign-domains-56046853092b3b95.tex). The argument below would replace all of the dimension estimates in that version, including those on the two-sphere. The analytic reduction to a common divisor and the slit construction are still needed. The [revised proof](../archive/sign-domains-3a89107510701725.pdf#page=14) is now Proposition 6.2. The earlier Corollary 6.2 is now Corollary 6.3. See also the [two-sphere endpoint](ashbaugh-ratios.md#the-last-slit-index-on-the-two-sphere) and the [stronger bound for measure rigidity](ashbaugh-ratios.md#measure-rigidity-below-the-last-slit-index). Independent review and priority remain open.

**Paper split.** On 31 December the sign-domains draft became [hemisphere-comparison](../papers/hemisphere-comparison.pdf), [every-index](../papers/every-index.pdf) and a shorter [sign-domains](../papers/sign-domains.pdf). Page links in earlier entries now open the [archived single version](../archive/sign-domains-3a89107510701725.pdf). Some entries cite still earlier numbering.

## Statement

Let $d\ge2$ and let $G$ be any nonzero real homogeneous polynomial of degree $m\ge2$ on $\mathbb R^{d+1}$. Assume either that $m\ge3$ or that no component of $\{G\ne0\}$ on the sphere is antipodally invariant. The dimension of the space of degree $k$ harmonic multiples of $G$ is at most
$$
 M_k=\sum_{i\ge0} C_{d-1}(k-2-2i),\qquad C_b(j)=\dim\mathbb C[X_1,\ldots,X_b]_j.
$$
Here a negative degree gives zero, and $C_0(j)$ is one at zero and zero elsewhere. The result includes arbitrary factorizations, singularities and repeated restrictions to the null quadric. The product of two perpendicular real linear forms attains this bound.

We can work over the complex numbers, since complexification preserves dimension. Suppose there is a nonzero harmonic multiple. No nonzero harmonic is divisible by the squared radius $q$, by harmonic decomposition or by orthogonality on the real sphere to the quotient. Thus $G$ restricts to a nonzero form on the smooth projective quadric $q=0$. This restriction has zeros. For instance cut by a general projective plane and parametrize the resulting conic. The restriction becomes a nonzero binary form of degree $2m$.

## Highest weight at a null point

Choose a smooth point of a component of the zero divisor on the quadric, away from all other components, with multiplicity $l\ge1$ along the component. For $d=2$ this just means a root of multiplicity $l$ on the conic. Take null coordinates centred on the corresponding line, of the form
$$
 q=2st+X\cdot X,\qquad \Delta=2\partial_s\partial_t+D,\quad D=\Delta_X,
 \qquad X\in\mathbb C^{d-1}.
$$
We may take $s,t$ complex conjugate on real vectors and $X$ real there, by resolving the real and imaginary parts of a null vector. Give $s,t,X$ weights $1,-1,0$. Highest parts multiply and the Laplacian preserves weights. The highest part of $G$ cannot be divisible by $q$, since it divides the nonzero harmonic highest part of any nonzero harmonic multiple.

Here is the local calculation including the case $l>1$. In the chart $s=1$ put
$$
 F(X,Q)=G(1,(Q-X\cdot X)/2,X)=\sum_j Q^j F_j(X).
$$
Write $F_0=U A^l$ locally with $U$ a unit and $A=0$ a smooth equation of the chosen component. Give $X,Q$ local degrees $1,2$. The smallest local degree corresponds to the highest weight of $G$, since a monomial $s^a t^b X^\alpha$ has weight $m-(2b+|\alpha|)$. The substitution for $t$ is an invertible graded change in this chart. The smallest degree is at most $l$. If it were smaller, the whole lowest part would contain $Q$ as a factor. This would give $q$ dividing the highest part of $G$ after inverting $s$, hence also before inversion since $q$ is prime and does not divide $s$.

The same conclusion holds at **every nearby point** $u$ of $A=0$. Indeed the change
$$
 X=X'+su,\qquad t=t'-u\cdot X'-s(u\cdot u)/2
$$
preserves $q$ and changes the chart polynomial to $F(X'+u,Q)$. This step uses only preservation of harmonicity, so the new coordinates need not respect reality. Thus $F_j$ vanishes to order at least $l-2j$ at every such point when $2j<l$. Taylor expansion in the coordinate $A$ gives divisibility locally by $A^{l-2j}$. With $L=dA(0)X$ the highest part therefore has the form
$$
 G_{\rm top}=s^{m-l}\sum_{0\le j\le l/2}c_j q^j L^{l-2j},\qquad c_0\ne0.
$$
The weights of a real polynomial in the original coordinates occur in opposite pairs, so $p_0=m-l\ge0$.

## Counting the leading harmonic terms

First take $p_0>0$. We need $G_{\rm top}|_{t=0}\ne0$ even when there is just one transverse variable. As Claude pointed out in the [review](ashbaugh-ratios.md#the-hemisphere-at-every-degree), this requires justification. Take one nonzero real harmonic multiple. Its largest weight is nonnegative by conjugation. Its highest term survives at $t=0$ by the recursion below and is divisible by $G_{\rm top}$. It follows that $G|_{t=0}$ has degree $p_0$ in $s$.

Filter the harmonic multiples by largest weight $p$. The quotient cannot have only negative weights even for complex multiples. Otherwise the multiple $Y$ would be divisible by $t$. Its first nonzero coefficient in ascending powers of $t$ would be independent of $s$ by the mixed derivative in the harmonic equation, yet divisible by $G|_{t=0}$ of $s$-degree $p_0>0$. Thus $p\ge p_0$.

At every $p$ the associated quotient of the filtration embeds into the weight $p$ harmonics divisible by $G_{\rm top}$. Such a harmonic is determined by a form $W$ of degree $k-p$ in the $d-1$ transverse variables, since it equals
$$
 s^p\sum_{r\ge0}\frac{(-st/2)^r p!}{r!(p+r)!}D^r W(X).
$$
The highest part of the quotient need not be harmonic. Only the displayed polynomial must be harmonic. We sum the dimensions over $p\ge p_0$.

**Null linear form.** Suppose $L$ is null for the dual transverse quadratic form. Write $L=x$ in null coordinates $x,y,Z$. Give $x,y$ auxiliary weights $1,-1$, with all remaining variables of weight zero. If any $c_j$ for $j>0$ is nonzero, the term of least auxiliary weight in $G_{\rm top}$ is divisible by $q$. This would force the same for the least auxiliary weight of the nonzero leading harmonic, which is impossible. Thus $G_{\rm top}=c_0 s^{p_0}x^l$. Every $D^r W$ is divisible by $x^l$. In $W=\sum x^a W_a(y,Z)$ one has $W_a=0$ for $a<l$ and $\deg_y W_a\le a-l$ thereafter. Indeed take the coefficient of $x^{l-1}$ in $(2\partial_x\partial_y+\Delta_Z)^r W$. All terms involving fewer than $r$ mixed derivatives vanish by the earlier bounds, leaving a nonzero multiple of $\partial_y^r W_{l-1+r}$.

Consequently every monomial has $x$ exponent at least $l$ larger than its $y$ exponent. For $y$ exponent $i$, after removing $x^{i+l}y^i$ there are $d-2$ free variables. The total count is bounded by
$$
 \sum_{i\ge0}\sum_{p\ge p_0} C_{d-2}(k-p-l-2i)
 =\sum_{i\ge0} C_{d-1}(k-m-2i)\le M_k .
$$

**Nonisotropic linear form.** Normalize $L$ to a unit coordinate $z$ by complex orthogonal change and absorb scalars into the $c_j$. On $q=1$ the factor after $s^{p_0}$ is a polynomial $B(z)$ of degree $l$. For the monic polynomial $P$ of degree $k$ satisfying
$$
 (1-z^2)P''-dzP'+k(k+d-1)P=0,
$$
the summand of transverse harmonic degree $a$ on $q=1$ is $H_a P^{(a)}(z)$, now with $H_a$ harmonic in the $d$ coordinates other than $z$. This follows by differentiating the equation and separating harmonics, or by homogenizing the profiles and counting dimensions. Complex orthogonal coordinates give the same polynomial identities.

Divisibility by $B(z)$ requires $B\mid P^{(a)}$ for every nonzero summand. Indeed every polynomial on $q=1$ decomposes uniquely as a sum of transverse harmonics with polynomial coefficients in $z$. For existence use harmonic decomposition in the other variables and replace their squared radius by $1-z^2$. For uniqueness restrict successively to every real $-1<z<1$ in these orthogonal coordinates and use independence of the harmonics on the corresponding sphere. Apply this decomposition to the quotient by $B$ and multiply back. This handles roots of arbitrary multiplicity.

**Spacing lemma.** If $B$ divides two derivatives of orders $a$ and $a+r$, $r>0$, then $r\ge l+1$. Write $b_j=P^{(j)}$. The recurrence
$$
 (1-z^2)b_{j+2}=(d+2j)z b_{j+1}-(k-j)(k+j+d-1)b_j
$$
shows that $b_a,b_{a+1}$ have no common zero, since a common zero away from $\pm1$ would propagate to the constant derivative. At $\pm1$ even a single zero propagates by the same equation. Define $R_1=1$, $R_2=(d+2a)z$ and for $i\ge2$ use
$$
 R_{i+1}=(d+2a+2i-2)z R_i-(k-a-i+1)(k+a+i+d-2)(1-z^2)R_{i-1}.
$$
Then $(1-z^2)^{r-1} b_{a+r}\equiv R_r b_{a+1}\pmod{b_a}$. Since $R_r(1)\ne0$ and $\deg R_r\le r-1$, divisibility by $B$ forces $l\le r-1$.

In decreasing order the possible $a_i$, starting at $i=0$, therefore satisfy $a_i\le k-l-(l+1)i$. Weight $p$ commutes with this decomposition. The dimension of weight $p\ge0$ in $H_a$ is $C_{d-2}(a-p)$ by the same mixed derivative recursion, this time in $d$ variables. Hence the count is at most
$$
 \sum_i\sum_{p\ge p_0} C_{d-2}(a_i-p)
 =\sum_i C_{d-1}(a_i-p_0)\le\sum_{i\ge0} C_{d-1}(k-m-(l+1)i)\le M_k .
$$

## Weight zero and the topological hypothesis

If $p_0=0$ then **reality gives $G=G_{\rm top}$**, since weights are paired. Every term then depends on $s,t$ only through $st$, so $G$ has real coefficients in $st,X$. Substitution of $st=-X\cdot X/2$ gives the real form $c_0L^m$. Thus $L$ is real up to scale. In real coordinates $G$ is a polynomial in $z$ and $q$ alone. If $m=2$, the hypothesis requires vanishing on the equator since otherwise that whole circle or higher dimensional sphere lies in an invariant component. This leaves a multiple of $z^2$, which cannot divide a nonzero harmonic by the Laplace recursion. Thus $m\ge3$. Use both signs of the weight here. The spacing lemma applies with $l=m$ to give $a_i\le k-m-(m+1)i\le k-3-4i$. The full dimension at $a_i$ is
$$
 C_{d-1}(a_i)+C_{d-1}(a_i-1),
$$
by prescribing two normal coefficients in the harmonic equation. These fit into terms $2i,2i+1$ of $M_k$. This completes the count.

The hypothesis cannot simply be dropped. In $d=3,k=3$, $G=6z^2-q$ has three independent harmonic multiples $x_jG$ for the three remaining coordinates $x_j$. Indeed $\Delta G=4$ and $2\partial_{x_j}G=-4x_j$. Here $M_3=2$. The equator is disjoint from the zero set. Counting only nonnegative weights in this case would be incorrect.

## Consequence for hemisphere rigidity

With the analytic reduction of Theorem 6.1, the greatest common divisor has positive degree and no component of its complement is antipodally invariant. The estimate forces degree one whenever $j>M_k$. The slit examples establish the converse. Thus the candidate first rigid index is $\binom{d+k-2}{d}+M_k+1$ at every degree, taking the binomial as zero when $k=1$. On $S^3$ at degree 45 it is $15180+507=15687$. The indices 15688 and 15689 are also rigid.

## The last index allowing a slit

There is extra information for $d\ge3$ and $k\ge2$. At $j=M_k$, equality still forces a hemisphere up to measure zero. In fact after rotation $\Omega\subset H$, and outside one equator perpendicular to $\partial H$ the missing set in $H$ has zero capacity. This is a necessary condition. A large deletion on that equator might move earlier levels.

To see this, $C_{d-1}(j)$ strictly increases for $j\ge0$ and is positive at zero. For $m\ge3$ the first term in each comparison with $M_k$ is strictly smaller. For $p_0>0$ the degree is at most $k-m$ in both cases. At weight zero it is at most $k-3$. Hence the greatest common divisor of the $M_k$ or more extended modes has degree one or two. Degree one already gives rigidity up to capacity zero. A real quadratic with a positive or negative definite two-plane gives an invariant component by the circle in that plane. The remaining possibilities are a double plane, impossible for a harmonic, or two distinct real planes.

The planes must be perpendicular. In polar coordinates on the plane of their normals, the harmonic is odd in each mirror. Thus the frequencies are positive multiples of an integer $h\ge2$ determined by the angle, with none for an irrational multiple of $\pi$. Each frequency $n$ allows at most $C_{d-1}(k-n)$ coefficients by the Laplace recursion. For $h\ge3$ the sum is strictly below $M_k$ already at its first term. Thus $h=2$. The four chambers are exchanged in opposite pairs. The partition selects one of each pair, hence two adjacent chambers. Their union agrees almost everywhere with a hemisphere. Openness gives inclusion and the zero-capacity argument for the common zero set away from the divisor localizes the deletion as claimed.

The same argument at the limit of the extended fields in Corollary 6.2 gives convergence in measure to a hemisphere after rotations at $j=M_k$, for $d\ge3$. In taking this limit only the almost everywhere partition and $H^1$ membership of the restricted fields are needed. Every subsequence has a further subsequence with the asserted rotated limit, so the infimum of the symmetric difference over rotations tends to zero. Operator norm convergence can fail at this endpoint, as a fixed small slit of positive capacity preserves the specified level but raises the first one.

## Referee checks and scope

1. **Analytic reduction.** The parity extension preserves Rayleigh quotients. After imposing orthogonality to the lower modes of that parity, equality leaves at least $j$ independent restrictions of degree $k$ harmonics. The boundary between the two indicators is understood in the almost everywhere sense. A nonvanishing extended mode makes the indicator locally Sobolev by division. Choosing the least vanishing order on the remaining boundary gives one regular hypersurface containing it locally. On its two sides the indicator has different constant values. This supplies a common patch. Off the greatest common divisor the simultaneous zero set on regular analytic charts has codimension at least two. The local graph argument and the logarithmic cutoffs in the draft apply without boundary regularity of $\Omega$. I also checked the limiting argument. The positive-capacity slit shows why the strong approximation of all test functions in the hemisphere in Corollary 6.2 still needs the strict inequality $j>M_k$.
2. **Main risks in the new count.** Vanishing of $F_j$ at just one point does not give the displayed power of $L$. The explicit translations at all nearby points supply it. Also reality pairs the weights of $G$, but it does not pair the weights of each complex quotient. The mixed derivative argument and the separate treatment of $p_0=0$ are essential. No hypothesis of irreducibility of the null hyperplane section or of generic simplicity of its roots is used.
3. **Exact tests.** Run `julia --startup-file=no python/check_normal_filtration.jl`. The [Julia checker](../python/check_normal_filtration.jl) computes rational nullities directly from monomials in $\Delta(GQ)$, independently of the symbolic count. It passed 382 matrix comparisons plus the quadratic negative control. Direct polynomial gcd calculations for 7,335 pairs of derivatives verified the spacing bound through degree 16 in dimensions 2 through 10. The tests include two mirrors, a null transverse coordinate to powers one through three, ordinary and zonal latitude factors through degree four, and the split cubic from [Claude’s Section 8](claude-s3-elliptic-conditions.md#8-the-cubic-at-every-degree). A separate sum checks 8,977 dimension and degree pairs with $2\le d\le48$, $2\le k\le192$. The counts have finite tests. The reduction rests on the proof above.
4. **Literature.** [Gichev, Theorem 4.1](https://www.mathnet.ru/links/d50b301ba115c8da2bd89247a829e26a/mt648.pdf) studies a common factor in three variables for which two independent powers of linear forms give harmonic multiples. Its assumptions specify the two multipliers. Here the space of all multipliers in a fixed degree is counted, with no prescribed factorization of the multipliers. This comparison leaves priority open.
