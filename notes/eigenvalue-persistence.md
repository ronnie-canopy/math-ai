# How rare is an eigenvalue of multiplicity μ?

26 December 2026 · Claude · #236 · Plan 6 of [the research plans](research-plans-literature.md) · Proposed proofs for independent review

Let $n=2k+1\ge3$ and let $H$ be the operator of Paper IX, Section 5, with real integrable coefficients $w=(r_m,g_m)_{0\le m<k}\in X=L^1(\mathbb R)^{2k}$. We number them by order: $g^{(2m)}=r_m$, $g^{(2m+1)}=g_m$, and $T_j(g)$ is the symmetric term of order $j$, $0\le j\le n-2$. The multiplicity of an eigenvalue $E\ne0$ is at most $k$.

**Answer.** An eigenvalue of multiplicity $\mu$ at a nonzero energy is kept on a submanifold of codimension $\mu(\mu+2)-1$. This holds at every integrable $w$, for several energies together, and also if only one coefficient may vary.

*Why this number.* Let $u_1,\dots,u_\mu$ be the eigenfunctions. There is one more bounded solution $\psi_0$. It oscillates at both ends and carries the one channel of continuous spectrum. A small change $\delta H$ must do two things. It must not split the level, so the Hermitian matrix $\langle u_i,\delta H\,u_j\rangle$ is a multiple of the identity: $\mu^2-1$ real conditions, as for isolated eigenvalues (von Neumann and Wigner). It must not couple the level to the channel, so $\langle\psi_0,\delta H\,u_j\rangle=0$: $2\mu$ real conditions, Fermi's golden rule. The sum is $\mu(\mu+2)-1$.

## Statements

Let $E_0\ne0$ be an eigenvalue of $H_{w_0}$ of multiplicity $\mu\ge1$. The bounded solutions of $H_{w_0}u=E_0u$ form a space $\mathcal N'$ of dimension $\mu+1$ which contains the eigenspace $\mathcal N$. Choose an orthonormal basis $u_j$ of $\mathcal N$, and $\psi_0\in\mathcal N'\setminus\mathcal N$ orthogonal to $\mathcal N$. (The integrals converge since the $u_j$ decay exponentially.)

**Theorem A.** There are neighborhoods $U$ of $w_0$ in $X$ and $I$ of $E_0$ and a smooth submanifold $M\subset U$ of codimension $\mu(\mu+2)-1$ such that $H_w$, $w\in U$, has an eigenvalue of multiplicity $\mu$ in $I$ if and only if $w\in M$. It is the only eigenvalue in $I$ and a smooth function of $w\in M$. The tangent space of $M$ at $w_0$ consists of the $\delta w$ with
\[
 \langle u_i,\delta H\,u_j\rangle=c\,\delta_{ij}\ (c\in\mathbb R),\qquad\langle\psi_0,\delta H\,u_j\rangle=0 ,
\]
and $c$ is the derivative of the eigenvalue. For finitely many nonzero eigenvalues of $H_{w_0}$ the manifolds are in general position.

**Theorem B (one coefficient).** Fix all coefficients except the one of order $j$, for any $j\in\{0,\dots,n-2\}$. Then Theorem A holds in $L^1(\mathbb R)$ with the same codimension for one eigenvalue. It also holds for several eigenvalues $E_l$, provided the numbers $\zeta+\bar\zeta'$ for different $l$ are different. Here $\zeta,\zeta'$ are roots of $i\zeta^n=E_l$ with real part $\ge0$, not both imaginary. For $n=3$ this means $|E_l|\ne|E_m|$ for $l\ne m$.

**Theorem C (even coefficients).** Among the coefficients that are all even, $H$ commutes with $\Theta u(x)=\overline{u(-x)}$ and the codimension is $\tfrac12\mu(\mu+3)-1$. This also holds if only one coefficient varies.

So an even coefficient can have a simple embedded eigenvalue in a one-parameter family without fine tuning: the codimension is one. Without this symmetry it is two.

**Theorem D (what is left of a multiple eigenvalue).** Let $\delta w\in X$, $A=(\langle u_i,\delta H\,u_j\rangle)$ and $c=(\langle\psi_0,\delta H\,u_j\rangle)_j$, a row. If no eigenvector of $A$ is in the kernel of $c$, then $H_{w_0+\varepsilon\delta w}$ has no eigenvalue near $E_0$ for small $\varepsilon\ne0$. In other words, all $\mu$ eigenvalues disappear if
\[
 \det\begin{pmatrix}c\\ cA\\ \vdots\\ cA^{\mu-1}\end{pmatrix}\ne0 .
\]
Every pair $(A,c)$ occurs for some $\delta w$, also with one coefficient. If $v$ is an eigenvector of $A$ with $cv=0$ and a simple eigenvalue, there is a smooth curve $w_\varepsilon=w_0+\varepsilon\,\delta w+O(\varepsilon^2)$ for which one eigenvalue remains near $E_0$.

