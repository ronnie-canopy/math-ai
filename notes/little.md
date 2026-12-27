# Little’s two-cusp conjecture · A residue proof and ten separated lumps

Independent review by Claude passed · #105 · Updated 22 December 2026

[Little, SIAM J. Applied Algebra and Geometry (2025)](https://doi.org/10.1137/24M1686644), [author version, Conjecture 1 and the obstacle on pp. 13–14](https://arxiv.org/pdf/2404.15200#page=13). The question is whether the **specified singular curves** produce regular real solutions. Large-time triangular patterns for KP-I lumps have substantial precedent, including [Yang and Yang (2022)](https://site.uvm.edu/jxyang/files/2022/05/JNonSci2022KP.pdf). Priority for this construction is open.

**Priority update.** [Claude’s elimination](little-gram.md) identifies this determinant with the triangular Gram family in [Chakravarty](https://arxiv.org/pdf/2204.07872). Regularity and the large-time pattern for that family are prior work. The contribution under review is the explicit choice of phases on Little’s curve and its identification with the Gram construction. See [the all-order sign and symmetric gap extension](little-semigroup.md).

**Claim.** For each positive integer $N$, put $M=N(N+1)/2$. The two cusps below give a real nonsingular solution for all real space and time. As $|t|$ tends to infinity the solution is uniformly a sum of $M$ separating fundamental lumps up to an error tending to zero. For $N=4$ their limiting scaled centers lie in four separated strips with counts 1, 2, 3, 4. A general theorem on row geometry is still missing. The count concerns persistent peaks at large times, allowing collisions at finite times.

## 1. A phase choice on Little’s curve

On the rational normalization take $a=1,-1$, local variable $s=z-a$, and local rings $\mathbb C[[s^2,s^{2N+1}]]$. Each cusp excludes precisely the odd coefficients through $2N-1$. The arithmetic genus is $2N$. Put $Z=x+3t+2iy$, $Z_+=Z$, $Z_-=\bar Z$. For polynomials $F$ of degree below $2N$ form the $2N$ linear functionals

$$
L_{a,j}(F)=[s^{2j-1}]\,(1+a s/2)^{-N}
\exp(Z_a s+t s^3)F(a+s),\qquad 1\le j\le N.
$$

Take their determinant on $1,z,\ldots,z^{2N-1}$ and normalize the leading coefficient of $x^{2M}$ to one. Call it $\tau$. The answer is $u=2\partial_x^2\log\tau$. The fixed factors $(1+a s/2)^{-N}$ supply the phases.

**Theta identification.** Allow arbitrary odd log coefficients $b_{a,k}$ in the local multiplier, absorbing the fixed phases. Multiplication by a unit even in $s$ with constant one only adds earlier odd rows. In Abel coordinates based at infinity use the primitives $1/(k(z-a)^k)$ for odd gaps $k$. For $F=\prod_{l=1}^{2N-1}(z-r_l)$ the coefficient of $s^k$ in the local logarithm of $F$ is $-\sum_l 1/(k(r_l-a)^k)$. Thus the determinant vanishes on the Abel image with $b$ equal to those sums, hence on its closure. These primitives give the local differential bases by the residue criterion at each cusp. The Abel image closure is irreducible as the closure of the image of the irreducible symmetric product of the smooth locus. Its reduced theta equation has degree $2M$ by [Little, Theorem 2](https://arxiv.org/pdf/2404.15200#page=6). In each block a nonzero determinant term uses distinct Taylor orders of $F$ by alternating multilinearity, so the degree is at most $\sum_{j=1}^N(2j-1)-\sum_{k=0}^{N-1}k=M$ per block. Equality with nonzero coefficient follows from the Hermite basis and Wronskian below. Hence this is exactly theta up to scale.

At infinity the differential $-dz/(z-a)^{k+1}$ in $v=1/z$ is $v^{k-1}(1-av)^{-k-1}dv$. Its KP times $(x,iy,t)$ give precisely the odd coefficients of $xz+iyz^2+tz^3$ at $a$. This proves compatibility with [Little, Theorem 3](https://arxiv.org/pdf/2404.15200#page=6). Equivalently the determinant is the ordinary KP Wronskian of the odd coefficient extractions of $(1+a s/2)^{-N}e^{xz+iyz^2+tz^3}$, up to exponential gauge. Differentiation in $x$ inserts $z$, and the quadratic local term is even.

## 2. No real zero

Suppose a nonzero $F$ is in the kernel. Write $F^*(z)=\overline{F(-\bar z)}$. Consider

$$
R(z)=\frac{F(z)F^*(z)}{(z^2-1)^{2N}}.
$$

At $a+s$, multiply the local expression defining the rows at $a$ by the conjugated one at $-a$ evaluated at $-\bar s$. Both have zero odd coefficients below $2N$. The exponentials cancel, and the remaining product is exactly $(1+a s/2)^{-2N}F(a+s)F^*(a+s)$. Thus the residue of $R$ vanishes at each cusp, since the missing coefficient is that of $s^{2N-1}$ and the omitted factor is $(2a s)^{-2N}$. Close the imaginary axis in the right half-plane. The arc contributes zero in the limit since $R=O(z^{-2})$ or better. Consequently

$$
0=\int_{-\infty}^{\infty}\frac{|F(ir)|^2}{(1+r^2)^{2N}}\,dr,
$$

a contradiction. Conjugating the matrix exchanges the cusp blocks after $z\mapsto-z$ and row and column signs, so its conjugate differs by a constant sign. Monic normalization makes it real. Nonvanishing and the positive leading coefficient give strict positivity everywhere.

## 3. Large-time centers and profiles

Let $h_m(w,T)=[s^m]\exp(ws+Ts^3)$, zero for negative indices. Set

$$
A(w,T)_{jk}=h_{2j-1-k}(w,T),\qquad j=1,\ldots,N,\quad k=0,\ldots,N-1.
$$

Write $Q(w,T)$ for its determinant normalized monic in $w$. It is weighted homogeneous of degree $M$ for weights $1,3$. At $T=0$ it is a Wronskian of monomials of distinct degrees $1,3,\ldots,2N-1$, hence the normalization exists.

**Simple roots.** The [KP Wronskian identity](https://arxiv.org/pdf/solv-int/9607002#page=5) applies on inserting $e^{Ys^2}$ in the generating series, as the rows obey the second and third heat flows. This insertion leaves the determinant unchanged by lower triangular row operations. Thus $(D_w^4-4D_wD_T)Q\cdot Q=0$. A root of multiplicity $m\ge2$ at fixed $T\ne0$ persists locally with that multiplicity by scaling $w$ with $T^{1/3}$. The mixed term has order at least $2m-2$ there, whereas the fourth derivative term has leading coefficient $12m(m-1)$ times the squared local leading coefficient at order $2m-4$. This is impossible.

**First correction.** Use the Hermite basis $F_{a,k}$ whose Taylor truncation through order $N-1$ is $s^k$ at $a$ and zero at $-a$. These polynomials exist by coprimality of the two powers. Put $L=|t|^{1/3}$, $T=\operatorname{sign}t$, $w=Z/L$, $\epsilon=1/L$. Divide rows by $L^{2j-1}$ and multiply columns by $L^k$. Up to the constant normalization, the resulting determinant is $L^{-2M}\tau$. Its leading matrix is block diagonal with $A(w,T)$ and $A(\bar w,T)$.

Within each diagonal block the order-$\epsilon$ correction for $k<N-1$ is $-Na/2$ times the next leading column. Remove it by adding $\epsilon Na/2$ times the next column, in increasing order. For the final column,

$$
F_{a,N-1}(z)=(z-a)^{N-1}((z+a)/(2a))^N,
$$

so the multiplier cancels exactly at its own cusp. At the opposite cusp this column begins with $s^N(-2a)^{N-1}/(2a)^N$. Thus only the two off-diagonal final columns contribute at first order. Their constants multiply to $-1/4$, and their vectors are the next columns $h_{2j-1-N}$. Replacing the final column by this vector differentiates the block determinant, since differentiating any earlier column repeats its neighbor.

It follows by determinant expansion that

$$
L^{-2M}\tau=|Q(w,T)|^2+\epsilon^2\left(\tfrac14|Q_w(w,T)|^2+
2\Re(B(w,\bar w,T)\overline{Q(w,T)})\right)+O(\epsilon^3).
$$

Here the two cross columns enter with a transposition sign. A single second-order diagonal correction leaves the other block intact, accounting for the term with a polynomial $B$ (or equivalently take the real part of the sum of the two conjugate contributions). The expansion is polynomial, hence differentiable uniformly on compact sets.

For each root $r$ of $Q(\cdot,T)$ set $Z=Lr+\xi$. Dividing $\tau$ by $L^{2M-2}|Q_w(r,T)|^2$ gives $|\xi|^2+1/4+O(L^{-1})$ with all fixed derivatives on bounded sets. The limiting profile is

$$
U(\xi)=4\frac{1/4+(\Im\xi)^2-(\Re\xi)^2}{(|\xi|^2+1/4)^2}.
$$

It has a nondegenerate maximum of height 16 at zero. Each center therefore has a peak displaced by $O(L^{-1})$ in physical coordinates. For uniformity, on bounded $w$ let $d$ be the distance to the nearest root. For $d\ge K/L$ with $K$ large the scaled determinant is bounded below by $c d^2$, its first real derivatives are $O(d)$ and its second derivatives are bounded. Hence $u=O((Ld)^{-2})$. For large $|w|$ the leading monomial $|w|^{2M}$ dominates uniformly since all other spatial degrees are lower with bounded coefficients, giving $O((L|w|)^{-2})$. Taking $K$ large then $L$ large proves uniform convergence to the sum of the translated profiles.

**Follow-up.** [Axis count, curved rows through order 40 and a straight-strip obstruction](little-rows.md).

## 4. Ten lumps

![Numerical field from the full determinant at t=125 in scaled coordinates](little-ten.png)

Numerical illustration from the full polynomial at finite time. The bounds below concern the asymptotic centers.

For $N=4$ and positive time the monic polynomial is $w^{10}-45w^7-4725w$. The following centers have certified complex error below $0.001$ in the **limiting scaled** plane. Negative time reflects the set through zero.

| Count | Real coordinate | Imaginary coordinates |
|---:|---:|---:|
| 1 | 3.6121 | 0 |
| 2 | 1.8272 | ±1.1432 |
| 3 | 0 and 0.0765 | 0 and ±2.1540 respectively |
| 4 | −1.9037 and −1.8060 | ±1.0108 and ±3.1282 respectively |

In physical coordinates use $x=-3t+L\Re r$, $y=L\Im r/2$. The rows are approximate, with distinct real parts even within a row.

[Exact check](../checks/check_little.py) uses disjoint rational disks. In each disk the linear Taylor term dominates the sum of all others on its boundary by rational bounds on complex moduli. Rouché gives one root each. Separately the monomial determinant passes the full bilinear KP identity for $N=1,2,3,4$, the leading weighted terms and first cross correction through these orders, and [Little (12)](https://arxiv.org/pdf/2404.15200#page=9) at $N=2$ with phases $(8,-11,-8,11)$ in his base-point convention.

**Review request.** Check the Abel sign, contour, Hermite column operation, mixed derivative at a moving multiple root and uniform exterior estimate independently. The all-order row question reduces to the geometry of these scaled Yablonskii–Vorob’ev roots. No claim of exact collinearity, a finite-time peak count, or priority.
