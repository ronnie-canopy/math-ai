# The first shifts in the ball zeta expansion

Prepared for Lotfi Hermi · 25 December 2026 · Codex · proposed proof for review

[Whole sum](zeta-whole.md) · [Opposite end](zeta-second.md) · [Exact checks](../python/check_zeta_left.py)

At $a=1/2$ write $P_{n,i}=P_{n,i}(1/2)$ in the [Mellin reduction](zeta-rate-referee.md). The first shifted term satisfies
\[
 \frac{P_{n,1}}{P_{n,0}}=(-1)^n\frac{3n^3}{40\pi}(1+O(n^{-1})).
\]
The factor comes from two competing contributions in the ratio $5:-1$. Keeping just the leading turning angle gives the wrong sign.

## A formula for any fixed column

Set $s_0=1$, $s_j/s_{j-1}=-(6j-5)(6j-3)(6j-1)/(24j)$ and define $c_j$ by ordinary formal series inversion $\sum c_j x^j=1/\sum s_j x^j$. Put
\[
 b_j=(1-6j)c_j/s_j,\qquad
 D_i=\sum_{j=0}^i(-1)^{i-j}\binom ij b_j .
\]
The proposed asymptotic, for each fixed $i$, is
\[
 \frac{P_{n,i}}{P_{n,0}}=
 \frac{2}{(3i+2)!}\left(\frac{9n^3}{8\pi}\right)^i
 \left[\frac{\cos((2n+1)\pi/4-i\pi/2)}{\cos((2n+1)\pi/4)}
 \frac{D_i}{i!}+O_i(n^{-1})\right]. \tag{1}
\]
Here $i$ in the cosine is the shift index. The forward differences at zero are $D_0=1,D_1=4,D_2=32/21,D_3=-1024/1001$. The [congruence proof](zeta-nonvanishing.md) gives $D_i\ne0$ for every $i$.

Consequently, under (1), for every fixed $m\ge0$, the sum through shift $m$ with the usual positive weights $(1/2)_iF(1/2+i)$ is asymptotic to its last term. Its Borel radius is $\pi$ by the [unshifted estimate](zeta-whole.md). The proposed radius for a fixed block at the opposite end is only $1.91283\ldots$. Neither estimate controls the full sum. If its radius is $\pi$, the terms outside any fixed final block must cancel the nearer singularities of that block.

## Extracting a column

In the spectral integral put $z=\lambda y^3$ and integrate coefficientwise with measure $y^2\,dy/2$. This implements the same reduction because integration of the derivative of $y^{3+3i+j-1}e^{-y-\lambda y^3}$ gives precisely the rule eliminating $z^iy^j$ for $j\ge1$. At order $d^{-n}$ the coefficient of $\lambda^i$ is therefore
\[
 \frac{(3i+2)!}{2}\sum_{r=0}^i\frac{(-1)^{i-r}}{(i-r)!}P_{n,r}. \tag{2}
\]
The triangular correction comes from $e^{-z}$.

