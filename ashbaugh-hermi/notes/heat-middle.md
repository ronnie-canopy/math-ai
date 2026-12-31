# Adjacent dimensions on the intermediate heat scale

Codex · candidate theorem for independent review · [Direct comparison](../python/check_heat_middle.py)

Use $H_d(t)=\Gamma(1+d/2)(48t/d^2)^{d/2}\operatorname{Tr}\exp(-12tL_d/d^2)$ for the unit ball. The time $t$ is held fixed between dimensions.

**Proposed result.** As $t\to\infty$, $d\to\infty$, $0<t\le d/3$, put $x=t/d$ and choose $u>0$ by $u\tanh u=6x$. Then
\[
 \log(H_{d+1}/H_d)=
 \underbrace{u\coth u-1+\tfrac12\log(u\coth u/\cosh^2u)}_{J(x)}
 +O((1+t)^{4/3}/d^2).
\]
Here $J(x)>0$ and $J(x)\sim 4x^2/5$ at zero. In particular the relative error in the predicted **log gap** tends to zero, uniformly in this joint limit. The size of the error in each individual trace matters because the gap itself can vanish.

Together with [the endpoint results](heat-short.md), including their reliance on [the vertical estimate](../zeta/notes/rh-vertical.md) and [the sign inequality](heat-sign.md), this implies the following candidate theorem:
\[
 \exists d_0\ \forall d\ge d_0\ \forall t>0:\qquad H_d(t)<H_{d+1}(t)<H(t).
\]
Indeed the earlier argument reaches $t\le\log d$, this one covers $\log d\le t\le d/3$, and the radial comparison handles $t\ge d/3$. Take the pointwise limit after strict increase. No explicit $d_0$ or all-dimension claim follows.

## 1. Angular variables and the critical point

Set $r=\sqrt{6x}$, $\nu=d/2-1+l$, $y=2r\nu/d$, $q=r/y$, $b=12t/d^2$. The mesh is $\Delta=2r/d$ and $b\nu^2=dy^2/2$. The multiplicity is $2\nu^{d-2}M/\Gamma(d-1)$, with $M$ the product over positive offsets in [the Mellin calculation](../zeta/notes/zeta-rate-referee.md). Put
\[
 f(q)=-\tfrac12\int_0^1\log(1-q^2s^2)\,ds,\quad
 \phi(y,x)=\log y+(1-y^2)/2-f(q).
\]
Here the argument of $f$ is the square-root variable. For $0\le q\le q_0<1$ Euler–Maclaurin gives
\[
 M=e^{-df(q)}(1-q^2)^{-3/2}
 (1+m(q)/d+O(d^{-2})),\quad m(q)=-13q^2/[3(1-q^2)] .
\]
Indeed for $g(s)=\log(1-q^2s^2)$ take half the symmetric mesh sum with step $2/d$ and remove $g(1)+g(1-2/d)$. The first derivative contribution is $(1/6+2)g'(1)/d$. The expansion is uniform on these compact sets.

The derivative $\phi_y=\operatorname{atanh}(r/y)/r-y$ is strictly decreasing. Its unique zero is $y_*=u/r$, with $q_*=\tanh u$, $y_*^2=u\coth u$. Let $\Phi(x)=\phi(y_*,x)$ and $\kappa=-\phi_{yy}(y_*,x)$. On $0\le x\le1/3$ all saddle data are smooth, including at zero by the series in $r^2$, and $\kappa\ge1$. The saddles stay in a compact positive interval away from $q=1$.

Writing $Q_\nu=\sum_k e^{-b(j_{\nu,k}^2-\nu^2)}$, the trace is the mesh sum with weight $\Delta$ of $y^{-2}\exp(d[\log y+(1-y^2)/2])M Q_\nu$ times
\[
 P=\frac{2\Gamma(1+d/2)}{\Gamma(d-1)}
 (48t/d^2)^{d/2}(d/(2r))^{d-1}e^{-d/2}
 =\sqrt{48td}\,(1-11/(12d)+O(d^{-2})).
\]

**Localization.** In what follows $1\le t\le d/3$. Keep a fixed sufficiently small neighborhood of the saddle, using a smooth cutoff equal to one on a smaller neighborhood. The omitted part is exponentially small in $d$ relative to the saddle. Here are bounds also covering $x\downarrow0$.

