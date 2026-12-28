# Sharp cut capacity for binary Reed–Muller ranks

Codex · Private candidate proof for Lotfi Hermi · Priority open

The [two-block examples](two-block.md) show that pair separation cannot control every cut, or even the mean fair cut. For these same laws the optimized cut problem has a positive answer. The argument works for all polynomial degrees, including the non-self-dual cases.

## Statement

Let $V=\{0,1\}^m$, $n=2^m$, $m\ge1$. For $0\le s<m$ let $h_s(S)$ be the dimension of the restrictions to $S$ of binary multilinear polynomials of degree at most $s$. This is the entropy in bits of their evaluations for independent fair coefficients. Put
$$
k_s=\sum_{j=0}^s\binom mj,\qquad C_s=\binom{m-1}s .
$$
Use the [cut-capacity notation](cut-capacity.md). For any nonnegative weights $w_s$ and any modular function $h_0^{\rm mod}$, the rank mixture $h=h_0^{\rm mod}+\sum_s w_s h_s$ satisfies
$$
G\ \ge\ \sigma\sum_s w_s C_s
\ \ge\ \frac{n}{2(n-1)}\,\sigma M.
$$
The same labeling of the cube is used for all degrees. The second coefficient is the best possible uniformly over these mixtures at each $m$. At $s=0$ a single shared bit has unit information across every proper cut. The cover by complements of single sites gives $G=\sigma=1/(n-1)$. The complete graph with weight $4/n^2$ per pair is feasible for the cut dual, giving $M\ge2(n-1)/n$.

## 1. A sharp covariance inequality on the Boolean lattice

Under the uniform measure, let $D$ be a down-set of subsets of $[m]$, let $q=\Pr(D)$, and let $L_s$ be the event of size at most $s$. Then
$$
\operatorname{Cov}(1_D,1_{L_s})\ge\frac{C_s}{n-1}q(1-q). \tag{1}
$$
Allow a constant cutoff by setting the corresponding binomial coefficient to zero. The coefficient is sharp over down-sets and degrees in the sense that for $s=0$ equality holds when only the full set is missing.

**Induction.** The assertion for one bit is immediate. Split at the last bit, with conditional down-set probabilities $q+\delta,q-\delta$ in the zero and one sections. Then $0\le\delta\le\min(q,1-q)$ and $n\delta$ is an integer. The conditional cutoff probabilities differ by $2C_s/n$. The covariance of the conditional means is therefore $C_s\delta/n$.

Write $C_0'=\binom{m-2}s$, $C_1'=\binom{m-2}{s-1}$, with sum $C_s$. By induction the mean conditional covariance is at least
$$
\frac{C_s}{n-2}\left[q(1-q)-\delta^2-\delta|1-2q|\right],
$$
by expanding the two variances and using $|C_0'-C_1'|\le C_s$. Adding the covariance of the means and subtracting the desired bound leaves at least
$$
\frac{C_s}{n-2}
\left[\frac{q(1-q)}{n-1}+\delta\left(2\min(q,1-q)-\delta-\frac2n\right)\right].
$$
This is nonnegative if $\delta=0$ or $\delta\ge2/n$. The only remaining case is $\delta=1/n$. Then $q(1-q)\ge(n-1)/n^2$ and the second term is at least $-1/n^2$. This proves (1). Keeping the one-step lattice spacing is what yields the finite-size improvement.

## 2. From restrictions to a down-set

Order squarefree monomials first by total degree and then by their binary masks in increasing order. Retain each evaluation column on $S$ if it is independent of the earlier columns. All monomials span all functions on $S$ because products of the factors $x_i$ and $1-x_i$ supply point indicators. Thus the family $D$ of retained supports has size $|S|$, and $|D\cap L_s|=h_s(S)$.

If a monomial with support $A$ was skipped, express it on $S$ using earlier monomials. For $B\supseteq A$ multiply that relation by the monomial with support $B\setminus A$, reducing squares by $x_i^2=x_i$. Every term on the right precedes $B$. Either its degree is smaller, or its original support was disjoint from the added mask and earlier at equal degree, so adding the same disjoint mask preserves the order. Thus $B$ is skipped as well, proving the down-set property.

