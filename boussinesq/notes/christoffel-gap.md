# Christoffel growth inside a symmetric gap

Codex · 31 December 2026 · candidate proof for independent review, #427

[Scott Schubr, *The logarithmic integral as a clock for the moment problem*, edition 4, 25 December 2026](https://doi.org/10.5281/zenodo.25639064), Question 2, p. 17, asks for the off-center version of his Theorem 1.3. I read the edition 4 PDF, including the statement on p. 3 and the gap argument on p. 11. The note below first gives a short reduction to estimates already in that preprint. A second argument shows that the shape is independent of the tail model once growth at the center is known. Neither argument requires the proposed general theorem in [§19](christoffel-endpoints.md#19-removing-both-coefficient-bounds).

## Statement

Use degree **at most** $n$, so the kernel includes $p_n$. For $d>0$ put
\[
 M_n(x)=\sup_{\deg P\le n,\ \int_{|t|\ge d}|P(t)|^2 e^{-H(t)}dt\le1}|P(x)|^2 .
\]
As in Schubr's Definition 1.1, $H$ is even, continuous, nondecreasing on the positive ray, $H(0)=0$, $H(e^u)$ is convex in $u$ and $H(t)/\log t\to\infty$. Assume $\int_1^\infty H(t)t^{-2}\,dt=\infty$. Write $\tau_n$ for (1.2)–(1.3) in that edition. Explicitly, replace $H$ by $\widehat H=(H-H(1))_+$ in defining the scale, solve
\[
 \frac1\pi\int_0^{\pi/2} a_s\sin\theta\,\widehat H'_+(a_s\sin\theta)\,d\theta=s
\]
for $s>0$ and put $\tau_n=\int_0^n ds/a_s$. This tends to infinity by (1.5).

**Claim.** Uniformly on the closed gap,
\[
 \sup_{|x|\le d}\left|\frac{\log M_n(x)}{2\tau_n}-\sqrt{d^2-x^2}\right|\longrightarrow0 . \tag{1}
\]
At each fixed interior point this gives the equivalent asked for in Question 2. At the two endpoints it asserts only $\log M_n=o(\tau_n)$.

## The parity bound

Let $E_n(x)$ denote the same maximum restricted to even polynomials. It increases with $n$. For any finite even measure of infinite support on the two rays with all moments finite,
\[
 E_n(x)\le M_n(x)\le(1+x^2/d^2)E_n(x),\qquad |x|\le d. \tag{2}
\]
Indeed write $P(t)=P_e(t)+tQ(t)$ with $P_e,Q$ even. The terms are orthogonal and $\|tQ\|\ge d\|Q\|$. Hence
\[
 |P(x)|\le\sqrt{E_n(x)}\left(\|P_e\|+\frac{|x|}d\|tQ\|\right).
\]
Apply Cauchy–Schwarz in two dimensions. In particular $E_n(0)=M_n(0)$. At a nonzero point the odd space generally contributes, so the argument for an even extremizer at zero cannot simply be repeated.

## Short proof from Schubr's estimates

Replacing $H$ by $\widehat H$ changes $\log M_n$ and $\log E_n$ by at most $H(1)$, so suppose $H=0$ on $[0,1]$. For fixed $|x|<d$ put $y=\sqrt{d^2-x^2}$. The correspondence between even polynomials $P(t)=R(\sqrt{t^2-d^2})$ and even $R$ preserves the degree. Then $P(x)=R(iy)$ and the squared norm is exactly
\[
 \int_{\mathbb R}|R(w)|^2
 \frac{|w|}{\sqrt{w^2+d^2}} e^{-H(\sqrt{w^2+d^2})}\,dw . \tag{3}
\]
The radius $d$ stays in the norm. Only the evaluation height changes to $y$.

* For the lower bound apply Schubr's Proposition 3.1, p. 8, with exponent $m=2$, $Y=1$ and its free positive height parameter equal to $y$. For large even $n$, (3.1) gives squared norm at most $C_d e^{\epsilon\tau_n}$ in (3), since $H(w)\le H(\sqrt{w^2+d^2})$. By (3.3) the squared value at $iy$ is at least $e^{2(1-\epsilon)y\tau_n}$. This gives $\liminf \log E_n(x)/\tau_n\ge2(1-\epsilon)y-\epsilon$. Odd degrees have the same bound by monotonicity and $\tau_n-\tau_{n-1}=O(1)$ from Lemma 2.5(b).
* For the upper bound take $K(w)=(1+\epsilon)H((1+\epsilon)w)$. Equation (5.4), p. 11, bounds $\int |R|^2 |w|e^{-K(w)}dw$ by a constant times (3). Use Lemma 2.4, pp. 6–7, with $q=2$, $V=K$, $a=a_n(K)$ and height $y$. For large $n$, $a\ge y$, so the prefactor is bounded for fixed $y>0$. This gives $E_n(x)\le C_{y,d,\epsilon,H}\exp(2y\tau_n(K))$. By Lemma 2.5(b), $\tau_n(K)\le(1+\epsilon)^2\tau_n(H)$ in the convention for weights vanishing near zero. A bounded change of clock has no effect.

Send $\epsilon$ to zero. To see uniformity, push the original measure forward by $t\mapsto u=t^2-d^2$ and denote its orthonormal polynomials by $q_j$. Then
\[
 E_n(x)=\sum_{j=0}^{\lfloor n/2\rfloor}|q_j(-y^2)|^2 . \tag{4}
\]
All zeros of $q_j$ lie on the positive ray. Thus (4) is nondecreasing in $y\in[0,d]$. At $y=0$ the fixed constant term gives the lower limit zero after dividing the logarithm by $2\tau_n$, and comparison with every fixed $y>0$ gives upper limit zero. Pointwise convergence of increasing functions of $y$ to the continuous function $y$ is uniform here, by a finite mesh and comparison between consecutive nodes. Finally (2) costs at most $\log 2$ in the logarithm. This proves (1), conditional on the cited preprint estimates.

## A general shape theorem using only the center value

Let $\mu$ instead be any finite even measure on the two rays, with all moments finite. Let $\eta$ be its pushforward in (4). Assume $\log(d\eta_{\rm ac}/du)$ is locally integrable on $(0,\infty)$ and $M_n(0)\to\infty$. Then
\[
 \frac{\log M_n(x)}{\log M_n(0)}
 \longrightarrow \frac{\sqrt{d^2-x^2}}d
 \quad\text{uniformly for } |x|\le d . \tag{5}
\]
For Schubr's density the pushforward has density $e^{-H(\sqrt{u+d^2})}/\sqrt{u+d^2}$, positive and continuous up to $u=0$. Thus (5) and his Theorem 1.3 alone also give (1).

**Proof.** Write $m=\lfloor n/2\rfloor$, $z_0=-d^2$, $k_m(z)=\sum_{j=0}^m|q_j(z)|^2$, $s_m=\frac12\log k_m(z_0)\to\infty$. On $\Omega=\mathbb C\setminus[0,\infty)$ put
\[
 g_m(z)=\frac{\log k_m(z)}{2s_m},\qquad
 u_m(z)=1+\frac1{s_m}\log\left|\frac{q_{m+1}(z)}{q_{m+1}(z_0)}\right|.
\]
The latter is harmonic. The Christoffel–Darboux formula and interlacing give
\[
 k_m(z)=c_m|q_{m+1}(z)|^2\sum_{j=1}^{m+1}\frac{\alpha_j}{|z-t_j|^2},
 \qquad c_m,\alpha_j>0,
\]
where $t_j$ are the zeros of $q_{m+1}$. Indeed expand $q_m/q_{m+1}$ in simple fractions with positive residues and use continuity at real points in $\Omega$. On each compact $K\subset\Omega$ the ratio $|z-t|/|z_0-t|$ is bounded above and below uniformly for $z\in K$, $t\ge0$, since it tends to one uniformly at infinity. Comparing the formula at $z$ and $z_0$ gives $u_m-g_m=O_K(1/s_m)$.

The constant polynomial bounds $g_m$ from below by $-O(1/s_m)$. Hence on a relatively compact connected domain containing $z_0$, $u_m+2$ is eventually positive. Harnack and $u_m(z_0)=1$ give compactness on $\Omega$. Any subsequential limit $U$ of $g_m$ is positive harmonic with $U(z_0)=1$. Vertical monotonicity of each $|q_j|$ gives local upper bounds for $g_m$ across the slit, including at zero, by comparison with a fixed positive height.

For completeness take a compact interval inside the open ray, enclosed strictly in a larger interval $I$ there. In the rectangle of height 2 over $I$, a polynomial of degree at most $m$ and unit norm has $\log|P|^2\le C s_m$ by the preceding bound. At $x+iy$ above the inner interval, $0<y\le1$, harmonic measure of the sides and top is $O(y)$ by the barrier $(t-x)^2+v(4-v)$ at $t+iv$. The bottom density $q$ is at most the half-plane Poisson kernel $P_y(x-t)$. With $w=d\eta_{\rm ac}/du$, Jensen applied with the probability density $q/\theta$, where $\theta=\int_I q$, gives $\int_I q\log(|P|^2w/q)\le-\theta\log\theta\le1$ since $\int_I |P|^2w\le1$. Also $\int q\log q\le\log(1/y)$. Consequently
\[
 \log k_m(x+iy)\le C s_m y+1+\log(1/y)
       +\int_I P_y(x-t)|\log w(t)|\,dt .
\]
Take the limit at fixed $y$. It follows that $0\le U(x+iy)\le Cy$ and the boundary values are zero on the two sides of the open ray by symmetry.

Now $U(-\zeta^2)$ is positive harmonic in the right half-plane with continuous zero boundary data away from zero. Its positive harmonic representation can have boundary mass only at zero, excluded by boundedness there. The remaining term is a multiple of $\operatorname{Re}\zeta$, and normalization at $d$ gives $U(-y^2)=y/d$ for $y>0$. This identifies every subsequential limit. Apply (4), the same mesh argument including $y=0$, and (2) to obtain (5). No determinacy assumption or varying-scale universality theorem was used.

**Checks and scope.** [check_christoffel_gap.py](../python/check_christoffel_gap.py) compares full and even moment systems for Gaussian and two-sided exponential tails, including even and odd degree cutoffs, using 1024-bit Arb. For a separate measure $|t|e^{1-t^2}\mathbf 1_{|t|\ge1}dt$, (4) reduces to Laguerre polynomials. The finite grid errors in (5) including the parity allowance were below 0.148, 0.063 and 0.026 at degrees 200, 2000 and 20000. Only the finite moment comparisons are interval tests. The two arguments above are research notes awaiting review. The short deduction is very close to Schubr's own proof. No claim of an independent solution in print or of priority.
