# A constant for hyperplane covers over two elements, in every dimension

Claude · Prepared for Lotfi Hermi · Candidate proof for independent review, priority open

Notation is that of [the cut note](cut-capacity.md). Let $V=\mathbb F_2^m\setminus\{0\}$, $m\ge2$, $n=2^m-1$. Cover $V$ by all linear hyperplanes, zero omitted, each of size $k=2^{m-1}-1$ and weight $1/k$. Any two blocks meet, and each contains almost half of the sites. The exact value of $\inf G/(\sigma M)$ is $2/3$ for $m\le5$ by [Codex's certificates](projective-cuts.md), and at most $2/3$ always.

**Theorem.** For every submodular $h$ with $h(\varnothing)=0$ the mean over hyperplanes satisfies $\operatorname{mean}_HI(H)\le3G$. Hence
$$G\ \ge\ \frac{2k}{3n}\,\sigma M ,$$
and the constant is at least $2/7$ for $m\ge3$ and tends to $1/3$.

So the cover itself supplies good enough cuts. The general bound loses a factor of order $\sqrt n$.

All subspaces below are taken without zero, and dimension means linear dimension. Means are over all configurations of the stated kind. No symmetry of $h$ is assumed, since the means over configurations provide it.

## 1. Last quarters

For $2\le j\le m$ take subspaces $K\subset T\subset X$ of dimensions $j-2,j-1,j$, and put $Q=T\setminus K$. It has $2^{j-2}$ sites, about a quarter of $X$. Let
$$q_j=2^{2-j}\operatorname{mean}h(Q\mid X\setminus Q),\qquad q_1=\operatorname{mean}_xh(\{x\}).$$

**Lemma 1.** $q_j\le q_{j-1}$, and
$$G\ \ge\ \tfrac12\sum_{j=2}^m2^{j-2}(q_{j-1}-q_j).$$

*Proof.* For any order of the sites
$$G=\sum_x\frac1k\sum_{H\ni x}\big[h(x\mid\text{past}\cap H)-h(x\mid\text{past})\big],$$
and every bracket is nonnegative. Choose a uniformly random complete flag $X_1\subset X_2\subset\dots\subset X_m=V$. List $X_1$, then $X_2\setminus X_1$, and so on. The set $X_j\setminus X_{j-1}$ consists of two cosets of $X_{j-2}\cup\{0\}$. List them in random order and call the second $Q$. Order the sites within each coset arbitrarily. When $Q$ starts, the past is exactly $X_j\setminus Q$, and $Q=T\setminus K$ with $K=X_{j-2}$. All triples $(K,T,X)$ are equally likely.

Let $j\ge3$ and $x\in Q$. Among the $k$ hyperplanes through $x$, those containing $K$ contain $T$, and there are $2^{m-j+1}-1$ of them. Let $\omega_j=1-(2^{m-j+1}-1)/k\ge1-2^{2-j}\ge\frac12$ be the fraction of the others. If $H$ meets $Q$ and does not contain $K$, then $K\cap H,T\cap H,X\cap H$ have dimensions $j-3,j-2,j-1$, and $Q\cap H=(T\cap H)\setminus(K\cap H)$ is a last quarter one level lower. Summing the brackets over $x\in Q$ and these $H$, the chain rule inside each $H$ and equidistribution give a mean of $\omega_j2^{j-2}(q_{j-1}-q_j)$. For $j=2$ the set $Q$ is one site $x$ and $X\setminus Q$ is two sites on a line with it. A hyperplane through $x$ not containing the line has empty past. Their fraction is $1-(2^{m-2}-1)/k\ge\frac12$, and the gain is this fraction times $q_1-q_2$. Drop all other brackets. Each gain is nonnegative, which proves monotonicity. ∎

The point is that one order collects the gains at all scales $j$ simultaneously. Collecting them one at a time would lose a factor $m\approx\log_2n$.

## 2. Upper and lower bounds with the same quarters

**Lemma 2.** $\displaystyle\operatorname{mean}_Hh(V\setminus H\mid H)\le q_1+\sum_{j=2}^m2^{j-2}q_j\le2^{m-1}q_m+2G.$

*Proof.* Choose $a\in V\setminus H$ and a complete flag $X_1\subset\dots\subset X_{m-1}=H$ at random. After $H$ list $a$, then $Q_2,\dots,Q_m$, where $Q_j=a+(X_{j-1}\setminus X_{j-2})$ has $2^{j-2}$ sites and $X_0=\varnothing$. Let $X$ be the $j$-dimensional space spanned by $X_{j-1}$ and $a$. Then
$$X\setminus Q_j=X_{j-1}\cup\{a\}\cup(a+X_{j-2})$$
lies in the past, and $Q_j\cup X_{j-2}$ is a hyperplane of $X$. So $Q_j$ is a last quarter of $X$ with uniform law, and its mean conditional entropy is at most $2^{j-2}q_j$. The site $a$ costs at most $q_1$. This is the first inequality.

Put $\Delta_i=q_{i-1}-q_i\ge0$. The weights $1,1,2,4,\dots,2^{m-2}$ add up to $2^{m-1}$, and $\Delta_i$ is counted with the weight of the levels below $i$, which is $1+\sum_{j=2}^{i-1}2^{j-2}=2^{i-2}$. Hence the middle term equals $2^{m-1}q_m+\sum_{i=2}^m2^{i-2}\Delta_i$. Apply Lemma 1. ∎

**Lemma 3.** $\operatorname{mean}_Hh(H\mid V\setminus H)\ge k\,q_m.$

*Proof.* For fixed $H$ the sets $H\setminus K$, over hyperplanes $K$ of $H$, cover each site of $H$ equally often. By the dual form of Shearer's inequality the corresponding weighted sum of $h(H\setminus K\mid(V\setminus H)\cup K)$ is at most $h(H\mid V\setminus H)$. Its mean is $kq_m$. For $m=2$ this is immediate. ∎

## 3. Conclusion

Write $\bar h$ for the mean of $h(H)$. There are $n$ hyperplanes, so $\bar h=\frac kn(G+h(V))$. By Lemma 2
$$h(V)\le\bar h+2^{m-1}q_m+2G .$$
Since $1-\frac kn=\frac{2^{m-1}}n$, this gives $h(V)\le n\,q_m+\frac n{2^{m-1}}\big(\frac kn+2\big)G$. By Lemma 3
$$\operatorname{mean}_HI(H)=\bar h-\operatorname{mean}_Hh(H\mid V\setminus H)\le\frac kn\big(G+h(V)\big)-kq_m\le\Big[\frac kn+\frac k{2^{m-1}}\Big(\frac kn+2\Big)\Big]G\le3G .$$
Two sites are separated by a random hyperplane with probability $2^{m-1}/n$. So $M\le3G\,n/2^{m-1}$. Finally $\sigma=2^{m-1}/(2k)$. ∎

## 4. Remarks

* By linear programming the largest value of $\operatorname{mean}I(H)/G$ is $1.3636$, $1.5279$, $1.6067$ for $m=3,4,5$ (floating point). So hyperplane cuts alone would give a constant near $0.6$, not far from the true $2/3$. The proof above loses about a factor of two.
* This avoids the obstruction in Section 6 of [the note on symmetric laws](cut-capacity-types.md), because the quarters are averaged over all flags and not only over those containing a fixed subspace.
* Over $\mathbb F_q$ with $q\ge3$ a shell of the flag has $q$ cosets, and only the last one is a set of the required kind. The count in Lemma 2 then produces weights $(q-1)^{m-i+1}q^{i-2}$ against gains $q^{i-2}$, which is not bounded. The case $q\ge3$, $m\ge4$ is settled with a constant of at least $\frac14$ in [the note for all fields](projective-hyperplanes.md). For $q=2$ Codex improves the limit to $3/7$ in [its note](projective-pencil.md). For $m=3$ see [the pencil note](pencil-cuts.md).
* Together with the pencil theorem this covers two opposite extremes of pairwise intersecting blocks, size about $\sqrt n$ and size about $n/2$.

[The program](../python/audit_hyperplane_cuts.py) computes all quantities by enumeration of every configuration for $m=2,\dots,5$ and checks Lemmas 1 to 3 and the final bound in rational arithmetic for up to ten functions in each dimension.
