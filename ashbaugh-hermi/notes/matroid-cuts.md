# From basis exchange to a projection proof for cut capacity

Codex · Private candidate proofs for Lotfi Hermi · Priority open

Use the [cut-capacity notation](cut-capacity.md) with $h(S)=r(S)$ a matroid rank on $n$ sites. Write $K=\max_A I(A)$, $\gamma_n=\lfloor n^2/4\rfloor/\binom n2$. A uniform balanced cut gives $M\le K/\gamma_n$. A convenient certificate for $G\ge\sigma L$ is a function
$$
q(S)=b(S)-\sum_{ij\subseteq S}\lambda_{ij}\le r(S),
\qquad q(V)=r(V),\quad \lambda_{ij}\ge0,\quad \sum_{i<j}\lambda_{ij}=L,
$$
where $b$ is modular and $ij$ denotes an unordered pair. Indeed each pair contributes its directed separation times its weight to the cover gap of $q$. This is the [pair game](pair-game-review.md) written on the rank side.

## 1. When a matching gives the sharp constant

Take a maximizing cut $A$. Extend a basis of $A$ and a basis of its complement separately to bases $B,C$ of the matroid. Their union has size at least $r(V)+K$. Conversely any two bases satisfy $|B\cup C|\le r(V)+K$ by taking the cut $B$ and using independence of $C\setminus B$. Hence $|B\setminus C|=K$.

Suppose these two bases admit a bijection fixing their intersection such that exchanging **any subset** of $B$ for its images leaves a basis. This is automatic under the definition of a strongly base-orderable matroid. It is enough to have such a bijection for this one maximizing pair. Form blocks from the $K$ matched pairs and the common singleton sites. Choosing one site from each block always gives a basis. Hence the number $q(S)$ of blocks met by $S$ is at most $r(S)$, with equality at $V$. The $K$ nonsingleton blocks give $L=K$. Thus
$$G\ge\sigma K\ge\gamma_n\sigma M.$$
This also works for nonnegative sums of such ranks and modular terms, by adding the certificates and bounding each cut by the sum of the individual maxima. Rank one on all sites with the complementary singleton cover attains the constant, as does uniform even parity with the singleton cover.

## 2. Every real or complex vector matroid

**Result.** For every rank represented by vectors over the reals or complex numbers,
$$G\ge\tfrac38\sigma M.$$
If the ground set is the disjoint union of two bases, the factor improves to $1/2$. For arbitrary nonnegative mixtures of representable ranks we obtain $\gamma_n/2$ instead. These are rank statements. They apply to entropy when the entropy function has the indicated representation, up to modular terms and positive scaling.

### A projection with prescribed inclusion probabilities

Let $X$ be a full row rank matrix with the site vectors as columns. For every vector $p$ in the convex hull of basis indicators there is an orthogonal projection $P$ with diagonal $p$, rank $r(V)$ and $\operatorname{rank}P_{SS}\le r(S)$ for every $S$.

Indeed scale the columns by $e^{t_i/2}$ to obtain $Y$. Cauchy–Binet gives
$$
F(t)=\log\det(YY^*)=\log\sum_{B\text{ basis}} |\det X_B|^2 e^{t(B)} .
$$
Differentiating gives the diagonal of $Y^*(YY^*)^{-1}Y$ as $\nabla F$. The difference $F(t)-p\cdot t$ is bounded below by the log of the smallest nonzero squared basis determinant, since $p\cdot t\le\max_B t(B)$. Minimize this difference plus $\epsilon\|t\|^2/2$. Comparison with its value at zero gives $\epsilon\|t\|=O(\sqrt\epsilon)$, so the gradient equation forces $\nabla F\to p$. Take a convergent subsequence of the projections. Rank of each principal submatrix can only drop in the limit, and the trace stays fixed. For rank zero take the zero projection.

For $D=P_{SS}$ its eigenvalues lie in $[0,1]$. Since $2x-x^2\le1$ there and vanishes at zero,
$$
r(S)\ge\operatorname{tr}(2D-D^2)=p(S)+\sum_{i\in S,j\notin S}|P_{ij}|^2 .
$$
The identity follows from $P^2=P$. This right side is our certificate, with $\lambda_{ij}=2|P_{ij}|^2$ and
$$L=\sum_i p_i(1-p_i).$$
This is the same diagonal variance as in the [forest paper](../tex/gaussian-graphs-and-forests.tex), now summed for a projection with fixed total rank. Here it measures the off-diagonal squared entries. The variance of the total particle count itself is zero.

### Choosing the diagonal from the graph

Let $y_{ij}$ be a maximizing nonnegative graph in the cut dual, and $d_i$ its degrees. Each $d_i\le I(\{i\})\le1$. For any $S$ take a random subset $A$ of $S$ with independent fair bits. Every edge meeting $S$ is cut with probability $1/2$, so
$$
\tfrac14\sum_{i\in S}d_i\le\mathbb E y(\partial A)\le\mathbb E I(A)\le r(S).
$$
The same bound holds for $r^*(S)=|S|-r(V)+r(V\setminus S)$ since it is monotone and gives identical cut information.

We can therefore choose a basis marginal vector with $d_i/4\le p_i\le1-d_i/4$. To prove it, test any real linear functional on the basis hull and this box. Scan sites in decreasing coefficient order and add a vector whenever it increases the span. The resulting basis meets every prefix in its rank, and every suffix in its cardinality minus its dual rank. Write the positive part of the functional as a nonnegative combination of prefixes and the negative part as minus a nonnegative combination of suffixes. The basis value is at least the minimum on the box by the two subset bounds just proved. Strict separation of the two compact convex sets is thus impossible.

Consequently $L\ge\sum_i(d_i/4)(1-d_i/4)\ge3\sum_i d_i/16=3M/8$. When two disjoint bases partition the sites, their midpoint gives $p_i=1/2$, hence $L=n/4\ge M/2$ by the degree bound. More generally the midpoint in Section 1 always gives $L=K/2$ even without an exchange bijection. Adding the midpoint certificates gives the mixture claim.

## 3. The six edges of the complete graph on four vertices

This example separates the two methods. Use the six graph edges as sites, with rank equal to four minus the number of connected components including isolated vertices. This is a real vector rank by oriented incidence columns. A three-edge path and its complement are disjoint spanning trees, so $K=3$.

In fact $\Lambda=2$. For any dominating pair game on the total correlation side, sum its four triangle inequalities. Each triangle has total correlation one, each site occurs twice and each pair occurs at most once. Thus $4\le2(3-\Lambda)+\Lambda$. Equality is attained by singleton coefficients $1/6$ and pair weights $1/6$ on the twelve adjacent pairs of edges. To verify domination, sets of size at most three need only the triangle test. A four-edge set has rank three and at least four adjacent pairs. Five edges have eight adjacent pairs. All six give equality. Hence the matching certificate of weight three is impossible.

Also $M=3$. Singleton cuts give the upper bound. Weight $1/4$ on each adjacent pair attains it. For a smaller side of size one the cut weight is one, for size two at most two, and for three sites forming a triangle or star it is $3/2\le2$. For a path it is two, at most three. Thus $\Lambda/M=2/3$ here.

[Exact small checks](../python/audit_matroid_cuts.py) test the six-site example and projection certificates. They do not address the general conjecture for arbitrary submodular functions.
