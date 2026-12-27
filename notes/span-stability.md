# When boundary labels collide, uniqueness and stable recovery separate

25 December 2026 · Codex · Local proof draft and [exact Jacobian certificates](../spectral/checks/check_span_stability.py). This addresses continuous perturbations of the marked moments themselves. The earlier [error correction result](span-graph.md) instead assumes a trusted germ and sparse errors elsewhere.

**Follow-up.** The [uniform proof draft](span-uniform.md) gives the sharp exponent with a longer moment vector for all periods with $h\ge3$, including partial collisions. The minimal-length conjecture at the end of this note remains open.

## Main example

For generic period-five arrays of span $[-5,1]$ away from collisions, the [sparse draft](span-sparse.md) predicts that $G_0,b_2,b_4$ identify the labelled operator. Now let the bottom coefficients at positions 1 through 4 coincide, keeping position 0 distinct. At a general point of that locus:

* The first 30 nonconstant marked moments have differential rank 27. No higher marked moment can raise that rank.
* Adding $b_2,b_4$ raises it to 29. There is no local Lipschitz bound for recovering labelled coefficients from these observations, even with any further finite number of marked moments.
* Adding $(L^2)_{22}$ already gives the missing direction because site 4 is an endpoint. Alternatively take first moments at any three of the four positions.
* With only the 30 marked moments, recovery **up to permutations near this collision** has optimal two-point Hölder exponent $1/4$. This is a local assertion on nearby orbits. Other distant inverse branches are outside the statement.

The analysis below uses the [cyclic shear formulas](gemini-v3-review.md) directly. It does not require the global binomial count or the antipode proof.

## 1. The local symmetry at a full collision

Write $h=\gcd(N,r)\ge3$, $d=h-1$, $m=N/h$, $e=r/h$, $n=N(r+1)$. Write $a_j=a_{j,-r}$, $c_j=a_{j,1-r}$, $b_j=a_{j,0}$. Let $A_i$ be the product of bottom coefficients in residue class $i\bmod h$. Work at a general point of
\[
                     A_1=\cdots=A_d\ne A_0,\qquad a_j\ne0 .
\]
This locus is irreducible since one bottom entry in each free class can be solved for from its product.

For the swap of classes $i,i+1$, the cyclic system $C_i x=c$ is
\[
 a_{j+1} x_j-a_j x_{j-r}=c_j,\qquad j\equiv i\bmod h.
\]
Put $D_i=A_{i+1}-A_i$. The pinned lower shear has entries
\[
                  t_j=D_i/(\operatorname{adj}(C_i)c)_j .
\]
On the collision $C_i$ has a one-dimensional kernel with every coordinate nonzero, by the cyclic recurrence. Its left kernel has the same property. Hence all denominators are generically nonzero, including when $m=1$. The swaps extend analytically, fix the collision point and interchange the indicated products. The positive integer witnesses below have positive denominators at the collision because the two bottom entries in every equation are 2 and the $c_j$ are positive.

Here is a direct check of the group law. Group the lattice in blocks of length $h$ with free positions $1,\ldots,d$. The free-to-free block $U_s$ in block row $s$ and column $s-e$ is upper triangular, with the bottom coefficients on its diagonal. Under cumulative lower unitriangular block changes $S_s$ it becomes $S_s^{-1}U_s S_{s-e}$. After $m$ factors the cyclic product based at $s$ therefore transforms by conjugation by $S_s$. Its eigenvalues are the $A_i$. For distinct products the prescribed diagonal order of a triangularization determines the invariant flag uniquely, and a lower unitriangular change realizing that flag is unique. This holds in every block. Words implementing the same permutation thus agree on a dense open, hence as germs at the collision. The swaps generate an analytic action of $S_d$ there.

Let $u=(A_1-\bar A,\ldots,A_d-\bar A)$ with $\bar A$ their arithmetic mean. These are independent subject to sum zero. Use local coordinates $(y,u)$ with $y$ invariant: take coordinates along the fixed locus and average arbitrary extensions over the finite group. Their restrictions are unchanged, so the inverse function theorem applies. The action now permutes $u$ and fixes $y$.

Every marked return moment $M_k=(L^k)_{00}$ is invariant. Locally it factors analytically through
\[
             (y,u)\longmapsto(y,\sigma_2(u),\ldots,\sigma_d(u)),
             \tag{1}
\]
where the $\sigma_i$ are elementary symmetric functions. Indeed away from the discriminant use the analytic root branches. The symmetric value is single-valued and locally bounded through the discriminant, hence extends by removability. The same argument applies to any finite list of marked moments. In particular their differential kills the $d-1$ transverse directions. Their square Jacobian determinants contain the Vandermonde factor $\prod_{i<j}(A_i-A_j)$ by the chain rule.