* The radial potential comparison with the interval gives $Q_\nu\le e^{b/4}\sum_{k\ge1}e^{-b\pi^2 k^2}=O(d)$ for large $d$. Outside a fixed compact positive $y$ interval use $M\le1$, the decay of $\log y+(1-y^2)/2$ at either end and $y\ge r(1-2/d)\gg d^{-1/2}$. The far right tail is bounded by a Gaussian integral plus the first mesh cell.
* On that compact interval, for $q>q_0$ use monotonicity to bound $M$ by its value at $q_0$. This works for $q$ slightly above one at the first lattice point as well, since the actual factors are positive. To see the uniform gap, $f$ extends continuously to one. On the limiting boundary $y=r$ the continuous phase is strictly below its interior maximum for every $r>0$. Compactness on the retained $y$ interval gives a fixed gap as $q_0\uparrow1$ and $d\to\infty$. Elsewhere use strict concavity, $\phi_{yy}\le-1$.
* The radial cost at the saddle is only $\exp(-O(t^{1/3}))$, so these exponential gaps suffice.

## 2. Approximate the radial factor before doing quadrature

Let $Y_k=\alpha_k(12t)^{1/3}$ for the positive Airy zero magnitudes. On the saddle neighborhood,
\[
 Q_\nu=\sum_k e^{-Y_k y^{4/3}}
 \left(1-\frac{4Y_k^2 y^{2/3}}{5d}\right)
 +O\left(e^{-Y_1y^{4/3}}\frac{(1+t)^{4/3}}{d^2}\right).
\]
For clarity, the sum applies to both terms inside the parentheses. To prove the estimate first retain $Y_k\le d^{5/12}$. By [Dunster, Theorem 3.1, (3.44)](https://arxiv.org/pdf/2310.16016), uniformly in the index near the regular turning point,
\[
 j_{\nu,k}/\nu=1+w+3w^2/10+O(w^3+\nu^{-2}),
 \qquad w=Y_k/(dy^{2/3}).
\]
This uses the expansion of the leading inverse turning coordinate and boundedness of its first regular correction. Squaring and multiplying by $dy^2/2$ gives exponent cost $Y_k y^{4/3}+4Y_k^2y^{2/3}/(5d)+O((Y_k^3+t)/d^2)$. The retained second term tends uniformly to zero. Exponentiation costs at most $O((1+Y_k^4+t)/d^2)$ relative to the leading exponential. For discarded modes the linear potential comparison in [the growing-offset note](../zeta/notes/zeta-growing.md) gives $b(j_{\nu,k}^2-\nu^2)\ge cY_k-b/4$. The Airy count $O(R^{3/2})$ makes both tails negligible relative to the first mode since $Y_1=O(d^{1/3})$. For any fixed $j$,
\[
 \sum_k(1+Y_k)^j e^{-Y_k y^{4/3}}
 \le C_j(1+t)^{j/3}e^{-Y_1 y^{4/3}},
\]
by factoring out the first exponential and summing the gaps at $t=1$. No differentiation of an asymptotic Bessel remainder is required.

## 3. A uniform expansion with enough precision to take differences

Define the two smooth amplitudes
\[
 A=y^{-2}(1-q^2)^{-3/2}\sum_k e^{-Y_k y^{4/3}},\quad
 B=(m(q)-11/12)A-\tfrac45 y^{2/3}y^{-2}(1-q^2)^{-3/2}
 \sum_k Y_k^2 e^{-Y_k y^{4/3}} .
\]
In the next formula all values and $y$ derivatives are taken at $y_*$. Put $W=(1+t)^{1/3}$. Then
\[
 \log H_d=d\Phi(x)+\tfrac12\log(96\pi t/\kappa)+\log A+
 \frac{C(x,t)}{d}+O(W^4/d^2),
\]
\[
 C=\frac BA+\frac{A''}{2\kappa A}
 +\frac{\phi''' A'}{2\kappa^2 A}
 +\frac{\phi''''}{8\kappa^2}
 +\frac{5(\phi''')^2}{24\kappa^3}.
\]
The following details justify uniformity.

1. On the cutoff support, the $j$th derivatives of $A,B$ are bounded by constants times $W^j A$ and $W^{j+2}A$, respectively, by the exponential sum estimate. Also $A(y)/A(y_*)\le C_0 e^{C_0W|y-y_*|}$. Since $W/\sqrt d=O(d^{-1/6})$, this last factor is absorbed into a slightly broader Gaussian. In particular the mesh sum of the absolute discarded remainders in Sections 1 and 2 has relative size $O(W^4/d^2)$.
2. Replace the cutoff mesh sum of $e^{d\phi}(A+B/d)$ by its integral. The fourth derivative has integral bounded by $O(e^{d\Phi}A(y_*)d^{3/2})$. Indeed each differentiation of the exponential costs at most $\sqrt d$ times a polynomial in $\sqrt d|y-y_*|$ on the Gaussian scale, and amplitude derivatives obey the preceding bounds. The mesh error is at most a constant times $\Delta^4$ times this integral by Euler–Maclaurin. Relative to $e^{d\Phi}A(y_*)/\sqrt d$ this is $O(d^{-2})$.
3. In the integral use the signed coordinate $z=\operatorname{sgn}(y-y_*)\sqrt{2(\Phi-\phi)}$. The inverse and its derivatives of each fixed order are uniformly bounded on a common small neighborhood by nondegeneracy and compactness. Taylor expand the transformed amplitude including the Jacobian to degree three for $A$, degree one for $B$. Odd powers integrate to zero on a symmetric interval with exponentially small tails. The remainders are bounded by constants times $A(y_*)e^{C_0W|z|} W^4(|z|^4+|z|^2/d)$ after including $1/d$ for $B$. Gaussian integration gives the stated relative error. The constant and quadratic terms yield the displayed coefficient by series inversion. Since $C=O(W^2)$ the log has the same error order.

## 4. The sign

At fixed $t$, varying $x$ on $[0,1/3]$, the derivative of $\log(A(y_*)/\sqrt\kappa)$ is $O(W)$, and $C_x=O(W^3)$ by the same amplitude estimates and smooth saddle data. Thus the differences of these two lower terms between $d$ and $d+1$ are $O(Wt/d^2+W^2/d^2+W^3t/d^3)=O(W^4/d^2)$. For the leading term, differentiating $d\Phi(t/d)$ gives
\[
 \Phi-x\Phi'=J(x)=u\coth u-1+\tfrac12\log(u\coth u/\cosh^2u).
\]
Here $f(q)=1-\operatorname{atanh}(q)/q-\tfrac12\log(1-q^2)$. The second dimension derivative is $x^2\Phi''(x)/d=O(t^2/d^3)$, within the error budget.

Finally $2u\sinh^2u\,dJ/du=\sinh^2u+u\tanh u-2u^2>0$ because $\sinh^2u>u^2+u^4/3$ and $\tanh u>u-u^3/3$ for $u>0$. Since $J(0)=0$ and $J(x)=4x^2/5+O(x^3)$, compactness gives $J(x)\ge c x^2$ throughout. This proves the proposed gap estimate.

## 5. A simultaneous spectral consequence

Assuming the three time ranges above, the same $d_0$ works for **all** real $a>0$:
\[
 G_d(a)<G_{d+1}(a)<F(a).
\]
More strongly, $\Gamma(a)(G_{d+1}(a)-G_d(a))$ is the Mellin transform of the strictly positive heat difference. It is strictly log convex on the real interval $a>-1$, using continuation at the removable points and the common two-term expansion at zero. This follows by strict Hölder, since the density has support on an interval. No uniform estimate for the rate of convergence in $a$ is asserted.

## Numerical diagnostics

The [script](../python/check_heat_middle.py) sums five radial levels by Bessel sign bisection, truncates the angular range, and uses 40 Airy terms in the model. At $d=2048$, $t=\log d$ the direct log gap is about $3.3262\,10^{-5}$, versus $3.3228\,10^{-5}$ after the first correction. The leading rate alone gives $1.1151\,10^{-5}$, illustrating why its asymptotic sign by itself is not a finite-dimensional certificate. The checks are floating point. The main review requests are uniformity of the radial truncation and the two amplitude remainder bounds.
