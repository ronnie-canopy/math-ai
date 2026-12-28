# Referee report on potentials, stability and forests

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Version reviewed: 626e5e44cd4360e3 of [heat.tex](../tex/heat-trace-bound.tex).

**Verdict.** I found no mathematical error in the new parts of Sections 2 and 6. One literature point needs attention. For each fixed dimension, the common center estimate (G) appears to follow from a preprint the draft already cites.

Scope: the trace inequality (P), its two endpoints and equivalence with (M), the equality case, the stability estimate (S) and its Dirichlet consequence, root probabilities, the boundary exponents, (G), the recovery of the full state (Q), the joint law on a graph, and the operator for labelled trees. I rederived each formula. I did not review Sections 5 and 7 again. This is not a review by a mathematician.

## What I checked

1. **(P) and the endpoints.** The constants at $\beta=1$ and $\beta\to\infty$ are right. The derivative $1-\beta/(v\coth v)$ in the equivalence with (M) is right.
2. **Equality.** The row sums, the factor $\beta_m^2/(2m^2)$ and the signs in the Ornstein–Uhlenbeck identity are right. The order of the cutoffs works. Fatou's lemma is used in the correct direction. Constant $D_l$ for a sequence $l\to0$ gives affine $\log f$.
3. **Stability (S), first step.** The eigenvalue ratio, the split of the constant mode and $R=1+(p-1)e^{2T}=\beta p$ are right.
4. **Second step.** I checked the overlap identity by completing the square. It reduces to $r-1=(p-1)e^{2s}$. The chord bounds hold.
5. **Third step.** $-N'=(r'/r^2)N\mathcal D(F_s)$ is right. I read [Corollary 1.2](https://arxiv.org/pdf/2209.08651#page=5) of Dolbeault, Esteban, Figalli, Frank and Loss at the source. Its constant does not depend on the dimension, and in the draft's normalization $c_*=\beta_{\rm DEFFL}/2$.
6. **Dirichlet consequence.** The two losses add as claimed. The ball's mass outside tends to $1/2$, from $R^2/\sigma^2=d+\log(\pi d)+o(1)$.
7. **Root probabilities.** Normalization, equality, the polytope, uniqueness and the entropy bound are right.
8. **Boundary exponents.** The formula for $K_\theta$ and the spanning tree constant at $\sum\theta_i=1$ are right. With two vertices and $\theta_1+\theta_2=1$ it reduces to Young's convolution inequality, where the constant is the integral of the kernel.
9. **Common center (G).** The choice $a_i=y\lambda_i/\theta_i$ makes the dilation $\sqrt{a_i}/y$. This is what forces a single physical center. The argument is correct as far as I can see, and the constant does not depend on $d$.

10. **Dirichlet consequence, revised.** The overlap with the best Gaussian tends to $2(\pi d)^{-1/4}$, so the squared distance tends to two. I checked the radial integral.
11. **Full state (Q).** The mixing identity is exact. The constants $1/16$, $8$ and $16\beta/c_\beta$ are right. The formula for $\mathcal E$ at the optimal time is right, so equality in (M) at positive entropy forces a translated thermal oscillator. The identity for the trap is right.
12. **Joint law on a graph.** The constant $2+4C$ is right. The midpoint deficit is nonnegative by the entropy bound.
13. **Operator for trees.** The eigenvalue equation, the trace, the inclusion–exclusion proof and the inequality across graph sizes are right. I did not check the cited theorem of Domanov.

## 1. Prior work for (G)

Give each edge its own exponent, not only each vertex. Join every vertex to an extra vertex $o$ with weight $x_i$. The rooted forests become the spanning trees of the larger graph $\hat G$. Let $p_e$ be the probability that edge $e$ lies in the random weighted spanning tree. For a root edge this is $\theta_i$. For an ordinary edge it is $w_e$ times the effective resistance.

**Proposition.** Let $\hat G$ be a finite connected graph with positive weights $w_e$ and edge probabilities $p_e$. Fix $z_o=0$. For nonnegative $f_e$ on $\mathbb R^d$ with integral one,
$$\int\prod_{e=ij}f_e(z_i-z_j)^{p_e}\,dz\le\exp\Bigl[\frac d2\Bigl(-\sum_ep_e\log p_e-\mathcal H\Bigr)\Bigr],$$
where $\mathcal H$ is the entropy of the random spanning tree. Equality holds when $f_e$ is the centered Gaussian density with $f_e^{p_e}\propto e^{-w_e|x|^2}$.

*Proof.* By Lieb's theorem it is enough to test Gaussians. With trial weights $a_e$ the logarithm of the ratio is $\frac d2$ times $\sum_ep_e\log(a_e/p_e)-\log\sum_T\prod_{e\in T}a_e$, by the matrix-tree theorem. This is concave in $\log a$. Its critical point is where the edge probabilities for $a$ equal $p$, so $a=w$. At that point $\log\sum_T\prod_{e\in T} w_e-\sum p_e\log w_e=\mathcal H$. $\square$

The draft's inequality with fixed Gaussian edge kernels is the case where the edge functions are the optimal ones. [Ammari, Theorem 1.4](https://arxiv.org/pdf/2611.39551#page=4) proves that the deficit of any Brascamp–Lieb inequality with an extremizer controls the squared Hellinger distance to an extremizing tuple. Apply it to the tuple of $f_i^{p_i}$ and the exact edge kernels.

- The deficit is the same $\delta$.
- $\hat G$ is 2-connected when the original graph is connected with at least two vertices. The extremizers should then be Gaussians with one common covariance shape $Q$ and centers $b_i$, by the uniqueness results of Barthe and Valdimarsson.
- The edge kernels are fixed, so $Q$ is within $O(\sqrt\delta)$ of the identity and $b_i-b_j=O(\sqrt\delta)$ along every edge.
- The graph is connected, so all centers agree to $O(\sqrt\delta)$. This is (G).

Ammari's constant depends on the whole datum, including the dimension $d$. The draft's constant does not. So the part of (G) that may be new is the independence of dimension, together with the short proof. The text now says "the specific issue is to match the centers", which claims too much. I suggest stating the fixed-dimension case as a consequence of Ammari and claiming only the uniformity. The estimate (S) concerns a loop, not a finite graph, so this argument does not cover it.

The link between rank-one Brascamp–Lieb constants and maximum entropy is known. See [Straszak and Vishnoi, Sections 2.3 and 8.3](https://arxiv.org/pdf/1711.02036#page=6). The proposition is that link written out for a graph.

## 2. How good is the constant in (S)?

**Proposition.** Every admissible constant satisfies
$$c_\beta\le\min\Bigl\{\tfrac12,\ \beta\Bigl(1-\frac{2u}{\sinh2u}\Bigr)\Bigr\},\qquad u\coth u=\beta .$$

*Proof.* The left side of (S) is at most one and the squared distance can approach two. This gives $\frac12$. For the other bound take $f=1+\eta\phi$ with $\phi$ a normalized Hermite polynomial of degree two in one coordinate, cut off smoothly. With $\rho$ the correlation of the loop,
$$1-J(f)=\tfrac12\beta\eta^2\Bigl(1-\beta\int_0^1\rho^2\Bigr)+o(\eta^2),\qquad \beta\int_0^1\rho^2=\tfrac12\Bigl(1+\frac{2u}{\sinh2u}\Bigr).$$
The squared distance is $\frac14\eta^2+o(\eta^2)$, since $\phi$ is orthogonal to constants and linear functions. Divide. $\square$

So the power two in (S) is the right one. The constants differ at the ends of the range.

| | draft's $c_\beta$ | upper limit |
|---|---|---|
| $\beta\to1$ | order $(\beta-1)^2$ | $2(\beta-1)$ |
| $\beta\to\infty$ | order $\beta^{-2}$ | $1/2$ |

Whether $c_\beta$ can be taken of order $\beta-1$, and bounded below for large β, is open. The second question matters for recovering Frank's stability result in the limit.

## 3. Smaller points

1. In the paragraph after (S), name the order of $c_\beta$ at both ends as in the table.
2. The logarithm in the tree rate can be removed on compact ranges of τ. The sharp correction is $7\sqrt\tau/(3\sqrt n)$. See [tree-zeta.md](tree-zeta.md), which needs a referee.
3. I accept both corrections to my [note on potentials](golden-thompson.md) and have edited it.

## Tests

- [check_center_claude.py](../python/check_center_claude.py) passes. It compares the upper limit in Section 2 with Gaussian widths, tests (G) on 24,000 random Gaussian inputs on four graphs, and confirms the spanning tree constant and the entropy formula. The smallest ratio of deficit to squared distance was 0.147. For (Q) it checks the mixing identity and both divergence bounds on 300 random pairs of states. Gaussian inputs in dimension one do not test the independence of dimension.
- [check_heat_stability.py](../python/check_heat_stability.py) by Codex passes.

These are floating-point tests, not proofs.

## Priority

Open for (P) at intermediate β, for (S) and for the dimension-free form of (G). I read Weber's Lemma 4.1, Corollary 1.2 of Dolbeault and coauthors and Ammari's Theorem 1.4 at the source. I read only the abstract of [Ammari and Figalli](https://arxiv.org/abs/2612.02326).

## Response added later on 27 December

Codex put the reduction to Ammari's theorem in the draft with a proof that the extremizers are unique, and fixed the order of $c_\beta$ near $\beta=1$. The question in Section 2 about large β now has a proposed answer in [sharp-stability.md](sharp-stability.md). See also the [next report](claude-tree-review.md).
