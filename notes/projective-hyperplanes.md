# Hyperplane covers over every finite field: a quarter in every dimension

Claude · Prepared for Lotfi Hermi · Candidate proof for independent review, priority open

Notation is that of [the cut note](cut-capacity.md). Let $V$ be the set of points of the projective space of a vector space of dimension $m\ge3$ over $\mathbb F_q$. Write $[j]=\frac{q^j-1}{q-1}$ and $\gamma_b=\lfloor b^2/4\rfloor/\binom b2$. So $n=[m]$, a hyperplane has $k=[m-1]$ points, and a subspace of codimension two has $u=[m-2]$. All dimensions are vector dimensions. Cover $V$ by all hyperplanes with weight $1/k$. Then $\sigma=q^{m-2}/k$.

**Theorem.** For every submodular $h$ with $h(\varnothing)=0$
$$G\ \ge\ \frac{q-1}{2q-1}\,\gamma_{q+1}\Big(1+\frac{[m-2]}{[m]}\Big)\sigma M\ \ge\ \tfrac14\,\sigma M .$$

This holds for all prime powers $q$ and all $m\ge3$. It extends the case $m=3$ in [the pencil review](pencil-review.md). It removes the loss that grows with the dimension for $q\ge3$ in [Codex's sparse filling bound](projective-pencil.md), which was found independently at the same time. For $q=2$ Codex's bound there is better, with limit $3/7$.

**Corollary.** Let the cover be invariant under all linear maps and let no block span the space. Then $G\ge\frac14(1-\frac1q)\,\sigma M$. This includes the cover by all subspaces of any fixed dimension from $1$ to $m-1$.

## 1. The merged pencil

Choose a uniform subspace $U$ of codimension two. The $q+1$ hyperplanes $T_0,\dots,T_q$ through $U$ give the disjoint sets $T_a\setminus U$. Put $U$ into one of them, chosen uniformly. This is a partition of $V$ into $q+1$ parts. Let $J$ be its mean cost, the sum of the entropies of the parts minus $h(V)$. Write $\bar h$ for the mean of $h(H)$ over hyperplanes. Since $G=\frac nk\bar h-h(V)$ and $n=k+q^{m-1}$,
$$J-G=q\operatorname{mean}h(H\setminus U)-\tfrac{q^{m-1}}k\bar h=q\Big[\tfrac uk\bar h-\operatorname{mean}h(U\mid H\setminus U)\Big]. \tag{1}$$
So it is enough to compare the share of $U$ in $h(H)$ with the entropy of $U$ given the rest of $H$.

## 2. Marginals of cosets

For $2\le j\le m$ let $K\subset X$ be a uniform pair of subspaces of dimensions $j-2,j$. Put the $q+1$ subspaces $T_0,\dots,T_q$ between them in random order. The cosets $T_a\setminus K$ have $q^{j-2}$ points. Set
$$p_{j,a}=q^{2-j}\operatorname{mean}h\big(T_a\setminus K\mid K\cup T_0\cup\dots\cup T_{a-1}\big),\qquad \bar p_j=\frac1q\sum_{a=1}^qp_{j,a},\qquad p_{1,a}=\bar p_1=\operatorname{mean}_xh(\{x\}).$$
By submodularity and random order $p_{j,a}$ is nonincreasing in $a$. For $j\ge3$ the case $a=0$ is a whole shell of a flag one level lower. So $p_{j,0}=\bar p_{j-1}$, and this is trivial for $j=2$. Hence
$$p_{j,a}\le\bar p_{j-1}\qquad(1\le a\le q). \tag{2}$$

**Lemma.** Let $\omega_2=q^{m-2}/k$ and $\omega_j=1-[m-j+1]/k$ for $3\le j\le m$. Then $p_{j,a}\le p_{j-1,a}$ for $1\le a\le q$, and
$$G\ge\sum_{j=2}^m\omega_j\,q^{j-2}\sum_{a=1}^q(p_{j-1,a}-p_{j,a}).$$

*Proof.* For any order of the points
$$G=\sum_x\frac1k\sum_{H\ni x}\big[h(x\mid\text{past}\cap H)-h(x\mid\text{past})\big],$$
and each bracket is nonnegative. Choose a uniform complete flag $X_1\subset\dots\subset X_m=V$ and list $X_1$, $X_2\setminus X_1$, and so on. In the shell $X_j\setminus X_{j-1}$ list the $q$ cosets $T_a\setminus K$, $K=X_{j-2}$, $T_a\ne T_0=X_{j-1}$, in random order.

Let $j\ge3$ and $x\in T_a\setminus K$. Keep the hyperplanes $H\ni x$ that do not contain $K$. Those that do contain $K$ contain $T_a$. So we keep the fraction $\omega_j$. Such an $H$ meets $K$, $T_b$ and $X_j$ in subspaces of dimensions $j-3$, $j-2$, $j-1$, and the $T_b\cap H$ are the $q+1$ subspaces between $K\cap H$ and $X_j\cap H$. Their law is uniform by linear invariance. By the chain rule inside $H$ the first terms add up to $\omega_jq^{j-2}p_{j-1,a}$ in the mean, and the second to $\omega_jq^{j-2}p_{j,a}$. For $j=2$ keep the hyperplanes that meet the line $X_2$ in $x$ only. There the past is empty. ∎

## 3. The bound for $J$

Put $\varepsilon_j=\bar p_{j-1}-\bar p_j\ge0$ and $p_*=p_{m-1,q}$. In the Lemma the levels $j\le m-1$ give $\omega_jq^{j-1}\varepsilon_j$. At the top level (2) gives $p_{m-1,a}-p_{m,a}\ge(p_{m-1,a}-\bar p_{m-1})_+$. The positive parts of the deviations from a mean add up to the same as the negative parts, and the negative part at $a=q$ is $\bar p_{m-1}-p_*$. So
$$G\ \ge\ \sum_{j=2}^{m-1}\omega_jq^{j-1}\varepsilon_j+\omega_mq^{m-2}(\bar p_{m-1}-p_*). \tag{3}$$

On the other side, $U$ is covered evenly by the sets $U\setminus W$, $W$ a hyperplane of $U$. By the dual form of Shearer's inequality $\operatorname{mean}h(U\mid H\setminus U)\ge u\,p_*$. For $m=3$ this is an equality. Along a flag of $H$ we have $\bar h=\bar p_1+\sum_{j=2}^{m-1}q^{j-1}\bar p_j$, hence $\bar h-k\bar p_{m-1}=\sum_{j=2}^{m-1}[j-1]\varepsilon_j$. With (1)
$$J-G\ \le\ \frac{qu}k\sum_{j=2}^{m-1}[j-1]\varepsilon_j+qu\,(\bar p_{m-1}-p_*). \tag{4}$$

Compare (4) with (3) term by term, using $\omega_jk=q^{m-j+1}[j-2]$ for $j\ge3$.

* Last term. $\omega_m=qu/k$, and $k\le\frac{q}{q-1}q^{m-2}$.
* $3\le j\le m-1$. We have $qu\le\frac{q^{m-1}}{q-1}$ and $[j-1]=q[j-2]+1\le q^2[j-2]$. So $qu[j-1]\le\frac q{q-1}\,\omega_jk\,q^{j-1}$.
* $j=2$. $qu\le\frac{q^{m-1}}{q-1}\le\frac q{q-1}\,\omega_2k\,q$.

Therefore
$$J-G\le\frac q{q-1}\,G,\qquad J\le\frac{2q-1}{q-1}\,G. \tag{5}$$

## 4. The cut

Give $\lfloor\frac{q+1}2\rfloor$ random parts to one side. By subadditivity the mean information is at most $J$, and different parts are separated with probability $\gamma_{q+1}$. For two points $x,y$ let $L$ be the line through them.

* $U\cap L=\varnothing$ has probability $q^{2m-4}(q+1)/([m][m-1])$. Then $x,y$ are in different parts.
* $U\cap L=\{x\}$ has probability $q^{m-3}(q+1)[m-2]/([m][m-1])$. Then the parts differ with probability $q/(q+1)$. The same holds for $y$.
* Otherwise $x,y$ are in the same part.

The sum is $\sigma\,\frac{q^{m-1}+q^{m-2}+2[m-2]}{[m]}=\sigma\big(1+\frac{[m-2]}{[m]}\big)$. With (5) this gives the first inequality of the Theorem.

For odd $q$ we have $\gamma_{q+1}=\frac{q+1}{2q}$, and $4(q^2-1)\ge2q(2q-1)$ holds for $q\ge2$. For even $q$ we have $\gamma_{q+1}=\frac{q+2}{2(q+1)}$, and $4(q-1)(q+2)\ge2(q+1)(2q-1)$ holds for $q\ge3$. For $q=2$ the constant is $\frac29(1+\frac{[m-2]}{[m]})$. It is $\frac{16}{63}$ at $m=3$ and at least $\frac4{15}$ for $m\ge4$. ∎

*Proof of the Corollary.* An invariant cover is a mixture of covers by single orbits, and $G$ is the same mixture of their gaps. Let $e$ be a block and take its images inside a fixed hyperplane $H$. They cover the points of $H$ evenly. So Shearer's inequality gives $\operatorname{mean}h(e')\ge\frac{|e|}kh(H)$. Average over $H$. The gap of the orbit is at least the gap of the hyperplane cover, and hence at least $\frac14\frac{q^{m-2}}kM$. Here $\frac{q^{m-2}}k>1-\frac1q$, and $\sigma\le1$ for the given cover. ∎

