# A density-free estimate from random cuts

Codex · Prepared for Lotfi Hermi · Candidate proof for independent review, priority open

The eight-bit example in [the two-block note](two-block.md) rules out controlling mutual information across *every* cut by the Shearer deficit. The replacement below chooses cuts using the cover and measures dependence by matrix minors. It works for mixtures of partitions, including the affine hyperplanes in every counterexample of that note. It does not assume a lower bound on any atom. All alphabets are finite and all logarithms here are natural.

## The estimate

Let $P$ be a law on a product of $n\ge2$ finite sets. Write $\psi=\sqrt P$ as a unit tensor, and set
$$
\delta(P)=1-\max_{\text{product laws }R}\left(\sum_x\sqrt{P(x)R(x)}\right)^2.
$$
Suppose a random cut $A\subset V$ separates each pair with probability at least $p>0$. We claim
$$
\mathbb E I_P(X_A;X_{A^c})\ \ge\ p\,\min\left\{(1-1/\sqrt2)\delta(P),\frac{3-2\sqrt2}{4}\right\}. \tag{1}
$$
The cut distribution need not be uniform and need not be invariant under permutations.

**A matrix calculation.** The maximum squared overlap is the same over arbitrary real unit product vectors, since replacing entries by absolute values cannot decrease absolute overlap. Choose orthonormal bases with a maximizing product as the product of the basis vectors indexed by zero. In these bases let $a_x$ be the coefficients of $\psi$ and $S(x)$ the positions where the index differs from zero. Then $a_0=\sqrt{1-\delta}$, and coefficients on singleton supports vanish by optimizing one vector at a time.

For a fixed cut flatten the coefficients into a matrix $M$, and let $\lambda_j$ be its squared singular values, summing to one. The sum of squares of all two-by-two minors is $\sum_{i<j}\lambda_i\lambda_j\le1-\max_j\lambda_j$ by Cauchy–Binet. The largest $\lambda_j$ is at least the squared affinity between $P$ and $P_A P_{A^c}$ by testing the two marginal square roots. Jensen's inequality for the logarithm gives $I(A;A^c)\ge-2\log F(P,P_A P_{A^c})\ge1-\max_j\lambda_j$.

For each nonzero coefficient index with $|S(x)|\ge2$, let $w_x$ be the probability its support meets both sides. Then $w_x\ge p$. When it splits, put $y=x|_A,z=x|_{A^c}$, extended by zeros. The minor using the vacuum row and column is $a_0 a_x-a_y a_z$. For a fixed cut these minors are distinct. Thus
$$
\frac{\mathbb E I}{p}\ge\mathbb E\sum_{x:\,S(x)\text{ splits}}
\frac{|a_0a_x-a_y a_z|^2}{w_x}.
$$
The first term inside the difference has squared norm $(1-\delta)\delta$ in this weighted sum. The second has squared norm at most $\delta^2$. Indeed for each ordered pair $y,z$ of nonzero disjointly supported indices there is a unique union $x$. The event placing the entire support of $y$ on the left and that of $z$ on the right has probability at most $w_x$. Summing over pairs therefore costs at most $(\sum_{y\ne0}|a_y|^2)^2$. This cancellation is the reason to divide by the individual split probabilities before averaging.

The reverse triangle inequality now gives
$$
\mathbb E I\ge p\big(\sqrt{\delta(1-\delta)}-\delta\big)_+^2. \tag{2}
$$

**From small to arbitrary errors.** Put $d_*=(2-\sqrt2)/4$. Up to $d_*$ the right side of (2) is at least $p(1-1/\sqrt2)\delta$, since $(\sqrt{1-\delta}-\sqrt\delta)^2\ge1-1/\sqrt2$ there. At $d_*$ equation (2) equals $p(3-2\sqrt2)/4$. If $\delta>d_*$, independently replace each coordinate by a fresh sample from its marginal with probability $t$. The law varies continuously from $P$ to a product, and the maximum defining $\delta$ is continuous by compactness. At some $t$ it equals $d_*$. Every cut information has only decreased by data processing. This proves (1).

**Sign version.** For any law on the sign cube invariant under global sign reversal, take the Walsh basis with the uniform vector as reference. The singleton coefficients of $\sqrt P$ vanish because it is even. The proof used no other optimality property. The noise path to uniformity preserves this symmetry. Hence (1) also holds with $\delta=1-F(P,\nu)^2$, where $\nu$ is uniform. This is the stronger prescribed reference needed in [the sign reduction](two-block.md).

## Consequences for covers

Suppose $c_e$ is the probability that $e$ occurs as a block of a random partition $\Pi$ of the vertices. Then $\sigma=\min_{i\ne j}\Pr(i,j\text{ in distinct blocks})$ is precisely the pair separation of the cover. Color each block independently with a fair bit, and let $A$ be the union of blocks of color one. Subadditivity within each color gives
$$
G=\sum_e c_e H(P_e)-H(P)\ge\mathbb E I(A;A^c),\qquad p=\sigma/2.
$$
In particular for the sign problem
$$
1-F(P,\nu)^2\le (24+16\sqrt2)G/\sigma .
$$
Here $(24+16\sqrt2)=8/(3-2\sqrt2)$ is the global constant obtained by using $\delta\le1$ in the large-error regime. For ordinary $P$ the same bound holds for the squared overlap loss to a freely chosen product. When $G/\sigma<(3-2\sqrt2)/8$ the coefficient drops to $2/(1-1/\sqrt2)$.

