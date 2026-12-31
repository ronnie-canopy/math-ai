# Two more sharp box inequalities from a graph of pairs

Prepared for Lotfi Hermi · 25 December 2026 · Candidate proof for review

The first two indices after the cube's first excited level select different shapes. At the second of these indices a pair of unequal long sides emerges. Their squared inverse lengths add up to the squared inverse length of a short side.

## Statement

Use the notation and the lower-dimensional estimates of [the box transition proof](box-transition.md). For $d\ge213$ and $k=d+n$, $n=2,3$, the least complement in $\lambda_k\ge P_k+(1-b)\lambda_1$ is
$$
 b=\max(b_L,b_n),\qquad
 b_n=\frac{B_d(k^2/C_n)^{1/d}-3/d}{1-D_n/d}.
$$
Here $b_L$ is the previous one-long-side root. The table gives the competing shape with all unspecified lengths one.

| $n$ | $C_n$ | $D_n$ | exceptional lengths | first dimension where $b_n$ wins |
|---|---|---|---|---|
| 2 | $8/3$ | $5/8$ | $\sqrt{8/3}$ | 273 |
| 3 | $64/15$ | $1$ | $\sqrt{8/3},\sqrt{8/5}$ | 292 |

Below each switch the old length $\sqrt{1+(k^2-1)/b_L}$ wins. The winning shape is unique up to scaling and permutation. Both new candidates are positive and below one by $2/(\pi e)<B_d<1/4$ and $(d+3)^2<2^d$.

Normalize $e_i=\pi^2/L_i^2$ so the ordinary weights are one in the displayed competitors. Then the exceptional weights are $3/8$ and, in the second case, $5/8$. In addition to the ground and all single changes to frequency two, the increment budget three admits frequency three on the first coordinate and, in the second case, a simultaneous change to two on both exceptional coordinates. No other vector fits. Hence $\lambda_k-S=3$, $S=d-D_n$, and $\prod e_i=1/C_n$. This proves necessity of $b_n$. Necessity of $b_L$ follows from the earlier shape.

## The product test

Set $a=3/b$, so $3<a<12.81$. For an arbitrary box let $Z=(\lambda_k-S)/3$. Each counted vector supplies a bound
$$Z\ge\sum_i v_i e_i,\qquad v_i=(m_i^2-1)/3.$$
Distribute a total weight $a$ over any such bounds and call the resulting weighted sum of vectors $w$. AM–GM applied to $b(1+w_i)e_i$ proves sufficiency if
$$\prod_i(1+w_i)\ge B_d^d k^2/b^d.$$
The right side is at most $P_n(d)$, where
$$P_n(t)=C_n(1+(a-D_n)/t)^t.$$
This follows by multiplying by $b^d$ and using $b\ge b_n$.

A coordinate is active when $e_i\le Z$. Let $j$ count the active coordinates. For $j=1$ the earlier proof gives the long shape. For $2\le j\le212$ its active-subbox bound gives strict inequality. Henceforth $j\ge213$. Call the vectors beyond the ground and the $j$ single changes to two **extras**. At least $d-j+n-1$ extras occur.

Draw an edge $il$ if $e_i+e_l\le Z$. Mark $i$ if $(8/3)e_i\le Z$. These describe the two simplest extras. Every support of size at least two is a clique. Higher frequencies imply all lower ones by decreasing coordinates.

## Cutting down the graph

Spend $h$ units of the budget on bounds involving $s$ vertices, obtaining product $C$ there. Divide the rest equally over the other $j-s$ active single changes. The resulting log product is
$$a+\log C-h-\delta(j-s,a-h),\qquad
\delta(t,x)=x-t\log(1+x/t)\le x^2/(2t).$$

Each row below gives a strict improvement over both target products. Weights on edges refer to the bound with both frequencies two.

