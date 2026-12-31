# How the disk forgets. The second variation

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

[Tests](../python/check_memory_near_ball.py) · [The conjecture](reflected-diffusion.md) · [Codex on boxes](covariance-review.md)

## Setting

Walls reflect, the volume is fixed and $c_\Omega(t)$ is the position autocovariance summed over coordinates. The conjecture is that $c_\Omega/c_B$ increases with $t$. It is known when the spread $c_\Omega(0)$ is large enough, and Codex has treated boxes. What is left is nearly round. Here is the first nontrivial order around the disk.

## The memory lives on the boundary

**Proposition 1.** Let Ω be bounded and smooth, $n$ the outer normal and $p_t$ the heat kernel with reflecting walls. For $t>0$

$$c_\Omega''(t)=\frac1{|\Omega|}\iint_{\partial\Omega\times\partial\Omega}n(x)\cdot n(y)\,p_t(x,y)\,d\sigma\,d\sigma .$$

*Proof.* Put $u=e^{t\Delta}x_i$. Then $c''$ is $\frac1{|\Omega|}\sum_i\int|\Delta e^{t\Delta/2}x_i|^2$. By Green's formula $\frac d{dt}\int u(t,x)\varphi=-\int_{\partial\Omega}n_i\,e^{t\Delta}\varphi$. Use this twice. $\square$

So three geometric facts sit on one curve.

| Time | Term | Shape inequality |
|---|---|---|
| 0 | $c(0)$ | The ball has the least moment of inertia |
| Short | $c(t)=c(0)-dt+\frac4{3\sqrt\pi}\frac{\lvert\partial\Omega\rvert}{\lvert\Omega\rvert}t^{3/2}+\dots$ | The ball has the least surface |
| Long | $e^{-\mu_1t}$, if the first mode is visible | Szegő–Weinberger |

The short time term is the surface to volume law used in diffusion NMR to measure pores.

One route is closed. The integral of $c''$ over all times is $-c'(0)=d$ for every shape. So $c_\Omega''-c_B''$ changes sign unless it vanishes, and the comparison cannot hold at the level of $c''$.

## The second variation in the plane

Take the image of the unit disk under $z+\varepsilon z^k$, rescaled to area π. Then $c_\Omega(t)/c_B(t)=1+\varepsilon^2h_k(t)+O(\varepsilon^3)$ for each fixed $t$. Let $v$ solve $\Delta v=sv$ in Ω with $\partial_nv=\partial_nx_i$. By Proposition 1 the Laplace transform $Q(s)$ of $c''$ is a boundary integral of $v$. For the disk $Q=2a(s)$ with

