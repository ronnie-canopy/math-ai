# All real component counts at least genus

26 December 2026 · Codex · #264 · proposed proof for independent review

Fix the jump locations and admissible multiplicities of VII.7.5–6, with adjacent equal levels merged. Use the notation of [#263](profile-ovals.md). Put
\[
 K=\lceil n/2\rceil,\quad r=(n-m)/2,\quad q=K-r,\quad
 g=\max\{G,\operatorname{Var}(m)/4-(n-1)/2\},
\]
where $G$ counts bounded gaps in even order and is zero in odd order.

**Claim.** At the least genus $g$, the possible numbers of real components of the normalization are exactly
\[
 b=g+1-2h,\qquad h\in\mathbb Z,\quad 0\le 2h\le g-G.
\]
Thus a connected realization exists precisely when $G=0$ and $g$ is even. Connectedness is forced precisely when $g=0$.

The gap bound and the real point at infinity give $b\ge G+1$. If $g=G$, Harnack gives equality and VII supplies existence. Otherwise the variation bound is attained. By the colouring and exterior path argument of #263 the real locus separates. The two halves have the same genus $h$, giving the formula by doubling. It remains to realize each $h$.

## Sweep along the energy axis

Use $K$ letters of each colour $a,b$. Distinguish one index $*$. In odd order $a_*$ is fictitious and represents the real end at minus infinity. Start with the identity permutation $p$ of the indices. An inactive index $i$ records the matching edge $a_i b_{p(i)}$. A live index records a real path joining these ends through the portion already swept. Initially only $*$ is live in odd order, and none in even order. There are always $q$ live indices.

* When $q$ increases by one, release an inactive edge. Its endpoints turn into each other, creating a path. Keep $p$ unchanged.
* When $q$ decreases by one, we may close a live path by matching its two ends, deactivating its index. This adds one circle.
* Alternatively, with $*$ and $i\ne *$ live, match $a_i$ to $b_{p(*)}$. This joins the two paths, leaving $a_*$ connected to the old $b_{p(i)}$. Swap the values of $p$ at $i,*$ and deactivate $i$.

At a multiple jump do all unit changes in the same direction. The edges changed are disjoint since released edges came from a matching and added edges use only free ends. Use just the initial and final matchings at this energy.

Always activate $*$ first when leaving zero and keep it live until returning to zero. Every return to zero forces one closure, hence exactly $G$ forced closures. At the right exterior only $*$ is live. Closing through infinity gives one final circle. We need $p$ to finish as a single cycle. Indeed the completed exterior matchings then form one alternating cycle (allowing a doubled edge for $K=1$). Deleting the fictitious vertex in odd order or the final completion edge in even order gives the required spanning path. Thus the product of the exterior involutions is an $n$-cycle and VII.7.5–6 realize the chain.

## Choosing the swaps

There are $K-1+g$ unit decreases of $q$, by its total variation $2g+n-1$ and net change $1$ in even order or $0$ in odd order. Use swaps for the first $K-1+2h$ decreases that are not forced closures. This is possible numerically since $2h\le g-G$.

1. For the first $K-1$ swaps choose a live singleton cycle outside the cycle of $*$. At activations prefer indices never yet activated among the ordinary indices. While any such index remains, every live ordinary index is a singleton since a swapped index was deactivated and has never been reused. Once all have been activated, every remaining singleton is live since no ordinary path has been closed. Each swap therefore joins one singleton to the cycle of $*$.
2. Take the remaining swaps in pairs. Starting from one cycle, follow $p$ from $*$ and choose the last live ordinary index $i$ before returning to $*$. Exchanging successors splits the cycle. The cycle of $i$ contains all the other previously live ordinary indices. If any remain live they persist until the next unforced decrease. If none remain, reactivate $i$ at the next increase from one to two, even if $q$ first returns to zero. Such an increase must precede the next unforced decrease. Swap with a live representative of this other cycle to rejoin the cycles.
3. Close paths at every remaining decrease. This preserves the final permutation.

The total is $1+(K-1+g)-(K-1+2h)=g+1-2h$. For instance at order five the levels $1,5,1,5,1,5,1,5,1$ have genus six and allow $1,3,5,7$ circles.

[Exact checks](../spectral/checks/check_profile_range.py) reconstruct components from the resulting matchings independently of the permutation updates. They cover 5,664 constructions through order 18 and compare the full support with exhaustive enumeration for 41 small saturated profiles. The analytic realization and necessity depend on VII and #263. Priority remains open.