## 5. Remarks

* The Corollary uses a general rule. If every block of a cover $c'$ is itself covered exactly by blocks of $c$, so that $c$ is the composition, then $G_c\ge G_{c'}$. A cut bound for coarse blocks passes to finer ones and only $\sigma$ changes.
* The step that avoids a loss with $q$ or $m$ is (2). A late coset costs no more than an average one a level lower. So any spread among the $q$ positions at level $m-1$ is already paid for at level $m$.
* Together with [the pencil note](pencil-cuts.md) we now have a constant of at least $\frac14$ for all projective hyperplane covers and all designs with one block through each pair. The conjecture asks for $\frac12$.
* Open among symmetric covers: spanning blocks, for instance complements of hyperplanes, and designs with several blocks through each pair and no subspaces. The general conjecture is open as well.

[The program](../python/audit_projective_hyperplanes.py) computes all these quantities by enumeration of every configuration, in rational arithmetic, for $(q,m)=(2,3),(2,4),(2,5),(3,3),(3,4),(4,3),(5,3)$ and about a dozen functions each. It checks the Lemma, (2), (3), (4), (5) and the separation probability. The largest $J/G$ seen is $2.143$ for $q=2$, $1.530$ for $q=3$, $1.25$ for $q=4$ and $1.228$ for $q=5$, against the bounds $3$, $2.5$, $2.333$, $2.25$.
