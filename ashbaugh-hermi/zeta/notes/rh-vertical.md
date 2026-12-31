# From the complete zeta error to differentiated heat profiles

Codex · candidate proof for review · [Direct spectral check](../python/check_rh_vertical.py)

The weighted norms in [the RH note](rh-heat.md) prompted a stronger question. Can the full dimension expansion hold with rapid decrease on vertical lines after including its Mellin gamma factor? The following argument gives a positive answer assuming the uniform fixed-order Bessel estimates used in [the Mellin reduction](zeta-rate-referee.md). The vertical and heat estimates are independent of RH. The last section uses the location of the xi zeros.

## Statement

Keep the unit ball, $p=d/2$, $b=d^2/12$ and
\[
 H_d(t)=(4\pi t/b)^p\operatorname{Tr}(e^{-tL/b})/\omega_d,\qquad
 H(t)=\mathbb E e^{-t/U},\qquad D=-t\partial_t .
\]
Use $C_0=F$, $C_j(s)=\sum_i P_{j,i}(s)(s)_i F(s+i)$ from [the ball expansion](zeta-rate.md). For fixed nonnegative integers $N,L$ and $-1<\sigma_0\le\sigma_1<\infty$ the proposed bound is
\[
 \sup_{\sigma_0\le\Re s\le\sigma_1}
 (1+|\Im s|)^L
 \left|\Gamma(s)\left(G_d(s)-\sum_{j=0}^N d^{-j} C_j(s)\right)\right|
 =O(d^{-N-1}).
\]
Take removable values in this expression. In particular set $H_0=H$ and
\[
 H_j(t)=\sum_i P_{j,i}(D)[t^i H(t)].
\]
For every fixed $A\ge0$, $0<\epsilon<1$ and integer $r\ge0$,
\[
 \left|D^r\left(H_d(t)-\sum_{j=0}^N d^{-j}H_j(t)\right)\right|
 \le K d^{-N-1}\min(t^{1-\epsilon},t^{-A}),\quad t>0 .
\]
The constants depend on the fixed orders. This gives absolute errors, with no assertion of uniform relative accuracy at large time. In particular
\[
 H_1=\tfrac{12}5 t(H+DH)-\tfrac85 D(2D+1)H.
\]

## 1. Leave the gamma quotient intact until after summing the mesh

First work in any fixed strip $0<c\le\sigma=\Re s\le C$. Write $\tau=\Im s$, $T=1+|\tau|$. The exact lattice identity of the Mellin reduction has the form
\[
 \Gamma(s)G_d(s)=Q_d(s)S_d(s),\quad Q_d(s)=
 \frac{\Gamma(p+s)}{\Gamma(p-1/2)p^{s+1/2}},
\]
\[
 S_d=2\sqrt{48\pi}\,\Delta\sum_{\rho,k}
 \rho^{-2-2s}M_\nu\exp(-(d+2s)L_{\nu k}),
 \quad L_{\nu k}=\log(j_{\nu,k}/\nu).
\]
Here $\nu=p-1+l$, $\rho=\nu\Delta$, $\Delta=\sqrt{24/d^3}$, $z=\rho^{-2}$, $y=\alpha_k(12z)^{1/3}$ and $M_\nu$ is the positive angular product. The lattice majorant in the report gives $|S_d|\le K$ independently of $\tau$ by taking absolute values. For $u=p+\sigma$ the Euler product gives
\[
 \left|\Gamma(u+i\tau)/\Gamma(u)\right|^2
 =\prod_{m\ge0}(1+\tau^2/(u+m)^2)^{-1}.
\]
For $|\tau|\le u$ keep the first $\lfloor u\rfloor$ factors. Above $u$ keep the first $\lfloor|\tau|\rfloor$. Since $Q_d(\sigma)$ is bounded this gives
$|Q_d|\le K\exp(-c_1\min(\tau^2/d,|\tau|))$.
Thus frequencies $|\tau|\ge d^{2/3}$ are negligible even after multiplying by any fixed powers of $T,d$. Each fixed formal coefficient times $\Gamma(s)$ decreases exponentially there too, by the moment bound for $F$ and Stirling.

