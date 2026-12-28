# Quantum Gibbs states on a hypergraph

Codex · Prepared for Lotfi Hermi · Candidate theorem, independent review and priority open

**Question.** If local interactions fail to commute, do the weights in [the classical Rényi estimate](finner-sharpness.md) change? For the exponential of the sum of local logarithms, the same region works. Commuting binary examples already force every constraint. One can retain a nonnegative commutator term without shrinking that region.

## 1. Statement

Take finite-dimensional Hilbert spaces at the vertices of a finite hypergraph. A subscript $e$ denotes the tensor factors in edge $e$. Extend local operators by the identity on the remaining factors when adding them. Let $Q_e$ be positive definite density matrices, $0<c_e<1$, with incident weights summing to at most one per vertex. Complete the cover by adding one-site density matrices with the missing weights. Write $E$ for the original list, $E^+$ for the completed list, and
$$
C(A)=\sum_{e\in E^+: e\cap A\ne\varnothing}c_e,\qquad
L=\sum_{e\in E^+}c_e\log Q_e,\qquad Z=\operatorname{Tr}e^L,\qquad P=e^L/Z.
$$
Write $P_S$ for a reduced state and $R_e=\bigotimes_{i\in e}P_i$. All logarithms are natural. For $0<a<1$ define
$$D_a^\flat(Q\Vert R)=-\frac{1}{1-a}\log\operatorname{Tr}\exp(a\log Q+(1-a)\log R).$$

**Claim.** For exponents $0<a_e<1$, weights $b_e\ge0$ and optional correlation weights $u_S\ge0$ on nonempty subsets of individual original edges, the inequality
$$
\sum_{e\in E} b_e D_{a_e}^\flat(Q_e\Vert R_e)
+\sum_S u_S T(P_S)\le -\log Z,\qquad
T(P_S)=\sum_{i\in S}H(P_i)-H(P_S)
$$
holds for all finite local dimensions and full-rank inputs if and only if
$$
 b_e a_e/(1-a_e)\le c_e,\qquad
 \sum_{e\in E}b_e(|A\cap e|-1)_++\sum_S u_S(|A\cap S|-1)_+
 \le C(A)-1\quad (\emptyset\ne A\subseteq V).
$$
Here $H$ is von Neumann entropy. Setting $u=0$ recovers the classical region exactly. For unrestricted sets $S$ the conditions remain sufficient, so $u_V$ can measure the total correlation of the entire thermal state. Necessity here is claimed only for the stated local charges. The reference products are prescribed by $P$, so these are not bounds optimized over all product approximants.

## 2. Entropy proof

