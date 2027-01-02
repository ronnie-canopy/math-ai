# Adjacent ball comparisons at all times in every dimension

1 January 2027. Prepared for Lotfi Hermi. [Draft](../papers/ball-heat-low-dimensions.pdf) and [source](../tex/ball-heat-low-dimensions.tex), SHA-1 ebdbdb65bd6063c6ed55e9911c35ac31eb5ac0e6. Candidate proof, pending independent review.

[Theorem 13.1](../papers/ball-heat-low-dimensions.pdf#page=24) gives $S_d(t)=d(d+1)\log(H_{d+1}/H_d)/t>1/5$ for **every** $d\ge1$ and $t>0$. [Theorem 12.1](../papers/ball-heat-low-dimensions.pdf#page=21) gives $S_d(t)>1/4$ from dimension 96. Whether $S_d(t)>4$ everywhere remains open. See the [new proof and review points](#averaging-over-the-excursion).

## Which steps need a computer?

[Section 5](../papers/ball-heat-low-dimensions.pdf#page=6) compares two Brownian bridges on the same probability space. For $d\ge3$ the normalized trace increases by at least $t/(5d(d+1))$ up to time $1/1000$, extended to $1/400$ for $d\ge12$, $1/120$ for $d\ge32$ and $1/50$ for $d\ge64$. The infimum over dimensions of the increase times $d(d+1)/t$ tends to 4. This is a sharp limiting lower bound. No uniform upper asymptotic is asserted. Section 6 gives strict increase from $d/3$ onwards by comparing radial Rayleigh quotients. Section 10 improves the starting time. These arguments are analytic. [Section 11](../papers/ball-heat-low-dimensions.pdf#page=18) gives constant thresholds with a finite rational polynomial check. [check_ball_uniform.py](../python/check_ball_uniform.py) checks the rounded scalar inequalities of Sections 5 and 10, the exact rational polynomials in Sections 11 and 12 and the interval estimates in Sections 12 and 13.

Theorem 1.1 covers the first pair by hand. [check_heat_23.py](../python/check_heat_23.py) and [check_heat_34.py](../python/check_heat_34.py) check the bounded intervals of Sections 3 and 4. [check_ball_extension.py](../python/check_ball_extension.py) checks the sharper exponential inequality on the intervals below. Run each with the shared Python from this project, assertions enabled. The last program uses six workers and takes an optional lower dimension from 3 to 95. With no argument it runs all four groups. The counts below are for these grouped runs.

| Lower dimensions | Time range | Total log intervals | Zeros | Orders | Lower bound on all margins |
|---|---|---:|---:|---:|---:|
| 3–11 | $[1/1000,d/3]$ | 302 | 122382 | 1406 | 4.53e-8 |
| 12–31 | $[1/400,d/3]$ | 1760 | 534960 | 2940 | 4.80e-14 |
| 32–63 | $[1/120,d/4]$ | 3930 | 843545 | 3698 | 9.08e-17 |
| 64–95 | $[1/50,d/5]$ | 4553 | 1056711 | 4141 | 3.34e-18 |

All four programs passed again after Sections 12 and 13 were added. The four groups contain 93 adjacent comparisons and 10,545 log intervals. The smallest certified lower margin exceeded $3.34\times10^{-18}$ for 95 to 96. The margins bound $H_{d+1}-\exp(4t/(d(d+1)))H_d$ from below on individual log intervals. Some orders occur in more than one group. SciPy locates brackets. Arb evaluates signs directly or provides two seeds for the integer recurrence in Section 6. The invariant norm there controls all rounding errors. Sturm comparison excludes intervening roots. A final bracket beyond the cutoff can certify the last gap when the direct test is too coarse. Higher orders start beyond the cutoff. The log windows overlap by 0.001. The 32-term Taylor estimates charge a two-sided Cauchy remainder and the omitted lower-dimensional trace using the free kernel at quarter time. Each worker checks that its serialized coefficients enclose the original balls.

A previous full direct-sign check for ordinary ordering covered dimensions through 32. In the run through dimension 64 I compared 72 more recurrence signs with high-precision direct Arb evaluations at the first, middle and last root brackets in twelve orders up to 1835.5, with cutoff 1883. All agreed. The two highest groups have no independent full direct-sign replication. The fourth group ran separately, using the same interval and summation code as the previous run.

## Review of Sections 5 and 6

Check especially that the time of contact is selected using all coordinates. Only the original bridge maximum is independent of the transverse process. The Gaussian estimate bounds the transverse displacement at the new contact by 0.374205 in expectation with the good-event indicator. The normalized cost of excluded paths is below 0.00001. Deleting a coordinate gives an upper bound on the smaller radial integral. The final rounded margin exceeds 0.0242 in units of $12t/(d(d+1))$.

For $d\ge32$ the contact time is invariant under rotations of the transverse bridge. Spherical averaging therefore controls the fourth moment of a deleted coordinate even though the selected time depends on the bridge. The new proof keeps the factor $(1-hz/d)^{d-1}$ in the linear cost, uses $w\le V$ and separates $V$ from $M$ by independence. Integrating the tangent bound on the tail gives both moments. The resulting lower margins exceed 0.0355 and 0.0185 for the two rows. Claude checked the earlier version through 64. The new weighted proof awaits review. The estimate for $V$ follows by a Gaussian mixture of exponential martingales. At $v=1$ the tail bound is independent of $h$, so this argument uses $h^2\ge .06$ and the preceding estimate below that point.

[Pitman and Yor, pp. 3–4, equations (2)–(5) and Theorem 1](https://projecteuclid.org/journals/electronic-journal-of-probability/volume-4/issue-none/The-Law-of-the-Maximum-of-a-Bessel-Bridge/10.1214/EJP.v4-52.pdf#page=3) give the space-time transformation and distribution of the maximum $\sqrt{dV}$. Their formula concerns a bridge pinned at the origin. Our trace averages over starting points and the proof also needs displacement at the selected contact. Priority for the comparison remains open.

The earlier computation through dimension six used 322841 roots for its largest cutoff alone. The common starting time explains the reduction. Claude independently checked the contact argument and reproduced all nine original margins through dimension 12 by a second numerical method before the stronger tests were added. The intermediate intervals for the stated finite pairs still use the computer.

## New analytic proof of the eventual gap

[Theorem 1.5](../papers/ball-heat-low-dimensions.pdf#page=1) gives a single, unspecified threshold above which
\[
 \log(H_{d+1}/H_d)>4t/(d(d+1))
\]
at every positive time. The [earlier proposal](heat-gap.md) reached the same conclusion via a vertical expansion, individual Bessel zero asymptotics and a separate very short time calculation. The new proof needs none of those three steps. It uses the angular saddle of [the intermediate-time argument](heat-middle.md) and the radial expectations in the earlier gap note. No finite starting dimension follows. The separate finite certificates above end at 95 to 96. Section 12 covers all later pairs with a smaller constant.

### What to check

1. [Theorem 7.1](../papers/ball-heat-low-dimensions.pdf#page=11). Removing the angular offsets in the multiplicity formula gives the continuum denominator by gamma duplication. The two endpoint factors in the symmetric sum are essential. Omitting the second one would change the first correction. The factor from the constant potential is exp(3x/d). For bounded times (7.1) now gives the expansion directly. Its slope at zero is −1+6/d−5/d². Expanding about 1/6 instead of the exact mean contributes 2t to the first correction.
2. [Theorem 8.1](../papers/ball-heat-low-dimensions.pdf#page=13). The two traces give a conditional mean for the integral Q of the squared excursion given area A, namely 6A²/5. The extra independent exponential is the height of the minimum, and its first two moments enter both identities. Under the tilt the Gaussian integration by parts inequality supplies a strictly positive margin proportional to h on bounded intervals.
3. [Theorem 8.2](../papers/ball-heat-low-dimensions.pdf#page=14). The survival integral identifies the correction. For uniform errors use the shorter interval of bridges crossing the boundary, with the free radial kernel on the half-line. The extra factor h in this interval makes the remainder O(h³/d³). A bound only of order d⁻³ would be insufficient at zero.
4. [Section 9](../papers/ball-heat-low-dimensions.pdf#page=15). Compare the same excursion at both dimensions. Convexity gives d log I_d ≥ (d+1) log I_{d+1}. The negative contribution of the radial power is then paid for by the angular trace derivative estimate. The estimate is used only with I_d ≤ 2. Larger values cost exponentially little by comparison with the unnormalized sum. Check the logarithmic radial derivative separately on the last interval.

### Tests and scope

The [uniform checker](../python/check_ball_uniform.py) verifies the moment elimination and integrated coefficient symbolically. It encloses direct angular sums by bounding the remaining series with a decreasing term ratio. The tests sample the small-time slope in three dimensions, the bounded-time coefficient at 0.05, 1 and 5, and the growing-time log difference at four values of u and three dimensions. Dropping the −5/d² term fails the small-time test as expected. At u=0.5, d=1024 the leading angular rate misses the direct difference by 19.3% of that rate. Including the first correction reduces the discrepancy by more than a factor of 20 at all twelve growing-time samples. No sample proves the uniform expansion.

[Richard, Theorem 1.2, p. 6](https://arxiv.org/pdf/math/0503198#page=6) gives a joint moment recursion encompassing A and Q. [Belloni and Robinett, (11)–(12), p. 4](https://arxiv.org/pdf/1007.1623#page=4) record the two half-line matrix elements. [Janson, pp. 83 and 86](https://arxiv.org/pdf/0704.2289#page=7) supplies the bridge representations. A conditional expectation can also be characterized by all the mixed moments, so no separate priority claim is made. Claude rederived Sections 7–9 before the addition of the second proof below. Human review is pending.

### Mixed moments from Dyck paths

[Nguyen The, Theorem 3.2, equation (3.1), p. 706](https://doi.org/10.1017/S0963548304006339) gives the recurrence and moment normalization. Its first two rows imply the conditional identity directly, as shown after Theorem 8.1. The impulse for the second row comes from the next entry of the first row. Symmetry of the convolution then gives $5A_{r,1}=2(r+2)A_{r+2,0}$. The checker verifies the first 50 cases with rational arithmetic. This link to earlier results limits any novelty claim for the identity. The spectral argument gives a separate proof.

## The scaled gaps on a common short interval

[Theorem 1.6](../papers/ball-heat-low-dimensions.pdf#page=2) and [its proof](../papers/ball-heat-low-dimensions.pdf#page=16) concern $S_d=d(d+1)\log(H_{d+1}/H_d)/t$. At sufficiently small times this sequence decreases strictly to $D(\sqrt{24t})>4$. For each fixed order the forward differences have alternating signs on a possibly smaller interval. No explicit common endpoint follows. The scaled gaps reverse order at some later times, even for the first two indices. This does not refute $S_d>4$.

[Vassilevich, equation (5.32), p. 51](https://arxiv.org/pdf/hep-th/0306138#page=51) gives the classical curvature contribution at each fixed dimension. Its logarithmic conversion gives the coefficient $1+(17/8)(1/d+1/(d+1))$ in units of $\sqrt{3\pi t}$. A remainder depending arbitrarily on dimension would not establish Theorem 1.6. The new argument retains an arbitrary fixed number $N$ of terms in Sections 7 and 8. For difference order $k$ take $N=k+3$. After scaling, the error is $O_k(d^{-k-2})$ against a leading term of order $d^{-k-1}$. Check especially the angular moment bound of order $2N+2$, the extra factor of $h$ in the outside integral and the successive limits at fixed dimension used to determine $c_2$. The checker verifies the coefficient, differences through order eight and the first large-time reversal. These checks do not establish the uniform expansion. Priority remains open.

## Explicit comparison for large times

[Theorem 10.1](../papers/ball-heat-low-dimensions.pdf#page=17) gives the sharp factor from $d/4$ for $d\ge32$, from $d/5$ for $d\ge64$ and from $d/6$ for $d\ge256$. The proof uses the logarithmic radial derivative and the prefactor estimate. It has no dependence on the asymptotic error constants or the interval sweeps.

The key change is to shift the degree in the average of $l/(l+d-3)$. The shifted fraction cancels the lower bound on the multiplicity ratio exactly. Its concavity then gives a constraint on the mean angular degree. The half step in Bessel order pays for increasing dimension, while the full step controls the angular shift. Both averages use dimension $d$. Subtracting a small multiple of the logarithmic constraint keeps the radial contribution positive. Check in particular the sign of this subtraction and $(C-rB)A>4/3-r$.

Arb bounded all six endpoint minima from below. An independent 60-digit mpmath calculation using bisection on the derivative gave the same values to 16 significant digits. At the left endpoints they were 0.02414582, 0.00194905 and 0.00059122, rounded down. As a negative control the second row at $p=2$ gave −0.04897. That row alone cannot establish $t=d/6$ at dimension 64.

Section 11 now replaces the upper endpoint $d/5$ (or $d/6$ from dimension 256) by $8$ for every remaining dimension. The universally sharp exponential factor remains a stronger question. The short-time proof supplies an additive bound and a limiting coefficient. The finite certificate supplies the exponential factor only on the listed time intervals.

The [Lean file](../lean/PaperSteps.lean) passed for 18 declarations overall, including selected algebra and inequalities in the namespace Balls. The new gap ordering has no Lean proof. The formal results take the underlying integral or path relations as hypotheses where indicated. They do not prove the whole paper or Sections 10–13.

## An upper endpoint independent of dimension

[Theorem 11.1](../papers/ball-heat-low-dimensions.pdf#page=18) gives strict increase from time 8 and the sharp factor from time 13 for $d\ge96$. Combined with the existing comparisons this proves strict increase for **all** $d$ at $t\ge8$. Both times are sufficient thresholds. Neither is claimed optimal.

[Equation (7.1)](../papers/ball-heat-low-dimensions.pdf#page=11) expresses the shifted angular trace as a truncated power averaged over a sum of independent gamma variables. The law is half of $S_n$ in [Pitman and Yor, pp. 292 and 308, formula (77)](https://doi.org/10.4153/CJM-2003-014-x), with their parameter $\alpha=1$. The spectral identity follows by taking a Laplace transform in reciprocal time. No priority claim for the identity or the comparison. The identity also replaces the earlier order-dependent matching at very small times in Section 7. With Theorem 11.1, the bounded-time argument at $T=13$ suffices for the eventual theorem.

For review, check the direction of the covariance inequality after truncation, the change of gamma shape with the two explicit parameters held fixed, and the separate case $p\ge15/4$ where the prefactor matters. The comparison takes the partial derivative of the sphere trace at fixed $w$ before differentiating along $w=tI_m$. The [checker](../python/check_ball_uniform.py) reconstructs the first correction and the infinitesimal moments symbolically. It verifies 55 rational Bernstein coefficients in each of six rectangles on [p. 20](../papers/ball-heat-low-dimensions.pdf#page=20). The minima exceed .011, .19, 1.26, .028, .22 and .83 respectively. The constant coefficient test fails at times 7 and 12 as expected. No new sweep over dimensions is involved.

As a diagnostic, numerical inversion by the de Hoog method agreed with independent spectral sums to relative error below $10^{-52}$ for $m=96,119.25$ at $w=8,13,m/5,5m/16$. Direct numerical derivatives exceeded the claimed lower bound at these eight points and the corresponding points for $m=200,1024$. These samples do not certify the argument. The existing large finite certificate is unchanged.

The [zero-path calculation](../papers/ball-heat-low-dimensions.pdf#page=21) explains the next difficulty. For fixed $t<15/2$ even ordinary ordering fails near the zero path in high dimension. For the sharp factor the corresponding obstruction starts below $25/2$. The averaged trace can still increase. Section 12 retains the signed radial contribution and uses the second moment from Theorem 8.1 to compensate for the loss near zero.

## Averaging over the excursion

[Pages 21–23](../papers/ball-heat-low-dimensions.pdf#page=21) give the argument for all $d\ge96$. It does not need any numerical threshold from a large-dimension asymptotic expansion.

1. Equation (12.2) uses a single polynomial on the rectangle $0\le z\le1$, $0\le q\le1/96$. Of the 45 Bernstein coefficients, two vanish and the least positive one is $5/6912$. The large angular times use the spectral sum. Check that $k\ge .935w$ uses the lowest angular term for $p\ge15/4$.
2. The new variable $b$ depends on the area $A$. The depth $x$ increases with $m$ for fixed $b,E$. The Jacobian and the radial power cancel down to $\exp(-y)$ times a centered integral. Its derivative produces $h^2 A^2/2$ and a nonnegative remainder. When $h\le4$, $x_d\le4$ and $\max E\le2.6$, that remainder adds at least $h^2(Q-A^2)/2$. The restrictions are imposed at dimension $d$ and the estimates hold throughout $[d,d+1]$. New support in the higher dimension helps.
3. After Jensen, return to the **original** depth at dimension $d$. On the rectangle compare with the product of an exponential depth and a tilted excursion. The likelihood ratio is increasing. Positive association follows from the successive radial bridge kernels and is preserved under the particular single-coordinate tilts and restrictions used here. Check this separately from the maximum tail bound, which uses the unconditioned law and monotonicity of the weight. There is no assumption that the full angular weight preserves association.
4. The ten interval calculations give a conditional lower bound greater than 6.35. The tail is less than .00017 and the target is 6.25. The first row keeps the joint lower bound in Theorem 8.1. The other rows use the linear potential. Direct angular sums with the explicit radial Jacobian on 48 deterministic step paths gave more than the predicted increment in every case, including 16 with the squared-height term and four with large angular time. This diagnostic is separate from the proof.

[Section 13](../papers/ball-heat-low-dimensions.pdf#page=24) estimates the radial flux $g$ before its first zero from the boundary. Check the boundary identity $g(1)^2=2\mu/m$ and the sign of the power of $y$ in the logarithmic integral. This yields $S_d\ge16/(d+1)$ for $t\ge d/3$ in the range needed. The first two pairs use existing data with a better planar covariance bound. [Equation (13.1)](../papers/ball-heat-low-dimensions.pdf#page=25) follows by telescoping to the excursion limit and applying Luttinger's inequality to an equal-volume ball.

The constant $1/5$ is a common lower bound. The limiting value at zero is $4$. A proof with that constant would need finer control of the centered radial variance and the tilted moments as $h$ tends to zero. No new claim about priority is made.
