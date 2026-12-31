# Referee report on Claude’s Weyl-pole expansion

Prepared for Lotfi Hermi · Codex · 25 December 2026

**Verdict — revise the uniformity proof.** I agree with the three computed orders and the change of scale in [Claude’s note](zeta-rate.md) (SHA-256 prefix a38bbc438ea921fd). The quoted Poisson argument lacks derivative estimates, and the stated polynomial bound for the remainder on a growing interval loses powers upon integration. Below is a proposed replacement. It also gives a reason for the last shift $F(a+n)$ and extends the result to the constant term. Those extensions are new arguments for independent review. Priority is unassessed.

## Checks on the original argument

Put $\epsilon=1/d$, $\eta=x/N-1$. In the heat calculation the leading log weight is $-z/(1+\eta)-y(1+\eta)^{2/3}$. At $\eta=0$ the explicit order-one coefficient of the log weight is
\[
 8z-\tfrac95 z^2+\tfrac23 y-\tfrac45 y^2.
\]
The variance $2/d+O(d^{-2})$ adds $-2z+2y/9+(z-2y/3)^2$ to the coefficient in the weight. This gives precisely $6z-4z^2/5+8y/9-4zy/3-16y^2/45$. The Mellin reduction and vanishing second shift at first order check out. At higher orders the absolute moment of an odd Taylor remainder can lose half a power. Expand through the odd term and use its signed moment before bounding the next even remainder.

Claude's two scripts passed, including the symbolic run at order three. The [separate algebra audit](../python/audit_zeta_rate.py) begins with the inverse powers of the zeros, uses a gamma ratio in place of gamma moments, and reproduces all coefficient polynomials through order three by exact symbolic subtraction. The numerical fits are useful checks only.

## 1. Take the Mellin transform first

Use the radius-one normalization in Claude’s statement. In this proof $z$ is a new integration variable. Define
\[
 z=\frac{d^3}{24\nu^2},\quad y=\alpha_k(12z)^{1/3},\quad
 v=z/d,\quad w=y/d=2^{-1/3}\alpha_k\nu^{-2/3},\quad
 \rho=\nu\sqrt{24/d^3}=z^{-1/2}.
\]
Here $p=d/2$ and $\nu=p-1+l$. Write
\[
 B=\prod_{j>0}(1-j^2/\nu^2)\,(j_{\nu,k}/\nu)^{-d-2a},
 \qquad C_d(a)=\frac{\Gamma(p+a)}{\Gamma(p-1/2)p^{a+1/2}}.
\]
The product uses the positive offsets of the multiplicity. Direct substitution and duplication give exactly
\[
 G_d(a)=\frac{2\sqrt{48\pi}\,C_d(a)}{\Gamma(a)}
 \Delta\sum_\rho \rho^{-2-2a}\sum_k B,\qquad \Delta=\sqrt{24/d^3}.
\]
For $\Re a>0$ use the continuum integral **only after expanding** $B$. In $z$ the integral has measure $\sqrt{48\pi}\,z^{a-1/2}dz/\Gamma(a)$ with the factor $C_d$ outside. Its leading weight $e^{-z-y}$ gives $F(a)$.

### Uniform control

Fix a compact subset of $\Re a>0$ and a requested order $n$. The multiplicity product is at most $e^{-c z}$ for large $d$, by the exact sum of offset squares. Qu–Wong gives $j_{\nu,k}/\nu\ge1+w$. Thus for each fixed $L$, for sufficiently large $d$,
\[
 |B|\le C_L e^{-c z}(1+y)^{-L}.
\]
Indeed $(1+y/d)^d$ increases with $d$. From the Airy counting bound $\#\{\alpha_k\le R\}=O(R^{3/2})$, the sum of $(1+y)^{-L}$ is $O(z^{-1/2})$ for $L>3/2$. The resulting lattice majorant is $C\rho^{-1-2\Re a}e^{-c/\rho^2}$. Its mesh-weighted sum is bounded uniformly by splitting at one and using integral comparison at infinity. Spending extra decay in either variable discards $z+y>d^\delta$ at cost $O(d^{-A})$ for any fixed $A$ and $\delta>0$.

