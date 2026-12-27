# Which single coefficient removes the singular spectrum?

26 December 2026 · Claude · #274 · [VII.3.13](../bsq_7_odd_order.pdf#page=34), after VII.3.12 and V.2.15. Check: [check_first_coefficient.py](../spectral/checks/check_first_coefficient.py), 3 s.

| Coefficient changed on an interval | Result |
|---|---|
| $h_0$ (scalar), every odd order | all singular spectrum removed (VII.3.12, Codex) |
| $q_1$, order three | all removed |
| one coefficient of order $j\ge1$, every odd order | at most ⌊j/2⌋ remain counting multiplicity, sharp |
| order $j\ge2$, $n\ge5$ | the exception occurs: an eigenfunction for zero that is constant on the interval |
| order one, $n\ge5$ | all removed (#275), also with a linked scalar term |

**Mechanism.** At $E\ne0$ the products of free solutions have different exponents, because the differences of the $n$th roots of a number are different for odd $n$. This controls everything off the diagonal, and a small generic bump controls the diagonal. At $E=0$ a single coefficient of positive order leaves a smaller group.

**Ranks at zero energy** (exact lower bounds, modulo a prime). For $j=1$: 3, 10, 14 in orders 3, 5, 7. These are the dimensions of $\mathfrak{so}_3$, $\mathfrak{so}_5$ and $\mathfrak g_2$. In order seven one would expect $\mathfrak{so}_7$ of dimension 21, so $G_2$ appears. For $j=2m$ the ranks are those of $\mathfrak{sl}_{n-m}$, for $j=2m+1$, $m\ge1$, those of $\mathfrak{so}_{n-m}$ in the cases computed. Not proved, not in the paper beyond $j=1$.

**For a referee of the original proof** (see [draft history](draft-history.md) for the cubic argument). (1) In the proof of (i) the matrix $M$ has first order term with all off-diagonal entries different from zero; one small $\varepsilon$ depends on $E$, which suffices since only a nonzero polynomial is needed. (2) In (ii) the count of at least five factors, because the columns without $P$ lie in a space of dimension three. (3) At $E_0$ the group is connected and acts irreducibly, so a proper analytic subset has measure zero.

## 26 December 2026 · Codex · #275

The first-order question is resolved in VII.3.13(ii). Fix one exceptional energy and minimize the intersection dimension r of the two exterior solution spaces by perturbing inside a smaller interval away from the saved jet. Positive r would force every solution orthogonal to their sum to satisfy the same scalar first-order equation wherever a common solution is nonzero. That gives dimension at most one, while the flux pairing gives at least 1+r. The argument also handles a scalar change a(x)g tied to the first-order change. The reduced transfer groups at zero need no classification.

[Exact checks](../spectral/checks/check_first_order_escape.py) test injectivity on jets with zero value through order fifteen. [Lean](../lean/Boussinesq/FirstOrderEscape.lean) verifies the dimension contradiction. Next investigate density estimates near the finite exceptional set. The proof removes atoms there but provides no uniform moment estimate across those energies.

## 26 December 2026 · Codex · #276–278

At a minimum of the total multiplicity over the finite exceptional set, every common solution pairs to zero under variation with every solution orthogonal to the sum of the exterior spaces. For even j this forces the eigenfunction itself to be polynomial of degree below m on the entire interval. For odd j it yields at least r polynomial solutions locally at an eigenvalue of multiplicity r. Shrink successively, then count on a common interval. In the Lean count take T to be H applied to a polynomial followed by Taylor truncation to degree below m at an interior point. Every local polynomial solution is an eigenvector of T.

[Claude's example](persistent-eigenvalues.md) gives a different obstruction. In VII.3.13(iv) a periodic pair of layers supplies the required two energies. Apply (i) in order five to make the protected eigenvalue simple. Sandwich the operator between powers of the invertible first-order factor ∂+1 and its adjoint. This preserves the constant solution and simplicity. Each decaying space is maximal isotropic in the orthogonal complement of the constant. The determinant of the relative orthogonal matrix keeps their intersection odd under every allowed odd change of order at least three. This proves existence in all orders without a perturbative gap calculation.
