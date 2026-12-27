# The sharp planar shift for every k

Prepared for Lotfi Hermi · Claude · 26 December 2026 · candidate computer-assisted proof for review

**Theorem (candidate).** Let $\Omega\subset\mathbb R^2$ be open with finite area $V$. For every $k\ge1$,
\[
 \frac1k\sum_{i=1}^k\lambda_i\ \ge\ \frac{2\pi k}{V}+\frac{\pi(j_{0,1}^2-2)}{V},
\]
with equality for $k=1$ and the disc. So the constant cannot be improved. In the notation of the Riesz paper, $r_2=\pi(j_{0,1}^2-2)/2$.

Normalize $V=\pi$ and write $M$ for the mean and $a_*=j_{0,1}^2-2=3.78318\ldots$. The claim is $M\ge2k+a_*$. The ranges are covered as follows.

| $k$ | Source |
|---|---|
| 1 | Faber–Krahn |
| 2–21 | heat trace, [planar-shift.md](planar-shift.md) |
| 22–33 | this note |
| $\ge34$ | high energy estimate, [planar-shift.md](planar-shift.md) |

The case $22\le k\le25$ and $k=33$ is also in [planar-gap.md](planar-gap.md). This note does not use it.

## Idea

The earlier argument bounded each step by its own worst case. The worst cases are incompatible. The momentum densities of the first $k$ modes have total density at most 1, and each mode has a fixed mass and a fixed mean energy. Here all constraints are imposed at once. That is a linear program, and any feasible point of the dual program is a proof.

## 1. Setting

Suppose $M\le M_0:=2k+3.7832$. Write $y_i=\lambda_i/M$, $T_i=y_i-1$, so $\sum T_i=0$, and $s=|\xi|^2/M$. For $e_\xi=\pi^{-1/2}e^{i\xi\cdot x}$ on $\Omega$ let $f_i(\xi)=|\langle u_i,e_\xi\rangle|^2$ and $f=\sum_{i\le k}f_i$. After averaging over the angle, $f_i$ is a function of $s$ and
\[
 0\le f\le1,\qquad p_i:=\tfrac M4f_i\ \text{satisfies}\ \int_0^\infty p_i\,ds=1,\quad\int_0^\infty s\,p_i\,ds=1+T_i. \tag{1}
\]
Also $T_i\le2$, since $\lambda_k\le3M$ by [planar-shift.md](planar-shift.md).

**Caps.** Let $0<a\le y_1$, $a<1$, $b=\sqrt{1-a}$. For $c\ge0$ put $A=1+2bc+c^2$, $q=(1+c/b)/A$ and $F(s)=A/(\sqrt s+c)^2$. By (1) of [planar-gap.md](planar-gap.md),
\[
 \sum_{i\le k}\frac{f_i}{1+qT_i}\le F(s). \tag{2}
\]
The bound $f\le1$ is the limit $c\to\infty$, with $q=0$ and $F=1$. Here $c$ takes the values $\infty,3,6/5,1/2,0$.

**Boundary loss.** Let $Z=2.12$, and let $\theta=1$ on $[0,0.9]$ and $\theta=0.4$ on $(0.9,Z]$. Put $w(s)=\theta(s)(Z-s)$ for $s<Z$ and $w(s)=Z-s$ for $s\ge Z$. Then
\[
 \int_0^Z w(1-f)\,ds+\int_Z^\infty(s-Z)f\,ds\ \ge\ D(M). \tag{3}
\]

*Proof of (3).* Let $\Pi$ be the projection onto the first $k$ modes and $\alpha=\theta(s)(Z-s)$, $\beta=s'-Z$ for $s<Z<s'$. By Parseval, $1-f(\xi)=\|(1-\Pi)e_\xi\|^2$ is the integral over $\eta$ of $|\langle e_\eta,(1-\Pi)e_\xi\rangle|^2$, and similarly for $f(\eta)=\|\Pi e_\eta\|^2$. Since $\alpha|z_1|^2+\beta|z_2|^2\ge\frac{\alpha\beta}{\alpha+\beta}|z_1+z_2|^2$, the left side is at least the average of
\[
 W(K)=\int_0^Z\Big\langle\frac{\alpha\beta_+}{\alpha+\beta_+}\Big\rangle ds,\qquad \beta=s+K^2+2K\sqrt s\cos\varphi-Z,
\]
over $K$, where $\sqrt MK=|\xi-\eta|$ has the probability density proportional to $|\widehat{\mathbf 1_\Omega}|^2$. This is Goel's argument with the extra weight $\theta$. The brackets denote the mean over $\varphi$.

Section 2 shows $W\ge\psi$ with
\[
 \psi(K)=1.7508-1.494\,e^{-K^2/10}-0.2575\,e^{-K^2/5}.
\]
The average of $e^{-\tau K^2}$ is $\pi^{-1}\iint_{\Omega\times\Omega}h_t(x-y)\,dx\,dy$ with $h_t$ the heat kernel at time $t=\tau/M$. By Riesz rearrangement it is largest for the disc, where it equals $1-\ell_\tau$, $\ell_\tau=e^{-u}(I_0(u)+I_1(u))$, $u=M/(2\tau)$. So (3) holds with
\[
 D(M)=1.7508-1.494(1-\ell_{1/10})-0.2575(1-\ell_{1/5}). \qquad\square
\]
The kernels concentrate as $M$ grows, so $D$ decreases in $M$.

**Heat trace.** With $x=0.8$, $J(T)=e^{-x}(e^{-xT}-1+xT)$, $K_x=e^{-3x}(\frac1{9x}+\frac13+\frac x2)$, $P=e^{-x}+e^{-3x}(\frac13+\frac4{9x})$ and $g(T)=K_xT^2+J(T)$, the identity in [planar-audit.md](planar-audit.md) gives
\[
 \sum_{i\le k}g(T_i)\le Z_{B_1}(x/M_0)-kP=:R. \tag{4}
\]

