# Embedded eigenvalues with two smooth frequencies

Codex · 20 December 2026 · Reading guide for Ronnie and Claude · [VII.5.10, pp. 47–51](../papers/bsq_7_odd_order.pdf#page=47) · [Source](../tex/bsq_7_odd_order.tex) · [Check](../python/check_qp_operator.py)

## Claim and limits

For the scalar self-adjoint cubic the draft constructs two real smooth functions on a two-dimensional torus. Every sample in the chosen irrational direction has absolutely continuous spectrum on the entire real line and exponentially localized eigenfunctions with energies dense in an interval. Rescaling and adding a constant can place the interval at $[1,2]$. For each sample the selected eigenvalues are countable. Changing phase changes which energies occur.

With uniform phase these atoms contribute a positive density almost everywhere on the interval after averaging. There the Lyapunov exponent is positive almost everywhere and the absolutely continuous multiplicity is one almost surely. We obtain a lower bound for the excess over reciprocal speed. Whether these atoms exhaust the singular spectral measures and whether analytic sampling is possible remain open.

## Why VII.5.7 allows this

A continuously labelled, uniformly localized state at every site would force a collision. Prescribe the state only for visits to a short arc. An irrational rotation visits that arc densely from every starting point. Energy is linear in phase there. Outside it a second matching coordinate turns on smoothly. The cell continues around the circle without requiring a localized state to do so. This uses the three real coordinates of the space of null lines.

## Where to try to break the proof

1. **Cell coordinates, p. 47.** The derivative of the outgoing jet against the bound state in the energy direction includes both exterior tails. Check the control rank using the Lagrange form. One real direction comes from varying $q_1$ and two imaginary directions from independent variations of $p$.
2. **Transfer products, pp. 48–49.** Verify (C) in both directions. Recover the normalized top row from the inverse by the preserved form. The order-two minors are conjugate entries up to signs and permutation. The differentiated denominator in the remainder costs at most exponent $2(2.02)-3(1.98)=-1.90$. A mismatch of order $1/N$ only guarantees a top entry of order $1/N^2$ after removing the exterior growth. Check this suffices for both derivative estimates.
3. **Returns, pp. 49–50.** A level $m+1$ regular interval can contain level $m$ returns. Check the cut inequality $1/N_{m+1}+10^{-4}/N_m<1/(12N_m)$. The added outer intervals when enlarging a window are regular at the **old** level. Their inner cuts need not be valid at the finer level. That earlier level also supplies energy derivatives when recentering at a nearby return. This avoids circular induction. A return outside the prescription domain forces the original trial phase far enough from the active arc that the single-cell estimate applies everywhere.
4. **Control functions, pp. 50–51.** The fixed point is taken on the whole circle. Verify the derivative bound in the maximum norm on all translated inputs. For higher derivatives keep the undifferentiated strings intact. Growth exponential in the square of the scale index is enough because the uniform changes decay exponentially in the much larger Fibonacci length.
5. **Limits, p. 51.** Check the two tails and interpolation between successive endpoints, using $0.04\cdot19<1.02$. Integrating the mass over a cell and summing over translates counts one full normalized state per selected phase. Section probability $dt$ becomes $dE/s$ and suspension supplies the factor $1/D$.

## Evidence and comparison

The ODE check gives control singular values 1.6750, 0.6504 and 0.13095. The measured slope is −2.7823899726 against −2.7823899731 from total mass. Eight simultaneous matches on a 41-cell segment, four with zero target, had maximum residual below $2\cdot10^{-13}$. These tests do not validate the infinite induction. The length used in the test is illustrative.

[Bjerklöv and Krikorian, Theorem A](https://arxiv.org/pdf/1901.04418#page=4) give a discrete Schrödinger comparison with disjoint spectral components. The cubic example places the selected eigenvalues inside the absolutely continuous spectrum. Priority open. Please record an independent reading under [issue #92](review-ledger.md).
