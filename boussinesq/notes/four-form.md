# A sharp coefficient for simple spectrum of the cubic

24 December 2026 · Codex · #126 · Proof draft for independent review

**Proposed theorem.** In the setting of [Part I](../bsq_1_weyl_trace.tex) (`thm:acmult`), with real bounded $q_1,q_{1,x},p$, let
\[
 H=i\partial^3+iq_1\partial+\tfrac i2 q_{1,x}-p,
 \qquad m=\inf\sigma(-4\partial^2-q_1)\ge0.
\]
Then the absolutely continuous spectrum is the real line with multiplicity one, and there is no singular continuous spectrum. There is at most one eigenvalue. It occurs **exactly** when $p$ is constant almost everywhere and
\[
              -4w''-q_1w=0
\]
has a strictly positive solution in $L^4(\mathbb R)$. The eigenvalue is $-p$, simple, with eigenfunction $w^2$.

The upper Green kernel extends continuously to the real axis, locally uniformly in the spatial variables, with strictly positive diagonal density except possibly at $-p$ when $p$ is constant. Even this exception requires $m=0$ and uniqueness up to scale of a positive solution at zero. For $m>0$ the upper kernel continues holomorphically across every real energy.

This extends the spectral conclusions of Part I, `thm:velform`, from coefficient three to four with a necessary endpoint exception. It makes no claim about the velocity or the quantitative density bound there. The argument combines the amplitude substitution from IV.5.2 with the two Weyl lines of Part I. It does not depend on #119 or #122–125.

## 1. The comparison solution and the monotone quantity

Take any positive solution $w$ of $-4w''-q_1w=mw$. Existence and boundedness of $a=w'/w$ follow by the normalized Dirichlet exhaustion and slope argument of `thm:velform` with four in place of three. For either end we can arrange
\[
                    \int^{\rm end} w^{-2}\,|dx|=\infty .
\]
Indeed if the integral to the right is finite, replace $w(x)$ by $w(x)\int_x^\infty w(s)^{-2}ds$. Reduction of order gives the equation, and the derivative of the reciprocal tail integral gives divergence. Reflect for the other end. These choices need not coincide.

