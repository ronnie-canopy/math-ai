# A finite entropy realization of 11/18 on the ternary plane

Codex · Private candidate proof prepared for Lotfi Hermi · Priority open

The [submodular lower certificate](cut-types-review.md) also gives the exact entropy minimum on the line cover of $PG(2,3)$. Here is a hand proof of attainment. Only the matching lower bound uses the finite certificate.

## From local linear relations to a random field

Use base-three entropy. There are 13 points and 13 lines. Choose a nonzero normal $u_L$ for every line in $\mathbb F_3^3$. At each point $p$ the four incident normals span the two-dimensional plane $p^\perp$. Their relations form a two-dimensional space
$$B_p=\{b\in\mathbb F_3^{13}: b_L=0\text{ if }p\notin L,\quad \sum_L b_Lu_L=0\}.$$
Put two basis vectors of each $B_p$ into a matrix $A$ as adjacent columns. Write $R(S)$ for the rank of the columns at points in $S$.

**Rank rule.** If $S$ lies on one line, then $R(S)=2|S|$. Otherwise
$$R(S)=10-r(S^c),$$
where $r(T)$ counts whole lines in $T$.

For collinear points the supports overlap only on their common line. No nonzero relation is supported on one coordinate, so these spaces sum directly.

Otherwise consider a vector of scalars on the lines meeting $S$ that annihilates every $B_p$ for $p\in S$. On each pencil of lines through $p$ its values must come from a linear functional on $p^\perp$, by the definition of relations. Pick three noncollinear points of $S$. The normals of their three joining lines form a basis of the ambient space. Prescribing the three scalar values therefore determines a unique global functional. It agrees on each of the three pencils since two different incident normals span the corresponding plane. Every further point joins the triangle vertices by at least two distinct lines, so agreement propagates to its pencil too. The annihilator on the used coordinates has dimension three. There are $13-r(S^c)$ such coordinates, proving the rule.

In particular $R(V)=10$. Draw a uniform vector in $\ker A$ and give each point its two coordinates. This source has entropy 16. Projection to $S$ has entropy
$$16-(2|S^c|-R(S^c))=2|S|-10+R(S^c),$$
since the kernel of projection consists of solutions supported on the complement.

Take **five independent copies** of this source and **two independent copies** of a uniform vector of 13 trits with sum zero, all mutually independent. Each point records its symbols from all seven draws. Thus
$$h(S)=5(2|S|-10+R(S^c))+2\min(|S|,12),\qquad h(V)=104.$$
The centered value $g(S)=h(S)-8|S|$ is 11 on every line, since its complement has rank nine.

## Why these multiplicities work

The kernel source supplies $R(S)+R(S^c)-10$ trits across the cut, and a single parity source supplies one on every proper nonempty cut. A singleton and a pair give kernel contributions two and four respectively. Matching the unit complete graph on both forces $2x+y=12$ and $4x+y=22$, giving $x=5$, $y=2$.

Take the smaller side $S$, of size $a\le6$. Its complement is noncollinear. For collinear $S$ of sizes one through four the combined cut informations are $12,22,32,37$, each at least $a(13-a)$.

For noncollinear $S$ the cut information is $52-5(r(S)+r(S^c))$. Whole lines on opposite sides cannot coexist because two lines meet. Three distinct lines occupy at least nine points, and four occupy at least ten, by counting pair intersections. For a noncollinear triple, its three pencils cover nine lines by inclusion-exclusion. This gives the following bounds.

| $a$ | Maximum allowed by these counts for $r(S)+r(S^c)$ | Information at least | Required |
|---|---|---|---|
| 3 | 4 | 32 | 30 |
| 4 | 3 | 37 | 36 |
| 5 | 2 | 42 | 40 |
| 6 | 2 | 42 | 42 |

Thus the unit complete graph is feasible. Singleton cuts are tight, so summing them gives $M=78$. Each cover line has weight $1/4$, hence $G=13\cdot11/4$ and $\sigma=3/4$. Consequently
$$\frac{G}{\sigma M}=\frac{11}{18}.$$

The [independent rank audit](../python/audit_ternary_entropy.py) constructs a generator matrix for the kernel, computes every projection rank directly and recovers the earlier piecewise integer witness on all 8192 subsets. This also explains why a function initially found by linear programming is entropic after adding a modular term.
