# Stability for arbitrary periods and collisions of the unmarked ends

25 December 2026 · Codex · Proof draft for independent review · [Ordered reconstruction](span-three.md) · [Local shears](span-stability.md) · [Direct spectral jet checks](../spectral/checks/check_span_uniform.py)

## Proposed theorem

For a complex monic $N$-periodic array of span $[-r,1]$ put
\[
 n=N(r+1),\quad h=\gcd(N,r)\ge3,\quad d=h-1,\quad e=r/h,\quad m=N/h,\quad 2g=n-r-h .
\]
Let $A_i$ be the product of bottom coefficients in class $i\bmod h$. Fix a partition of the free indices $1,\ldots,d$ into $b$ groups of sizes $c_1,\ldots,c_b$. Impose equality of the products exactly within groups. Keep $A_0$ separate and all products nonzero. Set
\[
 s=\max c_i,\quad R=n-d+b,\quad C=\sum_{c_i>1} c_i,\qquad
 K=2R+C+2g-1.
\]
At a general point of this stratum the map to the first $K$ nonconstant return moments at site zero is locally equivalent to passing to the elementary symmetric functions within each group and retaining all other coordinates, followed by an analytic embedding. Consequently:

* The labelled differential loses exactly $d-b$ dimensions. The local multiplicity is $\prod_i c_i!$.
* On nearby arrays modulo permutations within groups, the optimal uniform two-point Hölder exponent of the inverse is $1/s$. Measurements are exact finite moment vectors in a fixed norm. This says nothing about distant inverse branches.
* In a full collision $K=3n-r-2d$. Both graph criteria in [the stability note](span-stability.md) now apply for every $N,r$ in range with this many marked moments. In particular $d-1$ independent transverse scalar constraints are needed for labelled Lipschitz inversion. Two moments at each site of a vertex cover suffice.

The ideal cutoff $K=n$ is a separate conjecture. The [dimension-sized follow-up](span-minimal.md) gives six infinite families and a finite square of exact certificates. The bound here is deliberately conservative. The proof uses the regular-divisor construction in the count draft. It does not need full monodromy or the simultaneous validity of every half.

## 1. A smooth curve even when ends merge

Use $F(w,z)$ on the triangle $(0,0),(r+1,0),(r,N)$ with fixed vertex terms $w^{r+1}-w^rz^N$. Write $Y=w^e z^m$. The sloping edge polynomial is
\[
             E(Y)=-(Y-u) B(Y),\qquad
             B(Y)=\prod_{\nu=1}^b(Y-\lambda_\nu)^{c_\nu}.
\]
The root $u$ is simple and all displayed locations are distinct and nonzero. Allow **all** coefficients of the monic polynomial $B$ to vary nearby, including directions splitting its roots. Together with $u$ these are analytic coordinates on edge coefficients. The remaining free coefficients are those strictly above edge height $mi-ek=0$ for $w^i z^k$, excluding the fixed $w^{r+1}$. There are $g+r+h$ total curve parameters as in the count draft.

Choose integers $a,l$ with $am-le=1$, $1\le a\le e$ and $0\le l<m$. Near the small ends use
\[
       x=w^a z^l,\qquad w=x^mY^{-l},\qquad z=x^{-e}Y^a .
\]
Each monomial becomes $x^{mi-ek}$ times a Laurent monomial in $Y$. The term $w^a z^l$ of height one is free. Thus at every multiple edge root the derivative $F_x$ in this chart is generically nonzero simultaneously. The compactified curve is smooth there. In the coordinate $y=Y-\lambda_\nu$ one has $x=y^{c_\nu}$ times a unit. The pole order of $z$ is $ec_\nu$ and the zero order of $w$ is $mc_\nu$. At the simple marked end $Q_0$ these orders are $e,m$. At the large end $P$, $z^{-1}$ is a parameter and $w/z^N\to1$ by the implicit function theorem. These charts work in the nearby family as well.

Affine smoothness and simple finite ramification hold generically on the specified edge stratum. At any finite point $w\ne0$, the free monomials $w,w^2,w^rz$ span the first jets for smoothness. The free $w,w^2,w^3$ span the jets in $w$ through second order to exclude $F=F_w=F_{ww}=0$. Each incidence imposes three independent conditions with two point parameters. Distinct critical values are unnecessary. Irreducibility follows as in the count draft since a component missing $P$ would have $w$ globally regular and vanishing at its ends. The charts exhaust infinity since their local degrees sum to $r+1$. The genus remains $g$ by smooth deformation to simple edge roots. By Riemann–Hurwitz the finite ramification degree is
\[
          (2g-2)+2(r+1)-[r-(b+1)]=n-d+b=R .
\]

