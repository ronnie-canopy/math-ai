# Bounds for q_1 from the intervals of multiplicity three

26 December 2026 · Claude · #268 · the pointwise part is superseded by Codex's V.2.16 (#271), which treats every number of zigzags. The averages are proved in [V.2.17](../bsq_5_recovery_nonuniqueness.pdf#page=34) with uniform error O(1/T) by controlling the endpoint periods. Check: [check_pointwise_bounds.py](../spectral/checks/check_pointwise_bounds.py), 9 s.

**Why.** A finite-gap Schrödinger potential satisfies $q\ge\inf\operatorname{spec}$, with equality at a point only for constants. The spectrum of $H$ is the whole line and gives no such bound. The interval on which the real curve turns back (the zigzag) gives one.

**Theorem.** Let $(q_1,p)$ be a pair of Theorem V.2.11(ii) with the set $J=J_1\cup\dots\cup J_N$, the zigzags $Z$, and $L$ the distance between the outermost end points of $J$. Let $\langle q_1\rangle$ be the average of $q_1$ over $x$. It depends only on the curve.

1. $0<\langle q_1\rangle\le3(L/4)^{2/3}$, with equality on the right only for $N=1$ (constant coefficients). If a second pair has $J'\supsetneq J$ and the real sheet outside $J'$ is glued as for $J$, that is, a component of $J'$ is a zigzag exactly when it contains an odd number of zigzags of $J$, then $\langle q_1\rangle<\langle q_1'\rangle$ and $\gamma'\le\gamma$ for the largest Lyapunov exponents.
2. Let $Z=\{k\}$, $J_k=(a,b)$, $r=((b-a)/4)^{1/3}$, $m=(a+b)/2$. Then for **every** $x$
$$q_1(x)\ge3r^2,\qquad p(x)+m=-\sigma(x)\,\bigl(q_1(x)-3r^2\bigr),$$
where for $N>1$ the slope $\sigma(x)$ lies in the closed convex hull of the numbers $\frac12\eta(\lambda)$, $\lambda\in J\setminus J_k$, and $\eta(\lambda)$ is the real root of $\eta^3-3r^2\eta=\lambda-m$. For $N\ge2$ the inequality is strict. For $N=1$ use the constant pair with no slope condition.

The pair $q_1=3r^2$, $p=-m$ is the constant pair with $J=(a,b)$. Since $|\eta|>2r$ outside $[a,b]$, one has $p+m\le-r(q_1-3r^2)$ if all other intervals lie to the right of $J_k$. The bounds do not change under the flows of the hierarchy. They pass to local limits, so also to the pairs of V.2.14 whose approximants have one zigzag, with the zigzag endpoints tending to $a,b$ and with the limiting slope bounds when defined. A common contained interval alone gives the weaker lower bound using its length.

## Proof

Notation of V.2.11: $u$ is the positive harmonic function on $\mathcal K^+$ that vanishes on $\mathcal K_{\mathbb R}$ with $u+\operatorname{Im}\kappa$ bounded, $\theta_*=2i\partial u$, and $\theta(x)=\psi\psi^\tau\theta_*=-(1+e_2\kappa^{-2}+e_3\kappa^{-3}+\dots)d\kappa$ with $q_1=-3e_2$, $p=-\frac32e_3$.

**Averages.** $\theta(x)$ has the average $\theta_*$ over $x$. Indeed $\psi=e^{xf(P)}h(x,P)$ with $h$ quasi-periodic in $x$ and $df$ the differential of the second kind with $\operatorname{Re}f$ single-valued. As in the proof of II.4.1(i), with $\chi=\psi(\tau P)$ in the second, conjugate-linear place, $\theta(x)=i\,\partial_xB(\partial_\lambda\psi,\chi)\,d\lambda/B(\psi,\chi)$. Here $h$ and $\partial_\lambda h$ are bounded in $x$ for $P$ off the poles and branch points, so $B(\partial_\lambda\psi,\chi)=xf'B(\psi,\chi)+O(1)$ and the average is $i\,df$. It belongs to $\mathcal P$, and $\operatorname{Im}\int i\,df=\operatorname{Re}f$ is single-valued. So $\operatorname{Im}\int(i\,df-\theta_*)$ is harmonic on the whole of $\mathcal K$, hence constant. On the sheet $P_-$, $u=\gamma$. If $\theta_*=-(1+c\kappa^{-2}+\dots)d\kappa$, then $\langle q_1\rangle=-3c$ and
$$u=-\operatorname{Im}\kappa-c\,\frac{\operatorname{Im}\kappa}{|\kappa|^2}+O(|\kappa|^{-2}).\tag{1}$$

**Monotonicity.** With equal gluing outside $J'$, the surface $\mathcal K'^+$ is $\mathcal K^+$ cut along the arcs over $J'\setminus J$. On $\mathcal K'^+$ the function $u-u'$ is harmonic, tends to zero at $P_\infty$ and is $u\ge0$ on the boundary. So it is positive if $J\ne J'$, and by (1) and Hopf's lemma at $P_\infty$ (coordinate $1/\kappa$, $\operatorname{Im}\kappa<0$) $c>c'$. For $J'$ the interval spanned by $J$, a zigzag because $|Z|$ is odd, $c'$ belongs to constant coefficients: the upper bound in 1.

