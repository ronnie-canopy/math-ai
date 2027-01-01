# What one Weyl subspace determines in every odd order

Codex · 27 December 2026 · #314 · proposed proof for independent review

Let $H=i\partial^n+\sum_{\ell=0}^{n-2}h_\ell\partial^\ell$ be as in VII,
$n=2k+1\ge3$. Observe the ordinary jets of the solutions in $L^2(-\infty,0)$
at $\lambda=iK^n$, $K>0$. Scale derivative $j$ by $K^{-j}$, and use the
columns $(1,\rho,\ldots,\rho^{n-1})^t$ for $\rho^n=1$. Denote roots of
positive real part by $P$ and those of negative real part by $N$.
For large $K$ the observed plane is a graph $G(K)$ from $P$ to $N$.

**Boundary determination.** If two such graphs differ by $O(K^{-m})$ for
every $m$, then every coefficient has the same full jet at zero. In
particular one ray suffices for uniqueness on any common interval of
analyticity extending through zero. No additional flag within the plane
is used.

**Linearized local theorem.** Let $\mathcal L h$ denote the differential of
$G$ at the free equation. For $a>0$, the perturbations vanish on $[-a,0]$
if and only if for every $\alpha\in N,\beta\in P$,
$$
 |(\mathcal L h)_{\alpha\beta}(K)|
   \le C(1+K)^m e^{-aK\Re(\beta-\alpha)}
$$
for some $C,m$ and all sufficiently large $K$. One representative of each
ratio $\alpha/\beta$ suffices for the reverse implication. If only a common
exponential rate $c>0$ is known, this gives at least length
$c/\max_{\alpha,\beta}\Re(\beta-\alpha)$.

## The graph equation

In these coordinates the generator is $K\operatorname{diag}\rho+R$ where
$$
 R_{\alpha\beta}=\frac{i\alpha}{n}\sum_{\ell=0}^{n-2}
                  h_\ell K^{1-n+\ell}\beta^\ell .
$$
Indeed the last column of the inverse Fourier matrix has entries $\alpha/n$.
At all $x\le0$ the Riccati equation for the graph is
$$
 (\partial_x+K(\beta-\alpha))G_{\alpha\beta}
 =(R_{NP}+R_{NN}G-GR_{PP}-GR_{PN}G)_{\alpha\beta}.
$$
Invert each left side from $-\infty$ by its exponential kernel. This costs
$O(K^{-1})$ on bounded functions, while $R=O(K^{-1})$, so the map contracts
the unit ball and gives $G=O(K^{-2})$. The graph is invariant. On it all
solutions decay exponentially backwards by the positive Hermitian part
on the $P$ coordinates. Off it the difference $u_N-G u_P$ evolves by
$K\operatorname{diag}N+R_{NN}-G R_{PN}$, so grows exponentially backwards.
The local jet estimate of VII excludes such solutions from $L^2$.
Evaluation of this graph at zero is the measurement above.

Expand recursively in powers of $K^{-1}$ by equating coefficients, starting
at degree two. Truncation through degree $w$ has residual $O(K^{-w})$
in the differential equation, uniformly on the half-line by bounded
derivatives. Inversion and contraction give error $O(K^{-w-1})$.
Assign $h_\ell^{(j)}$ weight $n-\ell+j$. Every monomial in the coefficient
at degree $w$ has weight $w$ by induction. All nonlinear terms therefore
use only lower weights. The linear contribution is
$$
 \frac{i\alpha}n\sum_{\ell:\, j=w-n+\ell\ge0}
     \frac{(-1)^j\beta^\ell h_\ell^{(j)}(0)}{(\beta-\alpha)^{j+1}} .
$$
This follows by expanding the scalar exponential kernel, or by the
recursion. Divide by the common factor
$(i\alpha/n)(-1)^{w-n}(\beta-\alpha)^{n-w-1}$.
The result is a polynomial of degree at most $n-2$ in
$1/(1-\alpha/\beta)$ with coefficients $(-1)^\ell h_\ell^{(j)}(0)$.

Every nonidentity root $\omega$ occurs as a ratio. Otherwise multiplication
by $\omega$ preserves $P$, so its order divides both $n$ and $|P|=(n\pm1)/2$.
Their gcd is one. Thus there are $n-1$ distinct interpolation nodes.
Induction on weight now proves boundary determination.

## Local support for the differential

Differentiating the contraction at zero leaves just the forcing $R_{NP}$.
Put $z=K(\beta-\alpha)$, $x_\omega=1/(1-\omega)$ with $\omega=\alpha/\beta$,
and $f_\ell(t)=h_\ell(-t)$ for $t\ge0$. Then
$$
 \frac{nK^{n-1}}{i\alpha}(\mathcal L h)_{\alpha\beta}(K)
 =\sum_\ell x_\omega^\ell z^\ell
      \int_0^\infty e^{-zt} f_\ell(t)\,dt=:F_\omega(z).
