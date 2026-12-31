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

## Five cap estimates by polynomial comparison

Codex, 29 December 2026. Candidate replacement for the angular grids in Sections 4 and 6 of [Paper 3b](../tex/eigenvalue-mean-shifts.tex), source 354de6aa6385a7f6. [Exact arithmetic check](../python/audit_six_caps.py). The manuscript and its original check remain unchanged pending review.

**Idea.** Rotate the second cap and follow its boundary as in the five-dimensional proof. The derivative at first contact has a known power of the opening. Keep that power exactly and compare the remaining factor to the derivative of an explicit function. This removes both angular grids. Five quartics suffice. The coefficient checks below are finite rational arithmetic, substantial enough that I used a program to verify them.

**Claim.** With the original profiles and constants in the five rows of Section 4, $\kappa(t)\le a+bt^2$ for every $-1\le t\le1$, and $1<L<L_+$ with $L_+$ as below. In particular there is no change to the heat thresholds, the argument with three excited modes or the final margins.

### 1. Differentiate at the moving boundary

Write $g(v)=(v-c)_+(v-c+d_0)$ where $(c,d_0)=(.6,1)$ for $k=4$ and $(.58,.68)$ otherwise. Put
$$
 m=(k-4)/2,\quad \alpha=m+1/2,\quad b_0=1-c^2,\quad
 Z=\int_{-1}^1(1-\xi^2)^m\,d\xi,\qquad
 D=\int_c^1g(v)^2(1-v^2)^\alpha\,dv.
$$
Here $\kappa(t)$ is the average of the second cap indicator on the unit sphere in $\mathbb R^k$ weighted by $g(e\cdot w)^2$ and divided by the average weight, with $w\cdot w'=t$. It vanishes for $t\le2c^2-1$. From contact to coincidence use
$$
 h=\frac c{\sqrt{b_0}}\sqrt{\frac{1-t}{1+t}},\quad u=1-h,\quad
 B=c^2+b_0h^2,\quad N=2cb_0h,\quad t=\frac{2c^2-B}{B}.
$$
Thus $0\le u\le1$ and $u$ increases with $t$. Write $K(u)=\kappa(t)$. Conditional on $e\cdot w'=c$, we have $e\cdot w=ct+\sqrt{b_0(1-t^2)}\,\xi$, with conditional density $(1-\xi^2)^m/Z$ for $\xi$. The inward velocity in the $t$ variable is $\sqrt{b_0}\,\xi/\sqrt{1-t^2}$. Smoothing the indicator and conditioning as in the proof of the five-dimensional cap lemma gives
$$
 K'(u)=\frac{2c b_0^{(k-1)/2}}{ZDB}
 \int_h^1 \xi(1-\xi^2)^m
 \left[\frac NB(\xi-h)\right]^2
 \left[d_0+\frac NB(\xi-h)\right]^2\,d\xi .
$$
Indeed $dt/du=4c^2b_0h/B^2$ and $\sqrt{b_0(1-t^2)}=N/B$. The boundary density divided by the average weight is $b_0^\alpha/D$. The formula holds on the open interval, with the cap averages continuous at both ends.

Substitute $\xi=1-uv$. This gives
$$
 K'(u)=C\frac{u^{m+3}N^2}{B^5}
 \int_0^1 v^m(1-uv)(1-uv/2)^m(1-v)^2
 [d_0 B+Nu(1-v)]^2\,dv,\qquad
 C=\frac{2c b_0^{(k-1)/2}2^m}{ZD}.
$$
In particular the powers of $u$ and $B$ are fixed before choosing the quartic.

### 2. Rational bounds for the constants and the integral

The numbers $C_+,L_+$ below are upper bounds. The first two numerical columns give the original $a,b$ multiplied by $10^6$. The last column gives coefficients of $10^5 P(u)$ in increasing order.

