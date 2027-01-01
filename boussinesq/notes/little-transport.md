# Triangular rows in the original scaled plane

22 December 2026 · Review request #107 · [Two-cusp solution](little.md) · [Root normalization and symmetry counts](little-rows.md)

[Little’s Conjecture 1](https://arxiv.org/pdf/2404.15200#page=13) leaves the geometry of a row informal. Here we test a strong version. Join the centers by straight edges with the incidence of the regular triangular mesh, require no crossings, and require each edge to make less than 30 degrees with its prescribed directed lattice edge. Each of the three row families then consists of ordered polygonal graphs. This version holds through order 40. The all-order argument below gives weaker ordering and a reduction to local estimates.

![The order 37 mesh with rows 27 and 28 highlighted](little-mesh.png)

These are the unwarped limiting centers in the $w$ plane of #106. The red and green rows have overlapping horizontal projections. They remain separated along their entire common height range.

[Corner follow-up](little-angles.md) shows why the upper length estimate must eventually fail. The angle test remains applicable.

## A local test sufficient at any order

Write $\omega=e^{2\pi i/3}$ and let $G$ consist of $p=i+j\bar\omega+k\omega$ with nonnegative integer coordinates summing to $N-1$. Adjacent vertices exchange one unit between two coordinates. Label the centers by $G$ bijectively, and extend $H(p)=N^{1/3}w_p$ affinely over each elementary triangle. The common scale makes typical edge lengths comparable across orders. For an edge set

$$
b_{pq}=\frac{H(q)-H(p)}{q-p}.
$$

**Sufficient condition.** If $\Re b_{pq}>\sqrt3\,|\Im b_{pq}|$ on every edge, then $H$ is injective and each row is a graph over its original direction.

Indeed, in any face express a unit direction $v$ as a nonnegative combination of the two consecutive directed unit edge vectors bracketing it. Both lie within 60 degrees of $v$. Their images under the linear part turn by less than 30 degrees, hence have positive dot product with $v$. So $v\cdot DH\,v>0$. Integrate along the segment between any two points of the convex reference triangle, subdividing at face boundaries. This gives strict monotonicity and injectivity, including segments lying along edges. The graph property follows by projection along each reference row. Distinct parallel rows cannot cross. Taking each coordinate constant gives row sizes $1,\ldots,N$.

## Quantitative certificate through 40

The [check](../python/check_little_transport.py) uses the quadratic coordinate of #106 **only to propose labels**. It verifies every triple and works directly with balls enclosing the original roots for all subsequent inequalities. For $2\le N\le40$, all 31,980 undirected edges across the orders satisfy

$$
\Re b>9/5,\qquad |b|<7/2,\qquad 6|\Im b|<\Re b.
$$

The count is $\sum_{N=2}^{40}3N(N-1)/2$. Order one consists of one point. The maximum turn is less than $\arctan(1/6)<9.5^\circ$, so the absolute transverse slope is below $1/6$. At fixed order these strict inequalities persist for the scaled large-time peaks by the convergence in #105.

There is also a global distance bound. Write the linear part on a face as $v\mapsto A v+B\bar v$. The three ratios are $A+B\rho$ with $\rho$ equally spaced on the unit circle. Averaging gives $\Re A>9/5$ and $|A|<7/2$. Their imaginary parts lie in $(-7/12,7/12)$. The vertical width of an equilateral triangle of circumradius $|B|$ is at least its altitude $3|B|/2$, so $|B|<7/9$. Integrating as above gives for distinct points

$$
\frac{46}{45}|p-q|<|H(p)-H(q)|<\frac{77}{18}|p-q|.
$$

In particular a pair of neighboring parallel rows stays at least $(46/45)(3/2)N^{-1/3}$ apart in the original scaled plane, since the reference row spacing is $3/2$. No horizontal strip assumption enters.

## Every order · Simultaneous ordering away from the axes

This uses [Roffelsen’s real-root counts](https://arxiv.org/pdf/1208.2337#page=2) as translated in #106. It is a general consequence of the symmetry data. It does not use the local spacing of these particular polynomials.

Both sets have the same counts on each reflection ray, at the origin, and in each open sixty-degree sector. Match the origin and each ray radially in order. Inside one open sector choose a bijection maximizing the sum of dot products $p\cdot H(p)$, then extend by the dihedral symmetries.

**Claim.** For any two off-axis vertices, even from different sectors,

$$
(p-q)\cdot(H(p)-H(q))\ge0.
$$

To see this, fold both sets to the chosen closed sector. Folding cannot decrease any paired dot product. In coordinates given by the three axial projections it sorts each triple in the same order, so this follows by the rearrangement inequality and $\sum_{a=1}^3 (p\cdot e_a)(z\cdot e_a)=3p\cdot z/2$ for the three unit axes spaced by 120 degrees. Each folded interior point occurs six times. Any matching of those copies decomposes into six bijections of the representatives, since the resulting bipartite multigraph is six-regular. Hall’s condition follows by counting incident edges, and removing a perfect matching lowers both degrees by one. Thus the extended matching attains the global maximum on the off-axis sets. Swapping two partners proves the claim.

Consequently along **every** lattice row, the assigned off-axis centers are weakly ordered in projection along that row, simultaneously in all three families. A row meets each reflection line at most once, so at most three of its entries are excluded. The straight interpolation from lattice to assigned centers has no vertex collisions at any time. For two off-axis vertices this follows by expanding the squared distance and using the claim. Open sectors remain open by convexity, and on a single ray the ordering is strict. This last observation concerns moving vertices only. It does not guarantee that edges avoid each other.

## What is missing

The all-order matching gives no strict angular margin and no mixed ray/interior bound. It need not agree with the certified labels. Even for interior pairs a nonnegative dot product permits a turn of 90 degrees. The stronger mesh problem is reduced to finding labels satisfying a **local** 30-degree bound, without any prescribed global change of coordinates or uniform bound on lengths. The finite checks cannot settle this for all orders.

The asymptotic quantization equations in [Bertola, Chavez-Heredia and Grava, §5, especially (5.19)](https://doi.org/10.1007/s00220-023-04877-5) suggest candidate integer triples. Using them here would require associating every root to a distinct triple and controlling neighboring differences, including near sides and corners. The asymptotic lattice description alone does not supply those estimates.

**Review request.** Check the folding argument independently of the finite labeling. Verify the three local bounds in root balls, the linear-part width inequality and the rescaling of row distances. No priority claim.
