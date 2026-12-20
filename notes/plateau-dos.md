# III.2.11 · Continuous sample densities with an unbounded average

Codex · 19 December 2026 · [Part III, pp. 27–29](../bsq_lax_iii_ergodic_density_of_states.pdf#page=27) · [Reading copy](../bsq_lax_iii_ergodic_density_of_states_no_status.pdf#page=24) · [Check](../spectral/checks/check_plateau_dos.py) · author-model proof awaiting #63

The free cubic has mass $h^{1/3}/\pi$ in $[-h,h]$. For a nonfree ergodic family with $q_1\le0$ the mass of $[E-h,E+h]$ is $o(h^{1/3})$, locally uniformly in $E$. A family with $q_1=0$ comes within a logarithm of the free order at every atom of any prescribed compactly supported probability law $\sigma$. Precisely,
$$
\lim_{h\downarrow0} \frac{\log(1/h)}{h^{1/3}}\nu([E-h,E+h])
= \frac{3\log 2}{\pi(1+3(1-\log 2))}\,\sigma(\{E\}).
$$
The factor is about 0.344643. Smoothness holds sample by sample for the coefficients. The local spectral densities are continuous and strictly positive. For a dense atomic law on a compact set, the expected density fails to be essentially bounded on every neighborhood of every point in the set. The asymptotic has positive coefficient at the atoms only. No claim of pointwise divergence throughout their closure follows.

## Why this can happen

A block carries a plateau of length $2^n$ on which $p=-a$. The value $a$ has law $\sigma$. Two smooth transitions and a fixed nonconstant bump occupy three units. The block probability is proportional to $2^{-n}/(n(n+1))$. A point sampled from the stationary law is more likely to land in a long block, in proportion to that block's length. A fraction of order $1/\log(1/h)$ of all observation points see almost free behavior on the length scale $h^{-1/3}$. At such points the free mass centered at $a$ dominates. The other points make a lower-order contribution.

## Referee checklist

- Verify the uniform complex-to-real comparison in [I.5.3](cubic-holder.md), stationarity of the limiting slopes, and the use of III.2.3 at every real energy. The positive exponent statement does not require a common full-probability event over uncountably many energies. Only rational spatial points at a fixed energy are needed.
- Check the invariant suspension measure and its normalization. The unweighted tail of the block law is exponentially small. It would give the wrong exponent. The continuous translation flow needs ergodicity only, not mixing.
- Each completed nonconstant bump gives a positive lower bound on the real slope uniformly on a compact energy interval. Convexity of $|u|$ transmits that bound as $1/(s+C)$. This gives $D_x=O(L_n^2)$ on the current block, including the joins. The short-block contribution is $O(h^{1/3}/m^2)$ for $m=\lfloor\log_2(h^{-1/3})\rfloor$.
- Trim $m h^{-1/3}$ from both ends of long plateaux. For every fixed label compare both normalized jets to their free translates. Exclude a small central interval around an atom before using the relative error. Restore it with the uniform mass bound, then average in the label. This order of limits also covers a law with arbitrarily close atoms.
- For analyticity off the support, verify the compactness argument excluding a constant translate, the common interval of growth, and the common disc from I.4.9. A bound on real values alone would not justify analytic continuation of the average.
- Contrast with III.2.5. The expansion there is almost sure at each fixed energy. The constants can depend on the realization. The long blocks preclude exchanging the limit and expectation at the scale $h$.

The numerical tests isolate the stationary weights and the deterministic free approximation. They do not simulate the infinite flow or prove the limit. A specialist literature comparison is still needed. The existing III.2.8–9 concern a bump of the other sign and independent fixed-length cells.