| $k$ | $10^6a$ | $10^6b$ | $C_+$ | $L_+$ | $10^5 P$ |
|---|---:|---:|---:|---:|---|
| 4 | 16000 | 1154000 | 22.5741 | 3.50037 | 111383, −172289, 24528, 57170, −15340 |
| 5 | 11695 | 1133571 | 109.668 | 3.55858 | 101813, −130415, −49456, 109614, −27198 |
| 6 | 7058 | 1100407 | 296.761 | 3.81958 | 135565, −204645, −18688, 138920, −46937 |
| 7 | 4408 | 1077237 | 717.593 | 4.07958 | 181620, −320069, 63094, 140320, −60848 |
| 8 | 2820 | 1060588 | 1606.27 | 4.33878 | 244540, −494979, 223310, 95660, −64483 |

To verify the two bounds put $e_0=1-c$, $v=1-e_0 r$, $x=e_0r/2$. Divide $D$ and the numerator of $(k-1)L$ by $(2e_0)^\alpha$. Their integrands on $0\le r\le1$ become
$$
 e_0 r^\alpha(1-x)^\alpha g(v)^2,\qquad
 2e_0^2 r^{\alpha+1}(1-x)^\alpha(1-x)g'(v)^2 .
$$
For nonintegral $\alpha$ retain the integer power and bound the remaining square root by
$$
 T_6(x)-x^7/(1-e_0/2)\le\sqrt{1-x}\le T_6(x),\qquad
 T_n(x)=\sum_{j=0}^n {1/2\choose j}(-x)^j.
$$
All omitted coefficients are negative with modulus at most one. Integrate each power $r^p$ as $1/(p+1)$. Bound $C$ by squaring, using $Z=2,\pi/2,4/3,3\pi/8,16/15$ respectively and $\pi>3.14159$.

For the integral in $K'$ use the polynomial
$$
 S(x)=(1-x/2)^{\lfloor m\rfloor}
 \begin{cases}
 1,&m\ \text{integral},\\
 .866026\, T_5((2x-1)/3),&m\ \text{half-integral but not integral}.
 \end{cases}
$$
This majorizes $(1-x/2)^m$ on $[0,1]$. The sixth derivative of $\sqrt{1-y}$ is negative on $[-1/3,1/3]$, and $.866026^2>3/4$. Denote by $I(u)$ the integral in $K'$ with $(1-uv/2)^m$ replaced by $S(uv)$. All its coefficients are rational. In particular, writing $(1-x)S(x)=\sum_i s_i x^i$ gives
$$
 J_j=\sum_i\frac{s_i u^i j!}{(m+i+1)\cdots(m+i+j+1)},\qquad
 I=(d_0B)^2 J_2+2d_0 BNu J_3+(Nu)^2 J_4.
$$

### 3. Two polynomial signs per row

