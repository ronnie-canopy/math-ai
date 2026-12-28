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

## 4. Mixed covers and a bound using mean edge size

Codex · Candidate proof for Lotfi Hermi

**Theorem.** If each edge contains or omits at most $r$ sites, then
$$
G\ge\frac{\sigma}{2r}\min(T,T^*),\qquad
T=\sum_i h(i)-h(V),\qquad T^*=\sum_i h(V\setminus i)-(n-1)h(V).
$$
In fact one can select which of the two quantities to use from the cover alone. Both dominate every cut information, by subadditivity applied to $h$ and its dual. Thus $G\ge\sigma M/(4r)$ by doubling the fair cut. With the [rounding bound](product-rounding-review.md) the relative box error for sets is at most $2280rG/\sigma$ in nats. This gives a dimension-independent estimate for fixed $r$ even when the small edges and the large edges separately have unequal incidences.

**More flexible hypothesis.** Discard a subfamily of total weight at most one, allowing fractional removal. Call the retained weights $w_e$ and their incidences $a_i$. Suppose
$$
\sum_{e\ni i}w_e|e|\le R a_i
$$
at every site, with $R\ge1$. Then $G\ge\sigma T/(2R)$, with no size bound on discarded edges. The gap and separation here use the original cover. In particular a few large retained edges are allowed. Assume $\sigma>0$ and omit empty edges.

For entropy in nats this version gives relative box error at most $320RG/\sigma$ directly, since the squared Hellinger distance to the product of the marginals is bounded by their relative entropy $T$ and the rounding lemma costs 160.

**Proof.** For $A$ of size $m\ge2$, let $H$ and $L$ be the retained and discarded weights hitting $A$, and $a$ the mean of $a_i$ over $A$. For distinct $i,j\in A$ the weight containing $i$ and missing $j$ is at most $a_i+L-(1-a_j)$. Average to obtain
$$
\sigma\le2a+L-1,\qquad a\ge\sigma/2 .
$$
Also $(ma)^2\le H\sum_e w_e|e\cap A|^2\le H Rma$ by Cauchy–Schwarz. For $m\ge2R$ it follows that
$$
H+L-1\ge\sigma+(m/R-2)a\ge m\sigma/(2R).
$$
For $m<2R$ the weight hitting $A$ is at least $1+\sigma$ just by considering two sites. In either case $H+L-1\ge(m-1)\sigma/(2R)$. Apply the [entropy packing lemma](finner-packing.md) with extra weight $\sigma/(2R)$ on $V$.

For the mixed theorem, partition edges into small and large, assigning ties arbitrarily among eligible classes. Write $C$ for total weight. When large edges have weight at most one, discard those. Otherwise pass to the dual cover of Section 1. The original small edges now have total weight less than one after division by $C-1$, so discard their complements. All retained edges have size at most $r$. The ratio $G/\sigma$ is invariant and the dual total correlation in the sense of $T(h^*)$ equals $T^*(h)$. Here $V\setminus i$ denotes deletion of site $i$.

**Sharpness of the choice from the cover.** Give all $r$-sets and their complements equal weight $1/\binom nr$ for $n>2r$. Then $C=2$ and $\sigma=2r(n-r)/(n(n-1))$. For a shared fair bit, $G=1$ bit and $T=n-1$. Thus $G/(\sigma T)=n/(2r(n-r))\to1/(2r)$. The dual example is uniform even parity with $G=1$ and $T^*=n-1$. This proves sharpness for a cover-only choice between $T$ and $T^*$. It leaves room for stronger bounds on their minimum, on $M$, and on box error.

[Exact arithmetic checks](../python/audit_rank_cover.py) test both orientations, including irregular covers, and the mean-size hypothesis. They illustrate the proof. They do not establish the unrestricted conjecture.

## 5. One random ordering for all edges

Codex · Candidate proof for Lotfi Hermi

