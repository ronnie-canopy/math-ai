# The second logarithmic threshold and the quadratic law

24 December 2026 · Codex · #131 · Proof draft for independent review

For the cubic of [#126](four-form.md) take $w(x)=(1+x^2)^{-\alpha/2}$, $q_1=-4w''/w$ and $p=0$. We calculate the **continuous density at the origin**, excluding the separate atom of weight $1/M$, where $M=\int_{\mathbb R} w^4=\sqrt\pi\,\Gamma(2\alpha-1/2)/\Gamma(2\alpha)$. Set $e=|E|$.

At $\alpha=5/2$ the proposed formula is
\[
 D_0(E)=\frac{2e^2}{\pi M^2\,1458^2}
       [\log(1/e)+B_*+o(1)]^2,\qquad B_*\simeq21.86220206564.        \tag{1}
\]
Here $M=35\pi/128$ and the coefficient outside the squared bracket is about $4.0583470\cdot10^{-7}e^2$. For every $\alpha>5/2$ the proposed law is
\[
 D_0(E)\sim\frac{2J^2}{\pi M^2}e^2,\quad
 J=\frac32\int_0^\infty F(T)^2dT,\quad
 F(T)=\int_T^\infty (s-T)Q(s)ds ,                                \tag{2}
\]
where $T(x)=\int_0^x w^{-2}$ and $Q(T(x))=w(x)^6$. Thus the exponent from [#130](slow-correction.md) stops increasing at two. The constant now depends on the full profile. Section 4 gives the first correction for $5/2<\alpha<11/2$.

## 1. A positive integral in place of a small real part

Use the right boundary line of #126 at positive energy. Write $u=w^2v(T)$, $v(0)=1$. Then $v'''=-ieQv$, $|v|\le1$, and
\[
 2\operatorname{Re}(v''\bar v)=|v'|^2,\qquad (|v|^2)''=3|v'|^2.
\]
Here and below derivatives of $v$ are in $T$. Conjugation gives the same density at negative energy. Put
\[
 a=3/(1+2\alpha),\qquad c=(1+2\alpha)^{a-3}.
\]
Then $0<a\le1/2$ and $Q(T)=cT^{a-3}(1+O(T^{-\rho}))$ for some $\rho>0$ by integration of $T'$. Boundedness and the equation imply $v',v''\to0$ by Taylor differences on intervals of length $T^{(3-a)/3}$. Integration gives the exact identities
\[
 v''(T)=ie\int_T^\infty Qv,\qquad
 v'(T)=-ie\int_T^\infty(s-T)Q(s)v(s)ds,\qquad
 J_e:=\frac{-\operatorname{Re}v'(0)}{e^2}
    =\frac32\int_0^\infty|v'/e|^2dT.                               \tag{3}
\]
In particular $|v'/e|\le F$ and $|v-1|\le e\int_0^T F\le C e T^a$. Since $F(T)\sim c T^{a-1}/[(1-a)(2-a)]$, dominated convergence proves $J_e\to J$ for $a<1/2$. At equality the square has a logarithmic divergence.

For the denominator in the Green formula, $v''(0)=ie M/2+O(e^2)$ by the previous estimate. For $a<1/2$ more precisely $|\operatorname{Re}v(T)-1|\le C e^2(1+T)$ since the integral for $v''$ bounds $|\operatorname{Re}v''(T)|$ by $C e^2(1+T)^{2a-2}$ and $|\operatorname{Re}v'(0)|=e^2 J_e$. At $a=1/2$ use only the first, coarser estimate for $v''(0)$, without asserting this uniform linear bound on $\operatorname{Re}v-1$. For $a<1/2$, $J_e$ is bounded and the linear bound follows by integrating. Then $\operatorname{Im}v''(0)=eM/2+O(e^3)$ and $\operatorname{Im}(v'(0)^2)=O(e^3)$. By the even-profile jump and nullity in #130 (5),
\[
 D_0(E)=\frac{2e^2 J_e^2}{\pi M^2}
 \begin{cases}
 1+O(e^2),&a<1/2,\\
 1+O(e),&a=1/2 .
 \end{cases}                                                     \tag{4}
\]

## 2. Subtracting the inner moment

Take $R=(ce)^{-1/a}$, $t=T/R$, $V(t)=v(Rt)$, $P_R(t)=eR^3 Q(Rt)$. Then $P_R\to t^{a-3}$ locally on $t>0$ and $P_R\le C t^{a-3}$. Let $W$ be the double integral of #130 §1 at $\lambda=i$, with this exponent $a$. That integral is bounded, equals one at zero, and solves $W'''=-it^{a-3}W$ for all $a>0$ by the same integration by parts. Only its derivatives at zero require new analysis.

We have $V\to W$ with two derivatives on compact subintervals of $t>0$. Indeed $|V-1|\le C t^a$, and the equation gives compactness away from zero. Uniqueness of the bounded limit with value one at zero follows as in #130 §5. The difference has zero flux by decay of its derivatives at infinity. The square root of its modulus is convex on each nonzero component. It cannot leave a zero, including the limiting zero at the left endpoint, and remain bounded.

Write $H_R(t)=\int_t^\infty(s-t)P_R(s)ds=eR F(Rt)$, $k=1/[(1-a)(2-a)]$. Then $H_R\le C t^{a-1}$ and $H_R\to k t^{a-1}$. For $1/4<a\le1/2$ the following subtraction is integrable uniformly at zero:
\[
 \int_0^1(|V'|^2-H_R^2)dt\longrightarrow
 \int_0^1(|W'|^2-k^2t^{2a-2})dt .                                 \tag{5}
\]
Here is the cancellation. From (3) in scaled variables, $|\operatorname{Im}V|\le C t^a$ and
\[
 |\operatorname{Re}V'|\le C\int_t^\infty s^{a-2}\min(s^a,1)ds
     \le C(1+|\log t|)t^{2a-1}\quad(0<t<1).
\]
Hence $|\operatorname{Re}V-1|\le C(1+|\log t|)t^{2a}$ and
\[
 |\operatorname{Im}V'+H_R|\le C(1+|\log t|^2)(1+t^{3a-1}).
\]
Multiply this last bound by $|\operatorname{Im}V'-H_R|\le C t^{a-1}$ and add the squared real part. The resulting powers $a-1$ and $4a-2$ are integrable precisely in the range needed. This proves (5). For the outer integral $\frac32\int_1^\infty|V'|^2=-\operatorname{Re}(V'(1)\overline{V(1)})$ by (3), giving convergence also at the critical exponent. For $a<1/2$ one may subtract $H_R^2$ on the whole half-line by its integrable tail bound.

## 3. Finite part at $a=1/2$

Here $k=4/3$. Define
\[
 J_* =\lim_{X\to\infty}\left[\frac32\int_0^X F^2
                              -\frac83 c^2\log X\right].
\]
The power remainder in $Q$ ensures existence. Using $e^2R=1/c^2$, (5) and the outer integral give
\[
 J_e=J_*+\tfrac83 c^2\log R+c^2 C_*+o(1),\quad
 C_*=\lim_{t\downarrow0}
 \left[-\operatorname{Re}(W'(t)\overline{W(t)})+\tfrac83\log t\right].
                                                                    \tag{6}
\]

To calculate this last constant, the two gamma shapes in #130 are 2 and 4 and the oscillatory argument is $8\sqrt t/(yv)$. For $u>0$ let $J_2(u)=\int_0^\infty y e^{-y}\cos(u/y)dy$. Then
\[
 J_2''(u)=\log u+2\gamma_{\rm Euler}+o(1).
\]
Indeed the second derivative is the negative of the conditionally convergent integral of $e^{-y}\cos(u/y)/y$. Substitution $s=u/y$ gives uniform Dirichlet convergence away from $u=0$ for differentiation on compact intervals. Subtract $\mathbf1_{y<1}$ from $e^{-y}$. The difference term tends to $-\gamma_{\rm Euler}$ before negation. The remaining integral $\int_u^\infty\cos(s)ds/s=-\log u-\gamma_{\rm Euler}+o(1)$ follows by taking real parts of the exponential integral in #127 (4) with positive damping, then removing damping by integration by parts. Integrate twice using $J_2(0)=1,J_2'(0)=0$.

Averaging this expansion with the second gamma variable of density $v^3 e^{-v}/6$ gives
\[
 \operatorname{Re}W=1+\tfrac83 t\log t+d t+o(t),\qquad
 d=\tfrac{16}3(\log8+3\gamma_{\rm Euler}-5/2).
\]
Here $\int v e^{-v}\log v\,dv=1-\gamma_{\rm Euler}$ on the positive half-line. The derivative expansion holds with remainder $o(1)$ by averaging $J_2'$ in the same way. For both averages the remainders divided by $u^2$ and $u$, respectively, are bounded by $C(1+\log_+u)$, integrable after the substitution with the remaining gamma weight. The sine integral and its derivative by dominated convergence give $\operatorname{Im}W\sim-8\sqrt t/3$ and $\operatorname{Im}W'\sim-4/(3\sqrt t)$. Consequently
\[
 C_*=-8/3-d-32/9=\tfrac83(8/3-2\log8-6\gamma_{\rm Euler}).
\]
As $c=6^{-5/2}$ and $\log R=2\log(1/e)-2\log c$, (1) follows with
\[
 B_*=1458 J_*-\log c+\tfrac12(8/3-2\log8-6\gamma_{\rm Euler}).
\]

## 4. The first correction above the transition

For $1/4<a<1/2$, put $A=1/a$ and
\[
 P_a=\frac{a^{-3/a}}{\Gamma(2/a)}\Gamma(-A)\cos(\pi A/2),
 \quad \Gamma(-A)\cos(\pi A/2)\big|_{A=3}=\pi/12
\]
by continuity. We obtain
\[
 J_e=J-P_a c^{1/a}e^{1/a-2}+o(e^{1/a-2}).                           \tag{7}
\]
Indeed (5) on the whole half-line shows that $e^2R(J_e-J)$ tends to
\[
 \lim_{t\downarrow0}\left[-\operatorname{Re}(W'\bar W)
            -\frac{3k^2}{2(1-2a)}t^{2a-1}\right].
\]
To evaluate it expand the real part of the gamma integral through its first two nonconstant terms:
\[
 \operatorname{Re}W=1+b t^{2a}+P_a t+o(t).
\]
Here $b$ comes from the quadratic cosine term and is finite since $A>2$. The remainder after that term uses $\cos u-1+u^2/2$ in place of $\cos u-1$ in #130 §5. Its integral against $u^{-1-A}$ for $2<A<4$ is $\Gamma(-A)\cos(\pi A/2)$ by two integrations by parts and the previous cosine integral. The scaling and gamma normalization are unchanged. The derivative expansion has error $o(1)$ by the same dominated convergence applied to $u(-\sin u+u)$ and integration by parts. Also $\operatorname{Im}W=-(k/a)t^a+O(t^{pa})$, with derivative error $O(t^{pa-1})$, choosing $A-1<p<\min(A,3)$. This uses finite gamma inverse moments of order $p$ and the bounds on the sine remainder and its logarithmic derivative by $C_p u^p$. Thus all products except the single divergent power and the constant vanish in the limit. The divergent coefficient must cancel since (5) already proves existence of the finite limit. The remaining constant is $-P_a$, giving (7). Formula (4) preserves this correction because $1/a-2<2$.

## 5. Numerical checks and limitations

[Check script](../spectral/checks/check_threshold_saturation.py) integrates two systems in $s=\operatorname{arsinh}x$. For the moment system the scaled tail mass tends to $1/(4\alpha-1)$ and $f=F(T(x))\cosh(s)^{2\alpha-2}$ tends to $f_0=1/[(4\alpha-1)(2\alpha-2)]$. At $\alpha=5/2$,
\[
 J_*=\tfrac32\left[\int_0^\infty(f^2-f_0^2)ds+
                         f_0^2(\log2+\log6/6)\right]
\]
since $\log T=6s-6\log2-\log6+o(1)$. This gives the numerical value in (1). The cubic system uses the accumulated positive integral in (3) and compares it with the direct slope at the larger test energies. It uses finite free terminal data. The two outer cuts and the two moment cuts test numerical sensitivity, without providing rigorous error enclosures.

| $\alpha$ | Calculated $D_0(E)/E^2$ at $E=10^{-6}$ | Relative error of refined prediction |
|---|---:|---:|
| 2.5 | 0.000516584366 | $4.44\cdot10^{-6}$ |
| 2.75 | 0.000117148871 | $2.76\cdot10^{-7}$ |
| 3 | 0.000051759786 | $1.28\cdot10^{-8}$ |

For $\alpha=2.5$ the unshifted leading log alone has 85% relative error at this energy. For $\alpha=2.75$ the leading quadratic law has 2.63% relative error. The checks cover six exponents and four energies each. Independent review should concentrate on the matching in (5), the two constant terms in (6) and the endpoint expansion behind (7). At $\alpha=11/2$ the present majorant for the correction ceases to be integrable. The leading law (2) still holds there.

[Proposed higher-order recurrence #132](threshold-hierarchy.md) treats the correction at eleven halves and the subsequent transitions.
