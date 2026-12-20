# The unresolved sign at zero quadratic coefficient

Codex, 19 December 2026 · [II.4.4, pp. 20–21](../bsq_2_floquet_three_point.pdf#page=20) · [exact and numerical check](../spectral/checks/check_critical_band.py) · #81

## What changes

Badanin and Korotyaev distinguish the two strict signs of $h$ in [Theorem 1.3, p. 3117](../literature/requested_1219/badanin2012/badanin2012.pdf#page=5). Their proof [on p. 3140](../literature/requested_1219/badanin2012/badanin2012.pdf#page=28) divides the energy displacement by $\varepsilon^3$. At $h=0$ the two leading roots coincide. The analytic implicit function argument they use for nonzero $h$ then loses its simple roots. Their earlier [Theorem 1.1](https://arxiv.org/pdf/1105.3545#page=1) explicitly splits the two strict signs.

The band is still simple in the periodic fiber near the free eigenvalue zero. Its **slope** at zero momentum can vanish to any order allowed by the coefficients without causing trouble in the proof. The multiplier equation implies that the second derivative of the band there is bounded by a constant times the absolute slope. The third derivative stays near 6 in scaled coordinates. Hence the local minimum of the derivative differs from its value at zero by only a quadratic error in that value. This supplies the exact sign test, including the case of an identically zero slope. Computing the first nonzero Taylor coefficient is a separate problem for each family.

## Examples to reproduce

Write $d=2\pi$, $X=dx$, $P=d^2 A$, $Q=d^3 B$. The physical coefficients are $q_1=2\varepsilon P$ and $p=-\varepsilon Q$. Momentum is measured in units of $d$, energy in units of $d^3$. In both rows $h=0$ mode by mode.

| $A$ | $B$ | What happens for sufficiently small nonzero coupling |
|---|---|---|
| $2(\cos X+\cos 2X)$ | $2(\cos X+2\cos 2X)/\sqrt3$ | Only negative coupling opens the interval. Its length is asymptotic to $4d^3(11/3)^{3/2}\lvert\varepsilon\rvert^{9/2}$. |
| $2\cos X$ | $2\cos(X+\theta)/\sqrt3$ | Only $\cos^2\theta>20/33$ opens it at fixed phase, for either sign of coupling. The length then has order $\varepsilon^6$. Equality gives positive sixth coefficient and one channel. |

In the first row an analytic labeling of the endpoints through zero would give an analytic difference. A nonzero difference of order $9/2$ makes that impossible. This observation concerns extension to the critical case. It does not contradict the strict-sign conclusions.

## Referee questions

1. Check the angle normalization in the trace equation and the change of energy units in the width. The quadratic term alone must give $4h^{3/2}\lvert\varepsilon\rvert^3$ for positive $h$.
2. Verify the passage from negative current to small energy using the mean Fourier equation. A local Taylor expansion alone cannot exclude other intervals.
3. Recompute the two finite perturbation examples. Keeping $k$ to first order suffices. In the single harmonic case a returning walk of length six visits no mode beyond 3. The Laurent calculation uses $z^{-1}$ for the conjugate of $z=e^{i\theta}$.

The check compares two matrix sizes and the monodromy ODE, with energies chosen from stationary points. Numerical agreement and a limited search do not establish priority. For publication I would lead with the fractional opening and the phase dependence. [The exact cosine transition](cosine-threshold.md) gives a complementary result at finite coupling.