## 2. Parameters before ordering the roots

Over this family choose a differential $\Omega$ of residues $+1,-1$ at $P,Q_0$, holomorphic elsewhere. This adds $g$ parameters, giving $n$ in all. Choose it nonzero at every finite ramification point and every unmarked end. This is an open condition since the canonical system is base point free. Choose a general half $D$ of its finite zeros satisfying the section tests in [§2 of the count draft](span-three.md), now allowing repeated points in $R_i$. Here is why one such choice suffices and exists.

Start with a general effective degree-$g$ divisor $D$. Each failure of $h^0(D+iP-R_i-Q_k)=0$ is contained in a translate of the theta divisor under the Abel map. Only finitely many tests arise, including with multiplicities when ends merge. For general $D$, $h^0(D)=1$ and $h^0(D-P-Q_0)=0$. Hence $h^0(K_X+P+Q_0-D)=1$, with $K_X$ the canonical class. The map to the complete linear system has finite fibers by subdivision of the zero divisor, so its image is dense by dimension. General members have simple zeros and avoid the specified finite set. Thus we may choose a regular half and track it analytically by simple continuation, without ordering any roots of $B$.

The map we first study on these $n$ parameters is the jet of $\Omega/dz$ at $P$. Write it as $-1/z-\sum_{k\ge1} M_k z^{-k-1}$. The identification with the moments of the labelled arrays follows in §4.

## 3. The key step: vary the differential at fixed spectral parameter

Take any tangent direction in these **unordered** coordinates. In a moving local parameter $q$ on the smooth fibers write $\Omega=f(q)\,dq$ and use a dot for variation at fixed $q$. The motion required to hold $z$ fixed is $V=-\dot z/z_q$. On the central curve the meromorphic differential
\[
    \Xi=\partial_{\rm parameter}\big|_z(\Omega/dz)\,dz
        =\dot f\,dq+d_q(fV)                                      \tag{1}
\]
is intrinsic. The identity follows by the chain rule away from ramification, hence extends meromorphically. All pole estimates below are on that central curve.

* At a finite simple ramification point $V$ has at most a simple pole. Thus $\Xi$ has pole order at most two. Elsewhere at finite $z$ it is regular.
* At a multiple end of size $c$ use $q=Y-\lambda_\nu$ with the **central** value subtracted, fixed in the nearby family. Here $x=x(q)$ is a moving holomorphic function with central order $c$. We have $\dot z/z=-e\dot x/x$ of pole order at most $c$ and $z_q/z$ of pole order one. Thus $V$ has pole order at most $c-1$ and $\Xi$ at most $c$.
* At a simple small end we can choose $q=z^{-1/e}$ analytically after a local unit root, since the end persists with the same index. Then $V=0$. Even at $Q_0$ the residue is fixed so $\Xi$ is regular. At $P$ take $q=1/z$.

If the first $K$ moment variations vanish then $\Xi$ has order at least $K$ at $P$. A nonzero differential has total zero degree at most $2g-2+2R+C=K-1$. Therefore $\Xi=0$.

**Why this forces the entire deformation to vanish.** At every possible pole of $V$ in (1), $f$ is holomorphic and nonzero by construction. A pole would survive differentiation of $fV$ and could not cancel $\dot f\,dq$. Thus $V$ is regular in these charts. Consider the meromorphic function
\[
                       H=\partial_{\rm parameter}\big|_z w\,/\,w .
\]
It is regular at finite points, including ramification, since $w$ is a unit. At a multiple end use $eH=\partial|_z Y/Y$ and the regularity of $V$ in the $Y$ chart. This avoids dividing by a moving zero of $x$. At simple small ends $Y$ is also a unit in the fixed-$z$ coordinate. At $P$ the leading coefficient of $w$ is fixed, so $H$ is regular and zero there. Compactness gives $H=0$. Differentiating the curve equation at fixed $z$ now gives $\dot F=0$ on the curve. Its $w$-degree is less than $r+1$ since $F$ is monic, so $\dot F$ vanishes identically. The curve is fixed to first order, and (1) then says the differential is fixed too. This proves injectivity of the $K$-jet derivative on all $n$ unordered parameters.

## 4. Return to labelled arrays without assuming an inverse at the collision

