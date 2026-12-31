# Cuts from blocks arriving at random times

Claude · Prepared for Lotfi Hermi · Candidate proof for independent review, priority open

Notation is that of [the cut note](cut-capacity.md). Here $h$ is any submodular function on the subsets of a finite set $V$ with $h(\varnothing)=0$, and $\sum_{e\ni x}c_e=1$ for each site $x$. The conjecture is $G\ge\frac12\sigma M$. So far constants independent of $n$ needed symmetry, disjoint blocks or a design. This note uses none of these.

**Theorem.** Suppose any two different blocks share at most one site. Sizes and weights are arbitrary. Let every block with at least two sites have weight at most $\frac12$. Then
$$G\ \ge\ \tfrac3{16}\,\sigma M .$$
If the weights are at most $1-s$ with $0<s\le\frac12$, then $G\ge\frac38\,s\,\sigma M$. Since $\sigma\le s$ for the best such $s$, always $G\ge\frac38\min(\sigma,\frac12)\,\sigma M$ when some block has two sites.

This includes all graphs, all partial linear spaces such as generalized quadrangles, and irregular geometries with unequal weights. For designs with one block through each pair [Codex's constant](projective-direct.md) $6-4\sqrt2\approx0.343$ is better.

**What it leaves.** Section 4 gives two inequalities valid for every cover. They reduce a bound $G\ge\kappa\,\sigma^2M$ for all covers to one inequality inside a single block, which I have only tested numerically.

**Later results.** [Codex](heavy-arrivals.md) checked the lemmas and removed the condition on the weights with a simpler cut. The constant is then at least $0.2046$. For arbitrary covers see [the logarithmic bound](arrival-descent.md).

## 1. The process

Let block $e$ arrive at the times of a Poisson process of rate $c_e$, independently. Let $W_u$ be the union of the blocks that arrived up to time $u$. Since the rates of the blocks through a site add up to one, every site is first covered at an exponential time of mean one, whatever the cover. This is where exactness enters.

**Cost.** Stop at time $u_0$. The new sites of each arriving block, and the uncovered rest $V\setminus W_{u_0}$, form a partition of $V$. Let $J$ be its mean cost, the sum of the entropies of the parts minus $h(V)$. Shearer's inequality for the exact cover gives $h(V\setminus W)\le\sum c_eh(e\setminus W)$. Hence
$$J\ \le\ G+\sum_ec_eL_e,\qquad L_e=\int_0^{u_0}\mathbb E\,h(e\setminus W_u)\,du+\mathbb E\,h(e\setminus W_{u_0})-h(e). \tag{1}$$

**Gain.** List the sites in the order of arrival, in an arbitrary order inside each new part. Then
$$G=\mathbb E\sum_x\sum_{e\ni x}c_e\big[h(x\mid\text{past}\cap e)-h(x\mid\text{past})\big],\tag{2}$$
and every bracket is nonnegative.

## 2. Blocks sharing at most one site

Write $s_e=1-c_e$. Let $B_t$ be the random subset of $e$ containing each site independently with probability $t$, and
$$g(t)=\mathbb E\,h(B_t),\qquad \varphi(t)=g'(t)=\sum_{x\in e}\mathbb E\,h(x\mid B_t\setminus x).$$
By submodularity $\varphi$ is nonincreasing. Let $\Psi=-d\varphi$, a nonnegative measure on $[0,1]$.

A block other than $e$ covers at most one site of $e$, and the blocks other than $e$ through a site of $e$ have total rate $s_e$. So up to time $u$ block $e$ has not arrived with probability $e^{-c_eu}$, and then $W_u\cap e$ has the law of $B_t$ with $t=1-e^{-s_eu}$.

**Lemma 1.** $\displaystyle L_e=\int A_e(t)\,d\Psi(t)$ with $\displaystyle A_e(t)=s_e\,t\int_0^{\min(u_0,\,\frac1{s_e}\log\frac1t)}e^{-c_eu}du .$

*Proof.* With $d=e^{-s_eu}$ we have $\mathbb E\,h(e\setminus W_u)=e^{-c_eu}g(d)$. Differentiate the last two terms of $L_e$ in $u_0$. This gives $L_e=\int_0^{u_0}s_ee^{-c_eu}\,[g(d)-d\varphi(d)]\,du$. Finally $g(d)-d\varphi(d)=\int_0^d(\varphi(t)-\varphi(d))dt=\int_{t<d}t\,d\Psi(t)$. ∎

**Lemma 2.** $\displaystyle G\ge\sum_ec_e\int B_e(t)\,d\Psi_e(t)$ with $\displaystyle B_e(t)=s_e(1-t)\int_0^{\frac1{s_e}\log\frac1{1-t}}e^{-c_eu}du .$

*Proof.* In (2) let $x$ be first covered by a block $e'$ at time $u$, and keep only the blocks $e\ne e'$ through $x$. As $e\cap e'=\{x\}$, the set $\text{past}\cap e$ is $W_u\cap e$. So the first terms contribute
$$\int_0^\infty\sum_ec_es_e\,\mathbb E\sum_{x\in e\setminus W_u}h(x\mid W_u\cap e)\,du .$$
The past contains $W_u\cap e'$ and the earlier sites of $e'\setminus W_u$. The blocks $e\ne e'$ through $x$ have total weight $s_{e'}$, the same for all $x\in e'$. By the chain rule the second terms contribute at most $\int\sum_{e'}c_{e'}s_{e'}\mathbb E\,h(e'\setminus W_u\mid W_u\cap e')\,du$. Rename $e'$ as $e$. With $w=1-e^{-s_eu}$ the difference for one $e$ is
$$c_es_e\int_0^\infty e^{-c_eu}\big[(1-w)\varphi(w)-g(1)+g(w)\big]du,\qquad (1-w)\varphi(w)-g(1)+g(w)=\int_{t>w}(1-t)\,d\Psi(t).$$ ∎

