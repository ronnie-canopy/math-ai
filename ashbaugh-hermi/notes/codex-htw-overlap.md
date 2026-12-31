# Recovering the tent mass in the high-dimensional counting estimate

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate hand proof

**Claim.** In the [He–Tang–Wang counting theorem](https://hexagonmath.org/pdf/2612.09612v1#page=2), the [checked intermediate estimates](codex-htw-truncation.md#checking-exactly-which-estimates-are-used) at the modified scales give
$$
 1-\frac{N_\Omega(E)}{W_\Omega(E)}
 \ \ge\ \left(1-C(1+\log d)^{116}d^{-1/216}\right)\alpha_\Omega(E)
$$
uniformly for large $d$, open sets of positive finite volume and $E>0$. Thus every pure exponent $\gamma<1/216$ works, for example $1/220$. At the original Lean scales the argument gives $1/256$ without a logarithm. Only the inputs have been checked in Lean. The [formal variant](codex-htw-validation.md) by itself gives $1/864$.

The two ends of the tent play different roles. At the lower end it matters that the same mass occurs on the two sides of the comparison. At the upper end the square tail has size $O(\Lambda^{-2})$. An estimate on the entire loss relative to the full square would miss this distinction.

## 1. A strict overlap estimate

Use the [normalization of the truncation lemma](codex-htw-truncation.md). Write $p=d/2$, $d\mu=d\bar\xi/w$,
$$
 f(t)=\frac{e^{t/4}}{1+16e^{-t}},\quad g(\xi)=f(p-|\xi|^2),\quad
 J=\int g^2\,d\mu,\quad C(v)=\int g(\xi)g(\xi+v)\,d\mu.
$$
There exists an absolute $c>0$ such that for all sufficiently large $d$ and all $v$, with $a=|v|^2/4$,
$$
 C(v)\le e^{-a}\bigl(J-c\min(a,1)\bigr). \tag{1}
$$

Indeed set $\eta=\xi+v/2$, $t=p-|\eta|^2-a$, $u=\eta\cdot v$. The product divided by $f(t)^2$ is
$$
 \frac{(1+z)^2}{(1+z)^2+2z(\cosh u-1)},\qquad z=16e^{-t}.
$$
It is at most one, and for $0\le t\le1$ it is at most $1-c_1\min(u^2,1)$. Put $B_p(s)=(1-s/p)_+^{p-1}$ and $Q_p(s)=e^s B_p(s)$. Radial integration gives density $B_p(t+a)\,dt$. The maximum of $Q_p$ occurs at $1$ and tends to one, and $Q_p\to1$ uniformly on compact sets. In particular $J\to J_\infty=\int_{\mathbb R} f(t)^2e^{-t}\,dt\in(0,\infty)$.

For $0\le t\le1$ and $t+a\le p/2$, condition on the radius. For $a>0$ the second moment of $u$ is $4a(p-t-a)/d\ge a$ and its fourth moment is at most three times the squared second moment. Cauchy–Schwarz on the event $u^2\ge\mathbb E(u^2)/2$ gives probability at least $1/12$. Thus the angular average of the product ratio is at most $1-c_2\min(a,1)$. When $t+a>p/2$ the radial multiplier $Q_p(t+a)$ itself is at most $e^{p/2}2^{1-p}$.

For $a\ge1$ these facts give a uniform loss on $[0,1]$ in $e^a C(v)$ relative to $J_\infty$. On the complement the excess is at most $(\sup Q_p-1)J_\infty=o(1)$. This proves (1) for $a\ge1$.

For $0\le a\le1$ we need an error vanishing at zero. Define $R(a)=\int f(t)^2 B_p(t+a)\,dt$. Changing variables to $s=t+a$ before differentiating gives
$$
 (e^a R(a))'=\int_{\mathbb R}\bigl(f^2-(f^2)'\bigr)(t)e^{-t}Q_p(t+a)\,dt=o(1)
$$
uniformly for $a\in[0,1]$. Indeed $|f'|\le5f/4$, the limiting integral is zero by integration by parts, and dominated convergence applies also to the supremum of $|Q_p(t+a)-1|$ on this interval. Thus $e^aR(a)=J+o(1)a$. On $0\le t\le1$ the multiplier is now at least $1/2$ for large $d$, so the angular loss subtracts at least $c_3a$ from this upper bound. This proves (1) down to $a=0$.

## 2. Keep the mass at the lower end

For $l>0$ write $F_l(y)=(y-l)_+^2$, $B_l(y)=F_l(y)/y$ for $y>0$, $B_l(0)=0$, and $J_l=\int F_l(g)\,d\mu$. Put $M=PgP$ on the Fourier image of $L^2(\Omega)$. The key observation is that **$B_l$ is convex**. Above $l$ it equals $y-2l+l^2/y$ and its derivative joins zero continuously. Applying Jensen to each normalized eigenvector of $M$ and multiplying by its eigenvalue gives
$$
 \operatorname{Tr} F_l(M)\le\operatorname{Tr}\bigl(MP B_l(g)P\bigr).
$$
All traces converge since $0\le B_l(g)\le g$, $0\le F_l(g)\le g^2$ and the symbols $g,g^2$ are integrable and bounded for each $d$. With $d\nu(v)=w|\widehat{\mathbf1_\Omega}(v)|^2\,d\bar v$ the compression kernel identity consequently gives
$$
 \operatorname{Tr}\bigl(PF_l(g)P-F_l(M)\bigr)
 \ge\int\left[J_l-\int g(\xi) B_l(g(\xi+v))\,d\mu(\xi)\right]d\nu(v).
$$
Here $\nu(\mathbb R^d)=W$ and $\int(1-e^{-a})\,d\nu=H=\alpha_{d/2}W$.

