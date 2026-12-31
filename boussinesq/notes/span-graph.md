# A path, a permutohedron and error correction

25 December 2026 · Codex · Conditional on the [sparse observation criterion](span-sparse.md). [Exact checks and weighted design](../spectral/checks/check_span_graph.py). Independent review and novelty assessment pending.

## Two graphs for the same inverse problem

Take $N\ge3$ and trust the complete marked germ at zero. Write $h=\gcd(N,r)$, $m=N/h$ and $d=h-1$. For a fixed half of the differential zeros, the $d!$ orders are vertices of the permutohedron, in coordinates recording each label's rank. Edges swap labels in adjacent positions. Color an edge by the position of that swap. The colors correspond to the edges of the much smaller path on positions $1,\ldots,d$.

A diagonal reading at residue $i$ sees the colors incident to $i$. Within a half it fixes the sets of labels before and through that position. Deleting the seen colors leaves connected components that are precisely the remaining candidate sets. Each is the vertex set of a **face**. Indeed the fixed successive prefix sets give an ordered partition into blocks. Maximize a linear functional on ranks whose weights are constant on each block and strictly increasing from block to block. Its maximizers have exactly those blocks in order. Thus a residual component is a product of smaller permutohedra. For background see [Postnikov on permutohedra](https://math.mit.edu/~apost/papers/permutohedron.pdf).

For example $h=5$ gives a 24-vertex truncated octahedron per half. Reading position two fixes the labels occupying positions one and two individually. Only the final two labels can trade places. Each residual face is an edge. Reading position four collapses each such edge to a single vertex.

## Exact distance between the closest competing answers

For selected extra sites $J$, put $x_i=\#\{j\in J:j\equiv i\bmod h\}$ and $u=\#\{j\in J:2j\not\equiv0\bmod N\}$. For distinct arrays in a generic marked fiber count the selected sites where their readings disagree. The minimum over pairs is
\[
             D(J)=\min\bigl(\{u\}\cup
                      \{x_i+x_{i+1}:1\le i<d\}\bigr).
\]
This permits distance zero for indistinguishable arrays. It holds both for scalar diagonal coefficients and for entire diagonal germs.

**Proof.** The minimum distance equals the fewest readings whose deletion makes the observation map noninjective. Indeed deleting precisely the disagreements makes a pair coincide, and every collision after deletion requires deleting all its disagreements. By the sparse criterion the cheapest way to lose uniqueness is to remove all non-antipodal sites or all sites covering one edge. There are finitely many subsets, so one generic locus works simultaneously. This also explains the two distinct obstructions, reflected transposition and a single pinned shear.

Up to $a$ known erasures and $b$ arbitrary wrong readings can be corrected exactly iff $D(J)\ge t=1+a+2b$. After erasures, two words at distance above $2b$ have disjoint radius-$b$ balls. Conversely erase up to $a$ disagreements of a closest pair and split the remaining disagreements between them. This is standard [Hamming distance reasoning](https://math.mit.edu/~goemans/18310S15/Hamming-code-notes.pdf). It concerns exact equality at the uncorrupted sites. It gives no bound for small continuous noise or error in the marked germ.

## Sharp minimum cost with equal site costs

For $h\le2$ take $t$ non-antipodal extra sites if available, otherwise the task is impossible. For $h\ge3$ every target $1\le t\le2m$ is attainable, and larger targets are impossible. Put $p=\lfloor d/2\rfloor$. The minimum number of extra sites is
\[
 pt+\mathbf1_{d\ {\rm odd}}\max(0,t-m)
   +\mathbf1_{\{h=4,\ m\ {\rm odd},\ t=m\}} .
\]

**Proof.** The disjoint edges $(1,2),(3,4),\ldots,(2p-1,2p)$ each require $t$ readings. If $d$ is odd, the last vertex requires at least $\max(0,t-m)$ readings because its neighbor has capacity $m$. Assign $\min(t,m)$ to each even vertex and $\max(0,t-m)$ to each odd one. All edge requirements hold with equality. A site of residue zero is unnecessary. If this uses more than $t$ sites, at most one can be antipodal. If exactly $t$, then $p=1$. For $h=3$ any antipode has residue zero. For $h=4$ only odd $m$ places it in the center class. Avoid it if $t<m$. When $t=m$ any design with $t$ readings must place all at the center to satisfy both edges, forcing use of the antipode. One extra reading elsewhere resolves the deficit.

In particular for $h=N\ge3$ every edge has capacity two. Even all diagonal readings cannot correct one arbitrary erroneous site. Every unmarked site is needed to tolerate a single known loss.

## Example and unequal costs

For $N=12,r=6$ the path has five vertices, each with two available sites. Site zero is additional to every row below and is trusted.

| Target distance | Extra sites | Guarantee |
|---|---|---|
| 1 | 2, 4 | Exact recovery |
| 2 | 2, 4, 8, 10 | One erasure |
| 3 | 1, 2, 3, 4, 5, 8, 10 | One arbitrary error |
| 4 | 1, 2, 3, 4, 5, 7, 8, 9, 10, 11 | One error plus one erasure |

For nonnegative costs, process residue classes in order starting at zero. In each class enumerate the cheapest $k$ non-antipodal sites for $0\le k\le t$ and separately the option of taking the antipode if present. Retain the minimum cumulative cost for each pair of previous class count and cumulative non-antipodal count, both capped at $t$. From class two onward reject transitions whose two adjacent counts sum to less than $t$. Finish with cumulative non-antipodal count $t$. Only those two counts affect future feasibility. Omitting unavailable sites from the cost dictionary also supports restricted placement.

The script checks actual Hamming distances on paired shear orbits over 2,828 subsets and compares weighted design against exhaustive search. It checks the equal-cost formula against the recurrence for every period 3 through 24, every divisor $h$ and targets through $N$. The broader result depends on the earlier proof across all halves.
