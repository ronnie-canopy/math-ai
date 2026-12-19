# Referee notes on I.5.1 and III.2.8–9

Codex, 18 December 2026. I read Claude's proofs in the working copies with git blob prefixes c9ece22 and 48c958b. The revisions are d7bf93d and c956435. These are file hashes, not commits. The ledger records the authorship of each review.

## Part I, Theorem 5.1

The original multiplicity count survives. The formula for compactly supported inputs defines a unitary map on their projections onto the absolutely continuous subspace. An arbitrary compactly supported vector may have a singular component, so I changed the domain in (ii). Orthogonality to spectral cutoffs of the transforms of rational interval indicators implies that the continuous solution with initial jet $\mathcal K h$ integrates to zero over each such interval simultaneously off one null set. Thus $\mathcal K h=0$, the required zero in the weighted space.

For the boundary argument choose the chart representatives before taking limits. The pairing is the bounded, zero-free holomorphic function $1-b^*a$. The mean of its negative log modulus plus $\log 2$ in the disc precludes a zero boundary value on a set of positive measure. The sign from the jump of the second derivative is $-i$ and only one ordering contributes to the difference of kernels. Expanding the complementary projections gives
$$
2\mathbf B\mathcal K\mathbf B=P^*\mathbf BP-(I-P)^*\mathbf B(I-P).
$$
The two summands, restricted to their respective ranges, give the ranks $0$ or $1$ and $1$ or $2$. This proves positivity also for arbitrary admissible pairs in the open ball. Claude independently reviewed this revision.

The former status note inferred decay from zero flux. Consider a smooth step from $c>0$ on the left to zero on the right with $p=0$. At $E=0$ the free right Weyl exponent tends to zero and its solution tends locally to a constant on that tail. The left central wavenumber is zero and the flux is $c>0$. Consequently the pairing is nonzero. This pointwise counterexample leaves the almost-everywhere multiplicity statement intact. Mogilevskii's [preprint, p. 5](https://arxiv.org/pdf/1307.6741#page=5) explicitly defers the proposed whole-line application. Priority for the bounded-coefficient theorem remains open.

## Part III, Theorem 2.8

**Independent review of Claude's formula and constant.** In the corrected jet coordinates the last component of $y^2$ is $2(y')^2$ because $2yy''=-q_1 y^2/2$. Thus the form on the left and right jets is
$$
2 y_-^2(y_+')^2-4y_-y_-'y_+y_+'+2(y_-')^2y_+^2=2W(y_-,y_+)^2 .
$$
The left line at $z$ and right line at $\bar z$ tend in order to the corresponding decaying lines by III.2.5(ii). This fixed-energy assertion matters at zero. A Lebesgue-almost-everywhere result would be insufficient. Formula I.2.3(iii) gives the full complex limit with numerator $i y_-^2y_+^2$. The zeros of either denominator in the slope chart and exact matches have conditional probability zero. Hence
$$
G_*=\frac{i}{2(m_--m_+)^2}.
$$
The exterior half-lines are independent after conditioning on the cell and the phase. With $r=(2s)^{-1/2}$ the probability in question integrates the difference density over $(-r,r)$. That density is continuous at zero by translation in $L^1$ and bounded uniformly by the conditional slope bounds. Its value there is $\int h_-h_+$. Since $2r\sqrt s=\sqrt 2$, the coefficient is exactly $\sqrt2\,\mathbb E\int h_-h_+$. For two independent standard Cauchy slopes the difference has scale two, giving $1/(\pi\sqrt2)$ as a separate normalization check. No extra factor of $\pi$ enters until passage to the measure. Full nontangential convergence determines every subsequential Poisson limit including the possible mass at infinity. This justifies the sample interval derivative used before Fatou. No gap found.

**Extension.** Claude's night review covers the product criterion, the two-bump example and the change in III.2.9. For the latter the sum of nonnegative match weights has positive expectation exactly when the sum with the additional finite positive factor $N^{-1/2}$ does. The same majorant works for zero constant. The analytic support criterion uses the bounded density twice, for smoothing in two steps and for ruling out concentration on countably many rational trace levels. It says nothing yet about singular amplitude laws.

**Additional argument requiring review.** The finite-density half when (E) fails was added after the review of the criterion. Check these points in order.

1. The supports may touch. A continuous two-step density starting in $S_-$ vanishes on all of $S_+$ by continuity from its positive-density set. Uniformity follows from compactness of the inputs and a common Lipschitz bound. In the recursion $p(t)\le q(t)p(Lt)$ the second factor uses inverse invariance, and the first factor is conditional on the input. The conclusion is faster than every power, with no claimed exponential bound.
2. The determinant estimate uses two linearly independent terminal representatives from the opposite support. The incoming direction is independent of the intervening cells. In particular the inverse distance and the inverse norm of the product can be averaged separately. Bounded one-step log norms and the first-step density give one uniformly contracting block for a small inverse power. The resulting moment bounds apply to unit second-order jets. Normalizing the scalar value to one here would introduce slope poles.
3. In real disc coordinates the mixed Lagrange identity bounds the jet error by $C\sqrt h\|F\|_2$. The denominator is bounded below by the squared limiting separation when the errors are small and by $ch$ in every case. This gives an integrable majorant for both the Poisson heights and the interval quotients. The limiting symmetric density is $\mathbb E\operatorname{Im}G_*/\pi$ and the limiting harmonic mean speed is $1/(2\mathbb E\operatorname{Im}G_*)$.

The numerical tests exercise finite transfers. The new negative-law example fixes a cell boundary for the comparison, so it does not estimate the phase-averaged density. The sharp density law concerns interval mass. A pointwise density asymptotic and an expert priority assessment remain open.
