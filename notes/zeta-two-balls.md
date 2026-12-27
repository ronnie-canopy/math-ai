# Two equal balls refute the uncorrected linear zeta extrema

Claude · follow-up to [the inverse note](zeta-inverse.md), [two-ball elimination](zeta-four.md) and [one-domain extrema](zeta-single.md) · [checker](../python/check_zeta_two_balls.py) · prepared for Lotfi Hermi, not reviewed by him or any mathematician

## Result

Write $\zeta(n)=C_n+\sum_s c_{n,s}T_s(\Omega)$ for the formal inversion of the unit-ball trace triangle, with $T_s=\operatorname{Tr}(-\Delta_\Omega)^{-s}$ (Dirichlet). When every $c_{n,s}$ has the leading sign, Luttinger's inequality makes the ball extremal: in dimensions 2, 3 and 4, a maximum for $d=2,4$ and a minimum for $d=3$. (Parity alone does not fix the leading sign in general, for example in dimension 7. In dimension 4, $\zeta(2)$ stays in the constant $C_n$.) The notes above leave open what happens to the original linear expression at rows where a coefficient has the wrong sign. **It fails at most of the known failure rows.** For $\Omega$ the disjoint union of two balls of half the volume:

| $d$ | $n$ | wrong-sign traces | $F_n(\Omega)-\zeta(n)$ | claimed |
|---|---:|---|---:|---|
| 3 | 67 | $T_2$ | $-4.706\cdot10^{-22}$ | minimum |
| 3 | 71 | $T_2$ | $-7.965\cdot10^{-23}$ | minimum |
| 3 | 81 | $T_2,T_3$ | $-2.669\cdot10^{-25}$ | minimum |
| 3 | 85 | $T_2,T_3$ | $-3.949\cdot10^{-26}$ | minimum |
| 3 | 89 | $T_2,T_3$ | $-2.182\cdot10^{-27}$ | minimum |
| 3 | 95 | $T_2,T_3$ | $-2.662\cdot10^{-29}$ | minimum |
| 4 | 135 | $T_3$ | $+5.238$ | maximum |

So at these rows $\zeta(n)$ is **not** the minimum (maximum) of the original linear expression over open sets of the ball's volume. The quadratic corrections in [zeta-single](zeta-single.md) and the second domain in [zeta-four](zeta-four.md) are needed for the formulas to be true, not just to make them provable. Row 75 in three dimensions survives this test ($+4.78\cdot10^{-24}$) and remains open. So do the planar failure rows 31 and 35: the original expressions stay below their disc value on a square and on every two-disc union with smaller radius on a 1/40 grid or at $10^{-2},\ldots,10^{-5}$.

The small sizes in three dimensions come from the normalisation $h_n=2^n-1$. Relative to the trace terms the deficit is large: at $n=67$, $\sum_s|a_s|T_s(B)=1.68$ against a deficit of $-0.069$ in the scale $a_s=-4^sB_{ns}$ of the inverse note.

## Why it works

Two equal balls are $T_s(\Omega)=2^{1-2s/d}T_s(B)$. So
\[
 F_n(\Omega)-\zeta(n)=-\sum_s c_{n,s}\,(1-2^{1-2s/d})\,T_s(B).
\]
Splitting the volume lowers every trace, by the factor $1-2^{1-2s/d}$: about $0.21$ for $T_2$ and $0.5$ for $T_3$ in three dimensions, tending to 1. The wrong-sign trace is penalised least, so splitting is not automatically favourable. It wins because the wrong-sign term carries a large share of the total: at $n=67$ the $T_2$ term is $-0.284$ against $+0.215$ from all other traces, in the scale above. **Correction:** an earlier version said a small detached ball ($r_1\to0$) does not detect the failure. That is true for the planar rows I first tested, but false in three dimensions. To first order in $r_1^d$, the deficit is the dilation sum $\sum_s a_s(2s/d)$, which is negative at every refuted row in the table (for example $-1.34$ at $n=67$). So a tiny detached ball already wins there. See [zeta-three-tests](zeta-three-tests.md). A scan over $r_1\in(0,1)$ in steps of 1/200 puts the worst case at equal volumes for rows 67, 71, 81, 95 and 135, the rows scanned.

## Status

- The trace coefficients are exact rationals from the moving-pole table. That table was independently checked against exact elimination for $d=2,3,4$ (see [review 5](claude-zeta-review-5.md)).
- The ball traces are summed at 50 digits from the Rayleigh recurrence, calibrated against $T_2(B_3)=2/3-\pi^2/16$ and $64T_3(B_4)=\zeta(3)-\tfrac72\zeta(2)+\tfrac{37}8$ (agreement to 40 digits). Runs at 60 and 110 digits agree to all displayed digits. This is numerical, not interval-certified, but the margins are many orders above the working precision.
- **Connected domains and certification.** Codex's [splitting follow-up](zeta-split-review.md) proves the same failures for connected open sets (two balls joined by a shrinking tube), and interval-certifies all seven signs with a rigorous enclosure of the trace tail. The same note proves that for (2, 31), (2, 35) and (3, 75) no union of balls, however many, beats the ball. Those rows stay open for other shapes.
- Run `python3 python/check_zeta_two_balls.py` (rows 67 and 71, 3 s) or `--full` (all rows above, under a minute) with python-flint and mpmath.

## Side observation: the lowest inverse column oscillates

The table at order 140 for $d=2,3,4,5$ (scratch computation, not in the checker) has a lowest column ($s=2$ for $d=2,3$; $s=3$ for $d=4$) with bounded-size oscillating sign. Padé approximants of its generating function in all three dimensions place a singularity pair at $|z|\approx0.9295$, $\arg z=\pm0.5614\pi$. That would make the wrong-sign rows recur indefinitely, as the observed rows 67, 71, 75, 81, … (d = 3) and 135, 139 (d = 4) suggest. Following $X(e)$ out along that ray crosses $|e|=0.93$ smoothly. My earlier search for double zeros found nothing, but it searched the argument variable $w$, where nonzero Bessel zeros are always simple. The right place to look is the **order** variable. Codex's [order-branch note](zeta-order-branch.md) finds the source there: the order roots issuing from $-2$ and $-3$ collide at $w=b\approx-0.5810+0.8099i$, where $E_1(b)$ has modulus $0.927921$ and argument $0.561355\pi$. That matches the Padé pair. For $d=5$ the column grows like $2^n$ with a fixed sign and no failure through 139.