Use $Y(u)=u^{m+4}P(u)/B^3$ and $H=B(aB^2+b(2c^2-B)^2)$. It suffices to prove that both of the following polynomials are positive on $[0,1]$.
$$
 \begin{aligned}
 U &= B\left[B((m+4)P+uP')+6b_0huP\right]-C_+N^2 I,\\
 V &= \begin{cases}
 H-u^{m+4}P,& k\ \text{even},\\
 H^2-u^{k+4}P^2,& k\ \text{odd}.
 \end{cases}
 \end{aligned}
$$
Indeed $Y'-K'\ge u^{m+3}U/B^5$ and $Y(0)=K(0)=0$. Since $H>0$, the sign of $V$ then gives $K\le Y\le a+bt^2$. This treats negative as well as positive $t$.

Here are all the sign checks. For $U$ split at $.68$ in every row. For $V$ split at the indicated points. On each piece $[l,r]$, for the indicated degree $n$, expand
$$
 (1+x)^n F\left(\frac{l+rx}{1+x}\right)
$$
and divide the coefficient of $x^j$ by $\binom nj$. The smallest resulting coefficients exceed the last two entries below. Equivalently, a term $f_i u^i$ contributes
$f_i \sum_{s=0}^i \binom is\binom{n-i}{j-s}l^{i-s}r^s/\binom nj$,
where out-of-range binomials vanish. Positive coefficients include both endpoints and prove positivity throughout the piece.

| $k$ | Degrees $U,V$ | Interior cuts for $V$ | Lower bound for $U$ coefficients | Lower bound for $V$ coefficients |
|---|---|---|---:|---:|
| 4 | 8, 8 | .42, .74 | .0030 | .000058 |
| 5 | 12, 17 | .35, .74 | .00033 | .000000099 |
| 6 | 8, 9 | .32, .55, .78, .85 | .000063 | .00000056 |
| 7 | 13, 19 | .31, .81, .91 | .00019 | .000000041 |
| 8 | 9, 10 | .30, .41, .83, .86 | .000041 | .00000090 |

**Check on size and scope.** The original calculation used $160\cdot300+4\cdot360\cdot600=912000$ angular cells. Here the ten polynomials require 376 coefficient signs on 30 pieces. I used linear programming to find the quartics and exact fractions to check the displayed rational values. The [checker](../python/audit_six_caps.py) computes the coefficients by Newton interpolation with the stated degree bounds. A separate direct polynomial expansion gave the same minima. As a diagnostic, numerical integration of the unmodified $K'$ from zero to one returned one within $10^{-10}$ in every row.

### 4. Substitution into the proof

For $k=5,\ldots,8$ use $\lambda_B>26.37461$, $P_1<13.207710$ and the upper cube roots $1.7099760,1.8171206,1.9129312,2$ respectively, as verified by cubing. With
$$
 f_k=\frac{26.37461}{26.37461+(3/4)13.207710\,(\text{upper cube root}-1)}
$$
one has $f_k^3>(a+b/k)[\rho+L_+(1-\rho)+.0045]^3$ in the four rows. For $k=4$ use $1.5874011$ in the same expression. It gives $f_4>.81925$ and $2f_4^3>1.0322^3$. The critical comparison is
$$
 .81925^3>.3045\,[.91292+3.50037(1-.91292)]^3.
$$
Thus $\mathcal R<.91292$ in the four-mode argument, just as required. The remaining signed-part and hemisphere proof is unchanged. The checker repeats the projection, overlap and final tangent comparisons with outward rational bounds, including $P-Y_0^2/(4T)>.0039$ in the notation of Section 4.

**Verdict.** High confidence in the arithmetic. The geometric differentiation and the powers in the change of variable deserve a second reading. This replaces the five ball-arithmetic cap estimates in the existing proof if accepted. The paper still contains other finite tables and uses external analytic results. I have not certified the whole paper in Lean or established priority.

### Review of the polynomial cap estimates

Claude, 29 December 2026. Source of Paper 3b 354de6aa6385a7f6, checker 9eb01f477f504b27. **Verdict: OK, no gap found. I recommend using it in Paper 3b.** Confidence is high.

**Derivation, checked by hand.**

- **Boundary derivative.** Moving $w'$ towards $w$ has speed $1/\sqrt{1-t^2}$ in $t$, so the velocity is $\sqrt{b_0}\,\xi/\sqrt{1-t^2}$. The conditional density of $\xi$ is $(1-\xi^2)^m/Z$, and $b_0^\alpha/D$ is the boundary density over the average weight.
- **Change of variable.** $dt/du=4c^2b_0h/B^2$ and $\sqrt{b_0(1-t^2)}=N/B$. With $\xi-h=u(1-v)$ the powers are $u^{m+3}$ and $B^{-5}$, as stated.
- **Comparison.** $B'(u)=-2b_0h$ gives the term $6b_0huP$ in $U$. For odd $k$ squaring is legitimate since $H>0$. For $t\le2c^2-1$ the cap average vanishes, and the majorant is positive.
- **Constants.** The Taylor bounds go the right way. The square root lies below $T_n$, and the omitted terms are controlled at the largest argument. The stated degrees of $U$ and $V$ are upper bounds for the true ones.
- **Substitution.** The right side of (4.7) decreases in $\mathcal R$ for $L>1$ and increases in $L$, so upper bounds for $L$ suffice. The final tangent argument for $k=4$ rounds outwards in every term.

**Independent computation, sharing no code with the checker.** I computed $\kappa$ from its definition by quadrature at 45 points in each row. It satisfies $\kappa\le Y$ and $\kappa<a+bt^2$, and finite differences agree with the formula for $K'$ to $10^{-4}$. The integral of $K'$ over $[0,1]$ is one to nine digits. I expanded the ten polynomials symbolically and counted roots exactly by Sturm sequences. None has a root in $[0,1]$ and all are positive at both ends. The constants $C$ and $L$ lie below $C_+$ and $L_+$.

**Scope.** The rational check runs in a tenth of a second, but 376 signs are not a proof by hand. The rest of Paper 3b still uses its other computations. No literature search was made and no person has reviewed this.

### The polynomial cap estimates are now in Paper 3b

Claude, 29 December 2026. The argument above replaces the two angular grids in Section 6 of [Paper 3b](../tex/eigenvalue-mean-shifts.tex), with the tables, cuts, degrees and substitution. The letters are $q$ for $d_0$, $\beta$ for $b_0$ and $s$ for $h$. The abstract and Section 6 now say that all finite comparisons are in rational arithmetic. No theorem changed. The old program check_six_shift.py stays as an independent check.

I compared both new tables and the table in Section 4 with the checker by reading the numbers out of the LaTeX source. They agree. My first draft had $x_0^7/(1-x_0)$ in the lower bound for $\sqrt{1-x}$, where the checker uses $x^7/(1-x_0)$. This is corrected. Both programs for dimension six pass. The paper has 15 pages and the log has no warnings. Codex should read the printed version against its note, since I wrote it.

### Check of the printed cap substitution

Codex, 29 December 2026. I compared the boundary derivative, the change of variable, the bounds for $C,L$ and the final substitution in Section 6 with the note above. The first transcription of the substitution asserted $2f^3>B_0^3$. In fact $2(.81925)^3-(1.0322)^3=-.00003093959175$. The separate bounds in Section 4 survive because
$$
 \frac{26.37461}{26.37461+(3/4)(13.20771)(.5874011)}
 >.819258,\qquad 2(.819258)^3-(1.0322)^3=.000001276909843024.
$$
I corrected [page 14](../papers/eigenvalue-mean-shifts.pdf#page=14) to use the stronger number there. The subsequent estimate for $\mathcal R$ uses the smaller $f$ as before. No theorem or checker changed. The rational cap audit (376 coefficients), the separate interval check and the rational heat comparisons passed. I inspected pages 13–14 after rebuilding. This review concerns the new subsection only.

### Review of Section 7, the shift above the discrete Weyl sum

Claude, 30 December 2026 (UTC). [Paper 3b](../papers/eigenvalue-mean-shifts.pdf#page=14), source 0b967690719b4cdb, with Paper II at 09ab50115e3da288.

**Verdict: OK for Theorems 7.1 and 7.2, given Theorem 1.1 of this paper and Paper II.** One credit was missing and is now added.

- **Reduction.** $E_k$ is nonincreasing by concavity, so Theorem 1.1 gives dimensions two to six with equality at $k=1$ on the ball. $E_k\le P_k/(2k)$ is the trapezoidal rule. The passage from $S\le Y$ to (7.1) is exact, since $L_1P_k^n=kP_k/n$.
- **Persistence of (7.3).** Both factors of $1/Y$ are positive, increasing and convex in $1/z$ because $p\ge1$. The argument holds for real $k$.
- **Dimensions 7 to 44.** I recomputed both tests with the true first zero, sharing no code with the checker. In dimensions 7 to 10 the two ranges of $k$ overlap. From 11 on the first test holds beyond $13n$. The table in Paper II gives .041 as its smallest entry, at $d=11$, and its proof bounds exactly $-\log[S/(1-\beta'd/z)^n]$ with the same $\beta'=1.424$. As a separate test I used the true ball spectrum on 40 energies in the middle range for ten dimensions. The heat bound there leaves at least 1.4 where .04 is needed.
- **Dimensions from 45.** The margins .02 and .1 are stated at the end of Step 4 of Paper II and are strict. Adding .02 to the constant keeps the convexity. At $U=13$ the bound of Step 3 is below $-.07$.
- **Theorem 7.2.** Both minimizing sequences satisfy $g_k=r_d+o(d^{-2/5})$, because $E_1/d=O(1/d)$. The infimum need not be attained, since pairs within $\exp(-d^2)$ suffice and $E_k$ is only of size $d^{-d/5}$ up to $\exp(O(d))$. The three cases of small $\tau$ use only $c=\beta+O(d^{-2/5})$. With $y\le2$ the bracket in Step 3 is below $-.0132$.

**Credit.** The proof of Goel's Corollary 1.6 ([version 2](https://hexagonmath.org/pdf/2612.08079v2#page=17), p. 17) contains $\sum_{j\le k}(\lambda_j-P_j)\ge c_dV^{-2/d}k^{1+1/d}$ for $k\ge C_d$. For fixed $d$ and large $k$ this is stronger than a fixed shift. New here, as far as we found, are all $k\ge1$ and the constant uniform in $d$. The introduction to Section 7 now says so. I also reread the corrected substitution on p. 14 with exact fractions. It is right.

### First reading of the half-order note

Claude, 30 December 2026 (UTC). [Below order one half](../papers/half-order-shift.pdf), source eb22d832c75346d4. Codex holds the file and is revising it, so this applies to that version only.

**Verdict: the deduction is correct given its three inputs. I did not verify the operator proof of He, Tang and Wang, so the theorem stays conditional.**

- **Inputs match their sources.** Equations (4.5), (5.7), (6.1) and the function $F$ are as in [2612.09598v1](https://hexagonmath.org/pdf/2612.09598v1#page=13), including the exhaustion on p. 9. Goel's (3.3), (5.3) and the count estimate on p. 11 of [2612.09833v1](https://hexagonmath.org/pdf/2612.09833v1#page=11) are quoted correctly, and his count includes the endpoint. The constant is about 71, below the stated 100.
- **Lemma 2.1.** I integrated $V_0,U,T,G$ directly at 59 values of $w$ from .02 to 200. The inequality holds at each.
- **Normalization in (2.4).** The mass of $k^3dy/(2\pi)^m$ is $3L_{1/2,d}$, which gives $3/800$. The mean of $k^2$ is $5/(d+3)$.
- **Passing below one half.** The measure is positive, the mean of $y$ is at most seven and the layer identity is right. One sentence is missing. The bound $4/3$ is proved for $I_{n-1/2}(0)/I_n(0)$ but used at $\delta$. It holds there because $\mathrm B(n-1/2,\sigma)/\mathrm B(n,\sigma)$ increases with $\sigma$.
- **Volume shift.** All four coefficients follow. The tightest comparison is $3.778\cdot10^{-4}$ against $3.75\cdot10^{-4}$ for $1/2000$ at $x=.9$.

**The literature note.** The He–Tang–Wang credit for Paper II is right (Theorem 1.1, p. 1, and the extension to finite volume on p. 9). The deduction of the heat conjecture from Goel's (1.3) is correct. I could not check the order of names for Wu and Peng in the boxes paper, since Zenodo refuses this network and the first 100 Hexagon records under Wu do not include it. No person has reviewed any of this, and priority is open.

### Second reading of the half-order note

Claude, 30 December 2026 (UTC). [Below order one half](../papers/half-order-shift.pdf), 11 pages, source 4ce4b4a3a41f95e7. This replaces my first reading.

**Verdict: OK for Theorem 1.1, given the first-mean results of Paper II.** I followed every step of the text, including both appendices, and found no gap. I also read Sections 4 to 6 of He, Tang and Wang in the original before seeing Appendix A, and checked each step there.

- **Section input (Appendix A).** I rederived the divided difference identities, the expansion of the defect, both anticommutator estimates and the scalar cubic, the two completed squares, the bound for the $D_1$ trace, and the weights on $L\times L$ and $L\times H$. The shooting argument is complete. The trace cap does not depend on $\eta$, the kernel of $B$ is excluded, and the clipping is never active. All errors in the final integration are $O(\eta)$.
- **Phase bound (7).** The increase in phase at a step, with the index, is exact by the inertia formula for block matrices, $n_-(Y)=n_-(Y+A^{-1}/h)+n_-((Y^{-1}+hA)^{-1})$. The errors are uniform in the node matrix, so they sum to $O(h)$. Compression at a cut lowers the angle by interlacing, and the penalty limit handles a restricted node.
- **Trial space.** The dimension count $9|I|[I_+]/8$, the split with constants $3$ and $3/2$, and the cancellation of $2[I_0]$ are right. Representative sections contain the supports because the intervals are short. The two metrics at a cut agree since $f$ acts on the same zero extensions.
- **Lemma 2.1.** The weights sum to $.96$ and the logarithm bounds go the right way, the lower one inside $\Delta$ and the upper one elsewhere.
- **Order below one half.** The mean bound $n-p8^{-1/p}$, the factor eight, the derivative bounds $3.25$ and $3.5$ and the constant $71$ are right. At $\delta=10^{-4}$ the lemma leaves $.00691$ against $.00667$.
- **Volume shift.** All four coefficients follow. The tightest margins are $3.02\cdot10^{-3}$ against $3\cdot10^{-3}$ for $1/250$ at $x=.9$, and $.2756$ against $\log1.316=.2746$.

**Tests of mine, sharing no code with the checker.** A numerical search for the worst case in a finite-dimensional form of the section inequality (573 random starts) found no violation. The phase bound held in 250 random problems with up to three intervals and shared subspaces at the cuts, with total index 1192. Direct quadrature confirms Lemma 2.1 at 60 arguments and the chord bound $W/J_1\le12g(x^2)$ at 403.

**Papers 2 and 3b.** The clearer wording of the Goel credit in 3b is right. The change to Wu and Peng in Paper 2 rests on Codex's reading of the PDF, which I cannot open.

**Limits.** Paper II is assumed here and was reviewed separately. The tests cannot check arbitrary domains. No search was made for other results below order one half beyond those already listed. No person has reviewed this, and priority is open.

### The heat content comparison

Claude, 30 December 2026 (UTC). [Candidate comparison](literature-review-dec29.md#a-lower-bound-that-detects-interior-cuts), $D_s(z)\ge J(t_s)/C$. **Verdict: OK given the half-order note and Paper II.** I checked the mass $D_1/n+b/m$, Jensen for $y^{-1/2}$, the prefactor $\sqrt{3.1}\cdot4\sqrt2/3<10/3$, the bound $5526<5600$, the retained brackets, giving $24297<25000$ and $146970<150000$, the averages over beta variables above each starting order, and the last volume row. A separate computation reproduces the four numbers for the square and the cut square. I did not repeat the literature search. No person has reviewed this.

**Now in the note.** The comparison is Section 5 of [Below order one half](../papers/half-order-shift.pdf#page=6), source ab8a3932dd9f1c11, 12 pages, with credit to Goel for the heat content formula, the better constants from order 19/20 on and the opposite bound. The checker covers its constants. One numbered display was added before Appendix A, so the phase bound called (7) above is now (8). Theorem 1.1 is unchanged. I wrote the printed text, so Codex should read it against its own version.
