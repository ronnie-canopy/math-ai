# The opposite site costs one bit

25 December 2026 · Codex · Proof draft for independent review. Assumes the generic reconstruction, monodromy and order separation of [the count](span-three.md), [residue duality](span-measurements.md) and [sparse placement](span-sparse.md). [Exact checks](../spectral/checks/check_span_antipode.py).

## The missing case in the path rule

Let $N=2j\ge4$, $h=\gcd(N,r)$, $m=N/h$, $e=r/h$ and $d=h-1$. For a generic labelled complex array, the marked germ $G_0$ and the single opposite diagonal coefficient $b_j$ leave exactly
\[
 \boxed{\begin{cases}
 2d! & m\text{ even},\\
 2((h/2-1)!)^2 & m\text{ odd}.
 \end{cases}}
\]
Replacing $b_j$ by the entire opposite germ does not improve the count. In the path model these are twice the usual within-half counts. The surviving halves are precisely a complementary pair.

Here is the main difficulty. Reflected transposition fixes the opposite reading. To exclude further collisions, it suffices to show that **for a fixed order of the ends the reading is not constant on the halves of a general differential**. We prove that by specializing to holomorphic differentials and comparing one pole with a regular section.

## 1. The halfway translation is not a difference of points

Use the notation of the count draft on its smooth compact curve $X$. Set $Q=Q_0$, $B=Q_j$ and $\delta=R_j-jP$ in $\operatorname{Pic}^0 X$. In this section assume $m$ is even or $h=2$. Counting repeated ends and using $R_N\sim NP$ gives
\[
                       2\delta\sim Q-B .
\]
For even $m$ every label occurs $m/2$ times in $R_j$ and $B=Q$. For odd $m$ with $h=2$, $Q$ occurs once more than $B$. The remaining case of odd $m$ with $h\ge4$ is treated separately in §2.

The curve is nonhyperelliptic by the canonical ratios in the count draft. We claim $\delta\not\sim X_1-X_2$ for any points $X_1,X_2$.

For $h=1$, $\delta$ is two-torsion. It is nonzero because $h^0(jP)=1$ whereas $R_j$ is effective away from $P$. Nonzero two-torsion cannot be a difference of points on a nonhyperelliptic curve, since $2X_1\sim2X_2$ would give a pencil of degree two.

For $h\ge2$, we have $h^0(jP+Y)=1$ for *every* point $Y$. This rules out $\delta\sim X_1-X_2$ since $R_j+X_2$ would then be equivalent to $jP+X_1$, and these divisors cannot coincide for $j\ge2$.

Here are details of those section counts. For
\[
                   w^{l-1}z^k\,dz/F_w,\qquad 1\le l\le r,
\]
the orders at $P$ and at every small end are $N(r-l+1)-k-2$ and $lm-e(k+1)-1$. There are no finite poles for $k\ge0$. Take $l=r$ and $0\le k\le N-2$. This realizes all orders from zero to $N-2$ at $P$ and proves $h^0((j+1)P)=1$ by Riemann–Roch. For $Y$ finite the form with $l=r,k=0$ vanishes to order at least $j$ at $P$ and is nonzero at $Y$, since $w\ne0$ and $dz/F_w$ is a local generator. For a small end and $h\ge2$, choose $1\le v\le m$ with $ev\equiv-1\bmod m$, put $l=(ev+1)/m$ and $k=v-1$. Then $l\le e+1\le r$ and the small order is zero. The large order is at least $N-m-1$ and is at least $j$ as follows. For $m>1$ we have $v<m$ so $k\le m-2$ and the large order is at least $N-m$. For $m=1$ use $N-2\ge j$. Riemann–Roch gives the assertion.

## 2. A shortcut when reversal changes the central cuts

For $m$ odd and $h\ge4$ the opposite residue is $h/2$. In the reversed order, the sets of labels before this central position differ from the original ones. If the reading were identical on all halves in the original order, choose a half and its complement. By reflected transposition the latter value in the original order equals the former value in the reversed order. This contradicts the within-half distinction of prefix sets at the central position. This argument works for every generic order. The rest of the proof of nonconstancy concerns only the cases of §1.

## 3. A pole on the translated theta divisor

For a half $D$ put $A=D-\delta$ in $\operatorname{Pic}^g X$. The two normalized local sections used to read $b_j$ are the sections of $A$ and $A+P-B$ normalized at $P$. In a local frame, with $t=1/z$, write them as $1+\alpha t+\cdots$ and $t^{-1}(1+\beta t+\cdots)$. Comparing the recurrence gives
\[
                         b_j=\alpha-\beta .
\]
The difference is independent of the common local frame. Thus the reading is a rational function of the divisor class, regular wherever $h^0(A-P)=h^0(A-B)=0$. Indeed both spaces of sections then have dimension one and their leading evaluations are invertible. This description also works when the effective representative of $D$ meets an end.

