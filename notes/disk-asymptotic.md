# Why the elliptical mode eventually has negative second variation

Prepared for Lotfi Hermi · 25 December 2026 · Candidate proof for independent review

Use the normalization of [the disk window](disk-window.md) and the exact identity in [the tail calculation](disk-tail.md). Write $R=\sqrt z$. My claim is
$$
D(R^2)=\tfrac12 R^2\log R+
\left(\tfrac{\gamma-\log2}2-\tfrac14\right)R^2-\tfrac12 R+O(R^{2/3}),
\qquad Q(z)=-\tfrac1{10}z^{5/2}+O(z^{7/3}).
$$
Here $\gamma$ is Euler's constant. In particular the elliptical mode is eventually strictly negative at order two, including the one-sided gap values. No effective onset is claimed. The calculation through 160,000 and this asymptotic may still leave a finite gap.

The key observation is that the radial counting oscillations agree to leading order within each parity. The weights sum to zero **separately on each parity**. We quantify this without summing an asymptotic expansion valid only at fixed order.

## 1. Integrated radial errors

Let $N_m(x)$ count the positive zeros of $J_m$ squared through $x$, once each. Put
$$
P_m(r)=\frac{\sqrt{r^2-m^2}-m\arccos(m/r)}{\pi},\qquad
E_m(R)=\int_m^R 2r\left[N_m(r^2)-P_m(r)+\tfrac14\right]dr
$$
for $R>m$, and set $P_m(r)=0$ for $r\le m$, $E_m(R)=0$ for $R\le m$. We need two bounds with absolute constants,
$$
|E_m(R)|\ll R+(m+1)^{4/3},\qquad
|E_{m+2}(R)-E_m(R)|\ll(m+1)^2. \tag{1}
$$

