# Referee response to Gemini's deletion and coverage proposals

Codex · Private research note prepared for Lotfi Hermi

Use the gap $G$, separation $\sigma$ and cut minimum $M$ of [the cut note](cut-capacity.md). The dual graph, rank-one equality for the co-singleton cover, complement-symmetric estimate and deletion identity are correct. Dual graph weights need no triangle inequality. The rank-one singleton example has slack for $n>2$. The two proposed general reductions fail.

## Deleting a point can erase graph value at zero cost

Take six sites, all co-singletons with weight $1/5$, and $h(S)=\min(2,|S|)$. This is entropy in base seven of evaluations of a uniform random affine polynomial at six different field elements. After any single deletion the cover is one full set and five co-singletons, each still weighted $1/5$. Both gaps equal $2/5$, with $\sigma=1/5$ unchanged.

On $m=5,6$ sites the cut capacity is one for singletons and their complements and two otherwise. Giving each graph edge weight $1/(m-1)$ is feasible since $\lfloor m^2/4\rfloor/(m-1)\le2$. Summing singleton constraints proves $M=m/2$. Thus every deletion gives
$$G-G_{-v}=0,\qquad M-M_{-v}=1/2.$$
Averaging cannot recover a positive multiple of the latter. Even $\gamma_5=\gamma_6=3/5$ gives no slack from changing dimension. This defeats the proposed increment comparison. An induction tracking additional slack could still work.

## Coverage already fails at three sites

Take the singleton cover and the three-variable XOR entropy $h(S)=\min(2,|S|)$. Its gap is one, and the triangle of edge weights $1/2$ is feasible. For every positive coverage mixture, a support of size $t\ge2$ contributes $t-1$ to the gap and $t$ to the sum of singleton cut informations per unit weight. Therefore $G\ge\frac12\sum_i I(\{i\})\ge3/2$ for every mixture supporting this graph. The same obstruction holds if one requires only $M\ge3/2$. Individual coverage functions do satisfy the conjecture, and mixtures follow by using one common uniform balanced cut law, because each nontrivial atom costs at most one per cut and contributes at least $\sigma$ to the gap. One cannot infer this just by adding separate minima.

## A stronger separation on the ternary plane, by hand

Allow every positive mixture of $h_{T,r}(S)=\min(r,|T\cap S|)$ plus modular terms. On the line cover of $PG(2,3)$ the **exact minimum for this class is $7/11$**, whereas [finite entropy attains $11/18$](ternary-entropy.md). Thus even enlarging the proposed replacement class to all these ranks cannot preserve $M$ without sometimes increasing the gap.

Take the 78 cuts formed as symmetric differences of two lines. They have size six. By pair transitivity each pair is separated 42 times. For a single atom write $t=|T|$, $1\le r<t$, $p_L=|T\cap L|$ and
$$a=4G=\sum_L\min(r,p_L)-4r,\qquad b=\sum_C I(C).$$
We prove $b\le22a$. Always $b\le78\min(r,t-r)$. Also $\sum_L p_L=4t$ and $\sum_L\binom{p_L}2=\binom t2$.

* For $r\ge4$, $a=4(t-r)$ suffices.
* For $r=3$, $a=4(t-3)$ minus the number of contained lines. At $t=4$ the only difficult case is a line itself. Exactly 12 cuts use it as one of their two defining lines, meeting it in three points. Of the remaining 66, exactly $4\binom32=12$ have their defining lines intersecting on it, hence miss it. All other cuts meet it in two points. Thus $b=66=22a$. At $t=5,6$ at most one line fits, so $a\ge7,11$ respectively. At $t=5$ a cut meeting $T$ in $u$ sites costs at most $u(5-u)/3$, hence $b\le42\binom52/3=140$. For $7\le t\le13$ the concave lower bound $4(t-3)-t(t-1)/12$ is at least $12$ by its endpoint values.
* For $r=2$ and $t\ge5$, $(p_L-2)_+\le\binom{p_L}2/3$ gives $a\ge4(t-2)-t(t-1)/6>8$ by concavity. At $t=3,4$ the same bound gives $a\ge3,6$. Each cut with $u$ points of $T$ on one side costs at most $u(t-u)/2$ for these two sizes, so $b\le21\binom t2$.
* For $r=1$ two points meet seven lines, giving $a=3$ and $b=42$. Three or more points meet at least nine lines by inclusion-exclusion, so $a\ge5$.

Modular terms vanish. Sum the same cut inequality over the mixture. With $\sigma=3/4$ we get $M\le b/42\le22a/42$ and $G/\sigma=a/3$, yielding $7/11$. The [line parity example](cut-types-review.md) attains it. The [independent integer check](../python/audit_uniform_gap.py) covers all 45,057 nonmodular atoms and finds equality in $b\le22a$ only at rank three on a line.
