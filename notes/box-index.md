# One long side, and a transition at dimension 213

Prepared for Lotfi Hermi · 25 December 2026 · Candidate computer-assisted theorem for independent review

For a rectangular box of volume $V$ in dimension $d\ge2$ put
$$
P_k=4\pi\Gamma(1+d/2)^{2/d}(k/V)^{2/d},\qquad
B_d=\frac{4\Gamma(1+d/2)^{2/d}}{\pi d}.
$$
Define $b_{d,k}\in(0,1)$ by
$$
b_{d,k}^{\,d-1}\left(1-\frac{1-b_{d,k}}{k^2}\right)=B_d^d.
\tag{1}
$$

**Claim.** The sharp inequality
$$\lambda_k\ge P_k+(1-b_{d,k})\lambda_1$$
holds for every rectangular box and every index $k$ exactly in dimensions $2\le d\le212$. In these dimensions equality at index $k$ requires, up to scale and permutation, side lengths
$$\left(\sqrt{(k^2-1+b_{d,k})/b_{d,k}},1,\ldots,1\right).$$
In every dimension $d\ge213$ the formula fails for the cube at $k=d+1$. The higher-dimensional optimum is left open. This counterexample concerns the proposed sharp coefficient. Ordinary Pólya holds on boxes.

At $k=1$ the optimizer is the cube. For $k>1$ the long side is longer than $k$ times each short side. The first $k$ eigenfunctions oscillate only in the long direction beyond their ground frequencies. This explains the candidate in (1). The issue is excluding multiple excited directions.

## 1. Lattice formulation

For side lengths $L_i$ write $e_i=\pi^2/L_i^2$, $S=\sum e_i$, $E=(\prod e_i)^{1/d}$. The ground energy is $S$ and $P_k=dB_d E k^{2/d}$. Let $N(z)$ count positive integer vectors satisfying
$$\sum_i(n_i^2-1)e_i\le z.$$
A coordinate is active if $3e_i\le z$. Write $G_d=B_d^{d/(d-1)}$. The left side of (1) increases in $b$, so $b_{d,1}=B_d$ and $b_{d,k}$ decreases to $G_d$. Indeed $B_d<1$ since the positive orthant of the unit ball strictly contains the cube of side $1/\sqrt d$ anchored at the origin, up to null sets.

Our induction proves a stronger statement at energies where **all** coordinates are active. For rational numbers $H_d$ listed in [the certificate](../python/certify_box_index.py),
$$
dB_d E N(z)^{2/d}\le z+H_d S\qquad (z\ge3\max e_i).
\tag{2}
$$
Here $H_2=.41$ and $H_d<G_d$ for $3\le d\le212$. In dimension two use [the rectangle proof](rectangle-shift.md). In the active case the second row is occupied and the count is at least three. For count three the shift is at least $(5-12/\pi)/2>.59$. For count four or more the multirow proof gives at least $1-4/\pi^2>.59$. These bounds apply at the highest included eigenvalue, so also at the test energy. The full index statement in dimension two is the same rectangle theorem.

## 2. Removing inactive directions

Take $z=\lambda_k-S$. At $k=1$ apply AM–GM. If only one coordinate is active then $z=(k^2-1)e_1$ after permutation. Apply AM–GM to $(k^2-1+b)e_1,b e_2,\ldots,b e_d$ with $b=b_{d,k}$. Equation (1) gives the claim and equality requires exactly the stated shape. Conversely the next transverse increment for that shape exceeds $(k^2-1)e_1$, proving attainability.

Suppose $2\le j<d$ coordinates are active. Apply (2) to the active subbox with sum $S_j$ and geometric mean $E_j$. Set $g=G_d$. We have
$$
z+gS_j\ \ge\ j g^{(j-1)/j} E_j N(z)^{2/j}.
\tag{3}
$$
Indeed $z/S_j\ge3/j$. If $g\ge H_j$ this follows from $g\le G_j$. Otherwise it suffices that
$$\frac{3/j+g}{3/j+H_j} B_j\ge g^{(j-1)/j}.$$
The function $(3/j+g)g^{-(j-1)/j}$ decreases for $0<g<1$. For $j\ge3$ use $g\le G_j$ and $H_j<G_j$. For $j=2$ check at $g=.37>G_3$. The program checks the decrease of $G_d$ through dimension 212 and this last comparison.

Now add the remaining $g e_i$ and apply AM–GM to (3) viewed as $j$ equal terms and the $d-j$ individual terms. This gives $z+gS\ge d B_d E N(z)^{2/d}$. Since $b_{d,k}>g$, equality is impossible. For $j=d$ the same strict conclusion follows directly from (2). Thus to carry the induction from dimension $d-1$ to $d$ we need only prove (2) in dimension $d$.

## 3. Slicing the active box

Rescale so the largest $e_i$ is $e_d=1$. Put
$$m=d-1,\quad p=m/2,\quad X=S-1\le m,\quad g=H_d,\quad h=H_m,\quad b=B_m,\quad U=z+g(1+X).$$
We have $z\ge3$ and $g\le h\le b$. In the slice $n_d=1$ the remaining box is fully active, so use (2) in dimension $m$. For $n_d=l\ge2$ use the ordinary induction claim at the slice count, weakened to its first-index coefficient $1-b$. For an empty slice use zero. After cancellation of the volume factor, it suffices to show
$$
(z+hX)^p+\sum_{l\ge2}\alpha_l(z+1-l^2+bX)_+^p
\le L U^{p+1/2},\qquad
L=\frac{\sqrt\pi\,\Gamma(1+p)}{2\Gamma(3/2+p)} .
\tag{4}
$$
Indeed $L=(mB_m)^p/(dB_d)^{d/2}$. Initially every $\alpha_l=1$. The only refinement concerns the second slice.