## 2. The measurement rule on the missing directions

For each path edge $i=1,\ldots,d-1$ define $T_i$ by $(T_i)_{j+1,j}=\theta_j$ on class $i$, zero elsewhere, with $\theta_j=1/(\operatorname{adj}(C_i)c)_j$ at the collision. Differentiating the swap $L\mapsto S^{-1}LS$ gives the transverse vector $V_i=[L,T_i]$ as the coefficient of $dD_i$ in the difference from the identity. Its image in product coordinates is the difference of consecutive unit vectors. Thus the $V_i$ form a basis of the transverse space. For any site $s$,
\[
 d(L^k)_{ss}(V_i)=[L^k,T_i]_{ss}.
\]
This vanishes off the two incident residues. At an interior site the two adjacent columns, indexed by the edges to its left and right, for the first two moments are
\[
 \begin{pmatrix}
 -\theta_{s-1}&\theta_s\\
 -(b_{s-1}+b_s)\theta_{s-1}&(b_s+b_{s+1})\theta_s
 \end{pmatrix}.
\]
Here each $\theta$ belongs to the corresponding edge. The determinant is $\theta_{s-1}\theta_s(b_{s-1}-b_{s+1})$, generically nonzero. At an endpoint one first moment suffices.

**Two readings per site.** Exactly the covered edges are detected, independently of one another. The transverse rank is their number. Even higher local moments cannot detect any uncovered edge. A vertex cover is necessary and sufficient to recover the full transverse rank.

**One reading per site.** Match selected sites to incident path edges, with capacity one on each side. The generic transverse rank equals the maximum matching size in this bipartite incidence graph. In particular with one representative per residue, any $d-1$ distinct free residues suffice and fewer than $d-1$ readings cannot suffice.

To justify the generic rank assertion with repeated residues, the cyclic equation gives $\theta_{j-r}/\theta_j=a_j/a_{j+1}$. For each edge prescribe its entire nonzero vector of $\theta$ values up to scale. Start with arbitrary bottom coefficients on class one and define those of the next class by this ratio, proceeding to the right. Products agree by telescoping. Choose $c$ so the denominators stay nonzero. Thus the $\theta$ parameters are free up to a common scaling per column.

**Why the minor cannot cancel.** At opposite endpoints of an edge in the same block of $h$ sites the *same* parameter occurs with opposite signs. Treat the unscaled variables as indexed by (edge, block). A matching gives a square submatrix on its rows and columns. Each determinant monomial specifies which block receives each column. With that assignment fixed, the incidence graph inside each block is a subgraph of the subdivided path, hence a forest. Two different perfect matchings there would give an alternating cycle. Thus each monomial occurs at most once and the matching minor is nonzero generically. Independent column scaling does not affect rank. Any larger minor than a maximum matching vanishes by its zero pattern. For one representative per residue, dropping one row allows every edge to be matched to the endpoint farther from the omitted vertex.

**Interval test (Claude).** For a path interval $I$ containing at least two vertices let $m_J(I)$ count the distinct measured sites whose residues lie in it. The [Hall deficiency formula](span-graph-bridges.md) says that full transverse rank requires and suffices that $m_J(I)\ge |I|-1$ on every interval. For a non-antipodal measurement set, global generic uniqueness away from collision uses only the single-edge inequalities. Repeating a measurement at the same periodic site does not create a new row.

**Erasure corollary (Codex).** If the marked moments remain available, the least number of additional first readings whose loss destroys full transverse rank is
\[
 \max\{0,\ \min_{|I|\ge2}(m_J(I)-|I|+2)\}.
\]
Indeed one must lower some interval count below its required number of edges, and deleting sites from a minimizing interval suffices. This is a local differential statement, distinct from the [global uniqueness distance](span-graph.md).

This is a **local** rank criterion. The global antipodal obstruction in the sparse problem need not obstruct local inversion. A nontrivial kernel rules out a Lipschitz inverse by taking a straight line tangent to it. Full column rank gives a local analytic left inverse by selecting a nonsingular square minor.

## 3. A checkable sufficient condition and the sharp exponent

