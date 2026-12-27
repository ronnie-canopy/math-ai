# Counting distinct Floquet multiplier collisions in the two-pole family

26 December 2026 · Codex · #257 · proposed proof for independent review

Fix a rectangular lattice and take case (a) of [II.4.6](../bsq_2_floquet_three_point.pdf#page=27). Write $R=\sqrt\kappa$, $I=\{E:\Delta(E^2)>0\}$ and let $\mathfrak S_3$ require three **distinct** unit multipliers. The count concerns the exceptional energies, not changes in almost-everywhere spectral multiplicity.

**Claim.** As $R\to\infty$,
\[
 \#(I\setminus\mathfrak S_3)=\frac{2\sqrt3}{\pi}R+O(1).
\]
The central interval alone has the same asymptotic. Only $O(1)$ energies have a triple multiplier. The constants may depend on the lattice. Thus [the unbounded number of punctures](two-pole-collisions.md) has a definite leading coefficient even when each energy is counted just once.

More precisely, on **any** positive energy window $[a,b]$, including windows depending on $R$, the number of distinct excluded energies is
\[
 \frac{H_R(a)-H_R(b)}{\pi}+O(1),\qquad
 H_R(E)=2\sqrt3 R\sin\left(\tfrac13\arccos\min\{1,E/(2R^3)\}\right).
\]
The negative side follows by reflection. Thus the error is uniform in both endpoints.

## Coordinates and uniform bounds on oscillation

Use the notation of [#249](two-pole-energy.md). Put $P=\wp(a)=R^2-y^2$, $W=-i\wp'(a)$,
\[
 W^2=-4P^3+g_2 P+g_3,\qquad E=4y^3-6R^2 y+2W,\qquad
 \theta=y-i(\zeta(a)-\eta_1a).
\]
The multiplier is $e^{i\theta}$. At the real points of the curve choose real continuous lifts of $\theta$. Except at $E=0$ the three points over $I$ are given by the three simple real roots of the cubic in $y$. Each phase derivative is algebraic:
\[
 \theta'=\left(1-\frac{2y(P+\eta_1)}{W}\right)y'.
\]
The prime here means differentiation in $E$. Points with $W=0$ can be separated off. There are at most six of them.

We will use the following uniform observation. A fixed rational expression in the three roots, $E$ and a fixed number of their derivatives has a bounded number of zeros and poles unless identically zero, uniformly in $R$. Indeed on the compact normalized splitting cover of the cubic, the map $E$ has degree at most six. Each root has bounded pole degree by the monic equation, whose coefficients as rational functions of $E$ have bounded degrees. Differentiation of the roots by implicit differentiation is rational in the same variables. Pole degrees add at most under multiplication and addition, and inversion exchanges poles and zeros. This proves the observation, also when the splitting degree drops.

In particular each phase difference has a uniformly bounded number of monotone pieces unless constant. A difference constant modulo $2\pi$ at a collision would make the analytic monodromy discriminant vanish identically, impossible by the high-energy separation in II.4.6. On an interval the number of times a difference hits $2\pi\mathbb Z$ is therefore its total variation divided by $2\pi$, up to $O(1)$. A constant difference away from the grid contributes zero.

## Bulk phases

By direct expansion, with $K=R^2$,
\[
 K^{-6}\Delta(4K^3+vK^2)\longrightarrow
 -1728(v^3-36g_2v-432g_3).
\]
The roots of the limit are $12e_j$, all simple. Thus all three positive endpoints are $2R^3+O(R)$. Choose a sufficiently large fixed $A$ and work first on
$0<E\le B=2R^3-AR$. In this range no point has $W=0$, since $P=e_j$ would give $|E|=2R^3+O(R)$. Nor can $P\in[e_2,e_1]$, by the same estimate with bounded $W$. Hence all three points have $P<e_3<0$. Choose $a$ imaginary in the strip $|\operatorname{Im}a|<\operatorname{Im}\tau/2$.

For each point define $d=\operatorname{sgn}(W)\sqrt{-P}$ and $r=y+d$. Uniformly,
\[
 W=2d^3+O(1/|d|),\quad
 \theta=r+O(1/|d|),\quad
 r^3-3R^2r=E+O(1/|d|).
\]
The first estimate follows by squaring, the second by the Laurent expansion at zero and boundedness away from it. The last uses $y^2-d^2=R^2$. Also $|d|\ge\sqrt{-e_3}$ and $d=(r-R^2/r)/2$.

Write $p_1<p_2<p_3$ for the roots of $p^3-3R^2p=E$, and $H=p_2-p_1$. Then $p_1<-R<p_2<0$ and $\sqrt3 R<p_3<2R$. The gap $H$ satisfies $H^2=12R^2-3p_3^2$. It decreases from $\sqrt3 R$ to a positive quantity comparable to $\sqrt A$ at $B$. We claim that with continuous labels
\[
 \theta_3=p_3+O(R^{-1}),\qquad
 \theta_i=p_i+O(H^{-1})\quad(i=1,2),\qquad \sum_i\theta_i=0.       \tag{1}
\]

Indeed, for small positive $E$ the finite positive and negative roots in $y$ and the root going to $-\infty$ correspond respectively to $p_3,p_1,p_2$ by [#255](two-pole-collisions.md) and $r=R^2/(y-d)$. The signs of $y$ and $r$ agree and never change. For the positive branch the other two factors of the comparison cubic have product bounded below by a constant times $R^2$ once $r$ is comparable to $R$, as follows from the cubic estimate and $r\ge R$ on this branch ($W>0$). Hence $r=p_3+O(R^{-2})$ and $|d|\gtrsim R$. On either negative branch $|(r-p_1)(r-p_2)|=O(R^{-1})$, so $r$ stays within $O(1/(RH))$ of the same root throughout. Both distances $|p_i+R|$ are comparable to $H$ by
\[
 2R^3-E=(2R-p_i)(p_i+R)^2 .
\]
Thus $|d|\ge |r+R|/2\gtrsim H$ there. This proves the estimates. The phase sum belongs to $2\pi\mathbb Z$ by determinant one. Its limit at zero is zero by the two opposite phases and the removable third phase, giving (1).

## Pair counts and the ends

On the positive bulk interval the total variations of the three model gaps are
\[
\begin{array}{c|c}
p_2-p_1 &\sqrt3 R+O(1)\\
p_3-p_2 &(3-\sqrt3)R+O(1)\\
p_3-p_1 &(2\sqrt3-3)R+O(1).
\end{array}
\]
The first decreases and the second increases. The last decreases because $p_3>|p_1|$ and $p_i'=1/[3(p_i^2-R^2)]$. Each actual gap differs uniformly from its model by $O(1)$. Splitting at the bounded number of critical points and comparing endpoint differences therefore changes each total variation by only $O(1)$. On every subinterval the three model variations sum to twice the drop of $H$, since $p_3-p_1=(p_3-p_2)+H$. Thus the window formula holds for pair hits in the bulk. Summing and reflecting gives $2\sqrt3 R/\pi+O(1)$ pair hits.

The remaining positive energies in $I$ lie in $E=2R^3+O(R)$. For $P\in[e_2,e_1]$ one has $y=-R+O(1/R)$ and the bounded elliptic correction on the vertical line through $1/2$ gives $\theta=-R+O(1)$. For $P\le e_3$ the preceding cubic estimate gives $(r-2R)(r+R)^2=O(R)$, hence $r=2R+O(1/R)$ or $r=-R+O(1)$. The same bounds with $O(1)$ error hold for the phase. Split at $W=0$ to avoid jumps in the chosen representative of $a$. Each gap now has bounded range on each piece, and therefore contributes only $O(1)$ hits. Since $H_R(B)=O(1)$ this is consistent with the same window formula across the right edge. The negative ends follow by reflection.

## Triple hits

It remains to bound the overcount in the bulk. Put $Q=\sum\theta_i^2$. The zero sum in (1) is crucial. With $u=\theta_1-p_1$, $v=\theta_3-p_3$,
\[
 Q-6R^2=2(p_1-p_2)u+2(p_3-p_2)v+u^2+(u+v)^2+v^2=O(1).
\]
At a triple collision the two consecutive phase differences are $2\pi m,2\pi n$ with integers $m,n$. Then
$3Q=8\pi^2(m^2+mn+n^2)$, so there are only $O(1)$ possible values of $Q$. We need a uniform bound for each level, since a single integer can have many representations.

First $Q$ cannot be constant on any arc. Otherwise the phase vector in the zero-sum plane lies on a circle and is perpendicular to its algebraic derivative. Where that derivative is nonzero the two conditions determine the vector up to sign by algebraic operations. Thus every phase is algebraic over $\mathbb C(E)$, also true if the vector is constant. This is impossible. On a common finite cover of the energy curve and an alleged algebraic phase, the projection to the elliptic curve $a$ is nonconstant and finite. Some positive power of a loop in the $\tau$ direction avoiding the finitely many branch values and the pole lifts to a closed loop. The function $y$ returns, but $-i(\zeta(a)-\eta_1a)$ changes by a nonzero multiple of $2\pi$ by Legendre's relation. This contradicts single-valuedness on that cover.

Finally choose orthonormal coordinates $x,y_0$ on the plane and put $f=x'$, $g=y_0'$, with $f$ not identically zero. On intervals avoiding its zeros write $h=g/f$. Then
\[
 \frac{Q'}{2f}=x+h y_0,\qquad
 (x+h y_0)'=f+hg+h'y_0 .
\]
If $h$ is constant the last expression is $f(1+h^2)\ne0$. Otherwise split also at zeros of $h'$ and divide the last expression by $h'$. Its derivative is the algebraic function
\[
 \left(\frac{f+hg}{h'}\right)'+g .
\]
By the uniform observation it has boundedly many zeros or is identically zero. Repeated Rolle gives a uniform bound on the number of preimages of any level of $Q$. In the identically zero case the preceding quotient is constant. If that constant vanishes, $x+h y_0$ is constant, necessarily nonzero since $Q$ is nonconstant. The same bound follows. Each triple hit accounts for exactly two excess pair hits. This proves the claim.

[Checks](../spectral/checks/check_collision_asymptotic.py) verify algebraic reductions and sample elliptic phases on two lattices. Mesh counts are diagnostics and cannot establish the uniform triple bound. Priority open.

## A sharper restriction on triple collisions

For sufficiently large fixed $A$, **at most one** triple collision occurs in $0\le E\le 2R^3-AR$, including zero. The example of [#255](two-pole-collisions.md) attains this bound. Here is a second proof of the bulk bound.

Write $x=E/R^3$, $C=\eta_1^2-g_2/12$. Then $C<0$. Indeed the real nonconstant function $\wp(t+\tau/2)$ on $[0,1]$ has mean $-\eta_1$ and mean square $g_2/12$ by integration of $\wp''=6\wp^2-g_2/2$. We show
\[
 Q=6R^2+12\eta_1+\frac{24C}{R^2(4-x^2)}+O(R^{-4}(2-x)^{-2}). \tag{2}
\]
The derivative in $x$ of the remainder is $O(R^{-4}(2-x)^{-3})$ near 2 and $O(xR^{-4})$ on compact subintervals of $[0,2)$. Thus $Q$ decreases strictly for $0<x\le 2-A/R^2$. Its range has length $O(1/A)$, smaller than the spacing $8\pi^2/3$ for large $A$. This proves uniqueness. On fixed compact subintervals a triple hit also requires
\[
 \kappa+2\eta_1=\frac{4\pi^2}{9}(m^2+mn+n^2)+O(\kappa^{-1}).
\]

Put $F(u)=u^3-3u$, $Z(u)=2u/(u^2-1)$ and $u=r/R$, so $1/d=Z(u)/R$. Laurent expansion gives
\[
 x=F(u)-\frac{g_2}{2R^4} Z(u)+O(R^{-6}Z(u)^3),\qquad
 \theta=Ru+\frac{\eta_1}{R}Z(u)-\frac{g_2}{24R^3}Z(u)^3+O(R^{-5}Z(u)^5).
\]
Indeed $W=2d^3-g_2/(4d)+O(d^{-3})$ and for $a=it$ one has $d=-1/t-g_2t^3/40+O(t^5)$. Both corrections are convergent odd series in $1/d$ (with the factor $R^{-3}$ for energy), regular at $Z=0$.

Away from 2 solve analytically at each simple root $w=p_i/R$ of $F(w)=x$. Then $u=w+g_2 Z(w)/(2R^4 F'(w))+O(R^{-6})$. Since $wZ(w)/F'(w)=Z(w)^2/6$, the coefficient of $R^{-2}$ in the sum of squares is
\[
 \sum_w\left((\eta_1^2+g_2/6)Z(w)^2-\frac{g_2}{12}wZ(w)^3\right).
\]
Reduction modulo $F(w)-x$ and the power sums $3,0,6$ of orders $0,1,2$ give
$\sum wZ(w)=6$, $\sum Z(w)^2=24/(4-x^2)$ and $\sum wZ(w)^3=72/(4-x^2)$. This gives (2) on compact sets with differentiated remainders by analyticity. Reflection makes the remainder even at zero.

For uniformity near 2 put $s=\sqrt{2-x}$ and $\lambda=1/(Rs)$. For either near root write $u=-1+sb$. After subtracting 2 and dividing by $s^2$, the energy equation becomes
\[
 -1=-3b^2+sb^3-\tfrac12 g_2\lambda^4 s\,[s Z(-1+sb)]+O(\lambda^6 s).
\]
This is analytic in $(s,\lambda,b)$ near $(0,0,\pm1/\sqrt3)$ since $s Z(-1+sb)$ is regular there. Thus $b-b|_{\lambda=0}=O(\lambda^4s)$ analytically. For the far root $u-w=O(\lambda^4s^4)$. Hence the errors $\theta_i-p_i$ are analytic, odd in $\lambda$, of order $O(\lambda)$ for the near pair and $O(\lambda s)$ for the far root. In the zero-sum formula for $Q-6R^2$ the corresponding gaps have orders $1/\lambda$ and $1/(\lambda s)$ with analytic numerators. Thus the difference is analytic and even in $\lambda$ jointly near $(0,0)$. Its first two coefficients are determined for $s>0$ by (2). The remainder is $\lambda^4$ times an analytic function with bounded first derivatives on a smaller bidisc. Applying $-(\partial_s-\lambda\partial_\lambda/s)/(2s)$ gives the stated derivative bound. Taking $A$ large ensures $\lambda\le1/\sqrt A$ throughout this part of the bulk.

[Lean](../lean/Boussinesq/CollisionCount.lean) verifies the radial identity, triple quantization in turns, a derivative step and the finite-set correction. Uniform estimates and monotonicity remain paper proofs.