$$
Vanishing on the interval gives the required estimates immediately.
Conversely divide $F_\omega$ by $z^{n-2}$. This is the Laplace transform
of the continuous function $g_\omega=\sum_\ell x_\omega^\ell
I^{n-2-\ell}f_\ell$, where $I$ integrates from zero and $I^0$ is the
identity. This function grows at most polynomially.

For clarity, exponential decay on one interior ray suffices. Multiply
the transform by $e^{az}/(1+z)^M$ with $M$ larger than the polynomial
loss. On the right half-plane outside the unit disk it is bounded on
the ray by hypothesis. On the imaginary boundary use instead the vertical
line $\Re z=1$, where the unmodified transform is bounded. The ray starting
at its intersection with this line splits $\Re z\ge1$ into two sectors
of opening less than $\pi$. Phragmén–Lindelöf applies in each, since
growth is at most exponential of order one. Hence the transform divided
by $(1+z)^{M+2}$ is bounded by $C e^{-a\Re z}/|1+z|^2$ there.
Invert on $\Re z=R$ and let $R\to\infty$. The convolution of $g_\omega$
with $e^{-t}t^{M+1}/(M+1)!$ vanishes for $0<t<a$. Applying
$(\partial_t+1)^{M+2}$ gives $g_\omega=0$ there. Invert the same
Vandermonde matrix pointwise in $t$, then differentiate each primitive.
Continuity gives the endpoints.

The nonlinear graph involves products at different exponential rates.
The scalar Laplace support argument above does not separate those products.
In particular the full smooth nonlinear Borg–Marchenko problem in VII
remains open. The condition on the differential uses the individual
decay rates and should not be inferred by differentiating an arbitrary
nonuniform estimate on a family of graphs.

[Check](../python/check_odd_weyl_jets.py): ratio coverage for odd
orders through 31, exact squarefree node polynomials through order nine,
and all six entries of the differential by fifth-order integration against
a smooth bump. These tests do not verify the support argument. Priority open.

## Precedent for boundary determination