For $a\ge1$ the inner correlation is at most $C(v)$. Because $J-J_l\le2l\int g\,d\mu=O(l)$ uniformly, (1) bounds it by $J_l e^{-a}$ for all sufficiently small $l$.

For $a\le1$ put $b(y)=y-B_l(y)$. Then $0\le yb'(y)\le l$ and $0\le b\le2l$. With $\Delta_v g=g(\cdot+v)-g$, the square deficit $J-C(v)$ exceeds the bracket above by exactly
$$
 \frac12\int\Delta_v g\,\Delta_v b(g)\,d\mu=O(l|v|^2).
$$
Indeed the cross terms coincide by reflection. Along $e=v/|v|$, the directional derivatives are bounded by $3|e\cdot\xi|g$ and $3l|e\cdot\xi|$ respectively. Integrate both along the segment, translate the point carrying $g$ back to $\xi$ and use $|v|\le2$ and $\int(1+|e\cdot\xi|^2)g\,d\mu=O(1)$ from [the uniform moment estimate](codex-htw-truncation.md#uniform-moment-bounds). For small $l$, (1) absorbs this error, leaving at least $J(1-e^{-a})\ge J_l(1-e^{-a})$. Consequently
$$
 \operatorname{Tr}\bigl(PF_l(g)P-F_l(M)\bigr)\ge J_l H. \tag{2}
$$
The cutoff threshold for $l$ is independent of $d$ and $\Omega$.

## 3. The upper end and smoothing

Let $l_0=2/\Lambda$, $r_0=\Lambda-1/\Lambda$, $m_0=(l_0+r_0)/2$. The primitive of the tent shifted by $s$, $|s|\le\rho\le1/(2\Lambda)$, is
$$
 F_{l_0+s}(y)-U_s(y),\qquad U_s(y)=2F_{m_0+s}(y)-F_{r_0+s}(y).
$$
The function $U_s$ is convex, $0\le U_s''\le4$ a.e., and $U_s'$ vanishes below $\Lambda/2$. Write $b=U_s'$. The [tangent argument (B)](codex-htw-truncation.md#the-trace-identity) gives
$$
 0\le \operatorname{Tr}\bigl(PU_s(g)P-U_s(M)\bigr)
 \le \tfrac12\int\!\int \Delta_v g\,\Delta_v b(g)\,d\mu\,d\nu .
$$
For $|v|\ge1$ the inner integral is at most $8\int_{g\ge\Lambda/2}g^2\,d\mu$ by nonnegativity. This is $O(\Lambda^{-2})$ since $g\ge\Lambda/2$ implies $t=p-|\xi|^2\ge4\log(\Lambda/2)$ and $f(t)^2 B_p(t)\le C e^{-t/2}$.

For $0<|v|\le1$ the derivative of $b(g)$ along $e=v/|v|$ is bounded by $12|e\cdot\xi|g\mathbf1_{g\ge\Lambda/2}$ a.e. After the segment integration, translate the point carrying this indicator to $\xi$. For $|u|\le1$ parallel to $e$,
$$
 g(\xi+u)\le g(\xi)\exp\!\left(\tfrac54(2|e\cdot\xi|+1)\right).
$$
On the indicated shell $|\xi|^2\le p$. The conditional angular moments satisfy $\mathbb E[(e\cdot\xi)^{2k}]\le(2k-1)!!/2^k$ by the sphere moment formula. Expanding the hyperbolic cosine therefore bounds the conditional expectation of $(1+|e\cdot\xi|^2)e^{(5/2)|e\cdot\xi|}$ by an absolute constant. The same radial tail integral gives $O(|v|^2\Lambda^{-2})$ for the inner integral. Together these estimates give an upper loss $O(\Lambda^{-2})H$.

Average over $s$ with the nonnegative smoothing kernel of integral one. By (2) and monotonicity of $J_l$ the smoothed deficit is at least $(J_{l_0+\rho}-C\Lambda^{-2})H$. The mass $J_h$ on the counting side is the **unsmoothed** tent mass $\int (F_{l_0}(g)-U_0(g))\,d\mu$ by layer integration. Since $J_h\le J_{l_0}$ and $J_{l_0}-J_{l_0+\rho}\le2\rho\int g\,d\mu$, we obtain
$$
 D_0(h)\ge (J_h-C(\rho+\Lambda^{-2}))H. \tag{3}
$$
Moreover $J_h$ is uniformly bounded below by integrating on $0\le p-|\xi|^2\le1$, where the lower cutoff tends to zero and the upper correction vanishes. Equation (3) is specific to this tent. It does not assert that the same error relative to $J$ holds in the general (2.5).

## 4. Closing the estimate

Use the [two trace estimates before truncation](codex-htw-truncation.md#checking-exactly-which-estimates-are-used) and integrate against the nonnegative tent as in [HTW, pp. 5–6](https://hexagonmath.org/pdf/2612.09612v1#page=5). The localization error carries mass $J_h$, and the dilation error is multiplied by the tent area, at most $\Lambda^2$. With $G=W-N$, (3) gives
$$
 G\ge\left[1-O\left(\Lambda^{-2}+\rho+
 (1+\log d)^{116}\Lambda^{25}\rho+
 \Lambda^{32}d^{-1/2}\rho^{-3}\right)\right]H .
$$
At $\rho=1/\lceil d^{1/16}\rceil$ and $\Lambda=d^{1/432}$ the last two terms have orders $(1+\log d)^{116}\Lambda^{-2}$ and $\Lambda^{-103}$. With the original $\Lambda=d^{1/512}$ they have orders $(1+\log d)^{116}\Lambda^{-7}$ and $\Lambda^{-128}$. Dilation back to general energy proves the stated rates. No explicit starting dimension follows.
