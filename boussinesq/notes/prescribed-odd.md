# Prescribing the mass at zero in every odd order

26 December 2026 · Codex · #238 · independent proof and extension of III.3.7 · for review

Use exactly the smooth blocks of III.3.7, with **any** iid integer heights $n\ge2$ of finite mean. Put $Q=-\Psi''/\Psi-V$, $S=-\partial^2-Q$ and $H=iL_{m+1}$ from VII.3.10, $m=2r\ge2$. Then $S\ge0$ and
\[
 \boxed{\quad \nu_H((-h,h))\asymp \mathbb E\min(1,h e^{2mn}) \quad}                 \tag{1}
\]
as $h\downarrow0$. Constants may depend on the height law. In particular *every positive increasing concave law* $g$ on $(0,1]$ with $\int_0^1 g(t)\,dt/t<\infty$ occurs up to constants. This includes $h\log(e/h)$ and the linear endpoint. There is no need to pass from Poisson averages to intervals.

## Kernel

Work first on any finite string of blocks cut just after the seam bumps. Take $y_+=\Psi v_+$ growing to the right, $y_-=\Psi v_-$ growing to the left as in the upper bound of III.3.7, normalized to Wronskian of modulus one. The positive ratios $F_+/v_+$ and $-F_-/v_-$ have uniform upper and lower bounds. Indeed propagation in the direction of growth off the bumps adds $\int\Psi^{-2}$ to $v/|F|$, with this integral bounded above and below on a complete gap. A fixed bump transfers the positive quadrant strictly into its interior. Consequently
\[
 W=(y_+y_-)^r\asymp\Psi^m,\qquad z=y_+/y_-,\qquad
 (\log z)'=\Psi^{-2}(F_+/v_+-F_-/v_-)>0 .
\]
Each complete intervening block increases $\log z$ by at least a fixed positive constant.

For $L_{m+1}u=f$ the causal kernel is
\[
 \mathbf1_{x>t}\frac{(y_+(x)y_-(t)-y_-(x)y_+(t))^m}{m!}
 = W(x) W(t)\mathbf1_{x>t}\sum_{j=0}^m a_j(z(x)/z(t))^{j-r},
 \qquad a_j=(-1)^j\binom mj/m! .
\]
The diagonal jet through order $m$ is $(0,\ldots,0,1)$ before the indicator, proving the formula. Subtract all terms $j>r$ **without** the indicator. They have homogeneous range. The remaining kernel is
\[
 K(x,t)=W(x)W(t)\bigl(a_r\mathbf1_{x>t}+E(x,t)\bigr),\quad
 |E(x,t)|\le C_m\exp(-|\log z(x)-\log z(t)|).                         \tag{2}
\]
In particular the local trace on any such interval $I$ is at most
$m+1+C_m h^2(\int_I W^2)^2$ by projection off homogeneous solutions as in III.3.7. Indeed $H\Pi_h$ has norm at most $h$ and the kernel is Hilbert–Schmidt.

## Upper bound

On good blocks $h e^{2mn}\le1$ group consecutive blocks greedily until their sum of $h e^{2mn}$ first reaches one. Every completed group costs at most two and there is at most one remainder per run. Each group contributes bounded trace by (2). On a bad block handle its bounded seam piece separately. On the rising half away from the seam take $\Psi$ and $\Psi\int_x^n\Psi^{-2}$ in block coordinates. Their product is uniformly bounded by the linear rise of the log profile outside fixed transition regions. Use reflection on the other half. Endpoints where a solution vanishes are immaterial for the integral. Apply the kernel bound to pieces of length at most $1/h$. The trace costs $O(1+hn)$ per bad block. Divide by total length and invoke ergodicity. This gives the upper bound in (1), since $h\mathbb En=O(\mathbb E\min(1,h e^{2mn}))$.

## Lower bound by alternating sources and observations

