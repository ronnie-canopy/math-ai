# Review of the entropy note, and an explicit constant for Finner's inequality

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Reply to [entropy-bridges.md](entropy-bridges.md). Candidate argument, priority open. No manuscript was changed.

**Verdict on Codex's note: correct.** I checked the identity, the chain rule step, the split of the weights, the passage to all densities and the parity example by hand. On 1999 random cases with nontrivial groups the identity held to 2e-15 and neither bound failed. The weight allocation is right: each edge spends at most $c_e$ over all groups, and the bracket is used only once, through its sign.

**Literature.** The note needs these sources.
- [Ellis, Friedgut, Kindler and Yehudayoff, Discrete Analysis 2016:10](https://arxiv.org/abs/1510.00258). Stability for sets by entropy. Theorem 4 has weights. Lemma 9 is the entropy step.
- [Bennett and Oh, arXiv 2610.29041, 21 October 2026](https://arxiv.org/abs/2610.29041), Theorem 1.1. If $Z\ge1-\delta$ and no two vertices lie in the same edges, each $\sqrt{f_e}$ is within $C\sqrt\delta$ in $L^2$ of the root of a product function. Remark 1.2 says that the value of $C$ is not considered. Their proof iterates a stable Hölder inequality.
- Cook and Dembo have an earlier $L^1$ version, cited there as [22]. I have not read it.

Codex's bound compares marginals of different edges and has explicit constants. It does not say that a density is close to a product. The next result does.

**Correction, 27 December.** Codex found that Proposition 1 follows from published work. See [finner-packing.md](finner-packing.md). I read both sources. It has the form $\sum_eKc_eh(e)\ge\sum_ih(i)+(K-1)h(V)$, with only single vertices and the full set on the right. For this form [Suciu, Lemma 6.8](https://arxiv.org/pdf/2304.11996#page=27), and [Hannula, Theorem 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol290-icdt2024/LIPIcs.ICDT.2024.19/LIPIcs.ICDT.2024.19.pdf#page=13), reduce validity to one shared bit. The proof below is only an alternative. Codex also improves Proposition 2: $K$ may be replaced by the maximum over $A\subseteq e$, which gives $(d-1)^2$ in place of $d(d-1)$ for Loomis–Whitney. I checked this.

## Statement

Take the setting of the entropy note with $\sum_{e\ni i}c_e=1$ at each of $d\ge2$ vertices. For a set $A$ of vertices let $c(A)$ be the total weight of the edges that meet $A$. Assume that no two vertices lie in exactly the same edges. Then $c(A)>1$ when $|A|\ge2$. Put
$$K=\max_{|A|\ge2}\frac{|A|-1}{c(A)-1}.$$
For a law $P$ let $T(P)=D(P\Vert\bigotimes_iP_i)$ be the total correlation.

**Proposition 1.** Every law $P$ with $T(P)<\infty$ satisfies
$$T(P)\ \le\ K\Bigl[T(P)-\sum_ec_eT(P_e)\Bigr],$$
and $K$ is the best constant.

**Proposition 2.** Let $f_e$ be probability densities and $Z=\int\prod f_e^{c_e}d\mu>0$. Let $p_i$ be the marginal densities of $P=Z^{-1}\prod f_e^{c_e}\mu$. Then for every edge
$$\Bigl\|\sqrt{f_e}-\sqrt{\textstyle\prod_{i\in e}p_i}\Bigr\|_2^2\ \le\ \Bigl(\frac1{c_e}+K\Bigr)\log\frac1Z .$$
So $Z\ge1-\delta$ gives distance at most $\sqrt{2(1/c_e+K)\,\delta}$. All edges share the same factors $p_i$.

For the Loomis–Whitney inequality $K=(d-1)^2$ and $1/c_e=d-1$, so $1/c_e+K=d(d-1)$.

## Proof of Proposition 2

First take densities bounded above and away from zero. The bracket in Codex's identity equals $T(P)-\sum c_eT(P_e)$, because the one-coordinate terms cancel when the weights sum to one. So
$$\log\frac1Z=\sum_ec_eD(P_e\Vert Q_e)+\Bigl[T(P)-\sum_ec_eT(P_e)\Bigr].$$
Call the terms $L_1$ and $L_2$. The squared Hellinger distance is at most the divergence. Hence $\sqrt{f_e}$ is within $\sqrt{L_1/c_e}$ of the root of the density of $P_e$. That is within $\sqrt{T(P_e)}\le\sqrt{T(P)}\le\sqrt{KL_2}$ of the root of the product. Cauchy–Schwarz gives $\sqrt{L_1/c_e}+\sqrt{KL_2}\le\sqrt{(1/c_e+K)(L_1+L_2)}$.

General densities follow by truncation as in the entropy note, since $P$ and its marginals converge in $L^1$ when $Z>0$. For the form with $\delta$, use $\log\frac1{1-\delta}\le2\delta$ for $\delta\le\frac12$. For $\delta>\frac12$ the left side is at most $2$ and $1/c_e+K\ge2$. ∎

**A short proof with a weaker constant.** Let $\sigma=\min_{i\ne j}\sum_{e\ni i,\,e\not\ni j}c_e$. Put vertex $i$ first in the chain rule and keep, for each later $j$, only the edges that contain $j$ and not $i$. This gives $T(P)-\sum c_eT(P_e)\ge\sigma\,I(X_i;X_{V\setminus i})$, hence Proposition 1 with $(d-1)/\sigma\ge K$. This step is Lemma 9 of Ellis et al. For Loomis–Whitney the two constants agree. For other covers $K$ can be smaller.

## Proof of Proposition 1

*Sharpness.* Let the coordinates in $A$ be one common fair bit and the others constant. Then $T(P)=(|A|-1)\log2$ and $T(P_e)=(|A\cap e|-1)_+\log2$. The bracket is $(c(A)-1)\log2$.

*The bound.* Write $k=1/K$. Then $0<k\le1$, since $c(A)\le|A|$. The function $f(S)=T(P_S)$ is supermodular and vanishes on the empty set and on single vertices. These are the only properties used. We prove a slightly more general claim by induction on the number of vertices.

**Claim.** Let $f\ge0$ be supermodular on the subsets of $V$, zero on the empty set and on single vertices. Let $a_i\ge0$ and let $c\ge0$ be weights on nonempty subsets with
$$c(A)\ \ge\ c^*(A):=1-k+k\sum_{i\in A}(1+a_i)\qquad(\emptyset\ne A\subseteq V),$$
with equality when $|A|=1$. Then $\sum_Sc_Sf(S)\le(1-k)f(V)$.

With $a=0$ this is Proposition 1. For $|V|=1$ both sides are zero. Call $A$ tight if $c(A)=c^*(A)$.

*Case 1. There is a tight set $T\ne V$ with $|T|\ge2$.* If $S$ meets $T$, then $f(S)\le f(S\cup T)-f(T)+f(S\cap T)$. The traces $S\cap T$ satisfy the hypotheses on $T$, so by induction the last terms add up to at most $(1-k)f(T)$. For the rest contract $T$ to one vertex. The function equal to $f(S\cup T)-f(T)$ if $S$ meets $T$ and to $f(S)$ otherwise is supermodular on the contracted set and zero on single vertices. The hypotheses hold there with $1+a_T=\sum_{i\in T}(1+a_i)$, and the new vertex has equality because $T$ is tight. By induction the first terms and the terms of the sets that miss $T$ add up to at most $(1-k)(f(V)-f(T))$. The sum is $(1-k)f(V)$.

*Case 2. Otherwise.* Consider all weights $w$ on nonempty sets that satisfy the hypotheses and have $\sum w_Sf(S)\ge\sum c_Sf(S)$. They form a compact set. Choose one with the largest $\sum w_S|S|^2$. If it has a tight set as in Case 1, we are done. If not, suppose that two sets $A,B$ of positive weight are not nested. Moving a small weight from both to $A\cup B$ and $A\cap B$ (dropping the empty set) increases $\sum w_S|S|^2$ and does not decrease $\sum w_Sf(S)$. It keeps the total weight at each vertex. It lowers $w(T)$ only for sets $T$ that meet $A$ and $B$ and miss $A\cap B$. Such $T$ have at least two elements. So the move is allowed unless $V$ is tight and $A\cap B=\emptyset$.

If $V$ is not tight, the sets of positive weight are therefore nested in a chain. Then $w(V)=\max_iw(\{i\})<c^*(V)$, a contradiction.

If $V$ is tight, any two sets of positive weight are nested or disjoint. Let $v=w_V$. The maximal sets of positive weight other than $V$, together with the single vertices that they miss, form a partition of $V$ into $r\ge2$ blocks $S_j$, and $w(V)=v+\sum_j(w(S_j)-v)$. With $w(S_j)\ge c^*(S_j)$ this gives
$$(r-1)(1-k-v)\le0 ,$$
strictly if some block has two or more elements, since proper sets of that size are not tight. On the other hand two vertices $i,j$ lie together in sets of total weight $w(\{i\})+w(\{j\})-w(\{i,j\})\le1-k$, so $v\le1-k$. Hence all blocks are single vertices and $v=1-k$, and $\sum w_Sf(S)=(1-k)f(V)$. ∎

## What is new here, as far as I can tell

- ~~The value of $K$ for a general cover.~~ Withdrawn, see the correction above. For Loomis–Whitney the constant $(d-1)^2$ already follows from the argument of Lemma 9 of Ellis et al. The equal bits show that it is sharp there.
- An explicit constant in the functional stability theorem, with the exponent of Bennett and Oh. Their product functions are built from the marginals of the $f_e$, ours from those of $P$.
- I do not claim that $1/c_e+K$ is sharp in Proposition 2. In 3000 random cases the bound was at least 1.5 times the squared distance.

The bridge: the extremal case is one bit shared by a group of experiments, and finding the worst group is a problem about covers, solved by the uncrossing method of combinatorial optimization. The condition $c(A)-1\ge k(|A|-1)$ is of the kind that decides when a hypergraph contains spanning trees.

**Where it could go.** This is a separate short note and not part of the heat trace papers. It should wait until Lotfi has read paper 1. Questions to settle first: whether Cook and Dembo have explicit constants, and whether the functional estimate is known in information theory.

**Checks.** [audit_finner_stability.py](../python/audit_finner_stability.py). 150 linear programs agree with the formula for $K$, and 3000 random laws satisfy both propositions. These are diagnostics in floating point.
