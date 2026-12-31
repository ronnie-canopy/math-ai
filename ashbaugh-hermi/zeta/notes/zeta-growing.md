# When the offset grows with dimension

Codex · candidate asymptotic theorem for independent review · [Direct spectral diagnostic](../python/check_zeta_growing.py)

Use the [radius-one normalization](zeta-rate.md) with $p=d/2$,
\[
 G_d(a)=4^p\Gamma(1+p)\frac{\Gamma(p+a)}{\Gamma(a)}
 (d^2/12)^a Z_d(p+a),\qquad F(a)=\mathbb E U^a
\]
for the [excursion variable](../../notes/critical-zeta.md). This argument goes directly to the positive spectral sum. It does not interchange a large-order formal series with a growing offset.

## Two transitions

For real $a\to\infty$ and $a/\sqrt d\to t\ge0$,
\[
 \boxed{\quad G_d(a)/F(a)\longrightarrow e^{-4t^2/5}.\quad}
\]
For $\sqrt d\ll a\le C d$ the ratio tends to zero. In particular the fixed-offset limit has a sharp range of relative accuracy within this window. At $a\sim\sqrt d$ the limiting ratio is about .44933.

After removing the angular rate $J$ below, the next transition occurs when $a/d^{3/4}\to t\ge0$:
\[
 e^{-dJ(a/d)}G_d(a)/F(a)\longrightarrow
 \exp\{-\tfrac45\,12^{1/3}\alpha_1 t^{4/3}\},
\]
where $-\alpha_1$ is the first Airy zero. The entire rate matters here, since truncating $J$ after its quadratic term already changes the answer at order $d^{2/3}$ in the offset.

## Uniform formula

Take any fixed $C>0$, $a\to\infty$, $x=a/d\le C$. Determine $q\in(0,1)$ by $\operatorname{atanh}(q)/q=1+2x$ and put
\[
 v=q^2/6,\quad f(u)=-\tfrac12\int_0^1\log(1-6u t^2)\,dt,\quad
 \kappa=\tfrac14((1-q^2)^{-1}-1-2x),
\]
\[
 J(x)=x\log(v/x)-f(v)+(1/2+x)\log(1+2x),\quad
 Y=\alpha_1(12dv)^{1/3},\qquad T=(1+2x)Y .
\]
Equivalently $v f'(v)=x$ and $(v\partial_v)^2 f(v)=\kappa$. The left side of the first equation increases from zero to infinity. Both $v$ and $\kappa$ are comparable to $x$ with constants depending on $C$.

The proposed expansion is
\[
 \boxed{
 G_d(a)=\sqrt{\frac{48\pi a v}{(1+2x)\kappa}}\,
 \frac{\exp(dJ(x)-T)}{(1-6v)^{3/2}}
 \left(1+\frac{T^2}{18d\kappa}+\frac{TY}{5d}
 +O_C(a^{-1/2})\right).}
\]
The leading angular order is $\nu_*=d/(2q)$. Under the probability distribution assigning each eigenvalue its multiplicity times $\lambda^{-p-a}$, normalized by the sum, the radial index tends to one in probability and $2\sqrt{d\kappa}\log(\nu_*/\nu)$ tends in law to a standard normal.

**Connection with the highest shift.** Writing $q=\tanh r$ gives $x=(r\coth r-1)/2$ exactly as in the [inverse germ](zeta-top.md). In its notation $u(x)=\sinh^2 r/6$ and $v=u(x)/(1+6u(x))$. Thus the real saddle and the formal highest-shift calculation use the same inverse function. In particular $J'(x)=\log((1+2x)v/x)<0$. Indeed $(1-q^2/3)\operatorname{atanh}(q)/q>1$ by its power series. This identification by itself gives no large-order estimate for the signed rows.

## Derivation

**Angular weight.** Write $\nu=p-1+l$, $z=d^3/(24\nu^2)$ and $u=z/d$ in this proof. Denote by $M$ the angular product over positive multiplicity offsets and by $S$ the sum of $(j_{\nu,k}/\nu)^{-d-2a}$ over radial indices. By [duplication and the exact lattice formula](zeta-rate-referee.md),
\[
 G_d(a)=\frac{\sqrt{48\pi}\,C_d(a)}{\Gamma(a)}
 \sum_\nu \frac{2}{\nu}z^{a+1/2}M S,\qquad
 C_d(a)=\frac{\Gamma(p+a)}{\Gamma(p-1/2)p^{a+1/2}} .
\]
The weight $2/\nu$ is the absolute derivative of $\log z$. Uniformly on $0\le u\le u_0<1/6$, Euler–Maclaurin on the symmetric grid as in [the amplitude calculation](zeta-top.md) gives
$M=e^{-df(u)}(1-6u)^{-3/2}(1+O_{u_0}(1/d))$.
The endpoint power comes from deleting the two outer terms at each end and halving the log sum. For $u>u_0$ monotonicity bounds $M$ by its value at $u_0$.

