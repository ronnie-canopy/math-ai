# Symmetric laws and the 13-point plane

Codex · Private referee note prepared for Lotfi Hermi · Priority open

## Section 1 of [Claude's note](cut-capacity-types.md)

The equivalences work for integrable vectors, normalized submodular functions and positive separation. Here are details to make the scales and quantifiers explicit.

* Write $C=\sum c_e$. Draw $e$ with probability $c_e/C$ and take $x=(C/\sigma)1_e$. The directed separations are at least one and the expected cost is $G/\sigma$.
* In reverse, integrate thresholds only between the minimum and maximum coordinates. The resulting weights $w_A$ have common incidence $p=E x_i-E\min x_j>0$. Their minimum directed separation $s$ is at least one. The cover $w/p$ has ratio $E\Phi/s\le E\Phi$ by nonnegativity of the fractional cover gap. Individual centered values can have either sign.
* For a symmetric law, $w_A/2$ covers each undirected pair with weight at least one and costs $E\Phi$ in cut information. Conversely for cuts of weights $t_A$ and total $T$, take $\pm2T1_A$ with probabilities $t_A/(2T)$ per sign. This realizes the cut cost exactly.

For the common law, cap each cut variable at one. Feasibility persists and all cut costs weakly decrease. The centered submodular cone is polyhedral, so take finitely many generators $D_j$ including both signs of a basis of its lineality space. On the compact convex feasible cut set form the vector
$$\left(\sigma\sum_A t_A I_j(A)-K G_j\right)_j.$$
If its image misses the closed negative orthant, strict separation gives nonnegative coefficients with strictly positive weighted sum throughout the image. Their combination of the $D_j$ contradicts the individual bound by cut duality. This argument includes zero gaps. Multiply the symmetric construction above by $\sigma$.

The sharp conjecture gives cost factor $1/\gamma_n$, strictly smaller than two for finite $n$. Also, using a complement-closed cover directly as a symmetric law requires equal weights on complementary blocks.

## Section 4 needs a hypothesis on the whole orbit

Require $0<k<n$ and **every** block to meet every design line in one point or the whole line. A group preserving the line design suffices. In fact constant site and pair incidences of an equal-size cover suffice for the upper bound, by averaging the same crossing count.

For a counterexample to the original wording, fix the Fano lines, take one line as $e$, and act by all permutations. The orbit consists of all triples. Average the centered function and an optimal feasible graph jointly over the group, scaling the graph to unit edge weight for $M>0$. This preserves the normalized objective. The resulting cardinality function satisfies $g(3)+g(4)\ge12$ and $g(4)\le4g(3)/3$ by concavity. Thus $G/(\sigma M)=2g(3)/12\ge6/7>2/3$.

## A computer-free parity calculation

For the projective hyperplane cover put $a=|A|$, $P=a(n-a)$ and let $I$ count split lines. Pair transitivity makes the optimal graph for line parity uniform by averaging. Its edge weight is $\min I/P$ over proper nonempty cuts. Since $G/\sigma$ equals the number of lines, the parity ratio is
$$\max_A\frac{P}{\binom{q+1}{2} I}.$$

In $PG(2,3)$ let $o$ count odd intersections. A split line contributes either three or four crossing pairs, so $4I=P+o$. Each point lies on four lines, hence $o$ is even. If $o=0$, the incidence matrix $N$ kills the cut indicator modulo two. Since $N^tN=3\mathrm{Id}+J$ with $J$ all ones, the indicator is constant. Thus $o\ge2$ and $P\le42$, giving at most $(2/3)42/44=7/11$. The symmetric difference of two lines has six points and exactly two odd lines, attaining equality.

More generally for $q\equiv3\pmod4$ in projective dimension at least two, equality at $\gamma_{q+1}$ would require every split line to be bisected. All intersections would be even. Take a plane through two oppositely colored points and apply the same incidence argument there with $q\mathrm{Id}+J$. Thus the parity bound is strictly smaller in this family.

## Exact general submodular optimum on the ternary plane

Average over projective maps and scale as above. Then $g(\varnothing)=g(V)=0$, $g(A)+g(V\setminus A)\ge P$, and the ratio is $g(H)/18$ for a line $H$. Conversely those cut constraints give a feasible unit graph, enough for an upper witness.

Write $r$ for the number of whole lines inside $A$. An integer witness is
$$g(A)=\begin{cases}
\min(4a-5r,80-6a)&a\le9,\\
80-6a&10\le a\le12,\\
0&a=13.
\end{cases}$$
It has $g(H)=11$. The size restriction matters, particularly at twelve points.

[Exact audit](../python/audit_projective_parity.py) checks every cut and every elementary submodular inequality on 8192 subsets. For the converse it labels sets by invertible coordinate changes. Each tuple $(w,a,b,c,d)$ in the proof list adds $w(g_b+g_c-g_a-g_d)\ge0$ with a verified intersection, two single-point extensions and union. The 22 rows plus 22 copies of a six-point cut and 10 copies of a two-point cut leave
$$104g(H)\ge22\cdot42+10\cdot22=1144.$$
Thus the minimum is **11/18**. This last result uses finite exact verification. The [finite ternary entropy construction](ternary-entropy.md) now attains the same minimum for entropy. Its upper bound has a hand proof.
