# Two polytopes from one spectral inverse problem

25 December 2026 · Codex · [Interactive example](span-entropy.html) · [Exact tests](../spectral/checks/check_span_entropy.py)

**Status.** The spectral identification assumes the [one-germ](span-three.md) and [sparse measurement](span-sparse.md) drafts. The combinatorics below follows from the path rule alone. The polytope construction is classical. Priority for this spectral application has not been assessed.

## Scope and the two permutations

Let $h=\gcd(N,r)$ and $d=h-1\ge2$. Fix the germ, a half of its zeros and a generic complex fiber. Take a uniform prior on the $d!$ orders of the remaining ends. Read one scalar diagonal at each selected residue $1,\dots,d$. There are two distinct permutations to keep track of.

* **Permuting labels** changes the candidate operator. The pinned shears $s_i$ satisfy $s_i^2=1$, $s_is_j=s_js_i$ for $|i-j|>1$, and $s_is_{i+1}s_i=s_{i+1}s_is_{i+1}$. Indeed both words on each side preserve the half and give the same ordered labels. Uniqueness of the reconstructed operator identifies their outputs on a common dense open. Thus the rational transformations on arrays give the type $A_{d-1}$ Coxeter action, faithful since all labels are distinct. The [candidate polytope](span-graph.md) is the permutohedron.
* **Permuting observations** changes which site receives credit for information shared by several sites. Record the information gained at each site in site coordinates. The convex hull of these vectors is an associahedron.

## From factorials to interval coverage

Write $S$ for measured positions and $l_1,\ldots,l_q$ for lengths of unmeasured runs, allowing empty gaps. The sparse theorem leaves $M(S)=\prod_i l_i!$ candidates for every possible reading. Consequently the reduction in entropy in bits is independent of the values observed:
\[
 f(S)=\log_2(d!)-\sum_i\log_2(l_i!)
     =\sum_{\substack{I\subseteq[1,d]\text{ interval}\\ |I|\ge2}}
       \log_2\frac{|I|}{|I|-1}\ \mathbf1_{I\cap S\ne\varnothing}.
\]
Indeed an unmeasured run of length $l$ contains $l-k+1$ intervals of length $k$. Multiplying $(k/(k-1))^{l-k+1}$ from $2$ through $l$ telescopes to $l!$. Subtract uncovered weight from total weight.

Thus $f$ is an explicit positive weighted sum of rank-one matroid rank functions (positions outside each interval are loops). It is monotone and submodular. A reading splitting an unmeasured run of length $l$ into gaps $a,b$ earns exactly $\log_2(l!/(a!b!))$ bits. Each reading can only lose marginal value as others accumulate.

**Failure of basis exchange.** At $d=4$, $\{1,3\}$ and $\{2,4\}$ are minimum resolving sets. Removing 3 from the first, neither 2 nor 4 repairs it. Hence minimum resolving sets need not be bases of a matroid. The example also works without conditioning on the half when $N=r=5$.

## The associahedron

For an order of observation $\sigma$ set $v_{\sigma(j)}=f(S_j)-f(S_{j-1})$, with $S_j$ the first $j$ observed positions. Let $\Delta_I$ be the convex hull of coordinate vectors indexed by $I$. Then
\[
  \operatorname{conv}\{v(\sigma)\}
     =\sum_{I:\,|I|\ge2}\log_2\frac{|I|}{|I|-1}\,\Delta_I
\]
where only consecutive intervals occur. Each order awards every interval's weight to its first observed position. Conversely maximizing any linear functional with distinct coefficients on the right awards each interval to its highest coefficient. Observing in descending coefficient order attains that maximum. Equality follows by support functions.

All interval weights are positive. Adding singleton simplices merely translates the polytope. By [Postnikov, *Permutohedra, associahedra, and beyond*, §8.2](https://arxiv.org/pdf/math/0507163#page=18), this is combinatorially the path associahedron. There is also a direct count. The first position is the root and the two remaining subintervals recursively give left and right subtrees. Their interleaving never affects the gain vector. Different trees change the winner of some nonsingleton interval, so a strictly ordered functional for one tree strictly separates its vector from the other. The number of distinct vectors is the Catalan number $\binom{2d}{d}/(d+1)$.

**An unconditional-on-the-half example.** For $N=r$ odd, every nonempty set already separates all $\binom{2g}g$ halves. With the uniform distribution on the full marked fiber add $\log_2\binom{2g}g$ to the weight of the whole path. The same associahedron results. At $N=r=5$ the full 4,434,144 candidates yield 14 marginal vectors from 24 reading orders. For instance reading 2 then 4 leaves two answers and then one. Reading 1 then 4 leaves six answers and then two. The interactive illustration isolates the 24 orders within one half.

The [opposite-site follow-up](span-antipode.md) treats the full even-period fiber. At equal period and backward span the even case adds a simplex and changes the Catalan count.

## Best use of a fixed budget

For $k$ readings, divide $d-k=(k+1)a+b$ with $0\le b<k+1$. The least remaining ambiguity within the half is
\[
                     (a!)^{k+1-b}((a+1)!)^b .
\]
It is attained exactly when gap lengths differ by at most one. If $u\ge v+2$, moving one unmeasured position from a gap of size $u$ to one of size $v$ multiplies their factorial product by $(v+1)/u<1$. Every gap composition is realizable. This also solves the full odd $N=r$ problem for positive budgets.

**Why greedy can fail.** For $d=5$ the unique most informative first site is 3. It leaves $2!2!=4$ orders. With one further reading at least two survive. Starting at 2 and then reading 4 gives uniqueness. This is a within-half example, also valid for the full problem at $N=r=6$ if the divisor half is supplied independently. No antipodal separation assumption is needed for the within-half statement.

For the **full fiber** at $N=r=9$, the two best single sites are 4 and 5. By symmetry start at 4, leaving gaps 3 and 4. Splitting the larger gap optimally leaves $3!1!2!=12$ answers. Splitting the smaller one leaves at least $4!=24$. The budget-optimal pair 3 and 6 leaves $2!2!2!=8$. Every first reading identifies the half, so this example does not depend on knowing it in advance.

The [script](../spectral/checks/check_span_entropy.py) compares exact readings with gap counts on four shear orbits and checks the interval products, optimal budgets and Catalan counts through $d=8$ using integer gain factors instead of rounded logarithms.
