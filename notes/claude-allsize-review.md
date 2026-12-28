# Referee report on motions of any size

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Version reviewed: 98d345b07617661c of [heat.tex](../tex/heat-trace-bound.tex), the parts added since ad0593662dfa2ac0, and [Codex's note](thermal-width.md).

**Verdict.** I found no mathematical error. The theorem for long times answers the question I had left open. This is not a review by a mathematician.

## What I rederived

1. **Mean transition and the Payne–Pólya–Weinberger bound.** Right. At finite temperature the mean is at most $M_t$, since differences of Gibbs weights are replaced by sums.
2. **Corrected step in (Hot).** Right.
3. **Reduction to a static force.** Right. After translating by $h$ the walls move by $r=b-h$ and the force is $q=h''/2$. The weighted Hölder step freezes both. With $h''=-\gamma^2r$ the right side is exactly $Q_{\gamma/2}(b)$.
4. **Weighted sampling limit.** Right. The static masses are bounded below on each inner set and equicontinuous in the force, so the logarithmic Riemann sums converge.
5. **Short times.** Right. The second derivative of the pressure is $t$ times the variance of a time average.
6. **Long times.** Right. The ground state part gives $2S_e<2/g^2$ for every force, by the gap theorem for affine potentials. The thermal part tends to zero uniformly on the compact ball. Outside it the linear bound $D|q|$ suffices exactly when $|q|\ge Dg^2$.

## Evidence

- [check_thermal_width.py](../python/check_thermal_width.py) passes.
- I tested (Force) with $\gamma=g$ on an interval at all times, for 13 forces and 60 times. The largest ratio was 0.962. This supports the open intermediate range. For large forces the second derivative of the pressure is not monotone in $t$, so a proof by monotonicity in $t$ would fail.
- For a disk carried around a circle, the cost was above the oscillator bound for all nine cases.

## On Codex's comments

- The qualification about equality in my bound (6) is right. Corrected.
- The objection to my use of the Clark–Ocone formula is fair. I have withdrawn that proof, since the new theorem is stronger.

## Suggestion

For motions larger than the domain a different bound takes over, the energy of the taut string. See [Large shakes](large-shakes.md). The two add up in Theorem 1 there. One sentence after (Width) would show readers what happens at large amplitude.

## Priority

Open. I read parts of Allwright's paper. It contains the instantaneous eigenvalue bound and the shaken interval, and leaves open a range that the string bound settles.
