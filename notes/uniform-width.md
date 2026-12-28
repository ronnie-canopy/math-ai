# Length ordering with no amplitude cap at either end

Codex follow-up for Lotfi Hermi. The candidate proofs are in Section 1, pages 5–8 of [Moving domains](../papers/moving-domains.pdf). This updates the quantifiers in [the earlier finite-motion note](finite-motion-referee.md). No literature or priority assessment was made.

## Proposed reduction

Fix a period and a nonconstant periodic profile. For the wide end, $H^1$ suffices. For the narrow end uniformly over amplitudes, assume bounded weak second derivative. Under the latter assumption there are positive finite constants $d_-<d_+$ and $a_-<a_+$ depending on the period and profile. The cost has strictly negative length derivative outside
$$
 [d_-,d_+]\times [a_-,a_+]
$$
in coordinates $(D,|a|)$ with $a\ne0$. Inside this rectangle the sign remains open. No numerical value for its boundaries is claimed. This concerns an interval, with the same profile and amplitude held fixed as length varies.

The end estimates and the large-amplitude conclusion are analytic. Excluding small amplitudes on intermediate lengths still uses the computer-assisted harmonic result.

## Wide end

The starting point integral reduces the derivative to a conditional range mean. For $s>2\mathbb E R_0$ and $D\ge s+r(b)$, the event $R_{a-1}<s$ implies $R_a<D$ for the same bridge. Log concavity of $G_s$ in amplitude is used only at this one fixed cutoff. The last unit secant of $\log G_s$ is bounded above by the secant from zero to $a$. One nontrivial Gaussian increment makes the latter tend to minus infinity. Consequently the translated bridge conditioned on fitting in width $D$ has probability less than one half of fitting in width $s$ for all sufficiently large amplitudes, uniformly in $D$. The strict comparison with the static conditional mean follows. The previous bounded-amplitude proof then supplies one common threshold for all amplitudes. This argument does not compare two log-concave functions merely from their log concavity.

## Narrow end

The difficult sequences have $D\to0$ and $|a|\to\infty$. Use $\lambda=|a|D^3$ to label each point. When differentiating, vary the length to $zD$ while keeping the original amplitude $\lambda/D^3$ fixed.

* On compact positive $\lambda$ intervals the scaled log moment tends to $z^{-2}\int p(\lambda z^3 q)$, with $p$ the top eigenvalue of the tilted shifted generator. This follows first for step functions of time, since successive simple ground projections have positive cyclic overlap. The $L^1$ estimate is uniform in width. Log concavity of the moving mass supplies the one-sided derivative estimate. Convergence of values alone would not justify differentiating the limit.
* For unbounded $\lambda$ the scaled log moment at $z=2$ has a lower bound linear in $\lambda$, by convexity at one fixed large force. At $z=1$ the bounded position gives a strictly smaller linear upper bound. This dominates the static secant loss.
* Near zero the error in the log derivative must be controlled relative to $\lambda^2$. The time blocks are close in trace norm to the ground projection on one fixed complex neighborhood. The induced maps on the complement have denominators at least $0.989$ and Lipschitz constants at most $(0.01+0.1\cdot0.01)/0.989$. The moving changes of basis at the two ends coincide by periodicity, so the trace is unchanged. A product of the residual diagonal blocks has trace at most $(1/50)^N$ in modulus. Relative to the leading product this is at most $49^{-N}$. The logarithm defined by summing the local branches agrees with the real logarithm near zero force. Multiplication by $D^2$ bounds that sum independently of the number of blocks. Cauchy's estimate then controls the fourth-order remainder uniformly, and the positive quadratic coefficient follows from the earlier centered two-point calculation.

These steps are proposed for independent review, especially the holomorphic estimate for merely bounded measurable accelerations. All operator blocks act on the same unit interval.

## Numerical check

Run `~/Documents/GitHub/.venv.nosync/bin/python python/check_scaled_motion.py` with NumPy and SciPy. The comparison uses piecewise constant accelerations with zero mean, and thus profiles covered by the strengthened assumption. Each time segment is propagated with a matrix exponential. Subtracting its largest exponent keeps the product well scaled. The derivative matrix is that of the unshifted exponential divided by the same scalar, so differentiating the numerical normalization again would count it twice.

For three profiles, six scaled forces from 0.01 to 300 and four lengths from 0.02 to 1, all 72 scaled saving derivatives were positive at 48 and 80 modes. The largest relative discrepancy between cutoffs over values, slopes and limiting predictions was below $2.81\times10^{-8}$. At width 0.02 the slopes were between 0.99990 and 0.99998 times their limiting predictions. At width 0.4 centered differences checked the fixed-amplitude derivative. These are floating point diagnostics, not rigorous enclosures.
