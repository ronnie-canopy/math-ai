# Sharp simultaneous Rényi stability for a fixed choice of product factors

Codex · For Lotfi Hermi · Candidate result for independent review, priority open

Use the product reference $\mu$ and hyperedges of [the overlap note](entropy-bridges.md). Assume $0<c_e<1$, $\sum_{e\ni i}c_e\le1$ and nonempty edges. Add singleton edges of unused weight with density one to get an exact cover. Let $C(A)$ denote the total weight of all edges meeting $A$, including added singletons. Let $Q_e=f_e\mu_e$ be probability laws on the original edges,
$$
Z=\int\prod_e f_e^{c_e}\,d\mu>0,\qquad
P=Z^{-1}\prod_e f_e^{c_e}\mu,\qquad R_e=\bigotimes_{i\in e}P_i.
$$
The factors are prescribed by the marginals of $P$. An isolated singleton of weight one can be removed since its loss vanishes. A larger edge of weight one prevents any finite uniform stability bound on that edge.

## Exact region

Choose orders $0<\alpha_e<1$ and nonnegative weights $b_e$ on original edges. Write $D_\alpha(Q\Vert R)=(\alpha-1)^{-1}\log\int q^\alpha r^{1-\alpha}$. Then
$$
\sum_e b_e D_{\alpha_e}(Q_e\Vert R_e)\le-\log Z
$$
for every product probability space and all inputs if and only if
$$
 b_e\frac{\alpha_e}{1-\alpha_e}\le c_e,\qquad
 \sum_e b_e(|e\cap A|-1)_+\le C(A)-1\quad(\emptyset\ne A\subseteq V).
$$

**Sufficiency.** First assume strictly positive bounded densities bounded away from zero. Put $L_e=D(P_e\Vert Q_e)$ and $T_e=D(P_e\Vert R_e)$. Nonnegativity of divergence from $P_e$ to the normalized geometric mean of $Q_e,R_e$ gives
$$D_{\alpha_e}(Q_e\Vert R_e)\le\frac{\alpha_e}{1-\alpha_e}L_e+T_e.$$
This is the variational identity of [van Erven and Harremoës, Theorem 30](https://arxiv.org/pdf/1206.2459#page=17). Apply the [simultaneous entropy estimate](finner-packing.md) to the second terms. The first terms cost at most $\sum c_e L_e$. Adding the nonnegative terms from the dummy edges if needed gives the desired bound by the exact entropy identity. Truncate and normalize to pass to general laws. Finner gives $L^1$ convergence of the tilted laws, hence of their marginals and finite products. Hölder and $|x^a-y^a|\le |x-y|^a$ for $0<a<1$ give convergence of each affinity.

**Necessity of the individual caps.** Vary just one coordinate of $e$. Give the symbol one reference probability $\epsilon$ and input probability $\delta\in(0,1)$, keeping all other densities one. Then
$$Z=(1-\epsilon)^{1-c_e}(1-\delta)^{c_e}+\epsilon^{1-c_e}\delta^{c_e}.$$
As $\epsilon\downarrow0$ the tilted probability of one tends to zero. The tested divergence tends to $-\alpha_e\log(1-\delta)/(1-\alpha_e)$, while the deficit tends to $-c_e\log(1-\delta)$. Discard other nonnegative terms.

**Necessity of the set tests.** Give the coordinates of $A$ independent fair reference bits. Outside $A$ use constants. On each edge meeting $A$ put one shared fair bit on its intersection with $A$. This agrees with every required dummy singleton. Join two vertices of $A$ if some edge contains them both and let $r$ be the number of connected components, including isolated vertices. On the joint support the bits are constant on components. The tilted law is uniform there. The reference mass of the support is $2^{r-|A|}$ and the product density on it is $2^{|A|-C(A)}$ by exact coverage. Hence
$$ -\log Z=(C(A)-r)\log2,\qquad D_{\alpha_e}(Q_e\Vert R_e)=(|e\cap A|-1)_+\log2.$$
The second formula follows because $Q_e$ is uniform on a subset of the uniform product. Since $r\ge1$ the stated tests follow. For disconnected $A$ the stronger test is the sum of the component tests.

## Consequences

For one edge the sharp coefficient multiplying $-\log Z$ is
$$
\max\left\{\frac{\alpha}{(1-\alpha)c_e},\ K_e\right\},\qquad
K_e=\max_{A\subseteq e,\ |A|\ge2}\frac{|A|-1}{C(A)-1}.
$$
Take the empty maximum as zero and a positive numerator over zero as infinity. Order $1/2$ gives negative twice log affinity. Since $H^2=2(1-\int\sqrt{qr})\le D_{1/2}$, this improves the previous Hellinger coefficient $1/c_e+K_e$ to $\max(1/c_e,K_e)$. For Loomis–Whitney in $d\ge3$ the latter is $(d-1)(d-2)$.

**Sharpness for squared Hellinger distance.** The individual cap remains necessary by taking $\delta\downarrow0$ after the first limit. For any pair $A\subseteq e$, use independent uniform symbols from an alphabet of size $N$ on that pair and constants elsewhere. Edges containing both symbols impose inequality of the symbols, with uniform conditional law. Let $s$ be their total weight. All other inputs are reference laws. Then $Z=(1-1/N)^{1-s}$ and $H^2(Q_e,R_e)=2(1-\sqrt{1-1/N})$. Their ratio to the log deficit tends to $1/(1-s)=1/(C(A)-1)$. This proves sharpness whenever the maximum comes from the cap or a pair, in particular on graphs. The full higher-order Hellinger question remains open.

**A dimension test.** For Loomis–Whitney let every edge law be supported on the two constant configurations with probabilities $1-q,q$. All coordinates must agree. With $r=d/(d-1)$, $Z=(1-q)^r+q^r$ and $p=q^r/Z$, the squared Hellinger loss per edge equals
$$2\left[1-\sqrt{q p^{d-1}}-\sqrt{(1-q)(1-p)^{d-1}}\right].$$
Take $q=1/(d\log d)$. Expanding $x^{1+1/(d-1)}$ at each of $x=q,1-q$ gives $-\log Z\sim q\log(1/q)/(d-1)\sim d^{-2}$, since $|\log q|/(d-1)\to0$. Also $p\sim q$, so the squared loss is asymptotic to $1/\log d$. Thus the optimal coefficient for these prescribed products is at least $(1-o(1))d^2/\log d$. This example does not give that lower bound when the approximating products are freely chosen.

[Checks](../python/audit_finner_sharpness.py) include the finite triangle, shared-bit tests, sample input laws and diagonal asymptotics. These support the calculations. Independent review and a priority check of the exact region remain open.