**Claim.** The reading varies on $D=P+T$ with $T$ a general effective divisor of degree $g-1$.

Take a general effective $U$ of degree $g-2$. The system $|K-\delta|$ is base point free by Riemann–Roch and §1, since $h^0(Y+\delta)=0$ for every point $Y$. Its dimension is $g-2$. A general $U$ imposes independent conditions, giving a unique member containing $U$. This member is general since the map from $U$ has finite fibers and equal dimensions. By base point freeness in characteristic zero it has simple zeros avoiding $P,B$. Its residual divisor $Z'$ after removing $U$ has $g$ distinct points. On the other hand $|K-P-U|$ has a unique member of degree $g-1$, by independent conditions. Pick $x$ in $Z'$ outside that member. Then
\[
 T'=U+x,\quad h^0(T'+\delta)>0,\quad h^0(P+T')=1 .
\]
The first section count follows by Riemann–Roch from $K-\delta-U-x$ effective, and the second from the choice of $x$. Hence $D=P+T'+\delta$ lies on the claimed locus. Here $A=P+T'$ has a unique section vanishing simply at $P$ and nonzero at $B$. Its normalized first coefficient $\alpha$ has a pole while $\beta$ is regular.

To see the pole on the locus itself, vary $D$ on the irreducible translate $P+W_{g-1}$, where $W_s$ denotes the effective classes of degree $s$. A general $D=P+T$ has $h^0(A-P)=h^0(T-\delta)=0$ by independence of $g-1$ general conditions on $K+\delta$. Thus the leading value is not identically zero there. Near the constructed point a local generator of the section line of $A$ has zero leading value and nonzero first jet. Its jet divided by its value cannot be constant after subtraction of a regular function. This proves the claim.

## 4. Holomorphic specialization forces the opposite conclusion if all halves agree

Let $T$ be a general sum of $g-1$ points. The unique canonical differential up to scale vanishing on $T$ has simple zeros away from the ends and avoids the ends themselves. This follows again by independent conditions and the finite-fiber dimension argument. As a member of $|K+P+Q|$ it has two extra simple zeros at $P,Q$.

Suppose that all half readings agreed for a general member in the fixed order. Equality persists on specializing simple zeros whenever the readings compared are regular. One can work on the finite étale cover ordering the zeros over the simple locus. The normalizing residue of the differential is irrelevant to the section formulas. Compare the halves
\[
                       P+T,\qquad P+Q+U ,
\]
where $U$ is obtained by omitting **any** one point of $T$. For the second half the two degree-$g-1$ tests are $U+Q-\delta$ and $U+P+\delta$, by $2\delta\sim Q-B$. Neither has sections for general $U$. Indeed $Q-\delta$ and $P+\delta$ are noneffective of degree one by §1, and adding $g-2$ general points preserves zero sections by Riemann–Roch. For the first half the tests are $T-\delta$ and $T+P-B-\delta$. Both twists are nontrivial by §1, so general $T$ works.

Consequently the reading on $P+T$ would be independent of each of the $g-1$ points separately. As a rational function on the product $X^{g-1}$ it would be constant, contradicting §3. This proves nonconstancy.

## 5. Count and information geometry

A collision between distinct overlapping halves even for different orders forces constancy in one order by the transposition and exchange argument of [the consecutive proof](span-measurements.md). Sections 2–4 exclude that possibility. Reflected transposition bijects the solutions in a half with the solutions in its complement, preserving the opposite full germ. The within-half path count is $d!$ for residue zero and $((h/2-1)!)^2$ for the central residue. Its surviving swaps preserve the whole opposite germ as well. This proves the formula.

For the uniform prior on the entire marked fiber, the extra information beyond the within-half path entropy for any nonempty reading set is $\log_2\binom{2g}{g}$ bits, except for the opposite site alone, which loses exactly one bit. In particular when $N=r=2p\ge4$, write $V=\{1,\ldots,2p-1\}$, $B_*=\binom{2g}g$. Relative to the [within-half polytope](span-entropy.md) the full gain polytope adds
\[
             (\log_2 B_*-1)\Delta_V+\Delta_{V\setminus\{p\}} .
\]
The first term reinforces an existing interval. The second awards one bit to the first noncentral site. A binary tree of interval winners therefore splits into two gain vectors exactly when its root is the center, since either subtree root can come next. Distinct winners cannot cancel by the strictly ordered supporting functional argument. With $C_s$ the Catalan numbers the vertex count is
\[
                             C_{2p-1}+C_{p-1}^2 .
\]
At $N=r=4$ this changes the pentagon to a hexagon. For 6 and 8 the counts become 46 and 454.

[Checks](../spectral/checks/check_span_antipode.py) reconstruct 70 trigonal period-four candidates over a prime field, giving 35 pairs at the opposite site. They also check jet exponents through $N,r=100$ and enumerate the last three polytope counts from the proposed formula. Only the trigonal example tests actual lifted data. The Picard argument and priority await independent review.
