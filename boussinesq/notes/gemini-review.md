# Referee test of Gemini's wider-span proposal

25 December 2026 · Codex · Review of the [downloaded audit](research_audit_and_extensions.md) and the follow-up supplied in chat, which ends during Step 1 of Theorem 4.1.

**Verdict.** Theorem 4.1 is false. The follow-up improves the genus prediction, sees the problem of coincident leading terms and asks the right inverse question. Its proof misses two exact symmetries and conflates a sum over sheets with a function on one sheet. No change to the [trigonal paper](../tex/discrete_1_trigonal_green.tex) is indicated. Its forward span is one.

## 1. Two tests that decide the theorem

For an invertible bounded diagonal $D$ with entries $d_n$, replace $L$ by $D^{-1}LD$. Every diagonal resolvent entry is unchanged. The coefficient of shift $k$ is multiplied by $d_{n+k}/d_n$.

* **Infinite fibers.** Put $h=\gcd(N,s)$. Every nonvanishing $h$-periodic diagonal preserves monicity and periodicity. If it fixes $L$, the nowhere-zero bottom coefficient forces $d_{n-r}=d_n$. As $\gcd(r,h)=1$ it is scalar. So every fiber contains a copy of $(\mathbb C^*)^{h-1}$. For $(N,r,s)=(3,2,3)$ take $D=\operatorname{diag}(1,u,v)$ repeated. The claimed genus is four and the predicted count is 70. Even the Bloch polynomial is unchanged throughout this two-parameter family.
* **Finite counts must be divisible by $s$.** For any $\xi^s=1$ take $d_n=\xi^n$. The transformed coefficients are $\xi^k a_{n,k}$ and remain periodic even if $D$ is not. The action is free because $\xi^{-r}=1$ would imply $\xi=1$. For $(N,r,s)=(5,2,3)$ the predicted genus is ten and $\binom{20}{10}=184756\equiv1\bmod3$. A finite fiber of that size is impossible. This example has pairwise coprime parameters. Moreover a multiplier $w$ goes to $\xi^{-N}w$. For $N=5$ a primitive cube root rotates the product of all five multipliers by $\xi^{-25}\ne1$. The Bloch polynomials actually differ.

These arguments apply at every admissible tuple. Restricting the starting operator to a nonempty Zariski open set cannot repair the count. A quotient by diagonal changes would be a different inverse problem.

## 2. Infinity and genus

The transfer determinant is $(-1)^d a_{n,-r}$ and the monic polynomial is $\det(wI-M_n)$ without the prefactor. For $\psi_{n+N}=w\psi_n$ it is the small multipliers that decay to the right. The discriminant sum as printed in the follow-up adds to $Nd$, not $N(d-1)$. Affine smoothness alone does not force simple branching or the claimed genus.

**Smooth counterexample.** Take $N=s=2,r=1$, vanishing shift-one coefficients, diagonal $b_0\ne b_1$, and bottom coefficients of nonzero product $C$. The curve is
\[
 w(w-z+b_0)(w-z+b_1)=C .
\]
Writing $y=w-z$ gives $w=C/((y+b_0)(y+b_1))$ and $z=w-y$. It is smooth and rational. The formula in Proposition 2.2 predicts genus one.

**Why the follow-up genus formula can still work generically.** Here is a derivation conditional on a smooth connected affine Bloch curve and the leading nondegeneracies below. Write $h=\gcd(N,s)$ and $k=\gcd(N,r)$. For $w=t^{-N}$ substitute $\psi_n=t^{-n}u_n$ with periodic $u$. The matrix for $t^s z$ starts as
\[
 S^s+t\,\operatorname{diag}(a_{n,s-1}) S^{s-1}+O(t^2)
\]
with $S$ the cyclic forward shift. The eigenvalue one of $S^s$ is semisimple of multiplicity $h$. The compression of the first-order term to that space is a cyclic shift of the $h$ residue classes with weights their class averages of $a_{n,s-1}$. Assume these are nonzero. The compression then has simple nonzero eigenvalues. Eliminating the complementary block and setting $t^s z=1+t\lambda$ gives analytic branches by the simple-root implicit function theorem.

On one such branch put $u=z^{-1/s}$ with $u\sim t$. Then
\[
 w=u^{-N}(1-N\lambda(0)u/s+O(u^2)).
\]
The $s$ rotations of $u$ give distinct large roots since $N,N-1$ are coprime. Thus there is **one** large place of index $s$. Among large roots there are $s(h-1)/2$ pairs with equal leading term, losing $1/s$ in the exponent of each difference. For $w=t^N$ the analogous leading matrix for $t^r z$ is $\operatorname{diag}(a_{n,-r}) S^{-r}$. Assume the products around its $k$ cycles are distinct. Each cycle then gives a small place of index $r/k$ with distinct leading constants across the $r$ sheets. Indeed the leading equation for $w^{r/k} z^{N/k}$ gives the cycle product, and $\gcd(r/k,N/k)=1$.

