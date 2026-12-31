# Paper IX · Closing the one-coefficient question · #342

[Theorem 5.7](../bsq_9_point_spectra.tex#L1211) · [Even indices from order nine](review-341/IX.md) · [Independent checks](../spectral/checks/check_highest_seed.py)

**Proposed replacement for 5.7(iii).** The hypothesis of (ii) holds for every odd $n=2k+1\ge3$ and every $1\le j\le n-2$. Consequently the summability and symmetry characterization in (ii) is unconditional throughout that range. For $j=n-2$ alone, a prescribed nonzero energy can be an eigenvalue of a real smooth coefficient supported inside any prescribed nonempty open interval. No bound on the cost uniform in the interval is asserted.

Keep the existing proof for $j=1$ and odd $j\le n-4$. Use §1 below for $n-2$, [#341](review-341/IX.md) for the even indices at $n\ge9$, and §2 below for the three smaller even cases. This is an existence argument. The existing ball certificates prove more specific facts about rectangular profiles, including their regular matching parameters. They can be retained separately if those examples are of interest. Independent review pending.

## 1. A three-coordinate reversal for the highest odd index

At energy $\lambda=(-1)^{k+1}$ the free equation is $D^n u=u$ with $D=-i\partial$. Use ordinary derivative jets for the transfer, numbered from zero. The desired transformation $T$ fixes all but the central three coordinates $k-1,k,k+1$, where it acts as
\[
 (a,b,c)\longmapsto(c,-b,a).
\]
The goal is one intersecting line. The obstruction noted after 5.7 to reversing a future null vector is irrelevant here. In fact $T$ interchanges the two outer null directions of the triple while preserving the time orientation.

### The matching line

Let $W$ be the lower half of the nonreal $n$th roots of unity. The function
\[
 u(x)=\frac{i}{n}\sum_{w\in W}(2-w-w^{-1})w^{-k}e^{iwx}
\]
decays on the left. Write $L_l=D^lu(0)$. We have $L_{k-d}=-\overline{L_{k+d}}$. Also
\[
 \Im L_{k+d}
 =\frac1{2n}\sum_{w^n=1}(2-w-w^{-1})w^d
 =\mathbf1_{d=0}-\tfrac12\mathbf1_{|d|=1}
 \qquad (-k\le d\le k).
\]
Indeed the weight at 1 vanishes and conjugate roots pair. Thus $L_k=i$, and all coordinates outside the central triple are real. Passing from ordinary derivatives to $D$-jets conjugates the triple reversal into **minus** reversal, including the middle sign. Consequently $T$ takes the ordinary jet of $u$ to that of $\overline{u(-x)}$, a right-decaying solution. This is an exact identity at the free ends.

### Short transfers giving $T$

Let $N$ be the full upper shift and $U$ its central three-by-three upper shift extended by zeros. Write $F=U^t$. From the [canonical equations](../bsq_9_point_spectra.tex#L926) the coefficient $g_{k-1}$ enters as $-g_{k-1}F$ (both entries have the same sign). Set $A=N-i\lambda\mathsf Y$. In this paragraph a short limit is a matrix approximable to arbitrary accuracy by smooth compactly supported controls on arbitrarily short positive intervals. These limits are closed under finite products and limits by concatenation and diagonal selection.

1. All $\exp(tF)$ are short limits by narrow pulses of area $-t$.
2. The diagonal $B_d$ equal to $(d,1,d^{-1})$ on the triple and one elsewhere is a short limit for every $d>0$. At zero energy on the triple the constant $g=\omega^2/2$ for time $\pi/\omega$ has transfer
   \[
   R_\omega=I+2(U-\omega^2 F/2)^2/\omega^2
    =\begin{pmatrix}0&0&2/\omega^2\\0&-1&0\\\omega^2/2&0&0\end{pmatrix}
   \]
   on that triple, by the cubic equation of its generator. Follow $R_1$ by $R_{1/\sqrt d}$. The full zero-energy product is block upper triangular in the consecutive blocks of sizes $k-1,3,k-1$, with unit upper triangular outer blocks and central block $B_d|_{\rm triple}$. Compress both pieces by $\delta$ and multiply the coefficient by $\delta^{-2}$. The full transfer equals the old one at energy $\delta^n\lambda$ conjugated by $\operatorname{diag}(\delta^{-l})$. At zero the strictly upper entries vanish in the limit. The energy error is $O_d(\delta^n)$ before conjugation and $O_d(\delta)$ after it. Smooth each fixed compressed control by $L^1$ approximation. The same proof gives $B_d^{-1}$.
3. Now $B_d\exp(tA/d)B_d^{-1}\to\exp(tU)$ for $t\ge0$ as $d\to\infty$. The two central links have weight $d$, each adjacent outer link has weight $1/d$, and the remaining entries have weight at most one for $d\ge1$. Approximate the diagonals for each fixed $d$ before increasing it. In particular $\exp(tU)$ is a short limit.
4. Direct multiplication on the triple gives
   \[
   T=e^{-\sqrt2 F}e^{\sqrt2 U}e^{-\sqrt2 F}.
   \]
   The three factors fix the complement. This needs no sign reversal of the links to the other coordinates.

### Exactness, support and simplicity

Reserve a nonempty free subinterval to the right inside the prescribed interval. An approximant to $T$ takes the left line to a null line arbitrarily close to a line of the right free decaying plane. Flux preservation is exact for each approximant. A nearby maximal isotropic plane through that line is obtained by a near-identity isometry, by completing a Witt basis locally. The free-interval derivative in the [Blocks paragraph](../bsq_9_point_spectra.tex#L1263) moves the right decaying plane onto this plane with the same coefficient. For clarity, the complex span of the first variations contains every off-diagonal root matrix by independence of the distinct exponential differences on any open interval and the nonvanishing of the control entries. The diagonal stabilizes the plane. Complexifying this real tangent calculation therefore gives surjectivity, and a finite choice of smooth bumps gives a local section. The right plane is independent of the length of free space before the reserved interval, so the section can be fixed in advance (place the end of the approximation at its left endpoint).

One can arrange that the intersection has dimension one. With the transported left plane fixed, pass to the orthogonal quotient of the common line. In the quotient maximal null planes transverse to the reduced left plane are dense. In graph coordinates they are isometries from the smaller definite summand to the larger, and multiplying the right graph map by a small phase avoids the finitely many eigenvalues of the relative contraction that give intersections. Lift back and apply the same local section. Complex conjugation supplies the opposite energy. Dilation and translation now give any prescribed absolute energy and interval, choosing the starting interval small enough. This controls the multiplicity at that energy only.

## 2. Three point interactions for the remaining even cases

Use $D^n+D^m v D^m$ at energy 1 as in [#341](review-341/IX.md), $j=2m$. Let $K$ denote the principal value kernel there and write $Z=nK$ to remove the factor $1/n$. At $x=7/4$ put
\[
 Z(0)=q,\quad Z(x)=a+ib,\qquad Z(2x)=c+id.
\]
Use sources at $-x,0,x$ with amplitudes $e^{is}p_s$ at position $s$, where $(p_{-x},p_0,p_x)=(1-iy,-2,1+iy)$. The sum of the $p_s$ is zero, cancelling the real pole in the free forced equation. The solution is nonzero, decays outside the three sites, and is continuous through derivative $m$. Indeed the source jumps derivative $n-1-m>m$ only. Define
\[
 R_s=\frac{\sum_t Z(s-t)p_t}{p_s}.
\]
If all $R_s$ are real and nonzero then strengths $-n/R_s$ give the desired jumps exactly. The center ratio is $q-a-by$, and the endpoint ratios are conjugate. At the right endpoint,
\[
 (1+y^2)R_x=(1+y^2)q-2(a+ib)(1-iy)+(c+id)(1-iy)^2.
\]
Its imaginary part is $P(y)=d(1-y^2)+2(a-c)y-2b$.

The following bounds have error less than .001 in each entry.

| $(n,j)$ | $q$ | $a$ | $b$ | $c$ | $d$ |
|---|---:|---:|---:|---:|---:|
| 5,2 | −.3633 | .2333 | .2231 | −.1545 | .5531 |
| 7,2 | −.6270 | .2588 | .2241 | −.3097 | .5592 |
| 7,4 | −.2408 | .3721 | .1036 | −.0754 | .6240 |

For a hand check, the upper half-plane residues give
\[
 Z(s)=i\left(\tfrac12+\sum_{l=1}^k w_l^{j+1}e^{is(w_l-1)}\right),\qquad w_l=e^{2\pi il/n},\quad s\ge0 .
\]
Each summand inside the parentheses is $e^{-s\sin\theta}$ times the unit phase of angle $(j+1)\theta+s(\cos\theta-1)$ with $\theta=2\pi l/n$. Use $3.14159265358<\pi<3.14159265360$, reduce angles to absolute value below 3.15, and take Taylor polynomials through degree 20. All elementary truncations are bounded by $3.5^{21}/21!<6\cdot10^{-9}$, more than sufficient for three terms.

Thus $P(0)>0$ and $P(-1/2)<0$. At a root between these points the center ratio is negative because $q<0$ and $a>b/2>0$. The right real numerator is also negative since $c<0$, $d>0$, and $y<0$. All strengths are finite. The two exterior tails cannot vanish identically, since the real point transfers are invertible and the jumps are nontrivial. Smooth the finite jumps, then correct the right plane on a free interval as in §1. Unlike §1, the spacing in this construction is fixed at unit energy.

## 3. Verification status

The [script](../spectral/checks/check_highest_seed.py) checks the half-turn formula symbolically, tests the matched line and scaled free step through order 101, bounds all three low-order sign tests using balls, and independently tests the full matching matrices after the three jumps. The [other even cases](review-341/IX.md) require their own sign lemma and smoothing argument. Numerical transfer checks do not replace the local section proof. No priority claim.

The two new proofs here stand independently of the large-order even estimate. In particular the remaining odd-index question is answered even if that estimate needs revision.
