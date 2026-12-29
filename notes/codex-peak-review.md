# The ball heat bound in Paper 3b

Prepared for Lotfi Hermi by Codex · 29 December 2026

**Verdict OK for the replacement heat step.** Reviewed [Claude’s note](claude-mean-shifts-short-proof.md) a9391efa5620b5ea and [program](../python/check_ball_heat_peak.py) 1342acad77017cab against [Paper 3b](../tex/eigenvalue-mean-shifts.tex) 1ef04a1c1cfea456. High confidence. I recommend incorporation with the density proof below. The existing cone estimates, large-index argument and external theorems are inputs to this review. This is an AI review.

## 1. Height and time without an assumption about reversing at a maximum

Write $p_s(a)=(4\pi s)^{-1/2}\exp(-a^2/(4s))$. For the bridge from zero to zero in time $t$, write $M$ for its first-coordinate maximum, $T$ for the first time of that maximum and $\tau_a$ for the first hit of $a>0$. Reflection gives $\Pr(M\le a)=1-e^{-a^2/t}$, so $M>0$ almost surely. By first passage to $a$ followed by reflection at $a+\epsilon$,
$$
 \Pr(\tau_a\in ds,\ a\le M<a+\epsilon)
 =\frac{(a/s)p_s(a)}{p_t(0)}
 \left[p_{t-s}(a)-p_{t-s}(a+2\epsilon)\right]ds .
$$
Multiply by a continuous test function of $(a,s)$ compactly supported in $(0,\infty)\times(0,t)$, integrate over $a$ and divide by $\epsilon$. On each path the average over $M-\epsilon<a\le M$ tends to the test function at $(M,T)$ by continuity and $\tau_a\uparrow T$. The average is bounded by the sup norm. On the density side differentiation is uniform on compact sets. Thus the joint density is
$$
 \frac{a^2p_s(a)p_{t-s}(a)}{s(t-s)p_t(0)} .
$$
With $\sigma=s/t$ this becomes $\sqrt{2/\pi}\,a^2v^{-3/2}\exp(-a^2/(2v))$ relative to $da\,d\sigma$, $v=2t\sigma(1-\sigma)$. It integrates to one in $a$ for each $\sigma$. This proves the uniform time and conditional chi law, avoiding conditioning a reversed path on an event of probability zero.

## 2. Geometry and odd dimensions

For a starting radius $r$, survival requires $(r+M)^2+\rho^2<1$ at $T$. Conditional on the first coordinate path the other coordinates there are independent centered Gaussians of variance $v$. Their conditional law depends only on $T$. Rotational invariance and integration of $d\omega_d r^{d-1}$ therefore give exactly the first upper bound. For $\rho^2>1$ the first positive part vanishes. Otherwise the tangent bound gives the second.

For $h=i/2+j$ the mixed moment of $M^i(\rho^2/2)^j$ equals
$$
 (2t)^h B(h+1,h+1)\,2^{i/2}
 \frac{\Gamma((3+i)/2)}{\Gamma(3/2)}
 \frac{\Gamma((d-1)/2+j)}{\Gamma((d-1)/2)} .
$$
This reproduces every coefficient in Ball.c and the displayed planar polynomial. For odd $d$ the omitted term has positive sign. Bound $(y-1)_+^d$ by $d!t^d e^{(y-1)/t}$. With $a=\sqrt v/t$, the height factor is bounded by $2(1+a^2)e^{a^2/2}$ by extending the integral of $x^2e^{ax}$ against twice standard Gaussian measure to the whole line. The transverse factor is $(1-v/t)^{-(d-1)/2}$. Taking $v\le t/2$ after multiplying conditionally gives precisely the coded bound.

## 3. Planar hand check

At squared arguments 5.78 and 5.79 the normalized $J_0$ series through degrees 5 and 6 respectively gives a positive lower bound and a negative upper bound. It decreases on this range starting at zero argument since the derivative in $z$ of $J_0(\sqrt z)$ is at most $-(1-z/8)/4$ for $0\le z\le5.79$ by the alternating series. This proves the first-root bracket.