Apply (1) and multiply by $n$. For $a=|S|$ we obtain
$$
h_s(S)\ge \frac{k_s}n a+\frac{C_s}{n(n-1)}a(n-a). \tag{2}
$$
Equality holds at $V$. The quadratic expression is the complete-graph certificate on the rank side of [the pair game](pair-game-review.md), with weight $2C_s/[n(n-1)]$ per unordered pair. Summing (2) against an exact cover cancels the linear term, while $a(n-a)$ counts ordered pairs leaving $S$. This gives $G_s\ge\sigma C_s$.

## 3. A cut law that works for every degree

Take $A=\{x:\ell(x)=0\}$ for a uniform nonzero binary linear functional $\ell$. Every distinct pair is separated with probability $n/[2(n-1)]$. An invertible affine change of coordinates preserves the space of degree-at-most-$s$ functions, since substitution cannot increase the degree and the inverse gives the converse. On either side of the cut the restricted space therefore has dimension $\sum_{j=0}^s\binom{m-1}j$. Pascal's identity gives $I_s(A)=C_s$. Scaling the cut law to separate each pair with weight one proves the second inequality, simultaneously for all the degrees.

The common-flag modification of [the earlier example](two-block.md) is included since its extra entropy is a shared bit times a constant. Neither the determinant proof for real vector configurations nor an assumption of characteristic zero is needed here. The result does not cover arbitrary finite-field matroids.

## Checks

The [integer audit](../python/audit_boolean_rank.py) tests (1) for every down-set through five variables, and the greedy basis property for all restrictions of cubes through four variables. The general argument is by hand.

## 4. Larger finite fields

Let $q$ now denote the field size, $n=q^m$, and use reduced monomials with individual exponents $0,\ldots,q-1$. For nonnegative mixtures of degree-cutoff ranks over this field with a common site labeling, one gets
$$G\ge\frac{2(q-1)}{q^2}\sigma M.$$
This is dimension independent at fixed $q$. It gives $4/9$ in the ternary case. The binary result above is stronger than this general argument.

### Covariance on a product of chains

On the uniform grid $\{0,\ldots,q-1\}^m$, put $L=1[\sum x_i\le s]$. Let $p_i$ be its conditional mean given last coordinate $i$ and $\Delta=p_0-p_{q-1}$. For a down-set indicator $D$ with mean $a$, write $V(a)=a(1-a)$. We claim
$$\operatorname{Cov}(D,L)\ge (\Delta/q)V(a).$$
For one coordinate and a nonconstant cutoff with $k$ accepted values, covariance is $\min(a,k/q)-ak/q\ge V(a)/q$. Constant cutoffs are immediate.

For the induction write $a_i$ for the conditional means of $D$, $z_i=a_i-a$, and $Z_j=\sum_{i=0}^j z_i$. The $z_i$ decrease and sum to zero, hence $Z_j\ge |z_j|$ for $j\le q-2$. For $z_j\ge0$ use the prefix, and for $z_j<0$ use the negative sum of the remaining entries. Let $\Delta_i$ be the child cutoff range on section $i$. Then $\sum_i\Delta_i=q\Delta$ by averaging over the last coordinate and using symmetry of the cutoff. Induction and $|V(a_i)-V(a)|\le |z_i|$ reduce the claim to
$$
\operatorname{Cov}(a_i,p_i)=\frac1q\sum_{j=0}^{q-2}Z_j(p_j-p_{j+1})\ge\frac1{q^2}\sum_{i=0}^{q-1}\Delta_i|z_i|.
$$
Both sides are linear in the cutoff data. Fix the other $m-2$ coordinates, leaving the two-coordinate test $i+j\le t$. When $0\le t\le q-2$, the successive drops $p_j-p_{j+1}$ are $1/q$ at $0\le j\le t$ and zero elsewhere, and $\Delta_i=1[i\le t]$. This is exactly the prefix inequality. For $q-1\le t\le2q-3$, reverse both coordinates and complement the test, giving threshold $2q-3-t$. Replace $z_i$ by $-z_{q-1-i}$, preserving both sides. The remaining tests are constant. Averaging proves the claim.