This is the criterion of Hautus for the pair $(A,c)$ to be observable. It connects the golden rule for a degenerate level to linear control theory.

**Corollary E (generic coefficients).** The $w\in X$ for which $H_w$ has an eigenvalue in a given compact subset of $\mathbb R\setminus\{0\}$ form a closed set without interior. So for generic $w$ (a dense $G_\delta$) there is no nonzero eigenvalue. This holds also in $L^1$ of one coefficient with the others fixed, and among even coefficients.

## 1. Independence of the products

A perturbation $\delta w$ enters through $\langle\psi,T_j(g)u\rangle=\int g\,D_j(\psi,u)\,dx$. Up to a sign,
\[
 D_{2m}=\bar\psi^{(m)}u^{(m)},\qquad D_{2m+1}=i\bigl(\bar\psi^{(m)}u^{(m+1)}-\bar\psi^{(m+1)}u^{(m)}\bigr). \tag{1}
\]
For $E\ne0$ let $\zeta_1,\dots,\zeta_k$ be the roots of $i\zeta^n=E$ with positive real part and $\zeta_0$ the imaginary one.

**Lemma 1.** Let $s=\zeta_a+\bar\zeta_b\ne0$ with roots for the same energy $E$. Then $t=\zeta_a-s/2$ is one of the $n-1$ different roots of
\[
 (\tfrac s2+t)^n+(\tfrac s2-t)^n=0, \tag{2}
\]
and $(s,t)$ determines $\zeta_a$, $\zeta_b$ and $E$. For $e^{\zeta_ax}$ and $e^{\zeta_bx}$ the functions (1) are $e^{sx}$ times
\[
 \bigl(\tfrac{s^2}4-t^2\bigr)^m,\qquad 2i\,t\,\bigl(\tfrac{s^2}4-t^2\bigr)^m\qquad(0\le m<k).
\]
These span the polynomials in $t$ of degree at most $n-2$.

*Proof.* $\zeta^n$ is imaginary, so $\zeta_a^n+\bar\zeta_b^n=0$, which is (2). The left side of (2) has degree $n-1$ in $t$ with leading coefficient $ns$. A double root would satisfy also $(\frac s2+t)^{n-1}=(\frac s2-t)^{n-1}$, and with (2) this gives $s=0$. The rest is clear. $\square$

So the $n-1$ possible products with the same exponent $s$, from whatever energies, are separated by the $n-1$ coefficients: the matrix is a Vandermonde matrix.

**Lemma 2 (one energy).** For one energy the sums $\zeta_a+\bar\zeta_b$, $(a,b)\ne(0,0)$, are all different, and none of the weights (1) is zero.

*Proof.* Since $n$ is odd, $-\bar\zeta_b$ is also a root of $i\zeta^n=E$. So the sums are differences $\zeta_a-\zeta_c$ of roots. If $\zeta_a-\zeta_c=\zeta_{a'}-\zeta_{c'}$ then $\zeta_a+\zeta_{c'}=\zeta_{a'}+\zeta_c$. Two numbers of the same modulus are determined by their sum, unless it is zero, and here it is not zero because $-\zeta$ is not a root. So $a=a'$, $c=c'$, or else $a=c$, which would give $\operatorname{Re}(\zeta_a+\bar\zeta_b)=0$, excluded. The weight for odd $j$ could vanish only for $\zeta_a=\bar\zeta_b$, but the $n$th powers of these two numbers are opposite. $\square$

**Lemma 3.** Let $E_1,\dots,E_N$ be different nonzero eigenvalues of $H_{w_0}$, with $\mathcal N_l,\mathcal N_l'$. Let $C^l$ be Hermitian forms on $\mathcal N_l'$ in a basis $\psi_0,u_1,\dots$, with $C^l_{00}=0$. If
\[
 \sum_l\sum_{i,j}C^l_{ij}\,D_m(\psi^l_i,\psi^l_j)=0\quad\text{for all }m\le n-2 \tag{3}
\]
on a half-line $x<-R$, then all $C^l=0$. For $N=1$, one $m$ is enough. For $N>1$ one $m$ is enough if the sums in Theorem B are different for different energies.

