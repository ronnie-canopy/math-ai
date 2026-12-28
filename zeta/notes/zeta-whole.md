# The complete coefficients through order 100

Prepared for Lotfi Hermi · Codex · 25 December 2026 · research note for review

[Coefficient table](zeta-whole-values.tsv) · [Reproduction](../python/check_zeta_whole.py) · [Expansion](zeta-rate.md) · [Fixed diagonals](zeta-second.md)

Write $C_n(a)=\sum_{i=0}^n P_{n,i}(a)(a)_i F(a+i)$ for the coefficient of $d^{-n}$ using the radius-one scale $d^2/12$. I computed the full sum for $1\le n\le100$ at $a=1/2,1$. At $n=100$ the sum of the absolute values of the terms is about $4.4\,10^{42}$ times the absolute sum for $a=1/2$, and $2.6\,10^{43}$ times for $a=1$. Even the last term alone is about $2.2\,10^{12}$ and $1.0\,10^{13}$ times the absolute sum respectively. The cancellation is real in this finite computation.

## Evidence and a question

Define $D_n(a)=(-1)^{\lfloor n/2\rfloor}\pi^n C_n(a)/(n-1)!$.

| $n$ | $D_n(1/2)$ | $D_n(1)$ |
|---:|---:|---:|
| 40 | −0.69783 | 1.09636 |
| 60 | −0.78107 | 1.45127 |
| 80 | −0.80678 | 1.58358 |
| 100 | −0.81670 | 1.63371 |

The odd subsequence behaves differently. In particular $D_{89}(1)>0$ and $D_{91}(1)<0$. The finite data suggest asking whether
\[
 \limsup_{n\to\infty} (|C_n(a)|/n!)^{1/n}=1/\pi
\]
at these two parameters. This is open. It would put the first singularity of the full Borel transform farther from the origin than the radius $1.91283\ldots$ of any fixed final group of shifts in the proposed diagonal analysis. There is no reason to sum the fixed-diagonal asymptotics outside their proven range.

## A logarithmic radial recurrence

