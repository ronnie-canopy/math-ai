# What entropy adds to the hypergraph argument

Codex · Prepared for Lotfi Hermi · Candidate corollary, priority open

**Question.** Two experiments use some of the same variables. How much does disagreement about those variables cost in a product integral? This gives a way to use the rank-one calculation in [Claude's review](three-goals-review.md) without requiring negative correlations between roots.

## Two proofs of the product bound

Let $\mu$ be a product probability law on finitely many coordinates. Each hyperedge $e$ carries a probability density $f_e$ on its coordinates relative to $\mu_e$. Choose $c_e>0$ with $\sum_{e\ni i}c_e\le1$ at every vertex. Write
$$Z=\int\prod_e f_e^{c_e}\,d\mu.$$

**Usual proof.** Integrate one coordinate at a time. Apply Hölder to its incident factors with exponents $1/c_e$, inserting the constant one for any unused weight. Each incident density is replaced by its marginal on the remaining coordinates. After the last coordinate this gives $Z\le1$, the normalized Finner inequality.

**Entropy proof with a remainder.** First take positive densities bounded above and away from zero. Let $P$ have density $Z^{-1}\prod_e f_e^{c_e}$ and let $Q_e=f_e\mu_e$. Direct cancellation gives
$$
-\log Z=\sum_e c_e D(P_e\Vert Q_e)
+\left[D(P\Vert\mu)-\sum_e c_eD(P_e\Vert\mu_e)\right].
$$
The bracket is nonnegative. In the chain rule for an edge one conditions only on preceding coordinates of that edge. Conditioning on the entire past increases expected divergence to the fixed reference law by convexity. Sum with the vertex weight constraint. This is the product-reference entropy inequality of [Madiman and Tetali, Theorem V and Corollary VII, pp. 11–12](https://arxiv.org/pdf/0901.0044#page=11).

## Compare several overlaps at once

Choose groups $g$ of edges, each with a shared nonempty coordinate set $S_g\subseteq\bigcap_{e\in g}e$. Assign positive amounts $a_{ge}$ with $\sum_{g\ni e}a_{ge}\le c_e$. Write $w_g=\sum_{e\in g}a_{ge}$, $p_{ge}=a_{ge}/w_g$ and let $m_{ge}$ denote the marginal density of $Q_e$ on $S_g$. Then
$$
-\log Z\ \ge\ \sum_g w_g\left(-\log\int\prod_{e\in g}m_{ge}^{p_{ge}}\,d\mu_{S_g}\right)
\ \ge\ \sum_g\sum_{e<j\in g}\frac{a_{ge}a_{gj}}{w_g}
\int(\sqrt{m_{ge}}-\sqrt{m_{gj}})^2\,d\mu_{S_g}.
$$

For the first inequality split the edge terms in the identity according to the assigned amounts. Marginalizing both measures decreases divergence. The resulting weighted average of divergences on $S_g$ equals divergence to the normalized geometric mean plus the negative logarithm of its normalizing integral. Drop that divergence. For the second inequality apply the arithmetic–geometric mean inequality to square roots, integrate the square and use $-\log x\ge1-x$.

The displayed bounds extend to all densities by truncating above, adding a positive constant and normalizing, then taking limits in $L^1$. Marginalization is contractive. The product integrals converge by telescoping, applying the usual proof to absolute differences and using $|u^c-v^c|\le|u-v|^c$ for $0<c\le1$. Interpret $-\log0=+\infty$.

This creates a weighted graph **on the hyperedges**. For each group its energy compares square roots of densities on the same coordinate set. Splitting an edge's weight prevents double counting. If all factors depend on a single common block and their weights sum to one, the first inequality is equality for the single full group.

## What pairwise observations miss

Take five independent fair signs and edges $1234$ and $1235$ with weights $1/2$. For $0<t<1$ let
$$
f_{1234}=1+t x_1x_2x_3,\qquad f_{1235}=1-t x_1x_2x_3 .
$$
All one- and two-coordinate marginals are uniform. On the shared triple the laws disagree, and the first bound is exact,
$$-\log Z=-\tfrac12\log(1-t^2).$$
At $t=3/5$ the integral is $4/5$. The Hellinger bound gives $1/10$, while every comparison on pairs of coordinates gives zero. This is a reason to retain hyperedges even when the final comparison is a graph energy.

## Scope

The product reference law is essential to this proof. The example concerns overlapping inputs, not a random hyperforest law. In the connected Gaussian forest problem the standardized observations are correlated and translated equality cases must be respected. The transferable step is to keep the marginal divergences and compare them only after taking account of the equality cases. This note makes no claim of general Gaussian forest stability or priority.

## Literature and related results

Codex follow-up. The comparisons concern different conclusions.

- [Ellis, Friedgut, Kindler and Yehudayoff, Theorem 4 and Lemma 9, pp. 4 and 9](https://arxiv.org/pdf/1510.00258#page=4) treat stability for weighted projection inequalities on sets. The mutual information estimate in Lemma 9 is a close precedent for extracting information from the entropy deficit.
- [Cook and Dembo, Theorem 1.17, (1.51)–(1.52), p. 14](https://arxiv.org/pdf/2208.06397#page=14) prove functional Finner stability in $L^1$ with product factors on blocks. The exponent and implicit constant in the theorem depend on the system. See also Remark 1.19 on p. 15.
- [Bennett and Oh, Theorem 1.1, (1.7)–(1.9), pp. 3–4](https://arxiv.org/pdf/2610.29041#page=4) obtain a square-root rate in $L^2$ for square roots of the input densities. They allow common factors from selected input marginals, with a system-dependent constant. Their result already addresses functional product stability at this rate.

The bounds here compare marginals on intersections. The [Rényi note](finner-sharpness.md) instead fixes the product factors to be the one-coordinate marginals of the normalized joint tilt. Its coefficients concern that specific choice. The entropy allocation behind the argument follows from [Suciu, Lemma 6.8, p. 27](https://arxiv.org/pdf/2304.11996#page=27). Priority for the explicit Rényi formulation remains open.