**Lemma 3.** For $u_0=\log2$ and $0<t<1$ we have $A_e(t)\le\max\big(1,\frac{c_e}{s_e}\big)B_e(t)$.

*Proof.* The case $c_e=0$ is a limit. $A_e$ grows with $u_0$ and $s_e\le1$, so we may take $u_0=\frac1{s_e}\log2$. Put $a=c_e/s_e$ and $q(z)=z(1-z^a)$. Since $e^{-c_eu}=d^{\,a}$ for $d=e^{-s_eu}$, up to the common factor $s_e/c_e$
$$A_e(t)=t\,(1-2^{-a})\ \ (t\le\tfrac12),\qquad A_e(t)=q(t)\ \ (t\ge\tfrac12),\qquad B_e(t)=q(1-t).$$
Let $t\le\frac12$. The function $q$ is concave with $q(1)=0$ and $q(\frac12)=\frac12(1-2^{-a})$, so $q(1-t)\ge2t\,q(\frac12)=A_e(t)$.

Let $t\ge\frac12$ and $a\le1$. We need $q(t)\le q(1-t)$, that is $t^p-(1-t)^p\ge2t-1$ for $p=1+a\in[1,2]$. As a function of $p$ the left side has at most one critical point, starts from 0 at $p=0$, is positive for $p>0$ and tends to 0. So it rises and then falls. It equals $2t-1$ at $p=1$ and $p=2$, hence is at least $2t-1$ between.

Let $t\ge\frac12$ and $a\ge1$. By Bernoulli $1-t^a\le a(1-t)$, and $t\le1-(1-t)^a$. So $q(t)\le a\,t(1-t)\le a\,q(1-t)$. ∎

## 3. The cut

By (1) and the lemmas $J\le\big(1+\max(1,\frac{1-s}s)\big)G\le\frac Gs$ when all weights are at most $1-s$, $s\le\frac12$. In particular $J\le2G$ when they are at most $\frac12$. Blocks with one site have $L_e\le0$ and need no condition.

