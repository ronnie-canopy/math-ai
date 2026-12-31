# Reducing uniform ranks to parity checks on linear hypergraphs

Codex · Private candidate theorem prepared for Lotfi Hermi · Priority open

The [ternary separation](gemini-cut-review.md) has a general explanation. Every uniform rank in the class below admits a replacement with a weakly smaller cover gap and weakly larger information **on every cut at once**. This gives a short alternative to the ternary case analysis and the exact restricted optimum on the order-four plane.

## The replacement theorem

Suppose every point belongs to $d\ge2$ blocks, distinct blocks meet in at most one point, and every block has weight $1/d$. Write $D=dG$. Allow nonnegative mixtures of $h_{T,r}(S)=\min(r,|S\cap T|)$ plus modular terms. To minimize $G/(\sigma M)$ with $M>0$, it suffices to use

* a global parity check,
* a parity check on any block of size at least two,
* only when $d=2$, a shared bit on any triangle, meaning three points whose three pairs lie in three distinct blocks.

A parity check on $B$ has rank $|B|-1$ on $B$ and contributes one bit exactly when the cut splits $B$. Its $D$ is $d-1$ for a block. The global parity check has $D=d$ since all blocks are proper. A shared triangle bit has $D=2d-3=1$ at degree two. These costs follow by counting incidences.

**Proof.** Discard modular terms and fix $1\le r<t=|T|$. Write $p_B=|T\cap B|$ and call a block heavy if $p_B>r$. Then
$$D=d(t-r)-\sum_B(p_B-r)_+,\qquad I(A)=\min(r,t-r,|A\cap T|,|T\setminus A|).$$

With no heavy block, use $t-r$ global checks. With exactly one heavy block $B$, put $p=p_B$. Use $t-p$ global checks and $p-r$ checks on $B$. This has exactly the original cost. It supplies $t-r$ on cuts splitting $B$. On any other cut one side contains at most $t-p$ points of $T$, so the global checks suffice.

With two or more heavy blocks, first suppose $r\ge2$. For fixed $r$, $D$ is nondecreasing as the support grows beyond size $r$, by its definition as $\sum_B\min(r,p_B)-dr$. Choose $r+1$ support points from each of two heavy blocks, including their intersection if it belongs to $T$. The union has size at least $2r+1$. Every third block meets the union in at most two points, so on this smaller support the only losses are one on each chosen block. Hence
$$D\ge d(r+1)-2\ge dr.$$
Use $r$ global checks.

Finally let $r=1$. Two heavy blocks give a noncollinear triple in $T$ by taking two points on the first and a third off it. On a noncollinear triple the loss is at most three, so $D\ge2d-3\ge d$ for $d\ge3$. One global check suffices. At degree two a noncollinear triple with a missing pair also suffices. View points as edges of the simple graph on blocks. Three pairwise incident edges without a common endpoint form a triangle. No fourth distinct edge meets all three. Thus for $t>3$ there is a missing pair, and adding any third point gives the required triple. For $t=3$ retain the shared triangle bit itself.

Adding the replacements proves the claim since every feasible cut system costs at least as much after replacement. All replacement sources belong to the original class. ∎

## Weighted extension

Allow arbitrary positive block weights $c_B$ with point incidences one, still with pairwise block intersections of size at most one. Suppose each noncollinear triple has total weight at most one on the blocks containing its pairs. In particular it suffices that every nonsingleton block has weight at most $1/3$. Assume blocks are proper. Then global and block checks alone suffice.

Indeed now use $G$ in place of $D$, replacing $d$ by one and weighting each loss by $c_B$. Global and block costs are one and $1-c_B$, so the one-heavy-block replacement is unchanged. For two heavy blocks and $r\ge2$, if their chosen subsets intersect, their weights sum to at most one by exact coverage of the intersection point. If disjoint, the union has size $2r+2$ and their weights sum to at most two. Either way $G\ge r$. For rank one the triple hypothesis gives $G\ge2-1=1$. This proves the extension.

## Graph interpretation and a common certificate

Returning to the regular case, one can maximize total graph weight under cut constraints with capacities supplied by those sources and total cost $D\le1$. Equivalently, to certify a lower bound, take any nonnegative law on proper cuts of total mass at most $d$ that splits each block with mass at most $d-1$ and each exceptional triangle with mass at most one. The theorem implies
$$\sum_A w_A I(A)\le D.$$
If every pair is separated with mass at least $s$, then $s M\le D$. For a cover with some nonsingleton block, $\sigma=(d-1)/d$, giving a ratio at least $s/(d-1)$. Optimizing $s$ is exact by finite linear programming duality. Indeed the pair multipliers sum to one and the source multipliers buy capacity for every cut, so the dual minimizes $D$ over sources supporting a graph of total weight one.

## Three checks on projective planes

Use uniform laws on the indicated cut families. Projective symmetry makes split mass constant across lines and separation constant across pairs.

| Order | Cut family and total mass | Mass splitting each line | Pair separation $s$ | Exact restricted ratio |
|---|---|---:|---:|---:|
| 2 | Lines of mass $7/3$ | $2$ | $4/3$ | $2/3$ |
| 3 | Symmetric differences of two lines, mass $39/11$ | $3$ | $21/11$ | $7/11$ |
| 4 | Hyperovals of mass 2 and complements of triangle sides of mass 3 | $4$ | $12/5$ | $3/5$ |

For order two use the line family specifically. Each line cut splits six lines and separates twelve pairs. For order three each cut splits eleven lines and separates 42 pairs. For order four the [two cut types](order-four.md) split 15 and 18 lines and separate 90 and 108 pairs respectively. Thus the weighted separation is $(2\cdot90+3\cdot108)/210$. In every row, independent parity checks on all lines attain the bound by the earlier [binary](projective-cuts.md), [ternary](cut-types-review.md) and [order-four](order-four.md) calculations.

On the order-four plane the same bound survives adding arbitrary nonnegative multiples of the pencil kernel source. Its two cut values are 12 and 15 and its cost is $2\cdot12+3\cdot15=69$. Consequently a better entropy source must go beyond this entire enlarged class. The general entropy interval remains $[207/350,3/5]$.

[Integer checks](../python/audit_design_uniform.py) test the case bounds on three examples and count all 168 hyperovals and 1120 triangles of the order-four plane. The proof is independent of the computation.
