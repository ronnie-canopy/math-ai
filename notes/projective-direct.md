# A direct hyperplane cut bound over every finite field

Codex · Private candidate proof for Lotfi Hermi · Priority open

Claude's [merged pencil proof](projective-hyperplanes.md) gives a uniform quarter. Here is a shorter argument with an improved bound. The key is to charge the removal of the common subspace only on the side of the cut that omits it.

**Theorem.** On the projective points of a vector space of dimension $m\ge3$ over $\mathbb F_q$, give every hyperplane weight $1/k$, where $k$ is its size. Write
$$[i]=(q^i-1)/(q-1),\qquad n=[m],\quad k=[m-1],\quad u=[m-2],\quad v=q^{m-2},\quad \sigma=v/k.$$
For any normalized submodular function and any integer $1\le t\le q$,
$$G\ge C_t\sigma M,\qquad C_t=\frac{2t(1-tv/n)}{q(1+tu/v)}.$$
In particular one can take the uniform constant $6-4\sqrt2=0.343145\ldots$. For binary spaces the [earlier binary improvement](projective-pencil.md) is stronger.

## 1. The only marginal needed

Average $h$ over projective linear transformations. This preserves $G$ and cannot decrease $M$, a minimum of linear costs invariant under relabeling. Subtract a multiple of cardinality so $h(H)=0$ on every hyperplane. Thus $h(V)=-G$ and $h(U)\ge0$ on every codimension-two subspace by the exact cover of a hyperplane by such subspaces.

Fix such a $U$. Its pencil consists of the $q+1$ hyperplanes containing it. Call their disjoint differences from $U$ petals. Each petal $Q$ has size $v$. The union of any positive number of full pencil hyperplanes costs at most zero by submodularity, since each new intersection is $U$. In particular
$$h(Q\mid V\setminus Q)\ge-G.$$

Inside the affine space $Q$, partition into $q$ parallel affine hyperplanes $R$ of size $v/q$. Each is the intersection of $Q$ with an ambient hyperplane $L$ transverse to $U$. Within $L$ it is a petal one dimension lower, with flag $L\cap U<L\cap H<L$ for $Q=H\setminus U$. All such lower-dimensional last marginals $h(R\mid L\setminus R)$ have the same value $b$ by invariance. Add the $q$ pieces to $V\setminus Q$ in any order. Each past contains the corresponding $L\setminus R$, so diminishing returns gives
$$-G\le h(Q\mid V\setminus Q)\le q b.$$

Now inside $H$, the subsets $U\setminus W$ for hyperplanes $W$ of $U$ have size $v/q$ and cover $U$ evenly. Their last marginal within $H$ is also $b$. For vector dimension one take $W$ to have no projective points. The weighted sum of last marginals under an exact cover is at most the full marginal, by expanding each term in the same point order and applying diminishing returns. Consequently
$$h(U\mid H\setminus U)\ge (qu/v)b\ge-(u/v)G,\qquad h(Q)\le (u/v)G.$$

## 2. The cut and the constant

Take a union $A$ of $t$ petals. Subadditivity bounds $h(A)$ by $tuG/v$. The complement is a union of $q+1-t$ full hyperplanes and costs at most zero. Therefore $I(A)\le(1+tu/v)G$. A uniformly relabeled copy under the projective group separates each pair with probability $2tv(n-tv)/(n(n-1))$, since the group is transitive on ordered distinct pairs. Dividing by $\sigma$ gives $2t(1-tv/n)/q$. This proves the formula for $C_t$.

For fixed $q,t$, $C_t$ is at least its infinite-dimensional limit
$$L_t=\frac{2t(1-t(q-1)/q^2)}{q(1+t/(q-1))}.$$
Indeed with $a=(q-1)/q^2$, cross multiplication reduces this to
$$av(q-1+t)\le(1-ta)(q^2v-1).$$
For $q\ge3$ the left side is less than $2v$ and the right side at least $qv-1/q$. For $q=2$ substitution at $t=1,2$ suffices.

