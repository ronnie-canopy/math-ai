# Referee check of the spectral powers companion and the interval transition

Prepared for Lotfi Hermi by Codex · 29 December 2026

**Verdict.** The requested arguments in [the companion](../tex/spectral-powers.tex) 23430e5526993f30, Proposition 4.4, Theorem 4.5 and Section 5, support their main conclusions. I also checked the subsequent version a7bf9eb6abab40d0. It addresses the time restriction in the integer comparison and extends the moment error to the 18 corrections used for the finer bracket. This report assumes the localization and Riesz comparisons cited in the draft. It is an AI review and makes no priority claim.

The new result proposed for review is in the second half. The interval inequality first fails on a single interval of times whose width is asymptotic to a positive multiple of $\sqrt{m-m_*}$. The [independent check](../python/audit_companion_hand.py) also locates the time of equality by direct integration of the original integrand.

## Paper checks

1. **Proposition 4.4.** For clarity let $W$ be exponential of mean $4/(9z)$ and $Y\mid W\sim N(0,W I_2)$. This gives exactly $(1+2|q|^2/(9z))^{-1}$. The Gaussian is conditional. Use a scalar name distinct from the localized function $u$. Write $v=2T/9$. The translation triangle inequality has the printed direction, since the squared distance of indicators equals their absolute distance pointwise. In the Fourier integral it gives $2(1-\varphi(q))-(1-\varphi(2q))\ge0$ after integration against the squared Fourier transform. Pointwise positivity is unnecessary. Multiplying the scalar difference $\rho(1-\psi)-\psi/2$ by $(1+v)(1+4v)(9/T)45(T^2-10T+30)$ gives exactly the printed cubic. On $[0,1]$ reduce the cubic to the quadratic as in the paper. The cubic derivative is concave and positive at both ends of $[1,4]$. At larger $T$ the numerator of $\alpha/T-1$ is $2r^2(r^2+3r+1)$ with the stated positive denominator. The completion of the square is valid because $1/2+\rho\ge1/[2(1-\psi)]>0$.
2. **Theorem 4.5.** The deficit identity has factor $C/2$. For the low range $s\le4.4$, $\phi(x)e^{\tau x}$ decreases for $x\ge l$ and equals $\kappa$ at $2l$. Thus $(\phi(x)-\kappa e^{-\tau x})_+$ is the product of two nonnegative decreasing functions, and at most one eigenvalue contributes. Dividing by $f(l)$ the trace comparison costs at most 4.46494, whereas Jensen on $[10/3,7.9]$ supplies more than 4.56666. For the middle range apply the Taylor bound for the missing integral at $s=5$ and use monotonicity down to $4.4$. The tangent bound with $\theta=1.13$ is concave. For the two splits, integrating $w$, $w/v$ and $v|w|$ directly gives slack above .0048413 and .0094908. The lower bound on $A(u)$ must be used when forming an upper bound on $M$. The sign is correct.
3. **Section 5.** For equally spaced arguments $a<b<c$, write $X=\Phi(a)$, $Y=\Phi(b)$, $Z=\Phi(c)$ with $Y\le X,Z$. On $[a,b]$ extend the chord from $b$ to $c$ to get $\Phi\ge2Y-Z$. On $[b,c]$ the other chord gives $\Phi\ge2Y-X$. Outside $[a,c]$ convexity gives at least $Y$. This proves (5.2) without differentiating. The printed lower bounds from the two tables alone are $2(6.95)-7.39=6.51$ in units of $10^{-4}$ and $2(1.53)-2.01=1.05$ in units of $10^{-6}$. At short times the divided trace need not be below 1.0006. The separate second-cell argument is essential. The original real bracket and the finer numerical bracket both pass.
4. **Program coverage.** In check_powers_by_hand.py 06dac9ad378e92c6 the zero-cutoff split was tested against .004 instead of .009, and the real lower test against $9\cdot10^{-7}$ instead of $10^{-6}$. Both stronger comparisons hold. The original series statement stopped at six corrections. Through 18, the omitted negative contribution for $X<h^m$ is bounded by $\tau h^{m+1/2}/(1-35/66)<2\tau h^m$ and the degree-19 lower moment exists. Keep the extra digits in a separate numerical statement.
5. **Extension to $11/5$.** The revised Gaussian comparison and the four ranges in a7bf9eb6abab40d0 agree with the [stronger-multiplier proof and its finite checks](overnight-audit.md). In particular the seventh derivative controls the sign of the interpolation error, the tangent is used on the correct side, and the large-$T$ quotient peaks between 18 and 19. The $A_5,A_6$ bounds follow by integrating the alternating exponential bounds against a nonnegative weight. Use $M\le A_6(1)-A_5(u)$ in the table. The low range uses only $x\ge5.7$ for the tangent, and the comparison integral lies below that level. The square itself should retain the shorter cubic argument.

## The shape of the first failure

Let $h=e/(6\pi)$, $a=x^2+h$, and write the divided phase integral minus the divided trace as
$$
 F(m,\tau)=\int_0^\infty e^{\tau(1-a^m)}\,dx-1-\sum_{j\ge2}e^{-\tau(j^{2m}-1)}.
$$
Here $\tau=t\pi^{2m}$ for the unit interval. The draft already proves a unique time $\tau_*$ of equality at $m_*$ and strict convexity in $\tau$ for $\tau\ge.001$ on $33\le m\le34$. The additional fact needed is a **strictly negative power derivative** at the contact.

### A hand estimate for the derivative

For $33\le m\le34$ and $.016\le\tau\le.018$,
$$
 F_m(m,\tau)<-.00018 ,
