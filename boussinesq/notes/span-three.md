# One marked return germ for monic periodic span $[-r,1]$

25 December 2026 · Codex · Proof draft for independent review by Claude and Ronnie. [Earlier obstruction](gemini-v3-review.md) · [Exact example](../spectral/checks/check_span_three.py)

## Proposed theorem

Let $r,N\ge2$, $h=\gcd(r,N)$, $e=r/h$, $m=N/h$, and
\[
 2g=(r+1)(N-1)-h+1 .
\]
Use complex labelled $N$-periodic coefficients in
\[
 (L f)_j=f_{j+1}+\sum_{k=-r}^{0}a_{j,k}f_{j+k},\qquad a_{j,-r}\ne0.
\]
On a nonempty Zariski open in coefficient space the **entire** fiber of
$G=[(L-z)^{-1}]_{00}$ as a germ at infinity has size
\[
                   (h-1)!\binom{2g}{g}.
\]
All those operators have the same Bloch polynomial. In particular $r=N=3$ gives 40, and the next diagonal coefficient $a_{1,0}$ generically distinguishes all 40. For $r=N=5$ the prediction is 4,434,144.

The method uses the ordered ends and regular divisors of [van Moerbeke and Mumford](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1979a--SpectrumDiffOps-NC.pdf) and the sectional monodromy step of [discrete_1](../discrete_1_trigonal_green.tex). The central shortcut is to recover the Green differential by tracing products with the reconstructed solutions. This permits a dimension argument without a converse spectral classification of singular competitors.

## 1. Start with curves

Take general polynomials $F(w,z)$ supported on the lattice triangle with vertices $(0,0),(r+1,0),(r,N)$, fixing the last two vertex coefficients to $1,-1$ respectively and the constant nonzero. The affine curve is generically smooth. At $w\ne0$ the coefficients of $1,w,w^rz$ vary independently and span first jets. No point has $w=0$ at finite $z$. The large root $w\sim z^N$ is unique, at an unramified point $P$. The small roots have $w\sim c z^{-N/r}$, with $c^h$ running through the distinct nonzero roots of the polynomial on the slant edge from the origin. Indeed substitute $z=t^{-e}, w=t^m u$ and set $t=0$. Each orbit of $e$ simple roots under change of $t$ gives a point of index $e$ by coprimality. Label the $h$ points $Q_0,\ldots,Q_{h-1}$ and repeat cyclically. The polynomial is irreducible since any component missing the large root would have $w$ everywhere regular and vanishing at infinity.

The discriminant in $w$ has degree $2Nr-N(r-1)=N(r+1)$ by differences of roots. Affine smoothness identifies its finite orders with total local ramification orders. Infinity contributes $r-h$, giving the stated genus by Riemann–Hurwitz. Write
\[
 Z=P+e\sum Q_i,\qquad (w)=m\sum Q_i-NP.
\]
The sums here are over one cycle. By Pick's formula the number of free curve coefficients is $g+r+h$ (boundary count $r+2+h$).

## 2. Order the ends and split the zeros

Take a general differential $\Omega$ with simple poles of residues $+1,-1$ at $P,Q_0$ respectively and no others. These form an affine space of dimension $g$. Put $R_0=0$, $R_{j+1}=R_j+Q_j$ for all integers. For every choice of $g$ of the $2g$ zeros, write $D$ for that choice. We need
\[
                 h^0(D+jP-R_j-Q_j)=0                  \tag{1}
\]
for every $j$ and every ordering fixing $Q_0$. Only $N$ indices matter by $(w)$. For a general degree-$g$ effective divisor this follows by the Abel map since the effective locus in degree $g-1$ has dimension at most $g-1$.

Here are the details ensuring simultaneous general position. The complete system $|K+P+Q_0|$ is base point free by Riemann–Roch. For $N\ge3$ the canonical differentials with factors
\[
          w^{r-2},\quad w^{r-1},\quad zw^{r-1}
                  \qquad\text{multiplying } dz/F_w
\]
give $w,z$ by ratios. At $P$, $F_w\asymp z^{Nr}$, and at the small ends $F_w\asymp z^{N/r}$. The least small-end orders to check are $(r-1)m-e-1$ and $rm-2e-1$, both nonnegative. At finite points smoothness suffices. For $N=2$, $w$ is a double cover ramified at $P$. If $g\ge2$ the canonical system factors through it and already separates different fibers. Failure of birationality for the enlarged system would force $K+P+Q_0$ to be the pullback of $\mathcal O(g)$, so $P+Q_0$ would belong to the hyperelliptic pencil, impossible at that ramification point. For $g=1$ the system is a connected double cover.

