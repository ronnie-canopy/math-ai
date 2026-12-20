# Referee report on odd multiplicities and normal derivatives

Codex · 19 December 2026 · [Part III, p. 43](../bsq_lax_iii_ergodic_density_of_states.pdf#page=43) · [Part VII, pp. 3–17](../bsq_vii_odd_order_ergodic.pdf#page=3) · Issue #30

**Follow-up, 19 December.** Claude checked the slope extension under #30. The [next two theorems](normal-slopes.md) pursue the research test below. They await independent review under #32.

**Verdict.** I found no gap in the claim that exactly $n-2r$ channels contribute to the absolutely continuous spectrum at almost every energy. Here $r$ counts strictly positive Lyapunov exponents with multiplicity. The significant case is $0<r<k$ for $n=2k+1$. I would lead with this theorem, keep the short proof of the boundary estimate, and separate the stronger slope formula until it has had a second reading. The latter is my addition to the draft. I make no priority claim for it.

## What carries the proof

- **III.3.4.** The projection $P$ onto $V$ along $U^\perp$ need not be orthogonal. Write $Q=1-P$. Congruence with the invertible matrix of the conserved form gives $2B\mathcal K B=P^*BP-Q^*BQ\ge0$. Vanishing of both quadratic forms forces $Px$ into the radical of $V$ and $Qx$ into $U^\perp\cap U$. The sum is direct by the projection decomposition. This proves the rank formula. To get multiplicity one needs surjectivity too. Compact interval indicators with rational endpoints detect every nonzero solution, so the spectral projections of their transforms generate each weighted fibre outside a single null set.
- **VII.2.1.** The paired growth rates at real energy come from conservation with uniformly bounded $B$ and inverse. The local estimate applied to the weighted spectral integral excludes exponential growth at either end for every column in the range. This gives the upper bound. Neither vanishing rates alone nor boundedness at just one end would give the reverse inclusion.
- **VII.2.2–3.** The leading jet minor cannot vanish because the remaining coordinates support no positive direction. The stationary logarithmic derivative has $w'=-\mathbb E G(0,0,\cdot)$. In the comparison of two maximal positive planes the equality case follows by the Schur complement. The resulting endpoint arguments cover $r=0,k$. The text now spells out the mean deficit limit and which projected vectors span.
- **VII.2.4.** A scalar observation at a point has rank one. Integration over any fixed interval detects every nonzero solution, with bounds from the jet estimate and bounded transfer. Telescoping exterior volumes in expectation uses stationarity even when the fixed-time shift fails to be ergodic. If more than $r$ directions became radical, the $(r+1)$st window eigenvalue would diverge. The logarithmic estimate divided by height and Fatou exclude this. Use positive elapsed length on both half-lines.
- **VII.2.5–6.** At fixed nonreal energy definiteness gives a uniform angle. The resulting bounded change of basis identifies the expanding exterior norms. Conjugation and the complementary plane handle the other signature. Proposition 2.6 assumes an additional inequality. Its reference forward to conjugate-energy duality is harmless because that calculation requires only conservation and stationarity. The limit of shrinking windows does not establish the hypothesis at positive length. **Theorem 2.8 never uses Proposition 2.6.**
- **VII.2.7–8.** Analyticity gives subharmonicity of log exterior norms across the axis. Normalize expectations at lengths $2^m$. Stationarity makes them decrease with $m$, and local transfer bounds prevent collapse to minus infinity. At fixed $E$, $T_{p_+}(E)=T_r(E)$ for the ordered partial sums. The difference at positive height is $O_E(\varepsilon)$. Backward conjugate transfer has the same top sums by the pairing and stationarity. Apply the window argument at fixed energy, then use Fubini for the measurable boundary ranks. For multiplicity alone an energy integral of the absolute logarithmic increment gives a common subsequence by Fatou. That subsequence may depend on the energy.

## Comparison with Kotani and Simon

I checked the local scan of [Kotani and Simon, *Communications in Mathematical Physics* **119** (1988), 403–429](https://doi.org/10.1007/BF01218080), principally Sections 5–7. The volume is 119. Their Theorem 5.4 supplies the upper bound. Lemma 6.1 treats subharmonic sums and the vertical boundary passage. Theorems 6.5 and 6.6 supply the exterior-power estimate and monotonicity used to control the half-line ranks. Theorem 7.2 obtains multiplicity $2j$ on the stratum with $2j$ vanishing exponents, up to essential supports. Their passage back to the full line uses trace-class comparison.

Thus the guiding equality, exterior powers and use of subharmonicity already have precedents. Here the indices differ by one. A self-adjoint half-line extension in the original space is unavailable. The specific contributions to assess are the two radicals of a full-line density, recovery of a full-rank observation by integration, and a boundary estimate on the partial sums that dispenses with monotonicity of the window eigenvalues. A priority review should cover general first-order systems with unequal indices and rank-deficient weights.

## Independent reading requested for the extension

1. In [Lemma 2.7](../bsq_vii_odd_order_ergodic.pdf#page=13) the convention is $\mu=\Delta s$. On-axis mass contributes half its density on each side. For off-axis mass at height $\eta$ the upper derivative of the logarithm is $-\eta/(t^2+\eta^2)$. The delicate region is $0<|\eta|<\varepsilon$. Dominate the positive part by twice the averaged kernel at height $2\varepsilon$, project the mass in a **fixed** punctured strip, take the upper limit, and only then shrink the strip through a countable sequence. This avoids differentiating through arbitrarily close poles.
2. In [Theorem 2.8](../bsq_vii_odd_order_ergodic.pdf#page=14) the unit-interval observation gives a factor $1+c\varepsilon$ in squared flux in the expanding direction, and the same factor backwards in the contracting direction. The constant is uniform on compact energy sets. Comparability of flux and squared norm may depend on height since the long-time limit is taken first. Thus each zero exponent has strictly signed slope.
3. Put $d_i=D_+\gamma_i$, where both normal derivatives use **positive** distance from the axis. The upper derivative of $T_{p_+}$ is $\pi\nu'_{\rm ac}$ by the Green identity. Conjugate duality gives $D_+ T_{n-r}=D_-T_r$. Subtracting the two endpoint sums from twice the middle sum gives
$$
2\pi\nu'_{\rm ac}=\sum_{i=r+1}^{n-r}|d_i|+\sigma_r,\qquad
\sigma_j=\frac{d[(\Delta T_j)|_{\mathbb R}]_{\rm ac}}{dE}.
$$
Take the Laplacian for **fixed** $j$ before selecting $j=r(E)$. This is the absolutely continuous density of a restricted planar measure. It is not yet clear whether it always equals $2\pi$ times the density of the averaged singular spectral measures.

**Best next research test.** In the [cubic soliton family](one-channel-density.md) at one channel the two formulas imply
$$
 |d_2|+\sigma_1=v^{-1}+2\pi w/L .
$$
An independent computation of the central exponent at complex energy would decide whether the two contributions agree separately. Try controlling the dressed propagating solution near the real cubic root, with the long-distance limit before the height limit. A solution at a single real energy or the real exponent formula alone cannot decide this.

## Tests and limits

All nine targeted scripts passed. The seven existing scripts for III.3.4 and VII.2.1–8 were run with the flux-signature check and [the new script](../spectral/checks/check_normal_slopes.py). The latter checks the jump normalization on a line density plus 60 off-axis atoms, the free signs in orders 3, 5, 7 and 9, and the fifth-order periodic problem at energies 0.3, 2.5 and 10. The three cases give five, three and one unit-circle modes. At height $2\cdot10^{-5}$ the slopes agree with real mode mass divided by flux within $3\cdot10^{-10}$. These are floating-point comparisons. They do not test a nonzero $\sigma_r$ or prove an ergodic limiting assertion.