**Result.** For every exact fractional cover on $n$ sites,
$$
G\ge \frac{\sigma}{2\sqrt n}M .
$$
If every edge contains or omits at most $r$ sites, replace $2\sqrt n$ by $2\sqrt{2r}$. These estimates improve the order in Section 4 for cut capacity. They do not replace its total correlation estimates. By the [rounding argument](product-rounding-review.md), for a nonempty finite set with $\sigma>0$ there is a box with
$$
\frac{|S\triangle B|}{|S|}\le1140\sqrt n\,G(U_S)/\sigma .
$$
For the projection hypothesis in [Claude's note](finner-product-test.md), one can substitute $-\log(1-\varepsilon)$ for the gap, with natural logarithms and $0\le\varepsilon<1$.

### The ordering proof

Give the sites a uniformly random permutation of the scores $z_l=2l-n-1$ for $1\le l\le n$. Write $Z_e=\sum_{i\in e}z_i$ for the sum of assigned scores. Color an edge red if $Z_e>0$, breaking zero ties by fair coins. With $s_e$ the red indicator and $x_i=\sum_{e\ni i}c_es_e$, take the cut $\{i:x_i>t\}$ at an independent uniform threshold. Section 2 gives $\mathbb E I\le G$.

For $1\le k<n$ put
$$
b_{n,k}=\frac{\mathbb E |Z_e|}{k(n-k)},\qquad |e|=k.
$$
A site score equals the number of lower scores minus the number of higher scores. Internal comparisons cancel, so
$$Z_e=\sum_{i\in e,j\notin e}\operatorname{sgn}(z_i-z_j).$$
By exchangeability each summand has the same expectation after multiplication by $s_e$. Their total expectation is $\mathbb E(Z_e)_+=\mathbb E|Z_e|/2$. Consequently
$$
\mathbb E|x_i-x_j|\ge\mathbb E[(x_i-x_j)\operatorname{sgn}(z_i-z_j)]
=\tfrac12\sum_{e:\,|e\cap\{i,j\}|=1}c_e b_{n,|e|}.
$$
The left side is the separation probability. Denote the minimum right side by $p_0$. Scaling the cut law by $1/p_0$ gives $G\ge p_0M$ when $p_0>0$.

### Elementary bounds on the scores

By complementation suppose $k\le n/2$. Give every site an independent fair sign, order the negatives before the positives, and order ties uniformly. This is a uniform random permutation. Conditional on the signs in $e$ alone, the mean of $Z_e$ is $(n-k)/2$ times their sum, by the cross comparisons above. Jensen gives
$$
b_{n,k}\ge\frac{\mathbb E|S_k|}{2k}\ge\frac1{2\sqrt{2k}},
$$
where $S_k$ is a sum of $k$ independent fair signs. Indeed $\mathbb E|S_k|/k=\binom{2m}m/4^m$ for $m=\lfloor k/2\rfloor$, by the recursion $\mathbb E|S_{k+1}|=\mathbb E|S_k|+\Pr(S_k=0)$. For $m\ge1$ the central ratio is at least $1/(2\sqrt m)$ by induction using $(2m+1)/(2m+2)\ge\sqrt{m/(m+1)}$. For $k=1$ the assertion is immediate. The two directions of separation have equal weight, giving the stated conclusions.

### Exact limit of this method

On the complete $k$-layer with common weight $c=1/\binom{n-1}{k-1}$, the optimal minimum separation probability among **all** random choices of $s_e\in[0,1]$ followed by an independent uniform threshold is exactly $\sigma b_{n,k}$. Indeed, for each choice assign scores in increasing order of the realized $x_i$, breaking ties arbitrarily. Then
$$
\sum_{i<j}|x_i-x_j|=\sum_i z_i x_i=c\sum_e s_e Z_e
\le c\sum_e (Z_e)_+=\tfrac c2\binom nk\mathbb E|Z_e|.
$$
Divide by $\binom n2$ and use $\sigma=c\binom{n-2}{k-1}$. The minimum cannot exceed this average, even after randomization. The ordering construction attains it. The same summation works for mixtures of complete layers with their respective weights.

Sampling without replacement gives $\mathbb E Z_e^2=k(n-k)(n+1)/3$ since the score variance is $(n^2-1)/3$ and distinct scores have covariance $-(n+1)/3$. Thus $b_{n,k}\le\sqrt{(n+1)/(3k(n-k))}$. At the middle layer the loss of order $\sqrt n$ is unavoidable for this separation argument. The complete layers themselves admit a constant via [a different cut law](sign-stability.md). The obstruction concerns only bounding information by $G$ and charging the entire uniform threshold distribution for separation. One might instead exploit how information varies with the threshold.

[Exact checker](../python/audit_majority_cut.py) enumerates orderings on irregular covers and computes the score constants by counting subsets.

### A graph formula for arbitrary covers

There is an exact finite optimization behind this construction. Let $p_*$ be the largest achievable minimum separation in the uniform threshold method. For a graph with nonnegative edge weights $y_{ij}$ of total mass one, orient its edges down a vertex ordering $\pi$. Let $d_i$ be outgoing minus incoming weight, and $D_e=\sum_{i\in e}d_i$ the net outward flow through the cut of the hyperedge. Then
$$
p_* = \frac12\min_y\max_\pi\sum_e c_e|D_e(y,\pi)|.
$$

To see this, first replace any fractional color vector by random binary colors of the same means. Convexity of absolute value can only improve each separation probability. The game between binary colorings and pairs is finite. Its linear programming dual minimizes over pair distributions $y$ the maximum of $\sum_{i<j}y_{ij}|x_i-x_j|$ over colorings. For fixed $x$ this sum equals $\max_\pi\sum_i d_i x_i$, since sorting $x$ realizes every absolute value simultaneously. Exchange the two finite maxima and expand the last sum as $\sum_e c_es_eD_e$. Choose the edges with positive net flow. Exact coverage gives $\sum_e c_eD_e=\sum_i d_i=0$, proving the formula.

This graph plays a different role from the graph in the definition of $M$. Its weights form an adversarial distribution on pairs and require no entropy data. On a complete layer averaging over permutations makes the uniform graph optimal by convexity. Its net flows are precisely the centered rank sums divided by $\binom n2$, recovering the preceding formula.