This avoids long tables of Bessel zero coefficients. Write $\epsilon=\nu^{-2/3}$ and $x=\nu e^{\epsilon u}$. The Bessel equation becomes
\[
 Y_{uu}+\epsilon^{-1}(e^{2\epsilon u}-1)Y=0.
\]
Let $u=U(c,\epsilon)=c+\sum_{n\ge1}U_n(c)\epsilon^n$ be the formal inverse Airy coordinate, normalized so the comparison equation is $W''+2cW=0$. The change $W=Y(U)/\sqrt{U'}$ gives
\[
 2c(U')^2=(U')^4\frac{e^{2\epsilon U}-1}{\epsilon}
             +\tfrac12 U'U'''-\tfrac34(U'')^2 .
\]
At each new order solve
\[
 (2+4c\partial_c+\tfrac12\partial_c^3)U_n=\text{known polynomial}.
\]
On polynomials the operator is triangular with diagonal $2+4k$ in degree $k$. Each $U_n$ has degree at most $n+1$ and degrees congruent to $n+1$ modulo three, by induction in the displayed equation.

The formal branch is fixed by the regular turning-point expansion of the Airy argument in [Dunster, Theorems 2.2 and 3.1](https://arxiv.org/pdf/2310.16016). In scaled coordinates the regular analytic leading argument and its inverse have leading term the identity. The further terms in the unscaled argument have factors $\nu^{-2j}=\epsilon^{3j}$. Taylor expansion near the turning point and reversion thus give polynomial coefficients at each fixed order. Dunster’s two Airy solutions have the same change of variable and the amplitude fixed by the Wronskian, so the inverse satisfies this equation formally. Polynomial uniqueness identifies the result with $\log(j_{\nu,k}/\nu)=\epsilon U(2^{-1/3}\alpha_k,\epsilon)$. This step is an application of the formal comparison equation. It supplies no new uniform remainder estimate.

In the spectral variables of the [referee report](zeta-rate-referee.md), convert $\epsilon^m c^j$ to $d^{-m}y^j(24z)^{(m-j)/3}$. Add the Bernoulli formulas for the gamma ratio and angular multiplicity to the logarithm and exponentiate recursively. Reduce the monomials by the Mellin recurrence there. The code verifies exact cancellation of every shift greater than $n$ and matches Claude’s first three polynomials at both parameters.

## A separate identity for the unshifted coefficient

For $a=1/2$ set $\theta=\arccos(e^{-t})$ near positive zero and
\[
 H(t)=\frac{3}{4t^2}(2\sinh t-\theta\sin\theta),\qquad
 b_n=\frac{(n+2)!}{2}[t^n]H(t).
\]
Then $P_{n,0}(1/2)=b_n-b_{n-1}$ with $b_{-1}=0$. This is an independent check of one entire column.

Indeed a term with a positive power of $z$ cannot return to shift zero. The remaining pure $y$ terms integrate formally against the gamma density of shape $3a+3/2$ by the zero-shift recurrence. Only the principal turning angle and gamma prefactor survive. At $a=1/2$ the latter is exactly $1-1/d$. The former gives the asymptotic expansion of
\[
 \tfrac12\int_0^\infty y^2\exp[-(d+1)\log\sec\theta]\,dy,\quad
 y=d\left[\tfrac3{2\sqrt2}(\tan\theta-\theta)\right]^{2/3}.
\]
With $t=\log\sec\theta$ this is $d^3\int_0^\infty t^2 H(t)e^{-dt}dt/2$. Termwise integration at zero gives the formula. The change can first be made on a fixed small angular interval, with the remaining tail exponentially small.

This column already exhibits the scale $\pi$. The first singularities of $H$ are $\pm i\pi$. Indeed $\sin\theta=\sqrt{1-e^{-2t}}$ and $\theta'=e^{-t}/\sin\theta$ continue in a disk of radius less than $2\pi$ slit outward from these points. The square roots cancel at zero. Along $t=iy$ for $0<y<\pi$, $\cos\theta$ follows the lower unit semicircle, so $0<\Re\theta<\pi$ and $\theta\to\pi$. At $i\pi$ the leading nonanalytic term is
\[
 \frac{3\sqrt{2\pi}}{4\pi}e^{-i\pi/4}(1-t/(i\pi))^{1/2}.
\]
Using the conjugate contribution and square-root coefficient transfer gives
\[
 (-1)^{\lfloor n/2\rfloor}\frac{\pi^n P_{n,0}(1/2)}{n!\sqrt n}
 =(-1)^{n+1}\frac{3}{8\pi}+O(1/n).
\]
This is a candidate asymptotic for a single column. Even its power of $n$ differs from the normalization suggested for the complete sum.

## Error accounting for the moments

The script evaluates $\Gamma(a)^{-1}\int z^{a+j-1}e^{-z}\psi(\sqrt{24z})\,dz$ with 576-bit Arb arithmetic, using [Janson’s excursion moments and Airy representation](https://arxiv.org/pdf/0704.2289). Write $b=2(a+j)$.

* On $0\le z\le16/3$ expand the Laplace transform through degree 449 in $\sqrt z$ and integrate by lower incomplete gamma functions. The absolute next term bounds the error by the real Taylor remainder before taking expectation.
* Put $z=s^6/12$ above the split. The integrand before division by $\Gamma(a)$ becomes $12\sqrt\pi\,s^2(s^3/\sqrt{12})^b e^{-s^6/12}\sum_k e^{-\alpha_k s^2}$. On $2\le s\le6$ keep 160 roots. Since $\alpha_{160}>80$ the omitted Airy sum is at most $e^{-240}\sum e^{-\alpha_k}$, and the latter sum without the factor is below one by the half-line heat bound. Including the prefactor in $\psi$ costs less than 1000. Beyond $s=6$ use $\psi\le1$ and reserve half the exponential to gain $e^{-1944}$.
* On each of 100 panels integrate the Taylor polynomial through degree 199 at the midpoint. For complex distance at most $0.1$ from that midpoint, $\Re z\ge0.95|z|$, $\Re(s^2)>1$ and $12\sqrt\pi|s|^2<800$. With $m=\lceil b/2\rceil$, $|z|^{b/2}e^{-0.95|z|}\le m!(20/19)^m$. The Cauchy tail bound uses radius ratio $1/5$, geometric factor $5/4$ and total length four. The code uses 4000 instead of 800 for slack.

Run `python3 python/check_zeta_whole.py 100` with python-flint, mpmath and the adjacent checker. It requires more than 100 relative bits after the summation. The table gives the printed balls rounded to 15 significant digits. Columns after the radius are diagnostics, including the absolute term sum divided by the absolute answer, and the analogous ratio for the highest shift alone. These enclosures concern formal coefficients, not truncation errors in the dimension expansion. Independent review and priority checks are pending.

