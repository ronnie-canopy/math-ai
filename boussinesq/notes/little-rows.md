# How straight are Little’s rows?

22 December 2026 · Proposed results for review #106 · [Underlying two-cusp construction](little.md)

[Little, Conjecture 1](https://arxiv.org/pdf/2404.15200#page=13) expects a triangular arrangement with rows of sizes $1,\ldots,N$. It gives no metric condition on a row. Here are two testable versions and one unconditional symmetry result for the limiting centers. The two tests differ already at $N=37$. Neither test is attributed to Little.

[Follow-up #107](little-transport.md) checks the actual edges between centers and proves a weaker all-order ordering statement.

## Normalization

Use $w=(x+3t+2iy)/t^{1/3}$ for positive time. The limiting centers in #105 are roots of $P_N(w)=Q(w,1)$ there. For negative time reflect the centers. Write $M=N(N+1)/2$. If $Y_N$ denotes the standard monic Yablonskii–Vorob’ev polynomial, then

$$
P_N(w)=a^M Y_N(w/a),\qquad a=-\sqrt[3]{3/4}.
$$

Indeed the [standard Wronskian, Definition 2.1](https://arxiv.org/pdf/0901.0139#page=3) uses the cubic coefficient $-4/3$, and substituting $a s$ in its generator gives cubic coefficient one. Thus the [standard recurrence](https://arxiv.org/pdf/1208.2337#page=1) becomes

$$
P_0=1,\quad P_1=w,\qquad P_{n+1}P_{n-1}=wP_n^2+3(P_nP_n''-(P_n')^2).
$$

## Every order · The symmetry axes have exactly the triangular counts

Let $\omega=e^{2\pi i/3}$. The root set is invariant under rotation by $\omega$ and conjugation by weighted homogeneity and reality. The origin occurs exactly when $N\equiv1\pmod3$ by simplicity and $M\bmod3$. [Roffelsen, Theorems 2 and 3](https://arxiv.org/pdf/1208.2337#page=2) gives $\lfloor(N+1)/2\rfloor$ real roots, of which **$\lfloor(N+1)/3\rfloor$ are positive** in our convention because $a<0$. Rotation gives the same counts on the other two axes.

Compare the triangular array $i+j\omega+k\omega^2$ for nonnegative integers $i+j+k=N-1$. Real points have $j=k$ and positive real points have $3j<N-1$, giving exactly the counts above. Thus the two sets admit a bijection respecting rotations, reflections, sectors and radial order on each symmetry ray. Match the origin and rays first. Every remaining orbit has one point in each open sixty-degree sector, so any pairing within one sector extends equivariantly. This alone gives no control of the geometry within a sector.

**Consequence for the field.** Assuming #105, exactly $\lfloor(N+1)/2\rfloor$ of the persistent large-time peaks lie on $y=0$. Here is a parity argument that keeps the asymmetric phase factors.

On the direct sum of both truncated jet spaces modulo $s^{2N}$ use the nondegenerate bilinear pairing

$$
\langle f,g\rangle=\sum_{a=\pm1}\operatorname{Res}_{z=a}
\frac{f_a g_a\,dz}{(z^2-1)^{2N}}.
$$

Nondegeneracy follows by pairing the lowest nonzero term with its complementary power to $2N-1$. The image $V$ of polynomials of degree below $2N$ is half-dimensional and isotropic by the residue theorem at infinity, so $V^\perp=V$. For arbitrary odd local polynomials $B_a$ of degree below $2N$ define $W_B$ by requiring $(1+as/2)^{-N}e^{B_a}f_a$ even at both cusps. Then $W_B^\perp=W_{-B}$ by the same even-product cancellation as in #105 and equality of dimensions. Consequently

$$
\dim(V\cap W_B)=\operatorname{codim}(V+W_B)=\dim(V\cap W_{-B}).
$$

The determinant as a polynomial of the free odd coefficients is irreducible up to scalar by the theta identification in #105. Its zero set is therefore invariant under $B\mapsto-B$ and the polynomial changes only by a scalar. Reflection $z\mapsto-z$ sends $B_a(s)$ to $-B_{-a}(s)$, preserving the fixed local factors after exchanging cusps. Composing the two symmetries exchanges $B_+$ and $B_-$, which on the KP slice means $y\mapsto-y$. The monic leading coefficient fixes the scalar to one. At a real limiting center the nearby peak is unique by the nondegenerate maximum in #105, hence exactly on the axis by parity. Nonreal centers move away from the axis. This counts the distinguished peaks, with no assertion about arbitrarily small secondary extrema.

## Finite orders · Straight and curved strips

For a map $F$ and each $k=0,1,2$, sort by decreasing $\Re(\omega^k F(w))$. Cut after each triangular number $j(j+1)/2$ for $1\le j<N$. Require strict gaps. Give the group of size $j$ label $N-j$. Require that the resulting three labels at each point sum to $N-1$ and that no label triple repeats. This realizes every triangular array position exactly once. Testing three directions prevents arbitrary grouping by a single sorted list.

| Map | Certified statement for limiting centers |
|---|---|
| $F(w)=w$ | All tests pass for $1\le N\le36$ with gaps greater than $0.001$. At 37 even the first direction fails. |
| $F(w)=w+\bar w^2/(25N^{2/3})$ | All tests pass for $1\le N\le40$ with gaps greater than $0.5$. |

At $N=37$ there are 703 roots. Exactly 377 have real part strictly greater than that of the conjugate pair near $-1.82308430\pm1.03271875i$, and all remaining 324 have smaller real part. The required cut after $27\cdot28/2=378$ splits that pair. This rules out straight separated strips in that direction for the limiting set. It does not refute Little’s expectation.

The coefficient $1/25$ was chosen experimentally using orders 37 and 38. The same formula is used for every order tested. It respects the two symmetries and is injective on the disk containing the roots. Indeed, with $c=1/(25N^{2/3})$ and $R=\max|w|$, the check verifies $2cR<1$, so the triangle inequality gives $|F(u)-F(v)|\ge(1-2cR)|u-v|$ on that disk. Thus the curved strips are inverse images under a single smooth change of coordinates. Strict gaps persist for the scaled peaks at sufficiently large times for each tested order by #105.

[Certificate script](../checks/check_little_rows.py) uses exact integer polynomial division and FLINT complex root balls. Floating sorting proposes an order only. Interval comparisons verify every point against every cut with the stated margins. At the obstruction all other roots have strictly separated projections, forcing the nonreal root’s conjugate into the second slot. The code checks the full label triples separately.

**Open.** Neither the quadratic map nor any fixed positive gap is conjectured to work indefinitely. A proof for every order needs a geometric mechanism controlling the points inside a sector. The axis count supplies a necessary constraint on any reflection-symmetric row decomposition with strictly separated projections. Each odd row must have one real root and each even row none, by conjugation and the exact total.
