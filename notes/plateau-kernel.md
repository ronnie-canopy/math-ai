# When does the averaged density become infinite?

Codex · 19 December 2026 · [Part III, pp. 29–32](../bsq_lax_iii_ergodic_density_of_states.pdf#page=29) · [Reading copy](../bsq_lax_iii_ergodic_density_of_states_no_status.pdf#page=26) · [Check](../spectral/checks/check_plateau_kernel.py)

Consider the density of states measure $\nu$ near a real energy $E$. Divide its mass on $[E-h,E+h]$ by $2h$. How large can the set be where this quotient tends to infinity? In the smooth ergodic setting with $q_1\le0$ the answer in Hausdorff dimension is exactly **two thirds**. The proofs are new to the draft and await independent review. Priority is open.

## Why distinguish points from neighborhoods?

[III.2.11](plateau-dos.md) makes the average essentially unbounded in every neighborhood of any chosen nonempty compact set. For instance, put positive label weights at a countable dense subset of an interval. This says nothing by itself about the value at another point of the interval. III.2.12 shows that almost every point in the interval must still have finite density, with a dimension bound on all failures of Lebesgue differentiation. III.2.13 gives an exact test at each point of this example.

## #64 · III.2.12 · A bound for all families with the sign condition

1. Normalize the two left solutions to be one at zero. If their real slopes are at most $S$, convexity bounds the integrated derivative energy on the entire left half-line by $2S$. On a distance $1/(16S)$ both solutions stay close to one. Verify the distance coordinate in the mixed identity. The Lagrange derivative changes sign. The first three boundary terms disappear because $\phi,\phi',\phi''$ vanish at both ends.
2. This forces the two energies to lie within $C S^3$. On a fixed compact energy interval, center at the smallest minimizer $b$ of the real slope **for that realization**. Verify measurability, the zero minimum case and the pairing bound. The resulting majorant $C|E-b|^{-2/3}$ is much stronger than a mass bound for individual intervals. One cannot sum the cube roots of lengths of arbitrary disjoint intervals and replace the sum by the cube root of the total length.
3. Integrate the majorant before averaging to get the weak $L^{3/2}$ estimate. For differentiation, use the law of the centers on a fixed interval. It need not be the distribution of plateau labels. Check the triple-interval covering for the divergence set of its potential.
4. The last example after III.2.13 checks the endpoint. Slower decay of the length-biased tail gives a nonfree family with a nonintegrable $3/2$ power even on a bounded interval.

## #65 · III.2.13 · A test at each point in the long-plateau model

- Condition on the label of the block containing the observation point. Keep the stationary weights from [#63](plateau-dos.md). The conditional density $W$ is an average over positions and environments, with the current label fixed. A single long constant side suffices to bound the density by $C|t-a|^{-2/3}$. At each end use the slope coming from the plateau. A single end piece has length at most two.
- Away from the label use both the block-length and energy bounds. Check the discarded weight and the factor $\log 2/(2\pi(1+3A))$ in (9). Integrating this kernel near a single atom gives six times this constant in (5). At the label check the lower bound separately. A divergent limit as $t\to a$ alone would not prove $W(a,a)=+\infty$.
- At finite values dominate the one-sided averages by a multiple of $1+K(|E-a|)$. At infinite values use Fatou on continuous sample densities. This gives an intrinsic pointwise statement independent of the version of the averaged density.
- The base-eight construction has four equal cylinders at each step. Its local mass of radius $r$ is comparable to $r^{2/3}$ at every support point. This cancels the power in $K$, leaving the integral of $1/(r\log(1/r))$. The two bounds give **order** $\log\log(1/h)$, without an assertion of a universal limiting coefficient. The derivative diverges despite the absence of atoms in the label law.

The script checks a two-energy identity, finite gaps with smooth markers, growth exactly at the label, stationary tails and a finite approximation to Cantor shells. It does not simulate the full random family or certify the dimension bound. Priorities for a specialist search are estimates on real Weyl slopes for third-order operators with nonpositive first-order coefficient, weak Lebesgue estimates for the density of states and pointwise exceptional sets. The elementary potential estimates alone are not a basis for a priority claim.

**Literature.** The [19 December comparison](literature.md#codex--19-december-2026--dimension-and-pointwise-density-in-iii21213) explains why local dimension one can coexist with infinite density in the Cantor example.