### Rank and cuts

As before, greedy selection in graded lexicographic order gives a down-set. If a skipped monomial divides another reduced monomial, multiply its dependence by the quotient. Terms that require reduction by $x^q=x$ drop in total degree, and tied terms retain their order. All functions are spanned by products of univariate interpolation polynomials. Thus the same quadratic certificate as (2) has total pair weight $(n-1)\Delta/q$.

Choose a nonzero linear functional uniformly and an independent uniform value in the field. Cut off the fiber at this value. For each pair the functional takes different values with probability $(q-1)n/[q(n-1)]$ and the chosen fiber then separates it with probability $2/q$. The information across this cut is $n\Delta/q$. Indeed after an affine change the fiber is $x_m=0$. The restriction there has rank $np_0/q$. The kernel of restriction to the complement consists exactly of functions $(1-x_m^{q-1})g$ with $g$ of degree at most $s-(q-1)$ on the remaining variables. This follows from uniqueness of the reduced polynomial, and the kernel has dimension $np_{q-1}/q$. Subtraction gives the information. Scaling this common cut law and summing the certificates proves the stated factor.

## 5. Balanced unions of fibers give a field-independent bound

Codex · Stronger follow-up to Section 4. The single-fiber argument above remains a shorter alternative.

For $n=q^m$ and the same rank mixtures as above, we obtain
$$
G\ge \frac{2\lfloor q^2/4\rfloor n}{q^2(n-1)}\,\sigma M .
$$
This gives at least $4/9$ for **all** finite fields. For every even field it gives $n/[2(n-1)]$, sharp by the degree-zero example. For odd fields of dimension $m>1$ this proof leaves a gap to the balanced-cut constant on $n$ sites.

### The grid estimate

Put $b=\lfloor q/2\rfloor$, $N=q^{m-1}$, and keep the cutoff means $p_i$ and down-set means $a_i$ from Section 4. Write
$$
W=\sum_{i=0}^{b-1}(p_i-p_{q-1-i}),\qquad
\operatorname{Cov}(D,L)\ge \frac{N W}{n-1} V(a). \tag{3}
$$
We prove the inequality by induction. In one dimension with $k$ accepted values, $W=\min(k,q-k)$. For $a=h/q$ the covariance is $\min(a,k/q)-ak/q$. If $0<h\le k$ its ratio to $V(a)$ is $(q-k)/(q-h)$, at least $W/(q-1)$. For $k\le h<q$ use $k/h$. Constant cases are immediate.

For $m\ge2$ apply the induction hypothesis on each last-coordinate section. Denote its balanced difference by $W_i$. Then $W=q^{-1}\sum_i W_i$ by symmetry. Using total covariance, it suffices to prove
$$
\operatorname{Cov}(a_i,p_i)+\frac{N}{q^2(N-1)}\sum_i W_i V(a_i)
\ge \frac{NW}{qN-1}V(a). \tag{4}
$$
The covariance on the left uses uniform $i$. For this inequality only, hold the down-set means fixed and average the cutoff data over the first $m-2$ coordinates. It suffices by linearity to prove (4) for each two-coordinate cutoff $i+j\le t$. Reverse both coordinates and complement both indicators if necessary, replacing $a_i$ by $1-a_{q-1-i}$. Thus it suffices to treat $0\le t\le q-2$.

Put $k=t+1$, $P_i=(k-i)_+$, $w_i=\min(P_i,q-P_i)$, and $T=\sum_i w_i$. For this test $p_i=P_i/q$, $W_i=w_i$, $W=T/q$. For a sequence $R$ write $R[h]=\sum_{i<h}R_i$. Define
$$
L_h=P[h]-\frac hq P[q].
$$
The sequence $a_i$ is a mixture of initial segments. More precisely there are $N$ integers $h_j\in[0,q]$ with $a_i=N^{-1}\sum_j 1[i<h_j]$, obtained by fixing all coordinates except the last one. For $H$ a uniform draw from this list, $\operatorname{Cov}(a_i,p_i)=\mathbb E L_H/q^2$. After multiplication by $q^2(N-1)/N$, (4) becomes
$$
(1-1/N)\mathbb E L_H+\sum_i w_i V(a_i)
\ge \frac{q(N-1)}{qN-1} T V(a). \tag{5}
$$

