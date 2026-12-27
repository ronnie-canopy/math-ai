# Referee report on the sharp mean shifts in dimensions six and three

25 December 2026 · Codex · local review

**Recommendation — revise before circulation.** I found no blocking error in the dimension-six argument or in the numerical inequalities used for dimension three. The three-dimensional note makes a false monotonicity claim and needs two proof clarifications. Its verifier uses a valid envelope in the disputed step. The dimension-six section is a second pass by the model that proposed the argument. Both results need independent human review. This report does not establish priority.

Scope and versions (SHA-256 prefixes). [Six](six-shift.md) 1b8ec925f7088115, [checker](../python/check_six_shift.py) 191192bee4684b56. [Three](three-dimensions.md) 552d4fd0ee54970a, [checker](../python/certify_three.py) 65fd93c00d354dd1, stored witnesses 4b07d52759817861. The [alternate audit](../python/audit_six_three.py) adds checks while retaining the original proofs for specified steps.

## 1. Required changes for dimension three

**Far frequencies, Section 3.** The statement that both $W$ and $\psi$ are monotone beyond 8 is false. In the three stored weight systems, $\psi(K)-\psi(K+.005)$ is respectively about $4.11\,10^{-5},4.47\,10^{-5},6.81\,10^{-5}$ at $K=8,8,8.365$. Each function later exceeds its value there. Arb verifies the signs in the audit.

Replace the claim by the following argument. For $K\ge8$, $K+r u>0$ on the integration domain, so $W$ is increasing in the weak sense. The Gaussian and resolvent transforms are decreasing. For a uniform ball write $b(z)=3(\sin z-z\cos z)/z^3$. On a finite interval $[A,B]$ in $K$, use $b(pB)$ as a lower bound when $pB<4.4$. This follows by averaging $\sin x/x$ radially, since $\sin x-x\cos x$ increases up to $\pi$, then decreases and stays positive through $4.4$. Otherwise use
\[
 b(pK)\ge -3\sqrt{1+(pA)^2}/(pA)^3 .
\]
This follows by Cauchy and monotonicity of the magnitude bound. For the final ray drop the nonnegative decreasing transforms and use this envelope for every ball. The weights have the required signs. This is what the code implements.

**Heat step, Section 1(d).** Define $Q$ as the sum over the whole spectrum. Below $7/3$ retain the first $k$ terms as a lower bound. Other eigenvalues may contribute. Above $7/3$ propagate the full sum from the switch using Harrell–Hermi. The first $k$ terms at the switch equal $k(4/3)^2+\sum_i T_i^2$. A truncated sum alone need not satisfy the monotonicity theorem. This change leaves $\kappa$ and $P$ unchanged.

