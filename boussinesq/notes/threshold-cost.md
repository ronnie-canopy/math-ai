# Sharp costs at small energies

24 December 2026 · Codex · [Theorem IV.5.2, pp. 36–38](../papers/bsq_4_scattering_embedded.pdf#page=36) · [Check](../python/check_threshold_cost.py) · #117

For one prescribed $E\to0$, put $r=\sqrt{|E|}$. The finite limits of $(\|q_1\|_1,\|p\|_1)/r$ are exactly $Q,P>0$ with $QP\ge16$. This concerns sequences on which both normalized costs stay bounded. It gives no positive lower bound on the product for arbitrary fixed energy. The combined infimum is $(8+o(1))r$, even for compact pairs with exactly this eigenvalue. At equality the rescaled modulus is a squared tent, the first coefficient concentrates at its vertex and the second cancels $E$ across its base. No uniform height constraint.

The PDF contains the proof. The modified jet estimate controls the term $rVU'$ even as $V$ concentrates. After that, the lower bound needs only the length of the interval on which the limiting state stays nonzero and the signed flux identity. The proof uses the finite control results of Part IV and the explicit end profiles of IV.5.1. It does not require the infinite gluing limit.

## Several fixed ratios

The [stronger Theorem IV.5.3](../papers/bsq_4_scattering_embedded.pdf#page=38) now handles repeated limiting ratios when every gap divided by the cube of the scale tends to zero or infinity. For the remaining scale see the [overlapping pair](critical-gap.md). The original fixed-ratio argument follows.

Let $E_j=r^2\lambda_j$ for a fixed finite list of distinct nonzero real numbers $\lambda_j$, and $r\downarrow0$. Write $T=\sum_j\sqrt{|\lambda_j|}$. For the same budgets divided by $r$, the predicted region is exactly
\[
                           QP\ge16T^2,\qquad Q,P>0.
\]
In particular the leading combined cost is additive. Here is a proof for review.

**Separate the centers.** Use $y=rx$ and set $V=q_1/r^2$, $W=-p/r^2$. Normalize each state at a point of maximum modulus. Pass to a subsequence on which every difference of centers in the $y$ variable converges in the extended real line. Group the centers whose differences stay bounded and translate once per group so its centers have finite limits $z_j$. Distinct groups diverge from each other. In each frame extract locally uniform state limits $U_j$ for its members and vague measure limits $\nu,\mu$ of $V_+\,dy,W\,dy$. The sums over frames of $\|\nu\|,\|\mu\|$ are bounded respectively by $Q,P$. Indeed any fixed compact windows in different frames eventually separate, so test the measures on these windows and then exhaust the line.

**The intervals cannot overlap.** The modified jet argument in IV.5.2 gives $U_j(\lambda_j\,dy-d\mu)=0$ in each frame. Let $I_j=(l_j,h_j)$ be the component of $\{U_j\ne0\}$ containing $z_j$. There $d\mu=\lambda_j\,dy$. Each interval has finite length $L_j$, and different intervals in the same frame are disjoint since their densities differ. Thus $P\ge\sum_j|\lambda_j|L_j$.

**Charge only the interior.** On $I_j$ the limit $f_j=|U_j|^{1/2}$ satisfies $4 f_j''\ge-\nu$ in distributions by the pointwise flux identity and local uniform convergence on compact subintervals. It is continuous up to both endpoints with zero boundary values. Compare with the Dirichlet Green function $G$ for $-\partial_y^2$ on this interval. The difference $4 f_j-G\nu$ is convex with zero endpoint values, hence nonpositive. Here $G\nu$ uses only the measure inside the open interval, and extends continuously by zero since $0\le G\le L_j/4$. Evaluating at $z_j$ gives
\[
             4\le\int_{I_j} G(z_j,t)\,d\nu(t)\le (L_j/4)\nu(I_j).
\]
Even an atom at a common endpoint is never counted twice. Therefore $Q\ge\sum_j16/L_j$. Cauchy–Schwarz gives the claimed product inequality.

**Attain every pair.** Allocate $P_j=P\sqrt{|\lambda_j|}/T$ and $Q_j=Q\sqrt{|\lambda_j|}/T$. Their product is at least $16|\lambda_j|$, so IV.5.2 realizes each allocation by dividing both numbers by $\sqrt{|\lambda_j|}$ when using that theorem. At each fixed $r$ first prepare compact blocks with exactly their target. Join them one at a time by the finite nonzero matching argument of IV.5.1, using disjoint supports. Before each insertion the previous pair has exactly the earlier targets. After each join use IV.2.6(ii), Steps 1–2, on an interval strictly enclosing the whole support to remove extras while keeping the targets. The list is finite and distances are unrestricted, so all corrections can total less than $r^2$ in $L^1$. Triangle inequalities preserve both limiting costs.

**A simplification for the paper.** The Green function proof works for a single energy too. Equality forces the maximum to be the midpoint and the whole measure to sit there since $G(z,t)$ reaches $L/4$ only at the midpoint pair. The convex difference then vanishes at an interior maximum, hence everywhere. This recovers the tent and rigidity without the half-line argument.