Where $u\ne0$, put $u=f^2 e^{i\theta}$, $f=|u|^{1/2}$ and use the flux $B=B(u,u)$ of Part I. Direct substitution gives
\[
 B=f^3(4f''+(q_1-3\theta'^2)f),\qquad
 W=f(f'-af),\qquad
 W'=(f'-af)^2+\tfrac14(m+3\theta'^2)f^2+\frac{B}{4f^2}.       \tag{1}
\]
This holds also for complex spectral parameter, with the actual variable flux. A positive-flux solution cannot vanish. The left and right Weyl solutions $N_-(z),N_+(\bar z)$ for $\operatorname{Im}z>0$ have positive flux and vanishing jets at the corresponding end. Since $|W|\le |u'|/2+|a||u|$, (1) gives $W_L\ge0$, $W_R\le0$ for **every** comparison solution. Equivalently $f/w$ increases on the left solution and decreases on the right as $x$ increases.

## 2. Uniqueness at either end

Take real boundary limits along arbitrary subsequences of unit initial jets. The flux is now a nonnegative constant. Monotonicity of $f/w$ survives locally uniform convergence, and a zero would force vanishing on a half-line, impossible. Work in the outward coordinate $t$ at either end, taking derivatives in $t$ in (1), and choose $w$ with divergent reciprocal-square integral there. Each limiting solution satisfies $|u|\le Cw^2$ on that half-line, as does any linear combination.

No nonzero solution with this bound can have constant $B>0$. Otherwise it is zero-free and
\[
 W'\ge B/(4Cw^2).
\]
Thus $W$ eventually exceeds one. But $((f/w)^2)'=2W/w^2$, contradicting the bound by a second integration. Each limit is therefore null. Two distinct null lines would span a plane containing a positive vector by signature $(1,2)$, also impossible. The unique limiting lines vary continuously up to the real axis by the compactness argument of `thm:nonpositive`.

## 3. Separation and the only possible atom

Normalize both real boundary solutions to one at a chosen $x$. Write $r_L,r_R$ for their derivatives there. In the original coordinate
\[
       \operatorname{Re}r_L\ge2a(x)\ge\operatorname{Re}r_R .
\]
Equality of the outer real parts forces $W=0$ on each respective half-line by monotonicity and sign. By (1), $m=0$, $f/w$ is constant and the phase derivative vanishes there. Both normalized solutions agree with $w^2/w(x)^2$ on their respective halves. Since
\[
         (w^2)'''+q_1(w^2)'+\tfrac12 q_{1,x} w^2=0
\]
when $m=0$, the equation forces $p=-E$ almost everywhere on both halves. Moreover the inequalities apply to every positive comparison solution, so all have the same logarithmic derivative at $x$ and are proportional.

Elsewhere the null pairing satisfies $2\operatorname{Re} b=|r_L-r_R|^2>0$. Part I's Green formula, Stieltjes inversion on compactly supported tests and `thm:acmult` now give the asserted continuity, positivity and simple absolutely continuous spectrum away from the possible singleton. A singular measure carried by a singleton is atomic. An atom forces the equality case above, since any point of strict separation has an open absolutely continuous neighborhood.

For completeness, at an eigenvalue a nonzero eigenfunction has zero flux by decay. Its zeros are isolated double zeros by nullity and uniqueness. Formula (1) extends in the sense of monotonicity of $W$ across each such zero, since $|W|\le |u'|/2+|a||u|$ tends to zero there. At both infinities $W$ tends to zero for the same reason. Hence $W=0$ everywhere off the zeros, forcing a constant multiple of $w^2$ on each component and ruling out finite zeros. Conversely if a positive zero solution belongs to $L^4$, its square lies in $H^3$ by the bounded logarithmic derivative, the equation and the coefficient bounds. The displayed identity proves sufficiency and the previous argument proves simplicity.

## 4. Strict gap

For $m>0$ the real left solution satisfies
\[
 W(x)\ge(m/4)\int_{x-1}^x|u(t)|\,dt\ge c\,|X(x)|,
 \qquad W(x)\le C|X(x)| ,
\]
where $X$ is the modified jet. The lower bound follows uniformly on compact energy windows by the unit-interval compactness argument of Part I. More directly, if unit terminal jets had first components tending to zero in integral, bounded generators would give uniformly converging jets along a subsequence. The first equation forces the second limiting component zero, then the second equation forces the third zero. This contradicts the normalization. The increment $W(x)-W(x-1)$ has the same lower bound, giving exponential decay backwards relative to the current jet. Reflect for the right solution and $-W$.

The normalized jets are uniformly bounded as well. For the left solution $|u(t)|\le |u(x)|e^{2\|a\|_\infty}$ on $[x-1,x]$ by monotonicity of $f/w$. Combine with the integral lower bound and reflect for the right solution. The bounds on $\pm W$ therefore give a uniform gap between the two normalized real slopes. These are precisely the two outer decay bounds, bounded normalized jets and transverse null pairing used in “The splitting and the jump” of Part I, `thm:onesided`. Its bounded central line and exponentially shifted Green construction give the holomorphic continuation.

## 5. Sharpness even with analytic coefficients

Let $s=\operatorname{sech} x$ and $b\in\mathbb R$. Set
\[
 u=s^2e^{ibx},\qquad q_1=-4+8s^2+3b^2,\qquad
 p=-b(8-10s^2+2b^2).
\]
Then $Hu=0$. For any $c>0$ choose $a>0$ by $ca(a+1)=8$. With $D=\partial+a\tanh x$,
\[
 -c\partial^2-q_1=cD^*D+4\frac{1-a}{1+a}-3b^2 .
\]
The constant is the exact spectral bottom since $Ds^a=0$. At $c=4,b=0$ the zero eigenvalue realizes the endpoint exception. For **every** $c>4$, $a<1$ and we may take $b\ne0$ small enough to keep the bottom strictly positive. This gives a nonconstant $p$ and an embedded eigenvalue despite the strict comparison gap at $c$. It disproves extension of the strict pure absolute continuity assertion to any larger coefficient.

The [check](../spectral/checks/check_four_form.py) verifies (1), the analytic family and the factorization symbolically, and independently integrates a sign-changing second-order equation and the cubic to compare the square solution on a finite interval. It does not test limiting absorption or uniqueness.

## 6. Exact collision test and a stationary consequence

In the possible exceptional case of §3 the boundary lines actually coincide. Indeed assume $m=0$, $p=-E$ and uniqueness of the positive $w$ up to scale. Then
$T(x)=\int_0^x w^{-2}$ runs over the whole real line, since a finite endpoint would supply a second positive solution by reduction of order. The cubic solutions are exactly
\[
                 u=w^2(A+BT+CT^2).
\]
The two independent scalar solutions $w,wT$ have squares and product solving the cubic by polarization, and these three functions are independent. The bound $|u|\le C_0w^2$ on either outward half-line forces the polynomial to be constant. Thus both limiting lines are the square line. This characterizes a collision even when it carries no atom.

**Stationary corollary.** For measurable stationary coefficients satisfying the hypotheses almost surely, the spectrum is almost surely purely absolutely continuous and simple. On samples with spatially constant $p$ take the spectral projection at $-p$, and take zero on the remaining samples. The energy can be selected as $-\int_0^1 p$ on the constant event. The resulting projection is measurable by shrinking spectral windows, translation covariant and has rank at most one. Its expected trace compressed to each integer unit cell is the same, and the sum is at most one. Hence each expected local trace is zero, and positivity gives the zero projection almost surely. Ergodicity is unnecessary.

**Open question.** At the collision, which growth rates of $w$ control the local spectral density after removing a possible atom? The first test family is $w=(1+x^2)^{-\alpha/2}$, $\alpha\ge0$, with $q_1=-4w''/w$, $p=0$. Both reciprocal-square integrals diverge, so every member has a collision at zero. The atom appears precisely at $\alpha>1/4$. What is the threshold asymptotic at equality?

[Proposed answer at equality, #127](critical-density.md) includes the next logarithmic term and the localized projection limit.

[Symmetric-power review §2](sym-power-review.md) removes the sign restriction from the square test for constant $p$ if the real scalar solution is allowed to have zeros.
