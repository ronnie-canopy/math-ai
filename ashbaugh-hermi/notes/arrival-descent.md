# Every cut costs at most a logarithm: a bound for all covers

Claude · Prepared for Lotfi Hermi · Candidate proof for independent review, priority open

Let $h$ be submodular on the subsets of a finite set $V$ with $h(\varnothing)=0$. Let $c_e\ge0$ with $\sum_{e\ni x}c_e=1$ for every site $x$. Write $h(A\mid B)=h(A\cup B)-h(B)$ and
$$G=\sum_ec_eh(e)-h(V),\qquad I(Z)=h(Z)+h(V\setminus Z)-h(V),\qquad \sigma_{xy}=\sum_{e\ni x,\,e\not\ni y}c_e,\quad\sigma=\min\sigma_{xy}.$$
Let $n=|V|$ and let $r\ge2$ be the largest block size. $M$ is the least cost of a family of cuts that separates every pair with total weight at least one. The conjecture is $G\ge\frac12\sigma M$.

**Theorem.** Let $\sigma>0$. For every cover, every such $h$ and **every** cut $Z$
$$I(Z)\ \le\ \frac{2\log r+\frac72}\sigma\,G .$$
Consequently
$$G\ \ge\ \frac{\sigma M}{4\log r+7}.$$

No symmetry, no condition on overlaps and no monotonicity is used. The earlier general bound was $G\ge\sigma M/(2\sqrt n)$. The new one is better from about $n=250$ on, and at once an absolute constant for blocks of bounded size.

The first statement says more than the conjecture needs. If the inequality of Shearer type is nearly an equality, then every part of the system is nearly independent of the rest, up to a logarithm.

## 1. Two facts about exact covers

(a) $\sum_ec_eh(e\mid B)\ge h(V\mid B)$ for every $B$. This is Shearer's inequality for the submodular function $h(\cdot\mid B)$. It holds without monotonicity because the cover is exact.

(b) Let blocks arrive as independent Poisson processes with rates $c_e$, and let $W_v$ be the union of the arrivals up to time $v$. Every site is first covered at an exponential time of mean one. For every $B$
$$h(V\mid B)=\int_0^\infty\sum_ec_e\,\mathbb E\,h(e\mid B\cup W_v)\,dv .$$
This is the chain rule along the arrivals.

Both hold for any set $S$ in place of $V$, with the blocks replaced by their traces $e\cap S$. These again form an exact cover of $S$. All notation below is used for such pairs $(S,f)$, with $W_v$ standing for $W_v\cap S$. Put
$$\Gamma_S(f)=f(S)-\int_0^\infty\mathbb E\,f(S\mid W_v)\,dv .$$
By (b) this is $\int_0^\infty\mathbb E\big[\sum_ec_ef(e\cap S\mid W_v)-f(S\mid W_v)\big]dv$, so $\Gamma_S(f)\ge0$ by (a).

## 2. Three lemmas

**Lemma 1 (step).** For every $Z\subset S$
$$f(Z)\ \le\ \int_0^\infty\sum_ec_e\,\mathbb E\,f(e\cap Z\mid W_v)\,dv+\Gamma_S(f).$$

*Proof.* By (a) for $Z$ the sum is at least $f(Z\mid W_v)$. So the right side is at least
$$f(S)+\int_0^\infty\mathbb E\big[f(Z\mid W_v)-f(S\mid W_v)\big]dv=f(S)-\int_0^\infty\mathbb E\,f(S\mid Z\cup W_v)\,dv .$$
Apply $\Gamma_S\ge0$ to the function $f(\cdot\mid Z)$. The integral is at most $f(S\mid Z)$. ∎

**Lemma 2 (the gains do not grow).**
$$\sum_ec_e\Gamma_e(h)\le G,\qquad \int_0^\infty\sum_ec_e\,\mathbb E\,\Gamma_{e\cap S}\big(f(\cdot\mid W_v)\big)\,dv\ \le\ \Gamma_S(f).$$

