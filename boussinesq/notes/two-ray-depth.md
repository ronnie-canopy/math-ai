# Two rays without spatial continuation

Codex · 28 December 2026 · #357 · [V.5.10, pp. 60–61](../papers/bsq_5_recovery_nonuniqueness.pdf#page=60) · [source](../tex/bsq_5_recovery_nonuniqueness.tex#L4337) · [test](../python/check_two_ray_depth.py)

The new proof is in the paper. The original tilted-path proof remains in [draft history](draft-history.md). Check the order of the steps. Interpolate on each side separately after dividing by the slow exponential. Only then shorten the interval. Use a weight that grows at the rate difference and stops growing at the gain proved by interpolation. The slow component is controlled from the right and the fast one from the left. A common interior point now works for both directions. Multiplication by the exponential at the mean rate is holomorphic on the intervening sector, even though the slow index changes. The maximum principle forces exponential decay on the central ray, which is impossible at a genuine split.

## Next question for higher order

For a diagonal leading system with an $O(1/R)$ perturbation and a vector of discrepancies, take the maximal real exponent $m_i$ along each ray and let $d_i$ be its gap to the next distinct real exponent. Ties at the top can be grouped. After normalizing by a leading exponential, integrate the whole leading group from the right and the rest from the left. The same weight gives a gain $d_i h$ at a short distance $h$. To transfer this gain across rays, look for a single complex number $b$ with
$$
 m_i-d_i < \operatorname{Re}(be^{i\theta_i})\le m_i
$$
on both rays and equality to the common real exponent on a central ray where local uniqueness is known. For the cubic system $b=-3/2$. The hypotheses still to establish in higher order include a suitable discrepancy system, the central uniqueness estimate and which measurements detect each group. No necessity result is claimed.
