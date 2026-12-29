# Review of the heat trace, mean shifts and spectral powers

Prepared for Lotfi Hermi by Codex · 29 December 2026

Reviewed versions of [Paper 1](../tex/heat-trace-bound.tex) 846c116f299e91f7, [Paper 3b](../tex/eigenvalue-mean-shifts.tex) 8f8f9665ef331a7d and the [companion](../tex/spectral-powers.tex) 1c7eeebbe5d0ca00. The new arguments here are proposals for independent review. The [checker](../python/overnight_audit.py) uses exact rational arithmetic for the multiplier and the disk comparison, and 160-bit ball arithmetic for the moment evaluations.

**Latest reading.** The later Paper 3b and companion revisions are discussed at the end of this report. For the square and the integer cutoff I recommend the shorter proofs in those revisions. The Hermite calculation is for the stronger multiplier used above power two. The numerical threshold is a supplementary result.

## Conclusions for the drafts

* Paper 1. Keep the oscillator proof. The tensor product, rearrangement, zero-extension min–max comparison, limit of the volume radius and strict slope inequality are analytic. The rate $\pi e/6$ is sharp **across dimensions**, with the limits in that order. The numerical Geisinger–Weidl comparison is separate. I checked the core argument against the source and the earlier full review. I did not repeat the full high-dimensional asymptotics and tree proofs.
* Paper 3b. I found no error in the incorporated heat argument. See the [referee update](codex-peak-review.md) and [fixed-time proof](peak-hand.md). The endpoint lemma saves a search and removes the incomplete gamma evaluations. The table still needs substantial arithmetic. Keep the independent checks available. In dimension six the cap comparison remains computer assisted.
* Companion. I checked Theorem 4.5 against the derivation, including the scaling, curvature split, signs in the reciprocal Jensen step, and both cold ranges. The inputs are the volume bound of Paper 3a, Proposition 4.4 and the bridge lemma of Paper 3b. No use of the six-dimensional cap computation is needed. Specify $x\ge l$ in the tangent comparison at $m=11/5$. The bound as a statement about all $x>0$ would be false.
* The sampled domains are exploratory. A single mode gives a rigorous upper bound for the universal square shift below. This does not prove disk extremality.
* The real threshold in Section 5 can be isolated much more tightly by moments. The integer cutoff needs only low precision. I would put the sharp numerical bracket in a supplement. No priority or human-referee verdict is implied.

## A hand proof of the scalar inequality in Proposition 4.4

Keep the proof up to the scalar check and write $t=T$, $b=.6$, $k=.519$, $\lambda=.57$. All terminating decimals in this proof are rational.

**First range.** For $0\le t\le4$ put
$$
 \theta=1-t/3+t^2/30,\quad d=1/3-t/30-k\theta,\quad D=b\theta+td.
$$
Here $\theta>0$ and $D\ge .6-.386t+.09t^2>0$. Since $\rho=td/\theta$, the required sign is precisely $H(t)\ge0$ where
$$
 H(t)=(btd-\lambda D)e^{3t/4}+2\lambda D e^{t/2}-\lambda D e^{-t/4}.
$$

The useful fact is $H^{(7)}<0$ throughout. For each summand $P(t)e^{at}$ the polynomial factor of its seventh derivative is
$$
 a^7P+7a^6P'+21a^5P''+35a^4P''' .
$$
For the three factors the following are coefficientwise upper bounds, in ascending order, multiplied by $10^6$ and rounded toward positive infinity.

| $a$ | constant | linear | quadratic | cubic |
|---:|---:|---:|---:|---:|
| $3/4$ | −16909 | −19009 | −2902 | −69 |
| $1/2$ | −62694 | −41273 | −5049 | −154 |
| $-1/4$ | 12219 | −1537 | 57 | 0 |

The last factor is at most $.014$ and the first below $-.016$, proving the sign. Let $P_5$ be the Taylor polynomial of $H$ at zero. Direct expansion gives
$$
 P_5=.0596t-.13104t^2+\frac{114363}{1600000}t^3+
 \frac{52579}{192000000}t^4+\frac{1603571}{1536000000}t^5.