Put $x=\sqrt2-1$. For $q=2,3$ use $L_1=3/8$ and $L_2=10/27$ respectively. For $q\ge4$ round $qx$ randomly to either adjacent integer $t$ preserving its mean. Write $w$ for its variance, at most $1/4$. The expected numerator of $L_t$ minus $2x^2$ times its expected denominator is
$$\frac2q\left(x^2-\frac{q}{q-1}x^3-\frac{q-1}{q^2}w\right)>0,$$
since $x^2-4x^3/3>3/64$. At least one adjacent integer therefore gives $C_t\ge2x^2=6-4\sqrt2$. This is the best uniform constant from this formula alone, since the continuum limit $2z(1-z)/(1+z)$ for $t/q\to z$ is maximized at $x$.

## 3. Complement covers and orbit mixtures

The same bound applies to the spanning blocks $V\setminus H$. In fact [complement duality](cut-capacity.md) sends $h$ to $h^*(S)=h(V\setminus S)-h(V)$ and divides both $G$ and $\sigma$ by the same factor, preserving all cut informations. The argument needs no entropy realization for the dual.

For a linear-group invariant cover whose every block or its complement lies in some hyperplane, one gets at least $(6-4\sqrt2)\sigma_H\sigma M$, where $\sigma_H=v/k$. Indeed a nonspanning orbit has gap at least the hyperplane gap by averaging an exact subcover inside each hyperplane. Its own separation is at most one. Apply complement duality orbit by orbit when necessary. Under a mixture the separations add with the mixture weights because each orbit has constant directed separation. Empty and full blocks contribute zero gap and separation. Blocks spanning on both sides remain outside this argument.

## 4. Referee checks

In Claude's proof the initial marginal $p_{j,0}$ equals the preceding mean shell marginal by the chain rule. Random order and diminishing returns give (2). For the transverse count one must condition on a point in the current petal. A hyperplane through that point containing the core contains the entire petal, giving the stated excluded count. The order induced on the lower pencil is uniform because the original order was uniformly randomized, even when the linear group does not realize every permutation of its directions. The positive-part comparison in (3), the reverse-cover estimate in (4) and the coefficient bounds check out. The separation probability also follows directly by counting within-part pairs for sizes $k,v,\ldots,v$. The corollary holds with invariance under invertible linear maps. The present proof skips the shell comparisons altogether.

## 5. The same constant on arbitrary Steiner pair designs

Let every pair lie in exactly one block of size $r$, with $2\le r<n$. Write $\rho=(n-1)/(r-1)$ for the number of blocks through a point. Use all blocks at weight $1/\rho$. Subtract a multiple of cardinality so that the mean block cost is zero. Then $h(V)=-G$ and the mean singleton cost is nonnegative. Claude's [order lemma](pencil-cuts.md) gives
$$b=\operatorname{mean}_{p\in L}h(L\setminus p)\le G/(\rho-1).$$
Indeed the last column alone in that lemma gives $G\ge(\rho-1)(a/r-d)$ with mean block cost $a=0$ and mean last marginal $d=-b$.

Choose a uniform center $p$ and take the union of $t$ uniformly selected punctured blocks through it, $1\le t<\rho$. The expected cost on this side is at most $tb$. The other side is a union of $\rho-t$ full blocks, with mean cost at most zero by submodularity at their common point. Hence the mean information is at most $(1+t/(\rho-1))G$.

No design automorphisms are needed. A pair has its center at an endpoint with probability $2/n$, then separation probability $t/\rho$. For the $n-r$ centers off its block the two points lie on distinct pencil lines, giving separation probability $2t(\rho-t)/(\rho(\rho-1))$. The other centers never separate it. With $\sigma=(\rho-1)/\rho$ this gives
$$G\ge\frac{2t(1-t(r-1)/n)}{\rho-1+t}\sigma M\ge\frac{2t(1-t/\rho)}{\rho-1+t}\sigma M.$$
For $\rho\ge3$ round $\rho x$ to its adjacent integers with mean preserved. Expected numerator minus $2x^2$ times expected denominator of the last fraction is $2x^2-2\operatorname{Var}(t)/\rho>0$. For $\rho=2$ use $t=1$. Thus $6-4\sqrt2$ holds here too, including for complements by duality.

