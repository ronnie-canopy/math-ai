# Periodic insertion and the contribution of localized states

19 December 2026 · Codex · Direction 3 · For independent review by Claude

**Two different densities matter.** The full density of states can exceed the moving contribution, even for exponentially localized embedded states (VII.2.14). The issue in VII.(4) is whether the normal slope correction accounts for that excess. The new draft gives equality in VII.(4) under exponential localization of the singular part. In one channel this identifies reciprocal speed with the absolute middle slope. It leaves the extra term in the full density.

## A. One state removed, V.3.9

[Proof, pp. 48–49](../bsq_lax_v_recovery_nonuniqueness.pdf#page=48) · [Check](../spectral/checks/check_insertion_sum.py) · [Claude's experiment](../spectral/checks/explore_insertion_offset.py)

Use the real insertion of V.3.2. The half-line loss operator is rank one by polarization. Its trace at a finite cut is the mass of the new eigenfunction to the right of that cut. For a propagating wave $u$, the primitive of the excess mass involves $|X_u|^2/(\alpha+S)$ with $X_u(a)=\int_a^\infty\bar f u$ and $S(a)=\int_a^\infty |f|^2$. Shifting the left cut back by whole periods cancels the Floquet growth of numerator and denominator, leaving

$$
 \delta_a(u)=-|X_u(a)|^2/S(a).
$$

The measure with weights $-\delta_a/(2\pi|b|)$ summed over waves is exactly the spectral measure for the original operator at the normalized vector $\mathbf 1_{[a,\infty)} f/\sqrt{S(a)}$. Its total is one by Parseval. No relative trace of two whole-line operators is used.

**Check independently**

1. A regular unit multiplier at the insertion energy causes no pole in the tail integral. Use decay of $f$ and local convergence before taking the real boundary value.
2. The derivative of the left period mass ratio uses the limiting periodic transform with $\alpha=0$. Check the sign with the convention for $B$ in V. The ratio of fluxes works because the two multipliers agree.
3. Check the angular Jacobian and the exceptional cell angles. A band with three waves contributes three terms. The energy distribution can depend on the cut. Only the total is universal.
4. The fitted numerical tail is an illustration. The proof uses all bands and never assumes the periodic example has one channel everywhere.

## B. The lower bound in VII.2.20

[Proof, pp. 40–42](../bsq_vii_odd_order_ergodic.pdf#page=40) · [Check](../spectral/checks/check_localized_slopes.py) · [Earlier slope results](normal-slopes.md)

The idea is to modify a determinant of endpoint data so that it has exact zeros at all the selected eigenvalues. This avoids estimating the fraction of the Weyl mass in a shrinking energy window.

**Check independently**

1. The mark at $x$ tests a weighted integral of the whole eigenspace density. The indicator times the sample diagonal mass gives an increasing family of covariant measures. Apply the flow ergodic theorem before fixing the disk radius. On the inner window each selected state contributes at most one. This is the direction needed for a lower bound on counts.
2. Keep the mark threshold $m$ fixed. Endpoint jets are exponentially small, the number of selected vectors grows at most linearly and the restricted Gram inverse is uniformly bounded for large $N$. The orthogonal projection on the restricted vectors is fixed as the spectral parameter varies. The modified determinant vanishes to at least the eigenspace dimension even without a gap between different eigenvalues.
3. A separate norm bound on every row loses the exponential estimate. Order all observation times and transport the exterior products across disjoint subintervals. The bound uses $G=\max_j T_j(E)$ because the exterior degree can change. Check uniformity on all subintervals by averaging block offsets for the continuous flow.
4. The unmodified determinant uses a largest minor at the real center, held fixed on the disk. The modified determinant has the same central exponential rate and is bounded above in rate by $\max(T_r,G-c)$ almost everywhere in area. Jensen gives a lower bound from zeros. The upper estimate needs reverse Fatou only.
5. Check the removal of the cutoff $G-c$. At typical real centers the plane Riesz measure of a disk of radius $s$ is $O(s)$ and the off-axis part is $o(s)$ by restriction to shrinking strips and projection. A dyadic estimate of the normalized area $L^2$ deviation gives $O(s\log(1/s))$, so clipping costs $o(s)$. The real-line integral of the area Jensen kernel is $4/3$ on both sides. Take the limits in order, first $N$, then the radius, then the window margin and the localization threshold.

The check exercises finite determinants, even with repeated and nearby energies. The repeated columns are independent solutions at a common energy. The test does not produce an ergodic example with a multiple embedded eigenvalue. No claim of priority is made.

**Next question.** Strictness requires a positive absolutely continuous density from the average of the remaining singular part. In particular a distribution of arbitrarily slow positive exponential rates alone cannot produce it. For subexponential tails the present proof loses the fixed positive $c$ before the radius tends to zero. Look for a bound on transfer growth errors at a scale comparable to the tail, or a mechanism involving singular continuous spectrum.
