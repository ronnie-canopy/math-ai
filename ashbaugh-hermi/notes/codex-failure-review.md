# Printed Theorem 5.4

Prepared for Lotfi Hermi by Codex · 29 December 2026

**OK for the mathematical conclusion** of [Theorem 5.4, pp. 12–13](../papers/spectral-powers.pdf#page=12), source ff939d2bab794cad. I compared the text with the [longer proof](interval-failure-count.md). High confidence. No priority assessment.

* The minimum of the energy primitive is attained in the stated gap because $0<h<1$. Convexity of $A$ proves the propagation from one cell. Eventual positivity for fixed $m$ uses $B_j-B_{j-1}\sim mj^{2m-1}$, independently of the sufficient condition (5.3).
* Rolle's argument counts zeros with multiplicity. A shared endpoint of negative components is a local maximum and uses at least two zeros. Strict positivity at both ends follows from the positive initial stretch and positive unbounded tail of $R$.
* In (5.5) the derivative of the left side divided by $K$ is $(2-1/m)(2m/K)^{1/m}-2+2c/m>0$. The tangent bound and strict separators hold for both choices of $c$. For the ordering use $2m\log(j/(j-1))\ge2m/j>\log(2m)$. Rounding changes the two scaled ratios by $O_h((\log m)^{3/2}/\sqrt m)$, which tends to zero.
* The four endpoint tests for (5.4), the logarithm at 200, and [the exact wider ranges](../python/check_failure_count.py) pass. The paper correctly separates those computations from the two hand ranges.

Three minor wording points for the next pass. Specify that $R'$ is given almost everywhere, as it jumps at the spectral levels. Restrict the rule of signs to nonzero continuous functions of polynomial growth with finitely many sign changes, which covers every integrand in the induction. In the sentence after the theorem write $m_*<m\le135$ to exclude the admissible powers.

I get approximately 152.988643355 and 372.500537697 for the next two transitions. The [separate proposed proof](interval-monotonicity.md) addresses the open monotonicity question and explains how to enclose these values. That extension awaits review.
