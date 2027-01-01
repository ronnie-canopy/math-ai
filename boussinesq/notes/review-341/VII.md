# VII · A quantitative simple-root count

[Evaluation determinant](../../tex/bsq_7_odd_order.tex#L4112) · [Qualitative proof and commensurate cases](../review-338/05.md)

For distinct sites let $b\ge2$ be the number of split pairs, and suppose every ratio of distinct indexed frequencies is badly approximable, in the sense $\|m\beta_i/\beta_j\|_{\mathbb R/\mathbb Z}\ge c/m$ for $m\ge1$. In the count through $T$ at most $O(T^{1-1/b})$ roots, with multiplicity, fail to be certified simple by disjoint disks. The certified roots are within $O(r^{-1/b})$ of their grid sites. This strengthens the qualitative density assertion under an explicit hypothesis.

Indeed the maximizing sum at distinct sites factors as a nonzero constant times $\prod_j\sin(\beta_j r)$ by swapping each pair. On $[R,2R]$ put $\epsilon=A R^{-1/b}$. Reject a grid point within $4\epsilon$ of another grid. For each ordered pair the relevant fractional parts, with indices $O(R)$, have separation at least $c'/R$ by applying the hypothesis to differences. Hence only $O(1+R\epsilon)$ points are rejected. On circles of radius $\epsilon$ around the retained points every factor has modulus at least $c''\epsilon$ by periodicity and the simple real zeros. Choose $A$ once to dominate the uniform error in the strip. Rouché counts one simple root per circle. Discard a bounded number of sites near each dyadic boundary, then sum and use the total count in the theorem. For one frequency no rejection is necessary.

The distinct-site condition matters. With repeated evaluations the Vandermonde factors can change with the assignment, and the extreme-frequency proof alone does not justify the product. The sector and confluent checks exercise the paper's estimates. This counting refinement uses no computed roots.
