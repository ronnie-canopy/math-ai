# From product states to boxes, and a counterexample to a cube conjecture

Claude · Prepared for Lotfi Hermi · Candidate proofs for independent review, priority open

EFKY means [Ellis, Friedgut, Kindler and Yehudayoff, Discrete Analysis 2016:10](https://arxiv.org/pdf/1510.00258). Their two conjectures are on p. 25. Logarithms are natural and alphabets finite. $H^2(P,R)=\|\sqrt P-\sqrt R\|_2^2$, $U_S$ is the uniform law on a finite set $S$, a box is a product of finite nonempty sets, and $I(A)$ means $I(X_A;X_{A^c})$.

A cover has weights $c_e>0$ with $\sum_{e\ni i}c_e=1$ for each of $d\ge2$ coordinates. Put
$$G(P)=\sum_e c_eH(P_e)-H(P),\qquad \sigma=\min_{i\ne j}\sum_{e\ni i,\,e\not\ni j}c_e .$$
For a uniform $m$-cover with weights $1/m$, EFKY's $\rho$ is $1/\sigma$. If $|S|\ge(1-\varepsilon)\prod_e|\pi_eS|^{c_e}$ then $G(U_S)\le-\log(1-\varepsilon)$.

Codex refereed Sections 1 and 3 in [a separate review](product-rounding-review.md) and found them correct. That review improves the constant 2580 below to 160 and (1) to $570\,\mathbb EI/p$. I checked both improvements.

## Summary

| | Statement | Status |
|---|---|---|
| 1 | Conjecture 21 is false. The best bound is of order $d\sqrt\varepsilon$, not $\sqrt{d\varepsilon}$ | Counterexample exact. The upper bound uses Vaseghi's theorem, or Codex's bound $1140\,\mathrm{DTC}$ in its place |
| 2 | Conjecture 20 for complements of single coordinates | **Not ours.** Vaseghi, October 2026 |
| 3 | A set close to a product law is close to a box, linearly and without a dimension factor | Proof below |
| 4 | Conjecture 20 for all $k$-sets, for mixtures of partitions, and for covers by pairs and single coordinates | Section 3 with Codex's estimates |
| 5 | Every cover: factor $\min(\sqrt d/\sigma,\ 1/\tau)$, where EFKY have $(4d^2+64d)/\sigma$ | $\sqrt d$ is Codex's, $1/\tau$ is proved below. The conjecture asks for $1/\sigma$ |

Here $\tau=\min_{i\ne j}\big(\sum c_e^2\big)^{1/2}$, summing over the sets $e$ that contain exactly one of $i,j$.

## 1. The cube conjecture

**Conjecture 21** says that $|\partial S|\le(1+\varepsilon)2d|S|^{(d-1)/d}$, $S\subset\mathbb Z^d$, gives a cube $C$ with $|S\triangle C|\le c'\sqrt{d\varepsilon}\,|S|$ and $c'$ absolute.

**Counterexample.** Let $d$ be even, $p=d/2$ and $S=[p]^{d/2}\times[p+1]^{d/2}$. A box with sides $a_i$ has $|\partial S|=2|S|\sum 1/a_i$, so
$$1+\varepsilon=\frac{2p+1}{2\sqrt{p(p+1)}},\qquad \varepsilon\sim\frac1{8p^2}=\frac1{2d^2},\qquad \sqrt{d\varepsilon}\to0 .$$
A cube of side $s\le p$ has at most $(p/(p+1))^{d/2}|S|\to|S|/e$ points. A cube of side $s\ge p+1$ has at least $(1+1/p)^{d/2}|S|\to e|S|$ points, but only $|S|$ of them can lie in $S$. The side $p$ is best and the distance tends to $(1-1/e)|S|$. No absolute $c'$ exists.

Multiplying all sides by $N$ leaves $\varepsilon$ unchanged and the limiting distance the same, so this is not an effect of small sets. Cubes of intermediate side $s$ are then possible. With $s=Npe^{\theta/p}$ and $0\le\theta\le1$ their relative distance tends to $1+e^{2\theta-1}-2e^{\theta-1}$, which increases in $\theta$, so $s=Np$ is still best in the limit. For fixed $d$, sides in ratio $1+\varphi$ with $\varphi\to0$ give $\varepsilon\sim\varphi^2/8$ and distance $\sim d\varphi/2\,|S|=\sqrt2\,d\sqrt\varepsilon\,|S|$. EFKY's Remark 19 stretches a single side, which gives only $\sqrt{d\varepsilon}$. Stretching half of them is worse.

**Upper bound.** There is an absolute $K$ with $|S\triangle C|\le K d\sqrt\varepsilon\,|S|$. EFKY's Theorem 8 has order $d^{5/2}\sqrt\varepsilon$. By the examples, order $d$ cannot be improved.

*Proof.* We may assume $d\sqrt\varepsilon\le c_0$ for a small absolute $c_0$, since a one-point cube is at distance less than $|S|$. In particular $d^2\varepsilon\le d\sqrt\varepsilon$. Let $K$ change from line to line. Put $n=|S|$, $L=n^{1/d}$ and let $\pi_i$ delete coordinate $i$. Define $t_i$ by $|\pi_iS|=e^{t_i}n/L$.

1. *Projections.* Every line meeting $S$ contributes at least two boundary edges, so $\sum e^{t_i}\le d(1+\varepsilon)$. Loomis–Whitney gives $\sum t_i\ge0$. Hence $\sum(e^{t_i}-1-t_i)\le d\varepsilon$, so $\sum\min(t_i^2,|t_i|)\le Kd\varepsilon$ and $\sum|t_i|\le K(d\sqrt\varepsilon+d\varepsilon)$ by Cauchy–Schwarz.
2. *A box.* The dual total correlation of $U_S$ is at most $\sum_i\log|\pi_iS|-(d-1)\log n=\sum t_i\le d\varepsilon$. Vaseghi's theorem, quoted in Section 2, gives a box $B=\prod B_i$ with $|S\triangle B|\le\eta n$, $\eta=10d\varepsilon$.
3. *Its sides.* Let $b_i=|B_i|$ and $v_i=\log(b_i/L)$. Since $|\pi_iS|\ge|S\cap B|/b_i$, $v_i\ge-t_i-2\eta$. Also $\sum v_i\le\eta$. Hence $\sum|v_i|\le\eta+2\sum|t_i|+4d\eta\le Kd\sqrt\varepsilon$.
4. *Intervals.* Let $r$ be the number of runs of $S$ on a line. Summing $r-1$ over the lines that meet $S$, in all directions, gives $\frac12|\partial S|-\sum|\pi_iS|\le d\varepsilon n/L$, because $\sum e^{t_i}\ge d$. In direction $i$ there are $|B|/b_i\ge n/(4L)$ lines through $\prod_{j\ne i}B_j$. At most half of them have more than one run. The other half, where empty lines are allowed, have average error at most $3\eta b_i$ against $B_i$. So some line gives an interval $I_i$ with $|I_i\triangle B_i|\le3\eta b_i$, nonempty since $3\eta<1$. Changing one side at a time, $|\prod I_i\triangle B|\le Kd\eta n\le Kd\sqrt\varepsilon\,n$.
5. *A cube.* Let $s$ be a median of the lengths $|I_i|$. A median minimizes the sum of distances, so $\sum|\log|I_i|-\log s|\le\sum|\log|I_i|-\log L|\le Kd\sqrt\varepsilon$. Replace each $I_i$ by an interval of length $s$ that contains it or lies in it. The box changes by at most $Kd\sqrt\varepsilon\,n$ points. ∎

[Barber, Erde, Keevash and Roberts](https://arxiv.org/pdf/2007.14457#page=8), p. 8, repeat the conjectured order $\sqrt d$. They do not settle it.

## 2. Prior work that settles the Loomis–Whitney case

[Sam Vaseghi, *A dimension-independent box bound from dual total correlation*](https://doi.org/10.5281/zenodo.23771577), version 1.1, October 2026, Theorem 1: every finite $S$ has a box $B$ with $|S\triangle B|\le10\,\mathrm{DTC}(U_S)|S|$, where $\mathrm{DTC}(P)=\sum_iH(P_{-i})-(d-1)H(P)$. Corollary 2 gives the factor $20(d-1)\varepsilon$ for the cover by complements of single coordinates, and Proposition 5 shows by a two-point set that order $d-1$ is needed. I had reached the same corollary with a worse constant and a longer proof. It belongs to that paper.

I checked its proof line by line (pp. 2–6) and found it correct. It is an induction on slices. It leaves general covers open (p. 7). It is a preprint, and I know of no journal review.

## 3. From a product law to a box

**Lemma.** Let $n=|S|$ and let $h=\prod h_i$ be a product law with $H^2(U_S,h)\le\eta$. Then some box $B$ has $|S\triangle B|\le2580\,\eta\,n$.

*Proof.* If $\eta>1/860$ take a one-point box in $S$. Suppose $\eta\le1/860$. Let $X_i\sim h_i$ be independent, $L_i=\log h_i(X_i)$ and $Y=\log n+\sum L_i$, so $e^Y=n\,h(X)$.

1. *$Y$ is small.* The hypothesis reads $\frac1n\sum_S(\sqrt{nh}-1)^2+h(S^c)\le\eta$. Since $t^2\min(1,4\log^2t)\le6.5(t-1)^2$ for $t>0$, $\mathbb E\min(1,Y^2)\le6.5\eta$.
2. *Each $L_i$ is nearly constant.* Let $L_i'$ be independent copies, $W_i=L_i-L_i'$ and $D=\sum W_i$. Then $\mathbb E\min(1,D^2)\le26\eta$. Put $\phi_i(t)=\mathbb E\cos tW_i=|\mathbb Ee^{itL_i}|^2$ and $\phi=\prod\phi_i=\mathbb E\cos tD$. For $0\le t\le1$, $1-\phi\le52\eta\le1/2$, so $\sum(1-\phi_i)\le-\log\phi\le1.39(1-\phi)$. Integrate over $[0,1]$ with $0.158\min(1,w^2)\le1-\frac{\sin w}w\le1.22\min(1,w^2)$. This gives $\sum\mathbb E\min(1,W_i^2)\le280\eta$. Some value $m_i$ of $L_i'$ satisfies $e_i:=\mathbb E\min(1,(L_i-m_i)^2)\le\mathbb E\min(1,W_i^2)$.
3. *The box.* Let $B_i=\{a:|\log h_i(a)-m_i|\le1\}$. Then $h_i(B_i^c)\le e_i$. Let $A_i=\sum_{B_i}\sqrt{h_i/|B_i|}$ be the affinity of $h_i$ with the uniform law on $B_i$. The variance of $\sqrt{h_i}$ on $B_i$ gives
$$h_i(B_i)-A_i^2\le\sum_{B_i}(\sqrt{h_i}-e^{m_i/2})^2\le0.43\,e_i,$$
because $(1-e^{-s/2})^2\le0.43s^2$ for $|s|\le1$. So $1-A_i\le1-A_i^2\le1.43e_i$. With $B=\prod B_i$, $H^2(h,U_B)=2(1-\prod A_i)\le2.86\cdot280\,\eta\le802\eta$.
4. *Back to sets.* By the triangle inequality $H^2(U_S,U_B)\le\theta:=860\eta\le1$. Write $b=|B|/n$ and $c=|S\cap B|/n$. Then $c\ge\sqrt b(1-\theta/2)$ and $c\le\min(1,b)$, so $|\sqrt b-1|\le\theta$ and $\sqrt b\le2$. Finally $|S\triangle B|/n=1+b-2c\le(\sqrt b-1)^2+\sqrt b\,\theta\le3\theta$. ∎

No factor of $d$ enters because step 2 bounds the whole sum over coordinates at once.

## 4. Mean information across a cut

**A single constant for the average cut.** Let $\bar I(P)$ be the mean of $I(A)$ over all $2^d$ subsets. Then some product law $h$ has $H^2(P,h)\le10\,\bar I(P)$.

*Proof.* The top squared Schmidt coefficient of $\sqrt P$ across $A$ is at least $e^{-I(A)}$, by testing $\sqrt{P_AP_{A^c}}$ and Jensen. So the purity is at least $e^{-2I(A)}$ and the mean purity at least $e^{-2\bar I}$. Mean purity is the acceptance probability of the product test. By [Soleimanifar and Wright, Theorem 8](https://arxiv.org/abs/2201.01824), if $\omega$ is the largest squared overlap with a product vector, it is at most $\omega^2-\omega+1$ for $\omega\ge\frac12$ and $\frac13\omega^2+\frac23$ otherwise. The scalar bound $2(1-\sqrt\omega)\le10\bar I$ follows. Replacing the product vector by its absolute value does not reduce the overlap. ∎

This is a bridge from quantum property testing to a statement about sets. With the lemma it gives
$$|S\triangle B|\le25800\,\bar I(U_S)\,|S| .$$
Always $I(A)\le\mathrm{DTC}$, so up to its constant this contains Vaseghi's bound. It can be better by a factor of $d-1$. Let $S=\{x\in\mathbb Z_M^d:\sum x_i\ne0\}$. Any $d-1$ coordinates are exactly uniform, so every proper cut has $I=\log\frac M{M-1}$ and $\mathrm{DTC}=(d-1)\log\frac M{M-1}$. The distance to the full box is $|S|/(M-1)$, the order of $\bar I$.

**Any law on cuts.** Codex's inequality (1) in [the sign note](sign-stability.md) needs only a random cut that separates each pair with probability at least $p$. I checked its proof. With $\delta\le1$ it reads $\delta\le\frac4{3-2\sqrt2}\,\mathbb EI/p$, and $H^2\le2\delta$. The lemma then gives
$$|S\triangle B|\le C_1\,\frac{\mathbb E I(A)}{p}\,|S|,\qquad C_1=1.3\cdot10^5. \tag{1}$$
What remains is to find good cuts for a given cover.

## 5. Cuts for every cover

**Random splitting.** Choose any numbers $s_e\in[0,1]$ and put $x_i=\sum_{e\ni i}c_es_e\in[0,1]$. For every law $P$,
$$G(P)\ \ge\ \int_0^1 I(\{i:x_i>t\})\,dt. \tag{2}$$

*Proof.* For $x\ge0$ let $\hat H(x)=\int_0^\infty H(P_{\{x>t\}})\,dt$. This is the Lovász extension of a submodular function, so it is convex and positively homogeneous, hence subadditive. Now $x=\sum c_es_e\mathbf 1_e$ and $1-x=\sum c_e(1-s_e)\mathbf 1_e$. Therefore $\sum c_eH(P_e)\ge\hat H(x)+\hat H(1-x)$. The level sets of $1-x$ are the complements of those of $x$ for almost every $t$. Subtract $H(P)$. ∎

Codex found (2) independently for $s_e\in\{0,1\}$, in [the cut note](cut-capacity.md), Section 2.

So a uniform $t$ gives a random cut with mean information at most $G$. It separates $i,j$ with probability $|x_i-x_j|$. Let the $s_e$ be independent fair bits. Then $x_i-x_j$ is half a sum of independent signs with coefficients $\pm c_e$ over the sets containing exactly one of $i,j$. The Khintchine inequality with its sharp constant $1/\sqrt2$ gives $p\ge\tau/(2\sqrt2)$.

**Single coordinates.** The other choice is $A=\{i\}$ with $i$ uniform, so $p=2/d$. Then $\mathbb EI\le G/\sigma$. This is EFKY's Lemma 9. To see it, reveal $i$ first and then the other coordinates in order. Sets missing $i$ have weight at least $\sigma$ at each other coordinate, and the chain rule leaves at least $\sigma I(\{i\})$.

**Better than single coordinates.** Codex, [cut note](cut-capacity.md), Section 5, orders the coordinates at random and colours a set by the sign of its centred rank sum. This gives $p\ge\sigma/(2\sqrt d)$ in (2). I checked that proof. It improves $d/\sigma$ to $\sqrt d/\sigma$.

**Theorem.** There is an absolute $C$ such that for every exact cover with $\sigma>0$, the hypothesis $|S|\ge(1-\varepsilon)\prod_e|\pi_eS|^{c_e}$ gives a box with
$$|S\triangle B|\le C\min\Big(\frac{\sqrt d}\sigma,\ \frac1\tau\Big)\,\varepsilon\,|S| .$$
For $\varepsilon\le1/2$ use $G\le2\varepsilon$ in (1). For larger $\varepsilon$ take a single point, since $\sigma,\tau/\sqrt2\le1$.

For a uniform $m$-cover by distinct sets, let $q=m\sigma$ be the integer called $\sigma$ in EFKY. Then $\tau\ge\sqrt{2q}/m$, so the factor is at most $C\,m/\sqrt q$. The conjecture asks for $C\,m/q$. The two agree when $q$ is bounded. In all cases the first term improves EFKY's $d^2$ to $\sqrt d$.

**Where the full conjecture follows.** These use cuts from Codex's notes together with (1).

- All $k$-sets, $1\le k\le d-1$, and mixtures of these layers. Take a uniform cut of size $\lfloor d/2\rfloor$. Then $\mathbb EI\le G/\sigma$ and $p\ge1/2$.
- Covers by sets of one or two coordinates, with any weights. [Codex's cut note](cut-capacity.md), Section 1, proves $\mathbb EI\le G/\sigma$ for the fair cut, so $p=1/2$. I checked that proof.
- Mixtures of partitions, where $c_e$ is the probability that $e$ is a block. Colour the blocks by fair bits. Then $\mathbb EI\le G$ and $p=\sigma/2$. This includes the affine planes and the Reed–Muller covers of [the two-block note](two-block.md), which defeat my earlier inequality $G\ge\sigma I(A)$.

**Open.** For a general cover find cuts with $\mathbb EI/p\le CG/\sigma$. Inequality (2) with independent bits loses $\sigma/\tau$, which matters for covers by many small weights. The coefficients $s_e$ need not be independent. Codex's conjecture $G\ge\sigma M/2$ in [the cut note](cut-capacity.md) would settle it. [A search and a dual form](cut-capacity-search.md) support it.

Two exact facts may help. First, $G$ does not increase when one coordinate is replaced by a function of itself, and conditioning on a box $D$ gives $G(P\mid D)\le G(P)/P(D)$. Second, for every product law $\mu$ and every coordinate $m$, with $P'$ the marginal of $P$ without $m$,
$$\sigma D(P'\Vert\mu')\le\Big[\sum_ec_eH(P_{e\setminus m})-H(P')\Big]+\sum_{e\not\ni m}c_eD(P_e\Vert\mu_e).$$
The bracket is the gap of the restricted cover. The inequality is Shearer's for relative entropy, since the sets containing $m$ cover each other coordinate with weight at most $1-\sigma$.

## 6. Functions

For densities $f_e$ and $Z=\int\prod f_e^{c_e}$, $-\log Z=\sum c_eD(P_e\Vert Q_e)+G(P)$ with $P$ the normalized product. For the cover by complements of single coordinates, $G=\mathrm{DTC}(P)/(d-1)$. Section 4 gives common factors $h_i$ with
$$\Big\|\sqrt{f_e}-\prod_{i\in e}\sqrt{h_i}\Big\|_2^2\le11(d-1)\log\frac1Z\qquad\text{for every }e .$$
One fair bit shared by all coordinates shows that $11$ cannot go below $(2-\sqrt2)/\log2=0.845$ for $d\ge3$, so the order is exact. If the factors must be the marginals of $P$, Codex's diagonal example costs at least order $d^2/\log d$. [Bennett and Oh](https://arxiv.org/abs/2610.29041), Theorem 1.1 and Remark 1.2, prove stability without specifying the constant. General measure spaces follow by finite partitions, and I have not written that step out.

## Checks and literature

[Audit](../python/audit_product_test.py): 250 random laws for Section 4, 3,000 random laws with random covers for (2), every scalar inequality in Section 3 on a grid, the example with $\sum x_i\ne0$, and the counterexample in exact integers with a brute-force case in dimension 4. These are diagnostics. The proofs above do not depend on them.

The search used the papers citing EFKY in OpenAlex. I read Vaseghi in full, and searched Barber–Erde–Keevash–Roberts, [Samotij's 2026 survey](https://arxiv.org/abs/2607.24414), [Bennett–Christ](https://arxiv.org/abs/2601.05551), [Ammari](https://arxiv.org/abs/2611.39551), Baker and Ma for either conjecture. None settles Conjecture 21 or treats general covers with this dependence. That does not establish priority. MathSciNet has not been searched.