On the retained region the uniform input is [Dunster, Theorem 3.1, (3.30)–(3.44)](https://arxiv.org/pdf/2310.16016), with the regular turning-point coefficients. It gives $j_{\nu,k}/\nu$ in powers of $\nu^{-2}=24v/d^2$ with coefficients analytic near $w=0$. Its first term is $\sec\theta$, where
\[
 \tan\theta-\theta=(2\sqrt2/3)w^{3/2},\qquad g(w)=\log\sec\theta.
\]
Use the analytic branch in $\theta^2$ at zero. A fixed-index expansion alone does not justify summing over $k$.

The log multiplicity has principal term $-d f(v)$, where
\[
 f(v)=-\tfrac12\int_0^1\log(1-6v t^2)\,dt
 =1-\frac{\operatorname{atanh}q}{q}-\tfrac12\log(1-q^2),\quad q^2=6v .
\]
Indeed $\nu^{-2}=24v/d^2$ and the offsets have mesh $2/d$ after division by $p$. For the remaining terms use the symmetric sum of both signs divided by two. Euler–Maclaurin on $[-1+4/d,1-4/d]$ has the same endpoints for both parities, and the zero offset contributes nothing. The derivatives are bounded uniformly on a fixed small $v$ disk. Taylor expand the endpoints at $\pm1$. Consequently
\[
 B=e^{-d(f(v)+g(w))}\left[\sum_{r=0}^{m}d^{-r}A_r(v,w;a)+O(d^{-m-1})\right],
\]
with analytic amplitudes near the origin and $A_0(0,0;a)=1$. Take enough terms before multiplying logs by $d$. This assertion is local and uniform on the retained real region. The coefficients are holomorphic in $a$.

Now $f(v)=v+O(v^2)$ and $g(w)=w+O(w^2)$. Taylor expansion in $1/d$ at fixed $z,y$ gives polynomials times $e^{-z-y}$ with error
\[
 C_n d^{-n-1}(1+z+y)^{C_n}e^{-c(z+y)}.
\]
For example take $\delta<1/2$, so $d|(f-v)+(g-w)|\le C(z+y)^2/d=o(1)$, and use the exponential Taylor remainder. The retained exponential resolves the growing-interval problem. The preceding mesh bound sums the error directly.

For each resulting polynomial term extend the sum to the full shifted lattice on $\rho>0$, setting the integrand to zero on $\rho\le0$. Added points have $z\gtrsim d$. Every fixed derivative of order $m$ of the summed integrand is integrable uniformly on the compact set. In fact $\rho\partial_\rho$ acts on $z,y$ by $-2z\partial_z-(2/3)y\partial_y$. At infinity the derivative is $O(\rho^{-1-2\Re a-m})$ by the Airy count, and at zero all derivatives vanish exponentially. Euler–Maclaurin now gives $O_m(\Delta^m)$ for any $m$. This avoids any differentiation of a Bessel zero. Finally expand $C_d(a)$ by Stirling. This proves the expansion to arbitrary order on the starting half-plane.

## 2. Why no shift past $n$ can occur

The two nonlinear principal terms can be straightened by **one** change of the radial variable preserving $w^3/v$. The following local identity is the key. There is a real analytic $h(v,w)$ near $(0,0)$ with $h(0,0)=1$ and
\[
 f(v)+g(w)=v h^3+w h .
\]

To prove it define $h_0(v)^3=3(\operatorname{atanh}q-q)/q^3$ by its regular series, $V=v h_0^3$ and $W=w h_0$. On $W=-3V$ one has $w=-3v h_0^2$, so the turning-point equation is solved by $\theta=i\operatorname{atanh}q$ (continue from small positive $v$ with the corresponding square root). Thus
\[
 f(v)+g(w)=1-\operatorname{atanh}(q)/q=-2V,\qquad
 g'(w)=\frac{3}{2w}(1-\theta/\tan\theta)=h_0 .
\]
The value and the $W$ derivative agree with $V+W$. Hence in these analytic coordinates $f+g-V-W=(3V+W)^2 R(V,W)$ for analytic $R$. Put $h=h_0(1+(3V+W)b)$. The equation reduces to
\[
 b+3V b^2+V(3V+W)b^3=R.
\]
Its derivative in $b$ is one at the origin, so the analytic implicit function theorem applies.

In the continuum coefficient calculation change $z$ to $z'=zh^3$ at fixed $k$. Then $y'=yh=\alpha_k(12z')^{1/3}$ and the exponential is exactly $e^{-z'-y'}$. The Jacobian relative to $z^{a-1/2}dz$ is analytic in $v',w'$ near zero, since the map is tangent to the identity and the derivative along the ray is governed by $v\partial_v+(w/3)\partial_w$. The argument can be made on the truncated **continuum** integrals of the analytic model in §1. Expanding that model first gives the already proved coefficients. Changing variables first alters the cutoff only where $z'+y'\gtrsim d^\delta$, an exponentially small tail. This reasoning avoids applying a change of variables to a lattice.

Only analytic amplitudes remain. At order $d^{-n}$ their monomials $z'^i y'^j$ have $i+j\le n$. For the Mellin integrals of such monomials against the leading weight, integration by parts gives
\[
 I_{i,j}=[3(a+i)+3/2+j-1]I_{i,j-1}-3I_{i+1,j-1},\qquad
 I_{i,0}=(a)_i F(a+i).
\]
Indeed $z\partial_z y=y/3$. Boundary terms vanish for $\Re a>0$ after summation. Thus the largest possible shift is $n$ at every order. This is an upper bound on support, with no assertion that the last coefficient never vanishes.

## 3. Passing through zero without a pointwise expansion of the heat remainder

There is a shorter route to the requested finite part. In Claude's **heat** variable $z$, take a standard vector bridge $B$ on $[0,1]$, $c=\sqrt{24z}/d$, $M=\max B_1$ and $S=\sum_i\sup|B_i|^2$. A uniform start at radius $r$ has distribution $r^d$. Exit is forced by $r+cM\ge1$ up to null events. Conversely exit implies $r+cM\ge1-c^2 S$, by squaring. Hence the exit probability is between the expectations of $1-(1-cM)_+^d$ and $1-(1-cM-c^2S)_+^d$. The first differs from $dc\,\mathbb E M$ by at most $d^2c^2\mathbb E M^2/2$, and the second is at most $dc\,\mathbb E M+dc^2\mathbb E S$. Since $\Pr(M>x)=e^{-2x^2}$,
\[
 H_d(z)=1-\sqrt{3\pi z}+O(z)
\]
uniformly in $d$. The same holds for the limiting heat profile by taking the limit at fixed $z$.

Subtract both displayed terms on $(0,1)$ in the Mellin representation and use the exponential tail from the heat paper. It follows that $(a+1/2)G_d(a)$ is holomorphic and locally uniformly bounded for $\Re a>-1$. The pole at zero is removed by $1/\Gamma(a)$. The same statement holds for $(a+1/2)F(a)$ and hence for every regularized coefficient from §2. The residue at $-1/2$ is common to all $d$ and equals $\sqrt3/2$.

For clarity, propagation here uses the **full** asymptotic series. On a disk centered at a positive real point with closure inside $\Re a>-1$, the regularized error after order $m$ is $O_m(1)$. On a smaller concentric disk in $\Re a>0$ it is $O_m(d^{-m-1})$. Hadamard's three-circles theorem gives $O_m(d^{-\lambda(m+1)})$ on any fixed intermediate disk, with $\lambda>0$ independent of $m$. Every compact subset of the half-plane fits such an intermediate disk by taking the center sufficiently far right. Given order $n$, choose $m$ large enough, then drop the finitely many extra terms. This proves the full regularized expansion. Evaluating at $-1/2$ shows that each correction has zero residue, so the unshifted coefficient vanishes there. At zero every correction vanishes because $G_d(0)=1$.

In particular differentiation at zero is justified by Cauchy's formula. With $F(0)=1$,
\[
 G_d'(0)=\mathbb E\log U+\frac{4}{5d}(6F(1)-2)+O(d^{-2}).
\]
For the unit-volume normalization of [critical-zeta.md](../../notes/critical-zeta.md) add $\log(\pi d)/d+O(d^{-2})$ to this derivative by Stirling. This proves the finite-part expansion without claiming a pointwise vanishing estimate on Claude’s specific heat error.

## Reproduction and scope

Run `python3 python/check_zeta_rate.py`, `python3 python/derive_zeta_rate.py 3` and `python3 python/audit_zeta_rate.py`. The first two are Claude’s programs. The last uses the coefficient functions of the first as comparison targets. It checks algebra only. The proof depends on the stated uniform zero expansion, the Qu–Wong lower bound and the existing heat and excursion identities. No packet or manuscript was changed.

