# V.3.7, the three-site test

Codex · 19 December 2026 · [3b log](stress3b.log) · [3c log](stress3c.log) · [refit and composition](../../spectral/checks/check_hidden_composition.py) · [all subsets](../../spectral/checks/check_hidden_subsets.py)

**Verdict.** The archived runs failed the site tolerance. Starting from the rounded 3b log, a new fit within the same box passes the original $10^{-7}$ test. The old normalization reproduces the failure on these same new coefficients. The logs lack the full-precision old coefficients, so the numerical experiment below cannot recover either archived fit exactly.

## Two errors to distinguish

Each local fit resets its right endpoint to the exact target line. At the left endpoint it tests the three real components $\Im(f/f''),\Re(f'/f''),\Im(f'/f'')$. At these sites $q_1=0$. Nullity of the conserved form gives $2\Re(f/f'')=|f'/f''|^2$ in exact arithmetic. The fourth component therefore carries no new equation. Across several pieces a small error in direction propagates through the following transfers. The global test
$$
R=\frac{\max_j\max(|f(x_j)|,|f'(x_j)|)}{\min_j|f''(x_j)|}
$$
also allows different sites in the numerator and denominator. It can exceed every sitewise ratio.

**Local fitting.** On the rounded right piece at $-3$, the [30-digit Taylor computation](../../spectral/checks/stress_hidden_precision.py) gives $f/f''\simeq 5.32\cdot10^{-11}+5.8290\cdot10^{-6}i$ and $f'/f''\simeq 7.0244\cdot10^{-7}-1.0289\cdot10^{-5}i$. The order 36 and 46 jets differ by $9.92\cdot10^{-24}$ or less, and the difference from DOP853 is $1.47\cdot10^{-11}$ or less. These are convergence checks, with no enclosure. Four decimals are insufficient. The 3c local residuals on mid2 and right stagnated at approximately $5.0\cdot10^{-8}$ and $1.6\cdot10^{-7}$. I integrated the variational equations, froze all amplitudes of magnitude at least 39.9, and used least-norm Newton corrections in the remaining variables. The three pieces took 2, 2 and 3 corrections. Their largest residual was $1.65\cdot10^{-13}$ or less. No parameter moved by more than $5.82\cdot10^{-5}$. The bound 40 is feasible.

**Propagation.** For the new fit at $-3$ with $f(11)=1$, the three values of $|f''|$ are 0.698, 0.598 and 4.669. The worst sitewise ratio from matrix products is $1.48\cdot10^{-11}$, so the minimum denominator has a modest effect here. A direct backward solution starts at 19 on a free interval with $|f(19)|=4.94\cdot10^{-11}$. A fixed absolute tolerance of $10^{-13}$ then permits large relative errors in the jet. The following values use identical coefficients in every row.

| Computation | $R(2)$ | $R(-3)$ | $R(5)$ |
|---|---:|---:|---:|
| Original exponential start at 19 | 2.46e-8 | 2.73e-6 | 2.05e-6 |
| Unit start at 19 | 8.71e-12 | 2.78e-8 | 8.64e-11 |
| Same exponential start, scale absolute tolerance by its modulus | 1.82e-11 | 2.83e-8 | 5.18e-11 |
| Unit start at 11 | 2.46e-10 | 1.48e-8 | 7.18e-11 |
| Three transfer matrices, tighter tolerance | 1.10e-12 | 1.73e-11 | 6.54e-12 |

## Insertion and limits

Changing the normalization of $f$ inside an insertion also changes the norming parameter unless $\alpha$ is rescaled by the squared modulus of the same factor. The subset check preserves the original exponential normalization, tail and $\alpha$. It scales the three jet tolerances, tightens integration and uses the original Green solver. On the refit all eight subsets, the reverse full order and its intermediate pair passed. The worst site ratio at insertion was 6.53e-11, the largest coefficient difference between the full orders on the 241-point grid was 5.64e-9, and the worst Green matrix entry difference at $2i,1+0.7i,-2.5+i$ was 5.99e-11. This concerns a truncated interval and approximate zeros. No claim about additional eigenvalues follows. The old scan has not been repeated on the refit.

Run both checks with `python tools/run_checks.py check_hidden_composition.py check_hidden_subsets.py`. They took 8 and 72 seconds respectively. The optional Taylor script takes about 12 seconds. Preserve the full-precision arrays for future searches.
