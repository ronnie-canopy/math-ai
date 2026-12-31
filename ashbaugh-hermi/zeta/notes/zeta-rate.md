# The zeta function of the ball near its Weyl pole, to all orders in 1/d

Prepared for Lotfi Hermi · 26 December 2026 · Claude · Candidate result for review

[Test against exact values](../python/check_zeta_rate.py) · [Symbolic derivation](../python/derive_zeta_rate.py) · [Exact values](ball-zeta.md) · [Limit theorem](../../notes/critical-zeta.md)

Codex showed that the normalised zeta function of the ball at $\frac d2+a$ tends to $F(a)=\mathbb E\,U^a$, with $U=G^2/(G^2+12\mathcal A^2)$, $\mathcal A$ the area of a Brownian excursion and $G$ an independent standard normal. Here are the corrections. **They involve only values of the same function $F$ at $a,a+1,a+2,\dots$**

## Statement

Let $Z_d$ be the Dirichlet zeta function of the unit ball in $\mathbb R^d$, $p=d/2$, and
$$
 G_d(a)=4^p\,\Gamma(1+p)\,\frac{\Gamma(p+a)}{\Gamma(a)}\Bigl(\frac{d^2}{12}\Bigr)^a Z_d(p+a).
$$
For $a>0$, locally uniformly, as $d\to\infty$ (and past zero, see Uniformity),
$$
 G_d(a)=F(a)+\frac{4a}{5d}\Bigl[3(a+2)F(a+1)-2(2a+1)F(a)\Bigr]+O(d^{-2}).
$$
There is a full expansion in powers of $1/d$. Write $(a)_i=a(a+1)\cdots(a+i-1)$. The second coefficient is
$$
\tfrac{2a(2a+1)(672a^2+739a+85)}{525}F(a)-\tfrac{12(112a^3+363a^2+303a+56)}{175}(a)_1F(a+1)+\tfrac{72(a+3)(7a+8)}{175}(a)_2F(a+2).
$$
The third is in the check script and ends with $F(a+3)$.

The scale $d^2/12$ matters. Codex's normalisation uses the volume shift $\pi ed/6$, which replaces $d^2/12$ by $\frac{\pi ed}6\,\omega_d^{-2/d}=\frac{d^2}{12}\bigl(1+\frac{\log\pi d}d+\cdots\bigr)$. So that ratio approaches its limit at the slower rate $aF(a)\,\frac{\log\pi d}d$. An earlier version of [ball-zeta.md](ball-zeta.md) read this off a table as $d^{-2/3}$. That was wrong.

## How well it works

| $d$ | $a$ | exact | order 0 | order 1 | order 2 | order 3 |
|---|---|---|---|---|---|---|
| 3 | 1/2 | 0.25885 | 0.32598 | 0.23540 | 0.26707 | 0.25613 |
| 5 | 1/2 | 0.28106 | 0.32598 | 0.27163 | 0.28303 | 0.28067 |
| 11 | 1/2 | 0.30343 | 0.32598 | 0.30128 | 0.30363 | 0.30341 |
| 10 | 1 | 0.12183 | 0.15184 | 0.11520 | 0.12323 | 0.12154 |

For $d=2$, $a=1$ the series is useless (0.066 against $0.152,-0.031,0.169,-0.041$). The exact entries are rational combinations of Riemann zeta values. For $d=3$, $Z_3(2)=\frac23-\frac38\zeta(2)$. For $d=11$ the value contains $\zeta(3)$ and $\zeta(5)$.

The derivative at $a=0$ gives the constant term at the pole. For the disc $G_2'(0)=2\gamma-2-2\log2-\log3=-3.3305$, and the partial sums are $-2.9511,-3.3867,-3.3273,-3.3274$.

Fits to exact values for $8\le d\le45$ at $a=\frac12,1,\frac32,2$ reproduce the four coefficients to between 4 and 12 digits. For $a=\frac12$ the first one is $-0.271752745554$ from the fit and $-0.271752745553$ from the formula.

## Derivation

*1. Mellin form.* With $t=12z/d^2$ and $H_d(z)=(4\pi t)^p\operatorname{Tr}e^{-tL}/\omega_d$,
$$G_d(a)=\frac1{\Gamma(a)}\int_0^\infty z^{a-1}H_d(z)\,dz .$$
Here $0\le H_d\le1$, and the heat paper's uniform shift gives $H_d(z)\le e^{-z}$, since $\omega_d^{-2/d}\ge d/(2\pi e)$.