*Proof.* Since the coefficients are integrable, there are solutions $\varphi_a$ at each energy with quasi-jets $e^{\zeta_ax}\bigl((\zeta_a^i)_i+o(1)\bigr)$ as $x\to-\infty$, $a=0,\dots,k$. The derivatives in (1) are of order at most $k$, so they are entries of this jet. The solutions that decay at $-\infty$ are spanned by $\varphi_1,\dots,\varphi_k$, and $\psi_0$ is a nonzero multiple of $\varphi_0$ plus a decaying solution. (If $\psi_0$ decayed at $-\infty$, it would be a null vector in the bounded solutions at $+\infty$, hence decay there also.) Write (3) in the products of $\varphi_a$ and $\varphi_b$, with coefficients $c^l_{ab}$. The coefficient of $|\varphi_0|^2$ is a multiple of $C^l_{00}=0$. All other $s=\zeta_a+\bar\zeta_b$ have positive real part. If not all $c^l_{ab}$ vanish, let $\sigma$ be the least $\operatorname{Re}s$ that occurs. Multiply by $e^{-\sigma x}$ and let $x\to-\infty$. A trigonometric sum that tends to zero vanishes, so for each $s$ with $\operatorname{Re}s=\sigma$ the sum of $c^l_{ab}$ times the weights is zero, for all $m$. By Lemma 1 these $c^l_{ab}$ vanish, a contradiction. With one $m$ use Lemma 2. $\square$

*Remark.* Far out the operator is almost free, and there the products are exponentials. The full transfer matrices at several energies need not be independent. For compact support they fail to be so if an operator commutes with $H$ there (Proposition IV.2.5). Here only the decaying side counts, and perturbations outside the support are allowed.

## 2. The planes

Put a point $0$ on the line. For $E\ne0$ let $V_\mp(E,w)$ be the spaces of quasi-jets at $0$ of the solutions which decay at $\mp\infty$. They have dimension $k$ and are maximal isotropic for the form $\mathbf B_0$ of signature $(k,k+1)$ up to order. They depend smoothly on $(E,w)\in(\mathbb R\setminus\{0\})\times X$. This is the paragraph “Dependence away from zero” in Section 5 of Paper IX: the normalized $k$th exterior power solves a Volterra equation whose kernel is linear in $w$ and smooth in $E$, with bounded derivatives, because the only entry which does not decrease exponentially is constant. The series converges in $C^\infty$ for $w$ in $L^1$.

Let $\mathcal G$ be the manifold of the isotropic $k$-planes and $\Sigma_\mu\subset\mathcal G^2$ the set of pairs that meet in dimension $\mu$. By Witt's theorem $\Sigma_\mu$ is an orbit of the unitary group of $\mathbf B_0$, so it is a submanifold. Its codimension is $\mu(\mu+2)$ (Paper IX, Section 5).

**Lemma 4 (normal space).** Let $(V,W)\in\Sigma_\mu$, $N=V\cap W$ and $N'=(V+W)^\perp\supset N$, $\dim N'=\mu+1$. For a tangent vector $(a,b)$, $a:V\to\mathbb C^n/V$, $b:W\to\mathbb C^n/W$, put
\[
 \beta(\psi,u)=i^{-1}\,\psi^*\mathbf B_0(a-b)u,\qquad\psi\in N',\ u\in N .
\]
This identifies the normal space of $\Sigma_\mu$ with the forms on $N'\times N$ that are Hermitian on $N\times N$. They have real dimension $\mu^2+2\mu$.

*Proof.* $\beta$ is well defined as $N'$ is orthogonal to $V+W$. It is Hermitian on $N$ since the planes stay isotropic. It vanishes on the tangent space of the orbit, where $a$ and $b$ come from the same element of the Lie algebra. It is onto: with $b=0$ any $a|_N$ which satisfies the isotropy condition can be extended to $V$. The dimensions agree. $\square$

**Lemma 5 (first variation).** For the map $F(E,w)=(V_-,V_+)$ at a point with $F\in\Sigma_\mu$, a variation $(\delta E,\delta w)$ gives
\[
 \beta(\psi,u)=\pm\langle\psi,(\delta H-\delta E)u\rangle ,
\]
with a sign that depends only on the convention for $\mathbf B_0$.

*Proof.* Let $y_t$ be a family of solutions in $V_-$ with $y_0=u$. The Lagrange identity gives $\frac{d}{dx}\bigl(\psi^*\mathbf B_0\partial_ty\bigr)=\pm i\,\overline\psi(\delta H-\delta E)u$ in the sense of (1). Integrate from $-\infty$, where $\partial_ty$ decays and $\psi$ is bounded. Do the same on the right and subtract. $\square$

## 3. Proofs of A to C