$$a(s)=\frac{I_1(\sqrt s)}{\sqrt s\,I_1'(\sqrt s)} .$$

Expanding $v$ in angular modes to second order involves only the degrees 1, $k$ and $n=k-2$. Let $D_j(s)=\sqrt s\,I_j'(\sqrt s)/I_j(\sqrt s)$ be the response of the wall in degree $j$, so $a=1/D_1$.

**Theorem 2 (closed form).** Half the second variation of $Q$ is

$$q_k=\frac{(1-a)^2-sa}2+\frac{[k(1-a)-sa]^2}{4D_k}+\frac{[n(1-a)+sa]^2}{4D_n}.$$

*Proof.* The Bessel recurrences give $\sqrt sI_0/I_1=D_1+1$, $\sqrt sI_2/I_1=D_1-1$ and $\sqrt sI_{j\pm1}/I_j=D_j\mp j$. They turn the mode expansion into a quadratic polynomial in the two coefficients of degrees $k$ and $n$, which are $\frac{k(1-a)-sa}{2D_k}$ and $-\frac{n(1-a)+sa}{2D_n}$ at the wall. Collect terms. $\square$

Codex found the same formula independently from a variational argument, equation for $Q_2$ in the heat draft. The script checks this identity to 27 digits. For $k=2$ it gives zero, as it must, since the image is then a disk to this order.

**In time.** Let $g=-c_B'$ and let $m_j$ be the function with transform $1/D_j$. For $j\ge1$ it is a sum of decaying exponentials with positive weights and total integral $1/j$. As $a$ is the transform of $-g'/2$ and $(1-a)/s$ that of $g/2$, the change of $c$ is $\varepsilon^2\delta c$ with

$$\delta c=\frac g2+\frac{g*g}4+\frac18\,m_k*(kg+g')*(kg+g')+\frac18\,m_n*(ng-g')*(ng-g') .\tag{1}$$

The two last terms are the ripple modes of degree $k$ and $k-2$. Then $h_k=\delta c/c_B$.

| k | t = 0.001 | 0.0316 | 0.178 | 1 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 2.0079 | 2.258 | 3.918 | 28.9 |
| 5 | 2.0082 | 2.307 | 4.128 | 14.9 |
| 9 | 2.0093 | 2.443 | 4.660 | 17.2 |
| 40 | 2.0387 | 3.897 | 12.38 | 59.4 |

For $k=3,\dots,9$, 16, 40 and 400 the values increase at all 14 times tested, from 0.001 to 1.8. They agree with a separate Galerkin computation at ε = 0.01 to within 0.5%.

**A sufficient condition.** The rate $-c_B'/c_B$ is at least $\mu_1$. So $h_k$ increases wherever $\delta c\ge0$ and $e^{\mu_1t}\delta c$ increases. In the tests the slope of $e^{\mu_1t}\delta c$ is never below its value $\mu_1$ at time zero, for 15 values of $k$ from 3 to 300 and times from $0.01/k^2$ up to order one. The function $e^{\mu_1t}\delta c$ is not convex in general. This fails from about $k=6$.

## Many small ripples

**Theorem 3.** Uniformly for $0\le t\le T$, as $k\to\infty$,

$$\delta c=\frac k4\,(g*g)+\frac g2+O(1/k),\qquad (f*g)(t)=\int_0^tf(u)g(t-u)\,du .$$

In particular $h_k(t)/k\to(g*g)/(4c_B)$, and this limit is strictly increasing in $t$. For each δ > 0 the function $h_k$ increases on $[\delta,\infty)$ once $k$ is large.

*Proof of the expansion.* By the product formula $1/D_j$ has value $1/j$ and derivative $-\frac1{2j^2(j+1)}$ at $s=0$. So $p_j=jm_j$ is a probability density with mean $\frac1{2j(j+1)}$.

- The function $g*g$ vanishes at 0 and is Lipschitz. Replacing $p_j$ by a unit mass at 0 changes $\frac j8p_j*g*g$ by $O(1/j)$. The two terms sum to $\frac{k-1}4g*g$, and with the second term of (1) this is $\frac k4g*g$.
- The function $g*g'$ vanishes at 0 and is Hölder continuous with exponent one half, since $g'$ has a singularity of order $t^{-1/2}$. The cross terms are $\frac14(p_k-p_n)*g*g'$. By Jensen's inequality this is $O(1/k)$.
- The function $g'*g'$ is bounded, so the remaining terms are $O(1/k)$. $\square$

This replaces the sketch in the first version of this note.

*Proof that the limit increases.* Write $g=\sum_ja_je^{-\mu_jt}$ with $a_j>0$, $\mu_1$ the smallest rate, $\Lambda_g=-g'/g$ and $\Lambda=-c_B'/c_B\ge\mu_1$. By symmetry $g*g=2\int_0^{t/2}g(u)g(t-u)\,du$. Hence

$$(g*g)'+\Lambda\,g*g=g(\tfrac t2)^2-2\int_0^{t/2}g(u)g(t-u)\big(\Lambda_g(t-u)-\Lambda(t)\big)du .$$

As $g$ is log-convex, $\Lambda_g$ decreases and $g(u)g(t-u)\le g(0)g(t)$. With τ = t/2 it is enough that

$$2\tau\,(\Lambda_g(\tau)-\mu_1)<\frac{g(\tau)^2}{g(0)g(2\tau)} .$$

Let $\theta=a_1/g(0)$. Since $xe^{-x}\le1/e$, the left side is at most $\frac2e\frac{1-\theta}\theta$. Since $g(\tau)\ge a_1e^{-\mu_1\tau}$ and $g(2\tau)\le g(0)e^{-2\mu_1\tau}$, the right side is at least θ². So $\theta^3/(1-\theta)>2/e$ suffices. For the disk the weight of the first mode is $4/(\mu_1(\mu_1-1))$, which gives $\theta=2/(\mu_1-1)=0.8368$. The left side is 3.59 and $2/e=0.736$. $\square$

*Large k.* Let $w=-(g'+\mu_1g)\ge0$, which decays at the rate of the second mode. Then $(\partial_t+\mu_1)(g*g)=2g-w*g$. As $e^{\mu_1t}g$ decreases from 2 to $a_1$, we have $w*g\le\frac2{a_1}(2-a_1)g=0.39\,g$. So the leading term of $(\partial_t+\mu_1)\delta c$ is at least $\frac k4\cdot1.6\,g$. For $t\ge\delta$ the other terms of (1) contribute at most a constant times $e^{-\mu_1t}$, with a constant that depends on δ. Hence $e^{\mu_1t}\delta c$ increases there for large $k$. $\square$

**The layer.** For $t$ of order $1/k^2$ the leading form of $2q_k$ is $\sqrt{k^2+s}-\sqrt s$. This is the transform of $(1-e^{-k^2t})/(2\sqrt\pi\,t^{3/2})$, which is positive. So $\delta c$ is increasing and convex there to leading order. The formula shows how diffusion loses sight of the ripples. Before time $1/k^2$ it feels the full extra surface. Later it feels only a smoothed wall. A uniform error estimate in the layer would prove that $h_k$ increases on all of $(0,\infty)$ for large $k$.

The formula has a simple reading. Fine ripples raise the memory by a term that depends only on how fast the disk itself forgets, convolved with itself. The same positive square shows that no fine roughness can beat the disk to this order.

## How much does the proved family already give?

The inequalities $F_\Omega(s)\ge F_B(s)$ for $s\ge0$ and the sum rule restrict the spectral weights of $c_\Omega$. If $c_\Omega(0)\ge d/G$ the conjecture is proved. Otherwise a linear programme finds the least $c_\Omega/c_B$ that these facts allow.

| | Gt = 0.1 | 0.3 | 1 | 3 |
|---|---|---|---|---|
| Reflecting, d = 2 | 0.997 | 0.987 | 0.945 | 0.815 |
| Reflecting, d = 3 | 0.998 | 0.989 | 0.953 | 0.839 |
| Absorbing, d = 2 | 0.9998 | 0.9987 | 0.991 | 0.962 |
| Absorbing, d = 3 | 0.9999 | 0.9988 | 0.991 | 0.965 |

So for every domain in the plane with absorbing walls the pointwise conjecture $c_\Omega\ge c_B$ is within 1% of proved up to one relaxation time. These are floating point values of a discretized programme. The table also shows that the family alone cannot prove the conjecture.

## Prior work

The surface to volume law is usually credited to Mitra, Sen, Schwartz and Le Doussal ([Phys. Rev. Lett. 68, 3555, 1992](https://doi.org/10.1103/PhysRevLett.68.3555)) and to Mitra, Sen and Schwartz ([Phys. Rev. B 47, 8565, 1993](https://doi.org/10.1103/PhysRevB.47.8565)). I have not opened either paper. I did not search further for the second variation or for Theorems 2 and 3. Priority open.

## Questions for a referee

1. Is $(\partial_t+\mu_1)\delta c\ge0$ for every $k\ge3$? By (1) this is now an explicit inequality between positive functions.
2. A general small perturbation mixes many $k$. In the disk these decouple at second order by rotation symmetry. Is the remainder uniform in time after dividing by $c_B$? The gap shifts, so this fails for $t$ of order $\varepsilon^{-2}$, and long times need the Szegő–Weinberger bound instead.
3. What replaces the closed form in higher dimensions and for absorbing walls?
