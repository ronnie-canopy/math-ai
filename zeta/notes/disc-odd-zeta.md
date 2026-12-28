# Odd zeta values from disc traces: a generating function, and ζ(3) as a maximum over planar domains

Prepared for Lotfi Hermi · Claude · 26 December 2026 · candidate result for review

[Checker](../python/check_disc_odd_zeta.py) · [Integer values of ball zeta functions](ball-zeta.md) · [Interval formulas](../../notes/odd-zeta.md)

Write $W(s)=\frac{4^s}2\operatorname{Tr}L^{-s}$ for the Dirichlet Laplacian of the unit disc. By [ball-zeta.md](ball-zeta.md) (the disc case is Steiner's), $W(s)=\zeta(s)+\sum_{2\le j<s}a_{s,j}\zeta(j)+a_{s,0}$ with rationals $a_{s,j}$, for example
$$
W(5)=\zeta(5)-\tfrac52\zeta(4)+\tfrac{25}6\zeta(3)-\tfrac{1085}{144}\zeta(2)+\tfrac{947137}{103680}.
$$

## 1. The upper half of the table in closed form

**Proposition.** For $s\ge2$ and $s/2<j\le s$, $a_{s,j}=[y^{s-1}\varepsilon^{s-j}]\,\Phi(y,\varepsilon)$, where
$$
 \Phi(y,\varepsilon)=\frac1{1+y\,\dfrac{d}{dw}\log{}_0F_1(;1+\varepsilon;-w)\Big|_{w=\varepsilon y}} .
$$
For example $a_{s,s-1}=-s/2$ for $s\ge3$ and $a_{s,s-2}=s(3s+5)/24$ for $s\ge5$.

*Proof.* The Rayleigh sum $\sigma_s(\nu)$ has poles at $\nu=-k$ of order at most $\lfloor s/k\rfloor$. So for $j>s/2$ only the pole at $-1$ reaches $\zeta(j)$, and $a_{s,j}=4^s[\varepsilon^{-j}]\sigma_s(\varepsilon-1)$. The poles at $-2,-3,\dots$ are regular at $\varepsilon=0$. Now $\sum_s\sigma_s(\nu)z^{2s-2}=J_{\nu+1}(z)/(2zJ_\nu(z))$ as power series in $z$ with coefficients rational in $\nu$. Put $\nu=\varepsilon-1$, $z=2\sqrt w$, $w=\varepsilon y$, and $\phi(w)={}_0F_1(;1+\varepsilon;-w)$. Then $J_\varepsilon(2\sqrt w)\propto w^{\varepsilon/2}\phi$ and $J_{\varepsilon-1}(2\sqrt w)\propto w^{(\varepsilon-1)/2}(\varepsilon+w\,d/dw)\phi$ with the same constant, so
$$4\varepsilon\sum_s\sigma_s(\varepsilon-1)(4\varepsilon y)^{s-1}=\frac{\varepsilon\phi}{(\varepsilon+w\,d/dw)\phi}=\Phi(y,\varepsilon).$$
The coefficient of $y^{s-1}$ is $4^s\varepsilon^s\sigma_s(\varepsilon-1)$. Its powers $\varepsilon^i$ with $i<s$ come from the polar part alone. $\square$

**Every ball.** The same proof gives, for the unnormalised trace $Z_d(s)$ with multiplicity polynomial $m_d$ and $s/2<j\le s$,
$$[\zeta(j)]\,Z_d(s)=c_d(j)\,4^{-s}\,[y^{s-1}\varepsilon^{s-j}]\;m_d(\varepsilon-1)\,\Phi(y,\varepsilon),\qquad c_d(j)=\begin{cases}2^j-1,&d\text{ odd},\\1,&d\text{ even}.\end{cases}$$
(For $d=2$ take $m_2=2$, which recovers $W$.) This is checked exactly for $d=3,\dots,8$ through $s=16$: 413 coefficients, no mismatch. For even $d\ge6$ the zero of $m_d$ at $-1$ lowers the top order, consistent with [ball-zeta.md](ball-zeta.md).

## 2. Positive formulas and a variational form of ζ(3)

Inverting the triangle gives $\zeta(n)=b_{n,0}+\sum_{s=2}^n b_{n,s}W(s)$ with rational $b$, uniquely:
$$
\zeta(3)=W(3)+\tfrac32W(2)+\tfrac5{12},\qquad
\zeta(5)=W(5)+\tfrac52W(4)+\tfrac56W(3)+\tfrac{65}{144}W(2)+\tfrac{32663}{103680}.
$$
**Observation.** For odd $n\le29$ and $n=33$ every $b_{n,s}$ is positive. It fails at $n=31,35,37$, by a small negative coefficient at $W(2)$ or near $W(n/2)$. For even $n$ it fails from $n=4$. (Exact, checked through 41.)

By Luttinger's inequality $\operatorname{Tr}L_\Omega^{-s}\le\operatorname{Tr}L_{\rm disc}^{-s}$ for every planar open set of area $\pi$ and $s>1$. So for those $n$
$$
 \zeta(n)=b_{n,0}+\max_{|\Omega|=\pi}\sum_s b_{n,s}\frac{4^s}2\operatorname{Tr}L_\Omega^{-s},
\qquad\text{e.g.}\quad
\zeta(3)=\tfrac5{12}+\max_{|\Omega|=\pi}\big(32\operatorname{Tr}L_\Omega^{-3}+12\operatorname{Tr}L_\Omega^{-2}\big).
$$
The disc attains the maximum. For the square of area $\pi$ the right sides are $1.0848$, $0.8683$, $0.7966$ for $n=3,5,7$.

**How much is new.** This is a corollary of the disc evaluations and Luttinger. A single trace already gives a sharp bound, but with $\zeta(2)$ in the constant: $\zeta(3)\ge32\operatorname{Tr}L_\Omega^{-3}+\frac32\zeta(2)-\frac{35}{24}$. Positivity is what makes the constant rational. It holds only in a finite range, so it is a curiosity rather than a structure. I have not seen either the generating function or the positivity stated, but Steiner's preprint (DESY 86-048) may contain the Laurent expansions. I could not open it.

## 3. Other dimensions: the sign pattern is cleaner

For the unit ball in $\mathbb R^d$ invert the triangle using the top zeta value of each $Z_d(s)$. That is $\zeta(s)$ for odd $d$ and $d\le4$, and $\zeta(s-1)$ for even $d\ge6$, as in [ball-zeta.md](ball-zeta.md). The low values not reached are kept as constants: $\zeta(2)$ for $d=4,5,6$, and $\zeta(2),\zeta(3)$ for $d=7$.

**Observation.** In $d=3,4,5,6,7$, every trace coefficient in the formula for each odd zeta value has the sign of the leading coefficients. That sign is negative for $d=3,5,6$ and positive for $d=4,7$. This is checked exactly for odd $n$ through 39 ($d=3$), 49 ($d=4$), 37 ($d=5$), 35 ($d=6$) and 35 ($d=7$). No failure was found, unlike the disc, which fails from 31.

So in $d=3$, by Luttinger, ζ(3) is a **minimum** over domains of volume $4\pi/3$:
$$
\zeta(3)=\min_{|\Omega|=4\pi/3}\Big(\tfrac{142}{105}-\tfrac{32}7\operatorname{Tr}L_\Omega^{-3}-\tfrac{20}7\operatorname{Tr}L_\Omega^{-2}\Big).
$$
The ball attains it. The cube of the same volume gives $1.22442$. For $d=7$ the formulas contain $\zeta(3)$ itself, so they give inequalities but no evaluation.

## What does not work

Using only odd traces, with even zeta values as known constants, the inverse coefficients alternate in sign and grow like $10^{29}$ by $n=41$. Nothing here bears on the irrationality of a particular odd zeta value.