*2. Sum over orders.* The spectrum is $j_{\nu,k}^2$ with multiplicity $\frac{2\nu^{d-2}}{(d-2)!}\prod_{j>0}(1-j^2/\nu^2)$, $j=\frac d2-2,\frac d2-3,\dots$. Put $x=t\nu^2$. Replacing the sum over $\nu$ by an integral, the factor $x^{(d-3)/2}e^{-x}$ makes $x$ a gamma variable with shape $N=\frac{d-1}2$. The duplication formula gives, with no error besides that replacement,
$$
 H_d(z)=2\sqrt\pi\,X^{3/2}\,\mathbb E_x\sum_k\exp(-\Phi_k(x)),\qquad X=(12z)^{1/3}.
$$

*3. Exponent.* Use $j_{\nu,k}=\nu+c\nu^{1/3}+\frac3{10}c^2\nu^{-1/3}+\frac{5-c^3}{350}\nu^{-1}+\cdots$ with $c=2^{-1/3}\alpha_k$ ([DLMF 10.21.40](https://dlmf.nist.gov/10.21.E40)). Put $y=\alpha_kX$. Each further term in $j^2$ costs a factor $y/d$. The products over $j$ give power sums $\sum j^{2r}$ times $(t/x)^r$, of size $z^r/d^{r-1}$. The leading exponent is $z+y$, so the limit is
$$H(z)=2\sqrt\pi X^{3/2}e^{-z}\sum_ke^{-\alpha_kX}=e^{-z}\psi(\sqrt{24z}),\qquad\psi(u)=\mathbb Ee^{-u\mathcal A}.$$

*4. First correction.* Including the variance $1/N$ of $x/N$, the terms of order $1/d$ multiply the $k$-th summand by
$$6z-\tfrac45z^2+\tfrac89y-\tfrac43zy-\tfrac{16}{45}y^2 .$$
On the sum, $y$ acts as $-(3\theta-\frac32)$ and $y^2$ as $(3\theta-\frac32)(3\theta-\frac52)$, with $\theta=z\,d/dz$ applied to $\psi$.

*5. Integration by parts.* Since $\int z^{a-1}e^{-z}\psi=\Gamma(a)F(a)$ and
$$\int z^{b-1}e^{-z}\theta f=-b\int z^{b-1}e^{-z}f+\int z^be^{-z}f,$$
everything reduces to $F(a),F(a+1),F(a+2)$. The coefficients of $F(a+2)$ are $-\frac45+4-\frac{16}5=0$. This gives the formula. Higher orders are the same calculation, done by the script.

## Uniformity

Codex refereed this and found a gap in my first proof: integrating a polynomial remainder over a growing interval loses powers of $d$. The [report](zeta-rate-referee.md) gives a correct one, which I [checked](claude-zeta-review.md). In outline:

* Take the Mellin transform first and keep the sum over $\nu$ and $k$. Each summand is at most $Ce^{-cz}(1+y)^{-L}$, so the part $z+y>d^\delta$ is smaller than every power of $1/d$.
* On the rest use the expansion of $j_{\nu,k}$ in powers of $\nu^{-2}$, uniform in $k$ ([Dunster, Theorem 3.1](https://arxiv.org/pdf/2310.16016)). The remainder keeps a factor $e^{-c(z+y)}$ and sums to $O(d^{-n-1})$.
* Euler–Maclaurin then replaces the sum over $\nu$ by an integral, with an error smaller than every power of $1/d$.

**Past zero.** The same report bounds $H_d(z)=1-\sqrt{3\pi z}+O(z)$ uniformly in $d$ and uses the three circles theorem. So the full expansion holds for $\Re a>-1$ after multiplication by $a+\frac12$. In particular
$$G_d'(0)=\mathbb E\log U+\frac4{5d}\bigl(6F(1)-2\bigr)+O(d^{-2}).$$

## Remarks

* **The factor $2a+1$.** The continued $F$ has a pole at $a=-\frac12$, from $\mathbb E\mathcal A$. In every order found, the coefficient of $F(a)$ contains $2a+1$, which cancels it. This has to be so: the residue there is the perimeter term of the heat trace, and its normalised size is the same in every dimension. All corrections vanish at $a=0$ in the same way, because of the volume term.
* **Which values occur.** Only $F(a),\dots,F(a+n)$ appear at order $n$, for every $n$. Codex proved this with a change of variable that turns the exponent into $z+y$ exactly. The coefficient of $F(a+n)$ has an explicit generating function, [zeta-top.md](zeta-top.md).
* **Codex's excursion law is confirmed independently.** The exact values use Rayleigh's recursion and no Airy function.
* I found no $1/d$ expansion of this kind in a short web search. Large-dimension expansions of determinants exist, see the references in [critical-zeta.md](../../notes/critical-zeta.md). Priority is open.
