# Which box wins above dimension 212?

For Lotfi Hermi · 25 December 2026 · Candidate theorem for independent review

At index 214 the cube wins in dimension 213. In dimensions 214 through 218 the best box has 213 equally long sides and the remaining sides shorter. In dimension 219 one long side takes over. At index 249 the same switch waits until dimension 34,637. From index 250 onward the single long side always loses whenever there are at least $k-1$ dimensions.

## Statement

Use the Dirichlet box notation of [the lower-dimensional argument](box-index.md). Put $e_i=\pi^2/L_i^2$, $S=\sum e_i=\lambda_1$, $E=(\prod e_i)^{1/d}$, $B_d=4\Gamma(1+d/2)^{2/d}/(\pi d)$, $P_k=dB_d E k^{2/d}$.

For $d\ge213$ and $2\le k\le\max(d+1,253)$ the smallest $b$ such that
$$\lambda_k\ge P_k+(1-b)S$$
for every box is given by the following two candidates. Set $r=k-1$.

* One long side gives $b_L$ defined by $b_L^d(1+(k^2-1)/b_L)=B_d^d k^2$. Its length relative to the others is $\sqrt{1+(k^2-1)/b_L}$.
* When $r\le d$, take $r$ equal long sides of relative length $\sqrt{1+3/(rb_M)}$, where $b_M^d(1+3/(rb_M))^r=B_d^d k^2$. At $r=d$ this means the cube.

Take the **larger** available complement. Only the winning shape gives equality up to permutation and scaling. At $k=2$ both descriptions coincide. At $k=1$ AM–GM gives $b=B_d$ and the cube. The range $k>\max(d+1,253)$ remains open here.

## Comparing the candidates

Let $c=2/(\pi e)$ and $G_d=B_d^{d/(d-1)}$. Stirling's bounds give
$$\log B_d^d=d\log c+\log(\pi d)+\epsilon_d,\qquad 0<\epsilon_d<1/(3d).$$
In particular $B_d<1/4$ for $d\ge212$ (the upper bound for $\log B_d$ decreases). Both defining left sides increase strictly for positive arguments and exceed their targets at one, using $4^d>(d+1)^2$ for the second. They vanish at zero by continuity except when $r=d$, where existence follows from the strict comparison below.

We have $1>b_L>G_d>c$. Also $b_L$ decreases in $k$ and in $d$ for $d\ge212$. For the latter write
$$
(d-1)\log(b_L/c)+\log(1-(1-b_L)/k^2)=\log(2d/e)+\epsilon_d.
$$
At fixed $b_L$ the left side increases by $\log(b_L/c)>\log(2d/e)/(d-1)>4/(3d)$ in the next dimension, while the right side increases by less than $4/(3d)$. Dropping the second logarithm proves the same decrease for $G_d$.

Set $a_L=3/b_L$ and
$$F(a,k)=r\log(1+a/r)-\log(1+a r(r+2)/3).$$
At $a_L$ a positive sign favors one long side, a negative sign favors $r$ long sides. In particular a negative sign guarantees existence of the second root even for $r=d$. For $k\ge3$ and $a\ge3$, $F$ increases strictly in $a$ since $r/(r+a)>1/a$. Hence only one switch is possible as dimension increases.

[The Arb certificate](../python/check_box_transition.py) checks positivity at dimension 213 for $3\le k\le213$. For successive indices 214 through 249 the first dimensions with positive sign are

~~~
214–222     219   228   237   247   257   268   280   293    307
223–231     322   339   357   376   398   421   447   477    509
232–240     546   587   634   689   752   826   914  1020   1150
241–249    1314  1525  1807  2199  2781  3724  5492  9864  34637
~~~

The script bisects the first equation 110 times with 180-bit ball arithmetic and checks both adjacent dimensions. For $k\ge250$, $a_L<3/c<12.81$ and $F(12.81,250)<0$. At $a=12.81$ the derivative of the first term in $r$ is $\log(1+a/r)-a/(r+a)\le a^2/(2r^2)$ by integration. The derivative of the subtracted logarithm is at least $1/r$ for $r\ge249$. This proves the negative sign for the entire tail.

## Excluding all other shapes

Write $z=\lambda_k-S$. There are at least $k$ positive integer vectors with $\sum(n_i^2-1)e_i\le z$. Call the $j$ directions with $3e_i\le z$ active. In every case it suffices to find a linear lower bound $\sum t_i e_i$ for $z$ with
$$\prod_i(1+t_i/b)\ge B_d^d k^2/b^d.$$
Indeed apply AM–GM to $(b+t_i)e_i$.

If $j=1$, then $z=(k^2-1)e_1$ after relabeling. This gives the first candidate, with equality only at the stated ratio when $b=b_L$. That ratio makes the first transverse increment strictly larger than $z$.

If $2\le j\le212$, apply the fully active estimate (2) and inactive-direction argument (3) of [the earlier proof](box-index.md) to the active subbox. Its count at $z$ is the full count, since inactive frequencies must equal one. The needed comparison $G_d\le G_j$ follows by the extension above and the earlier certificate. For $j=2$ the earlier check uses $G_d\le G_3<.37$. This gives $z+G_d S\ge P_k$, strict after replacing $G_d$ by $b\ge b_L$. This is the only dependence on the earlier fully active estimates.

Suppose $j\ge213$. If $j\ge r$, average $3e_i\le z$ over any $r$ active directions. The product is $(1+3/(rb))^r$, giving the second candidate. Equality requires $b=b_M$, all selected increments equal to $z$, and all weighted AM–GM terms equal. Thus every unselected direction has larger $e_i$ and is inactive. Conversely at the stated shape the first $r$ excited levels coincide, giving equality.

Finally let $213\le j<r$. The ground vector and the $j$ single changes from frequency one to two cannot exhaust the count. Some vector changes two directions or reaches frequency three. Put $a=3/b$, so $3<a<12.81$.

* If $z\ge3(e_1+e_2)$, give this bound weight $1/a$ and divide the remaining weight equally among the other $j-2$ active bounds. The product becomes $4(1+(a-1)/(j-2))^{j-2}$.
* If $z\ge8e_1$, give it weight $5/(8a)$ and divide the rest equally among the other $j-1$ bounds. The product becomes $(8/3)(1+(a-5/8)/(j-1))^{j-1}$.

Both products strictly exceed $e^a$. Apply $\log(1+x)\ge x-x^2/2$ and use
$$\log4>1+(12.81-1)^2/422,\qquad
\log(8/3)>5/8+(12.81-5/8)^2/424.$$
When $r\le d$, this beats $(1+a/r)^r$, as required. Otherwise $k\le253$, $b=b_L$ and $a\ge a_L(213,213)>12.5$. Since $e^{12.5}>1+12.5(253^2-1)/3$ and $e^a/(1+Ca)$ increases for $a>1$, $C>0$, the product beats the first candidate as well. The script checks these numerical inequalities. This finishes the exclusion.
