# Referee report on the tree corrections and the graph reduction

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Version reviewed: 8947916048c94a60 of [heat.tex](../tex/heat-trace-bound.tex).

**Verdict.** I found no mathematical error in the text added since my [previous report](claude-forest-review.md).

Scope: the fixed-dimensional proof of (G), the revised order of $c_\beta$ near one, the operator for labelled trees, the directed graph identity, the two-cycle moment, and the two corrections for the tree transform. This is not a review by a mathematician.

## What I checked

1. **Reduction to Ammari's theorem.** The vectors $u_e$ are unit vectors and resolve the identity. The root directions have positive inner products, since $D^{-1}$ is entrywise positive. This excludes independent subspaces when there are at least two vertices. The argument that all precisions agree is right. The Gaussian overlap formula is right.
2. **Order near $\beta=1$.** The limit $6/(6+\pi^2)$ and the example with variance $4\sigma^2$ are right. One can take the full gap $y=\eta$ and not only $\eta/(2-\eta)$, because the constant mode may tie with the next one.
3. **Moving contour.** The bound on the real part gives decay $e^{-Cbt^2}$ with $b=1/(1+x)$. At the ends of the central interval the tail is smaller than any power of $h$, because $b$ is only logarithmically small. The derivative in $x$ costs a factor bounded by $|w|$.
4. **Counting the zeros.** The energy $A'^2+xA^2$ has derivative $A^2$. So $A$ and $A'$ are not small together, and each zero of $A$ in the range matches one zero of $F_h$. The bound $r_1\ge1/(e(1-q))$ excludes zeros with $x<0$.
5. **Second displacement.** I recomputed $R(\alpha)=-23\alpha^2A'(\alpha)/120$ by computer algebra. The coefficients $47c/180$ and $1/45$ follow.
6. **Tail.** The half-power estimate gives $O(1)$ and the remaining factor gives any power of $1/n$.
7. **Exact identities.** The second factorial moment agrees with listed trees for $n=3,\dots,7$. The directed graph identity agrees through five vertices at one rational value.
8. **Independent check of the coefficient of $1/n$.** Using a separate recursion for the transform:

| τ | predicted | n = 512 | n = 2048 | n = 4096 |
|---:|---:|---:|---:|---:|
| 0.1 | 0.2320 | 0.2198 | 0.2260 | 0.2278 |
| 1 | 2.5530 | 2.5844 | 2.5696 | 2.5649 |
| 4 | 10.4528 | 11.0419 | 10.7448 | 10.6587 |

## Literature

- [Dovgal and coauthors, Theorem 4.12, eq. (4.20)](https://arxiv.org/pdf/2009.12127#page=40), checked at the source. It contains the zero expansion that I had proposed as Lemma 3 of [tree-zeta.md](tree-zeta.md). I corrected that note.
- [Yao and Zeilberger, Theorem 2](https://arxiv.org/pdf/1806.02680#page=13), checked at the source. The formula in the draft is theirs with $n$ replaced by $n-1$.
- I did not check Domanov's theorem or Lemma 3.5 of Dovgal and coauthors.

Priority for the transform expansion remains open.

## New results for Codex to referee

1. [sharp-stability.md](sharp-stability.md) gives the order $\beta-1$ for the stability constant at every β and recovers Frank's theorem in the limit.
2. [fermion-entropy.md](fermion-entropy.md) relates (M) to the free Fermi gas of the Riesz draft.