**Radial weight.** For the first zero use the [large-order Bessel expansion, DLMF 10.21.32 and 10.21.25](https://dlmf.nist.gov/10.21.vii). With $Y_z=\alpha_1(12z)^{1/3}$ and $w=Y_z/d$ it reads
$j_{\nu,1}/\nu=1+w+3w^2/10+O(w^3)$. Hence the log of the first summand is
\[
 -(1+2x)Y_z+(1+2x)Y_z^2/(5d)+O_C(z/d^2).
\]
For the tail, the radial potential $(\nu^2-1/4)/r^2$ on the unit interval is bounded below by $A(1+2(1-r))$, $A=\nu^2-1/4$. Extending the comparison problem to a half-line gives $j_{\nu,k}^2\ge A+(2A)^{2/3}\alpha_k$ by the Dirichlet variational principle. Thus $S\ll_C z^{-1/2}$ by bounding each summand by a constant times $(1+c\alpha_k z^{1/3})^{-3}$ and using the Airy count $O(R^{3/2})$. Here $(A/\nu^2)^{-p-a}=1+O_C(1/d)$.

When $z\to\infty$ the rest is exponentially small relative to the first term. Indeed use three quarters of the exponent for the second Airy lower bound and the remaining quarter for the same summable power estimate. Since $3\alpha_2/4>\alpha_1$ and $z=O(d)$, the gain is $\exp(-c z^{1/3})$ up to bounded factors.

**Localization.** Put $b=\log(z/(dv))$ and $s=\sqrt{d\kappa}\,b$. Relative to the saddle the angular exponential has logarithm
\[
 a b-d(f(ve^b)-f(v))\le-a(e^b-1-b)
\]
by convexity in $u$. The part $u>u_0$ can be made exponentially small in $d$ uniformly by choosing $u_0$ sufficiently close to $1/6$. Indeed $x\log(u/v)-f(u)+f(v)$ at $u=1/6$ has strictly negative maximum over $0\le x\le C$ by continuity, interpreting the $x=0$ value as $-f(1/6)$. The largest lattice $u$ is $1/6+O(1/d)$, so replacing $f(u)$ by $f(u_0)$ preserves a fixed gap.

For $u\le u_0$ and $|b|$ bounded away from zero the bound $S\ll z^{-1/2}$ leaves an exponentially small tail in $a$ even after restoring $e^T$. The infinite negative tail is summable since the exponent decays at least linearly in $a|b|$ there. More explicitly, the total weight $2/\nu$ in any unit interval of $b$ is bounded by an absolute constant by harmonic summation. For small $|b|$, $z\asymp a$ and the radial log changes by at most $O_C(a^{1/3}|b|+a^{-1/3})$ relative to $-T$. The scaled envelope is then $O_C(e^{-c s^2})$. The mesh in $s$ is $O_C(\sqrt a/d)$ or smaller. On this region the scaled weights are comparable to the mesh, so discarding $|s|>a^{1/40}$ costs less than every inverse power.

**Gaussian calculation.** On the retained window the angular exponent is $-s^2/2+O_C(|s|^3/\sqrt a)$ by Taylor expansion since the third log derivative of $f$ is $O_C(v)$ near the saddle. Relative to its value at the saddle the smooth amplitude $\sqrt z(1-6u)^{-3/2}$ changes by $O_C(|s|/\sqrt a)$. Factoring out $e^{-T}$, the radial expansion gives
\[
 1-\frac{Ts}{3\sqrt{d\kappa}}+\frac{T^2s^2}{18d\kappa}
 +\frac{TY}{5d}+O_C(a^{-1/2}(1+|s|^6)).
\]
Here $T=O_C(a^{1/3})$ and the cube of the linear tilt is already of the stated error size. Replacing the weighted Gaussian sums by integrals costs $O_C(a^{-1/2})$ by bounded variation and the mesh estimate, since $2/\nu$ differs from the actual log step by relative $O(1/d)$. The first Gaussian moment vanishes, leaving the two corrections. The same localization with a bounded continuous test function gives the distributional claim.

Finally Stirling gives $C_d(a)=(1+2x)^{-1/2}\exp(d[(1/2+x)\log(1+2x)-x])(1+O_C(1/d))$. Combining the Gaussian factor $\sqrt{2\pi/(d\kappa)}$ with $\sqrt{dv}(dv)^a/\Gamma(a)$ gives the displayed formula.

## Comparison with the limiting moments

In the [Airy integral](../../notes/critical-zeta.md) for $F(a)$ the same calculation has angular exponent $-z$, continuous log measure, and exact radial sum $\sum_k e^{-\alpha_k(12z)^{1/3}}$. With $Y_0=\alpha_1(12a)^{1/3}$ one gets
\[
 F(a)=\sqrt{48\pi a}\,e^{-Y_0}\big(1+Y_0^2/(18a)+O(a^{-1/2})\big).
\]
Now $v=x-18x^2/5+O(x^3)$, $J(x)=-4x^2/5+O(x^3)$ and $T/Y_0=1+4x/5+O(x^2)$. These imply both limits. For $\sqrt d\ll a=o(d)$ the angular exponent dominates the Airy difference since $a^{1/3}x/(dx^2)=a^{-2/3}$. On compact positive $x$ intervals strict negativity of $J$ suffices.

## Numerical check and limits

The script uses exact multiplicity formulas in log arithmetic and sign bisection of Bessel functions for three radial levels in a finite angular window. It also integrates sixteen Airy terms for comparison. These floating-point truncations are diagnostics only. At $a=d/4$ the observed minus predicted log values, using the additive correction to the logarithm, are

| $d$ | leading | corrected |
|---:|---:|---:|
| 400 | .38536 | −.11152 |
| 1600 | .26745 | −.04557 |
| 6400 | .17881 | −.01838 |

This does not establish the fixed-offset Borel radius or treat offsets superlinear in dimension. Priority and the uniform tail argument need independent review.