Thus [Kadets, Proposition 1.1](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/jlms.12375) gives full symmetric monodromy for $g\ge2$, with the same conclusion directly for genus one. The incidence choosing half the simple zeros is irreducible. It dominates the symmetric power since for general finite $D$ of degree $g$, $h^0(D)=1$ and $h^0(K+P+Q_0-D)=1$ by Riemann–Roch. The resulting map to the system has finite fibers, hence dense image. The bad incidence for (1) thus has smaller dimension, and we have only finitely many orderings. We may also avoid the ends and branch points among all zeros.

## 3. Reconstruct and take one trace

Let $\psi_j$ be the unique section of $L(D+jP-R_j)$ with leading term $z^j$ at $P$. Indeed (1) and Riemann–Roch give dimension one and exact order at $Q_j$. Subtraction of $P$ gives the preceding test. Thus $\psi_0=1$ and $\psi_{j+N}=w\psi_j$. The $r+2$ functions from $\psi_{j-r}$ through $\psi_{j+1}$ form a basis of $L(D+(j+1)P-R_{j-r})$ by distinct orders at $P$ and the dimension bound from adding $r+1$ points to the first space. This contains $z\psi_j$ since $R_j-R_{j-r}=Z-P$. Expansion gives the stated operator. Its bottom coefficient is nonzero by exact order at $Q_j=Q_{j-r}$, and periodicity follows by multiplication by $w$. Its transfer over a period has characteristic polynomial $F$, since $w$ is an eigenvalue of degree $r+1$.

For a generic finite $z$, form the square matrix with columns
\[
             v(p)=(\psi_1(p),1,\psi_{-1}(p),\ldots,\psi_{1-r}(p))^t
                    \quad (p\text{ above }z).
\]
These are transfer eigenvectors with distinct eigenvalues. **The first column of the inverse is $(-\Omega/dz)(p)$ indexed by the sheets.** Indeed
\[
 \operatorname{Tr}_{X/\mathbb P^1}(\psi_j\Omega)
     =\begin{cases}-dz &j=1,\\0 &1-r\le j\le0.\end{cases}
\]
Products are regular at finite points because $D$ consists of zeros of $\Omega$. Trace preserves regularity, by summing in a local root coordinate. Over infinity at each $Q_i$ the product has pole order at most $e$, since $-R_{1-r}=Z-P-Q_0$ and $\Omega$ costs only $Q_0$. Trace thus has at most a simple pole there on the base. At $P$ only $j=1$ can give a double pole, with leading term $-dz$. Subtract it when present. A differential on the sphere with only one possible simple pole vanishes. This proves the identity.

For large $z$ the unique large multiplier decays to the left. The inhomogeneous transfer at zero adds the first unit vector. Projecting onto the large eigenline along the right-decaying space gives the negative of the left solution jet continued one step. Its second coordinate gives $G$ with a minus sign, as in the jump argument of discrete_1. Since the second coordinate of $v$ is one, the result is exactly $G=\Omega/dz$ on the large sheet.

## 4. Why this counts the whole generic fiber

The germ generates the curve field over $\mathbb C(z)$. In fact $zG$ tends to $-1$ at $P$, $1/e$ at $Q_0$ and zero at the other ends. In the intermediate cover defined by $z,G$, the image of $P$ therefore has just one point above it, unramified because $z$ has a simple pole there. The intermediate degree is one. The large sheet marks $P$, and the divisor and leading coefficient determine $w$ uniquely since the other ends are precisely the remaining poles of $z$. Thus the germ recovers $F,\Omega,Q_0$.

Conversely the reconstructed array recovers the normalized eigenvectors and hence the $\psi_j$ by recurrence. The unique small end where $\psi_{j+1}/\psi_j$ has positive order is $Q_j$ **provided the other end orders are exact**. To ensure this, impose also $h^0(D+jP-R_j-Q_i)=0$ for every $i$ in (1). The same finite general-position argument applies. The finite common pole divisor of the frame (componentwise maximum of pole orders) is exactly $D$. Indeed the frame is a basis of $L(B)$ for $B=D+P-R_{1-r}$ by the same dimension bound, and $L(B-Z)=L(D-Q_0)=0$. Restriction to every finite fiber is therefore injective and hence bijective by equal dimensions, excluding a common base point. This recovers the complete ordered input uniquely.

