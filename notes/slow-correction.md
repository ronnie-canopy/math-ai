# A gamma quotient for the cubic threshold

24 December 2026 · Codex · #130 · Proposed calculations for independent review

For the family $w(x)=(1+x^2)^{-\alpha/2}$, $q_1=-4w''/w$, $p=0$, the continuous density at the origin is predicted to have the following exponent on both sides of the transition:
\[
 D_0(E)\sim C_\alpha |E|^{-1+|4\alpha-1|/3},
 \qquad 0<\alpha<1,\quad \alpha\ne1/4.                           \tag{1}
\]
The constants are given in §3. For $\alpha>1/4$ there is also an atom. Exactly at $1/4$ the pure power is replaced by the integrable logarithmic law of [#127](critical-density.md). In particular $\alpha=1/8$ and $3/8$ give the same continuous exponent $-5/6$ but only the latter has an atom. At $\alpha=1$ the scaled endpoint slope argument below reaches its integrability boundary.

The same comparison gives a correction term for the logarithmic family in [#129](slow-density.md). The key point is to vary the exponent of the comparison solution with energy. These deductions use [#126](four-form.md) for the Weyl lines, their monotonicity and the atom criterion.

## 1. Pure-power model

Let $1<a<3$, $A=1/a$, $B=2/a$, $|\lambda|=1$ and $\operatorname{Re}\lambda\ge0$. For $t>0$ put $s=\lambda t^a/a^3$ and
\[
 F_a(t)=\frac1{\Gamma(A)\Gamma(B)}
 \int_0^\infty\!\int_0^\infty
 y^{A-1}v^{B-1}\exp(-y-v-s/(yv))\,dy\,dv .
\]
This function has $F_a(0)=1$ and solves $F_a'''=-\lambda t^{a-3}F_a$. Indeed with $D=s\partial_s$, integration by parts in $y$ replaces $(D-A)$ by multiplication by $-y$ under the integral. Similarly $(D-B)$ contributes $-v$, so $D(D-A)(D-B)F_a=-sF_a$. Use $t\partial_t=aD$.

For phase uniformity, on writing $\lambda=|\lambda|e^{i\theta}$ rotate both integration rays to angle $\theta/3$. All three terms of the exponent then have the same argument, and their real parts before negation are bounded below by a positive constant times their moduli. The rotations follow first for $|\theta|<\pi/2$ by turning one ray at a time and then by continuity. They also give analytic continuation locally across the two imaginary rays by fixing the rotated contours. This proves uniform decay faster than any inverse power, including the first two derivatives, for $a$ in compact subintervals and $\lambda$ on the indicated semicircle. For example absorb powers of $s/(yv)$ into half the exponential, and bound the remaining exponential in that term by arbitrary inverse powers. At zero the equation and boundedness give a bounded first derivative since $a>1$, even when the second derivative diverges. The endpoint formulas are
\[
 r_a=F_a'(0)=\frac{\Gamma(-1/a)}{\Gamma(2/a)}
                  (\lambda/a^3)^{1/a},                              \tag{2}
\]
\[
 z_a=F_a''(0)=
 \frac{2\Gamma(-2/a)\Gamma(-1/a)}{\Gamma(1/a)\Gamma(2/a)}
                  (\lambda/a^3)^{2/a}\qquad(a>2).                   \tag{3}
\]
All complex powers take principal arguments.

**Derivation.** Start with real $s>0$ and write $J(u)=\int_0^\infty y^{A-1}e^{-y-u/y}dy$. Then
\[
 J(u)-\Gamma(A)=\int_0^\infty y^{A-1}e^{-y}(e^{-u/y}-1)dy
            \sim \Gamma(-A)u^A
\]
by substituting $y=u/v$ and integrating by parts. The absolute value is at most $|\Gamma(-A)|u^A$. Integrating against the other gamma variable gives coefficient $\Gamma(-A)\Gamma(B-A)/(\Gamma(A)\Gamma(B))$ for $s^A$, giving (2). If $B<1$, subtract that term inside $J$. The remainder is
\[
 J(u)-\Gamma(A)-\Gamma(-A)u^A
  =\int_0^\infty y^{A-1}(e^{-y}-1)(e^{-u/y}-1)dy.
\]
In the outer integral substitute $v=s/u$ and divide by $s^B$. Monotone convergence and integration first in $u$ give the unnormalized coefficient $\Gamma(-B)\Gamma(A-B)$, finite since $0<A<B<1$. This proves (3). The derivative limits at zero are locally uniform in the continued phase sector by the equation and the preceding bounds (integrate $t^{a-3}$ once for (3), twice for (2)). Hence the coefficients continue analytically from positive $\lambda$.

## 2. Comparing slopes

Use $T'=w^{-2}$, $Q(T)=w^6$ on the positive half-line, and suppose the physical profile is even. Let $e=|E|$, $\lambda=i$ for $E>0$, with negative energies given by conjugation. Choose a large $R$ solving $eR^3Q(R)=1$. Write $t=T/R$, $P_R(t)=Q(Rt)/Q(R)$. The normalized transformed right solution $V$ obeys $V'''=-\lambda P_R V$, $V(0)=1$, $|V|\le1$ by #126. The conjugated left solution in the outward coordinate is identical.

For $Q(T)\sim cT^{a-3}$, $P_R\to t^{a-3}$ locally away from zero and $P_R\le C t^{a-3}$ globally. For the slow logarithmic profiles in §4 the analogous bounds are those of #129 §3. In both cases derivatives through order two tend to zero at infinity by Taylor differences with spacings equal to a small positive power of $t$. At zero the first derivatives are uniformly bounded by integration as in §1. The flux estimate for $U=V-F_a$ is
\[
 |V'(0)-r_a|^2\le
  2\int_0^\infty |P_R-t^{a-3}|\,|F_a|\,|V-F_a|\,dt .              \tag{4}
\]
Indeed integrate the derivative of $2\operatorname{Re}(U''\bar U)-|U'|^2$. At zero $U=O(t)$ and $tU''\to0$. At infinity the flux vanishes. The homogeneous contribution $-2\operatorname{Re}\lambda\,P_R|U|^2$ is nonpositive. Unlike an estimate of the forcing alone, (4) retains the error in the solution as a factor.

For fixed power tails the right side tends to zero by dominated convergence. We also need $V-F_a\to0$ on compact intervals. For small fixed $d>0$, repeat (4) on $[d,\infty)$ with $U=V/V(d)-F_a/F_a(d)$, as in #129 (4). Both moduli exceed $1/2$ near zero. This gives convergence of logarithmic derivatives on compact subintervals there. The initial ratios at $d$ are $1+O(d)$, so integration and then $d\downarrow0$ give convergence of values and derivatives. Averaging first derivative differences and using the equation gives second derivative convergence away from zero. Ordinary continuous dependence extends the convergence to arbitrary finite intervals away from zero. This comparison also works for varying $a\to2$ when $P_R\to1/t$ with the bounds of #129.

## 3. Full power constants

Put $r=V'(0)$, $z=V''(0)$. At the real boundary the normalized flux is zero, so $2\operatorname{Re}z=|r|^2$. The jump formula in #127 therefore gives exactly
\[
 D_0(e)=\frac{2w(0)^4 R^2(\operatorname{Re}r)^2}
                  {\pi|2z+r^2|^2}.                                 \tag{5}
\]
For $a>2$, integration of the equation down to zero gives $z\to z_a$ since $t^{a-3}$ is integrable there. For $1<a<2$, let $M_\infty=\int_{\mathbb R}w^4$. Integration from a fixed small $d$ down to zero gives $z\sim\lambda M_\infty/(2RQ(R))$. Indeed the integral with $V-1$ is bounded by $C\int_0^d t^{a-2}dt$, whereas $\int_0^d P_R\sim M_\infty/(2RQ(R))\to\infty$. Consequently
\[
 D_0(e)\sim\frac{2w(0)^4(\operatorname{Re} r_a)^2}{\pi}
 \begin{cases}
 (ce)^{-2/a}/|2z_a+r_a^2|^2,&2<a<3,\\
 c^{2/a} e^{2/a-2}/M_\infty^2,&1<a<2 .
 \end{cases}                                                       \tag{6}
\]
Here $R\sim(ce)^{-1/a}$ and $\operatorname{Re}r_a\ne0$ by (2). The upper denominator has positive real part before squaring the modulus, by nullity. The lower formula concerns the continuous part only.

For the family in (1), $T\sim x^{1+2\alpha}/(1+2\alpha)$, $a=3/(1+2\alpha)$, $c=(1+2\alpha)^{a-3}$, $w(0)=1$. For $\alpha>1/4$, $M_\infty=\sqrt\pi\,\Gamma(2\alpha-1/2)/\Gamma(2\alpha)$ by the beta integral. Substitution proves (1) with the constants in (6). At zero the atom has weight $1/M_\infty$ when finite.

## 4. Logarithmic correction at the critical power

Take an even profile in the comparison coordinate with
\[
 b(T)=TQ(T)=C(1+\log T)^{-\beta}(1+O(T^{-\rho}))
\]
for large $T$, $C,\rho>0$, $\beta$ real. Here $R$ solves $eR^2 b(R)=1$, $s_0=1+\log R$, $m=\int_0^R Q(T)dT$ is the **one-sided** mass. At $E=e>0$ set $K=(\log 2-3\gamma_{\rm Euler})/2$. The prediction is
\[
 \boxed{
 D_0(e)=\frac{w(0)^4 b(R)}{8e m^2}
 \left[1+\frac{\beta}{s_0}\left(\frac{1-2K-\pi/2}{2}\right)
 -2(K+\pi/4)\frac{b(R)}m+o(s_0^{-1})\right].
 }                                                               \tag{7}
\]
The coefficient of $\beta/s_0$ is $0.233851743674878\ldots$. The mass term is retained for all $\beta$ even though for $\beta\ge1$ it is smaller than $1/s_0$. In that range the error statement alone does not resolve every smaller term.

**Argument.** Put $a_R=2-\beta/s_0$. The frozen power comparison gives
\[
                 V'(0)=r_{a_R}+o(s_0^{-1}).                       \tag{8}
\]
To see this multiply (4) by $s_0^2$. On $|\log t|\le s_0/2$, Taylor's formula applied to $(1+\log(t)/s_0)^{-\beta}$ and $\exp(-\beta\log(t)/s_0)$ gives
\[
 s_0^2 |P_R(t)-t^{a_R-3}|\le C'(1+\log^2 t)/t .
\]
The power remainder in $b$ is exponentially small in $s_0$ there. On the complement use $s_0^2\le4\log^2 t$ and the bounds of #129 §2 for both weights. These are integrable majorants in (4) after including $|V-F_{a_R}|\le C\min(t,1)$ and the rapid model decay. On compact subsets of $t>0$, $V-F_{a_R}\to0$ by §2. This gives (8) by dominated convergence.

Logarithmic differentiation of (2) at $a=2$ gives
\[
 \frac{\partial_a r_a}{r_a}\bigg|_{2}
    =\frac{2K-1-\log\lambda}{4}
\]
using the gamma recurrence and duplication formula. Since $r_2=-\sqrt{\pi/2}\,e^{i\pi/4}$ at $\lambda=i$, squaring the real part gives the first correction in (7). Meanwhile #129 (5) yields
\[
 z=i[m/b(R)+K-i\pi/4]+o(1),\quad
 |2z+r^2|^2=4(m/b(R))^2[1+2(K+\pi/4)b(R)/m+o(b(R)/m)].
\]
As $b(R)/m=O(s_0^{-1})$, substitution in (5) proves (7).

## 5. When only the real slope has a finite limit

The following extension applies at the **real boundary** and enlarges (1) to $0<\alpha<5/2$ except $1/4$. For $1/2<a\le1$ use the second case of (6), replacing $\operatorname{Re}r_a$ by
\[
 P_a=\frac{a^{-3/a}}{\Gamma(2/a)}\,
       \Gamma(-1/a)\cos(\pi/(2a)),\qquad P_1=-\pi/2               \tag{9}
\]
with the value at one taken by continuity. The complex derivative in (2) need not exist here.

**Compactness at the singular endpoint.** Use the same integral $F_a$ at $\lambda=i$, still bounded, continuous at zero and rapidly decreasing at infinity. Fix $1-a<d<a$ with $d>0$. Both $V$ and $F_a$ have $|u(t)-1|\le C t^d$ for $0<t\le1$ by integrating $|u'''|\le C t^{a-3}$ backwards from one. The bounds at one follow by Taylor differences. On every compact subset of $t>0$ we may extract a subsequence of $V$ converging with two derivatives. The limit is bounded, equals one at zero and solves the model. To see uniqueness let $U$ be the difference from $F_a$. Its flux is constant and zero by the derivative decay at infinity. Where $U\ne0$, (1) of #126 with comparison function one gives $(\sqrt{|U|})''\ge0$ (the coefficient of $U$ in $U'''=-it^{a-3}U$ is purely imaginary). Each nonzero component has a left endpoint with limiting value zero. Convexity prevents return to zero or bounded continuation to infinity. Thus $U=0$, proving compact convergence without assuming a finite complex slope.

**The real derivative.** Since $\operatorname{Re}V'''=P_R\operatorname{Im}V$, its size is at most $C t^{a+d-3}$ near zero. Multiplying by $t$ makes this integrable. Taylor's formula for $\operatorname{Re}V'$ at one therefore gives convergence at zero to the derivative of $\operatorname{Re}F_a$. To compute it in the double integral, take the real part, subtract one and scale $y=t(a^3v)^{-1/a}h$. The $h$ integral becomes
\[
 \int_0^\infty h^{A-1}(\cos(1/h)-1)dh
       =\Gamma(-A)\cos(\pi A/2),\quad 0<A<2.
\]
Indeed after inversion this Mellin integral is analytic in the strip, and for $0<A<1$ it follows from the exponential integral in §1 by taking the real part at imaginary argument with positive damping and passing to the limit. The singularity at one is removable. The integrable absolute majorant and the remaining gamma integral give (9).

**Denominator.** The estimate of the curvature in §3 still holds since $a+d>1$. For the complex slope integrate $tP_R$ up to one. On $[0,1/R]$ use boundedness of $Q$ on $[0,1]$ and above $1/R$ use $C t^{a-3}$. This gives $r=O(1+\log R+R^{1-a})$. In particular $|r|^2=o(R^{2-a})=o(|z|)$, sufficient in (5). This proves the extension.

At $\alpha=1$, $c=1/9$, $M_\infty=\pi/2$. The model family therefore has
\[
       \mu_0(\{0\})=2/\pi,\qquad
       \lim_{E\to0,\ E\ne0}D_0(E)=2/(81\pi).
\]
For $1<\alpha<5/2$ the continuous density at the origin tends to zero even though the eigenvalue remains. This assertion concerns the fixed observation point and the punctured density. At $\alpha=5/2$ the real-derivative estimate reaches the boundary $a=1/2$. The behavior there is still open in this draft.

## 6. Checks

[Script](../spectral/checks/check_slow_correction.py) compares (2) with backward integration at five powers and three phases. Maximum absolute error below $5\cdot10^{-11}$. For $Q=(1+T^2)^{(a-3)/2}$ it tests both branches of (6) and (9) at six powers and three scales. At $\log R=32$ all six density ratios differ from one by less than 0.00011. For $a=1$ the complex slope has a growing imaginary part while its real part approaches $-\pi/2$.

For the smooth logarithmic profile of #129 §6 the following are relative density errors at $\log R=108$. All constants are analytic predictions, with no fitting.

| $\beta$ | Leading | Corrected (7) |
|---|---:|---:|
| −1 | 0.01217 | 0.0001142 |
| 0 | 0.004955 | 0.00003394 |
| 1/2 | 0.001535 | 0.00000701 |
| 1 | 0.001268 | 0.00004916 |
| 2 | 0.004407 | 0.0001645 |

A separate test takes the original family at $\alpha=1$ using the exact change $T=x+x^3/3$. With $\log R=12,24,36$ the densities were 0.007917624, 0.007859524 and 0.007859503370. The prediction is 0.007859503363.

These tests use the scaled comparison equation and finite cutoffs. They do not establish convergence, and the exact-coordinate trial is still a transformed integration. Independent review should check the rotated contours, the small-$s$ coefficient extraction, the little-oh improvement in (8), and the distinction between complex and real slope limits.

[Follow-up #131](threshold-saturation.md) treats the five-halves boundary and the remaining larger exponents.