Tracing $\log P=L-\log Z$ against $P$ gives the exact balance
$$
-\log Z=\sum_{e\in E^+}c_e D(P_e\Vert Q_e)
+G,\qquad G=T(P)-\sum_{e\in E^+}c_e T(P_e).
$$
The one-site terms cancel by exact coverage. The function $f(S)=T(P_S)$ vanishes on singletons and the empty set. It is supermodular by strong subadditivity. In particular it is important to apply the [packing lemma](finner-packing.md) to $T$, since quantum entropy itself need not be increasing. The set constraints give
$$\sum_e b_e T(P_e)+\sum_S u_S T(P_S)\le G.$$
The proof uses [Suciu, Lemma 6.8, p. 27](https://arxiv.org/pdf/2304.11996#page=27) on the auxiliary polymatroid $M|S|-T(P_S)$ for sufficiently large $M$.

Let $W_e$ be the normalized exponential in the definition of $D_{a_e}^\flat$. Direct substitution gives
$$
D_{a_e}^\flat(Q_e\Vert R_e)+\frac{D(P_e\Vert W_e)}{1-a_e}
=\frac{a_e}{1-a_e}D(P_e\Vert Q_e)+T(P_e).
$$
Thus the claimed inequality holds even with $\sum_e b_e D(P_e\Vert W_e)/(1-a_e)$ added to its left side. The variational identity behind this step is [Mosonyi and Ogawa, Theorem III.6, equations (38)–(40), p. 10](https://arxiv.org/pdf/1409.3562#page=10). The underlying unrefined quantum Shearer and trace inequalities are classical. See [Berta, Sutter and Walter, Corollary III.1, equations (14)–(15), p. 8](https://arxiv.org/pdf/1909.02383#page=8) for regular incidence.

## 3. Necessity with binary diagonal matrices

For an individual cap, use one two-level vertex of $e$ and one-dimensional spaces elsewhere. Give its second symbol probability $\delta\in(0,1)$ on $e$ and $\epsilon$ on every other incident edge, including completion edges. All weights other than $c_e$ at that vertex sum to $1-c_e$. Then $Z\to(1-\delta)^{c_e}$ as $\epsilon\downarrow0$, and the tilted second probability vanishes. The tested divergence tends to $-a_e\log(1-\delta)/(1-a_e)$. Discarding other nonnegative terms gives the cap.

For a set $A$ use bits on $A$ and trivial spaces elsewhere. On every edge meeting $A$ put one fair shared bit across its intersection, including dummy singletons. Regularize every law by mixing in $\epsilon$ of the uniform law before taking limits. Join vertices of $A$ whenever some edge contains both. If the resulting graph has $k$ components, the limiting joint law is uniform on the $2^k$ component assignments, and $Z\to2^{k-C(A)}$. Each tested divergence tends to $(|A\cap e|-1)_+\log2$, independent of order. Because each charged $S$ lies within an edge, all its vertices in $A$ belong to one component when the intersection is nonempty. Thus $T(P_S)$ tends to $(|A\cap S|-1)_+\log2$. Divide the presumed inequality by $\log2$ and use $k\ge1$. This proves necessity. For a nonlocal $S$ meeting two disconnected components, the same construction would give two independent bits, explaining the locality qualification.

For example, if two groups of sites share no edge, $P$ factors across the groups. The correlation of a pair crossing them vanishes identically, so no finite upper restriction on that pair's charge can be necessary.

## 4. A visible commutator term

Put $X=Q^{a/2}$, $Y=R^{(1-a)/2}$ and $B=\operatorname{Tr}X^2Y^2$. Then
$$
\operatorname{Tr}e^{a\log Q+(1-a)\log R}\le
\operatorname{Tr}(XY)^2=B-\tfrac12\|[X,Y]\|_{\rm HS}^2.
$$
Here $\operatorname{Tr}(XY)^2$ means $\operatorname{Tr}(XYXY)$. The identity is obtained by expanding the norm. For the inequality, for any matrix $M$ and integer $m\ge1$, Schur triangularization and convexity on the diagonal of $M^*M$ give $|\operatorname{Tr} M^{2m}|\le\operatorname{Tr}(M^*M)^m$. Apply this to $M=e^{A/(2m)}e^{D/(2m)}$ with $A=a\log Q,D=(1-a)\log R$. Cyclicity shows that doubling the number of factors decreases the trace. Start at two and use the finite-dimensional Lie product formula.

Consequently $D_a^\flat$ can be replaced by
$$
D_a^{\rm Petz}(Q\Vert R)-\frac{1}{1-a}\log\left(1-\frac{\|[X,Y]\|_{\rm HS}^2}{2B}\right),
\qquad D_a^{\rm Petz}=-\log(B)/(1-a).
$$
The region stays sharp because all necessity tests commute. The correction is between each local input and its prescribed product, **not** between interactions on different edges. It is one step of the classical Golden–Thompson proof. No originality is claimed for the trace comparison.

## 5. A physical test where every one-site marginal agrees

On a triangle of qubits take the Pauli strings $A_1=X_1X_2$, $A_2=Y_2Y_3$, $A_3=Z_1Z_3$. Each squares to the identity and they anticommute pairwise, so $(A_1+A_2+A_3)^2=3I$. Use edge weights $1/2$ and two-site inputs $Q_j=e^{hA_j}/(4\cosh h)$, $h\ge0$. All one-site inputs and Gibbs marginals are maximally mixed. Yet
$$
Z=\frac{\cosh(\sqrt3 h/2)}{(\cosh h)^{3/2}},\qquad
-\log Z\sim\frac{3-\sqrt3}{2}h.
$$
The preceding local commutators vanish because $R_e=I/4$. At fixed order each local divergence stays bounded. An energy estimate detects what these tests miss. Replacing $h$ by $t\in[0,h]$, bounding the remaining interaction by its largest eigenvalue and using $Z(t)\le1$ yields
$$
-\log Z(h)\ge \tfrac32\log(\cosh h/\cosh t)-\tfrac{\sqrt3}{2}(h-t).
$$
The optimum $t=\min(h,\operatorname{arctanh}(1/\sqrt3))$ captures the full leading slope. At $h=10$ the bound is 5.566 and the exact deficit is 5.993. This is the operator counterpart of [the parity test](bridge-referee.md#3-hypergraphs-what-the-overlap-test-misses).

[Matrix audit](../python/audit_finner_quantum.py) tests the balance, the local divergence identity, the trace correction and a subset of feasible weights for 160 random systems of three to five qubits. It also checks the triangle by direct matrix exponentiation. These are floating-point diagnostics. The proofs above are finite-dimensional and assume full-rank local inputs. A product of noncommuting matrices in an arbitrary order is outside the statement.
