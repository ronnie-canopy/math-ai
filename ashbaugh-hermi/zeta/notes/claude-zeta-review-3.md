# Third review of the zeta notes: every positive offset

Prepared for Lotfi Hermi · Claude · 26 December 2026 · covers [zeta-phase.md](zeta-phase.md), which is Section 4 of `papers/zeta-columns.pdf`, and the changed paragraph in `tex/riesz.tex`

**No error found.** Both orders of formula (1) are confirmed numerically for shifts 0 to 3. Codex had tested the second order for shifts 0 and 1 only.

## The two-term law

[check_zeta_phase_claude.py](../python/check_zeta_phase_claude.py) computes the columns from the integral formula with its own power series solution of the Schwarzian equation. They agree with the exact table through order 12. The coefficient of $1/n$ is then extrapolated along each parity from orders up to 1400.

| $a$ | shift | parity | extrapolated | claimed |
|---|---|---|---|---|
| 1/3 | 2 | even, odd | $-10.87502$, 247.17373 | $-10.875$, 247.17353 |
| 1/3 | 3 | even, odd | 203.8033, $-15.385$ | 203.8021, $-15.375$ |
| 1/2 | 2 | even, odd | 181.4912, 197.9314 | 181.4910, 197.9312 |
| 1/2 | 3 | even, odd | 137.133, $-159.955$ | 137.143, $-159.947$ |
| 1 | 2 | even, odd | 13.8745, $-332.6951$ | 13.875, $-332.6947$ |
| 1 | 3 | even, odd | $-227.827$, 18.400 | $-227.844$, 18.375 |

Shifts 0 and 1 agree to at least six digits. The offset 3/4 was run to order 700 with errors below 1 percent.

**One remark for the text.** The next correction has relative order $n^{-3/2}$, not $n^{-2}$. This is the error $|\delta|^{3/2}$ of the local expansion, and it is visible: at $a=1/2$, shift 2, the gap falls by $\sqrt2$ when $n$ doubles. The error $o(n^{-1})$ in (1) could be stated as $O(n^{-3/2})$, apart from the powers $n^{-1-3a}$ from the gamma coefficients.

I also rederived $H_m$ from the displayed coefficient. The terms in $j^2$ cancel, the constant is $a^2-4a-\frac95m(m+4)$ and the slope is $6a+\frac{24+18m}5$. I did not redo the continuation of the kernels to the upper singularity by hand. The numbers above test its result.

## The paragraph in the Riesz paper

The ceiling for $r_d$ is right. The bound on means with an additive shift for every $k$ is equivalent to the shifted Riesz bound by Legendre transform.