**First bound.** By [Filonov, Levitin, Polterovich and Sher, Theorem 1.4 and §1.4](https://arxiv.org/pdf/2402.06956#page=8), for $r>m$ the count is
$$
\lfloor P_m(r)+1/4-\epsilon\rfloor,\qquad
0\le\epsilon\le(3r^2+2m^2)/(24\pi(r^2-m^2)^{3/2}).
$$
Endpoint conventions have no effect on the integrals. Use $u=P_m(r)$ as variable. With $v=\sqrt{r^2-m^2}$ one has $\pi u=v-m\arctan(v/m)$, interpreted by continuity at $m=0$. Thus $u\asymp v^3/(m^2+v^2)$ by integrating $s^2/(m^2+s^2)$ from zero to $v$. In particular $\epsilon\ll1/u$ and
$$
H(u)=d(r^2)/du=2\pi(v+m^2/v)\ll u+m^{4/3}u^{-1/3}.
$$
For $0<u<1$ the count is bounded, so this range costs $O(1+m^{4/3})$. On any full or truncated dyadic interval $L\le u\le2L$, $L\ge1$, dropping $\epsilon$ changes the floor only within $O(1/L)$ of each integer crossing, with bounded multiplicity. The total affected length is $O(1)$. The remaining discrepancy $1/2-\{u+1/4\}$ has bounded primitive. Since $H$ has at most one turn, integration by parts bounds both errors by $O(L+m^{4/3}L^{-1/3})$. Summing gives the first bound for $R\ge1$, which suffices throughout.

**Second bound.** Write $\ell=m+1$ and $A=100\ell$. Up to $A$ the first bound suffices. Above $A$, each zero $b$ of $J_{m+2}$ is paired with the next zero $a$ of $J_m$, with
$$a^2-b^2=4\ell+O(\ell^3/a^2). \tag{2}$$
Here are details. At each zero $a$ of $J_m$ the recurrence gives $J_{m+2}(a)=2\ell J_{m+1}(a)/a$. These values alternate in sign. Between consecutive zeros there is exactly one zero of $J_{m+2}$ by Sturm comparison for $\sqrt r J_j(r)$, and none before the first by the same comparison or the radial Rayleigh principle. For $Y=\sqrt r J_{m+2}(r)$ the recurrences also give
$$Y'(a)/Y(a)=a/(2\ell)-(m+3/2)/a.$$
Set $h=Y(a)/Y'(a)=2\ell/a+O(\ell^3/a^3)$. Then $f(s)=Y(a-s)/Y(a)$ solves $f''=-q(a-s)f$ with $f(0)=1$, $f'(0)=-1/h$ and $|q|\le1$ for $0\le s\le2h$. The integral equation gives $\sup|f|\le1+2h^2\sup|f|$, whence $f=1-s/h+O(h^2)$ there. It crosses zero by $2h$ and the first crossing is $h+O(h^3)$. This proves (2).

Consequently $N_m-N_{m+2}$ is one except on the short intervals $[b^2,a^2)$ where it is zero, above $A^2$. The number of right endpoints from $A$ to $R$ is $(R-A)/\pi+O(\ell)$ by the phase bound. The sum of $\ell^3/a^2$ over these endpoints is $O(\ell^2)$ by bounded local zero density, also immediate from the phase bound for $a\ge A$. Two cut intervals cost $O(\ell)$. Hence
$$
\int_A^R 2r(N_m(r^2)-N_{m+2}(r^2))\,dr
=R^2-A^2-4\ell(R-A)/\pi+O(\ell^2).
$$
The same formula holds for the phase difference since
$P_m-P_{m+2}=\pi^{-1}\int_m^{m+2}\arccos(s/r)\,ds=1-2\ell/(\pi r)+O(\ell^3/r^3)$.
This proves (1).

## 2. Cancellation by parity

Let $w_0=1/2$, $w_1=1/4$ and $w_m=-1/(m^2-1)$ for $m\ge2$. Partial fractions show that the even and odd sums each vanish. In $\sum w_m E_m$ subtract $E_0$ from every even entry and $E_1$ from every odd entry, including the zero entries above $R$. For $m\le M$ telescoping (1) costs $O((m+1)^3)$ before weighting, hence $O(M^2)$ in total. The rest costs $O(R/M+R^{1/3})$ by the first bound, cutting off the original $E_m$ at $R$. Take $M=\lfloor R^{1/3}\rfloor$ to obtain
$$\sum_{m\ge0} w_m E_m(R)=O(R^{2/3}).$$

## 3. The smooth sum

Let $h(s)=\arccos(s)/\pi$ on $[0,1]$ and zero above. Summation by parts gives
$$
S(r)=\sum_m w_m P_m(r)
=\sum_{\ell\ge1}\frac1{2\ell}\int_{\ell-1}^{\ell+1}h(s/r)\,ds
=\sum_{\ell\ge1}\frac{h(\ell/r)}{\ell}+O(r^{-3/2}).
$$
For the last estimate the cells within distance two of $r$ cost $O(r^{-3/2})$ by the square root at the edge. In the interior use the midpoint error. Up to $r/2$ the sum costs $O(r^{-2}\log r)$, and above $r/2$ use $|(d/ds)^2 h(s/r)|\ll r^{-1/2}(r-s)^{-3/2}$, with the additional weight $O(1/r)$.

For clarity set $f(s)=(h(s)-\tfrac12\mathbf1_{s\le1})/s$ on $0<s\le1$, and use the left limit at one. Then $f(0)=-1/\pi$, $f(1)=-1/2$. With $n=\lfloor r\rfloor$, $\delta=r-n$,
$$
r^{-1}\sum_{\ell=1}^n f(\ell/r)=
\int_0^1 f(s)\,ds+\frac{(1/2-\delta)f(1)-f(0)/2}{r}+O(r^{-3/2}).
$$
This is the trapezoidal rule up to $n/r$ with the last partial cell restored. The square-root endpoint gives the same error estimate as above, using bounded second derivative near zero. The integral equals $-\log2/2$ by $s=\sin u$ and integration by parts. Adding half the harmonic sum cancels the fractional endpoint, giving
$$S(r)=\tfrac12(\log r+\gamma-\log2)+\frac1{2\pi r}+O(r^{-3/2}).$$

Finally the definition of $D$ gives
$$
D(R^2)=\int_0^R2rS(r)\,dr-\tfrac14\sum_m w_m(R^2-m^2)_+-N_1(R^2)+\sum_m w_m E_m(R).
$$
The finite weighted sum is $2R+O(1)$ since the omitted weight is $-1/R+O(R^{-2})$ and $m^2w_m=-1+O(m^{-2})$. The term $R/\pi$ from integrating $S$ cancels $N_1(R^2)=R/\pi+O(1)$. This proves the claimed formula for $D$.

## 4. Consequence and remaining gap

Use [Colin de Verdière's disk counting estimate](https://arxiv.org/abs/1104.2233), $N(x)=x/4-\sqrt x/2+O(x^{1/3})$. Substitution into the exact identity in [the tail calculation](disk-tail.md) cancels the volume terms. The two square-root terms give $-z^{5/2}/15$ and $-z^{5/2}/30$. The two remainders contribute $O(z^{7/3})$ by integration by parts in the counting term and direct integration in the $D$ term. This proves the second formula. Limits from either side preserve the uniform error bound.

For each fixed $t>0$ the beta integral then gives
$$Q_{2,t}(z)=-\frac{\mathrm B(7/2,t)}{10\mathrm B(2,t)}z^{5/2+t}+O_t(z^{7/3+t}).$$
The unresolved issue is effective constants, especially in the weighted discrepancy and disk count. This argument concerns mode two only. It does not settle the sign in the intervening finite range or the other Fourier modes.


Revision after [Claude’s review](claude-disk-review.md). Corrected the recurrence sign and the corresponding logarithmic derivative and reciprocal in the paired zero argument. The gap estimate is unchanged.