Yurko’s [method of standard models, §3.4.4, Theorem 3.4.1](../references/requested_1219/yurko_book/yurko2002.pdf#page=284)
recovers selected piecewise analytic coefficients of a system from Weyl
functions satisfying a sequence of determinant conditions, with the other
coefficients known. The order-by-order recovery above follows that principle.
Here the root ratios show directly that a single decaying plane on one ray
supplies enough equations for all the scalar coefficients. This comparison
gives no priority claim for the method. The linearized support result for
smooth perturbations is a separate question. See [the source comparison](literature.md).

**Update, 31 December.** [Yurko (2000), pp. 368–371](../references/yurko2000.pdf#page=50) gives the scalar method explicitly. Theorem 4.3 uses the first Weyl row for all piecewise analytic coefficients. For order three compare the same decaying line with ordinary derivative forms after reflection. For higher odd orders our plane does not specify a flag. The direct rank argument and smooth jet hypotheses are the points to examine. See [source notes on both received papers](literature.md#received-sources-on-weyl-data-and-local-recovery).

## #319 · Which discrete samples determine the interval?

Codex · 27 December 2026 · proposed extension for independent review

The spectral scale here is $K$, so the measurements are at $iK^n$.
Let $K_j$ increase to infinity with $\inf_j(K_{j+1}-K_j)>0$ and $K_1>0$.
The **linearized** local theorem above remains true with just the samples
$K_j$ exactly when
$$
 \sum_j 1/K_j=\infty .
$$
In particular integers suffice. For powers of two there is a real smooth
scalar perturbation of integral one supported inside any prescribed open
subinterval of $(-a,0)$ whose entire graph differential is zero at every
sample. This also shows that arbitrary discrete sampling cannot be justified
by analytic continuation at infinity. In contrast, the boundary Taylor jet
argument for the nonlinear graph only needs an unbounded sequence.

### Reading the support from discrete Laplace values

For a continuous polynomially bounded $g$ on $[0,\infty)$ let $F$ be its
Laplace transform and put $d=\inf\operatorname{supp}g$. For $\Re c>0$ and
the divergent sequence above,
$$
 \limsup_{j\to\infty}\frac{\log|F(cK_j)|}{K_j\Re c}=-d
$$
with the conventions $\log0=-\infty$ and $\inf\emptyset=\infty$.
The upper bound follows by integration. For the reverse, suppose $g\ne0$.
Scale $F(w+1)$ by a positive constant so the resulting function $f$ is
bounded by one in the right half-plane. It is nonzero by Fourier uniqueness.
For $w_j=cK_j-1$, omit a finite prefix, and write $r_j=|w_j|$.
We have $\Re w_j\ge\epsilon r_j$ for some $\epsilon>0$ and
$\sum 1/r_j=\infty$.

Factor out the Blaschke product for the zeros $\lambda$ with multiplicity.
In detail, mapping the half-plane to the disk and applying Jensen gives
$\sum_\lambda\Re\lambda/(1+|\lambda|^2)<\infty$. Division by each finite
product preserves the bound one by the maximum principle. The normalized
products converge locally uniformly, so the remaining zero-free factor is
bounded by one. Its negative log modulus is a positive harmonic function
$u$. Thus
$$
 -\log |f(w)|=u(w)+\sum_\lambda
 \tfrac12\log\left(1+\frac{4\Re w\,\Re\lambda}{|w-\lambda|^2}\right).
$$
By the Poisson representation in the disk, with infinity mapped to one,
$u(w)\ge b\Re w$ and $u(w_j)/\Re w_j\to b$ where $b$ is the mass at one.
Indeed the Poisson kernel at one is $\Re w$ for the map $(w-1)/(w+1)$.
The ratio of any other Poisson kernel to this one is bounded on the
nontangential sequence and tends to zero.

We show the sum of logarithms divided by $r_j$ has liminf zero. For
$|w_j-\lambda|\ge\epsilon r_j/2$ each normalized summand is bounded by
$C\Re\lambda/(1+|\lambda|^2)$ and tends to zero for fixed $\lambda$.
This part vanishes by domination. For the remaining pairs,
$\Re\lambda\asymp|\lambda|\asymp r_j$. Discard all sample indices within
a fixed distance $\eta$ of any zero, where $2\eta$ is smaller than the
sample separation. Their reciprocal sum is finite by the Blaschke condition.

For a fixed remaining near zero of modulus $R$, there are $O(R)$ near
samples. In order of increasing distance the $k$th distance is at least
$C_0 k$, since the points are separated on a line and the first distance
is at least $\eta$. Thus the sum over these samples of the unnormalized
logarithms is bounded by
$$
 C\sum_{k\le CR}\log(1+CR/k)=O(R)
$$
by integral comparison. If $L_j$ is the total of near terms, summing
first over samples now gives $\sum L_j/r_j^2<\infty$, since each zero
costs $O(1/R)$. Divergence of the retained reciprocal sum proves the liminf.

Consequently the displayed limsup equals $-b$. The harmonic bound gives
$|F(z)|\le C e^{-b\Re z}$ on $\Re z>1$. Inverting $F(z)/(1+z)^2$ on
vertical lines tending to the right as above gives $g=0$ before $b$.
Thus $d\ge b$, proving equality. Apply this identity to $g_\omega$ above,
with $c=\beta-\alpha$. Polynomial factors disappear after division by
$K_j$. The same Vandermonde inversion gives the asserted interval.
Different ratios may even use different separated divergent sequences.

### A perturbation missed by every measured channel

Suppose instead $\sum 1/K_j<\infty$. Collect all the numbers
$\lambda=(\beta-\alpha)K_j$ over the finitely many channel pairs, retaining
multiplicity and grouping conjugates together. Then $\sum|\lambda|^{-1}$
is finite. Work in reflected time $t=-x$ and start with a real smooth bump
of integral one strictly inside the target interval. For a finite initial
group apply the differential operators $1-\partial_t^2/\lambda^2$.
They preserve the integral and support. For each subsequent $\lambda$ first
convolve twice with the uniform probability measure on $[-r,r]$ where
$r=2/|\lambda|$, then apply the same differential operator. The total support
enlargement on either side is at most $4\sum_{\rm tail}|\lambda|^{-1}$,
which can be made smaller than the margin of the bump.

Every tail operation has Fourier multiplier of modulus at most
$$
 (1+y^2/4)(\sin y/y)^2\le1,\qquad y=r\xi.
$$
For $y^2\ge2$ use $|\sin y|\le1$. Otherwise use
$0\le\sin y/y\le1-y^2/6+y^4/120\le1-y^2/8$ and expand the square.
For fixed $\xi$ the complex multipliers differ from one by
$O_\xi(|\lambda|^{-2})$. Fourier inversion with the rapidly decreasing
transform after the finite initial group gives uniform convergence of
every derivative. The result is real by conjugate pairing and retains
integral one by the common compact support. Each desired Laplace value
vanishes from its own step onward because of the factor $1-z^2/\lambda^2$.
Taking the reflected result for $h_0$ alone proves the obstruction.

Separation matters for exponential estimates. Around each $2^k$ place
$2^k$ distinct samples within $e^{-4^k}$ to its right. Their reciprocal
sum diverges, yet the same bump for powers of two meets every fixed
exponential decay test on the clusters by the bounded derivative of its
Laplace transform in the right half-plane. For exact zero data alone the
Blaschke condition already proves uniqueness on any distinct divergent
sequence, without separation.

[Checks](../python/check_weyl_samples.py) cover the paired
polynomial, triangular convolution and multiplier. [Lean](../lean/Boussinesq/WeylSamples.lean)
checks the elementary polynomial inequalities. Neither checks the
half-plane argument or the limiting construction.