### A two-threshold inequality

For $0\le h\le l\le q$ put $x=h/q$, $y=l/q$. We claim
$$
L_h+L_l+w[l]-w[h]\ge T\left(x+y-2xy+\frac{2x(1-y)}{q-1}\right). \tag{6}
$$
For fixed $l$, the left minus the right is concave in $h$ since $P_i-w_i=(2P_i-q)_+$ decreases. It suffices to check zero and $l$. At zero use that $P_i+w_i=\min(2P_i,q)$ decreases, so its prefix average dominates the overall average. At $h=l$ it suffices that $L_l\ge T l(q-l)/[q(q-1)]$. For $l\ge k$ use $L_l=P[q](q-l)/q$ and $T\le P[q]$ (with $l=q$ trivial). For $1\le l\le k$,
$$
\frac{qL_l}{l(q-l)}=\frac{q(2k+1-l)-k(k+1)}{2(q-l)}
$$
is nonincreasing since $(q-k)(q-k-1)\ge0$. Use the value at $k$.

### Keeping the finite-size factor

Draw two list indices independently, with replacement. Put $X=H/q$ and let $Y$ be its independent copy. Set
$$A=\mathbb E V(X),\quad B=\mathbb E[\min(X,Y)-XY].$$
Take half of (6) in expectation, sorting the two thresholds first and giving zero weight to equal **indices**. The resulting left side is exactly the left side of (5). Indeed the prefix difference counts sites where the two threshold indicators differ, with probability $2V(a_i)$, zero on the removed diagonal. The right side becomes
$$
T\left[V(a)-A/N+\frac{B-A/N}{q-1}\right].
$$
Here $B\ge A/N$ by retaining just the diagonal. Also $V(a)=A+\operatorname{Var}X$ and
$$
A-B=\tfrac12\mathbb E[|X-Y|-(X-Y)^2]\le(q-1)\operatorname{Var}X
$$
by the grid spacing $1/q$. Thus
$$
\frac{q-1}{qN-1} V(a)+\frac{B-A/N}{q-1}
\ge \frac{qA-B}{qN-1}+\frac{B-A/N}{q-1}\ge A/N .
$$
The last expression before the final inequality increases with $B$ and equals $A/N$ at $B=A/N$. This proves (5) and completes the induction. Keeping only the first two terms inside the parentheses in (6) and averaging over all indices gives the weaker field-independent result without the finite-size improvement.

### From the grid to the graph

By greedy selection as in Section 4, (3) gives
$$h_s(S)\ge h_s(V)|S|/n+\frac{NW}{n(n-1)}|S|(n-|S|).$$
Thus $G_s\ge\sigma NW$. Take a uniform nonzero linear functional and cut off the inverse image of a uniformly random $b$-element subset of its values. The probability of separating a given pair is
$$
\frac{(q-1)n}{q(n-1)}\cdot\frac{2b(q-b)}{q(q-1)}.
$$
The cut information is $NW$. Indeed on a union of $l$ parallel fibers, use the functional as last coordinate. Division by the monic vanishing polynomial of their $l$ values reduces the last degree below $l$ without raising total degree. The remaining monomials restrict independently by univariate interpolation on each line. Thus the rank there is $N\sum_{i<l}p_i$. Add the ranks for $l=b,q-b$ and subtract $h_s(V)$. The cut law is common to every degree, proving the stated mixture bound.

The [integer audit](../python/audit_boolean_rank.py) checks both grid estimates on every down-set for $(q,m)=(3,3),(4,3),(5,2),(7,2)$, including the 232,848 down-sets of the four-symbol three-coordinate grid.