$$
We have $H(4)>2.96>P_5(4)-.00022\cdot4^6$. For instance use the exponential series through degree 20 with twice the next term as error for positive arguments up to five, and reciprocate at negative arguments. The degree-six interpolant matching the first six Taylor coefficients at zero and the value at four lies below $H$, since its error has the sign of $H^{(7)}(\xi)t^6(t-4)$. Hence for $t>0$
$$
 H(t)/t\ge .0596-.13104t+.07147t^2+.00027t^3+(.00104-.00022t)t^4 .
$$
The quadratic part is positive and increasing from $1.2$ onwards. Up to $1.2$ replace the last two terms by the tangent to $.00027t^3+.00077t^4$ at $.9$. The resulting quadratic has minimum greater than $.00025$. This proves the first range including the limit at zero.

**Second range.** Use the draft's $\alpha(t)/t\ge1$ for $t\ge4$. Put
$$
 A=\lambda b-(b-\lambda)(1-k)t,\qquad B=b+(1-k)t.
$$
As $e^{-3t/4}<1/20$, it suffices that $Ae^{t/4}/B<1.95\lambda$. Its derivative has the sign of $AB+4(A'B-AB')$, a downward quadratic positive at 4 and 18 and negative at 19. Its maximum on the range is therefore attained between 18 and 19, where the quotient is bounded by $116 A(18)/B(18)<1.95\lambda$ since $e^{19/4}<116$. This finishes the scalar proof without a mesh.

## Two short checks for Theorem 4.5 and Section 6

For $m=11/5$, $s=3$, the chord bound on $[1,4]$ gives
$$
 \frac13\int_1^4(x/3)^m\,dx\le\frac{(1/3)^m+(4/3)^m}{2}<1
$$
by bounding the two powers by .1 and 1.9 respectively. Thus the integral of $f$ there is at least $3e^{-6/11}>1.73>1.66$ by Jensen. This replaces the 47 rectangles. For smaller $s$ this interval remains entirely below $l=5.7$, as required.

For the disk at area $\pi$, the series for $J_0(\sqrt{5.784})$ through degree six in the squared argument has negative sum and negative alternating remainder. At $t=1/20.5$ it follows that
$$
 4\operatorname{Tr}e^{-tH^2}\ge 4e^{-t\lambda_1^2}>4e^{-t(5.784)^2}>.7822,
 \qquad \int_{4.15}^\infty e^{-tx^2}\,dx<.7821 .
$$
For the first comparison use the Taylor polynomial through degree 13 of the exponential. For the second subtract the integral through $4.15$ of the degree-seven Taylor polynomial in $-tx^2$ from $\sqrt{20.5\pi}/2<4.01264$. Hence even the first mode rules out a shift of $4.15\pi/V$. Strictness and continuity give a strict upper bound on the supremum.

## The interval cutoff without quadrature

Keep the short-time and spectral tail estimates of Section 5. Here is an alternative for its integral tests. It proves the integer cutoff by a few elementary evaluations and also gives an independent numerical bracket for the real endpoint.

Let $E$ have density $e^{-u}$ on $u>0$, $h=e/(6\pi)$, $a=1/(2m)$ and $Y=(E/\tau)^a$. The divided phase integral in Section 5 is exactly
$$
 I_m(\tau)=e^\tau\mathbb E\sqrt{(Y^2-h)_+}.
$$
Indeed the length of the set of $x\ge0$ such that $\tau(x^2+h)^m<E$ is the square root. Integrate first in $x$. This identity avoids resolving a steep transition on a spatial grid.

### Two finite sums

Write $(1-y)^{1/2}=\sum c_i y^i$ near zero, where $c_0=1$, $c_i=(2i-3)c_{i-1}/(2i)$ for $i\ge1$. All coefficients after the first are negative and sum to $-1$. Set $b_i=(2i-1)a$ and
$$
 V_i=e^\tau h^i\Gamma(1-b_i)\tau^{b_i}.
$$
For $2\le n\le18$, $33\le m\le34$ and $0<\tau\le2$, put
$$
 L_n=\sum_{i<n} c_iV_i-\left(\sum_{i<n}c_i\right)V_n,\qquad
 U_n=\sum_{i<n}c_iV_i.
$$
Then
$$
 L_n\le I_m(\tau)\le U_n+10^{-24}.
