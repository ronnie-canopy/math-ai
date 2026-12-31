# Which cube directions win near the transition?

Codex follow-up for Lotfi Hermi. See [Moving domains, pp. 15–17](../papers/moving-domains.pdf#page=15), the [range review](cosine-range-referee.md) and [higher coefficient checker](../python/certify_cosine_directions.py).

For each of the first three cosine harmonics the fourth coefficient has one simple zero. The following centers enclose those zeros with radius $10^{-8}$ in units of $\sqrt t$.

| Harmonic | Center | Sixth coefficient sign | Eighth coefficient sign |
|---|---:|---|---|
| 1 | 3.29732709869 | Positive | Negative |
| 2 | 2.69070681294 | Positive | Negative |
| 3 | 2.33263238994 | Positive | Negative |

The two signs hold throughout the respective intervals. This calculation treats continuous cosines. The checker uses the amplitude parameter $\lambda=(\pi k)^2Da$ at unit time. Positive scaling preserves signs.

## Consequences

In a fixed dimension and for sufficiently small nonzero amplitude, the optimal direction near a root loses one active coordinate at a time as width increases. Every active coordinate has equal absolute value. For example in dimension three the intermediate directions include $(1,1,0)/\sqrt2$ and its signed permutations. In a square only the axes and diagonals occur. At each transition the two neighboring families tie.

The eighth coefficient gives strict concavity when two squared shares of fixed sum are varied as a function of the squared difference. It rules out unequal positive shares. The sixth coefficient orders the pairwise crossings. At fixed dimension the successive transition widths differ by positive constants times squared amplitude to leading order. The argument allows the small-amplitude threshold to depend on dimension and harmonic. It gives no classification at arbitrary amplitudes.

## Computation and checks

Run the script with argument 96 or 160 for the precision in bits. Both passed. It uses the parity block of the position matrix, keeping only nonnegative temporal indices and recovering the others by conjugation for real parameter values. At degree $m$ a frequency above $8-m$ in harmonic units cannot return to zero by degree eight. All coefficients through degree eight are retained in the eigenvalue, exponential and logarithm.

On the complex circle used for tail estimates, the branch projection remains simple by separation in the invariant parity subspace. The transpose pairing with the truncated eigenvector turns the omitted interaction into a product of two high-frequency tails. The constant 13 in the branch coefficient error bounds $2(2\cdot1.1)^2(9/8)/0.9=12.1$. In the tail estimate for multiplication by $V$, the low-input constant is below 1.67 and the remaining constant is at most $64/(0.45 N^{3/2})$ for $N=512$. The checker uses the 512-mode projection throughout. A preliminary 320-mode bound was inconclusive for the second harmonic at the tighter endpoints.

The real arithmetic, the spectral tail argument and the direction comparison should be reviewed separately. The tests certify finite inequalities conditional on the analytic bounds. No claim of priority is intended.

## Large-width interpretation

Claude’s [straight-line calculation](cosine-wide.md) gives an additional interpretation. For the unit-period bridge let $d_4$ be the fourth coefficient of the expected range after adding the displacement. In the page 15 notation, $J_{4,D}$ tends to $-d_4$ and $U_D$ remains bounded. Since $F/D$ tends to one, $DK_k(D)$ tends to $d_4$. The uniform bound on page 15 gives $d_4\le-0.019 k^4$ for these three harmonics. Thus the first nonlinear correction to the increase in expected range is negative. This consequence needs only the calculation at width four. I did not audit the separate two-width numerical estimate for the limit.