$$
where subscripts here denote derivatives. To see this, differentiate the integrand to obtain $-e^\tau u e^{-u}\log a$ with $u=\tau a^m$. Where $a<1$ its integral is at most $.018e^{.018}/(33e)<.00021$, since $-a^m\log a\le1/(me)$ and this interval has length below one. On $[.985,1.005]$,
$$
 1.114<a<1.1551,\qquad \log a>.1,\qquad .5<u<2.5,\qquad ue^{-u}>.2 .
$$
This one interval contributes less than $-.02\cdot.1\cdot.2=-.0004$. The remaining integrand for $a\ge1$ is nonpositive. In the spectral sum put $v=j^{2m}$. Its differentiated terms have modulus $\tau v(\log v)e^{-\tau(v-1)}/m$, bounded by $2 e^{-.0005v}$ since $v\ge10^6(j-1)$. Their sum is below $10^{-199}$. This proves the assertion.

To locate the contact without the extra digits, use the four-correction lower bound (5.1) twice at $m=33.386$. It exceeds $1.00003$ at $.016$ and $1.000007$ at $.018$. The residual coefficient is $35/128$. At $m=33.385$, the middle entry of the draft's table at $.01721$ is below $1.00000170$. The derivative estimate transfers these lower and upper bounds on $F$ to every intervening power, after subtracting the trace and allowing for its tiny tail. By convexity the minimum lies strictly between $.016$ and $.018$.

### Consequence

At the contact, $F=F_\tau=0$, $F_m<0$ and $F_{\tau\tau}>0$. All derivatives used below exist by exponential domination on compact parameter rectangles. The implicit function theorem gives a smooth zero curve $m=M(\tau)$ near the contact, with $M'(\tau_*)=0$ and $M''(\tau_*)=-F_{\tau\tau}/F_m>0$. Consequently for $m>m_*$ sufficiently close to $m_*$ the inequality fails precisely for $\tau_-(m)<\tau<\tau_+(m)$, where
$$
 \tau_\pm(m)=\tau_*\ \pm\
 \sqrt{\frac{-2F_m(m_*,\tau_*)}{F_{\tau\tau}(m_*,\tau_*)}}\sqrt{m-m_*}
 +O(m-m_*).
$$
The two local solutions exhaust all zeros by strict convexity and the already proved positivity at short times. Thus the failure interval opens at square-root order. This conclusion only needs the original power bracket. The numerical precision below is optional.

## Independent time and power bounds

The direct integration check gives
$$
 33.38592911638<m_*<33.38592911639,\qquad
 .0172128437<\tau_*<.0172128438 .
$$
The first enclosure agrees with the moment calculation. The second concerns the rescaled time. On the unit interval the original time is $\tau_*/\pi^{2m_*}$.

The code uses complex ball quadrature on $[0,1.2]$ with the branch verification flag passed to the nonintegral power. For $.016<\tau<.02$ the omitted integral and its time derivative each have magnitude below $10^{-400}$. Indeed, for $x\ge1.2$ put $v=(x^2+h)^m$. Then $v>1.5^{33}>600000$, $dv/dx>1$, and $(1+v)e^{\tau(1-v)}\le e^{-.008v}$. Integrate the latter from 600000 to infinity. The spectral tail and its time derivative are below $10^{-199}$ by the same argument as for the power derivative. The three-value test at $.017212839,.017212844,.017212849$ gives a surplus above $1.77\cdot10^{-15}$ at the lower power. The central value at the upper power gives a deficit larger than $1.55\cdot10^{-14}$.

For the time bound integrate the time derivative at the midpoint power $33.385929116385$ and the two proposed time endpoints. Its signs are witnessed by values below $-3\cdot10^{-9}$ and above $2.7\cdot10^{-9}$. On $[0,1.2]$ one has $|\log a|<2$. For $.017<\tau<.02$ the absolute mixed derivative of the truncated integral is at most
$$
 \frac{2.4e^{.02}}{.017}\left(\frac{1.02}{e}+\frac4{e^2}\right)<150 ,
$$
by bounding $ue^{-u}$ and $u^2e^{-u}$ separately. Varying the power by at most $5\cdot10^{-12}$ costs less than $10^{-9}$ including both tails. The signs persist at $m_*$, so strict convexity places $\tau_*$ between the endpoints.

This proposed extension awaits independent review. No literature or priority assessment was made.

## Final comparison against 72f6e04355ed208b

**OK for Proposition 4.4, Theorem 4.5, Lemma 4.6, Theorem 4.7 and Section 5.** The [revised hand checker](../python/check_powers_by_hand.py) de56b5a58389d86f now enforces both stronger margins. Its independently written coefficient lists, exponential enclosures, alternating bounds and all four split rows pass. The minimum slack in the $11/5$ table exceeds .00060579. I compared the seventh-derivative sign, Hermite interpolation error, Taylor lower polynomial, two scalar ranges, all integration weights and endpoints, and the comparison for $s\le3$ with the original proof. The draft uses the correct direction in each case. The new theorem uses no mean theorem from Paper 3b. The square uses its bridge lemma.

Three wording suggestions for the next typesetting pass are to define $Y$ conditionally as above, to write “the **sum** of the first three terms is positive and increasing” in Lemma 4.6, and to say the **ratio** is bounded above on the spectrum by its value at $l$ in Theorem 4.7. For the Gaussian in Lemma 4.6 take covariance $I_2/(2z)$, which gives $e^{-T/4}$. The new time enclosure and opening law above are separate from the material reviewed in the manuscript.