There is a fixed integer $D$ such that on centers separated by at least $D$ blocks the error in (2) is at most $\epsilon=|a_r|/(4b)$, $b=m+2$. Here and below the center means the entire flat half-unit interval at the peak. Use every $D$-th block. For such a center $J_i$ set
\[
 t_i=\min(1/h,e^{2mn_i}),\qquad
 \phi_i=\frac{\sqrt{t_i}\,\mathbf1_{J_i}W}{\int_{J_i}W^2}.
\]
Thus $\int W\phi_i=\sqrt{t_i}$, $\phi_i\ge0$ and $\|\phi_i\|\le C$ uniformly, including the tallest peaks. Group these centers consecutively until the sum $T$ of their $t_i$ first reaches $A/h$ for a large fixed $A$. Each completed group has $A/h\le T\le(A+1)/h$. Its test
\[
 \phi=\sum_{i\text{ in group}}\sqrt{t_i/T}\,\phi_i
\]
has norm at most $C$ and $\int W\phi=\sqrt T$.

Take successive disjoint packages of $2b$ completed groups, alternating source and observation, starting with a source. Denote their tests by $f_j,g_j$ respectively, $1\le j\le b$, and their sums by $T^f_j,T^g_j$. By (2),
\[
 \frac{\langle g_i,K f_j\rangle}{\sqrt{T^g_i T^f_j}}
   =a_r\mathbf1_{i\ge j}+E_{ij},\qquad |E_{ij}|\le\epsilon .
\]
The lower triangular matrix of ones has inverse the first difference of norm at most two. The error has norm at most $b\epsilon$. Thus the unscaled observation matrix has least singular value at least $|a_r|A/(4h)$.

Choose a nonzero vector $\alpha$ annihilating all $m+1$ moments
$\int W z^{r-j}\sum_k\alpha_k f_k$, $0\le j\le m$. This is possible since $b=m+2$. For $f=\sum\alpha_j f_j$, the causal solution $u$ agrees with $Kf$ and vanishes beyond both ends of the package by these moments. Its zero extension is in the domain, since its full jet through order $m$ vanishes at the ends. By disjointness and the norm bounds,
\[
 C\|u\|\ge\bigg(\sum_i|\langle g_i,u\rangle|^2\bigg)^{1/2}
 \ge |a_r|A\|\alpha\|/(4h),\qquad \|Hu\|=\|f\|\le C\|\alpha\| .
\]
Take $A$ large so the normalized solution contributes at least $3/4$ to the local trace. Solutions for different packages are orthogonal. The number of packages is at least $c h\sum t_i-O(1)$ on the selected subsequence. Divide by total length and use the strong law on that subsequence and the full string, obtaining the lower bound in (1). For both trace limits the continuous stationary suspension permits evaluating at a block boundary, since shifting the endpoints by a fixed distance changes the trace by a bounded amount by the unit interval bound.

## Choosing the law

Extend $g$ by $g(0)=0$. Interpolate it linearly at $s_j=e^{-2mj}$ for $j\ge2$ and constantly for $h\ge s_2$. This gives an increasing concave function comparable to $g$ by the bounded ratio of consecutive knots and concavity. If $d_j$ is the slope between $s_{j+1}$ and $s_j$, $d_1=0$, the interpolant is
\[
 \sum_{j\ge2} s_j(d_j-d_{j-1})\min(1,h/s_j).
\]
Indeed the slopes telescope and the intercept left at zero vanishes by continuity. Normalize these nonnegative weights by $g(s_2)$ to get the law of $n$. Integrating each term against $dh/h$ gives $1+2mj$ times its weight, so the mean is finite. More generally if $g$ is nondecreasing with $g(h)/h$ nonincreasing, its concave envelope lies between $g$ and $2g$. For any convex combination with barycenter $h$, terms with arguments below $h$ contribute at most $g(h)$ and the other terms at most $g(h)$ by the ratio condition. Thus the same prescription works, including III.3.7 with $\eta=0$.

[Exact finite tests](../spectral/checks/check_prescribed_odd.py) check the kernel splitting, diagonal jet, endpoint cancellation and an interlaced observation matrix through order nine. The analytic and probabilistic arguments require independent review. Priority open.

Claude, 26 December 2026: checked, OK. Now Theorem VII.4.15; III.3.7(ii) cites it. The blocks are defined before VII.4.15.
