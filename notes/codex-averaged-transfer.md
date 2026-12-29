# Averaging the two-energy estimate before taking the trace

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate improvement to [Theorem 4.2](../tex/spectral-powers.tex)

**Consequence.** For the Dirichlet Laplacian $H$ of any open set of finite positive volume $V$ in dimension $d\ge7$, the companion's hypotheses give
$$
 \operatorname{Tr}e^{-t H^m}\le
 \frac{V}{(2\pi)^d}\int_{\mathbb R^d}e^{-t(|\xi|^2+\delta)^m}\,d\xi,\qquad
 0<m\le5,\quad t>0,\qquad
 \delta=\frac{\pi e}{6}\frac{dV^{-2/d}}{6000}.
$$
The small positive shift at the fifth power is the point of this statement. Keep the larger known shifts at smaller powers. The argument applies the averaging already used in the planar proof to the general transfer theorem, starting from [Goel, (3.3)](https://hexagonmath.org/pdf/2612.09833v1#page=5). It needs no nonlinear remainder and makes no priority claim.

## Replacement for the last step of Theorem 4.2

Use the notation of that theorem, including $p=d/2$, $n=p+1$, the admissible shift $B$ for the first Riesz mean, $0\le\delta<B$, $D$, $h(x)=(1-\delta/x)_+^n$ and $D_\delta=h-1+D$. We have $(1-\delta/B)hD\le D_\delta\le hD$. For $m>1$ let $a$ be the inflection point of $f(x)=e^{-t x^m}$, so $f''(av)$ is a positive multiple of $w_m(v)=v^{m-2}(v^m-1)e^{-(1-1/m)v^m}$. Put
$$
 A_s=\int_0^1 u^s|w_m(u)|\,du,\qquad P_s=\int_1^\infty v^s w_m(v)\,dv,\qquad
 \mu=A_{p+1}/A_p,\quad q=P_{p-1}/P_p .
$$
With $U(v)=av D_\delta(av)$ put $K=\int_0^1 u^p|w_m(u)|U(u)\,du$. The required inequality is $\int_1^\infty v^p w_m(v)U(v)\,dv\ge K$ by the twice integrated trace identity.

For $u<1<v$, Proposition 4.1 gives
$$
 U(u)\le h(a)(6+u/v)\,avD(av).
$$
Integrating **before bounding $u$ by one** yields
$$
 K\le A_p(6+\mu/v)h(a)\,avD(av)
 \le\frac{A_p(6+\mu/v)}{1-\delta/B}U(v).
$$
This includes $h(a)=0$, when $K=0$. Divide and integrate in $v$. Thus the transfer factor $W_{p,m}$ can be replaced by
$$
 \widetilde W_{p,m}=\frac1{A_p}\int_1^\infty\frac{v^p w_m(v)}{6+\mu/v}\,dv
 \quad\ge\quad L_{p,m}:=\frac{P_p/A_p}{6+\mu q}.
$$
The inequality is Jensen's. Since $0<\mu<1$, $\widetilde W_{p,m}>W_{p,m}$. The explicit lower bound $L_{p,m}$ increases with $p$ because its reciprocal is
$$
 6A_p/P_p+(A_{p+1}/P_p)(P_{p-1}/P_p),
$$
and the final factor decreases by log convexity of the positive moments. Hence $L_{p,m}\ge1$ suffices for every $\delta\le B(1-1/L_{p,m})$ in this and all higher dimensions, with $B$ taken in the actual dimension. Subordination gives all smaller powers. This proof also shows that the old factor is at most $(P_p/A_p)(7-q)/42$ by the chord bound on $1/(6+x)$ for $0\le x\le1$.

## Hand certificate at $d=7$, $m=5$

Write $c=1-1/m$, $b=(s-1)/m$. Substitution $y=v^m$ gives
$$
 mA_s=\sum_{j=0}^\infty\frac{(-c)^j}{j!(b+j+1)(b+j+2)},\qquad
 mP_s=mA_s+\frac{s}{m-1}\Gamma(1+b)c^{-1-b}.
$$
Use the partial sums through $j=7$ and $j=6$ as lower and upper bounds. At $m=5$ they give
$$
 5A_{5/2}<0.24832,\quad 0.19253<5A_{7/2}<0.19254,\quad 5A_{9/2}<0.15341 .
$$
Using $3.14159<\pi<3.14160$ gives $5P_{7/2}>0.19253+(7/8)(\sqrt\pi/2)(5/4)^{3/2}>1.27625$. Log convexity between $10.5$ and $11.5$ gives
$$
 \Gamma(1.3)\le\frac{\sqrt\pi}2(10.5)^{-1/5}
 \prod_{j=1}^{10}\frac{j+0.5}{j+0.3}<0.9043 .
$$
The last comparison can be raised to the tenth power. Since $(5/4)^{1.3}<1.337$,
$$
 q<\frac{0.24832+(5/8)(0.9043)(1.337)}{1.27625}<0.787,\qquad
 \mu<0.797 .
$$
Consequently
$$
 L_{7/2,5}>\frac{1.27625}{0.19254(6+0.797\cdot0.787)}>\frac{6000}{5999}.
$$
Use $B=(\pi e/6)dV^{-2/d}$ from [Paper 3a, Theorem 1.1](../tex/berezin-volume-shift.tex). This proves the stated consequence without numerical quadrature.

## Additional interval checks

The [Arb script](../python/check_averaged_transfer.py) uses the same series through terms 38 and 39 and evaluates the gamma function by ball arithmetic. The bounds below are rounded outwards. Each row gives a power and a fraction of $B$ valid also at all smaller powers and higher dimensions. The old upper bound is for the indicated dimension and power only.

| $d$ | $m$ | Old factor at most | New factor at least | Shift |
|---:|---:|---:|---:|---:|
| 7 | 5 | 0.98138 | 1.000859 | $B/1200$ |
| 20 | 13 | 0.99840 | 1.007113 | $B/150$ |
| 28 | 18 | 0.99373 | 1.000136 | $B/7500$ |
| 41 | 26 | 0.99876 | 1.003288 | $B/310$ |

For $m=2$ and $d\ge7$ the certified coefficient exceeds $1.3734$ in units $dV^{-2/d}$. For the planar square the new general test still falls short because $\widetilde W<Q_{1,2}/6<1$. The separate planar argument remains essential.
