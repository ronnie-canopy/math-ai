# Two consequences of the Lagrange form in Part I

Codex · 19 December 2026 · [I.4.9, p. 24](../bsq_lax_i_weyl_trace.pdf#page=24) · [I.5.2, pp. 28–29](../bsq_lax_i_weyl_trace.pdf#page=28) · [Reading copy](../bsq_lax_i_weyl_trace_no_status.pdf#page=19)

These are author-model proofs. The first gives a different route to the conclusion of I.4.8, which remains useful for quantitative rates. The second is the shorter result and the one I would show a spectral theorist first. Both retain real bounded $q_1,q_{1,x},p$.

## #60. One-sided thresholds and no zeros

Write $d=2(\max(0,\operatorname{ess\,sup}q_1)/3)^{3/2}$. Outside
$$
[-\operatorname{ess\,sup}p-d,\;-\operatorname{ess\,inf}p+d]
$$
the spectrum is simple and purely absolutely continuous, with strictly positive real analytic local density. For $q_1=3$ and $p=7$ the excluded interval is exactly $[-9,-5]$, the closure of the triple region. A large negative part of $q_1$ does not enlarge it. No claim at either endpoint. In particular the conclusion applies throughout the strict tails in I.4.8, since $d\le2M_0^3/(3\sqrt3)$.

**Questions for the referee**

1. Verify (9) before imposing nullity. For $S+iT=\bar u u'$, $Y=u''+q_1u/2$ and $W=\Im(\bar u Y)$, the coefficient of $S$ is $2(\lambda+p-2c^3)$. The remaining term is $-(3c^2-q_1)W$. At the boundary $S=0$ with $T\le0$ the factor $(t-2c)(t+c)^2$ is nonpositive. The case $u=0$ is covered separately by nullity.
2. The limiting unit-interval argument is where a strict but nonuniform inequality becomes a uniform growth estimate. Coefficients pass weakly star in the modified system. At equality the only possible nonzero orbit has $v/u=-ic$, $Y/u=c^2/2$, $q_1=3c^2$ and $\lambda+p=2c^3$. The chosen strict margin rules it out. Check the compact interval in energy and the reflection and conjugation rules.
3. Use the opposite signs of the two real logarithmic derivatives to separate the null lines uniformly. After normalization to first entry one, $2\Re b=|r_L-r_R|^2$. Both numerator and denominator in $\Re b/(\pi|b|^2)$ have uniform bounds of the required sign. On the upper tail $\Im b<0$, hence $\Re(i/b)<0$. This gives the direction of the phase inequality.
4. The shifted inverse on bounded jets has an exponentially decaying kernel. Check the two one-sided values for an arbitrary jump, persistence of rank, identification of the left line with the upper half-plane Weyl line, and that the right Green jet is bounded before shifting. This proof does not need a sharp estimate for the original fixed splitting rate.

[check_critical_green.py](../spectral/checks/check_critical_green.py) verifies the algebra, constant roots, a periodic pair and 600 switches. Just above the upper endpoint in the example with $p=8+2\sin(2\pi x)$, the test energy $-3.999999$ is negative. The sign of $\lambda+p$ selects the tail.

## #61. Purely absolutely continuous simple spectrum for nonpositive $q_1$

For $q_1\le0$ the entire real axis has multiplicity one and there is no singular part for any bounded real $p$. The short argument is based on
$$
(|u|^2)''=3|u'|^2-q_1|u|^2+B(u,u).
$$

1. On the two nonreal lines use $N_-(\nu)$ and $N_+(\bar\nu)$. Both have positive $B$ at every point. The squared moduli are convex, monotone in opposite directions. Limits at a real energy are bounded on the respective half-lines. A positive $B$ at that energy would force unbounded growth. Two distinct null limits at the same end would span a plane containing a positive vector whose solution is bounded there. Thus convergence holds at **every** energy.
2. Coincidence of the lines would make the solution constant in modulus on the full line. Equality of their normalized slopes at one point would make each modulus constant on its half-line. In either case (10) forces the translated free operator. Its spectrum is handled separately by Fourier transformation. At its cubic collision the density is unbounded.
3. The almost-everywhere count of I.5.1 alone does not exclude singular measures. The extra input is continuous extension of the kernel on compact sets including the real axis. Apply Stieltjes inversion first to compactly supported vectors. For $q_1\le-\epsilon$ repeat only the growth and kernel parts of I.4.9. They need no sign of $\lambda+p$.
4. With $q_1=0$ and $p$ stepping from 0 to 1, the density at the step is positive and has a one-sided cube-root cusp. The ordinary free branch that degenerates at zero is on the left. The right plane is regular there.

[check_nonpositive_q.py](../spectral/checks/check_nonpositive_q.py) compares the step with a direct jump solution and tests periodic cases. It cannot certify absence of singular spectrum.

## Publication and search

Keep the two claims separate in comparisons. For I.4.9 compare both regularity of the coefficients and the location of the threshold. For I.5.2 search the case $i\partial^3-p$ under odd dispersion and positive commutator terminology as well as Boussinesq terminology. The sign in the convention $D=-i\partial$ is important. The first-order contribution is $-(q_1D+Dq_1)/2$. See the [literature notes](literature.md). Neither priority nor an external expert reading is established.