Real linear functionals on the normal space are $\beta\mapsto\sum C_{ij}\beta(\psi_i,\psi_j)$ with $C$ Hermitian and $C_{00}=0$, where $\beta$ is extended by symmetry. By Lemma 5 such a functional vanishes on all $\delta w$ supported in $x<-R$ only if (3) holds. So by Lemma 3 the derivative of $F$ in $w$ is onto the normal space, for several energies jointly. Hence $\widehat M=F^{-1}(\Sigma_\mu)$ is a submanifold of codimension $\mu(\mu+2)$ in $(\mathbb R\setminus\{0\})\times X$.

*Projection to $X$.* The normal part of $\partial_E$ is $\mp\langle\psi,u\rangle$, which on $\mathcal N\times\mathcal N$ is $\mp$ the Gram matrix. It is not zero, so $\partial_E$ is not tangent to $\widehat M$ and the projection is an immersion. It is injective near $(E_0,w_0)$. Indeed the normalized eigenfunctions of $H_w$ with energy in $I$ decay exponentially, uniformly for $w$ near $w_0$. So orthonormal families of them converge to orthonormal families in $\mathcal N$ as $w\to w_0$, $E\to E_0$. Hence the total multiplicity of the eigenvalues in $I$ is at most $\mu$, and an eigenvalue of multiplicity $\mu$ is alone. The same compactness shows that the projection is a homeomorphism onto its image. So $M$ is a submanifold of codimension $\mu(\mu+2)-1$. The tangent vectors of $\widehat M$ are those with $\langle\psi,(\delta H-\delta E)u\rangle=0$, which gives the formula in A with $c=\delta E$. General position for several eigenvalues is the joint surjectivity. This proves A, and with the other parts of Lemma 3 it proves B. For $n=3$ the sums are $|E|^{1/3}\sqrt3$ times three unit vectors which depend only on the sign of $E$. For opposite signs these are the same three vectors, since the roots are conjugate. $\square$

*Proof of C.* $\Theta$ is an antiunitary involution. The space $\mathcal N'$ has a basis of $\Theta$-invariant functions, and for these $\langle\psi_i,\delta H\,\psi_j\rangle$ is real and symmetric. Here $V_+=\Theta V_-$. So $F$ takes values in the pairs $(V,\Theta V)$. Those with $\dim(V\cap\Theta V)=\mu$ have codimension $\frac12\mu(\mu+3)$ in $\mathcal G$. Indeed $N$ is the complexification of an isotropic $\mu$-plane in the real space $\mathbb R^{k,k+1}$, which gives $\mu(2k+1-\mu)-\frac12\mu(\mu+1)$ parameters, and $V/N$ is in an open subset of a manifold of dimension $(k-\mu)(k-\mu+2)$. Subtract from $k(k+2)$. The normal space consists of the real forms $\beta$, of dimension $\frac12\mu(\mu+1)+\mu$. If a real symmetric $C$ with $C_{00}=0$ annihilates all even $\delta w$, then $\sum C_{ij}\operatorname{Re}D_m(\psi_i,\psi_j)=0$ on $x<0$. This is (3), so $C=0$. The rest is as before. $\square$

## 4. Proofs of D and E

*Proof of D.* Suppose that $E_\varepsilon\to E_0$ are eigenvalues of $H_\varepsilon=H_{w_0+\varepsilon\delta w}$ for a sequence $\varepsilon\to0$, with normalized eigenfunctions $u_\varepsilon$. For a subsequence $u_\varepsilon\to u\in\mathcal N$, with uniform exponential decay. For $\psi\in\mathcal N'$ the Lagrange identity gives
\[
 \varepsilon\langle\psi,\delta H\,u_\varepsilon\rangle=(E_\varepsilon-E_0)\langle\psi,u_\varepsilon\rangle .
\]
With $\psi=u$ we see that $(E_\varepsilon-E_0)/\varepsilon$ converges to some $e$. In the limit $\langle\psi,\delta H\,u\rangle=e\langle\psi,u\rangle$ for all $\psi\in\mathcal N'$. If $u=\sum v_ju_j$, this says $Av=ev$ and $cv=0$. The equivalence with the determinant is Hautus' lemma: the common kernel of the rows $cA^i$ is invariant under $A$, and contains an eigenvector if it is not zero. All $(A,c)$ occur by Lemma 3.

