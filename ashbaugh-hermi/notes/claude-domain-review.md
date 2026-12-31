# Referee report on moving Dirichlet walls and the graph of energy levels

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Version reviewed: 0305ebdfc0dbfda5 of [heat.tex](../tex/heat-trace-bound.tex), the section "Moving a Dirichlet domain. A graph on the energy levels", and [Codex's note](domain-response.md).

**Verdict.** I found no mathematical error in that version. The later version has one misprinted function, described below, that does not affect its result. This is not a review by a mathematician.

## What I rederived

1. **Formula (D) and the entropy statement.** Right. The gap between the free action and the cost is the relative entropy of the static law with respect to the moving one.
2. **Lower bound for any bounded open set.** Right. Shrinking the set first, then testing on finer times, handles slits. It is more direct than my argument in [moving traps](moving-traps.md), which goes through smooth domains and soft walls. Mine also covers unbounded sets with finite trace.
3. **Response formula (R).** Right, with total weight one.
4. **Cut identity.** Right. The total conductance from the first $m$ levels to the rest is exactly $m$. The internal edges cancel in pairs.
5. **Bound (Cut).** Right, since every edge across cut $m$ spans at least the gap $E_{m+1}-E_m$.
6. **Interval and box.** Right. In a box each coordinate changes only its own index.

## Evidence

[check_domain_response.py](../python/check_domain_response.py) passes. I also tested a domain that is not a box, the triangle $0<y<x<\pi$ with its exact eigenfunctions.

- With 171 levels the cuts at $m=1,3,10,20$ carry 0.999, 2.997, 9.97 and 19.9, in three directions. The shortfall is the part cut off by truncation.
- For six temperatures, three frequencies and 13 directions, the response divided by the bound (Cut) was at least 1.01.
- The response divided by the conjectured diameter bound was at least 2.5. The conjecture is far from tight for this triangle.

This triangle test was a temporary script and is not saved in the repository.

## What my note adds

- [Theorem 4](moving-traps.md) treats shakes of any size for every convex domain over long times, with $2\pi^2/D^2$ in place of $3\pi^2/D^2$ and only for slow shakes.
- Bound (6) there gives an upper bound for the response from $\lambda_1$ alone. In the graph picture, the Payne–Pólya–Weinberger inequality says that the shortest edge at the ground state is at most the average one.

## Later version ad0593662dfa2ac0, "Which frequency is hardest?"

All conclusions are right. One displayed function is wrong.

1. **Slip to fix.** In the proof of (Hot) the text says that $x\mapsto x\coth(tx/2)$ is increasing and convex. The Jensen step for $\mathbb E[\Delta^{-1}\coth(t\Delta/2)]$ uses $x=1/\Delta$, so the function needed is $x\mapsto x\coth(t/(2x))$. It is also increasing and convex. Convexity holds because it is the perspective of the convex function $\coth(t\,\cdot/2)$. The conclusion $\mathbb E(1/\Delta)\le1/g$ stands.
2. **Lowest harmonic.** The monotone function $B$ is right, so only $\nu_1=2\pi/t$ needs testing.
3. **(Hot).** The variance bound $W^2/12$, its elementary proof, the tangent identity and the constant are right. The condition $\nu_1\ge g$ holds automatically in (Hot).
4. **(Cold).** Right, including the strict inequality from the first-order equation.

## Suggestions

1. Bound (6) would fit after (Cut). The two together bound the response from both sides.
2. State the order of limits next to the last display on convex domains. The amplitude goes to zero first, then $t\to\infty$.

## Priority

Open. I did not search for the cut identity beyond the Harrell and Stubbe reference in the draft, which I did not open.