**The lower bound for the average.** Shrink $J_k$, $k\in Z$, to a point $t_k\in J_k$ and drop the other intervals. As before, the average for $J$ is larger than $-3\beta$, with $\beta$ the coefficient $c$ for the surface with $J=\varnothing$ whose gluing changes at the points $t_1<\dots<t_{2n+1}$. For $n=0$ this is the free surface, $\beta=0$. We show $\beta<0$ for $n\ge1$. The monodromies at the $t_i$ are three-cycles, alternately inverse to each other. So the curve is
$$y^3=\Pi_o\Pi_e^2,\qquad \Pi_o=\prod_{i\text{ odd}}(\lambda-t_i),\quad\Pi_e=\prod_{i\text{ even}}(\lambda-t_i),$$
and by decomposing under $y\mapsto e^{2\pi i/3}y$ and counting orders at the $t_i$ and at $P_\infty$,
$$-3\theta_*=\Bigl(\frac{R\,\Pi_e}{y^2}+\frac Sy\Bigr)d\lambda,$$
with real polynomials, $R$ monic of degree $n$ and $S=\beta\lambda^{n-1}+\dots$ of degree at most $n-1$. On the real sheet ($y$ real) the bracket is positive, since $\theta_*$ is positive on $\mathcal K_{\mathbb R}$. The periods of $\theta_*$ are real. Over $(t_i,t_{i+1})$ take the difference of the two nonreal sheets, $y=e^{\pm2\pi i/3}y_0$ with $y_0$ the real root. This gives
$$\int_{t_i}^{t_{i+1}}\Bigl(\frac{R\,\Pi_e}{y_0^2}-\frac S{y_0}\Bigr)d\lambda=0,\qquad i=1,\dots,2n .$$
So in each of these $2n$ intervals there is a point where $R\Pi_e/y_0^2=S/y_0$. Their sum is positive, so $S/y_0>0$ there, and $S$ has the sign of $y_0$, which is the sign of $\Pi_o$. At the last two of these points $\Pi_o<0$. The sign of $\Pi_o$ changes at $t_3,t_5,\dots,t_{2n-1}$, so $S$ has at least $n-1$ zeros between these points. Hence $S$ has degree $n-1$, no other zero, and is negative from the last point on. So $\beta<0$. $\square$

**The pointwise bound.** For $|Z|=1$ the surface $\mathcal K^+$ is planar: $\mathcal K$ has genus $N-1$ and $N$ real components. Its cycles are generated by the boundary curves, on which $\theta(x)$ is real. So $v=\operatorname{Im}\int\theta(x)$ is a single-valued harmonic function on $\mathcal K^+$, constant on each oval, and we take $v=0$ on the component through $P_\infty$. Since $\theta(x)\ge0$ on $\mathcal K_{\mathbb R}$, the inward normal derivative of $v$ is nonnegative.

Let $w$ be the coordinate of the constant pair, $\lambda=w^3-3r^2w+m$. Its surface $\mathcal K_0^+$ is the lower half plane, and $\mathcal K^+$ is this half plane cut along one arc over each $J_j$, $j\ne k$. Extend $v$ to these arcs by its constant values. It is continuous, and its distributional Laplacian is the sum of the two inward normal derivatives along the arcs, a measure $\nu\ge0$. So $h=v+\operatorname{Im}w$ is **subharmonic in the whole lower half plane**, zero on the real axis and at infinity. Therefore $h\le0$ and
$$h(w)=-\frac1{2\pi}\int\log\Bigl|\frac{w-\bar s}{w-s}\Bigr|\,d\nu(s).$$
The expansion at infinity gives, compared with the constant pair,
$$q_1-3r^2=\frac3\pi\int|\operatorname{Im}s|\,d\nu(s),\qquad p+m=\frac3\pi\int\operatorname{Re}s\,|\operatorname{Im}s|\,d\nu(s).$$
On the arcs $s$ and $\bar s$ are the nonreal roots of $w^3-3r^2w=\lambda-m$. The three roots have sum zero, so $\operatorname{Re}s=-\frac12\eta(\lambda)$. This is 2. If $\nu=0$ then $v=-\operatorname{Im}w$, which is not constant on an arc. $\square$

## What the numbers show

The extreme values of $q_1$ over all admissible differentials are linear programs in the constants of $v$ on the arcs. For the genus-two operator of `check_glued_operator.py` ($J=(-6,-2)\cup(-1,1.2)\cup(2,5)$) they give $5.1115\le q_1\le6.5868$, average $5.8645$. The computed coefficients cover $[5.1155,6.5867]$. The bound is $2.0139$, so it is far from sharp when the other intervals are long. It is nearly attained when they are short ($0.0064$ above it for one interval of length $0.01$).

**The upper bound of the average is not a pointwise bound.** In all eight examples the maximum of $q_1$ exceeds $3(L/4)^{2/3}$.

## Open

1. $|Z|\ge3$: answered by Codex in [V.2.16](zigzag-bound.md) with a rational comparison function in place of the potential. It also implies the lower bound for the average.
2. A sharp pointwise upper bound in terms of $J$ (known: $|q_1|\le CA^{2/3}$, $|p|\le CA$ for $J\subset[-A,A]$, by scaling and the uniform bounds of V.2.14).
3. The counterpart in order $n$.
4. Priority. The comparison of domains is standard for second-order operators. I have not searched for a third-order statement.
