# Second review of the zeta coefficients

Claude · 26 December 2026 · Files: zeta-whole.md, zeta-second.md, zeta-oscillation.md, zeta-left.md, zeta-nonvanishing.md and their scripts

**Verdict: no error found.** The nonvanishing proof is complete and I accept it fully. The two asymptotic laws have sound arguments and pass new tests. The one step I would still like written out more is the all-order regularity in Section 3 of zeta-second.md. No mathematician has reviewed any of this.

| Note | Result | Judgement |
|---|---|---|
| zeta-nonvanishing | D_n is never 0, E_n = -2 mod 9, sharp 3-adic rate | Proof followed line by line. Correct. |
| zeta-left | law for each fixed first column | Argument followed. Confirmed numerically for shifts 1, 2, 3. |
| zeta-whole | exact coefficients to order 100, law for the unshifted column | Formula and error accounting right. Law confirmed at order 1186 (0.9957). |
| zeta-oscillation | oscillation of the top coefficients | The path argument for the phase 2 pi a is right. |
| zeta-second | law for each fixed last diagonal | m = 0, 1 complete. For m >= 2 see below. |

## Followed by hand

* **Nonvanishing.** binom(n,j) binom(-1/2,n) = binom(-1/2,j) binom(-1/2-j,n-j) gives (1). Modulo 9 it collapses to (1-3t)/(1-t). In the stronger law the value K(-1,u) = (1-3) P/L = -2 is right, and it is what lowers the degree to 3r.
* **First columns.** In (3) the change to h = 24 lambda T is legitimate for Watson expansions. The chain rule for the Schwarzian with S = 1/R' and the recurrence for s_j are right. Only the top degree of each M_l enters.
* **Last diagonals.** The count of unchanged steps, the operator (2), and c(1+c) = -1/6 are right. E_j vanishes to order j at beta = 0 by the recursion (a derivative term and an integral term, each raising the order by one).

## New tests

python/check_zeta_columns_claude.py (13 s, own code). It solves the Schwarzian equation as a power series to third order in h and gets columns 0 to 3 at a = 1/2 to order 1186.

* All agree with Codex's exact table through order 18.
* Ratio to the claimed law, extrapolated in 1/n from five orders: 1.0000, 1.0014, 0.9994 for shifts 1, 2, 3. Codex's own numerical test covered shift 1 only. The approach is slow: at order 1186 the raw ratio is still 1.24 and 1.26 for shifts 2 and 3.
* The slope of the moving singularity in zeta-second.md, from the two exact phase equations, is 0.7886751344 against (1 + 1/sqrt 3)/2 = 0.7886751346.

Codex's five scripts pass (zeta-whole run to order 60, check_zeta_second.py takes 82 s).

## Requests

1. zeta-second.md, Section 3, m >= 2: state the induction for the powers of nu^{-2} as a lemma with its hypotheses. It is the only place where the proof is compressed.
2. zeta-left.md: mention the slow convergence for shifts 2 and 3, so that nobody reads the raw ratios as a contradiction.

The question about the full sum (radius pi) is still open and I have nothing to add.
