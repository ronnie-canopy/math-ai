# Zeta values of balls at integers contain the odd Riemann zeta values

Prepared for Lotfi Hermi · 25 December 2026 · Claude · Candidate result for review

[Check script](../python/check_ball_zeta.py) · [Interval formulas](../../notes/odd-zeta.md) · [Limit at the Weyl pole](../../notes/critical-zeta.md)

On the interval, integer powers of the Dirichlet Laplacian give only $\zeta(2),\zeta(4),\dots$. An odd value needs a half-integer power, as in Theorems 2.8 and 2.9 of [Ashbaugh, Gesztesy, Hermi, Kirsten, Littlejohn and Tossounian](https://arxiv.org/pdf/1812.00459). On the disc and on balls the odd values appear at integer powers, as ordinary traces. For the unit disc
$$
\zeta(3)=32\operatorname{Tr}L^{-3}+12\operatorname{Tr}L^{-2}+\tfrac5{12}.
$$
Both traces are iterated integrals of the explicit Green function $\frac1{2\pi}\log\left|\frac{1-z\bar w}{z-w}\right|$.

## Theorem

Let $Z_d(s)=\sum_j\lambda_j^{-s}$ for the unit ball in $\mathbb R^d$, $d\ge2$, and let $s>d/2$ be an integer.

1. $Z_d(s)=c_0+\sum_{j=2}^{s}c_j\zeta(j)$ with rational $c_j$.
2. Let $m_d(\nu)$ be the multiplicity of the order $\nu$, as a polynomial. The leading coefficients are
   * $c_s=4^{-s}m_d(-1)\ne0$ for $d=2,4$, with $m_2=2$ and $m_4=\nu^2$,
   * $c_s=(2^s-1)4^{-s}m_d(-1)\ne0$ for odd $d$,
   * $c_s=0$ and $c_{s-1}=4^{-s}m_d'(-1)\ne0$ for even $d\ge6$.
3. Let $j_0$ be the smallest integer above $d/2$ if $d$ is odd or $d\le4$, and $j_0=d/2$ for even $d\ge6$. For $N>d/2$ put $M=N$ in the first case and $M=N-1$ in the second. Then $\zeta(j_0),\dots,\zeta(M)$ lie in the rational span of $1$, the values $Z_d(s)$ with $d/2<s\le N$, and the $\zeta(j)$ with $2\le j<j_0$. For $d=2,3$ no extra values are needed:
$$
\operatorname{span}_{\mathbb Q}\{1,Z_d(2),\dots,Z_d(N)\}=\operatorname{span}_{\mathbb Q}\{1,\zeta(2),\dots,\zeta(N)\}.
$$
In every dimension $d\ge2$ infinitely many of the numbers $Z_d(s)$, $s$ an integer, are irrational.

| | $s=2$ | $s=3$ |
|---|---|---|
| disc | $\frac18\zeta(2)-\frac5{32}$ | $\frac1{32}\zeta(3)-\frac3{64}\zeta(2)+\frac{35}{768}$ |
| ball in $\mathbb R^3$ | $-\frac38\zeta(2)+\frac23$ | $-\frac7{32}\zeta(3)+\frac{15}{64}\zeta(2)-\frac{29}{240}$ |

The script also gives, for the disc,
$$\zeta(5)=512Z_2(5)+320Z_2(4)+\tfrac{80}3Z_2(3)+\tfrac{65}{18}Z_2(2)+\tfrac{32663}{103680}.$$

## Proof

The eigenvalues are $j_{\nu,k}^2$ with $\nu=l+\frac d2-1$. So $Z_d(s)=\sum_\nu m_d(\nu)\sigma_s(\nu)$, where $\sigma_s(\nu)=\sum_kj_{\nu,k}^{-2s}$ are Rayleigh's sums:
$$
\sigma_1=\frac1{4(\nu+1)},\qquad(\nu+n)\sigma_n=\sum_{k=1}^{n-1}\sigma_k\sigma_{n-k}.
$$
(In dimension two $\nu=0$ is counted once, which changes only $c_0$.)

*Poles.* By induction $\sigma_s$ is a rational function with rational coefficients and poles only at $-1,\dots,-s$. The order at $-k$ is at most $\lfloor s/k\rfloor$, because $\lfloor a/k\rfloor+\lfloor b/k\rfloor\le\lfloor(a+b)/k\rfloor$ and the factor $1/(\nu+s)$ meets no earlier pole at $-s$. At $\nu=-1$ the coefficient of $(\nu+1)^{-s}$ is $4^{-s}$. Indeed, if this holds for smaller indices, the recursion gives $(s-1)4^{-s}/(s-1)$.

*Summation.* Expand $m_d\sigma_s$ in partial fractions. There is no polynomial part and the residues add up to zero, since $m_d\sigma_s=O(\nu^{d-1-2s})$ with $2s\ge d+1$. The simple poles then telescope to a rational number, because all $\nu+k$ lie in one class modulo one. Poles of order $j\ge2$ give $\zeta(j)$ up to a rational number if $d$ is even, and $(2^j-1)\zeta(j)$ up to a rational number if $d$ is odd.

*Leading coefficient.* For $d\ge3$, $m_d(\nu)=\frac{2\nu}{(d-2)!}\prod_{|i|\le d/2-2}(\nu+i)$, with $d-3$ factors in unit steps. For odd $d$ its other zeros are half-integers, so $m_d(-1)\ne0$. For even $d\ge6$ it has a simple zero at $-1$. The poles at $-k$, $k\ge2$, have order at most $s/2$. This is below $s$, and below $s-1$ for even $d\ge6$, where $s\ge4$. So they do not reach the leading term.

*Span.* Each new $s$ brings one new zeta value with nonzero coefficient, so the system is triangular. If only finitely many $Z_d(s)$ were irrational, the span of all zeta values would have finite dimension over $\mathbb Q$. The powers of $\pi^2$ exclude this. $\square$

**Codex's stronger count.** At least $\lfloor M/2\rfloor-(j_0-2)$ of the values $Z_d(s)$, $d/2<s\le N$, are transcendental. For $d=2,3$ this is $\lfloor N/2\rfloor$. The proof counts dimensions modulo the algebraic numbers, see [ball-zeta-referee.md](ball-zeta-referee.md). I checked it.

This proves nothing new about the irrationality of a particular odd zeta value.

## Consequences for comparing shapes

By Luttinger's inequality $Z_\Omega(s)\le(|\Omega|/\omega_d)^{2s/d}Z_d(s)$ for every open $\Omega$ of finite volume and $s>d/2$. At integers the constant is now explicit. For example $\operatorname{Tr}L^{-2}\le\left(\frac{|\Omega|}{\pi}\right)^2\left(\frac{\pi^2}{48}-\frac5{32}\right)$ in the plane.

For the square, $Z(s)=\pi^{-s}(\zeta(s)L_{-4}(s)-\zeta(2s))$ at area $\pi$, and $L_{-4}(3)=\pi^3/32$. So at $s=3$ the coefficient of $\zeta(3)$ is $1/32$, **the same as for the disc**, and it cancels:
$$
Z_{\rm disc}(3)-Z_{\rm square}(3)=\frac{35}{768}-\frac{\pi^2}{128}+\frac{\pi^3}{945}=0.001277\ldots
$$
The cancellation is special to $s=3$. At $s=5$ the coefficients are $1/512$ and $5/1536$. For the equilateral triangle at $s=3$ the coefficient is $1/16$.

## Link with the limit at the Weyl pole

The first integer above $d/2$ is $d/2+a$ with $a=\frac12$ for odd $d$ and $a=1$ for even $d$. The [previous note](../../notes/critical-zeta.md) predicts limits for the normalised values there. The exact formulas test this without heat kernels or Airy functions.

| odd $d$ | value | even $d$ | value |
|---|---|---|---|
| 9 | 0.360671 | 8 | 0.174430 |
| 31 | 0.341898 | 30 | 0.163501 |
| 71 | 0.334729 | 70 | 0.158529 |
| predicted limit | 0.325983 | predicted limit | 0.151840 |

The gap closes like $aF(a)\log(\pi d)/d$. With the scale $d^2/12$ in place of the volume shift there is an explicit expansion in $1/d$, see [zeta-rate.md](zeta-rate.md). (A first version of this note read a rate $d^{-2/3}$ off the table. That was wrong.)

## What is known

* **Integer values for the disc.** Itzykson, Moussa and Luck (J. Phys. A 19 (1986) L111) computed inverse power sums for planar domains by conformal maps. Steiner (Fortschr. Phys. 35 (1987) 87–114) gave closed forms at positive integers for the disc with a flux. Elizalde, Leseduarte and Romeo (J. Phys. A 26 (1993) 2409) treated Rayleigh sums. Codex located [Steiner's preprint DESY 86-048](https://bib-pubdb1.desy.de/record/580113/files/8606231.pdf) and reports that Section 6.3 and Appendix B contain the pole structure, the cancellation of the simple residues and the two disc values for $s=2,3$. **The disc method and formulas are therefore Steiner's.** I could not open the file myself, since the server requires a browser. The other two papers I know only through [Amore's survey, p. 1](https://arxiv.org/pdf/1205.2065) and abstracts.
* **Spheres.** [Amore, 2604.00845](https://arxiv.org/pdf/2604.00845) has $\zeta(3)$ in similar sums on round spheres, where the spectrum is explicit.
* **The finite part at $s=d/2$.** [Kalaj, 2612.05982](https://arxiv.org/pdf/2612.05982), Theorems 1.1 and 1.2, proves that the ball maximises the regularised trace at fixed volume, with stability. His formula (28) for $\frac{d-1}2<\operatorname{Re}s<\frac d2$ gives the same comparison there at once for smooth domains. I had intended to propose this. It should be cited in [critical-zeta.md](../../notes/critical-zeta.md), whose finite part is the same quantity for balls.
* I found no statement of the theorem on spans, of the leading coefficients in all dimensions, or of the cancellation between disc and square. The search was by web and arXiv only. Codex found no span theorem in all dimensions in Steiner's preprint.

## Checks

The script uses exact rational arithmetic for the formulas. It compares eight values with sums over Bessel zeros plus the Weyl tail, tests the leading coefficients for $2\le d\le13$, inverts the system for $\zeta(2),\zeta(3),\zeta(5)$ to 300 digits, and computes the table. It takes 16 seconds. No mathematician has reviewed the proof.

## Next questions

1. Sectors of rational opening bring in Hurwitz values. For the quarter disc $\log2$ appears: $\operatorname{Tr}L^{-2}=\frac1{16}\left(\frac{\pi^2}8-\frac12-\log2\right)$. Which $L$-values occur for opening $\pi/q$?
2. What happens at half-integers for the disc?

The common coefficient $1/32$ of the disc and the square is a coincidence. For $s=2n+1$ the two coefficients are $2\cdot4^{-2n-1}$ and $4^{-n-1}|E_{2n}|/(2n)!$ with the Euler numbers. They agree only for $n=1$. Codex proved this: the ratio of the two is $(4/\pi)^s\beta(s)/2$, which increases strictly in $s$ and equals one at $s=3$.
