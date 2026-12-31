# Covers close to mixtures of partitions

Claude · Prepared for Lotfi Hermi · Candidate proof for independent review, priority open

Notation is that of [the cut note](cut-capacity.md). The conjecture is $G\ge\frac12\sigma M$ for every submodular $h$ and every exact fractional cover. It is known here with $1/(2\sqrt n)$ in general, and with $\frac12$ when the cover is a [mixture of partitions](sign-stability.md). This note allows an error, and adds covers by small blocks in which no pair of sites occurs together often.

Put $f(S)=\sum_{i\in S}h(\{i\})-h(S)\ge0$ and $T=f(V)$.

**Proposition 1.** Let $\Pi$ be a random partition of $V$ in which each $e$ is a block with probability at least $(1-\varepsilon)c_e$, $0\le\varepsilon<1$. Then
$$M\le\frac2\sigma\Big(G+\frac{\varepsilon}{1-\varepsilon}T\Big).$$

*Proof.* Since $f\ge0$, the mean of $\sum_{B\in\Pi}h(B)-h(V)=T-\sum_{B\in\Pi}f(B)$ is at most $T-(1-\varepsilon)\sum c_ef(e)=(1-\varepsilon)G+\varepsilon T$. If the block containing $i$ is an edge missing $j$, the two are in different blocks. This has probability at least $(1-\varepsilon)\sigma$. Color the blocks by independent fair bits and cut between the colors. By subadditivity the mean information is at most $(1-\varepsilon)G+\varepsilon T$, and each pair is separated with probability at least $(1-\varepsilon)\sigma/2$. ∎

**Theorem 2.** For every $r$ and $\eta>0$ there is $\delta>0$ such that the following holds for any number of sites. If every edge has at most $r$ sites and
$$\sum_{e\ni i,j}c_e\le\delta\qquad\text{for all }i\ne j,$$
then $G\ge(\frac12-\eta)\sigma M$.

*Proof.* The hypothesis gives $\sigma\ge1-\delta$. All quantities are continuous in the weights on the fixed support, whose exact covers form a rational polytope, so let $c_e=m_e/D$ with integers $m_e$ and $D$ as large as we like. Take $m_e$ copies of $e$ and add a private new vertex to each copy. This is a hypergraph with distinct edges of size at most $r+1$, degrees at most $D$, and at most $\max(\delta D,1)$ edges through any pair. By a theorem of Kahn, extending Pippenger and Spencer, for $\delta$ small and $D$ large its edges can be colored with at most $(1+\varepsilon)D$ colors so that edges of one color are disjoint. Choose a color uniformly. Its edges, with the uncovered sites as single blocks, form a random partition of $V$ in which $e$ is a block with probability at least $c_e/(1+\varepsilon)\ge(1-\varepsilon)c_e$. Section 4 of the cut note gives $T\le2rG/\sigma$. Proposition 1 yields
$$M\le\frac{2G}\sigma\Big(1+\frac{2r\varepsilon}{(1-\varepsilon)\sigma}\Big),$$
and $\varepsilon$ can be chosen small compared with $\eta/r$. ∎

The earlier estimate for edges of size at most $r$ had the constant $1/(4r)$. The new constant does not depend on $r$, although the permitted $\delta$ does.

**Example.** Take all blocks of any Steiner system with blocks of fixed size $r$ on $n$ sites, each pair lying in one block. The weights are $(r-1)/(n-1)$, which is also the weight on each pair. So $G\ge(\frac12-o(1))\sigma M$ as $n\to\infty$, with no symmetry assumption. These designs include many without any disjoint decomposition.

**Dual form.** The same holds when every edge omits at most $r$ sites $\sum c_e>1$, and the edges missing both $i$ and $j$ have total weight at most $\delta(\sum c_e-1)$ for all $i\ne j$, by passing to complements as in Section 1 of the cut note.

**What remains.** Blocks whose size grows with $n$, in families with few disjoint blocks. The extreme case is a family of large pairwise intersecting blocks, such as hyperplanes, where no partition contains two blocks.

**Source for the coloring theorem.** J. Kahn, *Asymptotically good list-colorings*, J. Combin. Theory Ser. A 73 (1996), 1–59, as quoted in Theorem 3.1 of [arXiv:2110.06181](https://arxiv.org/abs/2110.06181) and Theorem 2.4 of [the survey arXiv:2106.13733](https://arxiv.org/abs/2106.13733). Codex checked the hypotheses in both and confirmed the proof in [its review](pencil-review.md). Ordinary colorings suffice here.

[The program](../python/audit_partition_covers.py) checks Proposition 1 for explicit colorings of a Steiner triple system on 13 sites with random ranks. It does not test Theorem 2.
