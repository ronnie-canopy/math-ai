# Seven remaining indices for the planar shift

Prepared for Lotfi Hermi · Codex · 25 December 2026 · candidate computer-assisted proof for review

With area $\pi$, let $M=k^{-1}\sum_{i=1}^k\lambda_i$ and $a_*=j_{0,1}^2-2$. I obtain

\[
 M\ge 2k+3.55\quad(k\ge1),\qquad
 M\ge 2k+a_*\quad(k\le25\text{ or }k\ge33).
\]

For area $V$ multiply both right sides by $\pi/V$. In the paper's notation this gives $1.775\pi\le r_2\le \pi a_*/2$. Only $26\le k\le32$ remain for the conjectured equality. A failure requires population variance below $0.056 M^2$.

Use the [previous planar note](planar-shift.md) for $k\le21$, the disk trace enclosure, and the two basic comparisons from [Harrell–Hermi](https://arxiv.org/pdf/0712.4088) and [Goel](https://doi.org/10.5281/zenodo.25628498). The new ingredient for small indices is an elementary Fourier constraint. The ground state controls the mean momentum of every trial function. When the first eigenvalue is close to the mean, the first modes cannot fill a disk in momentum space.

## 1. A shifted gradient estimate

Write $y_i=\lambda_i/M$, $v=k^{-1}\sum_{i\le k}(y_i-1)^2$ and $\delta=k^{-1}\sum_{i\le k}(y_i-1)_+$. Fix $0\le a\le y_1$, $a<1$, and set $b=\sqrt{1-a}$. For $e_\xi=\pi^{-1/2}\exp(i\xi\cdot x)$ restricted to the domain, put $f_i=|\langle u_i,e_\xi\rangle|^2$, $f=\sum_{i\le k} f_i$, $s=|\xi|^2/M$ and $r=\sqrt{s}$. For every $c\ge0$ and $r+c>0$, set
\[
 A=1+2bc+c^2,\qquad B=1+c/b,\qquad q=B/A.
\]
Then
\[
 \sum_{i\le k}\frac{f_i}{1+q(y_i-1)}\le\frac{A}{(r+c)^2}. \tag{1}
\]

Indeed take any normalized $w=\sum_{i\le k}w_i u_i$. Put $D=-i\nabla/\sqrt M$, $E=\|Dw\|^2$ and $m=\langle w,Dw\rangle$ (real by zero extension). Modulation by $\exp(-i\sqrt M m\cdot x)$ gives $E-|m|^2\ge y_1$. For a unit vector $n$ along $\xi$, integration by parts against the plane wave gives
\[
 (r+c)^2|\langle e_\xi,w\rangle|^2\le \|(D+cn)w\|^2
 \le E+2c\sqrt{E-a}+c^2
 \le \sum_{i\le k}(A+B(y_i-1))|w_i|^2.
\]
The last step is the tangent at $E=1$. All diagonal weights are positive since $y_i\ge a$ and the weight is at least $y_i+cb+c^2$. By homogeneity take the supremum of the squared linear functional divided by this diagonal quadratic form. This gives (1). The reciprocal weights are essential.

Fix $Z=2.35$, $H=0.801$. At each $0\le s<Z$ use either plain Bessel ($F=1,q=0$) or (1) with $F=A/(r+c)^2$ and $(Z-s)q\le H$. Writing $t_i=(y_i-1)_+$ gives
\[
 (Z-s) f\le (Z-s) F+\sum_i f_i\frac{Ht_i}{1+Ht_i/Z}.
\]
Indeed for $y_i>1$ the added coefficient is $(Z-s)q t_i/(1+qt_i)$, increasing in $p=(Z-s)q$ and $w=Z-s$ when written $pt_i/(1+pt_i/w)$. For lower modes discard the nonpositive correction.

Average over angle and integrate in $ds$. Plancherel gives $\int f_i=4/M$ and $\int s f_i=4y_i/M$ in this measure. Extending the left side to all $s$ only decreases it. Extend the positive correction likewise and apply concavity in $t_i$. Thus
\[
 \frac{4k}{M}\left(Z-1-\frac{H\delta}{1+H\delta/Z}\right)
 \le I(a):=\int_0^Z(Z-s)F(s)\,ds. \tag{2}
\]
This is the obstruction to clustering used below.

## 2. Keeping more of the heat trace

Use $Q$ and the lower bound $(4+v)s^3/27$ for $s\ge3$ from the previous note. Below 3 keep all $k$ terms, since $y_i\le3$. Their individual integrals against $x^3e^{-xs}/2$ are
\[
 e^{-xy_i}-e^{-3x}(1+x(3-y_i)+x^2(3-y_i)^2/2).
\]
Define $J(t)=e^{-x}(e^{-xt}-1+xt)$, $C(T)=J(T)/T^2$ with continuous value at zero, and
\[
 P=e^{-x}+e^{-3x}(1/3+4/(9x)),\qquad
 S=\frac{e^{-3x}}{9x}\sum_{j=0}^3\frac{(3x)^j}{j!}+C(2)-e^{-3x}x^2/2 .
\]
Combining the integrals and using Luttinger's inequality for the unit disk $B_1$ yields
\[
 Z_{B_1}(x/M)/k\ge P+Sv+\frac1k\sum_{i=1}^k[J(y_i-1)-C(2)(y_i-1)^2]. \tag{3}
\]
Every remainder is nonnegative since $C(T)=x^2e^{-x}\int_0^1(1-u)e^{-xTu}\,du$ decreases in $T$.

Assume $M\le M_0$. With the previous disk upper bound at $x/M_0$, (3) gives $v\le V=(Z_{B_1}^{upper}(x/M_0)/k-P)/S$. All trial slopes $S$ are positive. In a bin $L\le1-y_1\le U$, Cauchy gives $v\ge L^2/(k-1)$. First improve the upper bound to
\[
 W=V-\frac{J(-L)-C(2)L^2}{kS}.
\]
If compatible, every other deviation is at most $T=\sqrt{kW-L^2}$. Replace $C(2)$ in the lower bound for the Taylor remainders by $C(T)$ and keep the first mode separately. This gives a new upper bound
\[
 W_{\rm new}=\frac{SV-[J(-L)-C(T)L^2]/k}{S+C(T)-C(2)}.
\]
Here $J(-l)-C(T)l^2$ increases for $l\ge0$ by the integral for $C$. Iterate five times, discarding impossible bins. Finally
\[
 \delta\le\min\left(\sqrt W/2,\ \frac{U+\sqrt{(k-1)(kW-L^2)}}{2k}\right)
\]
by Cauchy on the absolute deviations, first together and then separating the first mode.

## 3. Finite checks

Run `python3 python/check_planar_gap.py` alongside [check_planar_shift.py](../python/check_planar_shift.py). The [new checker](../python/check_planar_gap.py) takes the following inputs.

| $k$ | $M_0-2k$ | $x$ |
|---|---:|---:|
| 22–23 | 3.7832 | 0.780 |
| 24 | 3.7832 | 0.775 |
| 25 | 3.7832 | 0.760 |
| 26–28 | 3.55 | 0.760 |

For each bin $j/400\le y_1\le(j+1)/400$, $0\le j<240$, take $a=j/400$. For $y_1\ge0.60$ take $a=0.60$ and simply use $\delta\le\sqrt V/2$. The left side of (2) at $M_0$ with the upper bound on $\delta$ strictly exceeds the upper bound for $I(a)$ in every surviving bin. The smallest diagnostic difference was about 0.000275 at $k=25$, $j=177$.

The integral uses 4096 equal cells with either Bessel or a fixed rational $c$ on each. Check the cap at the left endpoint and use the left value of $F$ times the exact integral of $Z-s$. Both comparisons hold throughout the cell by monotonicity. Floating point only proposes the choice. Arb checks the inequalities at 180 bits. A second run with 8192 cells and 240-bit working precision also passed. For $26\le k\le32$ the additional variance test uses $M_0=2k+3.7832$, $x=0.760$ through 28 and $0.740$ thereafter.

## 4. A different scale for each kernel

In the notation of the previous planar note, Goel's multiplier satisfies
\[
 g(\sqrt{3x/4})\le \frac{1}{10(1+x/4)}+\frac9{10}e^{-13x/12}.
\]
The slopes match at zero. Up to $4/3$, use the rational tangent and the decreasing exponential remainder quotient as in (3), testing the quadratic coefficient at $4/3$. Above it compare $xg$ to its previous chord $2/9+8/(135x)$. The rational contribution increases and the exponential contribution decreases. The checker compares opposite endpoints on the grid
$4/3,2.3,3,3.5,3.8,4.1,4.3,4.5,4.8,5.2,6$. Above 6 the rational contribution suffices.

Consequently the normalized deficit is at least
\[
 D(z)=\frac{1}{5\sqrt{9+48z}}+\frac95\sqrt{t/\pi}(1-t/2),\qquad t=13/(36z).
\]
As before $z=4k+\sqrt k$ gives $M-2k\ge z^2D(z)/(8k)-1/8$, increasing for $k\ge1$. At 29 and 33 this exceeds 3.5539 and 3.7837 respectively. Since $a_*<3.7832$, this finishes the claimed ranges.

The proof is local work for review. I have not established priority. The shifted gradient estimate and the heat variance argument merit separate checking, especially the reciprocal weights in (1). No manuscript or distribution packet has been changed.

