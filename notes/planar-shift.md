# A planar shift and twelve remaining indices

Prepared for Lotfi Hermi · 25 December 2026 · candidate proof for independent review

Normalize area to $\pi$ and write $M_k=k^{-1}\sum_{i\le k}\lambda_i$, $a_*=j_{0,1}^2-2=3.78318596\ldots$. The disk at $k=1$ fixes the largest possible constant in $M_k\ge2k+a$.

**Claim.** For every open planar set of area $\pi$,

* $M_k\ge 2k+3.36$ for every $k$.
* $M_k\ge 2k+a_*$ for $k\le21$ and $k\ge34$.
* Any failure at $22\le k\le33$ requires $\operatorname{sd}(\lambda_1,\ldots,\lambda_k)<0.29 M_k$, using population standard deviation.

For area $V$ multiply the bounds by $\pi/V$. In the [Riesz paper](../tex/berezin-volume-shift.tex) this gives $1.68\pi\le r_2\le \pi a_*/2$. A counterexample to the conjectured upper endpoint would be particularly interesting.

## A heat trace estimate retaining the tail

Let $M=M_k$ and $v=k^{-1}\sum_{i\le k}(\lambda_i/M-1)^2$. Put $Q(s)=R_2(Ms)/(kM^2)$. Convexity gives $Q(s)\ge(s-1)_+^2$. The [Harrell–Hermi monotonicity theorem](https://arxiv.org/pdf/0712.4088) gives $Q(s)/s^3$ nondecreasing. The best point to switch bounds is the maximum of $(s-1)^2/s^3$ for $s\ge1$, namely $3$.

In fact $\lambda_k\le3M$. At $z=\lambda_{k+1}$ the derivative inequality $2zR_1(z)\ge3R_2(z)$ gives $z^2-4Mz+3M^2(1+v)\le0$, including ties. Thus $Q(3)\ge4+v$, because modes after $k$ can contribute. It follows that for $s\ge3$,
\[
 Q(s)-(s-1)^2\ge (s-3)^2/3+4(s-3)^3/27+vs^3/27 .
\]
Integrate against $x^3e^{-xs}/2$ on the positive half-line, using just the convexity bound below 3. By Luttinger, with $B$ the unit disk,
\[
 \frac{Z_B(x/M)}k\ \ge\ \frac{Z_\Omega(x/M)}k\ \ge\
 e^{-x}+e^{-3x}\left[\frac13+\frac4{9x}
 +\frac{v}{9x}\left(1+3x+\frac{(3x)^2}2+\frac{(3x)^3}6\right)\right].
\]
The left side increases with $M$. This improves the Jensen step in [Goel, Lemma 5.5](https://doi.org/10.5281/zenodo.25628498). The extra term is the contribution forced by the higher modes.

For $k=1$ use Faber–Krahn. For the other small indices the [checker](../python/check_planar_shift.py) substitutes the following trial values. In every row the right side strictly exceeds the left at each listed index, excluding simultaneous $M$ at most the trial value and $v$ at least the trial value.

| $k$ | Trial $M-2k$ | Trial $v$ | $x$ |
|---|---:|---:|---|
| 2–21 | 3.7832 | 0 | successive hundredths 172, 136, 119, 109, 102, 97, 94, 91, 89, 87, 85, 84, 83, 82, 81, 81, 80, 80, 79, 79 |
| 22–26 | 3.36 | 0 | 0.75 |
| 22–33 | 3.7832 | 0.0841 | 0.71 |

## An improvement to the planar Fourier multiplier

Use [Goel, (2.10) and Lemma 3.1](https://doi.org/10.5281/zenodo.25628498). With $x=|\xi|^2/(3z)$, the normalized first mean $S=8R_1(z)/z^2$ is bounded above by the average of $g(\sqrt{3x/4})$ against the probability measure $|\widehat{\mathbf1_\Omega}(\xi)|^2\,d\xi/((2\pi)^2\pi)$. I claim
\[
 g(\sqrt{3x/4})\le\frac{7}{25(1+x)}+\frac{18}{25}e^{-x}.
\]
For $0\le x\le4/3$ the left side is $1-x+3x^2/10$. Even $e^{-x}$ dominates it since $(e^{-x}-1+x)/x^2=\int_0^1(1-t)e^{-tx}\,dt$ decreases and exceeds $3/10$ at $4/3$ (use the fifth Taylor polynomial).

For $x\ge4/3$ the integral in Goel's Lemma 3.1(a), paired at opposite arguments, gives
\[
 xg(\sqrt{3x/4})=\frac29\,\mathbb E(1-4T^2/(3x))^{-1},
\]
where $T$ has density proportional to $(1-t^2)^{5/2}$ on $(-1,1)$. This is convex in $1/x$ with endpoint values $2/9$ and $4/15$. Its chord is $2/9+8/(135x)$. To dominate this decreasing chord on each of $[4/3,3],[3,4],[4,26/5]$, compare its left endpoint to $7x/(25(1+x))$ at the left plus $18xe^{-x}/25$ at the right. From $26/5$ onward the rational term alone suffices. These four strict comparisons are in the checker.

Both multipliers have positive radial decreasing kernels, so rearrangement bounds their averages above by the disk averages. Goel's Lemmas 5.1–5.2 give the resolvent deficit. For the heat kernel at $t=1/(3z)$ the disk loses overlap area at least $2r-r^3/6$ under translation by distance $r$. Its loss has derivative $2\sqrt{1-r^2/4}$ up to $2$ and zero thereafter. The heat displacement has first and third moments $\sqrt{\pi t}$ and $6t\sqrt{\pi t}$. Hence
\[
 1-S\ge D(z):=\frac7{25}\frac2{\sqrt{9+12z}}
 +\frac{18}{25}\frac2{\sqrt{3\pi z}}\left(1-\frac1{6z}\right).
\]
Here the heat loss before substitution is $2\sqrt{t/\pi}(1-t/2)$.

At $z=4k+\sqrt k$, $k(z-M_k)\le R_1(z)$ gives
\[
 M_k-2k\ge -1/8+\frac{z^2}{8k}D(z).
\]
The right side increases. Indeed $z^{3/2}/k=(4b+1)^{3/2}/\sqrt b$ increases for $b=\sqrt k\ge1$, as does $\sqrt z D(z)$. At 27 and 34 the bounds exceed 3.3848 and 3.7856 respectively. This completes the argument.

## A dimension-independent variant

There is a simple improvement to Goel's resolvent comparison in **every** $d\ge2$. Set $D=d+2$, $x=Dy^2/3$. Then
\[
 g(y)\le\tfrac12((1+x)^{-1}+e^{-x}).
\]
Indeed the operator in Lemma 3.1(b) becomes $Lf=2x(1-3x/D)f'+(1+3x)f$. On the rational term $Lf-1=(2+6/D)x^2/(1+x)^2$. On the exponential it is $(1+x+6x^2/D)e^{-x}-1$. Their sum is nonnegative since
\[
 (1+2x-x^2)e^x\le(1+x)^3 .
\]
Compare Taylor coefficients through degree three and observe that $1+3n-n^2<0$ from degree four onward. The same integrating factor as Goel's Lemma 3.1(c) gives the comparison on both sides of $y=1$. Since $e^{-x}<(1+x)^{-1}$ for $x>0$, this improves the resolvent multiplier strictly. The planar proof uses a larger heat weight. No optimality of these weights is claimed.

## Reproduction and scope

Run `python3 python/check_planar_shift.py` with SciPy and python-flint. SciPy proposes brackets only. At 180 bits Arb checks all signs and final strict comparisons. For $0\le l<56$ it isolates the first 17 roots each. No root precedes $\max(2,l)$ by the radial Rayleigh quotient for $l\ge2$ and the alternating Bessel series for $l=0,1$. Beyond 2 the transformed equation for $\sqrt x J_l(x)$ gives spacing at least $\pi/\sqrt{17/16}>3$. The sign samples are at most two apart.

For the omitted terms use $j_{l,k}^2\ge l^2+\pi^2(k-1/4)^2$ as in the [referee report](riesz-sharp-referee.md). For each omitted coordinate the first Gaussian term and its geometric majorant bound the tail. The unrestricted sums in the opposite coordinate are bounded by $1+\sqrt{\pi/t}$ for angular orders including multiplicity and $1+1/(2\sqrt{\pi t})$ for radial indices, by integral comparison. The doubly omitted corner is harmlessly counted twice.

The proof uses Goel's Dirichlet Fourier reduction, Luttinger's rearrangement and the Yang inequality as inputs. Check priority separately. The universal multiplier and planar constants are proposals for review. The original papers and reading packet are unchanged.

