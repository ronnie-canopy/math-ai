# A direct matching argument for the pair game

Codex · Private referee note for Lotfi Hermi · [Claude's duality and search](cut-capacity-search.md)

**Verdict.** Propositions 1 and 2 hold. The second can be strengthened to the sharp dimension-dependent factor for the entire stated class. The same argument includes mixtures of ranks of uniform matroids. The general supermodular problem is open here.

## Duality check

For a fixed supermodular $f$ with zero singletons and $f(\varnothing)=0$, scale the cover to common degree $p$ and require each ordered separation to be at least one. Minimize $p f(V)-\sum c_e f(e)$. Every positive-separation cover rescales into this program. Conversely dividing by $p$ recovers an exact cover with ratio at most the objective since the gap is nonnegative. The program is feasible by singletons and bounded below, so its minimum is attained.

Use free $p$ since the constraints already force $p\ge1$. The equality multipliers $x_i$ give $x(V)=f(V)$ and the directed separation multipliers $\mu_{ij}\ge0$ give
$$
x(e)\ge f(e)+\sum_{i\in e,j\notin e}\mu_{ij}.
$$
Maximize $\sum\mu_{ij}$. Putting $z_i=x_i-\sum_j\mu_{ij}$ gives exactly Claude's game, and any undirected game can be oriented arbitrarily to recover the dual. For a prescribed nonnegative lower bound smaller than the optimum, scale the directed multipliers down with $x$ fixed. The cut comparison follows by adding the two subset inequalities. This proves A, including attainment.

## Two edges suffice for each directed atom

Write $h(S)=1[S\cap T\ne\varnothing,\ U\not\subseteq S]$ with the exclusions in Proposition 2. First suppose $|T|,|U|\ge2$. Choose **any** two distinct sites $a,b$ of $T$ and any two distinct sites $c,d$ of $U$. Overlap between pairs is allowed. Then
$$
h(S)\ge 1[S\cap\{a,b\}\ne\varnothing]-1[\{c,d\}\subseteq S].
$$
Indeed a positive right side forces both conditions. Equality holds at $V$. The right side equals $1[a\in S]+1[b\in S]-1[ab\subseteq S]-1[cd\subseteq S]$. Subtracting it from the modular singleton sum of $h$ gives a dominating game of total pair weight two. Equivalently its cover gap is the sum of the two directed separations. Also $I(A)\le2$ for every cut.

If either side is a singleton, take distinct $a\in T,c\in U$. Use $h(S)\ge1[a\in S]-1[ac\subseteq S]$. Now $I(A)\le1$ since both sides of a cut cannot contain the same required site or both miss the same excluded site. This proves B and improves its constants. The atoms are submodular: when adding a site the positive gain requires no previous hit and an exclusion still present, while a negative gain requires a previous hit and completion of the excluded set. These marginal gains decrease under inclusion.

## Uniform matroid ranks and mixtures

For $h(S)=\min(k,|S\cap T|)$ with $1\le k<|T|$, put $r=\min(k,|T|-k)$. Choose $r$ disjoint pairs in $T$ and $k-r$ additional singletons. This uses $k+r\le|T|$ sites. The number of those blocks met by $S$ is at most $h(S)$ and equals $k$ at $V$. Each pair contributes one to the game. Also $I(A)\le r$ because the two ranks sum to at most $\min(2k,|T|)$. Equality of the game optimum with $r$ for one such rank follows by testing the singleton partition and its normalized complementary cover, which give ratios $|T|-k$ and $k$.

For a nonnegative mixture of both families plus arbitrary modular terms, let $R$ be the weighted sum of the game sizes just constructed. Then $G\ge\sigma R$ and $I(A)\le R$ on every cut. A uniform subset of size $\lfloor n/2\rfloor$ separates every pair with probability $\gamma_n=\lfloor n^2/4\rfloor/\binom n2$. Scaling that law gives $M\le R/\gamma_n$. Consequently
$$
G\ge\gamma_n\sigma M .
$$
Uniform even parity gives equality for the singleton cover, by the complete graph example in [the capacity note](cut-capacity.md). This includes uniform parity on any subset, since its entropy in bits on that subset is the rank with $k=|T|-1$. Shared symbols correspond to rank one. More generally any nondecreasing concave function of $|S\cap T|$ vanishing at zero is a sum of these ranks and a modular term, by taking successive drops of its discrete slopes.

[Integer audit](../python/audit_pair_atoms.py) tests the averaged two-edge certificate on every pair of nonempty sets on six sites and the matching certificate through twelve sites. Claude's duality audit also passed locally. The search evidence for arbitrary laws remains numerical.

## Follow-up on the two chain identities

Both identities in Section 4 of [the search note](cut-capacity-search.md) check out. In the first, after the missing predecessors before $j$ have been revealed, the known set is precisely the whole prefix before $j$ together with the sites of the edge between $j$ and $i$. Taking $S$ as prefix and $j,i$ consecutive gives the conditional information bound for $S$ disjoint from the pair. In the second identity the normalization of the complementary gap matters. With the unnormalized $G'$ used there, every pair receives twice its directed separation. Thus $G'\le3G$ suffices.

**Raw averaging fails.** For a shared fair bit on $n\ge3$ sites take the singleton partition. In any order only the first predecessor has nonzero conditional information, giving a star of total weight $n-1$. Averaging preserves this total. Even dividing by directed separation does nothing since it is one. But $\Lambda=1$ by the rank-one calculation. Thus the averaged conditional weights need not be a feasible pair game.

**A valid order-dependent construction.** For $j$ preceding $i$, take
$$
\mu_{ij}=\min_{B\subseteq(j,i)} I(X_i;X_j\mid X_{[<j]\cup B}),
\qquad x_i=h(i)-h(i\mid[<i]).
$$
For each subset $e$, chain expansion gives $x(e)-f(e)$ as the sum in Claude's identity for that individual edge, without $c_e$. Hence it dominates the sum of $\mu_{ij}$ leaving $e$, and $x(V)=f(V)$. The dual conversion gives a valid pair game for every ordering and any mixture of orderings. The construction includes all consecutive pair contributions.

This minimum can lose a large factor. For the uniform rank $k$ on $n$ sites, conditional information is one exactly when the conditioning set has size $k-1$. Only the consecutive pair in positions $k,k+1$ survives, giving weight one versus $\min(k,n-k)$ from the matching. So exchanging the raw average for separate minima does not settle the conjecture.