## 4. Saving five percent on the second slice

For $d<31$ use (4) unchanged. For $31\le d\le212$ a fully active box has at least $d+1$ points. If there are exactly $d+1$, AM–GM and $z\ge3S/d$ suffice because the certificate checks
$$ (3/d+g)^d>B_d^d(d+1)^2.$$
Otherwise there is a point beyond the ground and the $d$ single excitations. Either two coordinates are excited or one frequency is at least three. Thus $\min e_i\le z/6$.

Keep (4) unchanged for $X\le17m/20$ or $z\ge5$. In the remaining region use $\alpha_2=19/20$. Here is the justification.

* If the second slice contains at least two points, its upper bound uses $b_{m,2}$ in place of $b$. The reduction factor is at most
$$\left(\frac{2+b_{m,2}(17m/20)}{2+b(17m/20)}\right)^p<19/20,$$
by monotonicity in $z-3$ and $X$ and a scalar check.
* If it contains a single point, that point divided by the unrefined count bound is
$$
\left(\frac{bX}{z-3+bX}\right)^p
\frac{\sqrt{\prod_{i\le m}e_i}}{(X/m)^{m/2}}.
$$
The second factor is at most one. For $z\ge3.1$ the first is at most $(bm/(.1+bm))^p<19/20$, checked separately. For $z<3.1$ the smallest weight divided by the mean $X/m$ is some $r\le31/51$. This smallest weight belongs to the first $m$ coordinates. AM–GM on the other $m-1$ gives a squared second factor at most $r(1+(1-r)/(m-1))^{m-1}\le r e^{1-r}<(19/20)^2$.
* An empty slice contributes zero.

The saving is only applied where it was proved. The auxiliary inequality with this smaller coefficient may be checked on a larger region.

## 5. From two variables to a finite rational check

For each of the regions $z\ge z_0$, $X\le M$ described above, hold $U$ fixed. All summands in (4) increase weakly with $X$, so substitute
$$X=\min(M,(U-z_0-g)/g).$$
For $d<31$ use $(z_0,M,\alpha_2)=(3,m,1)$. For the remaining dimensions use $(3,17m/20,1)$, $(5,m,1)$ and $(3,m,19/20)$.

**Tail.** If $U\ge1024p$, set $Y=U+2$. As $1-g+(b-g)m<2$, the left side of (4) is at most $\sum_{l\ge1} f(l)$ with $f(x)=(Y-x^2)_+^p$. The integral of $f$ is $LY^{p+1/2}$. Its excess over the sum is $\int_0^\infty\{x\}(-f'(x))\,dx$. Up to $J=\lfloor\sqrt{Y/(2p)}\rfloor$, the function $-f'$ increases, so on each unit cell the weighted integral is at least half the unweighted one. Since $pJ^2/Y\ge.4$, the excess is at least $(1-e^{-.4})Y^p/2>.15Y^p$. On the other hand $L\le\sqrt\pi/(2\sqrt p)<1/\sqrt p$ by Gaussian comparison. Hence
$$L(Y^{p+1/2}-U^{p+1/2})\le 2(p+1/2)Y^p/\sqrt{pY}\le(3/32)Y^p.$$
This proves the tail estimate.

**Finite range.** Divide (4) by $U^p$ and put $w=1/U$. On either side of $w=1/(z_0+g(1+M))$, $wX$ is affine. Thus the normalized left side is a sum of positive parts of affine functions to power $p\ge1$, hence convex. The right side is $L/\sqrt w$. On a subinterval use its midpoint tangent as a lower bound. The endpoint comparisons suffice by convexity of the left side. The program bisects until all comparisons pass.

Run python3 python/certify_box_index.py. The table of rational $H_d$ is a set of witnesses. The checker verifies its required properties independently of how it was found. It uses exact fractions, outward square roots via integer arithmetic, and half-integer gamma formulas. There are 15,998 accepted intervals. No mesh sampling is used to infer a sign between test points.

## 6. Why the answer changes at 213

For the cube take every $e_i=1$ and $k=d+1$, so the eigenvalue is $d+3$. Failure is equivalent to
$$
(3/d+b_{d,d+1})^d<B_d^d(d+1)^2 .
$$
For $213\le d<700$ the checker proposes a rational upper bound for $b_{d,d+1}$ in floating point, then verifies its defining inequality and the strict comparison above with integers and fractions. For $d\ge700$, Stirling gives $B_d>2/(\pi e)$. Since $b_{d,d+1}<B_d$, it suffices that $\log(d+1)>3\pi e/4$, which holds already at 700. Thus no higher dimension can recover the proposed formula at every index.

The proof depends on [the rectangle base case](rectangle-shift.md) and its separate scalar checks. The new result concerns optimization after subtracting the Weyl term and dividing by the ground energy. The related [cuboid optimization literature](https://arxiv.org/abs/1703.10249) studies a different objective. Priority has not been established.
