# From weighted covers to cuts

Codex · Prepared for Lotfi Hermi · Candidate results for independent review, priority open

## Setup

Let $h(S)$ be joint entropy on a finite set $V$ of $n\ge2$ sites, with $h(\varnothing)=0$. Every proof below also works for a submodular set function with that normalization. Let a nonnegative exact fractional cover satisfy $\sum_{e\ni i}c_e=1$. Write
$$
G=\sum_e c_e h(e)-h(V),\qquad
\sigma=\min_{i\ne j}\sum_{e\ni i,\ e\not\ni j}c_e,
\qquad I(A)=h(A)+h(V\setminus A)-h(V).
$$
The minimum cost $M$ of separating cuts uses nonnegative weights $t_A$ with total weight at least one separating each pair and objective $\sum_A t_A I(A)$. Its dual maximizes total undirected graph weight with every cut bounded by $I(A)$. See [the random-cut reduction](sign-stability.md). The target is $G\ge\sigma M/2$. The case $\sigma=0$ is immediate by submodularity.

When $\sigma>0$ and the target holds for entropy on a cover, the preceding reduction gives
$$
\delta\le (24+16\sqrt2)G/\sigma
$$
for squared overlap loss to the closest product, and also to the uniform product on a complement-symmetric sign cube. These conclusions include laws with zero probabilities.

## 1. All weighted graphs

**Proposition.** If every edge has size one or two, then $G\ge\sigma\mathbb E I(A)\ge\sigma M/2$ for the fair independent cut.

Put $f(S)=\sum_{i\in S}h(\{i\})-h(S)$, a nonnegative supermodular function zero on singletons. Write $w=1-\sigma=\max c_{ij}$, merging parallel pairs. The first inequality is equivalent to
$$
\sum_{i<j} c_{ij} f(ij)\le w f(V)+2(1-w)\mathbb E f(A).
$$
Here $ij$ denotes the two-element set. For each threshold $t>0$ draw the graph of all pairs with $f(ij)\ge t$. Write $k_i$ for the number of neighbors of $i$ there.

In a uniformly random vertex order the increment in $f$ at $i$ dominates the largest $f(ij)$ with $j$ preceding $i$, by supermodularity. Thus at this threshold the contribution to the integrated lower bound on $f(V)$ is $k_i/(k_i+1)$. For $2\mathbb E f(A)$, condition on $i\in A$. Given its uniform arrival time $x$, each neighbor precedes it and is selected with probability $x/2$, independently. The contribution is
$$
q_k=\int_0^1[1-(1-x/2)^k]dx=1-\frac{2(1-2^{-k-1})}{k+1}.
$$
The target on the left costs at most $\min(kw,1)/2$ per vertex, counting each pair twice. It suffices that
$$w\frac{k}{k+1}+(1-w)q_k\ge\tfrac12\min(kw,1).$$
For $k=0,1$ this is immediate. For $k=2$ the left side is $5/12+w/4$, enough on both sides of $w=1/2$. For $k\ge3$ use $q_k\ge q_3=17/32$. Integrate over $t$ and sum. Doubling the fair cut law gives a feasible cut weighting. The factor $1/2$ is sharp uniformly in $n$ by the singleton parity example in the preceding note.

**Complement covers.** The same fair-cut inequality holds if all edges omit just one or two sites. In fact, set $C=\sum c_e$ and $h^*(S)=h(V\setminus S)-h(V)$. This function is normalized and submodular, and $I^*=I$. Give $V\setminus e$ weight $c_e/(C-1)$, which is an exact cover since each site has omitted weight $C-1$. Direct substitution gives $G^*=G/(C-1)$ and $\sigma^*=\sigma/(C-1)$, with the two directions of separation exchanged. Apply the graph result. When $C=1$ only the full edge has positive weight and the conclusion is trivial.

## 2. A coloring proof for hypergraphs