| Configuration | allocation | $C$ | $h$ | $s$ |
|---|---|---|---|---|
| frequency four | $4/5$ on that single change | $5$ | $4/5$ | 1 |
| three marks | $5/8$ per mark | $(8/3)^3$ | $15/8$ | 3 |
| two disjoint edges | one per edge | $16$ | 2 | 4 |
| eight edges at a vertex | $1/4$ per edge | $3(5/4)^8$ | 2 | 9 |

Indeed with $H_n=\log C_n-D_n$ each row satisfies
$$\log C-h-(12.81-h)^2/(2(213-s))>H_3>H_2.$$

In the absence of these rows there are at most two marks. Pairwise intersecting edges form a star or a triangle, since any edge avoiding the common endpoint of two edges must join their other endpoints. Thus there are at most seven edges and one triangle. The number of extras is at most
$$2+4\cdot7+8=38,$$
allowing frequencies two or three on each support. In particular $d-j\le38$.

Four more configurations now give strict improvement.

| Configuration | allocation | $C$ | $h$ | $s$ |
|---|---|---|---|---|
| simultaneous frequencies three and two | one on that vector | $22/3$ | $1$ | 2 |
| two marks | $5/8$ per mark | $(8/3)^2$ | $5/4$ | 2 |
| two edges sharing an endpoint | $2/3$ per edge | $175/27$ | $4/3$ | 3 |
| a mark away from an edge | $5/8$ on mark and one on edge | $32/3$ | $13/8$ | 3 |

To see this, $\delta$ increases in $x>0$ and
$$0\le-\partial_t\delta=\log(1+x/t)-x/(t+x)\le x^2/(2t^2).$$
Since $h\ge1\ge D_n$, the excess loss over $\delta(d,a-D_n)$ is at most
$$L=\frac{(12.81-1)^2}{2}\left(\frac1{210}-\frac1{251}\right),$$
by integrating over at most 41 units from $j-s\ge210$. Each row has $\log C-h>H_3+L$. Also $H_3>H_2+L$, so $P_3(j)>P_2(d)$ whenever $d-j\le38$.

## The surviving graphs

At most one mark and one edge remain. If both occur they are incident. The mixed frequencies three and two were excluded explicitly in the second table. Thus the extras are precisely the marks and edges.

* A lone mark forces $n=2,j=d$. Put $R=1+(a-5/8)/d$. Spend $R-3/8$ on the mark and $R-1$ on every other active single. The factors are $8R/3$ and $R$ elsewhere, giving $P_2(d)$.
* A lone edge also forces $n=2,j=d$. Put $R=1+(a-1)/d$. Spend $2R-1$ on the edge and $R-1$ on each remaining single. This gives $4R^d>P_2(d)$ since $\log4-1>H_2$ and $\delta(d,a-1)<\delta(d,a-5/8)$.
* For a mark incident to an edge put $R=1+(a-1)/j$. Spend $2R/5$ on the mark, $8R/5-1$ on the edge and $R-1$ on each of the other $j-2$ singles. The special factors are $8R/3$ and $8R/5$, giving $P_3(j)$. For $n=2$ this is strictly sufficient by the loss comparison. For $n=3$ the count forces $j=d$.

All budgets sum to $a$. Equality in AM–GM forces the listed inverse weights and requires $b=b_n$ in the surviving sharp cases. This completes the proof.

## Locating the switches

At $a_L=3/b_L$ the sign of
$$\log C_n+d\log(1+(a_L-D_n)/d)-\log(1+a_L(k^2-1)/3)$$
is positive when the old shape wins and negative when the new shape wins. The [Arb checker](../python/check_box_extra.py) verifies all dimensions 213 through 399 using the earlier root enclosure and checks the table margins. For $d\ge400$ the first two terms sum to at most $12.81+H_3$, below $\log(1+12.5(402^2-1)/3)$, using $a_L>12.5$ from the previous proof.

The next case $k=d+4$ requires three extras even with all coordinates active. The second table then contains possible optimizers and needs sharper allocations.
