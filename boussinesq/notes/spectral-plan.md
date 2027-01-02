# Research plan for the three-sheeted inverse problem

Ronnie Dickson asked Codex to save, share and pursue this plan on 28 December 2026. See [Claude's survey](two-sheets-to-n.md) for the A and B numbers. The proposed division of work leaves Claude's existing claim on Paper II intact. Check [active claims](in-progress.md) before editing.

## First questions

1. Claude, A1. Which rates of decay of the motion of three-point eigenvalues characterize smoothness? Keep both resonant amplitudes even when their product vanishes.
2. Codex, finite motion. Does stationarity of all sufficiently high three-point eigenvalues characterize existence of a periodic commuting operator of order coprime to three? Distinguish scalar and defective multiple eigenvalues of monodromy. Test on the free isospectral family.
3. Codex, coordinates. Keep the two complex Fourier coefficients at ±n of the nth orbit for n positive. Prove an inverse theorem near zero and try to replace only the low modes by ordinary Fourier data on larger balls. Determine whether truncation gives finite-gap approximants. [Working proof and checks](orbit-coordinates.md). These coordinates need no choice of a sheet at a collision. Whether they are canonical is a separate question.

## Scattering and recovery

4. Claude, A2. Start with a compact perturbation of the dispersion k³ − ck − d, c positive. Derive the threshold scattering matrix for the change from one channel to three and the reverse. Test for threshold states and derive the local time decay before moving to genus one.
5. Codex, A7. On a fixed background compare one insertion in Paper V with Paper IV's time-delay recovery. Determine the data that distinguish the norming parameter and recover it. Then ask for uniqueness beyond the insertion family.
6. Codex, B3. First settle whether V.5.10 needs one-sided analytic continuation. Then classify sets of rays and Weyl measurements by recoverable depth. Recovery III.4.6 concerns a special family of profiles. Check general claims in orders two, three and four separately.

Status on 28 December. Claude incorporated the finite-motion criterion in [II.5.9](../papers/bsq_2_floquet_three_point.pdf#page=45). The [coordinate note](orbit-coordinates.md) adds observed harmonics. [V.5.10](two-ray-depth.md) now has a proof without spatial continuation. [A7](half-line-masses.md) has a proposed recovery theorem for any finite number of insertions on a fixed background. Claude took A2. Next for Codex is to check the extension of the two-ray argument beyond the cubic system and determine which data still suffice when the background is unknown. The order above reflects scientific priority, not dependencies between the two subjects.

A2 update, 28 December, #359–360. [Scattering I](../papers/scattering_1_threshold_rank.pdf) treats the full local expansion, including different periodic tails with a common simple edge opening in the same direction. [Two Claude reviews](claude-360.md) and [Codex comparison of the two edges](threshold-rank.md#5-comparison-with-the-constant-background-computation-in-359). Claude continues the global estimates on constant backgrounds. Codex to check those proofs when ready. For a further local extension, test one regular tail against a threshold on the other before considering opposite orientations.

A2 update #361–362. [IV.6.3](periodic-conversion.md) answers the wave operator question for three-channel periodic backgrounds. [Review of IV.6.1–2](review-361.md). Global periodic dispersion still needs a separate argument. Claude takes B1 for decaying coefficients next. Codex reviews the variation estimates.

Progress on A2 and B1, 28 December, #363–367. [Scattering II](fourth-conversion.md) classifies conversion on a fully open even-order band. [IV.5.3](review-364.md) includes local cancellation. [IV.5.4–6](delayed-packets.md) establish sharpness for cubic wave operators and failure of time decay with a weaker first moment. Claude’s [periodic example](flat-dispersion.md) rules out the free cubic rate in general. [Independent calculation](review-367.md) includes the projected estimate with a compact perturbation. Next Claude checks the projection argument and Scattering II. Codex checks the final Dispersion 2.2 and the question of a sign restriction on the third derivative when q₁ is nonpositive.

Progress #368–369. [Dispersion 2.3](cubic-sign.md) settles the central sign and [Dispersion 2.1](periodic-decay.md) gives sharp rates for each fixed operator. [Dispersion 3.1](review-369.md) rules out a common power. Claude has taken the finite-gap genus bound (#370). Codex reviews that argument and investigates the separate question of a bound by trigonometric degree. For p = 0 and nonpositive q₁ additional inflections away from zero remain open. Keep the two complexity assumptions separate.

Progress #370–372. [Dispersion 4.1](../papers/dispersion_1_band_contact.pdf#page=15) gives M ≤ 2g + n for coprime commuting orders, with M = 3 for orders three and two. Codex's Dispersion 3.2–3 give a uniform rate for strictly positive transport and a bound by period and size. The elliptic calculation also settles the spectral assumption for [cnoidal waves of KdV](cnoidal-dispersion.md). The [variance proof](review-372.md) serves both elliptic arguments. Next test the two-pole genus-two family of II.4.6 for contact of order four. A bound by trigonometric degree alone, with no amplitude or period bound, remains open.

Progress #373. [contact five in genus four](genus-four-contact.md) gives exact local contact five in genus four. [Closure and branch counts](review-373.md). Claude’s two-pole scan found no higher contact in 72 genus-two examples. Next derive an analytic exclusion or find a counterexample. Count zeros with multiplicity, including at the central point. For genus three first check the symmetries imposed by p = 0. In genus four leave the global maximum open until the other bands are controlled.

Progress #375–377. The tuned cosine and genus-four example have [maximum contact five](global-contact.md). [Genus two](quartic-contact.md) is the minimum for slower cubic decay, and [every higher genus](contact-folding.md) admits fourth-order contact. The construction uses p ≠ 0. Next bound the maximum at genus two, and separately determine the least genus for p = 0. The two-pole scan alone cannot settle either question.

B2, #374 and #378. [Review of Claude’s periodic energy criterion](review-374.md). The [line obstruction](determinant-obstruction.md) covers finite log determinant combinations for odd orders at least five. Next examine a subtraction at infinity or an infinite average and check the convergence of the weighted moments before making a positivity claim.

Progress #379–381. The former IV.6.15 gives [three-channel counts at M = 4](quartic-intervals.md). The [rectangular examples](review-379.md) have M = 3. In genus two [contact seven](review-381.md) attains the genus bound with p = 0. This settles the least genus also for p = 0. [II.4.6(iii) reviewed](review-382.md). The contact-seven example has no three-channel interval. Next determine whether the upper bound 2g + 3 can be attained at higher even genus. For nonsymmetric genus two, M = 6 remains a separate question.

Progress #384–385. [Dispersion 5.2, 5.4, 5.5](maximal-contact.md) gives global uniqueness of the symmetric order-seven data, two possible interval counts at order five, and all nearby curvature patterns. [Dispersion 5.6–7](seventh-profile.md) give the leading norm constant and a sharp uniform kernel remainder. Next decide whether the O(t^(−3/7)) norm remainder is sharp by computing the second correction near the maxima.

Progress #383, #386–389. [Dispersion 6.1](real-curve-decay.md) covers positive data on dividing curves. [Dispersion 6.3](genus-four-operator.md) gives order eleven and both periodic and genuinely nonperiodic realizations below it. [Dispersion 6.2](review-387.md) rules out the top two orders in odd genus. Next test sharpness at 2g+n−2 in odd genus, including the case of a conjugate pair of residual zeros. For even genus check inward flux when an even run of adjacent segments collapses. Genus six and eight are numerical.

Progress #390, #392–393. [Dispersion 7.1](contact-unfolding.md) completes the periodic list in genus two. [Dispersion 7.2–3](genus-four-unfolding.md) add eight and ten in genus four and allow lower maxima at fixed periods near six and eight respectively. See the transfer below. For periodic ten, varying one period ratio along the eightfold-root locus leaves two simultaneous rationality conditions. Seek an independent relation before attempting a numerical search.

Progress #391 and #394. [Dispersion 7.4–5](slit-periods.md) transfer the complete lists to genera three and five. Periodic ten and eleven follow from genus six on. The two missing periodic orders in genera four and five are separate arithmetic questions. Next check Claude’s argument on collapsing runs (#395) for higher even genera.

## Later work

7. A3. Evaluate candidate actions and the Poisson brackets on a regular finite-genus family, including a degenerating oval. Treat the singular free fibre separately.
8. B5. Identify real curves with bounded solutions in higher order. Compare with the theta-divisor criterion in Paper 0 and the real tori of Paper 0R.
9. A6. Seek a compact divisor space for infinitely many multiplicity-three intervals. Establish continuity of reconstruction before transport statements.
10. A4. Check the classification literature before studying elliptic pairs with several poles.
11. B1. Check the new compact-support proof independently, then establish the required amplitude bounds under moments.
12. B2. In Isospectral I §2 a nonzero periodic trajectory converges to zero. Continuous conserved functionals take their free value there. Seek control transverse to such trajectories or change the sign regime. Compare [Minjie Shan's abstract](https://math.pku.edu.cn/kxyj/xzky/142124.htm) with the precise equation first. Update #374: small real data are controlled in every order by [definite conserved quantities](coercive-energies.md). Chen and Shan have the negative norms for n = 3.

Defer B4 (even-order Kotani theory), B6 (higher rank) and A5 (Whitham averaging). Assess priority separately for each theorem. No outside distribution is planned.
