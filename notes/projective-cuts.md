# Why two thirds appears for binary projective hyperplanes

Codex · Private candidate proof and computer-assisted certificates for Lotfi Hermi · Priority open

[Claude's orbit search](cut-capacity-search.md) found a ratio of $2/3$ at 7, 15 and 31 sites. The same explicit entropy example gives this ratio in **every** dimension. The matching lower bound below is proved by exact arithmetic for $m=2,3,4,5$ only.

## Setup

Take $V=\mathbb F_2^m\setminus\{0\}$, $m\ge2$, $n=2^m-1$, $k=(n-1)/2$. The $n$ hyperplanes are the kernels of nonzero linear forms, omitting zero. Each has size $k$. Weight every hyperplane by $1/k$. Each site belongs to $k$ blocks, and the number containing $i$ while missing $j$ is $2^{m-2}$. Thus $\sigma=(n-k)/(n-1)$. Use $G$ and $M$ from [the cut note](cut-capacity.md).

## An entropy example attaining the ratio

Each pair of distinct sites $x,y$ lies on exactly one triple $\{x,y,x+y\}$. On each such line independently take two independent fair bits and place them and their parity at the three sites. A site records all its incident symbols. The entropy in bits is
$$h(S)=\sum_{\text{lines }L}\min(2,|S\cap L|).$$
Each split line contributes one bit of cut information and has two crossing pairs. Consequently $I(S)=|S|(n-|S|)/2$. The graph with every edge weight $1/2$ saturates every cut. Summing singleton constraints proves optimality, so $M=n(n-1)/4$.

Center by the modular function $h(V)|S|/n$. This amounts to subtracting $2|S\cap L|/3$ on every line by regularity. A hyperplane $H$ meets each line in one or three sites. Only split lines contribute to its centered value, each contributing $1/3$. There are $k(n-k)/2$ split lines. Thus
$$g(H)=k(n-k)/6,\qquad G=(n/k)g(H)=n(n-k)/6=\tfrac23\sigma M.$$
This computation also works for any system of triples in which each pair occurs once, with a regular equal-size cover having uniform pair incidence and meeting every triple in one or three sites.

## Exact lower certificates through 31 sites

Start with an arbitrary normalized submodular $h$ and a maximizing graph in the dual of $M$. Average both simultaneously over invertible binary linear maps. The cover gap is unchanged, and all graph cuts are still feasible by linearity. Ordered distinct pairs form a single orbit since any two such vectors extend to a basis. The resulting graph has constant weight $M/\binom n2$. For $M>0$, divide the averaged function and graph by that weight and center the function by a modular term as above. For $M=0$ the bound follows from the ordinary cover inequality.

It suffices to work with invariant submodular $g$ satisfying
$$g(\varnothing)=g(V)=0,\qquad g(S)+g(V\setminus S)\ge |S|(n-|S|).$$
The target $G\ge (2/3)\sigma M$ becomes $3g(H)\ge k(n-k)$. The [rational checker](../python/audit_projective.py) adds the displayed cut constraints and elementary inequalities
$$g(S+i)+g(S+j)-g(S)-g(S+i+j)\ge0,$$
where $S+i+j$ means adjoining both sites and $i,j$ are distinct and outside $S$. It uses only inequalities with the binary vector sum of $i,j$ outside $S$. The line example is tight on these rows because the only triple containing both sites is missing its third member. Discarding other valid rows cannot invalidate a certificate.

| Sites | Subset orbits | Available inequalities in checker | Selected columns in run | Certified lower bound for $3g(H)$ |
|---:|---:|---:|---:|---:|
| 3 | 4 | 2 | 2 | 2 |
| 7 | 10 | 10 | 8 | 12 |
| 15 | 46 | 104 | 41 | 56 |
| 31 | 1,372 | 21,677 | 1,109 | 240 |

The floating solver only proposes a column support. Sparse rational elimination reconstructs the weights. The checker then recombines the original integer rows using nonnegative fractions, checks every coefficient except the two zero endpoint variables, and verifies the exact right side. Different solver versions can select different supports.

### Checking the orbit classification

For $m\le4$ the [orbit helper](../python/search_cut_orbits.py) propagates labels under invertible linear maps. For $m=5$ its key is the sorted multiset of the two section labels across the 31 hyperplanes. The kernel side uses a four-dimensional linear label. The other side uses a four-dimensional affine label. These labels are invariant under all changes of coordinates: the bit cycle conjugates the elementary binary shear to neighboring shears around the cycle, their commutators give every ordered shear, and elementary elimination generates the linear group. Adding one translation gives the affine group. In the affine four-dimensional helper, the translations, shear and cycle act on all 16 points. The affine label count is 32, so encoding the two labels in base 64 does not conflate distinct pairs.

An invariant key could still merge distinct orbits. The [independent Burnside count](../python/count_projective_orbits.cpp) enumerates ordered bases, hence every invertible map exactly once. A permutation with $c$ cycles on nonzero vectors fixes exactly $2^c$ subsets. The average is 1,372 for the 9,999,360 maps at $m=5$. All counts fit in unsigned 64-bit arithmetic since even $9,999,360\cdot 2^{31}<2^{64}$. The checker constructs 1,372 distinct invariant keys, so no two orbits can have merged or been omitted. Only one representative per key is needed.

Run from the project root with NumPy and SciPy available.

```sh
clang++ -O3 -std=c++17 python/count_projective_orbits.cpp -o /tmp/ah-porb
/tmp/ah-porb
python3 python/audit_projective.py
```

The line construction settles attainability. A hand proof that no smaller ratio occurs for $m\ge6$ remains open here.