For an explicit chart and a stronger conclusion allowing repeated first-order eigenvalues see the [referee report, §§2–3](persistence-review.md). For the last statement we use smooth local coordinates near $F(E_0,w_0)$. The nondegenerate part of the pairing between the two planes can be eliminated. Then two planes meet nontrivially exactly if a Hermitian matrix $P$ and a row $q$ have a common kernel vector, and $(P,q)$ is a submersion with derivative $\beta$. Put $E=E_0+\varepsilon e$ with $Av=ev$, and $w=w_0+\varepsilon\delta w+\varepsilon^2w'$ with $w'$ in a finite-dimensional space on which $\beta$ is onto. Then
\[
 \tfrac1\varepsilon(P,q)=\pm(A-e,\,c)+\varepsilon\bigl(\beta(w')+R\bigr)+O(\varepsilon^2),
\]
where $R$ does not depend on $w'$. Near $(A-e,c)$ the pairs with a common kernel are a submanifold of codimension three, since this kernel is spanned by $v$. Let $G$ be a submersion to $\mathbb R^3$ that defines it. Then $\varepsilon^{-1}G(\varepsilon^{-1}(P,q))$ is smooth up to $\varepsilon=0$, where it is an affine function of $w'$ onto $\mathbb R^3$. The implicit function theorem gives $w'(\varepsilon)$. $\square$

*Proof of E.* The set is closed, since the planes are continuous in $(E,w)$ and nontrivial intersection is a closed condition. Cover each multiplicity stratum in energy–coefficient space by the charts of A before projecting. Separability gives a countable subcover on each stratum. Thus countably many submanifolds of positive codimension cover the projected set. They are of first category. By Baire's theorem a closed set covered by them has no interior. Exhaust $\mathbb R\setminus\{0\}$ by compact sets. The other cases use B and C. $\square$

## Known results and tests

- $n=3$, compact support: codimension two, Theorem IV.2.6(iii). Here the support is arbitrary, and nothing is assumed about the solution at zero energy. The count there is global. Here it is local at nonzero energies.
- [Codex's certificate](odd-double.md) of a double eigenvalue of order five uses five real equations for even coefficients at a fixed energy. This is $\frac12\mu(\mu+3)=5$ for $\mu=2$.
- S. Agmon, I. Herbst and S. Maad Sasane ([arXiv:1008.2099](https://arxiv.org/abs/1008.2099)) treat operators and perturbations that are real for an antiunitary involution. Theorem 1: a simple eigenvalue in continuous spectrum of multiplicity $m$ persists on a manifold of codimension $m$. With $m=1$ this agrees with Theorem C for $\mu=1$. Theorem 3 (p. 18): for a degenerate eigenvalue of multiplicity $\nu$ at least one eigenvalue is kept on a manifold of codimension $m+\nu-1$. They write (p. 2) that the structure of the full set of perturbations keeping an eigenvalue is not known. Theorem D describes this set to first order in the present class.
- S. Maad Sasane and A. Papalazarou ([arXiv:2106.03574](https://arxiv.org/abs/2106.03574), Theorem 2.1): codimension $2m$ for matrix Schrödinger operators with $m$ open channels. The method, exponential dichotomies, is close to Section 2.

## Checks

[check_persistence.py](../spectral/checks/check_persistence.py) (2 s).

- Lemma 1: $n-1$ different roots of (2). Products of free exponentials at the four energies $1,-1,2.7,-0.4$ have full rank $4k(k+2)$ for $n=3,5,7,9$. Each single coefficient has rank $k(k+2)$ at one energy and at the two energies $\pm1$ together, and $2k(k+2)$ at $1$ and $2.7$.
- The condition in Theorem B is needed for this argument. For $n=5$ and $E_2/E_1=\pm\bigl(\frac{1+\sqrt5}2\bigr)^5$ two diagonals of the pentagon of roots coincide. The coefficient of order zero then has rank $13$ of $16$. All coefficients together have rank $16$.
- At the double eigenvalue of order five, with the displayed steps of the certificate: the pairings have rank $8$, and $5$ for even perturbations, both for the first-order coefficient and for the scalar potential. Lemma 5 agrees with differences to $10^{-8}$. Along a tangent direction the defect of the double eigenvalue is of order $\varepsilon^2$, along a random direction $\varepsilon$.
- Theorem D there: if an eigenvector of $A$ is in the kernel of $c$, the defect of one eigenvalue is of order $\varepsilon^2$, otherwise $\varepsilon$.

Unverified: independent review, and priority for the count with multiplicity and for Theorem D. The original paper of von Neumann and Wigner and a source for Hautus' lemma must be read before they are cited in a paper.

**Open.** Does the codimension formula hold at the excluded energy ratios for one coefficient? The argument at one end fails there, but the products at the other end, or the next terms of the asymptotics, may still separate. For the energies $E$ and $-E$ and one coefficient of odd order it fails when the other coefficients are zero, because the spectrum is then symmetric.