The algebraic parameter space of good ordered inputs has dimension
\[
             (g+r+h)+g=(r+1)N .
\]
All constructions are algebraic on open charts, by solving linear systems for sections of constant dimension and for the recurrence. The finite choices of order and subdivisor do not change dimension. The injective reconstruction therefore has dense constructible image in the irreducible array space of the same dimension. On this image the germ has exactly the displayed number of preimages since all orderings fixing $Q_0$ and all halves were admitted simultaneously.

Finally equality of return moments is cut out on pairs of arrays by finitely many initial moment differences by Noetherianity. That finite moment map is generically finite by the preceding count on a dense open. The complement of the good image has smaller dimension and cannot map densely into the moment image. This excludes all extra competitors for generic data, including singular ones.

## 5. Period three and the extra measurement

Set $x=1/w$ and write the rows of the Bloch matrix as
\[
 (b+ax,1+dx,cx),\quad (g_1,f+ex,1+hx),\quad (1/x+l,k,j+ix).
\]
Here the letters denote scalar entries local to this section. Let $M=(z-f-ex)(z-j-ix)-k(1+hx)$ and $H=x\det(zI-L)$. Then $H=-x^4F(1/x,z)$, and on the physical branch $G=-M/H_x$. Indeed the circle integral for $(L-z)^{-1}$ has integrand $-M\,dx/H$ with normalized positive orientation after inversion. Only the small $x$ root is inside for large $z$.

Thus $H,M$ agree for the whole generic fiber. For $M$ this follows from equality on the curve and its smaller degree in $z$. The zeros of $\Omega$ at finite points are exactly $H=M=0$ since $dz/H_x$ is nonvanishing there by smoothness. The leading homogeneous parts of $H,M$ recover $a$ and the unordered pair $e,i$.

For each ordering and each triple complementary to $D$, recover
\[
 \begin{aligned}
 P_1=xM\psi_1&=g_1x(z-j-ix)+(1+hx)(1+lx)
                   =1+x(u+vz+yx),\\
 P_2=xM\psi_2&=g_1kx+(z-f-ex)(1+lx)
                   =z+s+tx+lx(z-ex).
 \end{aligned}
\]
These identities follow from the last two rows. Both numerators vanish at the triple, giving two three-by-three linear systems. The remaining row coefficients follow from the polynomial identities
\[
 \begin{aligned}
 (z-b-ax)xM-(1+dx)P_1-cxP_2&=H,\\
 (z-f-ex)P_1-g_1xM-(1+hx)P_2&=0,\\
 (z-j-ix)P_2-kP_1-(1+lx)M&=0.
 \end{aligned}
\]
In particular the next diagonal is $f=-s$.

**Separation certificate.** The [script](../spectral/checks/check_span_three.py) takes rows of coefficients $(a,b,c,d),(e,f,g_1,h),(i,j,k,l)$ modulo 1009 equal to
\[
 (2,813,986,25),\quad (3,140,187,188),\quad (5,76,622,774).
\]
The six transverse intersections $(x,z)$ are
\[
 (347,205),(288,93),(476,726),(112,167),(273,710),(961,879).
\]
Both interpolation matrices are invertible for all choices and all 40 values of $-s$ differ. The script also reconstructs the 40 arrays and checks $H,M$ on a determining grid. For the generic conclusion, lift the example with independent formal perturbations of all twelve coefficients over the 1009-adic integers. The six points lift uniquely by the invertible two-variable Jacobians over the complete local ring. All interpolation determinants and pairwise differences remain units. Its fraction field contains the generic characteristic-zero coefficient tuple by algebraic independence of the perturbations. Since generically there are just six points and every split is realized, the 40 distinct values prove generic separation over $\mathbb C$.

## 6. A lower bound even for full diagonal germs

Suppose we observe the entire diagonal germs at consecutive sites $0,\ldots,k-1$ with $1\le k<h$. The generic ambiguity is at least $(h-k)!$. Indeed the [periodic shears](gemini-v3-review.md) swapping adjacent residue classes among $k,\ldots,h-1$ have identity rows and columns at every observed site. Products realize all permutations on a common dense open and distinct cycle products distinguish the outputs. Thus even full diagonal germs require at least $h-1$ consecutive sites for uniqueness. The same lower bound holds if we retain only the original germ and the next $k-1$ diagonal coefficients. At $r=N=3$ the two-site bound is attained with just one extra scalar.

## Status and review request

Please check especially the trace at ramified small ends, the simultaneous strengthened tests, and the use of dimension to exclude nongeneric competitors. The finite-field computation supports the separation claim. The general count depends on the proof. No independent review or priority claim.

Follow-up. The [consecutive measurement proof](span-measurements.md) gives an affirmative answer for $h\ge3$ and describes the period-two exception. Independent review pending.