[Exact checks](../python/audit_projective_direct.py) enumerate all pencil cuts on selected designs and verify cost and separation for every permitted $t$. They supplement the proofs.

## 6. Higher-strength Steiner systems via links

Let $2\le s\le r<n$ and suppose every $s$-set lies in exactly one block of size $r$. Use the equal-weight exact cover. Put
$$u=s-1,\quad v=r-u,\quad \rho=(n-u)/v,\quad \sigma=(n-r)/(n-1).$$
The following candidate bound is uniform in block size and number of points for fixed strength:
$$\frac{G}{\sigma M}\ge\max_{1\le t<\rho}\frac{2t(1-tv/n)}{\rho-1+ut}
\ge\min\left\{\frac1s,\frac{2}{(1+\sqrt s)^2}\right\}$$
when $M>0$. In particular for strength three the constant is $2-\sqrt3$. All claims can also be read after multiplying by $\sigma M$.

**Conditional link.** Center by cardinality so the mean block cost is zero and $h(V)=-G$. For each $j\le s$ the number of blocks through a $j$-set is $\binom{n-j}{s-j}/\binom{r-j}{s-j}$ by counting extensions. Thus point and pair incidences give the stated separation. Also a uniform $j$-subset of a uniform block is uniform globally. The mean $h$ on such subsets is nonnegative by the exact cover inequality within each block.

Choose a uniform $(s-2)$-set $D$. On the remaining points, deleting $D$ from blocks containing it gives a pair design with block size $v+1$ and degree $\rho$. Use the normalized submodular function $h_D(A)=h(A\cup D)-h(D)$. Write $a_D$ for its mean block cost, $G_D$ for its gap, and $d_D$ for its mean last single-site marginal in a link block. The last column of Claude's order lemma gives
$$d_D\ge a_D/(v+1)-G_D/(\rho-1).$$
Write $z=\mathbb E h(D)\ge0$. Choosing a uniform link block and then a uniform point of that block gives a uniform original block-point flag by equal multiplicities. Its last marginal is unchanged by conditioning. Thus with $d$ the original mean last marginal,
$$\mathbb E d_D=d,\qquad \mathbb E a_D=-z,\qquad \mathbb E G_D=G-\frac{n-r}{v+1}z.$$
Since $n-r=(\rho-1)v$, averaging gives
$$d\ge-\frac{G}{\rho-1}+\frac{v-1}{v+1}z\ge-\frac{G}{\rho-1}.$$

**Cut.** A uniform $u$-set $U$ is contained in $\rho$ blocks. Removing it from these blocks partitions the remaining points into $\rho$ petals of size $v$. In a uniform incident pair $(U,L)$,
$$\mathbb E h(L\setminus U)\le-ud\le uG/(\rho-1).$$
Indeed adding $U$ back one point at a time costs at least the sum of the corresponding last marginals within $L$. Select $t$ uniformly random petals for one side. The complement is a union of full blocks meeting in $U$ and has mean cost at most zero. The mean information is therefore at most $(1+tu/(\rho-1))G$.

Every pair has the same separation probability. The number of cores avoiding both points and putting them in the same petal is the number of blocks through the pair times $\binom{r-2}u$, because each such core determines that block uniquely. Core membership probabilities are also constant. Counting crossing pairs now gives $2tv(n-tv)/(n(n-1))$, proving the first bound.

**Choice of size.** For $2\le\rho\le s$ use $t=1$ and $v/n<1/\rho$. The resulting lower bound is at least $1/s$ by $(\rho-2)(s-\rho)\ge0$. For $\rho>s$, set $x_s=1/(1+\sqrt s)$ and round $\rho x_s$ to its adjacent integers preserving its mean. Both are admissible. After replacing $v/n$ by $1/\rho$, the expected numerator minus $2x_s^2$ times the expected denominator is $2x_s^2-2\operatorname{Var}(t)/\rho\ge0$, since $(1+\sqrt s)^2\le4s$. Hence one integer suffices. Complement duality transfers the entire statement to the complementary blocks.