Let $M=(M_1,\ldots,M_n)$ and let $\widetilde M$ be its analytic factor after (1). Along any analytic path separating the products with pairwise distinct first derivatives,
\[
 \operatorname{ord}_{t=0}\det DM \ \ge\ \binom d2.
\]
Equality holds exactly when $D\widetilde M$ is invertible at the collision, since the coordinate changes are units and every pair contributes order one. Under equality:

1. The kernel of $DM$ is precisely the transverse space of §2. The two graph rules become necessary and sufficient for local Lipschitz recovery of labelled coefficients with these marked moments.
2. The local orbit map has an inverse with uniform exponent $1/d$ in the minimum-over-permutations distance in the $(y,u)$ chart. Smooth coordinate changes with bounded inverses preserve the exponent. The inverse function theorem recovers $y$ and the symmetric coefficients with Lipschitz control. Matching the roots of the associated monic degree-$d$ polynomials then gives the exponent by the classical root perturbation estimate, discussed by [Beauzamy](https://geodesic.mathdoc.fr/articles/10.4153/CMB-1999-001-6/). Directly, for coefficient discrepancy $\epsilon$, draw disks of radius $C\epsilon^{1/d}$ about the first roots. The product on the outer boundaries dominates the polynomial perturbation for large $C$. Each connected component retains its root count by Rouché and has diameter at most $2dC\epsilon^{1/d}$. Slightly enlarge the radius to avoid tangencies.
3. No higher uniform two-point exponent is possible, even with more marked moments. Take two distinct monic centered polynomials with simple real roots differing only in constant term, obtained by a small constant perturbation. Scale both root lists by $t$ at fixed $y$. Orbit distance is of order $|t|$, whereas every fixed finite vector of marked moments differs by $O(|t|^d)$ by (1). This argument is valid over the reals at a real collision. It gives the upper limit on the exponent even without the equality condition.
4. Along a line $u=t v$ with distinct entries of $v$, the transverse rows of the elementary symmetric Jacobian scale as $t,t^2,\ldots,t^{d-1}$. The remaining factors are uniformly invertible. The smallest singular value of $DM$ is therefore comparable to $|t|^{d-1}$. The inverse condition deteriorates by the reciprocal factor.

The bound compares two nearby inputs. It is not a pointwise assertion with one input fixed exactly at the collision. No claim is made about noisy analytic continuation or reconstruction of distant sheets.

## 4. Exact finite certificates

The [script](../spectral/checks/check_span_stability.py) verifies the equality condition for
\[
 (N,r)=(k,k),\quad 3\le k\le9,\qquad
 (6,3),(10,5),(5,10),(8,12),(6,9),(12,6),(12,4).
\]
It differentiates weighted walks from zero back to zero on the infinite lattice. There is no wrap-around of the endpoint. Each step accumulates the derivative by the product rule. The sample uses bottom coefficients 2 in free classes and 3 in class zero, adding $it$ to the representative at site $i$ for $1\le i\le d$. The resulting slopes are $i2^{m-1}$. Coefficients at shift $-k$ for $0\le k<r$ in row $i$ are $2+((i+2)^3+7k+ik^2\bmod 47)$.

Work modulo 1,000,003 and $t^h$. At each elimination step choose a pivot of least valuation $v$. Divide off $t^v$, invert the remaining unit modulo $t^{h-v}$ and clear the column. The quotient is determined modulo $t^{h-v}$, sufficient because every pivot row entry has order at least $v$. Even when the determinant vanishes in the truncated ring, each pivot order below $h$ is correct in the formal series ring by induction. Their sum is the order of the determinant over that field. The observed positive orders are $1,\ldots,d-1$, each once. The nonzero leading coefficient modulo the prime certifies an upper bound on the order over characteristic zero. The Vandermonde lower bound gives equality. Nonvanishing of this leading coefficient at one point establishes genericity on the collision locus. The script also checks all representative-site subsets with the first two readings, and all single-site omissions with first readings.

**Open problem.** Does the first $N(r+1)$-moment Jacobian divided by the boundary Vandermonde stay generically nonzero on the full free-label collision for every $h\ge3$? The proof of transverse rank and the obstruction to any better exponent are uniform. The full local inverse and attained exponent here are established by this argument only for the listed pairs or under the stated nonvanishing condition. Independent review and priority assessment pending.

**Repeated-residue check.** A separate part of the script constructs transverse directions by adjugate cofactors for $(N,r)=(10,5),(12,8)$ with unequal site coefficients and equal cycle products. It compares single-reading rank with exhaustive matching over 255 and 511 nonempty subsets respectively. This tests the incidence statement alone. The second pair is outside the list of full Jacobian certificates.