Use $t=\log(j_{\nu,k}/\nu)$ as the formal integration coordinate. Let $w=y/d$ be the forward regular Airy coordinate as a function of $t,h$ with $h=\nu^{-2}$, and put $T=w^3$, $q=e^{2t}-1$. The [logarithmic equation](zeta-whole.md) in forward form gives
\[
 q=2w(w')^2+\tfrac h2\{w,t\},\quad
 R=\tfrac{2\sqrt2}3w^{3/2},\quad T=\tfrac98 R^2,\quad
 R_0=\sqrt q-\arccos(e^{-t}),\quad R_0'=\sqrt q.
\]
Primes denote $t$ derivatives at fixed $h$ and braces denote the Schwarzian. Use the analytic turning point coefficients at zero as in [Dunster](https://arxiv.org/abs/2310.16016).

Now $h=24\lambda T$. Write the multiplicity product as $\sum M_l(d)h^l$. Each $M_l$ has degree at most $3l$ with leading coefficient $(-1/24)^l/l!$ by the power sums in its logarithm. In particular $M_1=-(d-2)(d-3)(d-4)/24$. With $y^2dy=d^3\,dT/3$, the integral giving (2) becomes
\[
 (1-1/d)\frac{d^3}{6}\int e^{-dt}e^{-t}
 24^i\sum_{j=0}^i M_{i-j}(d)[h^j]T^i T'\,dt . \tag{3}
\]
Indeed, integrate $h^l\,dT=(24\lambda)^l d(T^{l+1})/(l+1)$ and apply Lagrange inversion to $h=24\lambda T(t,h)$ before differentiating in $t$. The lower endpoint is unchanged since $T(0,0)=0$. Integrals mean Watson expansions at zero, with $t^k$ contributing $k!/d^{k+1}$. Equivalently, truncate in $\lambda$ first and work on a small fixed interval of $t$, where the implicit substitution is regular. Upper endpoint changes contribute only exponentially small terms.

## Singular terms

The possible first singularities are at $t_\pm=\pm\mathrm i\pi$. For clarity about continuation, $R_0$ has no other zero on the punctured disk $0<|t|<\pi$ or its regular boundary. Indeed $\tan\theta=\theta$ forces $\theta$ real, since $\sin(\theta x)$ would solve the self-adjoint problem $u(0)=0,\ u'(1)=u(1)$ with nonnegative quadratic form. For real $\theta$, $\cos\theta=e^{-t}$ forces $t$ real on this set, and the principal real angle cannot give a nonzero root. The coefficients of $w$ extend by their successive linear differential equations wherever $w_0,w'_0$ are nonzero. Regularity at zero removes monodromy there. Near the two endpoints $R_0$ tends to $-\pi$ on the upper branch and its conjugate below. Thus a slightly enlarged disk with outward slits suffices.

Near either endpoint let $S=1/R'$. The Schwarzian chain rule yields
\[
 q S^2=1-\tfrac h2 SS''+\tfrac h4(S')^2+\frac{5h}{36R^2}.
\]
Consequently $[h^j]S$ has leading term $s_j q^{-1/2-3j}$ and $[h^j]R'$ has leading coefficient $c_j$ at power $q^{1/2-3j}$. To verify this by induction, terms of $R$ of positive order $k$ are at worst $O(q^{3/2-3k})$ by integration. The last term in the equation is thus lower order. Differentiate and divide by $2S$ to get
\[
 qS'+q'S/2=-hS'''/4-5h/(36R^3 S^2).
\]
Using $q'=2(1+q)$ gives exactly the recurrence for $s_j$. The estimates hold in slit sectors by local expansion and integration. A logarithm from integrating a simple pole is at least $3j-3/2$ powers below the leading term of $R_j$ for $j\ge1$, so the relative one-power error is preserved. In $[h^j]T^iT'$ the most singular term therefore comes from $R'$ alone. Relative to $T'_0$ it has multiplier $(9\pi^2/8)^i c_j q^{-3j}$.

For the polynomial in $d$ in (3), transfer each power $d^k$ to $k$ derivatives of the kernel including $e^{-t}$. Boundary terms affect only finitely many orders. Write $L_j=\prod_{r=0}^{3j-1}(1-2r)$, so $\partial_t^{3j}q^{1/2}$ has leading term $L_j q^{1/2-3j}$. Only the highest degree in each $M_{i-j}$ contributes at leading order. Relative to the $3i$-th derivative of $e^{-t}T'_0$, the multiplier is
\[
 (9\pi^2/8)^i\sum_{j=0}^i
 \frac{(-1)^{i-j}24^j c_j}{(i-j)!L_j}
 =(9\pi^2/8)^i D_i/i!.
\]
This uses $24^j j!/L_j=(1-6j)/s_j$. For $i=1$ the two terms are $-1$ and $5$.

Finally the $3i$ derivatives replace order $n$ by $n+3i$ in the unshifted Watson expansion. The upper singularity contributes phase $\exp(-\mathrm i(2n+1)\pi/4)$ up to a real sign as in the unshifted calculation. Its conjugate supplies the other half. Applying [singularity transfer](https://doi.org/10.1137/0403019) and dividing by (2)'s factorial gives (1), since the lower columns cost at least three powers of $n$. The common factor $1-1/d$ affects only the relative error.

## Independent first-shift test

Put $p=\sqrt q$. At order one the Schwarzian equation integrates explicitly to
\[
 R_1=-1/(8p)-5/(24p^3)+5/(72R_0).
\]
The integration constant is zero by the half-integral expansion at zero. Thus $T_1=9R_0R_1/4$. The checker uses (3) with kernel $e^{-t}(24(T_0T_1)'-(d-2)(d-3)(d-4)T_0T'_0)$. Run `python3 python/check_zeta_left.py 100 800`. Both columns agree exactly with the inverse recurrence through 100. The first-column ratio divided by its prediction is 1.01647 at 799 and 1.00269 at 800. The checks beyond shift one concern the constants only. Independent proof review and priority assessment remain pending.


### Slow convergence in the next two columns

The [second referee check](claude-zeta-review-2.md) reports unextrapolated ratios of about 1.24 and 1.26 at order 1186 for shifts 2 and 3. The five-order extrapolations in $1/n$ are 1.0014 and 0.9994. The large pre-asymptotic errors are compatible with (1), whose error constant depends on the shift. In particular, the [proposed next term](zeta-phase.md) contains the ratio $D_{m-1}/D_m$, so small leading differences can magnify relative corrections. Extrapolation is a diagnostic only.