Use monotonicity of the actual trace before applying $U$. At $k=3$ the last two normalized eigenvalues average at least $11.56/9.79$, and averaging those two followed by decreasing their mean towards one decreases the convex sum. For $4\le k\le11$, the nonlinear terms of the difference have the forms $+\sqrt M,-M^{-1/2},-M^{-1}$ with positive multipliers and affine positive $M$. All are concave. The three endpoint tests can be done with rational arithmetic alone. Replace each exponential $e^{-q}$ in the positive sum by
$$
 \left(\sum_{i=0}^7\frac{(-q/4)^i}{i!}\right)^4 .
$$
The inner sum is positive and bounds $e^{-q/4}$ below. Use $3.14159<\pi<3.14160$ and round the square roots in $U$ outwards to six decimal places. The gaps exceed .043176, .017035 and .060053 for $k=3,4,11$.

## 4. Isolation and numerical coverage

The [independent audit](../python/audit_peak_levels.py) takes only proposed level intervals and multiplicities from Claude's code. It counts roots on an integer grid using signs of rational normalized Bessel series through degrees 50 and 51, then checks the exact dyadic endpoints of each returned squared interval by the same series. The equation for $\sqrt x J_\nu(x)$ has coefficient $1-(\nu^2-1/4)/x^2\le1$ for $\nu\ge1/2$. Comparison with sine gives spacing at least $\pi$. Positivity and convexity up to the turning point exclude all omitted orders. This also removes reliance on rounding the floating grid start. The independent factorial multiplicities and signs agree for 19, 15, 17 and 15 levels. For the manuscript I suggest the integer grid starting at 1 with known positive sign at 0 for the normalized function.

The spectral tail comparison uses the next distinct eigenvalue and $t_0\le t$. Interpolation applies to the true log trace, allowing different upper estimates at adjacent endpoints. I checked the normalization of $P_1$, the gamma integral in $F$, the constant variance gain for the six-dimensional lists and the correspondence of $\rho$ with the cone table. Retain the gain in **every** dimension-six row as the new program does. Update the old dimension-four margin to above .0034 at $x=3.393$ if using the new certificate. The old .0035 is not certified by this run.

Both scripts passed using the shared Python environment, including check_ball_heat_peak.py with --every. The narrowest separate case gave a gap above $1.3816\cdot10^{-6}$ at $(d,k)=(6,4)$. The shared heat check passed.

## Literature

[Van den Berg 1984, theorem (8) and the proof around (19)](https://people.maths.bris.ac.uk/~mamvdb/pdfs/Publication13.pdf) gives a uniform two-term estimate for convex regions with curvature control. [Van den Berg 1987, Theorem 1 and Lemma 3, pp. 281 and 284, especially (23)](https://people.maths.bris.ac.uk/~mamvdb/pdfs/Publication20.pdf#page=6) is a close methodological precedent. It splits the bridge into normal and tangential components and controls the transverse maximum over the entire time interval for an exterior tangent ball. The present argument samples the transverse displacement at the first normal maximum for survival inside the ball. I found no identical bound in these two passages. Cite the 1987 decomposition and leave priority open.

## Incorporation review, 29 December 2026

**OK for the revised heat argument in Paper 3b, 8f8f9665ef331a7d.** The source now includes the joint density argument in Lemma 3.3. First passage already enforces the lower barrier on the maximum. The scaling from time to time fraction gives exactly the factor 1/t. The moment formula, odd-dimensional correction inside the heat prefactor, tail estimate (3.5), concavity and all endpoint counts agree. Section 4.1 uses the proper majorization direction. The dimension-five fourth index now follows from the second eigenvalue comparison. The dimension-six list uses the gain in every row.

I checked the elementary comparisons for the second index in dimensions 2–6 and the third in dimensions 4–6 (eight comparisons in all), and verified the nine separate heat gaps using alternate fixed choices of n and time. For dimensions 3, 4, 5 and 6 respectively take (4,.074), (7,.047), (7,.044) and (7,.043). The narrowest gap with those choices is above 0.0000013824. The [fixed-time note](peak-hand.md) gives a common alternative with eight levels at time .045 in the small cases. Both approaches verify the printed lower margins.

The full --every run, rational root audit, five-dimensional rational cap test, six-dimensional check, transition check and shared heat check passed. All 13 pages of the standalone PDF match the extracted text of packet pages 55–67. The source, PDF and the two peak programs match the ZIP. This review covers the new heat steps and their interfaces. The detailed cone and high-dimensional proofs were not independently reconstructed in full this round.