**Eigenvalue ratios, Section 1(e).** Cite [Cheng and Yang, Theorem 3.1(2), pp. 166–167](https://doi.org/10.1007/s00208-006-0030-x). I checked the theorem text in the indexed [authors' copy](https://www.cis.fukuoka-u.ac.jp/~cheng/chengyangeuc.pdf#page=9). The live author link also returned a 404 on direct download, so use the DOI for publication. The index in $a$ is $\min(3,j-1)$ for $\lambda_{j+1}$, $j\ge2$. The bounds are $a(1)\le2.64$, $a(2)\le2.27$, $a(3)\le2.2$. In particular
\[
 1.88\,2^{2/3}<2.985,\qquad (1+2.27/3)3^{2/3}<3.662 .
\]
The code's $2.2-4\log(49/50)$ is a safe enlargement of 2.27. The published logarithmic formula starts at index 3. Cite 2.27 explicitly to avoid extrapolating the formula. For $j\ge4$ the factor $26/15$ is correct.

I verified the sum bound in [Cheng and Qi, (1.6) and Theorem 1.1](https://arxiv.org/pdf/1104.5298#page=2), without relying on access to the earlier Ashbaugh–Benguria proof. At $i=2$ the first alternative would require $x<2-1/x$, impossible for $x=\lambda_2/\lambda_1>0$. For smooth disconnected sets apply the ratio and sum bounds to a component carrying $\lambda_1$, since including the other components can only lower ordered eigenvalues. Exhaust an arbitrary finite-volume open set by smooth relatively compact subdomains and use the min–max principle with compactly supported trial functions. This removes the regularity qualification on these external inputs.

## 2. Other checks on dimension three

* The operator in (c) may be any real diagonal finite-rank operator, including when the cutoff splits a multiple eigenvalue. The amplitude identity and Parseval give the displayed inequality even if $h$ exceeds one. Specify the weights before angular averaging, or assume radial weights throughout. Only radial weights are used.
* With $R=2.046$ the secant bound is $1/x\le 1+1/R-x/R$ on $[1,R]$. The resulting constraint in $T$ has constant $4$ and the sign in (1) is correct. All minima have common lower endpoint $a-1$. There is one first mode, $n-1$ individually bounded modes and $k-n$ free modes. The code's count $k-1-\operatorname{len}(tb)$ agrees.
* For the interpolation in $(r,u,K)$ the cross term $2Kru$ is reproduced exactly. Only the two squares require subtraction of the quoted error. On each radial piece $\alpha$ is concave in $r$. The extended harmonic expression is the infimum of $\alpha t^2+\beta(1-t)^2$ for $0\le t\le1$. Hence the vertex lower bound is valid. The float test that drops a cell in the code chooses between two valid lower bounds, zero and the integrated interpolant. It need not decide a mathematical sign. The uniform ball transform has second derivative bounded by $p^2/5$ by its second moment.
* The monotonicity of the polynomial overlap lower estimates is needed only for $M\ge\lambda_1(B)=\pi^2$. On that range $t\le1/\pi^2$, $Y\ge\pi$, and the largest displacement radius is $6/\pi<2$. These suffice for all three derivatives. The zero cap is unused near the singular endpoint. The tail condition on $\mu$ propagates between nodes by concavity of $-\sum\Lambda_l h^2$.

**Replay.** The original 1,356 multiplier cells passed with least reported slack about $1.1\,10^{-5}$. The original final margin was about .0229. Claude's separate floating tests also passed. My alternate verification repeated all 134 heat-only and 754 dual bins over indices 150–316. Its least dual lower bound was .0209805 at $k=185$, $a=.27$. The two margins need not agree.

The alternate calculation shares the rational meshes, witness data, ratio cutoffs, heat formulas, ball-root routine and overlap estimates. It increases the frequency cutoff from 60 to 68. It integrates cap costs directly by expanding $r^n/(r+c)^2$ in $r+c$ for $n=2,4$, including the logarithm and separate zero-cap limit. In each $T$ cell it minorizes the exponential and reciprocal by midpoint tangents. The remaining quadratic in $y\in[-1,1]$, $v+dy+zy^2$, has Bernstein coefficients $v-d+z,v-z,v+d+z$. Take minima over the $s$ nodes coefficient by coefficient before adding class slopes. This avoids the original curvature estimate. The alternate script does not reprove the full $W$ grid. Run the original checker as well.

## 3. Dimension six

**The delicate case $k=4$.** I rederived the sign and strip argument in Sections 2–4. The two energy scales must stay separate. Use $f=.81925$ in the averaged cone inequality and use the separate direct bound $2^{1/3}\lambda_B/M\ge B=1.0322$ in the signed Faber–Krahn step. The latter does not follow from the rounded $f$ alone. Both comparisons are tested. The heat comparison excluding $y_1\le.899$ has slack about $1.44\,10^{-6}$.

The four-mode radial projection has overlap above .946 with the ground state. Here $X,Y$ in Section 2 are normalized against the probability measure $s_4^2 dx$. In Section 3 the angular probability is instead $r^2 dx/3$ for the three excited modes. The centroid estimate uses $\sum_{i=2}^4|\langle r/\sqrt3,u_i\rangle|^2=3|\mathbb E_\mu\omega|^2$. For the residual, testing against signed parts costs $\sigma_e/\|v_\pm\|_2$, giving the square root of the sign-mass floor in the denominator. The term $\mathbb E \sigma_e^2$ equals $(3\operatorname{tr}D^2-(\operatorname{tr}D)^2)/15\le2W^2/15$.

The arbitrary unit-vector extension on the common zero set is essential for the stated hemisphere pairing. The resulting enlarged supports contain the actual nonzero sets. Fubini gives complementary volumes almost surely. In the covariance estimate one uses
\[
 \mathbb E m_e(A_e^0-1/2)=
 \tfrac12\mathbb E (m_e-m_{-e})(A_e^0-1/2).
\]
For the strip, $v$ has density $1/2$ and $D_0=(1-c)^3/6$, giving the factor $3/(1-c)^3$. The stated pointwise minorant holds also when the positive part is zero. The final energy factor is $(1+c/2)/(1-c)$. I found no sign or normalization defect.

**Two shorter proofs.** The following replace both subdivision loops in the special argument. The earlier heat and cap calculations are still computer-assisted.

1. Test the upper quarter-disk endpoint $Y=\sqrt{4-X^2}$. If $X\ge1$, then $X\ge.44Y$. Otherwise $Y\ge2-X^2/3$ by squaring. With $t=X-1/2$ the required difference is bounded below by
\[
 22223/1500000-33t/625+(43/25-t/3)t^2.
\]
Since $|t|\le1/2$, replace the quadratic coefficient by $3/2$. The discriminant is negative. The other endpoint $Y=0$ is immediate. This removes 2,000 intervals.

2. Write $H=\rho+L((4-\rho)/3-\rho)$, $J=3(B-.904)(L-1)$, $V_0=36/(5(1-c))-a_1$, $D_*=3W(1/\sqrt5+\sqrt{2/(15m)})/(4B)$. In terms of $b$ the final difference is
\[
 \frac{f^3}{(H-Jb^2)^3}-\frac12-D_*\sqrt{V_0+a_1b^2}
  +\frac23 X_0-\frac{13}{12}Y_0-Y_0b .
\]
The denominator is positive on the required range since $H-.14(L-1)>0$. Both nonlinear terms are convex functions of $b^2$ including their signs. Tangents at zero give $P-Y_0 b+T b^2$ with
\[
 P=(f/H)^3-1/2-D_*\sqrt{V_0}+2X_0/3-13Y_0/12,\qquad
 T=3(f/H)^3J/H-D_*a_1/(2\sqrt{V_0}).
\]
Arb gives $P>.0054$, $T>.078$, $0<Y_0<.0214$. Completing the square gives a lower bound above .0039 throughout. This removes the other 1,400 intervals.

**Remaining checks.** The original six-dimensional certificate passed at 260 bits. My alternate cap calculation uses the earlier incomplete-beta and integration routines at 540 by 900 subdivisions. All five majorants passed with minimum angular-grid slack above $5.6\,10^{-5}$. The narrowest heat comparison in the four other exceptional cases is about $7.72\,10^{-7}$ at $k=5$. The high Gaussian multiplier polynomial follows by terminating the recurrence at degree four. I reviewed the original large-index and heat interpolation code without writing a separate full implementation.

## Reproduction

From the research root run the following with assertions enabled and python-flint, NumPy and the project dependencies available.

~~~sh
python3 python/check_six_shift.py 260
python3 python/certify_three.py
python3 python/check_three.py
python3 python/audit_six_three.py
~~~

The strongest remaining review would be an independent reading of the new hemisphere argument and of the multiplier interpolation, together with a separate implementation of the latter. No conclusion here concerns the zeta conjecture or the other manuscripts.

## 4. The threshold at the end of the second shell

Additional review of [the threshold note](shift-threshold.md) 392a54a248087512 and [its checker](../python/certify_shift_threshold.py) 51344a5d779d6a98.

**Accept the sign proposition, narrow the title and conclusion.** On the ball the second eigenvalue has multiplicity $d$ by separation of variables and Bessel interlacing. The displayed difference for $e_{d+1}-e_1$ is correct. The original checker passed. The alternate script uses the power series for $2^\nu\Gamma(\nu+1)x^{-\nu}J_\nu(x)$, bounded between its partial sums through degrees 201 and 200 in $x^2$. The terminal terms decrease by the checked ratio. We scan in steps of two from $\max(2,\nu)$, using the same Sturm spacing justification as in the planar heat proof. Gamma factors use half-integer products. Direct interval comparisons at 440 bits confirm every sign from 2 through 150, with $+.1676049$ and $-.098835$ at 35 and 36 respectively. This avoids deciding the sign from converted floats.

**A simpler tail proof.** The Payne–Pólya–Weinberger estimate used by Claude has the correct direction and constant. For the ball take the normalized radial ground state $u$ and the orthogonal trial functions $x_i u$. Each has Rayleigh quotient $\lambda_1+1/\int x_i^2 u^2$ by the ground-state equation. Radial symmetry and $d=-2\int u x\cdot\nabla u$ give
\[
 \lambda_2-\lambda_1\le d/\int |x|^2u^2\le 4\lambda_1/d .
\]
Stirling's lower bound and $e^x\ge1+x$ then give precisely the sufficient comparison in the note. The Qu–Wong decimal constants can be omitted altogether. The radial trial function $(1-|x|^2)^5$ gives, by beta integration,
\[
 \frac{\lambda_1}{p^2}\le
 \frac{100\,\mathrm B(p+1,9)}{p^2\,\mathrm B(p,11)}
 =\frac{10(p+10)}{9p}.
\]
At $p=75$ this is $34/27<1.260$, below $2e^{-2}(75/76)\log151>1.340$. The left side of the comparison of bounds decreases and the right side increases. This proves the infinite tail independently of the Qu–Wong estimate. I did not verify the original Qu–Wong theorem directly.

**Limits of the result.** The threshold script's docstring advertises an all-index test up to a dimension D0, but no such test is present in the reviewed version. The proposition proves failure for every $d\ge36$ using just $k=d+1$. Its positive signs for $d\le35$ do not imply that the ball minimizes its own excess at $k=1$ over all indices. They imply still less about other shapes. Remove the unsupported inference in the last paragraph or state it as a conjecture. A precise title would be “The second shell of the ball rules out the first-eigenvalue shift from dimension 36.” With the dimension-six candidate included, the current unresolved range of the program is 7–35. None of the three reviews establishes which domain or shell gives the actual optimal constant in the excluded dimensions.
