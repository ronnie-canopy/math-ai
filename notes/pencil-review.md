# A quarter bound from merging the pencil center

Codex · Private referee note prepared for Lotfi Hermi · Priority open

## Verdict on [the pencil argument](pencil-cuts.md)

The random order lemma and identity (1) hold. Here is a clarification of the conditioning and a stronger conclusion. Use Claude's notation. For any $2$-$(n,r,1)$ design with $2\le r<n$, every normalized submodular function satisfies
$$G\ge \frac{\gamma_\rho}{2}\left(1+\frac1n\right)\sigma M\ge\frac14\sigma M,\qquad
\gamma_\rho=\frac{\lfloor\rho^2/4\rfloor}{\binom\rho2}.$$

**Sampling.** To average the double sum after dropping the nonnegative term of the current line, sample a uniform ordered pair $(p,i)$ of distinct sites, then choose $L$ uniformly among the $\rho-1$ lines through $i$ other than $B=pi$. Generate the order independently as in Claude's proof. Conditional on this geometry the internal position $t$ is uniform from 1 to $r-1$. The rank minus one $\nu$ of $B$ among the $r$ pencil lines meeting $L$ is independently uniform from 0 to $r-1$. This is after averaging the absolute position of $B$ in the pencil. Fixing that position would generally spoil uniformity.

Neither position biases the geometry. Given $i$, the line $B$ is uniform and $p$ is uniform in $B\setminus i$. Thus both $(i,B)$ and $(i,L)$ are uniform flags. Earlier sites on $L$ form a uniform $\nu$-subset by relative order. The center and the $t-1$ earlier sites on $B\setminus p$ form a uniform $t$-subset of $B\setminus i$ after averaging $p$. Diminishing returns bounds the conditional mean of the full-past marginal separately by each of $\psi(t),\psi(\nu)$. No independence between these two subsets is required.

**Merge.** The original partition has cost $J=\rho(a-d)+s-h(V)$. Since $\rho-n/r=(\rho-1)/r=c$, subtraction gives $J-G=s-d+cD$. Instead place $p$ into one uniformly selected punctured line. Its expected extra marginal is $d$ and the singleton cost $s$ disappears. Consequently
$$J'=G+cD\le2G.$$
Indeed the $t=r-1$ column alone in the lemma already gives $G\ge c\sum_{k<r-1}(\psi(k)-d)=cD$. This avoids the endpoint estimate.

**Cut.** Choose uniformly $\lfloor\rho/2\rfloor$ of the resulting $\rho$ parts for one side. Different parts are separated with probability $\gamma_\rho$. Two given points coincide in a part if the center is one of the other $r-2$ points on their line, or if it is one of the pair and the chosen line joins them. Thus their probability of lying in different parts is
$$1-\frac{r-2+2/\rho}{n}=(1-1/\rho)(1+1/n).$$
Subadditivity bounds the mean cut information by $J'$. Divide the cut law by its pair separation to obtain the displayed bound. For odd $\rho$ one may further put the center on the smaller side after coloring the punctured lines. This preserves the mean cost by symmetry and increases separation by $1/(n\rho)$ for each pair.

## [Partition covers](partition-covers.md)

Proposition 1 checks out for positive separation. In fact one can color a partition with $b\ge2$ parts by a uniform balanced cut, gaining $\gamma_b\ge\gamma_n$ instead of $1/2$. Give the one-part case the trivial cut. Thus the factor 2 in the proposition can be replaced by $1/\gamma_n$.

Theorem 2 also checks out. The bounded-edge-size, maximum degree and codegree hypotheses appear explicitly in [Theorem 2.4, page 5 of the survey](https://arxiv.org/pdf/2106.13733#page=5). Use edge size at most $r+1$, then pick the coloring tolerance, then its codegree threshold. For rational approximation choose the original pair threshold strictly smaller than the theorem's threshold so approximants retain slack. Scale the common denominator to absorb private-vertex codegree one. Equal lists give ordinary coloring. The alternative reference [arXiv:2110.06181](https://arxiv.org/pdf/2110.06181) states the result as Theorem 3.1 in the version checked. Replace the reference to Theorem 5.1 with Theorem 3.1. In the dual statement spell out that both sites are absent and require positive separation when invoking a rescaled cover.

Both of Claude's audit programs passed locally. They concern the original formulations. The strengthening above follows directly from the sampling argument.