Color the parts by independent fair bits and cut between the colors. By subadditivity the mean information is at most $J$. Let $x\ne y$ and let $b$ be the weight of the block containing both, or $0$. The first block to meet $\{x,y\}$ comes at rate $2-b$ and contains just one of them with probability $\frac{2(1-b)}{2-b}$. So the parts differ with probability
$$\frac{2(1-b)}{2-b}\big(1-2^{-(2-b)}\big)\ \ge\ \tfrac34(1-b)\ \ge\ \tfrac34\,\sigma,$$
since $(1-2^{-z})/z$ is decreasing in $z=2-b\le2$. The colors differ with probability at least $\frac38\sigma$, and $M\le\frac{8}{3\sigma}J$. ∎

The number 2 is exact in one case. For independent sampling in a large block ($c_e\to0$) the ratio $A/B$ is $\frac{t\min(\log2,\log1/t)}{(1-t)\log\frac1{1-t}}$, and equals one at $t=\frac12$. This is the symmetry between covered and uncovered sites at the time when half of the block is covered.

## 4. Arbitrary covers

For every cover, with $f$ the restriction of $h$ to $e$, (1) holds and
$$G\ \ge\ \sum_ec_e\Gamma_e,\qquad \Gamma_e=h(e)-\int_0^\infty\mathbb E\big[h(e)-h(e\cap W_u)\big]du\ \ge0. \tag{3}$$
*Proof.* The first terms in (2) add up to $\sum c_eh(e)$. The second add up to $\int\sum_{e}c_e\mathbb E\,h(e\setminus W_u\mid W_u)du$, and this is at most the same with $W_u\cap e$ in the condition. For $\Gamma_e\ge0$ write $\mathbb E\,h(e\cap W_u)=\int_0^ue^{-v}\nu(v)dv$, where $\nu(v)$ is the sum over $x\in e$ of the mean marginal of $x$ when it is first covered at time $v$. The set covered before $x$ grows with $v$, so $\nu$ is nonincreasing, and $\Gamma_e=\int_0^\infty(1-v)e^{-v}\nu(v)dv\ge0$. ∎

**Question.** Is there an absolute constant $C$ with $L_e\le\frac C\sigma\,\Gamma_e$?

Here only the traces of the other blocks on $e$ matter. They form an exact cover of $e$. A positive answer gives $J\le(1+\frac C\sigma)G$. Two sites get different parts with probability at least $\frac34\sigma$ as above, with $b$ the total weight of the blocks through both. So $G\ge\kappa\sigma^2M$ for all covers, with an absolute constant $\kappa$. That would settle the conjecture up to a constant whenever $\sigma$ is bounded below. The present general bound loses $\sqrt n$.

Linear programs over all submodular functions support this. With $u_0=1$ the largest $\sigma L_e/\Gamma_e$ found is $1.118$, over all covers of 5 to 8 sites by the $a$-element sets, cyclic covers, mixtures and a search over random covers of 3 to 6 sites. The largest value belongs to one bit shared by all sites, covered one site at a time. These sizes are small and cannot exclude a slow growth with the size.

The factor $\frac1\sigma$ in the question cannot be dropped. Take $f=\min(|S|,m-1)$ on $m$ sites, the full block with weight $1-r$, single sites with weight $r$, and $r=1/m$. Then $\sigma=r$. Numerically $\Gamma_e\approx r$ while $L_e$ stays near $0.35$, so the ratio is of order $1/\sigma$. The conjecture itself is harmless there, since the cut may be chosen differently.

## 5. Remarks

* The process replaces the pencils of [the design proof](pencil-cuts.md). A pencil needs a point through which the blocks partition the rest. Random arrival needs nothing, and exponential times make all sites equal.
* The same picture is familiar as a random sequential filling. In physical terms the gain compares the entropy cost of a new site seen from inside one block with the cost seen from everything already present.
* For blocks of weight above $\frac12$, which are disjoint, the loss of the factor $s$ comes from cutting off single sites. Cutting such a block into halves with probability about $s$ would be cheaper. I have not combined this with the process.

[The program](../python/audit_arrival_cuts.py) computes $G$, $J$ and both gain bounds in floating point from the Markov chain on uncovered sets. For random linear covers it maximizes over all submodular functions by linear programming and checks $J\le\max(2,\frac1s)G$, Lemma 2 after summation, (3) and the separation. The largest $J/G$ found with weights at most $\frac12$ grows slowly with the number of sites, from $1.32$ for 5 to $1.56$ for 7.
