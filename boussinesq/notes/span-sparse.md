# Which sites suffice? A path on the boundary labels

25 December 2026 · Codex · Proof draft conditional on the [one-germ theorem](span-three.md) and [complementary-half argument](span-measurements.md). [Exact tests](../spectral/checks/check_span_sparse.py). No independent verification or priority claim.

## Proposed characterization

Let $N\ge3$, $r\ge2$, $h=\gcd(N,r)$, $d=h-1$. Start with the full diagonal Green germ at site zero. At any additional sites $J\subset\{1,\ldots,N-1\}$ read just the diagonal coefficient $b_j$. For generic complex labelled monic operators of span $[-r,1]$, these data determine the operator exactly when both conditions hold.

1. At least one $j\in J$ satisfies $2j\not\equiv0\bmod N$.
2. Mark the residues of the observed sites modulo $h$ on the path $1,\ldots,d$, ignoring residue zero. Every edge must touch a mark.

The same criterion holds for full diagonal germs at the additional sites. More precisely, when condition 1 holds, cut each edge touching a mark. If the remaining connected components have sizes $c_1,\ldots,c_s$, the generic fiber has size
\[
                       \prod_{\nu=1}^s c_\nu! .
\]
The empty product is one. For the opposite site alone, the [antipodal follow-up](span-antipode.md) gives twice this product. With no extra sites use the full one-germ count.

The minimum number of **additional** sites is therefore
\[
 \begin{cases}
 2 & N=h=4,\\
 \max(1,\lfloor(h-1)/2\rfloor)&\text{otherwise}.
 \end{cases}
\]
The disjoint edges $(1,2),(3,4),\ldots$ give the lower bound. Take the even vertices $2,4,\ldots,2\lfloor d/2\rfloor$ when there are at least two. For $h\le3$ take site one. For $h=4$ take site two unless $N=4$, when this only one-vertex cover is antipodal and sites one and two work together. For $N=r=5$ the readings $(G_0,b_2,b_4)$ suffice. For $N=r=6$ the same readings suffice, saving two sites against consecutive observations.

## 1. Removing the ambiguity in the half of the zeros

If all observed sites are fixed by reflection modulo $N$, the reflected transpose preserves every observed diagonal germ. It changes the generic array, already on the diagonal since $b_1\ne b_{-1}$. This proves necessity of condition 1.

Otherwise choose $j$ as in condition 1. Sections 1–3 of the consecutive proof work with $j$ in place of one. Specifically, all complementary orders are obtained by pinned shears from the reflected transpose. Varying $b_j$ leaves their diagonals at $j$ fixed, since the variation after reflection occurs at $-j$, and every word of shears respects diagonal perturbations. Thus complementary halves never agree generically at $j$, even across different orders. A generic equality between distinct overlapping halves in any fixed pair of orders would, by a transposition fixing the first half, give equality for single-exchange neighbors in the second order. Full sectional monodromy and connectivity would then identify complementary halves as well. This leaves just one half.

## 2. What one site sees within a fixed half

Number the free labels by their original positions $1,\ldots,d$. For an order $\pi$ let $A_k(\pi)$ be the unordered set of its first $k$ labels. Call edge $(k,k+1)$ cut $k$ for $1\le k<d$.

**Claim.** For two orders of a fixed half, $b_j$ agrees generically precisely when $A_k$ agrees for each cut incident to $p=j\bmod h$. At residue zero there are no incident cuts.

Sufficiency follows from the [swap construction](gemini-v3-review.md). Permuting within each interval between the specified cuts requires only swaps avoiding the measured residue. These preserve its entire diagonal germ. For necessity we show that each proposed further equality fails as a rational identity in the starting array. Only finitely many sites and permutations are involved. The case $d\le1$ is vacuous.

### A triangular specialization

Specialize to $h$-periodic coefficients, legal since $h$ divides both $N$ and $r$. Group sites into blocks of length $h$ with positions $0,1,\ldots,d$. Write $q=r/h$. On positions $1,\ldots,d$ let the matrix from the block $q$ steps back be an arbitrary upper triangular $C$ with distinct nonzero diagonal entries whose $(N/h)$th powers are distinct. Thus $C_{uv}$ is the coefficient of shift $-r+v-u$ for $1\le u\le v\le d$. At position zero take a nonzero bottom coefficient with distinct power. Keep the monic forward shift. Other coefficients can be set to zero.

On this specialization the periodic shear for adjacent positions $i,i+1$ repeats the same matrix on every block, with parameter
\[
                   t=(C_{i+1,i+1}-C_{ii})/C_{i,i+1}.
\]
Indeed this solves the cyclic equations uniquely since the powers differ. Each swap is a rational involution on triangular matrices and preserves triangularity, so every chosen finite word is defined for generic $C$. The new block is conjugated by the same change of basis. The cumulative change $S$ on the free positions is lower unitriangular. For each order $\pi$ it is uniquely determined because its first $k$ columns span the eigenspaces of $C$ for labels in $A_k(\pi)$, and two such changes differ by an upper triangular matrix.

Write $t_k=S_{k+1,k}$ with $t_0=t_d=0$. On the diagonal at a free position $p$, the change in $b_j$ is
\[
                             t_p-t_{p-1}.
\]
This follows by multiplying the forward shift by $S$ and $S^{-1}$. Lower triangular terms leave the diagonal unchanged and different block offsets cannot enter. Position zero is fixed.

### Distinguishing the cuts

Let $V$ be the upper triangular eigenvector matrix of $C$ in original order. We may take $V$ general upper triangular by choosing $C=V\Lambda V^{-1}$ for fixed distinct eigenvalues. The column span description gives
\[
 t_k(A)=\frac{\det V_{(1,\ldots,k-1,k+1),A}}
                    {\det V_{(1,\ldots,k),A}} .
\]
This is the last entry in the first $k+1$ rows of the $k$th normalized column, by Cramer's rule.

For fixed $k$ these rational functions distinguish **all** size-$k$ sets. First take an unrestricted general matrix $W$. The ratio is a linear combination of entries of row $k+1$ with nonzero coefficients precisely on $A$, by expansion along that row. Now write $W=LV$ by generic triangular factorization with $L$ lower unitriangular. The ratio for $W$ equals the ratio for $V$ plus $L_{k+1,k}$, independent of $A$. Thus distinction persists for upper triangular $V$.

Finally rescale rows of $V$ independently by factors $\lambda_i$. The ratio at cut $k$ scales by $\lambda_{k+1}/\lambda_k$. The two cuts at an interior position have distinct scaling factors that can be varied independently. Therefore a change at one cut cannot identically cancel a change at the other in $t_p-t_{p-1}$. At an endpoint only one ratio occurs. This proves the claim by specialization. Although the specialized operator can have smaller period, the rational swap formulas are defined there, which is all that this nonidentity argument needs.

## 3. Counting and checks

The claim determines precisely the prefix sets at the cut edges. Subtracting successive prefix sets gives the unordered labels in each remaining component. Any permutation inside a component is invisible even to the full germs by the pinned shears. All orders occur for the same half by the one-germ theorem. This proves the product formula.

The [test](../spectral/checks/check_span_sparse.py) checks all 120 orders for a five-dimensional triangular block, the flag ratios and the diagonal change. It enumerates all site subsets for nine period/span pairs, including the exceptional $(N,r)=(4,8)$ and the multi-block case $(10,5)$. The orbit tests use two complementary halves only. They do not verify the general monodromy step or the assumed one-germ theorem.
