# Explicit bounds for the disk contour argument

For Lotfi Hermi · 25 December 2026 · Candidate estimate pending review

Use [the contour formula](disk-contour.md) with $R=\sqrt z$, $p=\sigma-1$. For **$7/3\le\sigma\le5/2$** the quadratic coefficient is negative above the ground level whenever $n\ge7000$ or $z\ge10^{48}$, for all modes $n\ge2$ covered by either condition. This includes the proposed threshold $2.3372316\ldots$. The enormous energy bound is a first explicit estimate. It does not close the threshold question.

Together with [the finite window](disk-window.md) and [the mode-two tail](disk-tail.md), a counterexample at the proposed threshold would have to satisfy
$$
3600<z<10^{48},\quad 2\le n<7000,\quad n\le2\sqrt z,
$$
with $z>160000$ for mode two. All claims concern the second variation only.

## Uniform error with constants

Suppose $R\ge10$ and $1\le q\le2R$. Set $a=q/R$, $J_q=I_q/R^{2p+3}$ in the contour notation. We prove
$$
|J_q+K_p(a)|\le 16/R+
\min\left\{605/q+4763/q^2,\quad 6700(14/R)^{2/9}\right\},
\tag{1}
$$
using the second alternative only for $R\ge14$.

Write $u=R^2v$, $|v|=1$, $\delta=|1-v|$, $s=m/R$, $E_m=F_m-A_m$. The phase estimate in Section 2 of the contour note gives $|N_m-P_m|\le1$. Indeed for phase variable $P_m\ge1$ the error in units of cycles is at most $5/(24\pi P_m)$, and below one use the upper count and nonnegativity. After integration by parts the product formula therefore gives
$$
|E_m|\le9/\delta,\qquad |u E_m'|\le34/\delta^2.
$$
To check constants let $B_j=\int_0^\infty |v-x|^{-j}dx$. For $\Re v\ge0$ use the full line and $|\Im v|\ge\delta/\sqrt2$, giving $B_2\le\pi\sqrt2/\delta$, $B_3\le4/\delta^2$. For $\Re v\le0$ the bounds $\pi/2,1$ suffice. Apply $2B_2$ and $2B_2+4B_3$ respectively.

Since $|s^2-v|\ge\delta/2$, the Riccati equation gives
$$
\left|E_m-\frac{v}{2(s^2-v)}\right|
\le\frac{106}{R\delta^{5/2}} .
$$
For $|s|\le6$ the correction has derivative in $s$ bounded by $24/\delta^2$. The difference quotient $G=(F_{m+q}-F_m)/q$ and its leading term $H=H_a(s,v)$ thus satisfy
$$
|G-H|\le\min\left(\frac{18}{q\delta},\frac{250}{R\delta^{5/2}}\right),\qquad
|H|\le2/\sqrt\delta .
$$
The last inequality uses $|s^2/(s^2-v)|\le1+2/\delta$. The summation in the contour formula has at most $7R$ terms. Integrate $|G-H|(2|H|+|G-H|)$ with weight $\delta^p$ against normalized angular measure. The moments of $\delta^{p-3/2}$ and $\delta^{p-2}$ are at most $6/5$ and $2.1$, using $\delta\ge2|\theta|/\pi$ for $|\theta|\le\pi$. This gives $605/q+4763/q^2$.

Alternatively set $D=(14/R)^{2/3}$ and $b=\min(1,(D/\delta)^{3/2})$. Then $|G-H|\le18b/\delta$ and the weighted error per term is at most $432b\delta^{p-2}$. With $x=2|\theta|/\pi$ the average of $b\delta^{p-2}$ is bounded by
$$
\frac{1.13}2\int_0^\infty x^{-2/3}\min(1,(D/x)^{3/2})\,dx
=\frac{1.13}2(3+6/7)D^{1/3}<2.2D^{1/3}.
$$
This gives the second alternative.

## Integrate before estimating the mesh error

For $G$ replaced by $H$, Section 4 of the contour argument evaluates the contour at each mesh point individually. The remaining sum has spacing $1/R$ in $s$ and integrand
$$
g(s)=(2s+a)^2[1-(s+ba)^2-b(1-b)a^2]_+^p,\quad 0<b<1.
$$
Its support lies in $[-3,3]$. Its height is at most 16 since $|s+ba|\le1$. It has at most two positive lobes, each log concave, so its total variation is at most 64. The rectangular rule error is at most $64/R$. The mixing measure $(2/\pi)\sqrt{b(1-b)}\,db$ has mass $1/4$, proving the remaining $16/R$ in (1).

## Bounds on the profile and conclusion

The profile decreases with $p$. Take $b$ distributed as Beta$(3/2,3/2)$, $T=(1-2b)^2$, $w=a^2/4$, $c=1-w+wT$. Integrating first in $s+ba$ gives
$$
K_{3/2}(a)=\frac{\pi}{16}\mathbb E[c^3+6wTc^2]
=\frac{\pi}{16}(1-3w/4+3w^2/8-5w^3/64).
$$
Here $\mathbb E T^j=\binom{2j}{j}/(4^j(j+1))$. The polynomial decreases on $[0,1]$. Thus $K_p(a)>0.107$ everywhere and $K_p(a)>0.19$ for $w\le0.01$. At $a=1/R$, bounding by the $p=1$ integrals gives $K_p(1/R)\le4/15+1/(3R^2)\le0.27$.

For $n>2R$ the direct sign argument applies. Otherwise the sign is that of $J_n-J_1/n^2$. For $n\ge7000$ use $R\ge n/2$ and $|J_1|<5400$ to get the upper bound
$$-0.107+637/n+(4763+5400)/n^2<0.$$
For $R\ge10^{24}$ the second error in (1), including the mesh error, is below $0.0671$. For $n=2$ use $-0.19+0.0671+(0.27+0.0671)/4<0$. For $n\ge3$ use $-0.107+0.0671+(0.27+0.0671)/9<0$.

The [short rational check](../python/check_disk_effective.py) verifies the polynomial and arithmetic margins. It presupposes the analytic inequalities. The main loss comes from estimating squared differences term by term near the positive real axis. The next improvement should bound the sum before applying absolute values.