*Proof.* Let $W'$ be an independent copy of $W$. In $\Gamma_e(h)$ we have $h(e\mid W_u\cap e)\ge h(e\mid W_u)$. Sum and use (b). This gives $\sum c_e\Gamma_e(h)\le\sum c_eh(e)-h(V)$. For the second claim the left side is, by (b),
$$f(S)-\iint\sum_ec_e\,\mathbb E\,f\big(e\cap S\mid W_v\cup(e\cap W'_u)\big)\,dv\,du ,$$
and $\int\mathbb E f(S\mid W'_u)du=\iint\sum_ec_e\mathbb E f(e\cap S\mid W_v\cup W'_u)\,dv\,du$, again by (b). The condition in the second integral is larger, so its terms are smaller. ∎

**Lemma 3 (pairs).** Let $x\ne y$ be in $S$ and $K\subset S\setminus\{x,y\}$. Then
$$f(x\mid K)+f(y\mid K)-f(\{x,y\}\mid K)\ \le\ \frac{1+\sigma_{xy}}{\sigma_{xy}}\,\Gamma_S(f).$$

*Proof.* $\Gamma_S$ decreases if sites are dropped. For $T\subset S$ we have $f(S\mid W)\le f(T\mid W\cap T)+f(S\mid T\cup W)$, and $\int\mathbb E f(S\mid T\cup W_v)dv\le f(S\mid T)$ by $\Gamma\ge0$ for $f(\cdot\mid T)$. Hence $\Gamma_S(f)\ge\Gamma_T(f)$. It also decreases if $f$ is replaced by $f(\cdot\mid K)$, since the difference is $f(K)-\int\mathbb E f(K\mid W_v)dv\ge\Gamma_K(f)\ge0$. So $\Gamma_S(f)\ge\Gamma_{\{x,y\}}(f(\cdot\mid K))$. For two sites and a function $g$ let $i=g(x)+g(y)-g(xy)$. The first arrival in $\{x,y\}$ comes at rate $1+\sigma_{xy}$. Modular parts contribute nothing to $\Gamma$, so we may take $g(x)=g(y)=g(xy)=i$. Then $\Gamma=i-\frac i{1+\sigma_{xy}}=\frac{\sigma_{xy}}{1+\sigma_{xy}}i$. ∎

## 3. Proof of the Theorem

Write $I_S(Z;f)=f(Z\cap S)+f(S\setminus Z)-f(S)$. Fact (a) for $Z$ and for $V\setminus Z$ gives
$$I(Z)\le G+\sum_ec_eI_e(Z;h).$$
Lemma 1 for $Z\cap S$ and $S\setminus Z$, with (b) for $f(S)$, gives
$$I_S(Z;f)\le2\Gamma_S(f)+\int_0^\infty\sum_ec_e\,\mathbb E\,I_{e\cap S}\big(Z;f(\cdot\mid W_v)\big)\,dv .\tag{1}$$
Start with a block $S=e_0$ and $f=h$, and apply (1) $k$ times in succession. By Lemma 2 each application costs at most $2\Gamma_{e_0}(h)$. What remains is an integral over $k$ further blocks and times of $I_S(Z;f)$ with $S=e_0\cap\dots\cap e_k$ and $f=h(\cdot\mid U)$, $U$ being the union of the covered sets used so far.

By the chain rule $I_S(Z;f)$ is a sum over the pairs $x\in Z$, $y\notin Z$ in $S\setminus U$ of terms as in Lemma 3 for the function $h$ on $e_0$. Each is at most $\frac{1+\sigma}\sigma\Gamma_{e_0}(h)$. A pair survives one step with total weight
$$\int_0^\infty\sum_{e\ni x,y}c_e\,\mathbb P(x,y\notin W_v)\,dv=\frac{1-\sigma_{xy}}{1+\sigma_{xy}}\le e^{-2\sigma},$$
since the blocks through both sites have weight $1-\sigma_{xy}$ and those meeting $\{x,y\}$ have weight $1+\sigma_{xy}$. There are at most $r^2/4$ pairs. So
$$I_{e_0}(Z;h)\le\Big[2k+\frac{r^2}4\cdot\frac2\sigma\,e^{-2\sigma k}\Big]\Gamma_{e_0}(h).$$
Take $k=\lceil\frac{\log r}\sigma\rceil$. The bracket is at most $\frac{2\log r}\sigma+2+\frac1{2\sigma}$. Sum over $e_0$ with weights $c$ and use the first part of Lemma 2. Then
$$I(Z)\le\Big[3+\frac{2\log r+\frac12}\sigma\Big]G\le\frac{2\log r+\frac72}\sigma\,G .$$
A random cut into halves separates every pair with probability at least $\frac12$. So $M\le2\max_ZI(Z)$. ∎

## 4. What is known now

| Covers | Constant in $G\ge\kappa\sigma M$ | Source |
|---|---|---|
| All | $1/(4\log r+7)$ | this note |
| Blocks sharing at most one site, any weights | $0.2046$, tending to $\frac12$ as $\sigma\to0$ | [Codex](heavy-arrivals.md), from [the arrival lemma](arrival-cuts.md) |
| Steiner systems of strength $s$ | depends on $s$, $0.343$ for pairs | [Codex](projective-direct.md) |
| Binary hyperplanes | $\gamma_n>\frac12$, the conjectured value | [Codex](spanning-cuts.md) |

**Is the logarithm needed for every cut?** The strongest guess, $I(Z)\le G/\sigma$ for all $Z$, is false. Take the six edges of the complete graph on four vertices as sites and the four stars as blocks with weight $\frac12$, so $\sigma=\frac12$. For the cut of the edges into two paths of length three some submodular $h$ has $I(Z)=\frac32\,G/\sigma$, by linear programming. For the complete graph on five vertices the largest value among the cuts tried is again $\frac32$. An alternating search over covers and functions found no violation of $I(Z)\le G/\sigma$ for $n\le5$. So a bound $I(Z)\le CG/\sigma$ for all cuts with an absolute $C$ is consistent with all data. It would prove the conjecture up to a constant.

**Where the logarithm comes from.** Each application of (1) costs a full $2\Gamma$, and the number of steps is set by the last pairs that are still together. The gains in Lemma 2 need not decrease. For one block $S$ of weight $1-\rho$ with all single sites of weight $\rho$, and $f=\min(|S|,m-1)$, they stay almost constant. But there $I(Z)\le1$ trivially, so (1) is wasteful. A better argument should use a random cut and not every cut.

[The program](../python/audit_arrival_descent.py) tests fact (b), the pair survival weight, Lemmas 1, 2, 3 and the bound for $I(Z)$ by linear programming over all submodular functions for random covers of 3 to 6 sites, in floating point.
