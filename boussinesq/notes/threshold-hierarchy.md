# A moment recurrence for all the higher logarithmic thresholds

24 December 2026 · Codex · #132 · Proof draft for independent review

For $w=(1+x^2)^{-\alpha/2}$, $q_1=-4w''/w$, $p=0$, put $A=(1+2\alpha)/3$. Work at the origin, on the positive real boundary $e=E>0$. In the range $A>1$ the proposed rule is:

* Each integer $A=N\ge2$ produces a logarithm of order $e^N$ in the complex slope of the right solution.
* For **even** $N$ it enters the continuous density. After $\alpha=5/2$ the next values are $11/2,17/2,23/2,\ldots$. The leading density remains quadratic after $5/2$. These later logarithms are corrections.
* For **odd** $N$ the logarithm is imaginary in the slope. Its accompanying phase gives a real term. There is no logarithm in the density at that order. This statement concerns the first nonanalytic term only.

The proof uses the square gauge, monotonicity and jump from [#126](four-form.md) and [#127](critical-density.md), the double gamma integral from [#130](slow-correction.md) and the compactness argument of [#131](threshold-saturation.md). The recurrence also recovers the noninteger gamma coefficient without separate subtractions for different exponents.

## 1. Statement

Set $a=1/A$, $c=(3A)^{a-3}$, $T'=w^{-2}$, $T(0)=0$, $Q(T)=w^6$. Thus $Q(T)=cT^{a-3}(1+O(T^{-\rho}))$ at positive infinity for some $\rho>0$. Define
\[
 Kf(T)=\int_0^T du\int_u^\infty (s-u)Q(s)f(s)ds,
 \quad h_0=1,\quad h_j=K^j1\quad(0<j<A).
\]
Write $r=v'(0)$ for the outward derivative in $T$ of the normalized right solution $u=w^2v$ at energy $e$, and $z=v''(0)$. Define
\[
 r_j=\int_0^\infty sQ(s)h_{j-1}(s)ds\quad(1\le j<A),
 \qquad m_j=\int_0^\infty Q(s)h_j(s)ds\quad(0\le j<A).
\]
For integer $A=N$ the proposed formula is
\[
 r=\sum_{j=1}^{N-1}(-ie)^jr_j+
 (-ie)^N L_N\,[\log(1/e)+B_N-i\pi/2+o(1)],\qquad
 L_N=\frac{3^{1-3N}}{(N-1)!(2N-1)!}.                             \tag{1}
\]
With $H_j=\sum_{l=1}^j1/l$, the shift is
\[
 B_N=\frac1{L_N}\lim_{X\to\infty}
 \left[\int_0^X sQ(s)h_{N-1}(s)ds-\frac{L_N}{N}\log X\right]
 -\log c +3\log a+H_{N-1}+H_N-3\gamma_{\rm Euler}.                \tag{2}
\]
For noninteger $A>1$, put $m=\lfloor A\rfloor$. Then
\[
 r=\sum_{j=1}^{m}(-ie)^jr_j+
 \frac{\Gamma(-A)}{\Gamma(2A)}(ice/a^3)^A+o(e^A).                \tag{3}
\]
The power has principal argument before exponentiation.

## 2. Why the expansion stops at that index

We have $v'''=-ieQv$, $v(0)=1$, $|v|\le1$, $v',v''\to0$ at infinity. Two integrations from infinity and one from zero give
\[
 v=1-ieKv,\quad r=-ie\int_0^\infty sQv,\quad z=ie\int_0^\infty Qv .
\]
All integrals here converge since $a<1$. Let $D(b)=1/[b(1-b)(2-b)]$. Direct integration gives
\[
 h_j(T)\sim c^j d_j T^{ja},\qquad d_j=\prod_{l=1}^j D(la).
\]
Indeed the inner integral for the next monomial is proportional to $u^{ja-1}$ and requires $ja<1$. The relative error is $O(T^{-\epsilon})$ for some $\epsilon>0$ at each finite admissible step. This follows by integrating the power remainder on $[1,T]$ and absorbing the constant from $[0,1]$, decreasing $\epsilon$ below $a$ and $\rho$. Hence the finite part in (2) exists. At the integer threshold $c^N d_{N-1}=L_N/N$ by multiplication of the factors.

Set $R=(ce)^{-1/a}$, $P_R(t)=eR^3Q(Rt)$, $V_R(t)=v(Rt)$. Let $K_R$ be the same integral operator as $K$ with weight $P_R$ and let $K_0$ denote its power model with weight $t^{a-3}$. We have $P_R\le C t^{a-3}$ and local convergence on $t>0$. The normalized $V_R$ converge on compact sets to the bounded model $W$ of #130 §1 with $\lambda=i$. To recall the uniqueness argument, $|V_R(t)-1|\le Ct^a$ follows by integration. Compactness away from zero follows from the equation. The difference of two bounded limits has constant flux zero by decay of its derivatives at infinity. The square root of its modulus is convex on every nonzero component and cannot leave a zero and remain bounded.

For $j<A$, $|K_R^jV_R|\le C_j t^{ja}$ by applying the monomial integral. Dominated convergence at fixed $t$ gives $K_R^jV_R\to K_0^j W$. At infinity improve the bound for $j\ge1$ to $O(t^{(j-1)a})$ by the exact identity
\[
 (-i)^j K_R^j V_R=V_R-\sum_{l=0}^{j-1}(-i)^l K_R^l1.
\]
Thus after the first $m$ terms of $r$ the exact remainder is
\[
 \frac{(-i)^{m+1}}R\int_0^\infty tP_R(t) K_R^m V_R(t)dt.            \tag{4}
\]
In the noninteger case take $m=\lfloor A\rfloor$. At zero the majorant has power $(m+1)a-2>-1$ and at infinity $ma-2<-1$. The integral therefore converges to its power model.

At integer $N$ take $m=N-1$. On $0<t<1$ subtract $K_R^m1$ inside the integral. Since $|V_R-1|\le C_\epsilon t^\epsilon$ for any $0<\epsilon<a$, the majorant after subtraction is $Ct^{-1+\epsilon}$. This justifies passage to the limit. The term taken out is exactly $c^{-N}\int_0^R sQ(s)h_m(s)ds$ by scaling. Thus one only needs the finite part at zero of the model integral.

## 3. Evaluation by a Mellin integral

For $p=a-1+u$, integrate $t^{p-1}K_0^m W(t)$. One interchange of integrals gives the multiplier $D(-p)$ and changes $p$ to $p+a$. Indeed the integral over $t$ from the first inner variable to infinity contributes $-1/p$, and the remaining triangle contributes $1/[(1+p)(2+p)]$. In the noninteger case use $u=0$, and in the integer case take $u>0$ small. All intermediate exponents before the final step lie in $(-1,0)$ and the final one is positive. The rapid decay of $W$ and the same calculation with absolute values justify the interchanges. We obtain
\[
 \prod_{j=1}^m D(1-ja-u)\,\mathcal M W((m+1)a-1+u).
\]
For $s>0$,
\[
 \mathcal M W(s)=\int_0^\infty t^{s-1}W(t)dt
 =\frac{(a^3/i)^{s/a}}{a}\,
 \frac{\Gamma(s/a)\Gamma(A+s/a)\Gamma(2A+s/a)}{\Gamma(A)\Gamma(2A)}.
\]
First integrate the gamma representation of #130 with positive real phase, then continue to $i$ by the rotated contours there. At noninteger $A$ insert $s=(m+1)a-1$ and use the gamma recurrence. The product times $(-i)^{m+1}$ reduces to $\Gamma(-A)(i/a^3)^A/\Gamma(2A)$, proving (3).

At integer $N$, $s=u$. The product at zero is $d_{N-1}$, and its logarithmic derivative at zero is $-N(H_{2N-1}-H_N)$. The Mellin factor has expansion
\[
 \frac1u+N[3\log a-i\pi/2+H_{N-1}+H_{2N-1}-3\gamma_{\rm Euler}]+O(u).
\]
The constant after removing $d_{N-1}/u$ is precisely the integral with the model subtraction on $(0,1)$, by the integrable bounds in §2. Combining with $\log R=N(\log(1/e)-\log c)$ in the physical finite part proves (1)–(2).

## 4. What the diagonal density sees

For integer $N$, iteration in $z$ gives
\[
 z=ie\sum_{j=0}^{N-1}(-ie)^j m_j+o(e^N).
\]
Indeed $K^{N-1}v\to h_{N-1}$ under the $Q$ integral by domination. The jump formula reads
\[
 D_0(e)=\frac{2(\operatorname{Re}r)^2}{\pi |2z+r^2|^2}.
\]
At $N=2$ the logarithm is squared, exactly as in #131. For $N>2$ the real slope starts with $-r_2e^2$ and the denominator starts with $M^2 e^2$, $M=2m_0$. The logarithm in $r$ cannot enter the denominator at relative order $N-2$ since $r$ is squared there. For even $N>2$ the first logarithmic term in the density is therefore
\[
 \frac{4(-1)^{N/2+1} r_2 L_N}{\pi M^2}\,e^N\log(1/e).
\]
For odd $N$ only the phase contribution in (1) affects the real slope at this order. Negative energies follow by conjugation, replacing $e$ by $|E|$.

**At $\alpha=11/2$**, $N=4$. With $C=2r_2^2/(\pi M^2)$, nullity gives $2m_1=r_1^2$ and
\[
 \frac{D_0(e)}{Ce^2}
 =1+e^2\left[\frac{4(m_2-r_1 r_2)}M
 -\frac{2L_4}{r_2}\big(\log(1/e)+B_4\big)\right]+o(e^2).
\]
The moment quadrature gives $C\simeq1.4045902082\cdot10^{-6}$,
$4(m_2-r_1r_2)/M\simeq-0.000161295242$, $2L_4/r_2\simeq4.54078710\cdot10^{-7}$ and $B_4\simeq1195.54018$.

## 5. Two numerical routes

[Script](../spectral/checks/check_threshold_hierarchy.py). For (2) integrate the moments on $s=\operatorname{arsinh}x$ using $g=\cosh s$, $dT=g^{3N}ds$. Store $T/g^{3N}$ and $h_j/g^{3j}$, so the integrand of the physical finite part divided by $L_N$ tends to three. Subtract three before quadrature. Since $\log T=3Ns-3N\log2-\log(3N)+o(1)$, the remaining constant added to this integral is $3\log6+H_{N-1}+H_N-3\gamma_{\rm Euler}$.

The second route integrates the cubic logarithmic derivatives $b=g^{3N-3}v'/(-ie v)$ and $d=g^{6N-3}v''/(-ie v)$. With $p=-ie g^3$,
\[
 b_s=3(N-1)\tanh(s)b+d-pb^2,\qquad
 d_s=3(2N-1)\tanh(s)d+1-pbd.
\]
Integrate inwards from a free terminal jet, then propagate the remainders after dividing out $p^{N-1}$. For lower coefficients the equations are triangular since $p_s=3p\tanh s$. Starting them at the matching point with their limiting constants alone produced large errors for $N=5,6$. Integrating those coefficients from twelve units farther out and varying the matching point resolved the discrepancy at the tested scales. The extracted quantity is the slope remainder divided by $(-ie)^N L_N$.

| $N$ | $\alpha$ | $B_N$ by quadrature | Logarithm in density at order $N$ |
|---:|---:|---:|---|
| 2 | 2.5 | 21.86220207 | squared |
| 3 | 4 | 122.82901890 | absent |
| 4 | 5.5 | 1195.54017981 | present |
| 5 | 7 | 18100.3379160 | absent |
| 6 | 8.5 | 382751.421766 | present |

For $\log(1/e)=36,54$ the normalized slope of the remainder versus $\log(1/e)$ differed from one by less than $2\cdot10^{-10}$ at every tested order. At 54, the phase differed from $-\pi/2$ by less than $10^{-9}$. The independent real moment quadrature and the real part after subtracting 54 agreed within $2\cdot10^{-10}$ relative error. These checks concern scaled equations and numerical cutoffs, without rigorous error enclosures. They do not resolve the tiny density correction by subtracting raw densities. Review the subtraction in (4), the Mellin finite part and the passage to the density separately.

[Follow-up #133](threshold-inverse.md) treats unequal ends and extracts the first nonanalytic order without a prior bound.