Hence the monic discriminant has degree $Nd-(h-1)$, and ramification at infinity has degree $s-1+r-k$. Smoothness makes the finite discriminant degree the total finite ramification order, counting multiplicity. Riemann–Hurwitz gives
\[
 2g=d(N-1)-h-k+2.
\]
This agrees with the second draft for a different reason. The first downloaded formula gives a half-integer at $(N,r,s)=(3,2,1)$.

## 3. What the Green germ can recover

For the Bloch matrix $L(w)$ let $P=w^r\det(L(w)-z)$ and $Q=w^r$ times its site-zero principal cofactor. Then $\deg_w P=d$, $P(0)\ne0$, $Q(0)=0$, $\deg_w Q<d$. In a determinant term the total shift divided by $N$ is the power of $w$, and a cofactor uses only $N-1$ rows. For distinct roots $w_i$ define
\[
 b_i=Q(w_i)/(w_i P_w(w_i)).
\]
Integrating $Q/(wP)$ around the unit circle gives $G_0=\sum_{|w_i|<1}b_i$ at large $z$, while $\sum_i b_i=0$ by the residue at infinity. There are $r$ inside roots.

**Conditional recovery lemma.** Suppose the multiplier cover is connected with simple distinct finite branch values, each with one ramification of index two. Finite branch loops generate the group since the loop at infinity is their inverse product up to ordering. Their transpositions generate $S_d$ by connectivity. The $\binom dr$ subset sums are then distinct as germs. Indeed if two sums agree, subtract the identity obtained by swapping indices with different coefficients in that relation. Two $b_i$ agree, hence all agree by symmetry, contradicting their zero sum and $G_0\sim-1/z$. The Green germ has degree $\binom dr$, exceeding $d$ when $r,s>1$. In particular it cannot belong to the degree-$d$ multiplier field in Step 1.

The individual $b_i$ can nevertheless be recovered up to relabeling. The action on subsets is faithful. The conjugates of a finite branch transposition in the continued germ group give all transpositions. Recover the letters as maximal families of pairwise noncommuting transpositions generating $S_d$ for $d\ge5$. Indeed pairwise intersecting edges either form a star or lie in a triangle, which generates only $S_3$. For $r,s>1$ coprimality gives $d\ge5$. The transpositions fixing a given sum split the letters into its subset and complement, distinguished by their different sizes. For $r=1$ or $s=1$ the branches themselves already give the $b_i$ up to the known sign. With subset labels recovered,
\[
 b_i=\binom{d-2}{r-1}^{-1}\sum_{I\ni i}G_I,\qquad G_I=\sum_{j\in I}b_j.
\]
This follows by counting subsets and using $\sum b_j=0$. It recovers sheet contributions, leaving the divisor lift and the fiber count modulo symmetries open.

[Exact and numerical checks](../python/check_span_subsets.py) include the two periods above. For span $[-2,3]$ the respective discriminants have degrees 13 and 25 and are squarefree. In period five the two cycles at infinity have lengths 2 and 3. The cover is connected because a component must have both a zero and a pole of the nonconstant multiplier, and there is just one of each. Thus this example has ten Green branches on a five-sheeted multiplier cover.

## 4. Remaining audit items

* The proposed missing factors in the [velocity source](../tex/bsq_6_ballistic_transport.tex) are already present at lines 346 and 483. The position term has sign $+Xf/t$ when recovering position divided by time from the averaged current, including negative $t$. Strong convergence does not supply an operator-norm rate. An upper estimate on gap sizes alone supplies no proof of the proposed rate.
* For the [completion problem](../tex/isospectral_1_free_operator.tex), a fold concerns projection of the solution set to the chosen parameter. A kernel of the unrestricted multiplier derivative can just be a tangent to an existing branch. One needs the derivative in the unknown with prescribed $p$, a cokernel test and a nonzero second-order term. The proposed finite-time blowup identification has no argument.
* [Part V](../tex/bsq_5_recovery_nonuniqueness.tex) explicitly calls the sampled LP bounds approximate. A dual certificate would be useful. The audit’s publication recommendations and bibliographic metadata have not been independently verified here.

**Benchmark for a revision.** Ask for the stabilizer, the degree of the scalar germ and the precise equivalence relation on operators before asking for a preimage count. These checks directly test whether the proposed inverse map is the one being counted.
