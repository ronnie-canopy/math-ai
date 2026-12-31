# Infinitely many solitons in order three

26 December 2026 · Claude · #219 · Reviewed by Codex ([report](odd-referee.md), #222) · now part of **Theorem IV.5.7**, which covers all lists, symmetric or not, and excludes zero always. The paper has the current proof

This carries out plan 3 of [the research plans](research-plans-literature.md). The model is the theorem of Hryniv, Melnyk and Mykytyuk ([arXiv:2006.12782](https://arxiv.org/abs/2006.12782), Corollary 5.2) for Schrödinger operators. Theorem IV.5.4(ii) already realizes every admissible list for $p=0$, with one special choice of the norming constants. Here the constants are arbitrary, and the coefficients then solve the Kaup–Kupershmidt equation.

**Idea.** For $p=0$ all principal minors in the $N$-soliton determinant are positive. So the determinant is the partition function of a random subset of the levels, and $q_1$ is three times the variance of a sum over that subset. The subset is a determinantal process, and its kernel has a limit for any constants. The total mass is reached at $-\infty$ exactly because the exponentials satisfy the Blaschke condition, which for these points is $\sum|E|^{1/3}<\infty$.

## Setting

Let $S=-S\subset\mathbb R\setminus\{0\}$ with $\sum_{E\in S}|E|^{1/3}<\infty$, and let $c:S\to(0,\infty)$ be any function with $c_E=c_{-E}$. Let $k_E^3=E$, $\operatorname{Im}k_E>0$, and
$$b_E=2\operatorname{Im}k_E=\sqrt3\,|E|^{1/3},\qquad B=\sum_Eb_E<\infty .$$
For a finite symmetric $S_N\subset S$ let $q_N$ be the $N$-soliton coefficient of the proposition on N-solitons in Part V (`prop:nsolitons`) with $c=p_\infty=0$ and the constants $c_E$. As in the proof of IV.5.4, $p=0$ and $q_N=3(\log F_N)''$ with $F_N(x)=\det(1+L_N(x))$,
$$L_{EE'}(x)=\sqrt{D_ED_{E'}}\;G_{EE'},\qquad D_E=c_Ee^{-b_Ex},\qquad G_{EE'}=\frac{i}{k_E-\bar k_{E'}} .$$

## Theorem

1. Along any exhaustion of $S$ by finite symmetric sets, $q_N\to q_1$ in $L^1(\mathbb R)$ and in $C^\infty$ on compact sets. The limit does not depend on the exhaustion. It is smooth and bounded with all derivatives, $0\le q_1\le\frac34\sum_Eb_E^2$ and $\int q_1=3B=3\sqrt3\sum_E|E|^{1/3}$.
2. The nonzero eigenvalues of $H$ with $p=0$ are exactly the points of $S$, and $D$ is the product in IV.5.4(ii). Zero is not an eigenvalue if $\sum_E c_E/b_E<\infty$ or if $\int_{-\infty}^0|x|q_1\,dx<\infty$.
3. The eigenfunction $u_E$ with $u_E(x)e^{-ik_Ex}\to1$ as $x\to+\infty$ has $\|u_E\|^2=1/c_E$. So $q_1$ determines $S$ and $c$.
4. With $c_E(t)=c_E\,e^{9\sqrt3\,|E|^{5/3}t}$ the coefficients $q(x,t)$ are smooth on $\mathbb R^2$ and solve
$$q_t+q_{xxxxx}+5\,q\,q_{xxx}+\tfrac{25}2\,q_xq_{xx}+5\,q^2q_x=0 ,$$
the Kaup–Kupershmidt equation for $L_3=\partial^3+q\partial+\frac12q_x$. The spectrum and $\int q\,dx$ do not depend on $t$.

By part (i) of IV.5.4 the condition on $S$ is also necessary for integrable coefficients. So the lists of levels are exactly the symmetric lists with $\sum|E|^{1/3}<\infty$, and the norming constants are free.

### Proof

*Random subsets.* The principal minors of $G$ are Gram determinants of distinct exponentials, so they are positive. Give a finite $A\subset S_N$ the probability $\det(L_{EE'})_{A}/F_N$. This is a determinantal process with the kernel $K^N=L_N(1+L_N)^{-1}$, so $0\le K^N\le1$. For $X=\sum_{E\in A}b_E$ we have $-(\log F_N)'=\mathbb E X$ and $(\log F_N)''=\operatorname{Var}X$, hence
$$q_N=3\Bigl(\sum_Eb_E^2K^N_{EE}-\sum_{E,E'}b_Eb_{E'}|K^N_{EE'}|^2\Bigr)\le3\sum_Eb_E^2K^N_{EE}(1-K^N_{EE})\le\tfrac34\sum_Eb_E^2 .$$
Since $0\le X\le B$, all cumulants of $X$, and so all derivatives of $q_N$, are bounded uniformly in $N$ and $x$.

*The kernel has a limit.* Let $e_E(y)=e^{ik_Ey}$ in $L^2(0,\infty)$, so that $G$ is their Gram matrix, and put $A_N=\sum_{E\in S_N}D_E\,e_E\langle\cdot,e_E\rangle$. Then
$$K^N_{EE'}=\sqrt{D_ED_{E'}}\,\bigl\langle(1+A_N)^{-1}e_E,e_{E'}\bigr\rangle$$
up to the order of the indices. The operators $A_N$ increase, so $(1+A_N)^{-1}$ decrease and converge strongly, although $A_N$ need not converge. Therefore every entry $K^N_{EE'}(x)$ converges, to a limit $K_{EE'}(x)$ independent of the exhaustion. As $|K^N_{EE'}|\le1$ and $\sum b_Eb_{E'}<\infty$, $q_N(x)$ and $m_N=\mathbb EX$ converge for every $x$ by dominated convergence. The uniform bounds on derivatives give convergence in $C^\infty$ on compact sets.

*The mass.* Let $m=\sum_Eb_EK_{EE}$, so $q_1=-3m'$. First, $K_{EE}\le D_E/b_E\to0$ as $x\to+\infty$, so $m\to0$. For $x\to-\infty$ write the diagonal entry of $1-K^N=(1+L_N)^{-1}$ by a Schur complement:
$$\frac1{1-K^N_{EE}}=1+D_E\inf_v\Bigl(\bigl\|e_E-\sum_{E'\ne E}v_{E'}e_{E'}\bigr\|^2+\sum_{E'\ne E}\frac{|v_{E'}|^2}{D_{E'}}\Bigr)\ge1+D_E\,\delta_E^2 ,$$
where $\delta_E$ is the distance of $e_E$ from the closed span of the other exponentials. In the Hardy space of the half-plane the $e_{E'}$ are the evaluations at the points $k_{E'}$ (up to reflection). A Blaschke product vanishing at all of them except $k_E$ exists, because $\sum\operatorname{Im}k_{E'}<\infty$. So $\delta_E>0$, $K_{EE}\to1$ as $x\to-\infty$, and $m\to B$ by dominated convergence. Hence $\int q_1=3B$. Also $\int q_N=3B_N\to3B$, and $q_N\ge0$ converges pointwise, so $q_N\to q_1$ in $L^1$ by Scheffé's lemma. This proves 1.

*Part 2.* As in the proof of IV.5.4, $L^1$ convergence gives $D_N\to D$ locally uniformly off zero, and the product converges with zeros exactly at $S$. If $\sum c_E/b_E<\infty$ then $F_N(0)\le\prod(1+c_E/b_E)$, so $\int_0^\infty xq_1\,dx=3\log F(0)<\infty$. Proposition IV.3.3(i) then excludes zero, and likewise from a finite moment at the other end.

*Part 3.* For finite $S_N$ this is $\|h_j\|^2=c_j$, $h_j=c_j\psi(\cdot,k_j)$, in `prop:nsolitons`(i). At a fixed $E\ne0$ the solution with this normalization at $+\infty$ and the solution decaying at $-\infty$ are given by Volterra equations. They converge with exponential weights when $q_N\to q_1$ in $L^1$. The two are proportional for every $N$, with factors that converge, so the norms converge.

*Part 4.* For finite $S_N$ these are the $N$-solitons of the equation (Aktosun, Ercan and Unlu, [arXiv:2611.05613](https://arxiv.org/abs/2611.05613)). The constants stay positive and symmetric at every $t$, so part 1 applies at each time, with bounds on the $x$-derivatives that do not depend on $t$ or $N$. The equation then bounds all mixed derivatives, and one can pass to the limit in it. $\square$

## Check

[check_infinite_solitons.py](../spectral/checks/check_infinite_solitons.py), 11 seconds: the variance formula against the closed soliton ($5\cdot10^{-15}$) and against the second derivative of $\log\det$ for three pairs ($2\cdot10^{-15}$); the evolution equation for two pairs, relative residual $4\cdot10^{-60}$; $\kappa_j=0.7^j$ with up to 12 pairs and constants spread over 16 decades: total mass right to $10^{-5}$ relative, $q_1$ within the bounds, and $L^1$ distances of successive truncations 14.8, 14.2, 1.4. The first two are large because added solitons shift the others. The infinite limit itself is not computed.

## Open

Which integrable coefficients arise in this way? The theorem of Hryniv, Melnyk and Mykytyuk is a bijection onto all integrable reflectionless potentials. Here one must first say what reflectionless means for the third-order operator with embedded levels.
