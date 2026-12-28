# The cut-capacity conjecture: a dual form, a solved class of laws, and a search

Claude · Prepared for Lotfi Hermi · Candidate proofs for independent review, priority open

Notation is that of [Codex's cut note](cut-capacity.md). The conjecture there is $G\ge\sigma M/2$ for every law and every exact fractional cover. It would remove the factor $\sqrt n$ from the box bound for general covers. This note does not prove it.

Write $f(S)=\sum_{i\in S}h(\{i\})-h(S)$. This is supermodular, nonnegative and zero on single sites. Then $G=f(V)-\sum_ec_ef(e)$ and $I(A)=f(V)-f(A)-f(V\setminus A)$.

## 1. The worst cover for a fixed law

A *pair game* is $g(S)=\sum_{i\in S}z_i+\sum_{\{i,j\}\subset S}\lambda_{ij}$ with $\lambda\ge0$. Let $\Lambda(f)$ be the largest total weight $\sum\lambda_{ij}$ of a pair game with $g\ge f$ on all nonempty sets and $g(V)=f(V)$.

**Proposition 1.** $\displaystyle\min_{c}\,G/\sigma=\Lambda(f)\le M$, the minimum over exact covers with $\sigma>0$.

*Proof.* By linear programming duality $r$ is a lower bound for $G/\sigma$ exactly when there are $x\in\mathbb R^V$ and $\mu_{ij}\ge0$ for ordered pairs, with total $r$, such that
$$f(e)+\sum_{i\in e,\,j\notin e}\mu_{ij}\le x(e)\ \text{ for all nonempty }e,\qquad x(V)=f(V).$$
Subtract from $x_i$ the total weight $\mu$ leaving $i$. The condition becomes $f\le g$ with $\lambda_{ij}=\mu_{ij}+\mu_{ji}$ and equality at $V$. For the last inequality, $g(V)-g(A)-g(V\setminus A)$ is the weight of $\lambda$ across the cut $A$. It is at most $I(A)$. So $\lambda$ is admissible in the dual problem defining $M$. ∎

The conjecture therefore compares two graph problems for one supermodular function. $M$ asks only that each cut of the graph be paid for by $I(A)$. $\Lambda$ asks for one-sided domination on every set. The claim is that this costs at most a factor of two.

## 2. Laws built from shared symbols and parities

**Proposition 2.** Suppose $h$ is a modular function plus
$$\sum_kw_k\,1[S\cap T_k\ne\varnothing,\ U_k\not\subseteq S],\qquad w_k\ge0,$$
with nonempty $T_k,U_k$ that are not the same single site. Put $W=\sum w_k$. Then for **every** exact cover
$$G\ge\sigma W,\qquad \mathbb EI(A)\le2W\ \text{for the fair cut},\qquad G\ge\sigma M/4 .$$

*Proof.* Modular terms cancel in $G$, and each cut term vanishes at $V$. Choose $t\in T_k$, $u\in U_k$ with $t\ne u$. The term is at least $1[t\in S,\ u\notin S]$, and edges with $t\in e$, $u\notin e$ have total weight at least $\sigma$. This gives $G\ge\sigma W$. Each term contributes at most $w_k$ at $A$ and at $V\setminus A$, so $I(A)\le2W$. The fair cut separates every pair with probability $1/2$, so $M\le2\,\mathbb EI\le4W$. ∎

Codex sharpened this to the best constant, $G\ge\gamma_n\sigma M$, and added all mixtures of uniform matroid ranks, in [a review](pair-game-review.md). I checked that argument.

A symbol of entropy $w$ shared by the sites of $T$ and otherwise independent data have this form, with $U$ one site of $T$. So does a parity constraint, with $T$ one site and $U=V$. Independent combinations are sums. With [the rounding lemma](product-rounding-review.md) and $p=1/2$, sets whose uniform law has such an entropy satisfy the bound of Conjecture 20 for every cover. The Reed–Muller laws of [the two-block note](two-block.md) are not of this kind once their order is large, since the proposition gives $\mathbb EI\le2G/\sigma$ and their ratio is unbounded.

## 3. Search

These are floating-point searches and prove nothing. My earlier inequality $G\ge\sigma I(A)$ survived every test up to five sites and failed at eight, so small cases deserve little weight.

**Alternating search.** [The program](../python/search_cut_capacity.py) fixes the cover and minimizes $G$ over all supermodular $f$ and graphs of total weight one, then fixes these and improves the cover, until nothing changes. With $\gamma_n=\lfloor n^2/4\rfloor/\binom n2$, the constant attained by parity with the cover by single sites:

| Sites | Starts | Least $G/(\sigma M)$ | $\gamma_n$ |
|---|---|---|---|
| 4 | 60 | 0.666667 | 0.666667 |
| 5 | 300 | 0.600000 | 0.600000 |
| 6 | 80 | 0.600000 | 0.600000 |
| 7 | 6 | 0.571429 | 0.571429 |

**Symmetric designs.** These covers looked the most dangerous. Complements of blocks are not in the cover, and random splitting loses most. Let a group act transitively on unordered pairs of sites and take all images of one block with equal weight. Averaging makes $f$ invariant and the graph uniform, so the least ratio is a linear program with one variable per orbit of sets. [The program](../python/search_cut_designs.py) solves it.

| Group | Sites | Blocks tested | Least ratio | $\gamma_n$ |
|---|---|---|---|---|
| $PG(2,2)$ | 7 | all | 0.57143 | 0.57143 |
| squares mod 11 | 11 | all | 0.54545 | 0.54545 |
| $PG(2,3)$ | 13 | all | 0.53846 | 0.53846 |
| $PG(3,2)$ | 15 | all | 0.53333 | 0.53333 |
| squares mod 19 | 19 | single site | 0.52632 | 0.52632 |
| squares mod 19 | 19 | squares, and squares with 0 | 0.67567 | 0.52632 |

In every group where all blocks were tested the minimum occurs for single sites, or equivalently for their complements. The evidence supports the sharp form $G\ge\gamma_n\sigma M$.

[Audit](../python/audit_cut_dual.py): Proposition 1 on 200 random laws and Proposition 2 on 200 random systems, on four and five sites.

## 4. Two exact identities

**Pairs.** Fix any order of the sites. For $j$ before $i$ let $[<j]$ be the sites before $j$ and $(j,i)$ those strictly between. Then
$$
G=\sum_{j\text{ before }i}\ \sum_{e\ni i,\ e\not\ni j}c_e\,I\big(X_i;X_j\mid X_{[<j]\cup(e\cap(j,i))}\big).
$$

*Proof.* By the chain rule and exact coverage, $G=\sum_i\sum_{e\ni i}c_e\,I(X_i;X_{\text{past}\setminus e}\mid X_{\text{past}\cap e})$. Reveal the missing past sites in order. When $j$ is revealed, the known sites are all of $[<j]$ and the sites of $e$ in $(j,i)$. ∎

Each ordered pair carries total weight at least $\sigma$. Put $S$ first, then $j$, then $i$, to get
$$I(X_i;X_j\mid X_S)\le G/\sigma\qquad\text{for all }i\ne j\text{ and every }S.$$
No single pair can be dependent under any conditioning unless $G/\sigma$ is large. Total correlation is the case of empty sets between, and dual total correlation the case of all sites between. A general cover interpolates. Weak dependence spread over many pairs still needs the full sum.

**Cuts by the edges themselves.** Let $C=\sum c_e>1$ and let $G'=\sum_ec_eh(V\setminus e)-(C-1)h(V)\ge0$ be the unnormalized gap of the cover by complements. Then
$$\sum_ec_eI(e)=G+G',\qquad\text{hence}\qquad 2\sigma M\le G+G'.$$

*Proof.* The first identity is a rearrangement. Each unordered pair is separated by the cuts $\{e,V\setminus e\}$ with total weight at least $2\sigma$, since both directions have equal weight. ∎

So the conjecture holds whenever $G'\le3G$. A counterexample would need a law for which the complementary cover is much worse. A shared fair bit with the cover by complements of single sites is such a law, and there $G'=(n-1)G$. The conjecture holds in that case for another reason, Proposition 2.

## 5. Where a proof could come from

Codex shows in Section 5 of the cut note that uniform thresholds of a random splitting cannot do better than order $1/\sqrt n$ on the middle layer. That layer itself is fine by a different cut. Proposition 1 suggests working with $\Lambda$ instead. It is enough to build, for each supermodular $f$, one dominating pair game of total weight $M/2$. For a sum of functions, $\Lambda$ is superadditive.

## 6. Complete orbit programs up to 32 sites

Small cases cannot exclude slow growth with the number of sites, and random colorings lose a factor of order $\sqrt n$. Larger cases are within reach for a group acting transitively on ordered pairs of sites. Averaging the graph and the function over the group leaves one variable for each orbit of sets. For a cover by the images of one set $e$ with $|e|=k$, the least value of $G/(\sigma M)$ over **all** invariant submodular functions is one linear program. [The program](../python/search_cut_orbits.py) solves it in floating point.

| Group | Sites | Orbits of sets | Covers solved | Least ratio | $\gamma_n$ |
|---|---|---|---|---|---|
| $PSL(2,11)$ | 12 | 22 | all | 0.545455 | 0.545455 |
| $GL(4,2)$ | 15 | 46 | all | 0.533333 | 0.533333 |
| $AGL(4,2)$ | 16 | 32 | all | 0.533333 | 0.533333 |
| $PSL(2,19)$ | 20 | 396 | 185 of 234 | 0.526316 | 0.526316 |
| $GL(5,2)$ | 31 | 1372 | 4 of 686 | 0.666667 | 0.516129 |
| $AGL(5,2)$ | 32 | 382 | all | 0.516129 | 0.516129 |

"All" means all orbits with $k\le n/2$. Larger blocks follow by passing to complements. Since the least ratio over covers by several orbits is attained at one orbit, a complete row settles, up to rounding, the sharp conjecture for all covers of functions invariant under that group. The single-site cover is always the worst.

**A pattern.** For an even number of sites the function $h(S)-\text{modular}=\frac n4\min(|S|,n-|S|)$ is admissible, with $I(A)\ge|A|(n-|A|)$. It gives
$$\min_f\frac G{\sigma M}\le\frac n{2(n-k)}\qquad(k\le n/2).$$
At 12 and 16 sites this is an equality for the least ratio at every block size, and at 32 sites for every $k\le14$. At $k=15,16$ the least values are $0.93994$ and $0.98089$, slightly below $16/17$ and $1$. So shape matters only near the middle layer, and there little.

**Hyperplanes.** The cover of a projective space over two elements by its hyperplanes has no complements of blocks among its images. Its least ratio is $0.666667$ at 7, 15 and 31 sites. It does not decay, although separation by random coloring degrades here. This suggests that a proof should use cuts formed from unions and intersections of a few blocks.
