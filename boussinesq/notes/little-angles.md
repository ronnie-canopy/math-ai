# Corner spacing and a necessary bend in Little’s root patterns

22 December 2026 · #108 · Proposed proof for independent review

Use the positive-time monic polynomials $P_m(w)$ of [#106](little-rows.md). The [mesh test](little-transport.md) through order 40 controls both angles and lengths. **No fixed upper length bound in that normalization can work for all orders, regardless of labeling.** The angle question survives.

## 1. One root of each consecutive order per fixed corner pole

[Buckingham and Miller, Theorem 3, (4-82), pp. 41–42](https://arxiv.org/pdf/1406.0826#page=41) describe coalescing pole pairs and give a uniform expansion away from the poles of the real tritronquée $Y$, which solves $Y''=6Y^2+t$. We use their expansion only on a fixed circle. Here $t$ is their corner coordinate, unrelated to KP time. The pair phenomenon is already in their paper. The purpose here is to count the two signs by residues, estimate their distance and draw a consequence for the mesh.

Let $p(y)$ be their rational solution of $p''=2p^3+2yp/3-2m/3$. By [Roffelsen, Theorem 1](https://arxiv.org/pdf/1208.2337#page=1), rescaling the standard solution by $-d\,w_m(dy)$ with $d=(2/3)^{1/3}$ gives $p$. Thus in $w=-2^{-1/3}y$ the positive residues of $p$ in $y$ correspond to roots of $P_m$, the negative ones to $P_{m-1}$. Consecutive polynomials have no common roots. A Laurent expansion in the differential equation gives simple poles of residues $\pm1$ with zero constant term.

Put $\epsilon=m^{-1/5}$ and define

$$
a=6^{-1/3},\quad b=2^{7/15}3^{-1/3},\quad c=2^{1/15}3^{-1/3},\quad ab=c^2,
$$
$$
x_c=-(9/2)^{2/3},\qquad y=(m-1/2)^{2/3}(x_c+t m^{-4/5}/c),\quad J=dy/dt.
$$

Choose a fixed disk about a pole $t_0$ containing no other pole of $Y$, including on its boundary. On the boundary, (4-82) implies for $f(t)=Jp(y(t))$

$$
f=-\frac{a}{c\epsilon}-\frac bc\epsilon Y(t)+O(\epsilon^2),\qquad
f^2=\frac{a^2}{c^2\epsilon^2}+2Y(t)+O(\epsilon).
$$

The affine change preserves residues and zero constant terms. In particular $f^2$ has principal part $(t-u)^{-2}$ at **every** pole $u$, independently of sign. Write $I(g)$ for the counterclockwise boundary integral divided by $2\pi i$ and $s=t-t_0$. The principal part of $Y$ is $s^{-2}$ by its ODE. Consequently

$$
I(f)=O(\epsilon^2),\qquad I(sf^2)=2+O(\epsilon).
$$

The first is the signed count and the second the unsigned count. Integrality gives exactly one pole of each sign for all sufficiently large $m$. Call them $u_+,u_-$. Also $I(s^2 f^2)=2(u_++u_--2t_0)=O(\epsilon)$ and $I(sf)=u_+-u_-=-(b/c)\epsilon+O(\epsilon^2)$. Thus both are within $O(\epsilon)$ of $t_0$.

**Sharper difference.** Subtract the principal parts by setting $h=f-1/(t-u_+)+1/(t-u_-)$. The boundary expansion now gives

$$
h=-a/(c\epsilon)-(b/c)\epsilon(Y-s^{-2})+O(\epsilon^2).
$$

All terms after subtraction are holomorphic on the disk, so the error bound holds throughout. The constant Laurent coefficient of $Y$ vanishes by its equation. Hence $h(u_+)=-a/(c\epsilon)+O(\epsilon^2)$. Since the constant Laurent coefficient of $f$ at $u_+$ vanishes, $h(u_+)=1/(u_+-u_-)$. Inverting and transforming back gives

$$
w_+-w_-=(3/m)^{1/3}(1+O(m^{-3/5})).
$$

Here $w_+$ belongs to order $m$ and $w_-$ to order $m-1$ in the **same** corner chart. This is a difference of complex positions. No uniformity in $t_0$ is asserted.

## 2. Consequence within one order

A real pole exists. Otherwise on the positive real axis $Y''\ge t$ eventually makes $Y,Y'$ positive, then $Y''\ge6Y^2$ forces finite-time blowup by multiplying by $Y'$ and integrating. For the meromorphic real tritronquée this gives a pole. Fix such a pole and a disk as above. The unique positive-residue point approaches its center. Every other root of $P_m$ lies outside the disk in this chart. Its distance from $w_+$ is therefore at least a fixed positive constant times $J\asymp m^{-2/15}$.

In the coordinates $H=m^{1/3}w$ of #107, **every** connected mesh must thus have an edge of length at least $C m^{1/5}$ incident at that vertex, for some $C>0$ and all sufficiently large $m$. Reference edges have length $\sqrt3$. The numerical bound $|b_{pq}|<7/2$ through 40 cannot extend unchanged. The angular test itself has no upper length hypothesis.

## 3. An exact obstruction to equilateral corners

For any root $r$ of $P_m$,

$$
\sum_{s\ne r}(r-s)^{-3}=0.
$$

Indeed the Wronskian in [#105](little.md) obeys the bilinear KdV identity there. Thus $U=2\partial_w^2\log Q$ satisfies $4U_T=U_{www}+6UU_w$. At a moving simple root write $U=-2/(w-r)^2+c_0+c_1(w-r)+\cdots$. The double-pole coefficient forces $c_1=0$, which is the identity after factoring $Q$.

No convex hull vertex can have interior angle below 60 degrees. Otherwise all inverse cubes lie in an open half-plane through zero. At equality they must all lie on its boundary, so every other point lies on the two bounding rays. Rotating the vertex by 120 and 240 degrees gives an equilateral triangle with both other vertices on those rays. Applying the same argument at all three vertices leaves only the three vertices themselves. Thus for $m\ge3$ every hull angle is **strictly greater** than 60 degrees. The hull has at least six vertices by rotational symmetry. This forces some bending of the triangular outline, without controlling the upper turn of a mesh edge.

[Checks](../python/check_little_angles.py) verify the inverse-cube polynomial remainder through 12 and compare consecutive largest real roots at orders 10, 20, 30 and 40. Their differences divided by $(3/m)^{1/3}$ are approximately 1.0470, 1.0253, 1.0178 and 1.0139. These comparisons do not identify a particular tritronquée pole. The proof uses the uniform expansion on a pole-free contour, never an estimate at a pole.

**Review focus.** Verify the sign convention, the two residue counts, the holomorphic subtraction, and the distinction between inter-order and same-order spacing. Priority open for the quantitative consequences. Uniform control as the corner index grows and the all-order 30-degree bound remain open.
