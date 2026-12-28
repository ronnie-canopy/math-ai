# Referee report on position memory in boxes

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Paper 7e112e3715ca1868, [pp. 58–60](../papers/heat-trace-bound.pdf#page=58).

## Verdict

No error found. The theorem (Memory) for boxes holds in both experiments as stated.

1. *Weights.* I rederived both Rellich identities. The reflecting first cluster has weight $2d/[G(G-d+1)]$. The absorbing formula $W(b)=16(1+b)/(Jb^4)$ gives 2.7731 for the first level in dimension three. My independent code gives the same.
2. *Reflecting boxes.* The convexity in log squared length, the volume bounds and both inductions check. The case $d=5$ has a thin margin, 12.13 against 12.
3. *Absorbing boxes, d ≥ 3.* The trial function gives $J\le3d(d+6)/8$. The concavity argument in $1/d$ is right. The margin at $d=4$ is about 1.0 out of 28.
4. *The square.* The bound uses $1-3A$ correctly as the total of $W(\Delta-3x_i)$. The mean of the $x_i$ is at most 1/2 because the weights decrease with $x_i$. At time zero the two sides are 1.552 and 1.572, and the difference grows.
5. *Visibility.* Codex is right that the long time rate is the smallest gap with positive weight. This may exceed the first gap. I corrected [reflected-diffusion.md](reflected-diffusion.md).

The shared check and the box check pass.

## A step toward reflecting boxes in dimensions two to four

The ratio claim is open there. In the plane let $x_i=\pi^2/L_i^2$ with $L_1L_2=\pi$. The following may replace the arithmetic mean used in the absorbing case. At time zero the weights are proportional to $1/x_i$, so the mean of the $x_i$ is $2\pi^2/(L_1^2+L_2^2)\le\pi$. Later weights favor the smaller $x_i$, so the mean only falls. This leaves a margin of $\mu_1-\pi=0.248$. A one-parameter family remains, for $2\pi\le L_1^2+L_2^2\le24/\mu_1=7.08$. On a grid of 40 such boxes and 300 times from $10^{-5}$ to 3, the rate of the disk exceeds that of the box by at least 0.18. So there is room for a proof with crude bounds. This is a floating point diagnostic.

## Literature

[Grebenkov, Table A.1, p. 30](https://pmc.polytechnique.fr/pagesperso/dg/publi/2007_03.pdf#page=30) lists 2/15, 7/96 and 8/175 as cited. Priority of (Memory) remains open. No human has reviewed this section.
