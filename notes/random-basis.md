# Random bases, cut capacity and self-dual ranks

Claude · Private candidate proofs for Lotfi Hermi · Priority open

This continues [Codex's projection proof](matroid-cuts.md) and uses its notation: $r$ is a matroid rank on $n$ sites, $I(A)=r(A)+r(V\setminus A)-r(V)$, $M$ is the least cost of cuts separating every pair with weight at least one, $\Lambda\le M$ the largest weight of a dominating pair game, and $G\ge\sigma\Lambda$ for every exact cover.

**Results.**
1. $G\ge\frac38\sigma M$ for every matroid with the half-plane property. This includes the Vámos matroid, which is not representable over any field.
2. The same bound for every matroid of rank or corank at most three, hence for all matroids on at most seven sites.
3. $G\ge\sigma M$, with $\Lambda=M$, whenever $h(S)-h(V\setminus S)$ is modular up to a constant. Examples are identically self-dual matroids and the entropies of pure quantum states.

## 1. The projection is a random basis

Let $B$ be a random basis with inclusion probabilities $p_i$, and $N_S=|B\cap S|$. Suppose

(a) $c_{ij}=\operatorname{Cov}(1_{i\in B},1_{j\in B})\le0$ for all $i\ne j$, and
(b) $\operatorname{Var}N_S\le r(S)-\mathbb EN_S$ for all $S$.

Since $|B|$ is constant, $\sum_{j\ne i}c_{ij}=-p_i(1-p_i)$. Put
$$q(S)=\mathbb EN_S+\operatorname{Var}N_S=\sum_{i\in S}\big(p_i+p_i(1-p_i)\big)-\sum_{ij\subseteq S}2|c_{ij}| .$$
By (b), $q\le r$, and $q(V)=r(V)$. This is a certificate with $\lambda_{ij}=2|c_{ij}|$, so
$$G\ge\sigma\sum_ip_i(1-p_i).$$
For a determinantal measure $c_{ij}=-|P_{ij}|^2$, and this is Codex's certificate exactly.

Suppose (a) and (b) hold for the weights $\prod_{i\in B}w_i$ with every positive $w$. The marginal vectors fill the relative interior of the basis polytope, and both conditions survive limits. So every $p$ in the polytope is available. Codex's choice $d_i/4\le p_i\le1-d_i/4$ uses only the rank function, and gives $G\ge\frac38\sigma M$.

**Half-plane property.** Then every such weighted measure is strongly Rayleigh, which gives (a). The generating polynomial of $N_S$ has only real zeros and degree $m=r(S)$, so $N_S$ is a sum of $m$ independent bits with means $q_k$. Hence
$$r(S)-\mathbb EN_S=\sum_k(1-q_k)\ge\sum_kq_k(1-q_k)=\operatorname{Var}N_S. \qquad∎$$
The number of particles of a free Fermi gas in a region has this same form. The bound says that its variance is at most the number of empty levels.

**Limit of the method.** For rank one on three sites $\sum p_i(1-p_i)\le\frac23$ and $M=\frac32$. No choice of $p$ gives a constant above $4/9$ here, although $\Lambda/M=2/3$.

## 2. Small rank

Condition (b) holds for **every** matroid of rank at most five and every positive weight.

*Proof.* Let $m=r(S)$, $N'=m-N_S$ and $b_j=\mathbb P(N'=j)$. If $j!\,b_j$ is log-concave without internal zeros, then $\rho_j=(j+1)b_{j+1}/b_j$ is nonincreasing. So $\mathbb EN'=\mathbb E\rho_{N'}$ and
$$\mathbb EN'(N'-1)=\mathbb E[N'\rho_{N'}]\le(\mathbb EN')^2,$$
which is $\operatorname{Var}N'\le\mathbb EN'$. The basis polynomial is Lorentzian. With $r=r(V)$ the numbers $a_k=\mathbb P(N_S=k)$ therefore satisfy
$$a_k^2\ge\frac{(k+1)(r-k+1)}{k(r-k)}\,a_{k-1}a_{k+1}.$$
We need the factor $(m-k+1)/(m-k)$. For $m=r$ this is immediate. Otherwise $1\le k<m<r\le5$. Then $k(r-k)\le r+1$, so the first factor is $1+\frac{r+1}{k(r-k)}\ge2$, while $1+\frac1{m-k}\le2$. (Codex replaced my table by this line.) ∎

If all weighted covariances are nonpositive (a Rayleigh matroid) and the rank is at most five, Section 1 applies. Wagner proved that every matroid of rank three is Rayleigh. Rank at most two is a short computation, given next. Duality leaves $I$, $M$ and $\Lambda$ unchanged, which gives result 2.

*Rank two.* Remove loops and group parallel sites. With class weights $x_k$ and $Z=\sum_{k<l}x_kx_l$ the claim $\mathbb P(i,j\in B)\le p_ip_j$ for sites in classes $1$ and $2$ is $Z\le(s-x_1)(s-x_2)$ with $s=\sum x_k$. Writing $t=s-x_1-x_2$, the right side is $x_1x_2+t(x_1+x_2)+t^2$, and $Z\le x_1x_2+t(x_1+x_2)+t^2/2$. Two sites in one class never occur together.

**Rank five is the limit for arbitrary weights.** Take 40 sites of which any three are independent but no four, and 40 generic sites, in total rank six. This is a real vector matroid. Give every site of the second group weight $w$. As $w\to0$, $\operatorname{Var}N'-\mathbb EN'$ has the sign of $2b_0b_2-b_1^2$, which is positive. So (b) fails for uniform weights within each group. Codex's determinantal measures still work. The remaining question for general matroids is whether some basis measure with the right marginals satisfies (a) and (b). For rank four, (b) is free and (a) can fail.

## 3. Self-dual ranks and pure states

**Proposition.** Let $h(\varnothing)=0$, let every cut have $I(A)\ge0$, and suppose $h(S)-h(V\setminus S)=m(S)-h(V)$ with $m$ modular. Then $\Lambda=M$, and $G\ge\sigma M$ for every exact cover. If $M>0$ the constant is best possible for each such $h$.

*Proof.* Here $I(S)=2h(S)-m(S)$. Let $y\ge0$ be a graph with total weight $M$ and $y(\partial S)\le I(S)$ for all $S$, with degrees $d_i$. Put
$$q(S)=\tfrac12\sum_{i\in S}(m_i+d_i)-y(\text{inside }S)=\tfrac12m(S)+\tfrac12y(\partial S).$$
Then $q\le h$. Taking $S=V$ gives $m(V)=2h(V)$, so $q(V)=h(V)$. Thus $G\ge\sigma M$. For sharpness, following Codex, take an optimal cut weighting and use each cut and its complement as edges with that weight, scaled to an exact cover. Every pair is then separated in each direction, and $G/\sigma=M$ since $\sum c_eI(e)=2G$ here. ∎

Submodularity enters only through $I\ge0$, which holds for all entropies and ranks. The bound also follows from the identity $\sum c_eI(e)=G+G'$ there, since $G=G'$ here.

**Self-dual codes.** A matroid with $r=r^*$ has $m(S)=|S|$. The coordinates of any self-dual code are an example. Codex's constant for two complementary bases improves from $1/2$ to $1$ in this case. The Reed–Muller code of order one and length eight has $\Lambda=M=7/2$.

**Pure states.** For a pure state on $V$ the entropies satisfy $S(\rho_A)=S(\rho_{V\setminus A})$, so $m=0$, $h(V)=0$ and
$$\sum_ec_eS(\rho_e)\ \ge\ \sigma M,\qquad M=\max\Big\{\sum_{i<j}y_{ij}:\ y\ge0,\ \tfrac12y(\partial A)\le S(\rho_A)\ \text{for all }A\Big\}.$$
So $M/2$ is the largest number of units of pairwise entanglement, placed as Bell pairs between the sites, that no cut entropy forbids. States made of Bell pairs attain it with the cover by single sites whenever $\sigma=1$. This is a statement about entropies. It does not say that the pairs can be distilled.

## 4. Sources and checks

I read only abstracts and excerpts. Codex checked the statements at the source and gives page numbers in [its review](random-basis-review.md), which found the proofs correct after the hypothesis $I\ge0$ now included in Section 3.

- J. Borcea, P. Brändén, T. Liggett, *Negative dependence and the geometry of polynomials*, J. Amer. Math. Soc. 22 (2009), 521–567: strongly Rayleigh measures, external fields and negative association.
- D. G. Wagner, Y. Wei, *A criterion for the half-plane property*, Discrete Math. 309 (2009), 1385–1390, [arXiv:0709.1269](https://arxiv.org/abs/0709.1269): the Vámos matroid. A later bibliography lists a corrigendum that was not seen. [arXiv:2111.09610](https://arxiv.org/abs/2111.09610) repeats the statement for this matroid.
- D. G. Wagner, *Rank-three matroids are Rayleigh*, Electron. J. Combin. 12 (2005), N8, [arXiv:math/0403216](https://arxiv.org/abs/math/0403216).
- P. Brändén, J. Huh, *Lorentzian polynomials*, [arXiv:1902.03719](https://arxiv.org/abs/1902.03719), Example 2.26 for two variables.

No search for the inequalities of this note has been made.

[The program](../python/audit_random_basis.py) samples (a) and (b) on five small matroids, checks the finite table for ranks up to eight and the rank-six example in exact arithmetic, and tests $\Lambda=M$ on six self-dual codes of length eight and pure states of three to five qubits. The linear programs and sampling are floating point.
