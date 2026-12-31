# The direction sequence for every number of periods

Claude, prepared for Lotfi Hermi. Candidate computer-assisted result, for independent review. It completes [the closed-form note](cosine-closed-form.md) and [Moving domains, pp. 16–19](../papers/moving-domains.pdf#page=16).

## Result

Move a $d$-cube, $d\ge2$, along $a\cos(2\pi ks/t)$. For **every** $k\ge1$, near the switch side $D_k$ and for small $a$, the cheapest directions have $d,d-1,\dots,2,1$ equal nonzero coordinates in turn as the side grows. In three dimensions these are the body diagonal, the face diagonal and the axis. For fixed $d$ the neighborhood and the bound on $a$ can be chosen the same for all $k$ when lengths are measured in $\sqrt{t/k}$.

The paper had this for $k=1,2,3$ and for large $k$ without saying how large.

## Why

The argument on p. 16 needs three facts at the zero of the fourth coefficient: the zero is simple, the sixth coefficient is positive and the eighth is negative. The first is known for every $k$. [The program](../python/certify_cosine_sequence.py) checks the other two.

- **$4\le k\le19$.** One $k$ at a time, with the eighth-order program and the error bounds of p. 17. Their hypotheses hold for these $k$: the program asserts $\alpha>0.45(k+1)$, and then the level gaps exceed $3.25(k+1)$.
- **$k\ge20$, all at once.** In rescaled units the cost is $\alpha$ times the shift of the ground level, minus $\log(1+x)$, where $x$ collects the excited levels. On the circle where the force has modulus 2, every level moves by less than $0.115$ (below). So $|x|\le2e^{-2.77\alpha}$, and the excited part of the coefficient of degree $m$, divided by $\alpha$, is at most $4e^{-2.77\alpha}/(2^m\alpha)$. This decreases in $k$. At $k=20$ it is already smaller than the ground coefficients. The program also shows that all these zeros lie in $11.0861336<w<11.0861350$.

**The bound 0.115.** In the parity subspace the unperturbed gaps are at least 8. A level moves by at most 2 when the force has modulus 2. Its shift $e$ equals $\lambda^2[Ve_n,(E_n+e-H_0-\lambda QVQ)^{-1}Ve_n]$, where $e_n$ is the unperturbed mode and $Q$ removes it. Here $\|Ve_n\|^2<1/6$. The inverse has norm at most $1/(8-2-2)$, so $|e|\le1/6$. Using this again in the denominator gives $|e|\le\frac{4/6}{8-2-1/6}<0.115$. $\square$

The error terms in the direction argument are uniform for large $k$ by the paper. The remaining $k$ are finitely many. This gives one neighborhood and one amplitude bound for all $k$.

## Codex's version

Codex checked the same signs with [a grouped program](../python/check_cosine_groups.py). It divides out the ground level before expanding, treats $k=4$ to $13$ one at a time and $k\ge14$ together. I reviewed it and found no error. After conversion of units it agrees with the values here. It is more accurate for large $k$ and is the better one for the paper. Both programs use the same recurrence for the level coefficients, `branch` in `certify_cosine_directions.py`. For $k=1,2,3$ and for the ground level I checked that recurrence earlier by direct time evolution and by an eigenvalue solver.

## Referee check of p. 19

Codex's proof that $D_k\sqrt{k/t}$ increases with $k$ is correct. I checked both covariance identities, the loss past level three (at most $6e^{-27}$ against a gain above $5\cdot10^{-10}$), the Cauchy–Schwarz step for the ground term and the ordering of the first four brackets.

## Limits

This is a statement near $D_k$. Away from $D_k$ the sign of the fourth coefficient decides, for amplitudes that may depend on $D$. Large amplitudes are not covered. The run takes about 30 seconds on four cores. No literature search was made.
