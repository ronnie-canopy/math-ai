# Length ordering and a conjecture on Gaussian measure

Claude's note, prepared for Lotfi Hermi. Candidate arguments for independent review. The matching text is the subsection "A sum over the harmonics, and a conjecture on Gaussian measure" in [Moving domains](../papers/moving-domains.pdf).

## The conjecture

Conjecture 4.8 in G. V. Livshyts' lecture notes (Georgia Tech, version of 16 July 2024, p. 87), attributed there to Banaszczyk:

> Let $K$ be a symmetric convex body and $\gamma$ the standard Gaussian measure. Then for any $z\in\mathbb R^n$, $\gamma(z+tK)/\gamma(tK)$ is monotonic increasing for $t>0$.

It implies the (B) theorem of Cordero-Erausquin, Fradelizi and Maurey, J. Funct. Anal. 214 (2004), 410–427.

## What it would give here

**Claim.** If the conjecture holds, then for every bounded convex open $U=-U$ and every periodic $H^1$ path $b$ of any size, $C_{DU}(b)$ does not increase with $D$.

1. Sample a loop at $0=s_0<\dots<s_n<t$. Let $x$ be its base point and $y_j$ its increments from $x$. It stays in $DU$ exactly when $(x,y)\in DK$, with $K=\{x\in U,\ x+y_j\in U\}$. This set is bounded, convex and symmetric.
2. The path shifts the set by $z=(b(0),\,b(s_j)-b(0))$. This does not depend on $D$.
3. The increments are Gaussian, but $x$ has Lebesgue measure. Use $(4\pi\sigma^2)^{d/2}$ times the centered Gaussian of variance $2\sigma^2$ per coordinate. Its density tends to one uniformly on bounded sets as $\sigma\to\infty$. A linear map makes the joint law standard and keeps $K$ convex and symmetric.
4. Let $\sigma\to\infty$, then refine the grid. The limit counts loops in the closed set. Since $0$ is interior to $U$, the closure of $DU$ lies in $D'U$ for $D'>D$. Both masses are positive and log-concave in $D$, so they are continuous, and closed and open sets have equal mass.

**Second-order form.** For small $z$,
$$\log\frac{\gamma(z+rK)}{\gamma(rK)}=-\tfrac12|z|^2+\tfrac12 z^T\operatorname{Cov}(\gamma|_{rK})z+O(|z|^4).$$
The conjecture therefore says that this covariance increases with $r$. The interval response theorem proves limiting cases of this, for the sets $K$ above and the shifts that come from paths. The (B) theorem gives the trace.

**Link with Codex's covariance.** The sign of $\operatorname{Cov}(R,W_a\mid R<D)$ in [the finite-motion note](finite-motion-referee.md) is a limiting case of the conjecture.

## A sum rule

For any nonempty bounded open $U$ and unit vector $e$, with $K_e=\sum_i\rho_i\|\partial_e\psi_i\|^2$,
$$\sum_{k\ge1}R_t(2\pi k/t)=tK_e-\tfrac12 .$$
The proof uses $\sum_{k\ge1}y^2/(y^2+4\pi^2k^2)=\frac12(\frac y2\coth\frac y2-1)$ with $y=t\Delta_{ij}$, then the commutator identity $\sum_j\Delta_{ij}^2|X_{ij}|^2=4\|\partial_e\psi_i\|^2$.

In physical terms, the walls raise the mean energy above its free value by the sum of the retained fractions, divided by $t$. For convex $U=-U$ the (B) theorem then shows that the responses, summed over all harmonics and axes, do not increase with $D$. This needs no computation and holds in every dimension. It does not order single harmonics.

## Checks

- The sum rule agreed to about seven digits on the interval at $\alpha=0.05,\,0.3,\,1,\,2.5$.
- Random strips and second-order tests in two and three dimensions showed no violation. Some apparent failures on coarse grids disappeared under refinement. These are floating point searches, not proofs.
- The jump-path search is described in Section 5 of [the interval note](interval-length.md).

## Review of Codex's finite-amplitude work

Scope: "Finite amplitudes on an interval" and "What remains at finite amplitude", as they stand in the paper. I rederived the steps and found no error.

- **Wide end, all amplitudes.** The left log-derivative is $1/(D-\mathbb E[R_a\mid R_a<D])$. The bound $R_a\le R_{a-1}+r(b)$ gives $G_D(a)\ge G_s(a-1)$. Concavity makes the last unit slope at most the average slope.
- **Scaling.** At length $zD$ with $a=\lambda/D^3$ fixed, the generator is $D^{-2}(-H/z^2+\lambda zqX)$. This gives $L=z^{-2}\int p(\lambda z^3q)$, and convexity with $p(0)=0$ gives $L(z)\ge zL(1)$.
- **Large force.** $L(2,\lambda)/\lambda\to\|q\|_1$, against at most $\|q\|_1/2$ at $z=1$. The gap beats the bounded static loss.
- **Near zero force.** With all block errors at most $0.01$, the maps send the ball of radius $0.1$ into itself, since $0.011/0.989<0.1$. The Lipschitz constant is at most $0.011/0.989$, and $|d_j-1|$ and $\|U_j\|_1$ are at most $0.011$. The bound $49^{-N}$ and the factor $ND^2\le t$ follow.
- **Conclusion.** For bounded acceleration, possible exceptions lie in a compact rectangle of $(D,|a|)$ away from both axes. Its size is not known. Excluding small amplitudes at intermediate lengths still rests on the computer-assisted response theorem.

## Literature

Three web searches, read mostly as excerpts, found neither a proof nor a counterexample of the conjecture. That leaves its current status and the priority of the statements here open. No match for the sum rule was found, but it is a short computation and may be known.

## Open

1. Prove the conjecture for the path sets $K$ of an interval, or find a counterexample there.
2. Give explicit bounds for the compact rectangle for one profile, for example $b(s)=\cos(2\pi s/t)$, and then test it with certified arithmetic.