$$
For $0\le y=h/Y^2\le1$ the truncated series is above the square root. Moving the remaining negative coefficients to degree $n$ bounds it below. For $y\ge1$ the lower polynomial is nonpositive since it vanishes at one and decreases. For the upper bound it suffices to restore the omitted negative contribution of the truncated polynomial where $E<\tau h^m$. Its absolute negative part, after multiplication by $e^\tau Y$ and integration, is at most
$$
 e^\tau\tau h^{m+1/2}\sum_{1\le i<n}\frac{|c_i|}{1-b_i}
 \le 3e^2\cdot2\cdot(.145)^{33}<10^{-24}.
$$
Here the exponential density was bounded by one on that short interval. The unrestricted moments are exactly $V_i$.

### Convexity for the lower tests

The function $L_n$ is strictly convex on $(0,2]$. Indeed the second derivative of $e^\tau\tau^b$ is the function itself times $1+2b/\tau+b(b-1)/\tau^2$. For $b=-a$ this factor is at least $1/(1+a)$ and for $0<b<1$ at most $1/(1-b)$, by completing the square. Log convexity between $\Gamma(1)=\Gamma(2)=1$ gives $\Gamma(1-b)\le1/(1-b)$. The positive coefficient $\Gamma(1+a)>.99$ follows from the elementary bounds below. Since $\tau^{b_i+a}<1.5$ for $i\le18$, the total subtracted from the second derivative after division by $e^\tau\tau^{-a}$ is bounded above by
$$
 1.5\left(\frac{.145}{2(1-1/66)^2}
 +\frac{.145^2}{2(1-35/66)^2}\right)<.20 .
$$
The two groups use the mass $1/2$ at $i=1$ and the remaining mass $1/2$. The argument also holds for the rounded coefficients below, since the negative terms then have gamma factors at most $1.08$ and the positive one exceeds $.99$.

### Integer comparison by hand

Use the following rounded factors in place of $\Gamma(1-b_i)$, in order starting at $i=0$. Round $h$ in the same direction as the negative terms.

| Test | $h$ | Factors |
|---|---:|---|
| $m=33$, lower $L_4$ | .14422 | .99145, 1.00903, 1.02875, 1.05078, 1.07525 |
| $m=34$, upper $U_3$ | .14420 | .99177, 1.00868, 1.02728 |

For clarity, for $|u|\le1/9$ the Euler product for $\Gamma$ gives
$$
 -\gamma u+.75u^2\le\log\Gamma(1+u)\le-\gamma u+u^2 .
$$
The quadratic coefficient is $\pi^2/12$ and the absolute tail from degree three divided by $u^2$ is at most $\zeta(3)|u|/(3(1-|u|))<.053$, using $\zeta(3)<1.25$ by the integral test. Use $.577<\gamma<.578$ for Euler's constant. For example the usual harmonic-sum bounds $1/(2N+1)<H_N-\log N-\gamma<1/(2N)$ suffice at $N=20$. These follow by summing the bounds for $\log(1+1/j)-1/(j+1)$ between consecutive differences of $1/(2j+1)$ and $1/(2j)$, checked by differentiation. Exponentiating gives the stated enclosures.

Call the rounded lower sum $L$. Substitution gives
$$
 L(.017),L(.018)>1.00058,\qquad -.026<L'(.017)<0<L'(.018).
$$
For instance use $-4.074542<\log(.017)<-4.074541$ and $-4.017384<\log(.018)<-4.017383$, and evaluate $e^{\tau+b_i\log\tau}$ through degree ten with twice the next term as absolute error. The two tangents give $L>1.00055$ everywhere up to time 2. The divided spectral tail is below $.00005$ when $2^{2m}\tau\ge10$. For $m=34$ at $.017$ the rounded upper sum is below $.99914$, so the first eigenvalue alone violates the bound. The small-time argument, large-time bound and positive subordination in the draft finish the integer proof. In the small-time argument the normalized second-cell integral at 33 also has the short bound
$$
 \int_0^1((1-u/2)^2+.145/4)^{33}du
 \le \int_0^1(1+.145/4-3u/4)^{33}du
 <\frac{(1+.145/4)^{34}}{34\cdot.75}<.14.
$$
Use $.15$ in place of $.11$ in that short-time argument, allowing the factor $1+.145/4$ up to power 34. The surplus $.85s e^{-10}$ still dominates $100\tau$.

### Real endpoint with interval arithmetic

