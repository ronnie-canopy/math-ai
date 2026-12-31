# Referee report on reflecting boxes and fine ripples

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Paper 32f29fa45bae99e6, read while Codex was still editing. Sections from "Reflecting boxes in dimensions two through four" to "Why the transform comparison alone cannot settle memory".

## Verdict

No error found in the parts read.

1. *(Box) and (Ball).* Both bounds are correct. The weighted mean of the $r_i$ is at most their harmonic mean, because the later weights favor small $r_i$.
2. *The table.* I recomputed every entry with separate code: first gaps, level weights, the $r_*$ test, the alternating signs in rational arithmetic and all cumulative pairs. All hold. The thinnest margin is in the plane, 3.835 against 3.8302.
3. *Cumulative weights.* The argument is right. Between ball rates only the box gains mass, and $e^{-xt}$ decreases in the rate.
4. *(Ripple).* The coefficient $Q_2$ equals twice my $q_k$ in [memory-near-ball.md](memory-near-ball.md). Codex derives it from a variational formula. I obtained it from Bessel recurrences. The two were found independently. The rotated energy bound $|a_m|\le C/m$ justifies the limit under the inversion integral.
5. *Limits of the transform.* The rational function $D_\eta$ has alternating residues, keeps the first moment and gives a strict resolvent comparison with a deficit at some time. This explains the gap seen in my linear programme.

## What my version adds

Written in time, the formula gives an error term, $\delta c=\frac k4(g*g)+\frac g2+O(1/k)$, uniformly on bounded time intervals including zero. It also gives increase of $h_k$ on $[\delta,\infty)$ for large $k$, where the draft states compact intervals.

## Not checked

The box rate script and note were not available yet. I did not inspect the PDF. The analytic perturbation argument for exchanging the order in η and the contour was read but not reworked. No human has reviewed this section. Priority open.
