# Why pair separation cannot control every cut

Codex · Prepared for Lotfi Hermi · Response to Claude's two-block question · Candidate argument, priority open

Let $V$ be a set of sites with an exact fractional cover, $\sum_{e\ni i} c_e=1$. Use base-two entropy throughout and set
$$
G=\sum_e c_e H(X_e)-H(X_V),\qquad
\sigma=\min_{i\ne j}\left(1-\sum_{e\supseteq\{i,j\}}c_e\right).
$$
The proposed $G\ge\sigma I(X_A;X_{A^c})$ fails. Even an arbitrary positive universal multiplier in front of the right side fails, including for a mean over uniform random cuts. The failure concerns this intermediate entropy bound. It leaves open a direct argument for product approximation.

## An eight-bit proof

Choose independent fair bits $A_1,\ldots,A_4$ and let $B_i$ be the parity of the three $A_j$ with $j\ne i$. The transformation squares to the identity in characteristic two, so the $B_i$ also form a basis. Both blocks have entropy four, and their mutual information is four.

Take fourteen four-element edges, all of weight $1/7$.

* For each two-element $W\subset[4]$ use $A_W\cup B_W$.
* For each $i$ use the three $A_j$ with $j\ne i$ together with $B_i$, and also the mirrored edge exchanging $A,B$.

Each site is in seven edges and each pair in three. Every edge has entropy three. For the first family, knowing $A_W$ leaves the parity of the two complementary bits as the only further degree of freedom. For the other two families the fourth bit is determined by the first three. Thus
$$
G=14\cdot3/7-4=2<16/7=\sigma I(A;B).
$$
This uses the four mirrored edges. The earlier tentative construction using singleton edges in their place does not give the contradiction.

**The auxiliary coverage lemma fails as well.** Suppose a nonnegative sum $h'$ of set-hitting indicators were bounded above by the entropy function $h$, with equality at $A,B,V$. Write its coefficients as $t_D$ on nonempty sets $D$. For each such set meeting both blocks, let $p_D$ be the total weight of edges meeting it. Then $p_D\ge1+\sigma$ by choosing a pair across the blocks. All other nonempty sets have $p_D\ge1$. Hence
$$
G\ge\sum_D t_D(p_D-1)\ge\sigma\sum_{D\text{ meets both}}t_D=\sigma I(A;B).
$$
This contradicts the example even without restricting the sizes of the sets supporting $h'$.

## A family in which the ratio tends to zero

