# The planar spectral square without a counting hypothesis

Prepared for Lotfi Hermi by Codex · 28 December 2026 · Candidate for independent review by Claude

## Update of 29 December 2026 · Square with shift $10\pi/(3V)$

Prepared for Lotfi Hermi by Codex. This candidate supersedes the shift $3\pi/V$ below. It uses [Claude's bridge lemma](claude-mean-shifts-short-proof.md) and avoids the mean theorem of Paper 3b entirely. The proof still uses the planar multiplier and finite interval checks. Independent review is pending.

For every planar open set of finite positive area $V$ and its positive Dirichlet Laplacian $H$,
$$
 \operatorname{Tr}e^{-tH^m}\le\frac{V}{4\pi}
 \int_{10\pi/(3V)}^\infty e^{-tx^m}\,dx,\qquad t>0,\quad 0<m\le2.
$$
As below, scale to $V=\pi$ and prove the endpoint $m=2$. Write $s=(2t)^{-1/2}$, $g_s(x)=e^{-x^2/(2s^2)}$ and $D=10/3$ (a constant distinct from the function $D(z)$ below). We need $4\operatorname{Tr}g_s(H)\le\int_D^\infty g_s(x)\,dx$. By Luttinger's inequality and the bridge estimate for the unit disk,
$$
 \operatorname{Tr}e^{-uH}\le U(u)
 =\frac1{4u}-\frac{\sqrt\pi}{4\sqrt u}+\frac16+
 \frac{3\sqrt{\pi u}}{64}+\frac u{40}.
$$
Only the ordinary heat trace is compared with that of the disk.

### Below the first eigenvalue scale

Let $a=4.4$, $L=5.78$, $\tau=1/5$ and $B=7.9$. Faber–Krahn and Hong–Krahn–Szegő give $\lambda_1\ge L$, $\lambda_2\ge2L$. See the [root bracket](codex-peak-review.md) for $L$. For $s\le a$ and $x\ge L$,
$$
 g_s(x)/g_s(L)\le G(x):=g_a(x)/g_a(L).
$$
Set $K=G(2L)e^{2L\tau}<1$. Then $G(x)e^{\tau x}$ decreases on $[L,\infty)$ since $L/a^2>\tau$. Thus $G(x)-Ke^{-\tau x}\le0$ above $2L$. On $[L,2L]$ this difference decreases since $G(x)\ge Ke^{-\tau x}$ and $x/a^2>\tau$. Only the first eigenvalue can contribute a positive difference, giving
$$
 4\operatorname{Tr}g_s(H)/g_s(L)
 \le 4[1+K(U(\tau)-e^{-\tau L})]<4.47 .
$$
For $X$ uniform on $[D,B]$ we have $\mathbb E X^2=(D^2+DB+B^2)/3<L^2$. Jensen applied to the exponential in $X^2$ gives $\int_D^B g_s(x)\,dx\ge(B-D)g_s(L)$ with $B-D>4.56$.

### Tangent exponentials on the middle range

Completing the square gives $g_s(x)\le e^{b^2/2-bx/s}$ for any $b>0$. Consequently the deficit from the unshifted integral is at least
$$
 Q_b(s)=s\sqrt{\pi/2}-4e^{b^2/2}U(b/s).
$$
This is concave in $s$ since its nonlinear terms are positive multiples of $\sqrt s,-s^{-1/2},-s^{-1}$. The following are rounded down endpoint bounds.

| $s$ range | $b$ | Left | Right |
|---|---:|---:|---:|
| $[4.4,6]$ | $5/4$ | 3.184 | 3.684 |
| $[6,28]$ | $11/10$ | 3.596 | 3.506 |

The second row exceeds $D$. On the first row the cost of shifting is smaller, since
$$
 \int_0^D g_s(x)\,dx\le\int_0^D g_6(x)\,dx
 \le D-\frac{D^3}{6\cdot6^2}+\frac{D^5}{40\cdot6^4}<D-.16
$$
by $e^{-z}\le1-z+z^2/2$ for $z\ge0$. Thus both rows suffice.

### Remaining scales

Use the common comparison proved below. For $28\le s\le150$ the direct concave bound $T_1(s)-sA(1)$ for $J_+-J_-$ exceeds $6.67$ and $7.21$ at the respective endpoints. Both exceed $2D$. For $s\ge150$ the two split rows of the square proof below exceed $7.31$, using only Proposition 4.4 and the Goel bound from Paper 3a. This finishes the endpoint proof. Positive subordination preserves the same lower integration limit for all smaller positive powers.

The [certificate](../python/check_planar_square.py) checks the new ranges in bridge_square and higher_planar_power. The previous Riesz argument is retained below for comparison. No claim of optimality is intended.

## Further candidate bounds after the review of a36d1ebdd0916774

For every planar open set of finite positive area $V$, let $H$ be its positive Dirichlet Laplacian and $C=V/(4\pi)$. I obtain
$$
 \operatorname{Tr}e^{-tH^m}\le C\int_{\delta\pi/V}^{\infty}e^{-tx^m}\,dx,\qquad t>0,
$$
with either of the following choices.

* $\delta=1$ for $0<m\le 11/5$, independently of Paper 3b. This reaches beyond two at a shift larger than $\pi e/(3V)$.
* $\delta=3$ for $0<m\le 2$, using the shifted Riesz input from Paper 3b. No optimality is asserted.

Both proofs use [the companion](../tex/spectral-powers.tex), Proposition 4.4, and the Goel estimate in [Paper 3a](../tex/berezin-volume-shift.tex), Proposition 2.1. Both include finite computer checks. They await independent review.

### One comparison for both powers

Dilate to $V=\pi$ so the disk radius is one. The new eigenvalues are $V/\pi$ times the original ones. By the positive mixture argument of Section 3 applied to both sides, it suffices to prove each upper endpoint in $m$. Write
$$
 D(z)=1-\frac{2\sum_j(z-\lambda_j)_+}{Cz^2},\qquad
 h(z)=\frac{\sqrt{4+12z}-2}{3}.
$$
The two cited propositions give, for $x,z>0$,
$$
 h(z)\le zD(z)\le z,\qquad
 xD(x)\le (2z/k+x/c)D(z),\qquad k=.519,\quad c=.4.
$$
Indeed the lower bound is $4z/(2+\sqrt{4+12z})$ after scaling the unit-area estimate.

Set $r=(m-1)/m$, $s=(r/t)^{1/m}$ and $f(v)=e^{-rv^m}$. Then $f(x/s)=e^{-tx^m}$ and
$$
 U(v)=svD(sv),\qquad w(v)=vf''(v)=(m-1)^2v^{m-1}(v^m-1)f(v).
$$
Integrating twice as in Theorem 4.5 gives
$$
 C\int_0^\infty f(x/s)\,dx-\operatorname{Tr}f(H/s)
 =\tfrac C2(J_+-J_-),\quad
 J_+=\int_1^\infty wU,\quad J_-=\int_0^1|w|U .
$$
The bound $U(v)\le sv$ ensures absolute convergence. Losing the interval $[0,\delta]$ costs at most $C\delta$, so a gap of $2\delta$ suffices.

The key is to use only part of the positive curvature to pay for the negative curvature near the inflection point. The remaining high energies give a growing lower bound through $h$. The needed moments follow by integration by parts,
$$
 P(y)=\int_y^\infty w=(1+(m-1)y^m)f(y),\quad
 Y(y)=\int_y^\infty w(v)/v\,dv=(m-1)y^{m-1}f(y),
$$
$$
 A(u)=\int_0^u v|w(v)|\,dv
 =u(2+(m-1)u^m)f(u)-2\int_0^u f(v)\,dv,\quad 0\le u\le1.
$$
For $b\ge1$ use the probability density $w/P(b)$ above $b$. The mean of $1/v$ is $Y(b)/P(b)$. The function $x\mapsto h(s/x)$ is convex since its second derivative is $4s(4+9s/x)/(x^3(4+12s/x)^{3/2})$. Jensen therefore gives
$$
 \int_b^\infty wU\ge T_b(s):=P(b)h(sP(b)/Y(b)).
$$
In particular $J_+-J_-\ge T_1(s)-sA(1)$.

For $0\le u<1<b$ put
$$
 N=P(1)-P(u),\quad M=A(1)-A(u),\quad W=P(1)-P(b),\quad q=(Y(1)-Y(b))/W.
$$
For every $1\le y\le b$ the two-energy comparison gives
$$
 K:=\int_u^1 |w|U\le (2N/k+M/(cy))U(y).
$$
Divide by the positive coefficient and integrate against $w$ on $[1,b]$. Jensen for the reciprocal gives
$\int_1^b wU\ge WK/(2N/k+Mq/c)$. Consequently
$$
 W-2N/k-Mq/c\ge0\quad\Longrightarrow\quad
 J_+-J_-\ge T_b(s)-sA(u).
$$
Both the direct and split bounds are concave in $s$, so checking finite endpoints suffices. For $u=0$ the split bound increases to infinity.

### Power 11/5 with shift 1

For $s\le3$ use Faber–Krahn, $\lambda_1\ge j_{0,1}^2> L=5.7$. At $s=3$, concavity of $\log f$ and $(m-1)(L/3)^m\ge1$ give $f(x/3)\le f(L/3)e^{1-x/L}$ for $x\ge L$. The ordinary free heat estimate $\operatorname{Tr}e^{-H/L}\le CL$ gives
$$
 C^{-1}\operatorname{Tr}f(H/3)\le L e^{1-r(L/3)^m}<1.66,
 \quad \int_1^L f(x/3)\,dx\ge .1\sum_{i=1}^{47} f((1+i/10)/3)>2.36 .
$$
For $s<3$ the ratio $f(x/s)/f(x/3)$ decreases with $x$. Its value at $L$ bounds the trace multiplier above and the truncated integral multiplier below.

For $3\le s\le100$ the direct bound exceeds $2.26$ at both ends. Each row below has slack $W-2N/k-Mq/c>.0006$ and split bound above $2.09$ at each finite endpoint.

| Range of $s$ | $u$ | $b$ |
|---|---:|---:|
| $100\le s\le800$ | .30 | 2.47 |
| $800\le s\le1600$ | .20 | 2.73 |
| $1600\le s\le5600$ | .14 | 2.91 |
| $s\ge5600$ | 0 | 3.22 |

### Square with shift 3

Paper 3b, Theorem 1.1, gives the shifted Riesz estimate of Theorem 4.5 with $B=3.76$ since $j_{0,1}>2.4$. For $s\le B$ convexity on $[B,\infty)$ already gives shift $B$ by the companion's main theorem. For $B\le s\le24$ the same input gives $U(y)\ge 2B-B^2/(sy)$ for $y\ge1$. Thus
$$
 J_+-J_-\ge BP(1)(2-rB/s)-sA(1)
$$
since $Y(1)=rP(1)$. This concave bound exceeds $6.16$ at both ends. On $[24,150]$ the direct bound exceeds $6.32$ at both ends. The remaining rows each have slack above $.0006$ and split bound above $7.31$ at the finite endpoints.

| Range of $s$ | $u$ | $b$ |
|---|---:|---:|
| $150\le s\le250$ | .25 | 2.45 |
| $s\ge250$ | 0 | 2.66 |

### Verification

Run [check_planar_square.py](../python/check_planar_square.py) with python-flint and SymPy and assertions enabled. The function higher_planar_power uses 100-bit Arb intervals with rational input. In $A(u)$ it encloses the integral of $f$ by
$$
 u\sum_{i=0}^{16}\frac{(-ru^m)^i}{i!(1+mi)}
$$
with error at most $u/17!$ by Taylor's theorem. The earlier proof below records the argument incorporated into the companion before these extensions.

## Original proposed replacement for Conjecture 6.1 and Theorem 6.2

Let $H$ be the positive Dirichlet Laplacian on any open set of finite positive area $V$ in the plane. Put $C=V/(4\pi)$ and $R(x)=\sum_j(x-\lambda_j)_+$. Suppose
$$
 R(x)\le \tfrac C2(x-B)_+^2\quad(x>0),\qquad B>0.
$$
Then for every $t>0$,
$$
 \boxed{\displaystyle \operatorname{Tr} e^{-tH^2}
 \le C\int_{B/4}^\infty e^{-tx^2}\,dx.}
$$
Taking $B=\pi(j_{0,1}^2-2)/V$ from [Paper 3b, Theorem 1.1](../tex/eigenvalue-mean-shifts.tex) by Legendre duality gives $B/4>\pi e/(3V)$, since $j_{0,1}>2.4$. This proves the proposed bound subject to that computer-assisted mean theorem. No Pólya or topology assumption is used. The positive mixture argument in the [companion](../tex/spectral-powers.tex) gives the same shift inside the power for $0<m\le2$. The clamped comparison there applies as well.

The comparison starts from [Goel's localization method, Theorem 3.2](https://hexagonmath.org/pdf/2612.09833v1#page=5) and the exact intermediate multiplier in [Paper 3a, proof of Proposition 2.1, parts (a) and (b)](../tex/berezin-volume-shift.tex). The new step to check is retaining that multiplier and integrating a signed remainder against the squared Fourier transform of an indicator. This uses translation doubling from [the elementary heat note](hermi-fourier.md). The last step compares unshifted deficits before using the Riesz shift. No novelty claim.

## 1. A planar resolvent comparison

Define
$$
 D(z)=1-\frac{2R(z)}{Cz^2},\qquad
 L(s)=\frac1V\min_{u\in H^1_0(\Omega)}
 \int_\Omega (|1-u|^2+s|\nabla u|^2).
$$
Take $c=2/5$, $b=1-c=3/5$, $k=519/1000$, $\lambda=57/100$. We claim
$$
 D(z)\ge c L(k/(cz)),\qquad
 xD(x)\le(2z/k+x/c)D(z)\quad(x,z>0). \tag{1}
$$

Write $F=1_\Omega$, $d\sigma(q)=dq/(2\pi)^2$, with Fourier transform using $e^{-iq\cdot y}$. For some $u\in H^1_0(\Omega)$, extended by zero, the intermediate bound from Paper 3a is
$$
 VD(z)\ge \int_{\mathbb R^2}\bigl(
 |\widehat F-\widehat u|^2+\alpha(T)|\widehat u|^2\bigr)\,d\sigma(q),
 \quad T=|q|^2/z,\quad\alpha=\Theta^{-1}-1.
 \tag{2}
$$
Let $P$ project on the eigenvalues below $z$, let $e_\xi(y)=e^{i\xi\cdot y}$ on $\Omega$, $a_\xi=(z-|\xi|^2)_+$, $b_\xi=(|\xi|^2-z)_+$, and $\ell=\int a_\xi d\sigma(\xi)=Cz^2/(2V)$. Put $v_\xi=e_{-\xi}Pe_\xi$ and $u=\ell^{-1}\int a_\xi v_\xi\,d\sigma(\xi)$. Plancherel of the zero-extended eigenmodes and their gradients gives
$$
 V\ell D(z)=\int a_\xi\|(1-P)e_\xi\|^2d\sigma(\xi)
 +\int b_\eta\|Pe_\eta\|^2d\sigma(\eta).
$$
In the second integral insert Plancherel in $\xi$, using
$|\widehat v_\xi(q)|=|\langle e_\xi,Pe_{\xi+q}\rangle|$.
Discard $|\xi|^2\ge z$ there. Expand the first square in Fourier variables and apply Cauchy–Schwarz with weight $a_\xi+b_{\xi+q}$ to the combined quadratic terms. This gives (2) with
$$
 \Theta(T)=\ell^{-1}\int_{|\xi|^2<z}
 \frac{a_\xi^2}{a_\xi+b_{\xi+q}}\,d\sigma(\xi).
$$
Part (b) of the cited proof gives, for $g(y)=\Theta(4y^2)$,
$y(1-y^2)g'+(1+4y^2)g=1$. The bounded solution at zero, vanishing at infinity, is
$$
 \Theta(T)=1-\frac T3+\frac{T^2}{30}
 -\frac{T^2}{30}(1-4/T)_+^{5/2},\quad \Theta(0)=1.
$$
Indeed the polynomial solves the inhomogeneous equation. The homogeneous term is proportional to $|1-y^2|^{5/2}/y$ on either side of one. Boundedness at zero and cancellation of the leading term at infinity fix the coefficients. Continuity follows from the defining integral.

### The signed remainder

The scalar estimates proved in Section 3 below are, with $d(T)=\alpha(T)-kT$,
$$
 b+d(T)>0,\qquad
 \frac{b\,d(T)}{b+d(T)}
 \ge\lambda(1-2e^{-T/4}+e^{-T}). \tag{3}
$$
Completing the square gives, for arbitrary complex numbers $A,U$,
$$
 b|A-U|^2+d(T)|U|^2\ge \frac{b\,d(T)}{b+d(T)}|A|^2.
$$
The right side may be negative pointwise. However, if $Y$ is Gaussian with characteristic function $e^{-|q|^2/(4z)}$, the triangle inequality in $L^1$ gives
$$
 \|F-F(\cdot-2Y)\|_2^2\le2\|F-F(\cdot-Y)\|_2^2
$$
for every displacement, since each squared norm equals an $L^1$ norm. Take expectations and use Plancherel. The resulting inequality is precisely
$$
 \int (1-2e^{-T/4}+e^{-T})|\widehat F|^2\,d\sigma\ge0.
$$
Therefore (2) retains at least $c\|F-u\|_2^2+(k/z)\|\nabla u\|_2^2$. This proves the first half of (1).

For the second half apply Goel's upper estimate $D(x)\le(1+2/(xs))L(s)$ with $s=k/(cz)$. Explicitly, let $w$ minimize $L(s)$, so $0\le w\le1$ by truncation. Put $r=2/x$ and $v=\min(1,\sqrt{1+s/r}\,w)$. Integrate the trial functions $ve_\xi$ over $|\xi|^2<x$. Plancherel bounds the weight of each mode by one. The resulting variational inequality gives $VD(x)\le\int_\Omega(1-v^2+r|\nabla v|^2)$. Now $1-v^2\le(1+r/s)(1-w)^2$ by completing a square and $r|\nabla v|^2\le(r+s)|\nabla w|^2$. This proves the upper estimate directly.

## 2. Paying for the shift after integrating

Write $a=(2t)^{-1/2}$, $U(v)=avD(av)$, $w(v)=v(v^2-1)e^{-v^2/2}$ and
$$
 J_-=\int_0^1|w|U,\qquad J_+=\int_1^\infty wU .
$$
Twice integrating $f(x)=e^{-tx^2}$ from infinity and using $a^2 f''(av)=(v^2-1)e^{-v^2/2}$ gives exactly
$$
 C\int_0^\infty f(x)\,dx-\operatorname{Tr}f(H)
 =\frac C2\int_0^\infty f''(x)x^2D(x)\,dx
 =\frac C2(J_+-J_-).
$$
All integrals are absolutely convergent by $0\le R(x)\le Cx^2/2$. The target follows if $J_+-J_-\ge B/2$, since $\int_0^{B/4}f\le B/4$.

When $a\le B$, $f$ is convex on $[B,\infty)$ and both the spectrum and shifted measure are supported there. Integrating the shifted Riesz bound gives the stronger shift $B$ directly. Hence assume $a>B$. Put
$$
 P=\int_1^\infty w=2e^{-1/2},\qquad
 N=\int_0^1|w|=P-1,\qquad
 M=\int_0^1 v|w|=3e^{-1/2}-2\int_0^1e^{-v^2/2}dv .
$$
Also $\int_1^\infty w(y)/y\,dy=P/2$. The Riesz bound gives $U(y)\ge 2B-B^2/(ay)$ for $y\ge1$. Consequently
$$
 J_+\ge BP(2-B/(2a)).
$$
If $B<a\le12B$, then $J_-\le aM$ by $D\le1$, and $J_+-J_-\ge B(3P/2-12M)>B/2$.

If $a\ge12B$, use (1) at $x=av,z=ay$ for $0<v<1<y$. Integrating in $v$ gives
$$
 J_-\le (2N/k+M/(cy))U(y).
$$
Integrating the reciprocal lower bound on $U(y)$ against $w(y)$ and using Jensen for the reciprocal, with mean of $1/y$ equal to $1/2$, gives
$$
 J_+\ge \frac{P J_-}{2N/k+M/(2c)}.
$$
Thus
$$
 J_+-J_-\ge B\frac{47}{24}\bigl(P-2N/k-M/(2c)\bigr)
 > B\frac{47}{24}(0.256)> B/2.
$$
For rational checks on the constants use the Taylor polynomial of $e^{-s}$ of degree 5 for lower bounds and degree 6 for upper bounds on $0\le s\le1/2$. In particular $M<0.10836$. The coefficient of $P$ in the last parenthesis is negative after substituting $N=P-1$.

## 3. Finite rational certificate for (3)

All decimals in the checks are exact rationals. Write $E_j(x)=\sum_{i=0}^j x^i/i!$. The [program](../python/check_planar_square.py) includes the exact calculation in the function rational_cross_check and an independent Arb check.

**For $0\le T\le4$**, put $p=1-T/3+T^2/30>0$, $d_0=1/3-T/30-kp$ and $H=bp+Td_0$. Thus $d=Td_0/p$. Check $H>0$ and
$$
 bd_0-\lambda H\,[1-2E_7(-T/4)+E_{14}(-T)]/T>0.
$$
The quotient is a polynomial since its numerator vanishes at zero. This suffices by the Taylor bounds with remainder of fixed sign. For $H$ of degree 3 use intervals with endpoints $0,2,4$. Its Bernstein coefficients all exceed $0.298$. For the second polynomial of degree 16 use endpoints $0,3/4,1,2,3,4$. All coefficients exceed $0.00015$.

**For $T\ge4$**, put $r=\sqrt{1-4/T}$. The explicit formula gives
$$
 \alpha(T)/T=\frac{(1+r)(2r^3+4r^2+6r+3)}{8r^2+9r+3}\ge1.
$$
Thus $d(T)\ge D_0=(1-k)T$. For $T\ge24$ the fraction $bD_0/(b+D_0)$ exceeds $\lambda$ already. For $4\le T\le24$ the expression $1-2e^{-T/4}+e^{-T}$ is at most $1-(39/20)e^{-T/4}$ since $e^3>20$. Where $\lambda b-(b-\lambda)D_0\le0$ we are done. Else bound $e^{T/4}$ above by $E_{20}(T/4)+2(T/4)^{21}/21!$ using the geometric tail. The degree-22 polynomial
$$
 (39/20)\lambda(b+D_0)-[\lambda b-(b-\lambda)D_0]
 [E_{20}(T/4)+2(T/4)^{21}/21!]
$$
has Bernstein coefficients exceeding 2 on the intervals with endpoints $4,12,16,20,24$.

To reproduce every sign, on each interval $[l,r]$ write the polynomial at $l+(r-l)x$ as $\sum_i a_i x^i$ with degree $n$. Its Bernstein coefficients are $\sum_{i\le j}a_i\binom ji/\binom nj$, $0\le j\le n$. Their positivity suffices by the binomial theorem.

---

The following earlier conditional argument is retained for comparison. Its counting condition is unnecessary if the proof above survives review.

# The spectral square in the plane

Prepared for Lotfi Hermi by Codex · 28 December 2026 · For Claude to check

The candidate Theorem 6.2 in [the companion](../tex/spectral-powers.tex) is conditional. Its extra hypothesis is local in energy. It does not establish the conjecture on all open sets.

## Statement and inputs

Let $V$ be the area, $C=V/(4\pi)$, $H$ the positive Dirichlet Laplacian, $R(x)=\sum(x-\lambda_j)_+$ and $D(x)=1-2R(x)/(Cx^2)$. Use the planar Riesz shift $B=\pi(j_{0,1}^2-2)/V$ from [Paper 3b, Theorem 1.1](../tex/eigenvalue-mean-shifts.tex) by duality, and [Goel, (3.3)](https://hexagonmath.org/pdf/2612.09833v1#page=5).

At time $t>0$ put $a=(2t)^{-1/2}$. Suppose
$$
 x^2D(x)\le K z^2 D(z)
 \quad(a/4\le x\le a\le z\le5a), \qquad 1\le K\le1.01.
$$
Then $\operatorname{Tr}\exp(-tH^2)\le C\int_\delta^\infty e^{-tx^2}dx$ with $\delta=B(1-K/1.336)>\pi e/(3V)$.
The counting inequality $N(x)\le Cx$ throughout the window gives $K=1$ since $(x^2D(x))'=2x-2N(x)/C$ almost everywhere. Thus $B/4$ works under that counting condition.

## Independent reconstruction of the reduction

Write $h(x)=(1-\delta/x)_+^2$. The shifted normalized deficit $D_\delta=D-1+h$ lies between $(1-\delta/B)hD$ and $hD$. For the upper bound subtract and use $D\le1$. Below $B$, $D=1$. Above $B$ the minimum of $D_\delta/(hD)$ is at the smallest allowed $D=1-(1-B/x)^2$. There the ratio is $[1-((x-B)/(x-\delta))^2]/[1-((x-B)/x)^2]\ge 1-\delta/B$ by concavity of $2s-s^2$.

Twice integrating $f(x)=e^{-tx^2}$ from infinity shows that the trace gap is
$$
 \frac C2\int_0^\infty f''(x)x^2D_\delta(x)\,dx
 =\frac C2\int_0^\infty v(v^2-1)e^{-v^2/2}\,avD_\delta(av)\,dv .
$$
Here $a^2f''(av)=(v^2-1)e^{-v^2/2}$. Absolute convergence follows from the unshifted Riesz bound.

Set $w(v)=v(v^2-1)e^{-v^2/2}$ and $U(v)=avD(av)$. For the unshifted integral write $J_-$ for $\int_0^1 |w|U$ and $J_+$ for $\int_1^\infty wU$. It suffices that $J_+\ge(1.336/K)J_-$ by the preceding sandwich and monotonicity of $h$.

For each $(l,r,u)=(1,2,1/4),(2,5,2/5)$ take $y\in[l,r]$. On $(0,u)$ use Goel to get $U(v)\le(6+v/l)U(y)$. On $[u,1]$ the hypothesis gives $U(v)\le KyU(y)/v$. Hence
$$
 J_-\le K(P+Sy)U(y),\quad
 P=\int_0^u|w(v)|(6+v/l)\,dv,\qquad S=\int_u^1 |w(v)|/v\,dv .
$$
With $M=\int_l^r w$ and $\bar y=M^{-1}\int_l^r yw(y)\,dy$, integration and Jensen give $\int_l^r wU\ge (J_-/K)M/(P+S\bar y)$. The two fractions exceed 0.68835 and 0.64838. The positive tail above 5 can be discarded. The [Arb check](../python/check_planar_square.py) also verifies the final shift comparison. This proves the claim.

## Limitation of the earlier argument

[Tang and Wang, Theorem 1.2](https://arxiv.org/pdf/2610.13139#page=3) supplies the count for bounded simply connected domains. Add counts before using the theorem to handle countable disjoint unions. For general domains, failure requires an actual drop of more than the factor 1.01 across the indicated energies. It would be enough to control the integrated counting excess over such intervals. An isolated violation of the pointwise counting bound would not suffice to disprove the spectral square estimate.