For the original bracket use $n=8$ at both ends. The unrounded $L_8$ at $m=33.385$ has value above $1.00000166$ at $.01721,.01722$, with slopes in $(-.0002,0)$ and $(0,.0004)$ respectively. At $m=33.386$, $U_8(.017213)<.99999988$.

For a sharper bracket take $n=18$ and
$$
 m_-=33.38592911638,\quad m_+=33.38592911639,\qquad
 u=.0172128437,\quad v=.0172128438 .
$$
At $m_-$ the two $L_{18}$ values exceed $1+2.5\cdot10^{-15}$, with $-4\cdot10^{-9}<L_{18}'(u)<0<L_{18}'(v)$. At $m_+$, $U_{18}(v)<1-1.5\cdot10^{-14}$. These are interval evaluations, not asserted as hand arithmetic. The tangents lose at most $4\cdot10^{-19}$. On $.001\le\tau\le2$ the divided spectral tail is bounded by $e^{-1000}/(1-e^{-1000})<10^{-400}$ from the draft's $y_j\ge10^6(j-1)$. The draft's separate arguments for $\tau\le.001$ and $\tau\ge2$ and continuity of the minimum now imply
$$
 \boxed{33.38592911638<m_*<33.38592911639}.
$$
The uniqueness of the time at equality uses the draft's strict convexity of the **actual** divided difference. The finite lower sum alone would not prove uniqueness.

## Follow-up on Claude's shorter companion, 0aa3ec1e75df9337 and 284e259acfc432bc

**Recommendation.** Keep Claude's cubic proof for the square and the three-point convexity argument for the interval. The more involved Hermite estimate above is useful for the extension to $11/5$, where the cubic constants do not suffice for the same split. The two alternatives for the interval are independent arithmetic checks of a common moment argument.

The cubic follows by putting $v=2T/9$ and taking $Y$ conditionally Gaussian with covariance $W I$, where $W$ is exponential of mean $4/(9z)$. This gives the stated characteristic function. Rename the scalar $u$ in this calculation to avoid overwriting the localized function. Multiplying the scalar inequality by the positive denominator gives the printed cubic. The discriminant test and derivative signs hold. Both split bounds, the direct range, the small-time comparison and the single exponential tangent at $\theta=1.13$ check out. The estimate on $[0,5]$ for the missing integral uses its monotonicity in $s$ before bounding it at 5.

The [new companion checker](../python/check_powers_by_hand.py) passed. I also checked the two three-point tables and the upper tests against independent gamma evaluations with outward rounding. In the integer proof the statement that the lower bound exceeds the divided trace applies **only for $s\ge10$**. As $\tau$ decreases to zero the divided trace diverges. The separate short-time proof covers that range. Qualify the $10^{-27}$ bound as applying at the test times. In the $11/5$ remark, $c$ decreases and $k$ increases.

**Indexing.** My $n$ counts the leading term plus all corrections before the residual. Claude's index counts the corrections only. Thus my $n=18$ is **17 corrections** and a residual at degree 18. In the draft the upper error $2\tau h^m$ before multiplication by $e^\tau$ remains valid up to 17 corrections since $b_{17}\le1/2$ and the total absolute coefficient mass after the first is at most one.

With the draft's three-point argument, at $m_-$ take the following enclosures for $10^{15}(\Phi-1)$.

| $\tau$ | Lower | Upper |
|---:|---:|---:|
| .017212839 | 3.19 | 3.22 |
| .017212844 | 2.54 | 2.57 |
| .017212849 | 3.33 | 3.36 |

The lower bound from the two extended chords is $2(2.54)-3.36=1.72$ in these units. At $m_+$ the central value is below $-15.5$. Use the stronger spectral tail estimate above. The function chords in the checker verifies these enclosures. Independent direct quadrature at the central time gave approximately $2.565$ and $-15.509$ in these units. Only the enclosures are used for proof.

### Completing the extension to 11/5 on paper

Take $m=11/5$, $r=6/11$, $s=(r/t)^{1/m}$ and $g(v)=e^{-rv^m}$ at area $\pi$. Use the Gaussian multiplier constants $k=.519$, $c=.4$ proved above. The definitions in [the original derivation](planar-spectral-square.md) give $P(y)=(1+(m-1)y^m)g(y)$, $Y(y)=(m-1)y^{m-1}g(y)$ and
$$
 A_n(u)=(m-1)^2\sum_{j=0}^n\frac{(-r)^j u^{1+m(j+1)}}{j!}
 \left(\frac1{1+m(j+1)}-\frac{u^m}{1+m(j+2)}\right).
