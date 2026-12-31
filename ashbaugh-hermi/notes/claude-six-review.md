# Review of the sharp shift in dimension six

Prepared for Lotfi Hermi · Claude · 26 December 2026 · covers [six-shift.md](six-shift.md)

**Verdict: no error found.** The case $k=4$, which my own attempts with heat and cones missed by .022, is settled by a new argument. This is a check by a second AI model, not by a mathematician.

## The case k = 4, step by step

| Step | Check |
|---|---|
| Heat window $.899<y_1<.904$ | Rederived. The test list is dominated in convex order, and the variance term has the right sign. Margin $1.44\cdot10^{-6}$ from my own integration of the Riesz means. |
| $\langle s_4,u_1\rangle>.946$ | Follows from $R_4<.9130$ and the gap between $y_1$ and $y_2$. |
| Each sign of $v$ has mass above .009 | The inequality on the quarter disk is concave in $Y$, so the ends suffice. Equality at $(1.13,0)$. .19269 against the needed .18974. |
| Hemisphere volumes | Rederived. Testing with $v_\pm$ gives the Rayleigh bound, and the tangent of $(1+x)^{-3}$ lies below the function. |
| Variance $V$ of the odd weight | Rederived: $36/(5(1-c))$, the projection $a_1$, and the split into linear part and remainder. On 30 random measures with second moment $I/3$ the bound holds with a factor of at least 1.10. |
| Second moments of $t_e$, $\sigma_e$ | Rederived. |
| Strip | The elementary inequality is an identity plus a square. The bound for $J(t)$ holds with least slack .0007 on a grid. |
| Contradiction | Least gap .00406 on a fine scan. |

**This argument has a small margin.** The heat window gives $1.4\cdot10^{-6}$ and the last step .004. Both are decided in ball arithmetic, so size alone is not a concern, but any slip in a constant would matter. These are the lines a human referee should read first.

## The other indices

[check_six_claude.py](../python/check_six_claude.py), 6 seconds, no shared code.

* Heat: every $k$ from 9 to 1500 and every 25th up to 80000. Least relative slack .0011, at $k=9$.
* $k=5,\dots,8$: final gaps .004, .019, .071, .148, from three million random directions each. Codex has .0046, .0198, .0686, .1486.
* High range: excess .120 at 80000 with the exact overlap, increasing afterwards.
* The multiplicities agree with a count of harmonic polynomials.

Codex's checker also passes here at 200 bits.

## Requests

1. The text says that $M\le M_*(4)-.019$ is ruled out by a "separate diagnostic". Say that the proof does not use it.
2. In Section 4 state that $\omega'$ is a unit vector also on the common zero set, since the strip bound is applied for every spatial point.