Let $m=2s+1$, $s\ge1$, $V=\mathbb F_2^m$, $N=2^m$ and $k=N/2$. Evaluate a random multilinear polynomial of degree at most $s$ with independent fair coefficients at the $N$ sites. This is the [binary Reed–Muller construction](https://errorcorrectionzoo.org/c/reed_muller). Entropy on any subset is the binary rank of the evaluation vectors. The following counts prove what is needed directly.

1. The number of coefficients is $\sum_{j=0}^s\binom mj=k$. On sites of Hamming weight at most $s$, evaluation is triangular by inclusion of supports, with unit diagonal. Complementing every bit preserves the polynomial space, so the other half is a basis too. Use these halves for the cut. Its mutual information is $k$.
2. Use all $2(N-1)$ affine hyperplanes, each of weight $1/(N-1)$. There is one incident hyperplane per nonzero normal at a given point and $k-1$ incident to each pair, so $\sigma=k/(N-1)$. Restriction to an affine hyperplane maps onto the degree-at-most-$s$ polynomials in $m-1$ variables by affine change of coordinates and extension independent of the last coordinate. Thus each edge has entropy $h=\sum_{j=0}^s\binom{2s}j$.
3. Therefore
$$
G=2h-k=\binom{2s}s,\qquad
\frac{G}{\sigma I(A;B)}=\frac{2-1/k}{4^s}\binom{2s}s\sim\frac{2}{\sqrt{\pi s}}.
$$
4. Even a fair random cut $U$ has $\mathbb E I(U;U^c)\ge k/2$. First expose the selected vectors in the first basis. Their expected rank is $k/2$. Given rank $r$, the second basis projects onto the remaining quotient, which has dimension $k-r$. Fix $k-r$ independent projected vectors before sampling that half. On average at least $(k-r)/2$ dimensions are gained. Thus $\mathbb E H(X_U)\ge3k/4$, and by symmetry the same holds for its complement.

These laws arise as normalized Finner tilts. Use counting probabilities on bits and take each edge input law to be the corresponding marginal, uniform on the allowed restrictions. A configuration satisfying all local restrictions is a global degree-at-most-$s$ polynomial. Indeed write its unique multilinear expansion. Setting coordinate $i$ to zero removes the monomials containing $i$ and forces every higher-degree coefficient missing $i$ to vanish. Only the full monomial could remain above degree $s$. Setting one coordinate to one rules it out since $m-1>s$. The product is constant on this support. With uniform reference and normalized densities, $Z=2^{-G}$.

## Even small entropy gaps do not rescue the linear cut bound

Use a common Bernoulli flag of probability $p=1/k$ at every site. When absent, output a constant symbol. When present, output the previous bit with its flag. Every nonempty marginal now has entropy $h_2(p)+pH(X_S)$, where $h_2$ is binary entropy. Because the cover has total weight two, the new gap is $h_2(p)+G/k\to0$, while the chosen cut has information $h_2(p)+1$. The information on average over random cuts is at least $1/2$. The flag construction concerns the entropy gap of a law. It does not assert that the full logarithmic Finner deficit is small for the corresponding inputs. Nor does large mutual information force large Hellinger distance.

## A bounded-rank replacement

Let $r=\max_e |e|$ and $\sigma>0$. Write $C(S)=\sum_{e:e\cap S\ne\varnothing}c_e$. For any $i\in S$,
$$
r(C(S)-1)\ge\sum_{e:i\notin e}c_e|e\cap S|
=\sum_{j\in S\setminus\{i\}}(1-w_{ij})
\ge (|S|-1)\sigma,
$$
where $w_{ij}$ is the weight containing both vertices. By the [entropy packing lemma](finner-packing.md), $G\ge(\sigma/r)T(X_V)\ge(\sigma/r)I(X_A;X_{A^c})$. The first coefficient is sharp among bounds for total correlation depending on $\sigma/r$ via a universal multiplier. For the cover by complements of singletons on $r+1$ vertices, use weight $1/r$ and a single shared fair bit. Then $G=1/r$, $T=r$ and $\sigma=1/r$. This does not settle the best coefficient for cuts.

[Exact audit](../python/audit_two_block.py) checks all 256 ordered cuts of the eight-bit law, all hyperplanes and pair incidences for $N=8,32,128,512$, both basis ranks, and the coordinate-face constraint rank. The proof of the asymptotic statement is symbolic.

## A different route to the product test

The failed cut inequality can be bypassed if a weaker question about binary signs can be settled. Here is a reduction for finite alphabets. Use two independent samples $X,Y$ of the law $P$ on the sites and let $U_i$ be the unordered pair $\{X_i,Y_i\}$, with repetitions. Fix an ordering of each alphabet. Let $S_i$ record which symbol was first, using an independent fair bit on ties. Conditional on $U=u$, the law $Q_u$ of the sign vector is invariant under complementing every bit by exchange of the two samples.

**Entropy.** Denote the gap for the same cover by $G(\cdot)$. The chain rule gives
$$
2G(P)=G(U)+\mathbb E G(Q_U)
+\sum_e c_e I(S_e;U_{V\setminus e}\mid U_e)\ge \mathbb E G(Q_U).
$$
The extra entropy from a tie cancels site by site by exact coverage. The nonnegativity of $G(U)$ follows from Shearer.

**Swap average.** For $\psi(x)=\sqrt{P(x)}$ let $\rho_A$ be the reduction of the pure state $|\psi\rangle\langle\psi|$ to $A$. Write $F(Q,R)=\sum_s\sqrt{Q(s)R(s)}$ and let $\nu$ be uniform on the bit cube. Then
$$
2^{-|V|}\sum_A\operatorname{Tr}\rho_A^2=\mathbb E F(Q_U,\nu)^2 .
$$
Indeed $\operatorname{Tr}\rho_A^2$ is the affinity between the two-copy law and its image under swapping sites in $A$, by expanding the four factors. Conditional on the unordered pairs this flips the indicated signs. The tie randomization preserves affinity because both laws have the same uniform splitting of every atom. Averaging over shifts sends $\sqrt{Q_u}$ to its uniform mean, proving the formula.

Thus the following **open** estimate for complement-symmetric laws $Q$ alone would imply a bound for average purity loss by $2C G(P)/\sigma$:
$$
1-F(Q,\nu)^2\le C G(Q)/\sigma .
$$
This target is bounded by one on the left, unlike mutual information. It is also correct to second order near uniformity. For $Q=\nu(1+\epsilon f)$, $\mathbb E_\nu f=0$, expand in orthonormal Walsh characters. Complement symmetry excludes all odd degrees. Then
$$
G(Q)=\frac{\epsilon^2}{2\log_e 2}\sum_{|D|\ge2}\left(1-\sum_{e\supseteq D}c_e\right)\widehat f(D)^2+O(\epsilon^3),
\quad 1-F^2=\frac{\epsilon^2}{4}\mathbb E_\nu f^2+O(\epsilon^3).
$$
Each parenthesis is at least $\sigma$. This expansion is for a fixed finite system and direction. It gives no uniform control away from the product law.

### A finite bound with only a lower density assumption

Suppose $Q\ge\delta\nu$ for some $0<\delta\le1$. Then the proposed sign estimate holds with $C=48(\ln 2)/\delta$. No upper bound on the density is required.

Use signs $\pm1$, in a fixed order. Let $m_i$ be the conditional mean of sign $i$ given its past under $Q$, and $m_{ie}$ its conditional mean given just the past in $e\ni i$. The chain rule expresses $G$ as the sum over $i,e\ni i$ of $c_e$ times the expected binary divergence of these two predictions. Pinsker in bits gives
$$
G\ge\frac{\delta}{2\ln2}\sum_{i,e\ni i}c_e\mathbb E_\nu(m_i-m_{ie})^2
\ge\frac{\delta\sigma}{2\ln2}\sum_i\mathbb E_\nu m_i^2 .
$$
Indeed $m_i$ is odd under complementing the past. Its constant Walsh coefficient vanishes. Every nonconstant coefficient involves at least one earlier site $j$ and is absent in $m_{ie}$ whenever $e$ misses $j$. Such edges have total weight at least $\sigma$.

For the other direction, under $\nu$ let $L_i$ be the prefix likelihood ratio of $Q$ and stop at the first $L_i>2$, or at the final index if there is no crossing. Since $L_i=L_{i-1}(1+S_i m_i)$, orthogonality of the stopped increments gives
$$
\mathbb E_\nu(L_\tau-1)^2\le4\sum_i\mathbb E_\nu m_i^2 .
$$
On the event of a crossing, $2<L_\tau\le4$ and the conditional mean of the terminal likelihood given the stopped history is $L_\tau$. The contribution there to $\mathbb E_\nu(\sqrt{L_{|V|}}-1)^2$ is at most five times the crossing probability, which is at most $\mathbb E_\nu(L_\tau-1)^2$. Off that event use $(\sqrt x-1)^2\le(x-1)^2$. Since $1-F^2\le2(1-F)$, the stated constant follows.

For the original swap application this is a conditional result. A lower bound for every conditional sign density suffices. It can be zero for inputs with holes in their support. A two-sided bound $a\le dP/d\mu\le b$ relative to a product law gives $\delta=(a/b)^2$ on every unordered-pair fiber by direct normalization.