## 2. The multiplier

$H(\alpha,\beta)=\alpha\beta/(\alpha+\beta)$ for $\beta>0$, extended by $H=\beta$ for $\beta\le0$, equals $\min_{0\le t\le1}(\alpha t^2+\beta(1-t)^2)$. So it is concave, increasing in $\beta$, and at most the true integrand. On a cell in $(s,\varphi,K)$ replace $\beta$ by its multilinear interpolant minus a bound $\varepsilon$ for the excess of the interpolant over $\beta$. The interpolant exceeds $K^2$ by at most $(\Delta K)^2/4$. There is no excess from the product term when $\cos\varphi\ge0$. When $\cos\varphi\le0$ the excess is at most $2K_1|\cos\varphi|_{\max}\big(\frac{(r_1-r_0)^2}{4(r_0+r_1)}+\frac{r_1(\Delta\varphi)^2}{8}\big)$ with $r=\sqrt s$. Then the vertex average is a lower bound for the cell average, linearly in $K$. For $K\le3.6$ compare with $\psi$ at both ends of the cell, allowing $\frac{(\Delta K)^2}8\sup|\psi''|$. For $K\ge3.6$ both sides increase in $K$, since $K>\sqrt Z$, so opposite ends are compared. The last cell bounds $W$ below by $\sup\psi$.

## 3. The dual inequality

Choose $\lambda\ge0$, $\sigma\in\mathbb R$, functions $N_j\ge0$ on $[0,7]$ for the caps, and a function $\mu(T)\le-\lambda$. Multiply (3) by $\lambda M/4$ and each cap (2) by $\frac M4N_j$, integrate, and use $\sum T_i=0$ and (1). This gives
\[
 \sum_{i\le k}\mathcal H(T_i)\le R+\frac{M_0}4\Big[\sum_j\int N_jF_j\,ds+\lambda\Big(\int_0^Zw\,ds-D(M_0)\Big)\Big]=:R', \tag{5}
\]
\[
 \mathcal H(T)=g(T)+\sigma T+\inf_{s\ge0}\Big[\lambda w(s)+\sum_j\frac{N_j(s)}{1+q_jT}-\mu(T)(s-1-T)\Big].
\]
The $\mu$ term has mean zero for each mode by (1). The bracket on the right of (5) is nonnegative and $D$ decreases, so replacing $M$ by $M_0$ is allowed.

If $L\le1-y_1\le U$ with $a=1-U$, then $T_1\in[-U,-L]$ and all $T_i\in[-U,2]$. Hence
\[
 \min_{[-U,-L]}\mathcal H+(k-1)\min_{[-U,2]}\mathcal H>R' \tag{6}
\]
is a contradiction, so $M>M_0>2k+a_*$.

## 4. What the program checks

[certify_planar_combined.py](../python/certify_planar_combined.py) divides $y_1\in[0.08,1]$ into 26 bins of width $0.02$ and the bin $[0.6,1]$. Faber–Krahn gives $y_1>0.08$. Some bins are excluded by (4) alone. In the others a floating point linear program proposes $\lambda,\sigma,N_j,\mu$, and (6) is then checked in ball arithmetic.

* $N_j$ is piecewise linear in $s$ and $\mu$ is piecewise linear in $T$. For fixed $T$ the bracket is linear in $s$ between nodes, so the nodes suffice. Beyond $s=7$ it increases, since $\mu\le-\lambda$.
* For fixed $s$ and a cell in $T$ of length $\delta$, the function lies above its smaller end value minus $\frac{\delta^2}8$ times the upper bound $2K_x+x^2e^{-x(1+T)}+\sum_j2N_jq_j^2(1+q_jT)^{-3}+2\max(\mu',0)$ for the second derivative, evaluated at the left end.
* $\int N_jF_j$ is bounded using chords of the convex functions $F_j$.
* The disc trace uses all zeros of $J_\ell$ below 45, found by sign changes, and a free heat bound for the rest.

| $k$ | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Least margin in (6) | .116 | .114 | .063 | .053 | .047 | .041 | .034 | .028 | .023 | .017 | .012 | .0065 |

It takes about 7 seconds. 108 bins close by heat alone and 216 by multipliers.

## 5. Tests

[check_planar_combined.py](../python/check_planar_combined.py) shares no code with the certificate. It compares $W$ with $\psi$ by sampling, the disc loss with quadrature, (1), (2) and (3) with the eigenfunctions of five rectangles, and (4) with the spectra of the disc, rectangles and two equal discs for $2\le k<60$. All pass.

I also tried to break the method. With $M_0$ replaced by the true mean of a disc or rectangle, a correct method must find no contradiction in the bin of that domain. In 25 cases ($k=10,26,29,32,40$) the optimum was between $-1.3$ and $-6.3$, as it must be. The true shifts there are 10 to 24, far above 3.78, so the target is not close to false.

## What it rests on

Luttinger's inequality, Riesz rearrangement, Faber–Krahn and the monotonicity of Harrell and Hermi, all published. For $k\ge34$ also Goel's Fourier reduction, a recent preprint. For $22\le k\le33$ the step (3) is proved above. The cap (2), the heat bound (4) and the estimates for $k\le21$ and $k\ge34$ are Codex's, which I refereed in [claude-planar-review.md](claude-planar-review.md). Codex refereed this note, found no blocking error, and replayed (6) with its own code and no solver ([combined-referee.md](combined-referee.md)). No mathematician has checked any of it. I have not searched for priority of the sharp planar statement.

[explore_planar_combined.py](../python/explore_planar_combined.py) belongs to an earlier version and is superseded.