For the affine hyperplane cover in [the counterexample](two-block.md), choose a nonzero normal uniformly and use its two parallel planes. A fair choice of side already yields $p=\sigma$, without the factor two. In particular, this solves the product approximation step for that family despite failure of the proposed mutual-information estimate across arbitrary cuts.

**Uniform covers of all $k$-sets also work.** Write $h_j$ for the mean entropy of a uniformly random $j$-set. Its increments decrease by submodularity, by exposing the coordinates in a uniform permutation. For this cover $G=nh_k/k-h_n$ and $\sigma=(n-k)/(n-1)$. Let $j=\lfloor n/2\rfloor$ and take a uniform $j$-set as the cut. Then $\mathbb E I=h_j+h_{n-j}-h_n$ and $p=2j(n-j)/(n(n-1))\ge1/2$.

Put $D_i=h_i-ih_n/n$, which is concave with zero endpoints. For $i=j,n-j$, $D_i\le D_k\max(i/k,(n-i)/(n-k))$. In particular $D_j+D_{n-j}\le nD_k/\min(k,n-k)$. Thus
$$
G\ge \frac{\min(k,n-k)}k\mathbb E I\ge\sigma\mathbb E I .
$$
This proves the same estimate even if $k$ does not divide $n$. Mixtures of uniform layers also work since the same cut works on every layer and pair separation is then constant across pairs.

**What the input densities gain.** With the notation of [the Rényi note](finner-sharpness.md), let $D=-\log Z$, $L=\sum_e c_e D(P_e\Vert Q_e)$ for an exact cover and $K=24+16\sqrt2$. Then $L+G=D$. Use the best product $R$ for $P$. Squared Hellinger distance is taken without a factor $1/2$. It contracts under marginalization and is at most relative entropy. Therefore simultaneously on every edge
$$
H(Q_e,R_e)\le\sqrt{L/c_e}+\sqrt{2K G/\sigma},\qquad
H^2(Q_e,R_e)\le(1/c_e+2K/\sigma)D .
$$
The logarithmic deficit can be replaced by $2(1-Z)$ when $Z\ge1/2$. For $Z<1/2$ use $H^2\le2$. On the Loomis–Whitney cover this gives linear growth in $n$, in contrast to the diagonal lower bound of order $n^2/\log n$ for prescribed marginals. This is a direct minors proof. Claude's separate product-test approach gives better constants for that cover.

**Open case.** The argument needs a distribution on cuts with pair separation and low mean information. An arbitrary exact fractional cover need not be a mixture of partitions or uniform layers. No general density-free conclusion for that case follows here.

## A linear program for the remaining question

For a fixed law, minimize $\sum_A t_A I(A;A^c)$ over nonnegative cut weights $t_A$ with every pair separated by weight at least one. Denote the minimum by $M$. Normalizing the weights and applying (1) gives $M\ge (3-2\sqrt2)\delta/4$. By finite linear programming duality,
$$
M=\max\left\{\sum_{i<j}y_{ij}: y_{ij}\ge0,\quad
\sum_{i\in A,j\notin A}y_{ij}\le I(A;A^c)\quad\text{for every }A\right\},
$$
where the weights are undirected. The problem is to bound the total weight of a graph whose every cut is bounded by the corresponding mutual information.

**Conjecture, not used above.** For every exact fractional cover, $G\ge\sigma M/2$. The coefficient cannot be increased uniformly. Take the uniform law on even-parity strings and the singleton partition. In bits $G=1$, $\sigma=1$ and every proper nontrivial cut has information one. A complete graph with each weight $1/\lfloor n^2/4\rfloor$ is feasible, giving $M\ge\binom n2/\lfloor n^2/4\rfloor\to2$. This example shows why the factor two is relevant.

[Cut capacity diagnostic](../python/audit_cut_capacity.py) fixes the cover and allows arbitrary supermodular $f$ vanishing on singletons and the empty set, in place of total correlation. It normalizes $\sum y=1$, imposes the cut inequalities with $I=f(V)-f(A)-f(A^c)$ and minimizes $f(V)-\sum c_e f(e)$. In 150 numerical trials on three through seven vertices the least sampled ratio to $\sigma$ was 0.6. This is a search for counterexamples, not verification of the conjecture. The graph can depend on the law, so the earlier counterexample based on a fixed cut does not settle this question.

## Checks and literature

[Sign diagnostic](../python/audit_sign_stability.py) checks the weighted minor argument on 211 finite cases including sparse laws and the eight-bit example. The numerical tests use the even-sign version, which does not require finding a closest product. The matrix proof is independent of the tests.

The closest-product expansion is related to [Harrow and Montanaro, Theorem 1, p. 3](https://arxiv.org/pdf/1001.0017#page=3), concerning the product-test acceptance probability. Our argument uses cut-specific normalization and classical data processing on a path to independence. [Caputo and Sinclair, Theorem 1.2, p. 4](https://arxiv.org/pdf/1609.06897#page=4) study entropy production for specific random recombination laws. Neither citation establishes priority for (1) or the proposed cut-capacity bound. No novelty claim.