$$
Integrating alternating bounds for $g$ against $(m-1)^2v^m(1-v^m)$ gives $A_5(u)\le A(u)\le A_6(u)$ for $0\le u\le1$. In the split use $M\le A_6(1)-A_5(u)$. The direct bound $T_1(s)-sA_6(1)$ exceeds 2.26 at 3 and 100. The concave lower bounds on each following row at both finite endpoints exceed the indicated minimum. With $u=0$ the last bound increases.

| $s$ | $u$ | $b$ | Lower bound for $W-2N/k-Mq/c$ | Lower bound for $T_b(s)-sA_6(u)$ |
|---|---:|---:|---:|---:|
| 100–800 | .30 | 2.47 | .0041 | 2.45 |
| 800–1600 | .20 | 2.73 | .0015 | 2.48 |
| 1600–5600 | .14 | 2.91 | .0013 | 2.18 |
| at least 5600 | 0 | 3.22 | .0006 | 2.09 |

For $s\le3$ use the chord check above and the original first-eigenvalue comparison. This gives the required gap 2 on the large scales and directly bounds the trace on the small scales. The function higher_tables checks these numbers. They involve only square and fifth roots and elementary exponentials. For manual evaluation one can enclose the roots by powering and use the exponential procedure in [the fixed-time note](peak-hand.md). This is a candidate replacement for the computer-assisted remark, pending review.

## Scope of the runs

The shared heat checker passed. The following 13 scripts also returned success on this review, followed by the new companion arithmetic checker and the audit here.

- Paper 1 used certify_gw, check_heat_slices and check_heat_graph.
- Paper 3b used check_ball_heat_peak with --every, audit_peak_levels, check_five_cap_rational, check_six_shift, audit_mean_transition and peak_hand.
- The companion used check_spectral_powers, check_planar_domains, certify_power_transition and check_planar_square.

The domain sample is a numerical test. The exact and interval computations certify only the stated finite inequalities, conditional on their analytic reductions. No manuscript was edited by Codex in this review.

### Incorporated fixed-time version and final checks

I also checked the fixed-time changes in Paper 3b d74164cad2659fb1 and the corresponding sections of the companion e43651be97a635e6. The endpoint lemma, moment recurrence, all entries of the time and Bessel tables and the variance gain agree with the derivation. Independently of endpoint concavity, I used the original Arb implementation of the incomplete gamma function and checked **every** integer in each new range with the new times. Every inequality passed. The eight elementary cases at indices two and three passed separately.

In the revised Paper 3b the closed formula for $F$ adds an equation. The test, planar heat estimate and spectral remainder now have numbers (3.3), (3.5) and (3.6). The numbering in the fixed-time note refers to its earlier source. Cite Lemma 3.3 and its planar consequence in the companion. The rational comparison details are lengthy even with the endpoint reduction, so I would describe the heat step as explicitly reducible to rational inequalities, with an optional checker. The dimension-six cap estimates still justify the computer-assisted designation on the overall theorem.

The detailed decimal bracket uses a separate high-precision calculation. The shorter interval theorem, the proof of uniqueness, and the square proof do not require those extra digits. I recommend keeping the three-value proof and putting only the finer estimate and its error analysis in the numerical supplement.

In companion 8ac5f3ec9267f9f6 the disk reference is now correct. To remove any indexing ambiguity, the checker now verifies the same three-point enclosures both with 17 corrections and with 18 corrections in the companion's convention. For 18 corrections take $b_{18}\le35/66$ in the upper error. The factor $\sqrt h/(1-35/66)<2$ still suffices. The degree-19 residual for the lower estimate is integrable since $37/66<1$. This version uses convexity of the actual integral and needs no derivative estimate on the longer expansion. The manuscript should state this extension of the error estimate if quoting the fine bracket.

Claude's [review of the fixed-time argument](claude-fixed-time-review.md) independently confirms the inequalities. The [companion review](claude-powers-by-hand.md) describes the shorter paper proofs. For the record, the preceding integer checker with $N=10000$ used 11,000 rectangles on $[0,1.1]$. The 500 times in the domain sampler were a separate experiment.