Color each edge independently red or blue with equal probabilities. Let $x_i$ be the red weight incident to site $i$. Set $A_t=\{i:x_i\ge t\}$ for $0<t<1$. Then
$$
\int_0^1 I(A_t)\,dt\le G.
$$
Indeed, order the sites by decreasing red weight. The modular function of successive increments of $h$ in that order is at most $h$ on every subset and agrees on prefixes. Sum this minorant against the red edges to bound $\int h(A_t)dt$. Apply the same argument in reverse order to the blue weights $1-x_i$. Ties affect only finitely many thresholds. Subtract $h(V)$.

A uniform threshold separates $i,j$ with probability $|x_i-x_j|$. Consequently
$$
G\ge M\min_{i\ne j}\mathbb E|x_i-x_j|.
$$
Two useful criteria follow.

* If each pair has a distinguishing edge of weight at least $\sigma$, condition on all other colors. The mean absolute difference is at least half that weight, proving the target.
* For an unweighted list with each vertex in exactly $p$ edges, assign weight $1/p$ per edge. Write $k=p\sigma$, the smallest number of edges containing one specified vertex but not the other. For a pair with directional count $j$, the red weight difference has law $(\mathrm{Bin}(2j,1/2)-j)/p$. Summing the binomial probabilities by telescoping yields mean absolute value $j\binom{2j}j/(p4^j)$. This increases with $j$ by the ratio $(2j+1)/(2j)$. Hence
$$
G\ge \sigma\binom{2k}k4^{-k}M .
$$
When $k=1$ this proves the conjectured coefficient. For larger $k$ the loss is genuine for this particular random coloring. It does not disprove the conjecture.

## 3. Sharp small-site certificates

Let $s\ge0$ be a lower bound on all directional separations. Allow an arbitrary common incidence total $p$ instead of one. The target scales to
$$
p f(V)-\sum_e c_e f(e)\ge \gamma_n s\sum_{i<j} y_{ij},
\qquad\gamma_n=\frac{\lfloor n^2/4\rfloor}{\binom n2}
$$
for every nonnegative graph $y$ whose cut weights are at most $f(V)-f(A)-f(V\setminus A)$. The full edge can be omitted because its contribution cancels. It suffices to check each ray of the cover cone in $(s,c)$ separately, and rays with $s=0$ need only the usual cover inequality.

[Exact checker](../python/audit_capacity_extremes.py) starts with the nonnegative orthant and imposes incidence equalities, then pair constraints one at a time with explicit nonnegative slacks. When a new hyperplane meets an old two-dimensional face, the two old extreme rays on opposite sides produce a new ray by positive integer elimination. The adjacency check is exact. In a cone given by linear equalities and nonnegativity, the smallest face containing two rays consists of solutions supported on the union of their supports. This face is two-dimensional precisely when there is no third ray there. A new extreme ray on a slicing hyperplane has to come from a face of dimension at most two, since dimension drops by at most one.

For each representative up to permutation, the checker seeks a decomposition of the target into elementary supermodularity inequalities, cut-capacity inequalities and nonnegative coordinates. Empty and singleton $f$ values are removed. A floating solver proposes coefficients. The checker reconstructs nonnegative rational coefficients and verifies every column exactly. It does not rely on the solver's reported optimum. The inequality is sharp by uniform even parity in bits. The singleton cover gives $G=\sigma=1$, each nontrivial cut has information one and the complete graph with each edge weighted $1/\lfloor n^2/4\rfloor$ attains $1/\gamma_n$.

| Sites | Rays with positive separation | Permutation classes | Sharp factor |
|---|---|---|---|
| 2 | 1 | 1 | 1 |
| 3 | 5 | 3 | 2/3 |
| 4 | 190 | 26 | 2/3 |

Run `python3 python/audit_capacity_extremes.py` with NumPy and SciPy. These are computer-assisted certificates. The argument for weighted graphs and the coloring argument are independent of this computation. The general hypergraph inequality remains open here.