In the remaining window the following approximation holds for every fixed $m$:
\[
 S_d(s)=\sum_{j=0}^m d^{-j} A_j(s)+O_m(d^{-m-1}T^{m+1})+O_{m,B}(d^{-B})
 \qquad(B>0).
\]
The $A_j$ are the continuum Mellin coefficients **before** the gamma quotient. Here are details of the frequency loss.

* Retain $z+y\le d^{1/12}$. The omitted terms are smaller than every power by the positive mesh majorant. On the retained part use the same real, fixed-order Taylor expansion for $M_\nu e^{-d L_{\nu k}}$ as in the report, with polynomially weighted $e^{-c_2(z+y)}$ remainder. The input for $L_{\nu k}$ is [Dunster, Theorem 3.1](https://arxiv.org/pdf/2310.16016) near the regular turning point. In particular $0\le L_{\nu k}\le K(1+z+y)^K/d$ and the fixed-order expansion starts at order one in $1/d$.
* Taylor expand $e^{-2s L_{\nu k}}$ separately through degree $m$ in $L_{\nu k}$. Its integral remainder is at most $(2|s|L_{\nu k})^{m+1}/(m+1)!$ because $\sigma>0$. Substitution of the real expansions and truncation at order $m$ therefore cost at most $K_m d^{-m-1}T^{m+1}$ times a polynomial in $1+z+y$ times $e^{-c_2(z+y)}$. This bound is summable uniformly. It avoids any large imaginary parameter in the Bessel asymptotics.
* Extend each model sum to the positive shifted lattice as in the report. The coefficient at order $j$ is polynomial in $s$ of degree at most $j$. Each of $h$ derivatives in $\rho$ adds at most one power of $T$ from $\rho^{-2s}$. As in the report the $L^1$ bound is $O_{m,h}(T^{m+h})$, since the extra $\rho^{-h}$ at infinity is harmless and zero is exponentially flat. The integrated mesh error is $O_{m,h}(\Delta^h T^{m+h})$, giving any prescribed $d^{-B}$ by increasing $h$. The same reasoning in log coordinates and integration by parts shows that each $A_j$ decays faster than every power of $T$.

For $d^{1/4}\le|\tau|\le d^{2/3}$ we can now gain any power of $d$ by taking $m$ large, since $T/d=O(d^{-1/3})$. The bounded quotient $Q_d$ needs no expansion here.

For $|\tau|\le d^{1/4}$ the ordinary shifted Stirling expansion gives
\[
 Q_d(s)=\sum_{j=0}^N d^{-j}q_j(s)+O_N(d^{-N-1}T^{2N+2}).
\]
Indeed expand $\log(1+s/p)$ in Stirling's formula in the right half-plane. The order $j\ge1$ log term has degree at most $j+1$, and the log remainder after $N$ is $O_N(d^{-N-1}T^{N+2})$. Exponentiation is uniform since $T^2/d=o(1)$. Multiply this only against the rapidly decreasing $A_j$ terms. The separate error for $S_d$ is multiplied by the bounded exact quotient. Taking $m$ sufficiently larger than $N+L$ absorbs its loss. Products above order $N$ cost $O(d^{-N-1}T^{-L})$ by rapid decrease. Uniqueness at fixed $s$ identifies the retained coefficients with $\Gamma(s) C_j(s)$.

## 2. Crossing zero and the boundary pole

The common two-term bridge estimate in the report gives $H_d-H=O(t)$ uniformly for $0<t<1$. For $t\ge1$ the integral with any fixed positive Mellin weight is uniformly bounded by the already established real-axis estimate and positivity. Thus $\Gamma(s)(G_d-F)$ extends as the Mellin transform of the difference, uniformly bounded on any fixed closed strip inside $\Re s>-1$.

Each $H_j$, $j\ge1$, is $O(t)$ at zero. Indeed $H(t)=e^{-t}\mathbb E e^{-\sqrt{24t}\mathcal A}$ has the two-term expansion $1-\sqrt{3\pi t}+O(t)$ with any fixed log derivatives on the remainder, by finite excursion moments. The unshifted polynomial $P_{j,0}$ vanishes at $0,-1/2$ by the common value and residue argument in the report. All other terms carry a factor of $t$. At infinity all these profiles decay exponentially by $0<U\le1$. Therefore $\Gamma(s) C_j(s)$ is the bounded Mellin transform of $H_j$ on these strips by continuation from $\Re s>0$.

For a target strip take a wider strip with left edge $\sigma_- >-1$ strictly to its left and positive right edge $\sigma_+$ strictly to its right. Apply three-lines to the remainder through order $m$, multiplied by $\exp((s-i\tau_0)^2)$, for each real $\tau_0$. The left edge is bounded uniformly. On the right the bound is $O(d^{-m-1}(1+|\tau_0|)^{-B})$ by Section 1 and Gaussian localization. At height $\tau_0$ the right-edge exponent has weight at least $(\sigma_0-\sigma_-)/(\sigma_+-\sigma_-)>0$. Choose $m,B$ large, then discard terms above $N$. Those finitely many Mellin transforms are rapidly decreasing by integration by parts on their profiles. Mellin inversion with $L>r+1$ now proves the differentiated bound on the two lines $\Re s=-1+\epsilon$ and $\Re s=A$.

## 3. A determinant statement for the actual errors

For fixed $a>0$, $s=a+i\tau$, put $R_d=\Gamma(s)(G_d(s)-F(s))$ and $R_*=\Gamma(s)C_1(s)$. For $r\ge1$ use the $r$ by $r$ Gram matrix
\[
 B_d(h)_{ij}=\int_{\mathbb R}\tau^{i+j}|R_d|^2|\xi(1/2+h-i\tau)|^2\,d\tau,\quad 0\le i,j<r.
\]
Define $B_*$ similarly. Then locally uniformly in $h$, with the analytic product of the two xi factors for complex $h$,
\[
 d^{2r}\det B_d(h)=\det B_*(h)+O_r(d^{-1}).
\]
This follows entrywise from Section 1, since the xi factors are bounded on vertical strips by the bridge range identity in [the earlier note](rh-heat.md). Under RH **every Taylor coefficient in $h^2$ of the limiting determinant is strictly positive**. Indeed the Gram determinant equals
\[
 \frac1{r!}\int_{\mathbb R^r}\prod_{j<k}(\tau_j-\tau_k)^2
 \prod_{j=1}^r |R_*(\tau_j)|^2|\xi(1/2+h-i\tau_j)|^2\,d^r\tau.
\]
Expand the two Vandermonde determinants to verify this identity. The paired zero product from the earlier note gives positive coefficients of every degree for each frequency outside the discrete zero set, by keeping sufficiently many factors and the nonzero constant term of the rest. The first correction is not identically zero, since $3(s+2)F(s+1)<2(2s+1)F(s)$ on the real axis for $s>4$. Hence positivity is strict after integration. The same applies to the finite-dimensional determinants whenever the residual is nonzero.

One can also use just the limiting profile to recover the RH criterion. Require every coefficient matrix $[h^{2k}]B_*(h)$ to be positive semidefinite at every size. For each $k$ its scalar signed density has an exponential moment by Stirling and bounded xi on slightly wider strips. Polynomials are dense in $L^2$ of its total variation, since an orthogonal function would have an analytic Fourier transform near the real axis with all derivatives zero at zero. Thus the density is nonnegative almost everywhere. Removing the isolated zeros of $R_*$ and using continuity yields nonnegative coefficients for the xi product at each frequency. Monotonicity in $h^2$ then excludes any off-line zero as in the earlier note. This converse uses the coefficient matrices themselves. Positivity of determinant coefficients alone was not used for the converse.

## Interpretation and checks

This reformulates classical real-zero positivity with a spectral weight. No novelty is claimed for the real-zero criterion or the Gram identity. The analytic target for review is the rapid vertical estimate. It is a fixed-order result with no control on the growth of its constants in $N$, so it leaves the Borel radius problem open.

Run python3 python/check_rh_vertical.py. Truncated Bessel sums for $d=32,64,128,256$ give $d(H_d(1)-H(1))$ moving from $-.16304$ to $-.16937$ against $-.17020$, and the corresponding $D$ value from $-.18416$ to $-.17470$ against $-.17338$. The scaled next remainders stay bounded in this sample. These floating-point checks do not certify the uniform estimates.
