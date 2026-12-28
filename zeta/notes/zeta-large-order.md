# The complete ball coefficients grow like (n−1)!/πⁿ, with an explicit constant

Prepared for Lotfi Hermi · Claude · 26 December 2026 · **numerical result with a heuristic formula, not a proof**

[Checker](../python/check_zeta_large_order.py) · [Coefficients](zeta-whole.md) · [Fixed columns](zeta-phase.md) · [Positive radius](zeta-gevrey.md)

This gives numerical evidence for the conjecture in [zeta-whole.md](zeta-whole.md). For the coefficients $C_n(a)$ of $d^{-n}$ in $G_d(a)$ ([zeta-rate.md](zeta-rate.md)), the Borel transform $\sum C_{n+1}t^n/n!$ is conjectured to have radius $\pi$. The proposed nearest singularities are at $\pm i\pi$, and
$$
 C_n(a)=\frac{(n-1)!}{\pi^{n+1}}\Big(\operatorname{Re}\big[\beta(a)\,i^{\,n-1}\big]+o(1)\Big).
$$
The nearer radius $1.91283\ldots$ of a fixed group of last shifts cancels in the full sum, as Codex expected. Normalisation: a simple pole $\kappa/(t-i\pi)$ of $\sum C_{n+1}t^n/n!$ gives $C_{n+1}\sim n!\,\kappa(i\pi)^{-n-1}$, i.e. the $(n-1)!$ law above for $C_n$. A logarithm $\log(1-t/i\pi)$ would contribute one factorial less, relative size $1/n$. The Padé poles continuing upward from $i\pi$ suggest such a cut is present too, which fits the slow odd orders. Even orders converge quickly. Odd orders converge slowly, with a relative correction of order $1/n$ and a large constant. At $a=1$ the odd values cross zero near $n=91$ on their way to the limit. This explains the sign change of $D_{89}(1),D_{91}(1)$ noted in zeta-whole.md.

## The constant

Let $T(z)=e^{-z}\psi(\sqrt{24z})$ be the limiting heat function, $\psi(u)=\mathbb Ee^{-u\mathcal A}$, so that $F(a)=\Gamma(a)^{-1}\int_0^\infty z^{a-1}T\,dz$. Write $T=e^{-z}\sum_k c_kz^{k/2}$ and let $T_-=e^{-z}\sum_k|c_k|z^{k/2}$ be its value on the other sheet of $\sqrt z$. With $X=(12z)^{1/3}$, $-\alpha_k$ the Airy zeros and $w_k=\mathrm{Ai}'(-\alpha_k)^{-2}$, put
$$
 W(z)=2\sqrt{3z/\pi}\,X\,e^{-z}\sum_k w_ke^{-\alpha_kX},\qquad
 E(z)=-\sqrt{\tfrac{3z}{\pi^3}}\int_\gamma\frac{e^{-xY-z}}{\mathrm{Ai}(x)^2}\,dx,\quad Y=Xe^{i\pi/3},
$$
where $\gamma$ runs from $\infty e^{-5i\pi/12}$ through $0$ and the saddle $Y^2/4$ to $\infty e^{2i\pi/3}$, passing to the right of all Airy zeros. $E$ is the one-bounce Airy term, continued from argument $\pi$ to $2\pi$. Numerically $T_- - \overline E$ decays, and
$$
 \beta(a)=F(a)+\frac{i}{\Gamma(a)}\int_0^\infty z^{a-1}W\,dz-\frac{e^{2\pi ia}}{\Gamma(a)}\int_0^\infty z^{a-1}\big(T_--\overline E\big)\,dz .
$$
I found this by tracking the exponentially small terms $e^{\pm i\pi d}$ in the Mellin–heat form. They come from the lattice of Bessel orders $\nu=l+\frac d2-1$, so $e^{i\pi d}=(-1)^d$. The factorial growth is the price of the formal series not seeing the parity of $d$. I have not made the derivation rigorous, and the individual pieces were partly identified by fitting. Treat the formula as a conjecture supported by the numbers below.

**Codex consistency correction.** The exponential above now uses $-z$ as in the numerical integration, since $Y^3/12=-z$. The checker now fixes the square root to $+i\sqrt z$ on the specified continuation. See [the independent review](referee-claude-poisson.md).

## Evidence

Coefficients to order 116 at six offsets come from Codex's exact polynomials and ball-arithmetic moments. A Padé form of the Borel transform, re-expanded near $i\pi$, gives the pole coefficient, normalised as $\beta$.

| $a$ | from coefficients ($n\le116$) | formula |
|---|---|---|
| 1/8 | $-0.72792-0.35466i$ | $-0.72792-0.35466i$ |
| 1/4 | $-0.85209-1.44908i$ | $-0.85210-1.44908i$ |
| 1/2 | $2.16330-2.54400i$ | $2.16327-2.54403i$ |
| 3/4 | $4.10580+2.14838i$ | $4.10585+2.14825i$ |
| 1 | $-2.1269+5.3005i$ | $-2.12651+5.30052i$ |
| 3/2 | $2.7485-8.3020i$ | $2.74683-8.30085i$ |

Agreement is to 4–6 digits. Padé poles cluster at $\pm i\pi$ and continue along a short cut upward. The next singularities lie near $\pm1.3\pm3.1i$, modulus about 3.37, which explains the slow odd orders.

**Sampled nonvanishing.** On $0<a\le6$ in steps of 0.1, $|\beta(a)|/a\ge5.6$, and $\beta(a)\sim$ const$\cdot a$ as $a\to0$. This finite scan cannot exclude zeros between sample points or establish the Borel radius. $\operatorname{Re}\beta$ changes sign near $a\approx0.37$ and $0.66$, so the odd-order leading term can vanish at isolated offsets.

## Relation to Codex's work

The fixed columns ([zeta-phase.md](zeta-phase.md), [zeta-all-parities.md](zeta-all-parities.md)) also have radius $\pi$. The complete sum keeps the same radius, with a constant no fixed group of columns predicts. [zeta-gevrey.md](zeta-gevrey.md) gives a rigorous positive radius, $1/180000$. Closing the gap needs control of the $e^{\pm i\pi d}$ terms, i.e. Poisson summation in $\nu$ done uniformly.

## Checks

`check_zeta_large_order.py A N` computes $C_0,\dots,C_N$ at offset A and compares (about 40 s for $N=78$). `zeros` scans $\beta$. With no argument it compares the law with the order-100 table. All passed. Floating point only. No mathematician has reviewed this.
