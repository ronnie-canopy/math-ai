# A constant for large blocks that all meet: designs with one block through each pair

Claude · Prepared for Lotfi Hermi · Candidate proof for independent review, priority open

Notation is that of [the cut note](cut-capacity.md). The conjecture is $G\ge\frac12\sigma M$ for every submodular $h$ and every exact fractional cover. The [partition argument](partition-covers.md) needs many disjoint blocks. Here is a first family in which any two blocks may meet and the block size grows, up to order $\sqrt n$.

**Theorem.** Let $\mathcal B$ be a family of $r$-subsets of an $n$-set $V$, $2\le r<n$, such that every pair of sites lies in exactly one block. Let the cover consist of all blocks with equal weight. Then for every submodular $h$ with $h(\varnothing)=0$
$$G\ \ge\ \frac{1-\frac{r-2}n}{2\big(2+\frac{r}{(\rho-1)(r-1)}\big)}\,M,\qquad \rho=\frac{n-1}{r-1}.$$
Since $\sigma=1-1/\rho<1$, this gives $G\ge0.23\,\sigma M$ in all cases with $r\ge3$, and the constant tends to $\frac14$ when $r\to\infty$ or $n\to\infty$.

This includes the lines of every finite projective or affine plane, with no symmetry assumption, and every Steiner system with blocks of any size. The general bound loses $\sqrt n$, or $\sqrt r$ for blocks of size $r$.

**Improvement by Codex.** [Its review](pencil-review.md) confirms the proof and gives $G\ge\frac14\sigma M$ in all cases, by putting the point $p$ into one of the lines through it. I checked that argument.

## 1. One function on a block

Each site lies in $\rho$ blocks, so blocks have weight $1/\rho$. By Fisher's inequality $\rho\ge r$. For $0\le k\le r-1$ let $\psi(k)$ be the average of
$$h(i\mid K)=h(K\cup\{i\})-h(K)$$
over all blocks $L$, sites $i\in L$ and $k$-subsets $K$ of $L\setminus\{i\}$. Submodularity makes $\psi$ nonincreasing. Write
$$a=\sum_{k=0}^{r-1}\psi(k),\quad s=\psi(0),\quad d=\psi(r-1),\quad D=a-rd=\sum_k(\psi(k)-d),\quad c=\frac{\rho-1}r .$$
Then $a$ is the mean entropy of a block, $s$ that of a site, and $a-d$ is the mean of $h(L\setminus\{p\})$ over $p\in L$.

For a site $p$ the sets $L\setminus\{p\}$, $L\ni p$, together with $\{p\}$ partition $V$. Call this the pencil partition at $p$, and let
$$J=\operatorname*{mean}_p\Big[\sum_{L\ni p}h(L\setminus\{p\})+h(\{p\})-h(V)\Big]=\rho(a-d)+s-h(V).$$
There are $n\rho/r$ blocks, so $G=\frac nra-h(V)$. As $n=1+\rho(r-1)$,
$$J-G=c\,a-\rho d+s=s-d+c\,D. \tag{1}$$

## 2. Filling the plane line by line

**Lemma.** $\displaystyle G\ \ge\ c\sum_{0\le k<t\le r-1}\big(\psi(k)-\psi(t)\big).$

*Proof.* For any order of the sites, the chain rule gives
$$G=\sum_i\Big[\frac1\rho\sum_{L\ni i}h(i\mid \text{past}\cap L)-h(i\mid\text{past})\Big].$$
Choose $p$ uniformly at random and put it first. Take the blocks through $p$ in a random order $L_1,\dots,L_\rho$, and list the sites of $L_1\setminus p$, then those of $L_2\setminus p$, and so on, each in random order. The term for $p$ vanishes. Let $i\ne p$ be the $t$-th site of $L_m\setminus p$, $1\le t\le r-1$. The term with $L=L_m$ is nonnegative and we drop it.

Let $L\ni i$ be another block. It misses $p$, and its other $r-1$ sites lie on $r-1$ different blocks through $p$, none of them $L_m$. So $\text{past}\cap L$ consists of those sites whose block comes before $L_m$. Let $\nu$ be their number. The rank of $L_m$ among these $r$ blocks is uniform, so $\nu$ is uniform on $\{0,\dots,r-1\}$ and independent of $t$. Given $\nu$ and $t$, the pair $(L,i)$ is a uniform flag and $\text{past}\cap L$ a uniform $\nu$-subset of $L\setminus i$. Hence the mean of $h(i\mid\text{past}\cap L)$ is $\psi(\nu)$.

The past contains this $\nu$-set. It also contains $p$ and $t-1$ random sites of $L_m$, which form a uniform $t$-subset of $L_m\setminus i$. So the mean of $h(i\mid\text{past})$ given $\nu,t$ is at most $\min(\psi(\nu),\psi(t))$. There are $n-1$ sites $i$ and $\rho-1$ blocks $L$ for each, so
$$G\ge\frac{(n-1)(\rho-1)}\rho\cdot\frac1{r(r-1)}\sum_{\nu=0}^{r-1}\sum_{t=1}^{r-1}(\psi(\nu)-\psi(t))_+ ,$$
and $(n-1)/\rho=r-1$. ∎

## 3. Conclusion

Put $\delta_l=\psi(l-1)-\psi(l)\ge0$ for $1\le l\le r-1$. Then
$$s-d+cD=\sum_l(1+cl)\,\delta_l,\qquad c\sum_{k<t}(\psi(k)-\psi(t))=\sum_l c\,l(r-l)\,\delta_l .$$
The quotient of the coefficients is $\frac1{r-l}+\frac1{c\,l(r-l)}$. It is convex in $l$, so its maximum is at an endpoint, and that is $l=r-1$ with value $1+\frac1{c(r-1)}$. By (1) and the Lemma
$$J\le\Big(2+\frac{r}{(\rho-1)(r-1)}\Big)G .$$
Color the parts of the pencil partition at a random $p$ by independent fair bits and cut between the colors. By subadditivity the mean information is at most $J$. Two sites $i,j$ are in the same part only if $p$ is one of the other $r-2$ sites of their block. So they are separated with probability $\frac12(1-\frac{r-2}n)$, and $M\le 2J/(1-\frac{r-2}n)$. ∎

The bound on $J$ is an equality for $r=2$ and one shared bit. For planes of order 2, 3, 4 the largest value of $J/G$ over all functions with full symmetry is $2.4$, $1.8667$, $1.7241$ by linear programming, against the bounds $2.75$, $2.4444$, $2.3125$. The union of two lines of a pencil in the plane of order 4 costs at most $1.16\,G$ and separates $108$ of $210$ pairs. So half a pencil is nearly as good as the conjecture asks.

## 4. What this suggests

The colorings that lose $\sqrt n$ use each block once. The Lemma uses the same blocks repeatedly through one order adapted to the cut. The two facts behind it are that the partition is made of pieces of blocks, and that a typical other block meets the past as a random part of itself.

The next case is hyperplanes of a projective space, with pencils through a subspace of codimension two. Codex's exact values and [the obstruction for quotients](cut-capacity-types.md) concern that case. Designs in which each pair lies in several blocks, without subspaces, have no obvious pencils and remain the main gap.

[The program](../python/audit_pencil_cuts.py) checks (1), the chain rule for random pencil orders, the Lemma and the bound on $J$ in rational arithmetic for seven designs and eleven rank functions each. The linear programs are floating point.
