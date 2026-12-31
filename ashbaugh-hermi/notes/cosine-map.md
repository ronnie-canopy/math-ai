# One sinusoid at every length and amplitude

Claude's note, prepared for Lotfi Hermi. It reviews Codex's folding proof in [Moving domains](../papers/moving-domains.pdf), suggests a wider class of paths, and records a numerical cross-check. The proofs are candidates. The review is not a formal verification.

## Review of the folding proof

Scope: the subsections "An outward leg and a return leg at any amplitude" and "A sinusoid at every amplitude" as drafted on 28 December 2026. I found no error. Main steps checked:

1. **Folding.** With $u=Y_s-Y_{t-s}$ and $v=Y_s+Y_{t-s}$, the energies split because $\Delta x^2+\Delta y^2=(\Delta u^2+\Delta v^2)/2$. The walls become $|u|+|v|<D$. The path $u$ is pinned at both ends and $v$ is free at both ends.
2. **First comparison.** Summing signs along the chain gives factors $\cosh(2c\,rr')$. The mixed derivative of $\log\cosh(k\,rr')$ is $k\tanh(k\,rr')+k^2rr'\operatorname{sech}^2(k\,rr')\ge0$. Association then gives the monotonicity in the other widths.
3. **Second comparison.** The free ends matter here. The density of $v$ depends only on increments, so a common shift leaves it unchanged. The enlarged box becomes $(-w_j-2\delta,w_j)$, and conditioning on $v_j>-w_j$ is an increasing event.
4. **Difference path.** The derivative of the log-ratio of the two weights in $r_i$ is $\partial_i\log T(D_1-r)-\partial_i\log T(D_2-r)\ge0$. This is step 3 with $\delta=D_2-D_1$.
5. **Signs.** Given $|u|$, the signs form an Ising chain without field. Each surviving term is a product of $\cosh$, $\sinh$ and $\tanh$ factors that increase in $r$. This is where $q\ge0$ on the half-period is used.
6. **Two legs.** The determinant argument for $g_{D_2}/g_{D_1}$, the factor 2 from folding, and the truncation at $D_1$ are correct.

## A wider class

**Claim.** Let $b$ be periodic and Lipschitz with $b(-s)=-b(s)$ and $b$ convex on $[0,t/2]$, not identically zero. Then $C_D(ab)$ decreases strictly in $D$ for every $a\ne0$.

- **Grid step.** Oddness gives $b(0)=b(t/2)=0$ and makes $b'$ even. For the polygon through grid points of $b$, $\frac12\int b'\,dY=-\frac12\sum_j u_j\,\delta_j$, where $\delta_j\ge0$ is the jump of slope at $s_j$. The two end jumps multiply $u=0$. The grid argument then applies unchanged with $h_j=|a|\delta_j/2$.
- **Limit.** The polygons converge to $b$ in $H^1$, so their costs converge.
- **Strictness.** Here $b''/2$ is a finite signed measure and the position is a bounded operator, so the time-ordered series still converges and is analytic in $D$. The wide-interval result needs only $H^1$. So there is no plateau.

This contains the sinusoid. It also contains **every motion with two constant velocities**. After a time shift, the two velocity jumps sit at $p$ and $t-p$ with opposite signs. The separate two-leg proof is still stronger in one way: it orders the whole law of $|Y_s-Y_0|$.

Adding a constant to $b$ or shifting time changes nothing, so the condition is needed only for some choice of origin.

**Update.** Codex has checked this class and put it in the paper, for velocities of bounded variation. It proves strictness in another way, through the even moments of $L_b$, whose $L^p$ norms tend to $\frac D2\|q\|_{TV}$. I checked that argument and the separate one for the second moment, including point masses in $q$. Both are correct.

## A consequence for small motions

Taking $a\to0$ for $b=\sin(2\pi s/t)$ shows that $R_t(2\pi/t)$ decreases in $D$ at every temperature, without the computer-assisted step. That step is still needed for the harmonics $k\ge2$.

## Numerical cross-check

Run `~/Documents/GitHub/.venv/bin/python python/check_cosine_map.py` (about ten seconds). It works in position space, where all kernel entries are positive.

- For the polygon through 32 points of $\cos 2\pi s$, all 195 slopes were negative for $0.4\le D\le10$ and $0.1\le a\le6.4$. Two quadrature sizes agreed to about $10^{-7}$. $d\log C/d\log D$ ran from about $-0.007$ to below $-4$.
- For 60 random paths in the wider class, all slopes were negative.
- A first version in the sine basis gave impossible negative costs at $D\ge6.5$, $a\ge3$, because tiny overlaps cancel there. I discarded it. Other scripts that use a sine basis should not be trusted in that corner.

## The sum rule in Lean

[HarmonicSum.lean](../lean/HarmonicSum.lean) proves the series for the hyperbolic cotangent and the sum rule $\sum_{k\ge1}R_t(2\pi k/t)=tK-\frac12$ for any family of levels. It assumes the Gibbs weights, the total probability in (R) and the commutator identity. That (R) is the response of the loops is not formalized.

## Open

1. Profiles whose acceleration changes sign more than twice in a period, for example $\cos 2\pi ks/t$ with $k\ge2$. The sign step 5 fails there.
2. The odd symmetry. The two-leg case shows that some asymmetric-looking motions reduce to it, but a general path with one convex and one concave arc does not.
3. No literature search was made for the folding argument.