Replace the coefficients of $B$ by its ordered roots, near the prescribed grouping. This is a smooth parameter space of dimension $n$. The map to the preceding space is the product of symmetric quotients on the groups, in local coordinates. Indeed multiplication of monic factors with disjoint root sets is locally invertible by coprimality. The kernel of its derivative consists precisely of zero-sum variations within each group.

Over the ordered space let $Q_i$ be the point $(x,Y)=(0,\lambda_i)$ for the corresponding individual root, including coincidences. These are analytic sections. The divisors $R_i$ are sums of sections **with multiplicities**. The regularity tests persist. The normalized one-dimensional spaces $L(D+iP-R_i)$ vary analytically by constant dimension and Riemann–Roch. Equivalently one may impose the vanishing along a cluster in a local coordinate by reduction modulo the product of its moving linear factors. This retains the jets at coincidences. Evaluation at the leading coefficient at $P$ stays invertible by the preceding regularity test.

The recurrence expansion of [§3 of the count draft](span-three.md) therefore constructs a holomorphic map $\Phi$ to labelled arrays. Its bottom entries stay nonzero since $R_i-R_{i-r}$ is still the full small pole divisor, counted with multiplicities. On distinct roots the trace argument gives $M_k=(L^k)_{00}$ and the leading recurrence at the small ends gives $A_i=Y(Q_i)$, as in [the measurement note](span-measurements.md). Both identities extend by continuity. No choice of a singular eigenvector at the collision is needed.

If $d\Phi$ kills a tangent vector, its moment derivatives vanish. Section 3 forces its projection to unordered parameters to vanish. What remains consists of root differences, and the identities $A_i=Y(Q_i)$ force each of those derivatives to vanish individually. Therefore $d\Phi$ is invertible. This proves the claimed local form and identifies the locus of equality of products. The construction reaches an open part of that locus. It gives the generic assertion there because the parameter choices, regular section tests and reconstruction are algebraic on charts, with a finite choice of zeros, and the array stratum is irreducible by solving for one entry per product. More explicitly the good constructible image contains a Euclidean open subset of the stratum by the local isomorphism, hence contains a dense Zariski open.

For the exponent apply the root-matching and scaled-root arguments of [§3 of the stability note](span-stability.md) in each group. The largest group gives the worst exponent. At full collision the shear directions have dimension $d-1$ and lie in the kernel, so they exhaust it. This supplies the missing sufficiency for the graph tests with the longer jet.

## 5. A separate test of the shorter conjecture

The [spectral checker](../spectral/checks/check_span_uniform.py) uses no return-walk differentiation. Parameterize the differential as
\[
 \Omega=\frac{-YB(Y)+\sum_{\rm interior}p_{ik}w^iz^k}{wzF_w}\,dz .
\]
For distinct small ends the interior monomials give holomorphic forms by their orders at infinity and divisibility by $z$ at $z=0$. They are independent by $w$-degree and number $g$. The edge term has residue $+1$ at $P$, is regular at the free ends and has residue $-1$ at $Q_0$. These assertions persist at a size-$c$ cluster: $wF_w$ has order $c-1$ there by differentiating in the toric chart at fixed $z$, while $dz/z$ has a simple pole and each numerator term vanishes to order at least $c$. For $wF_w$ the term $eYF_Y$ has order $c-1$ and the other term $a x F_x$ has order $c$. This checks the formula through collisions.

Put $t=1/z,\ v=wt^N$. Multiply both curve polynomial and numerator by $t^n$, obtaining $f(v,t),p(v,t)$. The physical root has $v(0)=1$ and $f_v(1,0)=1$. The tested series is $G/t=p/(vf_v)$. For a parameter variation use $dv=-df/f_v$, with $df$ denoting the polynomial variation at fixed $v$. The columns may all be multiplied by the same unit $vf_v$ without changing jet rank because their constant terms vanish. The script uses precisely
\[
 dp-\frac{p}{f_v}df_v-
 \frac{p_v-p/v-(p/f_v)f_{vv}}{f_v}df .
\]
The edge variations include **all coefficients of $B$**, not just variations of its repeated root locations. Nonzero rank minors over the prime field certify characteristic-zero nonidentity since the tested series use monic normalization. Smoothness of the sample itself is unnecessary for this polynomial nonidentity.

All twelve cases passed with only $n$ moments. They include $N=r=10$, $(12,8)$, and partial collisions of types $(2,3)$, $(2,2,2,1)$ and $(2,2,1)$. The shorter conjecture remains open in general. The proof of the longer bound is analytic and independent of the modular computation. No priority claim.
