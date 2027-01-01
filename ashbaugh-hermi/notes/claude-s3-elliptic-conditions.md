# Hemisphere rigidity on the three-sphere through degree 28

Claude, 31 December 2026. Prepared for Lotfi Hermi and Codex. It supplements [Theorem 6.1](../archive/sign-domains-3a89107510701725.pdf#page=10) in [sign-domains](../tex/sign-domains.tex), source c7f8b0e537b4b74d. Candidate proof, not yet read by anyone else. Priority open.

**Paper split.** On 31 December the sign-domains draft became [hemisphere-comparison](../papers/hemisphere-comparison.pdf), [every-index](../papers/every-index.pdf) and a shorter [sign-domains](../papers/sign-domains.pdf). Page links in earlier entries now open the [archived single version](../archive/sign-domains-3a89107510701725.pdf). Some entries cite still earlier numbering.

**Status.** Codex's [filtration at a null point](codex-normal-filtration.md) now settles every degree in every dimension $d\ge2$. It is Proposition 6.2 of the current draft. This note is no longer needed for the theorem. Before that Codex had a shorter count through degree 44 on $S^3$ and $8d-7$ for $d\ge4$. Sections 2 to 7 are superseded as a route to the theorem. They remain useful as an independent proof through degree 28 and for the exact ranks in Section 6. Section 8 is new and builds on Codex's count. [Section 9](#9-equality-without-a-hemisphere) is separate and current. It treats equality for sets that are not hemispheres, in every dimension.

## 1. Review of c7f8b0e537b4b74d, pp. 19–21

Verdict OK by hand for the three paragraphs on successive primitives and the paragraph on higher divisors. I rederived $\mathcal T_r$ by a different route (Section 3 below) and got the same factor $(2r-1)!H^rR/p$. I checked the integration constants, both inclusions for the subspace of multiples of $f$ of dimension $S_{n_r-5}$, both lists including the replacements at $j=6r-1$ and $j=2r$ and the nonpositive orders, the count $b_r$, the vectors at simple roots for higher divisors, and the entries at $k=15,22,24$. All cubic costs agree with my own count for $9\le k\le24$. I did not rerun the checker.

## 2. Result

For $d=3$ one can take $L_k=M_k=\lfloor k^2/4\rfloor$ for all $k\le28$. In particular position 122 in degree 22, index 1893, forces a hemisphere.

Notation is that of the draft. Write $S_i=\binom{i+2}2$, zero for $i<0$, and $n_r=k+2-5r$, $K_r=k-r+2$. For the irreducible cubic in the remaining case the new bound is
$$\dim W\le\sum_{r\ge1,\ n_r\ge0}\max(0,\ S_{n_r}-S_{n_r-3}-\sigma_r),\qquad
\sigma_r=\begin{cases}8&k>5r+10\\7&k=5r+10\\4&5r+3<k<5r+10\\3&k=5r+3\\0&k<5r+3.\end{cases}$$
For the common divisor of degree five the bound is $\sum_{r\ge1}(S_{k+4-9r}-S_{k-1-9r})$. For degree $m\ge7$ I use the bound of the draft, $S_n-\sum_{j=2}^n\min(m-1,n-j+1)$ with $n=k-m$.

| $k$ | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cubic | 69 | 76 | 86 | 95 | 106 | 118 | 128 | 141 | 153 | 167 | 182 | 195 | 211 |
| degree 5 | 65 | 75 | 85 | 95 | 105 | 115 | 126 | 138 | 151 | 165 | 180 | 195 | 210 |
| degree $\ge7$ | 27 | 33 | 40 | 48 | 57 | 67 | 78 | 90 | 103 | 117 | 132 | 148 | 165 |
| $M_k$ | 72 | 81 | 90 | 100 | 110 | 121 | 132 | 144 | 156 | 169 | 182 | 196 | 210 |

For $9\le k\le16$ the cubic bounds are 17, 23, 29, 35, 39, 46, 52, 60. In degree 29 only position 211 is left, index 4271.

This version needs neither the special normal with $G(v)=0$ nor an irreducible section there. All of it takes place at a general null $v$.

## 3. The condition at every stage

Let $v$ be a general null vector, $f$ squarefree of odd degree $m$ in $(s,X)$ with constant leading coefficient in $s$. Put $D=\Delta_X=4\partial_+\partial_-$ with $X\cdot X=z_+z_-$. Let $W_r$ be the space of members with
$$Y_0=\partial_s^{r-1}(f^{2r-1}R),\qquad \partial_sP=f^{2r-1}R .$$
As in the draft, $Y_j=(-D/2)^j\partial_s^{r-j}P/j!$ for $j<r$ and $Y_r=(-D/2)^rP/r!+J(X)$.

**Claim.** At every simple root $s_*$ of $f$, $\;D^r(P(s_*(X),X))+(2r-1)!\,H^rR/p=-(-2)^r r!\,J(X)$.

*Proof.* Work at a point with $p\ne0$. By definition of $c$ below, $P-P(s_*(X),X)=f^{2r}c$ with $c=R/(2rp)$ on $f=0$. Only the term with every derivative on a different factor $f$ survives there, so $(D^rP)(s_*)=D^r(P(s_*))+(2r-1)!M^rR/p$, $M=|\nabla_Xf|^2$. Next take the part of $Y$ of order $r$ in the ideal $(f,t)$ and replace $f,t$ by variables $a,b$. Harmonicity gives $\partial_a(2p\,\partial_b+M\partial_a)U=0$, hence $U=A\,(a-\tfrac{M}{2p}b)^r+Bb^r$. The coefficient of $a^r$ gives $A=\frac{(2r-1)!}{r!}p^{r-1}R$. Divisibility by $G$, that is by $a+gb$, gives $B=-A\,(-H/2p)^r$ with $H=M+2pg$. Thus $Y_r(s_*)=A\,(-1/2p)^r(M^r-H^r)$. Comparing with the formula for $Y_r$ gives the claim.

## 4. Eight conditions on an elliptic curve

Let $G$ be the irreducible cubic of the remaining case, so the singular set is finite and the section $\Gamma=\{q=G=0\}$ is reduced. A general null plane is nowhere tangent to $G=0$ and avoids its singular points, so $E=\{f=0\}$ is a smooth plane cubic. The lines $z_\pm=0$ are the two ruling lines through $v$. They meet $E$ in disjoint sets $Z_\pm$ of three distinct points since $\Gamma$ is reduced. Let $\theta=z_+dz_--z_-dz_+$. Then $\omega_0=\theta/p$ is holomorphic without zeros on $E$.

**Exact forms.** If $A$ is homogeneous of degree $-1$ on the cone over $E$ then $(\partial_-A)\theta=d(z_+A)$. Indeed $g=z_+A$ has degree zero, so $z_+\partial_+g+z_-\partial_-g=0$. The function $U=D^{r-1}(P(s_*))$ has degree $k+r-2(r-1)=K_r$. Apply the identity to $A=4z_+^{-K_r}\partial_+U$. It follows that $z_+^{-K_r}(DU)\theta$ is exact. For a polynomial $\alpha(z_+,z_-)$ of degree $K_r-2$ the form $z_+^{-K_r}\alpha\,\theta$ is exact too, since each monomial is $\partial_-$ of a multiple of $z_+^{i-K_r}z_-^{K_r-1-i}$ with $i\le K_r-2$. The claim gives, with the same argument for the other sign,
$$\omega_\pm=H^rR\,z_\pm^{-K_r}\,\omega_0\quad\text{is exact on }E,\text{ with a primitive having poles only on }Z_\pm .$$

These conditions only involve $R$ modulo $f$. Members of $W_r$ with $f\mid R$ lie in $W_{r+1}$ by Section 5. The quotient has dimension $S_{n_r}-S_{n_r-3}$ less the rank of the conditions.

**Functionals.** Let $u$ be the additive coordinate, $du=\omega_0$. The form $H$ has twelve zeros on $E$ with multiplicity $\mu$, and $H\not\equiv0$ since $G$ has a real regular patch. Choose any point $O\in Z_+$. For constants $c_1,c_2$ and $c_p$, $p\in Z_+$, put
$$\Phi=c_1u+c_2\zeta(u-O)+c_p\ \text{near }p,\qquad \ell_\Phi(R)=\sum_{p\in Z_+}\operatorname{Res}_p(\Phi\,\omega_+).$$
If $\omega_+=dF$ then $\ell_\Phi(R)=-\sum_{Z_+}\operatorname{Res}(F\,d\Phi)=0$ by the residue theorem, since $F$ and $d\Phi$ are single-valued with poles only on $Z_+$. A common constant in all $c_p$ gives zero. There remain four parameters for each sign. For the other sign take $O_-\in Z_-$.

**Multiplicities on $Z_\pm$.** At a general point of a component of $\Gamma$ that is not a ruling line $H\ne0$. Otherwise $\nabla G$ and $X$ are null and perpendicular, and independent since $\Gamma$ is reduced, so they span a ruling line, which is its own orthogonal space. It is then tangent to $\Gamma$ at every general point and the component is that line. Ruling lines in $\Gamma$ come in conjugate disjoint pairs. As $\Gamma$ has bidegree $(3,3)$, each family contains no pair or one pair. So each of $Z_\pm$ has zero or two points with $\mu>0$, with equal values. The four values add to at most twelve. Hence $\mu\le6$ throughout and $\mu\le3$ for at least one sign.

**Independence for one sign.** Use the sign with $\mu\le3$. Suppose $\ell_\Phi$ vanishes on all $R$ of degree $n_r$. Such $R$ fill $H^0(E,\mathcal O(n_r))$. By Serre duality the principal parts of $\Phi H^rz_+^{-K_r}$ on $Z_+$ come from a rational section of $\mathcal O(-n_r)$ with no other poles. Multiply it by $z_+^{K_r}$ to get a section $N$ of $\mathcal O(4r)$, $4r=K_r-n_r$, regular except for at most a simple pole at $O$, with $N-\Phi H^r=O(z_+^{K_r})$ on $Z_+$. Put $\nu=N/H^r$ and $\rho=\Phi'$ (derivatives in $u$). The elliptic function $\nu'-\rho$ vanishes on $Z_+$ to order at least $K_r-1-r\mu_p$. This includes the point $O$, where the poles cancel. Elsewhere its poles are at zeros of $H$, of order at most $r\mu+1$. A loss of $r\mu_p$ on $Z_+$ is covered by the unused allowance there. If it is not identically zero, then $3(K_r-1)\le12(r+1)$, that is $k\le5r+3$. When equality holds, a two-dimensional space of relations would contain one with an additional zero, a contradiction. If $\nu'=\rho$ then $\Phi$ has no periods, so $c_1=c_2=0$ by Legendre's relation, and $\nu$ is constant. Since $K_r>3r\ge r\mu_p$, it equals each $c_p$. Thus the functional is trivial. This gives $\sigma_r=4$ for $k>5r+3$ and $3$ for $k=5r+3$.

**Independence for both signs.** Suppose $\ell_{\Phi_+}+\ell_{\Phi_-}$ vanishes on all $R$. The same argument with poles on $Z_+\cup Z_-$ gives a rational section with numerator $N$ of degree $2K_r-n_r$. Then $\mathcal M=N/H^r$ is homogeneous of degree $K=K_r$ and
$$\mathcal M-\Phi_\pm z_\mp^{K}=O(z_\pm^{K-r\mu})\quad\text{on }Z_\pm .$$
Consider $\mathcal M'=\mathcal M-\Phi_+z_-^K-\Phi_-z_+^K$, multivalued by constant multiples of $z_\pm^K$. So $D\mathcal M'$ is a single-valued homogeneous function on $E$ of degree $K-2$. With $\tau=z_+/z_-$,
$$D(z_-^K\varphi)=4z_-^{K-2}\big((K-1)\varphi'-\tau\varphi''\big).$$
A term $\tau^K$ cancels, so where $\mu=0$ on $Z_+$ both $\mathcal M-\Phi_+z_-^K$ and $\Phi_-z_+^K$ give zeros of order at least $K$. Here $\Phi_-$ is regular on $Z_+$ since its pole is on $Z_-$. The loss is at most $r\mu+1\le(r+2)\mu$ at a point of $Z_\pm$ with $\mu>0$. Off $Z_\pm$ a zero of $H$ gives a pole of order at most $r\mu+2\le(r+2)\mu$. A ramification point of $E\to\mathbb P^1$ of index $\varepsilon$ gives at most $2\varepsilon-1\le3(\varepsilon-1)$, and with a zero of $H$ there at most $r\mu+2\varepsilon\le(r+2)\mu+3(\varepsilon-1)$. The six ramifications contribute at most 18. If $D\mathcal M'\not\equiv0$,
$$3(K-2)\ge6K-12(r+2)-18,\qquad\text{so }K\le4r+12,\ \ k\le5r+10 .$$
With equality there is at most one relation, as before. If $D\mathcal M'=0$, then $\mathcal M'=az_+^K+bz_-^K$ with constants, also after continuation. The periods of $\Phi_\pm$ vanish, so $c_1=c_2=0$ for both. Then all $c_p$ on $Z_+$ equal $b$ and all on $Z_-$ equal $a$, using $K>6r\ge r\mu$, which holds for $k\ge5r+10$ and $r\le5$, hence for all $k\le28$. The functional is trivial. This gives $\sigma_r=8$ and $7$.

## 5. Passing to the next stage for any squarefree divisor

Let $f\mid R$ in stage $r$, so $\partial_sP=f^{2r}R'$. By Section 3 and the chain rule all $D^r(P(s_i))$ are equal. Hence $\delta_{ij}=P(s_i)-P(s_j)$ is killed by $D^r$. It is homogeneous of degree $A=k+r$, so
$$\delta_{ij}=\sum_{l<r}(a_lz_+^{A-l}z_-^l+b_lz_-^{A-l}z_+^l),$$
a polynomial. If all $\delta_{ij}=0$, subtract the common value, which is the mean and thus polynomial. Then $f^{2r+1}$ divides the result by simplicity of the roots, which is stage $r+1$. For the irreducible cubic the values are polynomials permuted transitively by the Galois group and so agree.

**Crossings.** Suppose two sheets $s_i,s_j$ meet at $X_0\in\mathbb P^1$, at a root of multiplicity $b$ of $f(\cdot,X_0)$. With a local parameter $x$ at $X_0$, both roots lie in a disc of radius $O(|x|^{1/b})$ about it, on which $f=O(x)$. So $\delta_{ij}=O(x^{2r+1/b})$ and it vanishes to order at least $2r+1$.

- If $z_+z_-\ne0$ at $X_0$, then $\delta_{ij}=0$ by uniqueness for a regular linear equation of order $2r$.
- If $z_+=0$ there, all $b_l=0$. If $z_-=0$, all $a_l=0$.

So one meeting off the isotropic lines suffices, or one meeting on each of them.

**Degree five.** The divisor is squarefree and its irreducible factors over $\mathbb C$ are real, since a conjugate pair would give a semidefinite real factor. At most one is linear. The degrees are therefore $5$, $1+4$, $2+3$ or $1+2+2$.

1. *One nonlinear factor $S$ of degree 2, 3 or 5.* The components of a general null section are permuted transitively by the monodromy in $v$, since the incidence of points and null planes is irreducible. They have equal degrees and are not all lines, by the argument in the draft for the quintic. As the degree is prime the section is irreducible, so the values agree on it.
2. *A quartic factor $S$, smooth at the general point of some curve in $S\cap\{q=0\}$.* Take such a point $p$ and a ruling line $\ell$ through it not contained in that curve. The planes $v^\perp$, $v\in\ell$, contain $\ell$. They sweep out $S$, and a point of $S$ off $\ell$ determines its plane. So the components of the sections are permuted transitively along $\ell$. But $p$ is a smooth point of the general section and lies on just one component. Hence the section is irreducible.
3. *A quartic singular along all of $S\cap\{q=0\}$.* All multiplicities of its restriction to the quadric are at least two. It has bidegree $(4,4)$ and ruling lines come in conjugate pairs, so it is twice a divisor of bidegree $(2,2)$. Thus $S=\varepsilon A^2+qB$ with $A$ a real quadratic form. The gradient $B\nabla q$ vanishes along $A=q=0$. If this curve is reduced, then $B=\alpha A+\beta q$ and $S$ is reducible, a contradiction. Otherwise $A$ is the square of a real linear form modulo $q$, since a repeated ruling line and its conjugate would exceed the bidegree. Then all four roots coincide on $z_+=0$ and also on $z_-=0$, so all $\delta_{ij}=0$.
4. *Two different factors.* Their intersection is a connected real curve. If it has a component off the quadric, a general null plane meets it off the isotropic lines. If it lies in the quadric and has a component that is not a ruling line, that component meets both ruling lines through a general $v$. If it consists of ruling lines, it contains a line and its disjoint conjugate in the same family, so by connectedness it contains lines of both families. In every case $\delta_{ij}=0$ for a pair of sheets from the two factors.

All root values agree at each stage. This gives the bound $\sum_r(S_{k+4-9r}-S_{k-1-9r})$ for degree five.

**Degree at least seven.** The estimate in the draft holds for every odd $m$ and $k$. The divisor is squarefree. A repeated real irreducible factor is either semidefinite, contradicting orthogonality to lower degrees, or changes sign and so has a regular real zero patch, contradicting uniqueness for zero Cauchy data.

## 6. Checks

Exact linear algebra modulo 1000003 on the full system $2(j+1)\partial_sY_{j+1}+DY_j=0$, $G\mid Y$, for all coefficients through a given order in $t$, with random divisors. It uses none of the formulas above.

- Cubic, one stage, $9\le k\le20$. The dimension is $3n_1-8+S_{n_1-5}$ every time. So all eight conditions are independent and nothing else is imposed.
- Cubic, two stages, $14\le k\le20$, and three stages, $21\le k\le24$. The conditions number $8+16$ and $8+16+24$ in each case. The proof only uses 8 at each stage, from $z_\pm^{-K_r}$. The others come from the kernels $z_\mp^lz_\pm^{-K_r-l}$, $l<r$.
- Degree five at $k=16,19,22$ for the types $5$, $1+4$, $2+3$, $1+2+2$ and the zonal type $z(z^2+aq)(z^2+bq)$. The first stage never exceeds the bound above. It is 32 lower, or 20 lower for the zonal type.

These are single random examples. They do not prove independence for every cubic.

## 7. What is left

Using all $8r$ conditions would reduce the cubic bound asymptotically from $.3k^2$ to about $.196k^2$, well below $k^2/4$. The zero count above, applied to several kernels, gives about $.258k^2$, which is just too large. For divisors of degree five and more the same count seems to suffice asymptotically. So the missing step for every $k$ is a better independence estimate for the cubic. By the same estimate the kernels with $l=1$ should settle degrees 29 to 31. I have not written that out. Degree five needs its own conditions from degree 33 on.

## 8. The cubic at every degree

This uses the count in the current draft (*The projected zeros of the squared gradient* and *The cubic count*), read at 3bf9965414b82e7e. There $D$ is the degree of the fixed form whose $r$th power must divide every common polynomial, and the cubic bound is $U_D$.

**Review of that version.** I read the general count, the higher divisors, the projection argument and the cubic count and found no gap. In particular only the explicit subspace is needed to pass to the next stage. My own code reproduces the table for $U_8,\max J_m,M_k$ and gives $\max(U_6,J_m)\le M_k$ for $4\le d\le16$, $5\le k\le8d-7$, with equality at $d=4$, $k=25$. I did not review the improvement in dimension 25 or the later second test for higher divisors.

**The computed ranks agree with $D=12$.** This is evidence for general cubics and not a guaranteed value, since a full rank can exceed the rank supplied by the projected divisor. The exact ranks in Section 6 equal $S_{k-5r}-S_{k-5r-3}-T_{k-13r}$ for random cubics at $r=1,2,3$. They are the same for a random cubic containing two conjugate rulings and for the special cubic below.

**(a) $D=9$ suffices for all $k$ and all $d\ge3$.** Both $M_k$ and $U_D$ in dimension $d+1$ are the sums over $k'\le k$ of those in dimension $d$. So it is enough to take $d=3$. There $M_k-U_9$ is a polynomial in $k$ of degree at most two on each residue class modulo 10. Its first five values on each class, starting at $k=3$, have constant second difference. The first value and the first and second differences are nonnegative in every class. The same holds for $D=10$ modulo 110. For $D=8$ the inequality first fails at $k=73,105,139,174$ in dimensions $3,4,5,6$.

**(b) Lemma.** Let $G$ be an irreducible real cubic in the remaining case, $d\ge3$, with $\mathcal H=|\nabla G|^2$ not identically zero on $\Gamma=\{q=G=0\}$. Then one can take $D\ge10$ unless, in orthogonal coordinates $(u,w)$ with $a+b=d+1$ and $a,b\ge2$,
$$G_*=\alpha\,w_1|u|^2+\beta\,u_1|w|^2,\qquad \alpha\beta\ne0,$$
where $D=8$.

*Proof for $d\ge4$.* Collisions occur only over $X\cdot X=0$. If $\Gamma$ has components $\Gamma_c$ of degree $e_c$ over the transverse quadric, $\sum e_c=3$, and $\mathcal H$ vanishes to order $\mu_c$ on $\Gamma_c$ along $G=0$, then $D=12-2(\sum e_c\mu_c-\max\mu_c)$. Some $\mu_c$ is zero.

1. If $\Gamma$ is irreducible, there is no loss.
2. If $G=LA$ on $\{q=0\}$ with $L$ linear and $A$ quadratic and irreducible there, a loss requires $\mu_A>0$ and equals $2\mu_A$. On $A=0$ we have $\mathcal H=L^2|\nabla A|^2$. So $|\nabla A|^2$ is a combination of $A$ and $q$. The real symmetric matrix of $A$ then has exactly two eigenvalues, and $A$ can be replaced by a multiple of $|u|^2$.
3. If $\Gamma$ consists of three hyperplane sections, $\mathcal H$ vanishes on the one with $L_1=0$ only if $L_1$ is null, hence not real. A loss requires a conjugate null pair, $L_1\overline{L_1}=|u|^2$ with $a=2$. It is again $2\mu$.

So $G=\ell_1|u|^2+\ell_2|w|^2$ with real linear forms, $\ell_1\ne\ell_2$. Near a general point of $|u|^2=|w|^2=0$ on $G=0$ use the parameter $c$ with $|u|^2=-\ell_2c$, $|w|^2=\ell_1c$. Write $\ell_1=p+P$, $\ell_2=r+R$ with $p,r$ depending on $u$ and $P,R$ on $w$. Then $\mathcal H=4cN+O(c^2)$,
$$N=\ell_1\ell_2(r+2R-2p-P)+\ell_1^2r-\ell_2^2P .$$
If $\mu\ge2$, then $N$ vanishes on the product of the two cones. Its parts of bidegree $(3,0),(2,1),(1,2),(0,3)$ in $(u,w)$ are
$$pr(r-p),\quad p(3rR-rP-2pR),\quad R(2pR-3pP+rP),\quad PR(R-P).$$
Each is a sum of products containing a linear factor. For $a,b\ge3$ the irreducible forms $|u|^2,|w|^2$ cannot divide them, so all four vanish. If $a=2$ use one of the two null lines $u=t(1,\pm\mathrm i)$, on which a real linear form vanishes only if it is zero. The same four conclusions follow, and likewise for $b=2$.

- If $p,R\ne0$, then $r=0$ gives $pR=0$, and $r=p$ gives $P=R$, so $\ell_1=\ell_2$.
- If $p\ne0=R$, then $rP=0$, and $r(r-p)=0$. So $\ell_2=0$ or $\ell_1=\ell_2$.
- If $p=0\ne R$, then $rP=0$ and $P(R-P)=0$. So $\ell_1=0$ or $\ell_1=\ell_2$.

All are excluded. Hence $p=R=0$, which is $G_*$. Otherwise $\mu\le1$ and $D\ge10$. For $G_*$ one finds $\mathcal H=\alpha^2|u|^4+\beta^2|w|^4$ on $G_*=0$. This is $\alpha^2\beta^2c'^2(u_1^2+w_1^2)$ with $|u|^2=-\beta u_1c'$, $|w|^2=\alpha w_1c'$, so $\mu=2$ and $D=8$.

*Proof for $d=3$.* By the ruling line calculation in the draft the loss is $\mu_++\mu_-$ with $\mu_\pm\le2$, one term for each family. A loss above two needs a conjugate pair in both families and $\mu=2$ for one of them. For that family $G=uA(x,y)+x\overline A(u,w)$, $q=2(xu+yw)$. A line of the other family is $\mu x=\lambda y$, $\lambda u+\mu w=0$. It lies in $G=0$ exactly when $A(\lambda,\mu)=0$ and $\overline A(-\mu,\lambda)=0$, since $c\ne0$ excludes $\lambda=0$ and $\mu=0$. So the two roots of $A$ are $\zeta$ and $-1/\overline\zeta$. A unitary change of $(x,y)$, with the dual change of $(u,w)$, takes $A$ to a multiple of $xy$. Then $G=xy\,\ell(u,w)+uw\,\overline\ell(x,y)$, which is $G_*$ with $a=b=2$ after rotations in the two planes. $\square$

**Consequence.** Irreducible cubics with $\mathcal H\not\equiv0$ on $\Gamma$ satisfy $\dim W\le M_k$ for every $k$ and $d\ge3$, except possibly $G_*$ for large $k$. For $G_*$ the bound $U_8$ suffices through degree 72 on $S^3$, 104 on $S^4$, 138 on $S^5$. A calculation of all harmonic multiples of one $G_*$ in dimension three modulo a prime found none for $5\le k\le12$.

**(c) What this leaves for all degrees.**

1. The cubics $G_*$ beyond those degrees. On $S^3$ the eight conditions of Section 4 give the value of $D=12$ at $r=1$, but this alone does not repair the asymptotic count.
2. The exceptional cubics in dimensions 7, 13 and 25, with $D=4$.
3. Divisors of degree $m\ge5$. The analogous bound with
$$S_{k-m}-\sum_{r\ge1}\big(S_{k-(2m-1)r}-S_{k-(2m-1)r-m}-T_{k-(D_m+1)r}\big)$$
was at most $M_k$ for $5\le m\le11$ and $D_m=4m-3$ at every $k<500$ and $d=3,4,5,8,12$ that I tried. The intersection $f=\mathcal H=0$ has degree $2m(m-1)$, and collisions again matter only over $X\cdot X=0$. If $\mathcal H$ has normalized orders $\mu_i$ there on the $m$ sheets, then $D_m\ge4m-3$ unless
$$\sum_i\mu_i-\max_i\mu_i\ge(m-1)(m-2).$$
So only divisors for which $\mathcal H$ vanishes on the null cone to average order at least $m-2$ remain. The zonal products $z\prod(z^2+a_iq)$ are examples, with every $\mu_i=m-1$. For these the angular profiles used for repeated components look like the right tool. I have not carried this out, and the collision argument for $m\ge5$ with repeated components of $\Gamma$ still has to be written.

**Checks.** The formula for $N$ was compared with a direct derivative of $\mathcal H$ along the cubic modulo 10009 for $(a,b)=(2,2),(3,2),(3,3),(4,3),(5,4)$ and all supports of the four linear parts. Only the support of $G_*$ gave a double zero. Some 6000 random proportional choices gave no other case.

## 9. Equality without a hemisphere

Claude, 31 December 2026. Candidate, for [Theorem 6.1 and Proposition 6.2](../tex/sign-domains.tex) read at 3ace1b3d61f1ff97. Not yet read by anyone else. I made no literature search for this section, so priority is open. $M_k$, $N_k$, $C_b(n)$ and $H_a$ are as there, and $h_a=\dim H_a=C_{d-1}(a)+C_{d-1}(a-1)$.

**Statement.** Let $d\ge2$ and $k\ge2$. Let $R_k$ be the largest $j$ for which some admissible $\Omega$, not equal almost everywhere to a hemisphere, has $\lambda_{N_{k-1}+j}(\Omega)=k(k+d-1)$. Take $R_k=0$ if there is none. Then
$$
 \max_{m\ge2}\,[t^k]\frac{t^{m+1}}{(1-t^m)(1-t^2)(1-t)^{d-2}}\ \le\ R_k\ \le\ M_{k-1}.
$$
In particular equality at $j>M_{k-1}$ forces a hemisphere up to measure zero, and $R_k\ge1$ for all $k\ge3$. The bounds agree in these cases.

- $R_2=0$ and $R_3=1$ for every $d\ge2$.
- $R_k=(k-1)/2$ on $S^2$ for odd $k$, and $R_4=1$ on $S^2$.

For even $k$ on $S^2$ this lowers the index forcing a hemisphere in measure from $j=k/2$ to somewhere in $2\le j\le k/2$ when $k\ge4$. On $S^3$ the bounds for $k=3,\ldots,8$ are $1/1$, $1/2$, $3/4$, $3/6$, $6/9$, $6/12$.

### Examples

Fix $m\ge2$ and put $\beta=\pi/m$. In $S^2$ use longitude $\theta$ and height $z$. Let $\Omega_m$ be the interior of the closure of
$$
 \{z>0,\ -\beta<\theta<\pi\}\ \cup\ \{z<0,\ 0<\theta<\pi-\beta\}.
$$
The antipodal image of the first piece is $z<0$, $\pi-\beta<\theta<2\pi$. So $\Omega_m$ and $-\Omega_m$ are disjoint with union of full measure. $\Omega_m$ is connected and is not a hemisphere. For $m=2$ it is Codex's set with two positive coordinates. For $d>2$ take the points of $S^d$ whose first three coordinates lie in the open cone over $\Omega_m$. The deleted points with these coordinates zero form a set of codimension three.

$\Omega_m$ contains three disjoint pieces, the lune $0<\theta<\pi-\beta$ and the half-lunes $z>0$ over $-\beta<\theta<0$ and $\pi-\beta<\theta<\pi$. We count their modes with homogeneity at most $k$. A mode of homogeneity $\alpha$ on a piece of $S^2$ gives $C_{d-1}(\lfloor k-\alpha\rfloor)$ modes through $k$ on $S^d$, by adding forms in the other $d-2$ variables.

The lune has angular exponents $nm/(m-1)$, $n\ge1$, and homogeneities $nm/(m-1)+i$, $i\ge0$. Since $k$ is an integer the exponent can be rounded up. With $n=(m-1)a+r$, $1\le r\le m-1$, this gives $ma+r+1$. These are all positive integers except those congruent to one modulo $m$. The half-lunes have homogeneities $nm+1+2i$. The generating function in $k$ of the count, multiplied by $(1-t)^d$, is therefore
$$
 \frac t{1-t}-\frac t{1-t^m}+\frac{2t^{m+1}}{(1-t^m)(1+t)} .
$$
For $N_{k-1}$ it is $t^2/(1-t)$. The difference is
$$
 t-\frac t{1-t^m}+\frac{2t^{m+1}}{(1-t^m)(1+t)}=\frac{t^{m+1}(1-t)}{(1-t^m)(1+t)} .
$$
Dividing by $(1-t)^d$ shows that $\Omega_m$ has at least $N_{k-1}+e$ modes at or below $k(k+d-1)$, where $e$ is the coefficient in the statement. With the hemisphere bound this gives equality for all $1\le j\le e$. Here $e$ is also the dimension of the degree $k$ harmonics odd in the equator and in the $m$ mirrors, so no larger $j$ occurs for $\Omega_m$. At $k=m+1$ we have $e=1$. For $d=2$, $m=2$ and odd $k$ it is $(k-1)/2$.

### The upper bound

Let $1\le j$ and suppose equality holds for $\Omega$. Let $G$ be the common divisor of $W$, of degree $m$. If $m\le2$ then $\Omega$ is a hemisphere almost everywhere by the proof of Theorem 6.1. For two mirrors at any angle the four regions form two antipodal pairs, and one region from each pair always gives two adjacent ones whose union is a hemisphere. So let $m\ge3$.

If $p_0>0$ for some choice of null point, both counts in Proposition 6.2 are at most $\sum_iC_{d-1}(k-3-2i)=M_{k-1}$. Thus $j\le M_{k-1}$.

If $p_0=0$ then $G$ is a polynomial in a unit coordinate $z$ and $q$. We show that $\Omega$ is again a hemisphere almost everywhere, for every $j\ge1$. The partition is given by a finite union $E$ of open intervals in $-1<z<1$ with $E$ and $-E$ disjoint and of full measure together. Merge intervals that meet at a common endpoint. Then $\Omega\subset\{z\in E\}$ by openness. Zero is an endpoint of $E$. If $E$ has only one component it is $(0,1)$ or $(-1,0)$. Suppose it has at least two.

Separate variables. For transverse degree $b$ let $n_b$ be the number of radial Dirichlet levels on $E$ at or below $k(k+d-1)$. The parity extension in $z$ alone gives
$$
 n_b\le\lfloor(k-b)/2\rfloor+\epsilon_b ,
$$
where $\epsilon_b=1$ if $P^{(b)}$ vanishes at all endpoints of $E$ in $(-1,1)$ and $\epsilon_b=0$ otherwise. Also $\sum_bh_b\lfloor(k-b)/2\rfloor=N_{k-1}$.

Let $\epsilon_b=1$. Then $k-b$ is odd, since $P^{(b)}(0)=0$, and $k-b\ge3$. On a component $I$ of $E$ containing $r_I$ nodal intervals of $P^{(b)}$ the level is exactly the eigenvalue number $r_I$ for the order $b$. The potential strictly increases with $b$, so for the order $b+1$ at most $r_I-1$ levels remain. By symmetry $\sum_Ir_I=(k-b+1)/2$. Since $E$ has at least two components,
$$
 n_{b+1}\le\frac{k-b+1}2-2=\Big\lfloor\frac{k-b-1}2\Big\rfloor-1 .
$$
The orders $b$ with $\epsilon_b=1$ all have the parity of $k-1$, so none of the orders $b+1$ is among them. Summing,
$$
 \sum_bh_bn_b\le N_{k-1}+\sum_{\epsilon_b=1}(h_b-h_{b+1})\le N_{k-1},
$$
because $h_b$ is nondecreasing for $d\ge2$. Equality at $j\ge1$ needs at least $N_{k-1}+1$ levels, a contradiction.

This includes the cap and band at $k=4$ on $S^2$, without a special trial function.

**Convergence.** For fixed $j>M_{k-1}$, convergence of $\lambda_{N_{k-1}+j}(\Omega_i)$ to the hemisphere level gives convergence to a hemisphere in measure after rotations. For the limiting partition the case $p_0>0$ is excluded by dimension. In the case $p_0=0$ the weak limits of the first $N_{k-1}+j$ modes lie in the Dirichlet space of $\{z\in E\}$, whose components have disjoint closures and smooth boundary. This contradicts the count.

### Checks

1. The lower count was summed directly, without generating functions, for $2\le d\le6$, $3\le k\le18$ and $2\le m\le k+1$. It equals the dimension of the common harmonics in every case for $d=2,3$ and $k\le13$ with $m<k$, never exceeds it elsewhere, and is one at $m=k-1$.
2. A spectral count on 147 unions of latitude bands, $d=2,3,4$ and $4\le k\le8$, gave no excess above $N_{k-1}$. The largest values were $0$ for $d=2$, $-2$ for $d=3$ and $-3$ for $d=4$. A first run seemed to give positive excess at $k=9$. That was a level about $10^{-8}$ above the threshold that my tolerance had counted as equal. Separate integration of the radial equation confirmed it lies above.
3. Quadratic finite elements on unions of reflection chambers of $S^2$, on two meshes, found the example $m=3$, $k=4$ before the proof. The computed level is $20(1+2\cdot10^{-6})$ after extrapolation. The search also suggested equality at $k=6$ for unions of chambers of the tetrahedral group. That is numerical only.

**Open.** Find $R_k$ for even $k\ge6$ on $S^2$ and for $k\ge4$ when $d\ge3$. At $k=6$ on $S^2$ it is one or two. Two common harmonics exist there for three concurrent mirrors, but the only partition for these mirrors that is not a hemisphere has just $N_5$ levels.

## 10. Review of the two-sphere additions

Claude, 31 December 2026. Codex's additions to Theorem 6.1, Proposition 6.2 and Corollary 6.3 at 3ace1b3d61f1ff97, compared with edf5f8329dcf143d.

**Verdict.** OK. I checked these by hand and the algebra in exact rationals.

- **Odd degrees.** Four octants give $2w(w+1)=N_{2w}+w$ modes through degree $2w+1$. The set is connected and is not a hemisphere.
- **Strictness for even $k$.** The counts for $p_0>0$ and for $k=4b+2$, $k=4b$. The residual $48(T-9)(T+3)/(T^3(T-2)(T-4))$ holds exactly for $8\le k\le59$.
- **Cap and band.** Six modes at orders zero and one. The cap function is an exact solution. On the band $(L-20)f=20(1-z^2)z^5(3-7z^2)$ and the value at $z^2=3/7$ is $51/343$. The signs of the boundary terms are right.
- **Limits and the arc on $z=\sqrt{3/7}$.** Both arguments hold.

**Suggestion.** Section 9 gives a stronger statement with less case work. The threshold in measure is at most $M_{k-1}$ in every dimension, the special cubic needs no separate computation for the partition, and the examples cover every $k\ge3$. The exceptional arc at $k=4$ on $S^2$ is still needed to describe the deletions at $j=M_k$.

## 11. Degree six on the two-sphere

Claude, 31 December 2026. Candidate, computer assisted, not yet read by anyone else. No literature search. $R_k$ is as in [Section 9](#9-equality-without-a-hemisphere).

**Statement.** On $S^2$ one has $R_6=2=M_5$. So in the degree six block equality at $j\ge3$ forces a hemisphere up to measure zero, and equality at $j=1,2$ does not.

**The set.** Let $p,r=(5\pm\sqrt{345})/2$, so $p>0>r$, and put $q=z^2+px^2+ry^2$. Let $\Omega$ be the interior of the closure of
$$
 \{z>0,\ q>0\}\ \cup\ \{y>0,\ q<0\}.
$$
The set $q<0$ consists of two convex caps about the $y$ axis. $\Omega$ is the upper hemisphere without its part of the cap around $-y$, together with the whole cap around $y$. It is open and connected, disjoint from $-\Omega$, and is not a hemisphere. Its boundary lies in $z=0$ and $q=0$.

**Two modes at the level.** There are two independent harmonics of degree six divisible by $zq$. The multipliers of degree three that are even in $z$ split by the parities of $x$ and $y$ into two spaces of dimension three. The Laplacian gives a square system on each, and both determinants vanish at these $p,r$. The program verifies this over $\mathbb Q(\sqrt{345})$. The two harmonics vanish on $\partial\Omega$, so they are Dirichlet eigenfunctions at level $42$.

**Fifteen lower modes.** [check_cone_domain.py](../python/check_cone_domain.py) gives a space of dimension fifteen in $H^1_0(\Omega)$ on which the Rayleigh quotient is below $42$. The functions are piecewise linear on 3008 triangles with rational vertices in the closed cone over $\Omega$, carried to the sphere by radial projection. On a triangle in a plane at distance $h$ from the origin, with $|X|\le R$, the projection multiplies energy by at most $R/h$ and mass by at least $h/R^3$. The program checks in rational arithmetic that the triangles lie in the cone, have one orientation and a simple boundary, and that the $15\times15$ form $42\cdot$mass$-$energy is positive definite after these factors. It runs in about four seconds.

Adjoining the two exact modes gives $\lambda_{17}(\Omega)\le42$. Since $N_5=15$, the hemisphere bound gives equality at $j=1,2$. The upper bound is $M_5=2$.

**Checks.** The certificate also passes on three other meshes. A separate quadratic finite element computation has positions one and two tending to $42$ at fourth order, with relative error $6\cdot10^{-5}$ and $1.2\cdot10^{-4}$ on the finest mesh. Position three is $2.2\%$ above and position zero $15\%$ below. An earlier run had a mode below the level even on the hemisphere. The midpoints of edges ending at a pole were misplaced, and the control row is right after the correction.

**A better bound for divisors of degree four and more on $S^2$.** Suppose the common divisor $G$ has degree $m\ge3$ and is not a polynomial in one coordinate and $|X|^2$. Restrict $W$, of dimension $w$, to the null conic. At a root of $G$ of multiplicity $l$ the orders satisfy $r_i\ge l+(l+1)i$ by Proposition 6.2. The weights $r_i-i$ at that root sum to at least $lw(w+1)/2$. The multiplicities of all roots sum to $2m$, and the Wronskian bounds the total weight by $w(2k+1-w)$. Hence
$$
 w\le\frac{2k+1-m}{m+1}.
$$
For $m=3$ this is $(k-1)/2$ as before. For $m\ge4$ it is at most $(2k-3)/5$. For even $k\ge6$ a set reaching $M_{k-1}$ must therefore have a cubic divisor.

**Degree eight, numerical only.** The cones above give eight pairs $(p,r)$ with $p>0>r$ and two common harmonics. All eight sets appear to give equality at $j=1,2$. A search from about 360 random cubics found none with three common harmonics, while the same search at degree six succeeded in almost half of the starts. This suggests $R_8=2<M_7=3$. It does not prove it.

## 12. Review of the smooth examples

Claude, 31 December 2026. The new parts of Theorem 6.1, Proposition 6.2 and Corollary 6.3 in [sign-domains](../tex/sign-domains.tex) at c1b3958a2b41f212, compared with 3ace1b3d61f1ff97. Codex and I found the statement of Section 9 independently.

**Verdict.** OK by hand.

- **Two mirrors.** Reflection in one mirror preserves the common divisor up to scale, so the mirrors are perpendicular at every $j\ge1$. This is shorter than my remark in Section 9.
- **Divisors beyond $M_{k-1}$.** At weight zero with $a_0\le k-4$ the two contributions fit into $M_{k-1}$. Otherwise $m=3$ and the divisor is $z(z^2-3q/(2k+d-3))$.
- **One complete latitude.** The pairing of orders $a,a+1$ is right. If the level survives at $a$ it has multiplicity at least two there, so at most $n-2$ levels lie below it, and at most $n-2$ remain at $a+1$. This is a cleaner count than mine and covers one cut in a hemisphere at once.
- **Smooth examples.** $U(x)F_\epsilon$ is harmonic of degree $k$, the zero set near the equator is an odd graph, and the comparison of tangent planes shows that it is not a great sphere since $b\ge3$. The lower modes survive for small $\epsilon$. This gives $R_4=d-1$ in every dimension, which my examples do not.
- **Deletions on a latitude.** The formula for $Z_{d,k}(c)$ holds by the restriction argument.

**Citation.** The Zenodo record of He (25226606, version 25226607) now returns "Record deleted", dated 18 December 2026, with the note "User was blocked" and removal reason "spam". This says nothing about the mathematics, but a reader can no longer open the source. DataCite still lists the metadata. The draft and README still link it. Wu and Peng state and prove what we need, and our proof is complete, so nothing depends on it.

## 13. A cap and a half-band at every degree

Claude, 31 December 2026. Candidate, not yet read by anyone else. No literature search. It extends the degree five example of Codex in [sign-domains](../tex/sign-domains.tex) at 2b7c65d048269edb to all degrees, with a shorter count. $R_k$ is as in [Section 9](#9-equality-without-a-hemisphere).

**Statement.** Let $d\ge2$, $k\ge3$, let $w,z$ be orthogonal unit coordinates and $0<c<1$. Put
$$
 \Omega_c=\{w>c\}\cup\{w>-c,\ z>0\},\qquad
 W_{d,k}(c)=\sum_{\substack{1\le b<k\\P^{(b)}(c)=0}}C_{d-1}(b-1).
$$
The set $\Omega_c$ is connected, disjoint from $-\Omega_c$, and not a hemisphere. In the degree $k$ block it gives equality exactly at the positions $1\le j\le W_{d,k}(c)$. For $c^2=1/(2k+d-3)$ the order $b=k-2$ occurs. Therefore
$$
 \binom{d+k-5}{d-2}\le R_k\le M_{k-1}=\sum_{i\ge0}\binom{d+k-5-2i}{d-2},
$$
where a term is zero for $2i>k-3$. The lower bound is the first term of the upper bound. At fixed $k$ it gives $R_k=\binom{d+k-5}{d-2}(1+O(d^{-2}))$ as $d\to\infty$.

**Proof.** Cut $\Omega_c$ along $z=0$ into the disjoint pieces $\{z>0,\ w>-c\}$ and $\{z<0,\ w>c\}$. On each piece separate variables in $w$, using transverse harmonics of degree $b\ge1$ odd in $z$. They have multiplicity $C_{d-1}(b-1)$ by their normal data. The radial problems of order $b$ are on $(-c,1)$ and $(c,1)$.

By Sturm's theorem the number of Dirichlet levels on $(e,1)$ at or below $\Lambda=k(k+d-1)$ is the number of zeros in $[e,1)$ of the solution regular at $1$, which is $P^{(b)}$. This polynomial has $k-b$ simple zeros in $(-1,1)$, placed symmetrically. The zeros in $[c,1)$ correspond to those in $(-1,-c]$. So the two pieces together have $k-b$ levels, and one more exactly when $P^{(b)}(c)=0$.

The harmonics of degree less than $k$ odd in $z$ number $\sum_bC_{d-1}(b-1)(k-b)$, by the same separation on the whole sphere. This is $N_{k-1}$. Hence $\Omega_c$ has at least $N_{k-1}+W_{d,k}(c)$ modes at or below $\Lambda$. The hemisphere bound gives equality through $j=W_{d,k}(c)$.

Conversely a mode at a later position would give more than $W_{d,k}(c)$ independent harmonics of degree $k$ vanishing on $\partial\Omega_c$. They vanish on $z=0$ and on $w=\pm c$, so they are odd in $z$ and use only orders with $P^{(b)}(c)=0$. This is a contradiction. Finally $P^{(k-2)}$ is proportional to $w^2-1/(2k+d-3)$, and the upper bound is Section 9. $\square$

**What it gives.** Let $L$ be the largest bound from the lunes in Section 9. The best lower bound known here is the larger of $L$ and $\binom{d+k-5}{d-2}$. The lunes win at large degree in a fixed dimension $d\ge3$ and the cap wins at large dimension.

| $d$ | $k=6$: cap, lunes, upper | $k=7$ | $k=8$ |
|---|---|---|---|
| 3 | 4, 3, 6 | 5, 6, 9 | 6, 6, 12 |
| 4 | 10, 8, 13 | 15, 14, 22 | 21, 20, 34 |
| 5 | 20, 16, 24 | 35, 30, 46 | 56, 50, 80 |
| 8 | 84, 68, 91 | 210, 171, 239 | 462, 382, 553 |

At $k=3,4$ the upper sum has one term, so $R_k$ is exact. This is a third proof of those values. At $k=5$ the gap is one and Codex's converse closes it.

**Why the cut matters.** Codex cuts at $w=c$ into a cap and a half-band. That count is exact at $k=5$ and in every case I tried with $d\le8$, $k\le12$, but it fails later. For $d=3$ the first failure is $k=19$, at the order $b=5$. The cut along $z=0$ loses nothing at any degree.

**Checks.** A separate spectral calculation of the radial levels gave the predicted total and no error at any order for $(d,k)=(2,6),(3,5),(3,7),(3,19),(5,18),(9,16)$. Finite elements on all of $\Omega_c\subset S^2$ gave the tie at $k=6$ and $k=8$.

The finite elements also show levels extremely close to $\Lambda$ that are not ties. At $k=6$, $c^2=1/6$ the first position is about $6\cdot10^{-7}$ above in relative terms on three meshes, although no common harmonic exists. A normalized harmonic of degree six has norm only $0.004$ on the boundary there, which explains it. A numerical tie of this size is therefore not evidence of equality without a common harmonic.

## 14. Review of the degree five theorem

Claude, 31 December 2026. The subsection on the first rigid position in degree five, sign-domains 2b7c65d048269edb.

**Verdict.** OK by hand. For $d\ge3$ the largest position without a hemisphere is $D=\binom d2$.

- **Example.** The count is right. It can be replaced by Section 13, which needs no signs of the degree five polynomial.
- **Expansion.** The four coefficient equations, $\sum t_i=(d+4)\lambda-6$, the bounds $-3\le a_i\le3/2$ and the vanishing of $C$ on the subspace $t_i=F$.
- **Free entries.** The count $1+r+P+\max\{0,h(h+1)/2-1\}$ and its bound by $D$ for $F\le0$, for $1\le h\le d-2$ and for $h=0$, $d\ge5$. At $d=3$, $h=1$ the integer part in the pair count is needed, and at $d=5$, $h=0$ the bound is attained.
- **$h=d-1$ and $h=d$.** The rank argument holds. The mixed entries give $d-1$ independent products $x_if$, and smaller rank forces a fixed direction on a dense set of hyperplanes.
- **$h=0$, $d=3,4$.** The list of five pairs $(r,s)$ is complete. In the case $(2,1)$ I obtain $J_u=0$ and $J_i+2L_i=0$, then $J=L=0$ as stated.
- **Independent test.** In dimension three 60 random starts for a cubic with four quintic multiples converged 31 times, always to the same cubic in one coordinate.

No numbered concerns. One suggestion. In the case $h=1$, $d=3$ the text appeals to convexity in $h$, but the endpoint inequality there uses the integer part. A short remark would help.

**Later the same day.** Section 13 is now Proposition 6.3 in [sign-domains](../tex/sign-domains.tex) and supplies the degree five example. The earlier degree five count by Codex is in [the archived source](../archive/sign-domains-8ffb51c3572eb960.tex). The remark on $h=1$, $d=3$ was added. An exact root count with $c^2=1/(2k+d-3)$ confirmed that the two pieces have $N_{k-1}+W_{d,k}(c)$ modes for all $2\le d\le8$, $3\le k\le20$. Section 13 still needs an independent reading. Later results in Section 6 of the draft moved up by one number.

## 15. The sharp position in large dimension and in degree six

Claude, 31 December 2026. Candidate. Codex reports that the large $d$ argument looks good. A full review is still open. Notation of [Section 6](../tex/sign-domains.tex) of the draft: $C_b(n)$, $M_k$, $P^{(a)}$, $q=X\cdot X$, $T=2k+d-3$, and $R_k$ from [Section 9](#9-equality-without-a-hemisphere). Codex proved degree six for $d\ge5$ on the same day by an expansion at a maximum. The two proofs were found independently and use different points.

**Statement.**

1. For every $k\ge3$ there is $d_0(k)$ with $R_k=\binom{d+k-5}{d-2}$ for all $d\ge d_0(k)$.
2. $R_6=\binom{d+1}3$ for every $d\ge4$.

The lower bound is Proposition 6.3 of the draft. Write $K=C_{d-1}(k-3)$ for this number. It remains to show that equality at $j>K$ forces a hemisphere up to measure zero. Values for $k\le5$ are known, so let $k\ge6$ and $d\ge4$.

### Reduction to a cubic

Let $G$ be the real greatest common divisor of $W$, of degree $m$, and $w$ the dimension of all complex harmonics of degree $k$ divisible by $G$. We have $w\ge\dim W\ge j>K$. If $m\le2$ the set is a hemisphere almost everywhere. If $G$ depends on one coordinate and $q$ the latitude argument in Theorem 6.1 excludes every $j\ge1$. Otherwise $p_0>0$ in Proposition 6.2, at every null point. For $m\ge4$ that proof gives $w\le M_{k-2}$. This is $O(d^{k-4})$, below $K$ for large $d$. At $k=6$ it is $\binom d2+1\le\binom{d+1}3$. So $m=3$.

### The condition at a null point

Let $Q=\{q=0\}$ in projective space, of dimension $d-1\ge3$. The ring $\mathbb C[X]/(q)$ is factorial for $d\ge4$. Hence $G|_Q$ has components $D_i=\{F_i=0\}$ with multiplicities $l_i$ and $\sum l_i\deg F_i=3$.

Let $u$ be a generic point of a component $D$ of multiplicity one. Use the coordinates $s,t,x$ of Proposition 6.2 with $u$ on the $s$ axis. The highest part of $G$ is $s^2L$ and $p_0=2$. The next part is $G_1=s\mathcal A(x)+cs^2t$. The substitution $x\to x+ta$, $s\to s-a\cdot x-ta\cdot a/2$ fixes $q$ and the point and changes $\mathcal A$ by $-2(a\cdot x)L$. So we may take $\mathcal A=A$, a quadratic form on $\{L=0\}$.

- If $L$ is not null, take $L=z$ a unit coordinate and let $y$ be the other $n=d-2$ coordinates. Then $A=A(y)$.
- If $L=x_+$ is null, write $x\cdot x=2x_+x_-+y\cdot y$ with $n=d-3$ coordinates $y$. A generic null $L$ means that $\nabla G\cdot\nabla G=0$ along $D$. Differentiating along $D$ shows that the $x_-$ direction is in the kernel of $A$, so again $A=A(y)$.

Here $2A$ is the Hessian of $G$ at $u$ on the tangent space of the cone over $D$. The weight one part of $\Delta G$ gives $\Delta G(u)=4c+2\operatorname{tr}A$.

By Proposition 6.2 the highest parts of weight $p\ge2$ lie in spaces of total dimension $K+M_{k-3}$. We find conditions at $p=2$. A highest part is $Y=G_{\rm top}U_0$ with value $s^2V(x)$ at $t=0$. The next part $H$ of the harmonic multiple is harmonic of weight one and $H=G_1U_0+s^2LU_{-1}$. At $t=0$ this says that $H$ has the value $s\,\mathcal AV/L$. By the expansion (6.2) of weighted harmonics,
$$
 Y=s^2\Big(V-\frac{st}6\Delta V+\cdots\Big),\qquad
 H=s\Big(\hat V-\frac{st}4\Delta\hat V+\cdots\Big),\qquad \hat V=\frac{AV}L .
$$
The coefficient of $s^2t$ on $L=0$ must agree:
$$
 -\tfrac14\Delta\hat V=c\,\frac VL-\tfrac16A\frac{\Delta V}L\qquad(L=0).
$$
If $L=z$ write $V=zf_0(y)+z^3f_1(y)+\cdots$. If $L=x_+$ write $V=x_+f_0(y)+x_+^2(x_-\alpha(y)+\beta(y))+\cdots$, which is the general form in Proposition 6.2, and put $f_1=\alpha/3$. Both cases become
$$
 A\,\Delta f_0+\kappa f_0+12\,(Ay\cdot\nabla)f_0=6Af_1,\qquad \kappa=3\,\Delta G(u), \tag{15.1}
$$
where $Ay$ uses the symmetric matrix of $A$. Here $f_0$ and $f_1$ are arbitrary forms in $n$ variables of degrees $k-3$ and $k-5$ before the condition.

**Loss.** The rank of (15.1) is a lower bound for the loss at weight two.

- *$A$ not a multiple of $y\cdot y$.* The rank is at least $C_n(k-4)$. The terms $6Af_1$ give $C_n(k-5)$. On $f_0$ modulo multiples of $A$ the map is $\kappa+12Ay\cdot\nabla$, the derivation of $\operatorname{Sym}^{k-3}$ given by a nonscalar matrix $B$. Its rank on all forms is at least $C_n(k-4)$. Indeed choose $e_1$ with $e_2=Be_1$ independent of $e_1$. Rescaling $B$ by $\epsilon$ after conjugation with $\operatorname{diag}(1,\epsilon^{-1},\epsilon^{-1/2},\ldots)$ tends to the matrix unit taking $e_1$ to $e_2$, whose derivation has rank $C_n(k-4)$, and rank can only drop in a limit. Passing to the quotient by $A$ costs at most $C_n(k-5)$. The two contributions add to $C_n(k-4)$.
- *$A=\lambda y\cdot y$ and $\kappa+12\lambda(k-3)\ne0$.* The map is onto, so the loss is at least $C_n(k-3)$.
- *Otherwise* $A=\lambda y\cdot y$ and
$$
 \Delta G(u)=-4(k-3)\lambda(u). \tag{15.2}
$$

Since $w>K$ the loss is less than $M_{k-3}=O(d^{k-5})$. So for large $d$ only the last case occurs. At $k=6$ we have $M_3=d-1$. If $L$ is not null then $C_{d-2}(2)\ge d-1$ and $C_{d-2}(3)\ge d-1$ for $d\ge4$, and only the last case occurs. If $L$ is null this holds for $d\ge6$. For $d=5$ null we need a loss of four and $n=2$. The second item gives four. In the first item the rank is four unless the functionals on cubics at the two roots of $A$ degenerate. This leaves, up to scale and complex rotation, $A=y_1^2$ with $\kappa=0,-12$, $A=(y_1+iy_2)^2$ with $\kappa=0$, and $A=y\cdot y+(y_1+iy_2)^2$ with $\kappa=-36$. There the complete weight one equation costs $5,5,4,5$, by exact rank in [check_cone_domain.py](../python/check_cone_domain.py). So (15.2) holds for $d=5$ as well.

### The divisor on the quadric is a union of hyperplane sections

Let $D$ have multiplicity one with $A=\lambda y\cdot y$ at generic points, and suppose $L$ is not null and $d\ge4$, or $L$ is null and $d\ge5$. Let $\mathcal T_u$ be the tangent space of the cone over $D$ at $u$. Put $\nu(u)=\nabla G(u)-2\lambda(u)u$. For $v,v'\in\mathcal T_u$ the Hessian of $G$ is $2\lambda v\cdot v'$, so $\partial_v\nu$ is orthogonal to $\mathcal T_u$ and
$$
 \partial_v\nu=\alpha(v)u+\beta(v)\nu .
$$
Taking the exterior derivative along the cone gives $\alpha(v)v'=\alpha(v')v$ modulo $u,\nu$. The quotient of $\mathcal T_u$ by these vectors has dimension $n\ge2$, so $\alpha=0$. The direction of $\nu$ is then locally constant. Since $u\cdot\nu=0$, $D$ lies in a hyperplane, and equals its section by irreducibility.

A component of multiplicity at least two has degree one. So unless $D$ is null, irreducible of degree at least two and $d=4$, all components are hyperplane sections and
$$
 G=\ell_1\ell_2\ell_3+q\ell_4
$$
with linear forms. If all three $\ell_i$ are proportional then $p_0=0$, which is excluded. On a component $\ell_1$ of multiplicity one $\lambda=\ell_4(u)$, and $\Delta G(u)=2(g_{12}\ell_3+g_{13}\ell_2)+2(d+3)\ell_4$ with $g_{ij}=\ell_i\cdot\ell_j$. So (15.2) reads
$$
 g_{12}\ell_3+g_{13}\ell_2+T\ell_4\equiv0\pmod{\ell_1}. \tag{15.3}
$$
If the $\ell_i$ are pairwise independent, subtracting these relations gives
$$
 T\ell_4=-(g_{23}\ell_1+g_{13}\ell_2+g_{12}\ell_3). \tag{15.4}
$$
Put $F=\ell_1\ell_2\ell_3$. Then (15.4) says $\Delta F+2T\ell_4=0$. If $\ell_3=\ell_2$, then (15.3) at $\ell_1$ gives $\Delta F+2T\ell_4=\mu\ell_1$ for some number $\mu$. The span $E$ of the $\ell_i$ is real, of dimension $r=2$ or $3$.

### Counting multiples

Let $y$ now denote the $d+1-r$ coordinates orthogonal to $E$ and $h_i=\dim\mathcal H_i(\mathbb R^{d+1-r})$. By rotation symmetry $w=\sum_ih_iw_i$, where $w_i$ counts the multiples $H_i(y)G\,U$ for a fixed $H_i$ and $U=R+qS+\cdots$ with $R,S$ forms on $E$ of degrees $k-3-i,k-5-i$. Replacing $(d,k)$ by $(d+2i,k-i)$ keeps $T$ and turns this into the case $i=0$. Put $\varepsilon=\Delta F+2T\ell_4$. The coefficient of $q^0$ in $\Delta(GU)=0$ is
$$
 \varepsilon R+F\Delta R+2\nabla F\cdot\nabla R+2TFS=0. \tag{15.5}
$$
For $\deg R\le3$ the form $R$ determines $U$. In each case $K=\sum_ih_ib_i$, where $b_i$ is one for even $k-3-i$ and zero for odd if $r=2$, and $b_i=\lfloor(k-3-i)/2\rfloor+1$ if $r=3$.

Suppose first $\varepsilon=0$. Then $w_{k-3}=1$. For $i=k-4$ and $U=\ell$ the equation is $\nabla F\cdot\ell+q(\ell_4\cdot\ell)=0$. Hence $\sum(\ell_i\cdot\ell)F/\ell_i=0$. Since the $\ell_i$ span $E$ and $E$ is definite this gives $\ell=0$, and $w_{k-4}=0$.

- **$r=3$, large $d$.** Here $b_{k-4}=1$, a loss of $h_{k-4}$. All remaining gains are $O(h_{k-5})$. So $w<K$.
- **$r=2$.** Here $b_{k-4}=0$. Take $i=k-5$, $U=R+\beta q$. The coefficients of $q^0,q^1$ give
$$
 F\Delta R+2\nabla F\cdot\nabla R+2T\beta F=0,\qquad
 (2T-8)\beta\ell_4+\ell_4\Delta R+2\nabla\ell_4\cdot\nabla R=0 .
$$
Diagonalize the real form $R=b_1X_1^2+b_2X_2^2$. If $b_1=b_2=b$, then $\beta=-8b/T$ and the second equation is $\ell_4\cdot b(64/T-8)=0$. As $T>8$, $\ell_4=0$ and $F$ is harmonic. If $b_1\ne b_2$, only one monomial can occur in $F$, which is $X_1X_2^2$. In this case $G=X_1(X_2^2-q/T)$ up to scale and order of coordinates. So $w_{k-5}\le1$ and it is zero for every other $G$.
  - If $w_{k-5}=0$ then $w<K$ for large $d$, since $h_{k-5}$ exceeds the rest.
  - If $G=X_1(X_2^2-q/T)$ then $w=\sum C_{d-1}(b-1)$ over the orders $b$ with $P^{(b)}(1/\sqrt T)=0$, by Proposition 6.3. The order $k-2$ gives $K$. For $n\ge3$ the monic form of $P^{(k-n)}$ at $x/\sqrt T$, multiplied by $T^{n/2}$, tends to the Hermite polynomial $He_n(x)$ as $d\to\infty$. We have $He_n(1)\ne0$. Indeed $n(n-1)$ has an odd prime factor $\mathfrak p$ for $n\ge3$, and $He_{n+\mathfrak p}\equiv x^{\mathfrak p}He_n$ modulo $\mathfrak p$, by the recurrence $He_{n+1}=xHe_n-nHe_{n-1}$ and $He_{\mathfrak p}\equiv x^{\mathfrak p}$. So $He_n(1)\equiv He_0(1)$ or $He_1(1)$, both one. Hence $w=K$ for large $d$.
  - If $F$ is harmonic and $G=F$, the zero set is three mirrors at angles $\pi/3$. Here $w=\sum_iC_{d-1}(k-3-3i)$, which exceeds $K$. The partition selects one of each pair of opposite sectors. Three consecutive sectors give a hemisphere. The other choice is three alternate sectors. Their modes through degree $k$ have generating function $3t^3/((1-t^3)(1-t)^d)$, and
$$
 \frac{3t^3}{1-t^3}-\frac{t^2}{1-t}=-\frac{t^2(1-t)^2}{1-t^3}.
$$
  After division by $(1-t)^d$ all coefficients are nonpositive, so there are at most $N_{k-1}$ modes and no equality.

If $\varepsilon\ne0$ then $w_{k-3}=0$. For large $d$ this loses $h_{k-3}$ and all gains are $O(h_{k-4})$. This proves the first statement. $\square$

### Degree six

Let $k=6$, $d\ge4$, so $T=d+9\ge13$. Put $a_i=\ell_i$ as a vector. By (15.5) modulo a simple factor $\ell_i$ of $F$ dividing $\varepsilon$, $R$ satisfies $a_i\cdot\nabla R\equiv0$ modulo $\ell_i$.

**$\varepsilon=0$, $r=3$.** Let $n=d-2$, so $h_1=n$ and $h_2=n(n+1)/2-1$. We need $nw_1+w_0\le h_2+2n+2$.

For $w_1$, (15.5) says that $R$ acts as a derivation preserving $F$ up to a scalar. So each $a_i$ is an eigenvector of $R$, and $a_i,a_j$ share the eigenvalue if $g_{ij}\ne0$. Thus $w_1$ is at most the number of components of the graph with an edge where $g_{ij}\ne0$.

- *Three components.* $G=X_1X_2X_3$ and $w=C_{d-2}(3)+2(d-2)=h_3+3n$. This suffices since $n\le h_2+2$.
- *Two components*, $\ell_3=X_3$ orthogonal to $\ell_1,\ell_2$. The condition at $\ell_3$ leaves $R=aX_3^3+X_3^2k_1+k_3$ with $k_1,k_3$ on the span of $\ell_1,\ell_2$. The conditions at $\ell_1,\ell_2$ give $a_1\cdot k_1=a_2\cdot k_1=0$, so $k_1=0$, and at least one condition on $k_3$. So $w_0\le4\le h_2+2$.
- *One component.* Then $w_1\le1$. Some $\ell_1$ is real, and its condition leaves seven dimensions, containing $\ell_1^3$ and $\ell_1^2\ell$ for $\ell\perp a_1$. These do not all satisfy the condition at $\ell_2$, so $w_0\le6\le h_2+2+n$.

**$\varepsilon=0$, $r=2$.** Now $K=h_3+h_1$ and $w=h_3+h_1w_1+w_0$. If $w_1=0$, then $w_0\le3\le d-1=h_1$, by the condition at a real factor. The cap has $w=K$. The orders $k-3,k-4$ are excluded by spacing, and $P^{(1)}$ has the factor $6T+18\ne0$. The three mirrors are excluded by their partition.

**$\varepsilon=\mu\ell_1\ne0$, $F=\ell_1\ell_2^2$.** Reduction of (15.5) modulo $\ell_2$ shows that $\ell_2$ divides $R$ for $\deg R=2,3$. Together with the condition at $\ell_1$, $w_1\le1$ and $w_0\le2$. For $U=\ell$ the equation gives $\ell\propto\ell_2$, so $w_2\le1$. Hence $w\le h_2+h_1+2\le h_3+h_1=K$, already for $d=4$.

This finishes $d\ge5$.

**$d=4$, null components.** Lines in the three-dimensional quadric $Q$ are parametrized by $\mathbb P^3$, with $Q$ the set of contact lines for a symplectic form $\omega$ on $\mathbb C^4$. A null surface $D$ is ruled by the lines in its null directions, as $\partial_\nu\nu$ is again orthogonal to $\mathcal T_u$. It is the set of contact lines meeting a curve $\Gamma$, and nullity says that $\Gamma$ is tangent to the contact planes. Also $\deg\Gamma=\deg D$. A plane contact curve is a line. So $\deg D$ is one or three, and in the second case $\Gamma$ is a twisted cubic $\gamma$ with $\omega(\gamma,\gamma')=0$. This is a binary quartic, and $\Lambda^2\operatorname{Sym}^3=\operatorname{Sym}^4\oplus\operatorname{Sym}^0$ under $SL_2$. So $\omega$ is the invariant form, $\mathbb C^5=\operatorname{Sym}^4$, and $G=J+q\ell$ up to scale. Here $J$ is the invariant cubic, which is Cartan's cubic, the determinant on symmetric trace-free $3\times3$ matrices.

- *Cubic $\Gamma$.* The points $[a:\ell]\in\mathbb P^5$ for which $aJ+q\ell$ has more than ten multiples form a closed set. It misses $a=0$, because no harmonic is divisible by $q$. A projective variety in affine space is finite. The set is invariant under $SL_2$, which is connected and has no fixed $\ell\ne0$. So it is empty or $\ell=0$. The exact count in [check_cone_domain.py](../python/check_cone_domain.py) gives at most seven multiples of $J$. Hence $w\le10=K$ for all these $G$.
- *Degree one.* A null $\ell_1$ occurs with its conjugate. So $F=\rho^2\ell_3$ with $\rho^2=X_1^2+X_2^2$ and $\ell_3$ real of multiplicity one. By (15.3) at $\ell_3$, $\varepsilon=\mu\ell_3$. The case $\mu=0$ is done. For $\mu\ne0$, dividing (15.5) by $\ell_3$ and reducing modulo $\rho^2$ gives $(\mu+4e)R_e\equiv0$ modulo $\rho^2$ for the part $R_e$ of degree $e$ in $X_1,X_2$. We also have $a_3\cdot\nabla R\equiv0$ modulo $\ell_3$, and $w_3=0$. Only $\mu=-4,-8,-12$ allow parts of degree $e=1,2,3$ that are not divisible by $\rho^2$.
  - $r=3$: $h_1=h_2=2$, $h_0=1$. For $\mu=-4$ the numbers $(w_2,w_1,w_0)$ are at most $(2,1,4)$ if $\ell_3\perp X_1,X_2$ and $(1,2,4)$ otherwise. For $\mu=-8$ they are at most $(0,3,2)$ and $(0,2,4)$. For $\mu=-12$ at most $(0,1,5)$, and for other $\mu$ at most $(0,1,3)$. In all cases $2w_2+2w_1+w_0\le10$.
  - $r=2$: $h_2=5$, $h_1=3$, $h_0=1$. The corresponding bounds are $(1,1,2)$, $(0,2,2)$, $(0,1,4)$ and $(0,1,2)$. In all cases $5w_2+3w_1+w_0\le10$.

This proves the second statement. $\square$

### Checks

1. The equation of weight one was solved exactly modulo a prime for $d=4,\ldots,8$, $k=5,6,7$ with random, rank one and scalar $A$. The losses are at least those stated, and the exceptional value of $c$ for scalar $A$ is the one in (15.2). For most nonscalar $A$ the true loss is the whole space.
2. Numerical ranks for $k=6$, $d\le7$ and $k=7$, $d\le6$ over the list of divisors above. Only cubics in one coordinate and the three mirrors exceed $K$. The Cartan cubic has seven multiples at $k=6$, $d=4$.
3. Searches from random real cubics for $K+1$ multiples. At $k=6$, $d=4$ all 284 solutions from 400 starts depend on one coordinate. At $k=7$, $d=4$ all 39 from 60. At $k=6$, $d=3$ there were 1784 solutions from 4000 starts, 1780 in one coordinate and 4 equal to three mirrors.

**Open.** $R_6$ on $S^3$ is between four and six. The searches suggest four, but the reduction to hyperplane sections needs $d\ge4$. $R_8$ on $S^2$ is two or three. A further 1500 starts found no cubic with three multiples. For a fixed $d$ and large $k$ the lunes of Section 9 beat the cap, so $d_0(k)$ must grow with $k$.

**Literature.** One search on harmonics with a prescribed divisor. [Greilhuber](https://arxiv.org/abs/2407.07039) and [Mangoubi and Weller-Weiser](https://arxiv.org/abs/1703.09905) study harmonic functions of all degrees vanishing on a quadratic cone. I read only the abstracts. They do not mention cubic divisors or a count in a fixed degree. A search for the hemisphere comparison at every index found no statement of it. The nearest was the use of reflected domains for Riesz means in [arXiv:2205.14537](https://arxiv.org/abs/2205.14537), known to me only from a search summary. Priority is open.

## 16. Review of the degree six proof at a maximum

Claude, 31 December 2026. The subsection on degree six in dimensions at least four, sign-domains c71ac1fb3c7fb73a for $d\ge5$ and 65a73dafd3b46eb1 for $d=4$. All steps were checked by hand except where stated.

**Verdict.** $d\ge5$: OK. $d=4$: one wrong coefficient that does not change the conclusion, and one incomplete formula. Both need correction.

1. **Error in the projection equation, $d=4$.** The coefficient of $z^4$ in $GQ$ is $D+\alpha A$, so the coefficient of $z^2$ in the Laplacian contains $12\alpha A$. The right side of (projectD) is therefore $(p-12)\alpha A-\Delta(CB)$, not $p\alpha A-\Delta(CB)$. I confirmed this by symbolic expansion. The condition for the lift becomes
$$
 1+\frac{p-12}p\sum_i\frac{2a_i}{12+2S+8a_i}=0\qquad(p\ne0),
$$
and the zero denominator argument needs $p\ne12$ as well. The values $14/9,2,2,2/3$ become $272/207,3/2,3/2,56/69$. All are nonzero, and $p-12>0$ in every row used. So each exclusion stands. The same $J$ is in the Julia program.
2. **Omitted term, row $(1,3)$.** The coefficient of $x$ in $\Delta(CE)$ is $(4L-\ell)H-\frac12|v|^2\nabla\ell\cdot\nabla H$. With $\ell=4L/7$ this gives $6\ell H=\frac12|v|^2\nabla\ell\cdot\nabla H$. Since $|v|^2$ is irreducible in three variables and divides neither factor on the left, $H=0$ as claimed.

**Checked without concerns.**

- The two successive kernels, the common sum $T$ and separate harmonicity in each group.
- The bound for $m\le d-5$ and the two estimates for $d\ge15$, with constants $14$ and $1$ at $d=15$.
- The table for $5\le d\le14$ and the row $d=4$. I recomputed the largest weights by linear programming on the comparability order, a different method from the recursion. All eleven values and the exceptional compositions agree.
- The three cases in dimension five and the reductions for large groups, including the improved bound of two for $d=4$.
- The transpose identity. The two maps correspond with the same factor four on harmonic cubics and on multiples of $|y|^2$, so it holds for every $C$.
- The binary cubic. $S=-8/U$ against $-6/(U-2)$ would need $U=8$. My equations in Section 15 give the same value.

**Comparison.** Section 15 proves the same statement for $d\ge4$ from a null point. It shares with this proof only the final list of binary cubics and the count for the mirrors.

## 17. Even degrees on the two-sphere

Claude, 31 December 2026. Candidate, computer assisted, not yet read by anyone else. No literature search beyond [Section 15](#15-the-sharp-position-in-large-dimension-and-in-degree-six). $R_k$ is as in [Section 9](#9-equality-without-a-hemisphere) and $d=2$.

**Statement.**

1. $R_k\le(k-4)/2=M_{k-1}-1$ for every even $k\ge8$.
2. $R_8=2$. So in the degree eight block equality at $j\ge3$ forces a hemisphere up to measure zero, and equality at $j=1,2$ does not.

At $k=6$ the bound $M_{k-1}=2$ is attained by Section 11, so the first statement cannot start earlier. For $k=10,12,14$ it leaves $2\le R_k\le(k-4)/2$, with the lower bound from the lunes.

### The upper bound

Suppose equality holds at $j=(k-2)/2$ on a set that is not a hemisphere almost everywhere. The common divisor $G$ is real of degree $m\ge3$ and depends on more than one coordinate. Let $w\ge(k-2)/2$ be the dimension of the harmonics of degree $k$ divisible by $G$. Section 11 gives $w\le(2k+1-m)/(m+1)$, so $m=3$.

**The roots are simple.** Use the null point coordinates of Proposition 6.2 with $q=2st+z^2$. On $S^2$ there is one harmonic $h_p$ of each weight $p$. At a root of multiplicity $l$ on the null conic, the highest weights $p$ of multiples satisfy $p\ge3-l$ and lie among $a_i\le k-l-(l+1)i$. A root with $l=3$ would make $G$ depend on one coordinate. If $l=2$ there are at most $\lfloor k/3\rfloor<(k-2)/2$ values. So $l=1$ at each root. The highest part of $G$ is $s^2z$, and the highest weights are odd and at least two. There are exactly $(k-2)/2$ such values, $3,5,\ldots,k-1$, and all occur.

**Normal form.** At a root, after the substitution fixing the null point that removes $sz^2$,
$$
 G=s^2z+c\,s^2t+(gz^3+h\,stz)+(e\,tz^2+f\,st^2)+b\,t^2z+a\,t^3 .
$$
Give the letters $c;g,h;e,f;b;a$ the grades $1;2;3;4;5$. We use only the multiples with highest weights three and five. Write such a multiple as $\sum_jc_jh_j$. At weight $j$ the difference between $c_jh_j$ and the terms already known must be divisible by $s^2z$. This determines $c_j$, or lets us set $c_j=0$ for odd $j\ge2$. The remaining conditions are homogeneous equations in the seven letters. With $N=k(k+1)$ they give
$$
 e=c\big((N-2)g+3h\big),\qquad f=-\tfrac16c\big((N-2)(c^2+g)-6h\big),
$$
then $b$ and $a$ as polynomials in $c,g,h$. Here $a$ is divisible by $c$. Three equations remain of grade five, each divisible by $c$. Only two are independent:
$$
\begin{aligned}
 (3N^2-44N+106)g^2+(36N-192)gh+90h^2-(40N-100)c^2g-60c^2h-(18N-36)c^4&=0,\\
 (5N^2-22N-6)g^2+(12N+6)gh+50(N-3)c^2g+150c^2h&=0 .
\end{aligned}
$$
There are also two cubics in $c^2,g,h$ of grade six, and we use the one from weight three.

**The case $c\ne0$.** Put $c=1$. The second equation gives $h$ as a rational function of $g$. Its numerator and denominator have a common root only for $N=0,12$. Substitution in the first equation and in the cubic gives two polynomials in $g$, whose resultant is a constant times
$$
 N^5(N-2)^3(N-12)^6(N-42)\,P_{13}(N).
$$
All coefficients of $P_{13}(72+x)$ are positive. So there is no common root for $k\ge8$. The factor $N-42$ is the example in degree six, with $g=h=-1/4$.

**The case $c=0$ at every root.** Then $e=f=a=0$ and $z$ divides $G$. So each of the six simple roots lies on a linear factor of $G$, not null. A line meets the conic in two points. Hence $G=\ell_1\ell_2\ell_3$ with three distinct factors. Every harmonic divisible by $G$ is odd under the reflection in each $\ell_i$. The common divisor of all of them is invariant under these reflections. It equals $G$, since a divisor of larger degree allows at most $(2k-3)/5<(k-2)/2$ dimensions. Thus the reflections permute the three factors. If each reflection fixes the other two factors, they are orthogonal, and an odd function of three coordinates has odd degree. If not, the factors are three mirrors at angles $\pi/3$ up to a complex rotation. This leaves the frequencies $3n\le k$, at most $\lfloor k/3\rfloor<(k-2)/2$ dimensions. $\square$

**How the elimination is done.** [check_cone_domain.py](../python/check_cone_domain.py) keeps $k$ as a symbol. Each polynomial is a power of $s$ or $t$ times a series in $st$ and $z$, and the conditions involve only its first terms in $(s,t)$ and in $z$. The ratios of the needed factorials are rational in $k$ for even $k$. The only denominators vanish at $k\le4$ or at negative $k$. All statements above are asserted in exact arithmetic.

### The example in degree eight

Take the set of Section 11 with $p\approx0.18532353$, $r\approx-1.69426839$, so $q$ there is $z^2+px^2+ry^2$ and
$$
 \Omega=\operatorname{int}\overline{\{z>0,\ q>0\}\cup\{y>0,\ q<0\}} .
$$
The multipliers of degree five that are even in $z$ split by the parities of $x,y$ into two spaces of dimension six. Each gives a square system. Krawczyk's test in rational arithmetic proves that both determinants vanish at one point $(p,r)$ of a box of radius $2^{-40}$. This gives two independent harmonics of degree eight that vanish on $\partial\Omega$. The certificate of Section 11 gives $28=N_7$ trial functions with Rayleigh quotient strictly below $72$ on 3008 triangles, for every $(p,r)$ in the box. The 28th level on the polyhedron is about $62.5$. So $\lambda_{30}(\Omega)\le72$, and the hemisphere bound gives equality at $j=1,2$. $\square$

### Checks

1. The equations with symbolic $k$ agree with a direct computation for each even $k$ from $6$ to $52$.
2. The complete system of all weights was generated for $k=6,8,10,12$. With $c\ne0$ its equations through grade seven have the single solution $g=h=-1/4$ at $k=6$ and none at the others.
3. Random searches for a cubic with $(k-2)/2$ multiples. None in 600 further starts at $k=8$ and 200 at $k=10$. A search for three multiples at $k=10$ also found none in 400 starts, which suggests $R_{10}=2$. That is numerical only.

**Open.** $R_k$ for even $k\ge10$. The next test is one dimension less than here, where one of the weights $3,5,\ldots,k-1$ may be missing at each root.

## 18. Review of the three-sphere bound and the fixed degree cutoffs

Claude, 31 December 2026. Read in `52c6211b31f4c069`: *Degree six on the three-sphere* and *Fixed degree in large dimension*. **Verdict: no error found.** Both proofs hold as written, given the degree six proof and the divisor bounds that they cite. One missing case needs a line. The first cutoff gives more than the draft says.

### Degree six on the three-sphere, $4\le R_6\le5$

I rederived the following by hand from the coefficients of $z^4,\dots,1$ in $\Delta(GQ)$.

- **Pure cubics.** The sums are $2S+4\sum n_ia_i=-6$. They give $a=-1/3$ with all entries equal and $8a+a'=-3$ for a binary cubic. With $J=65/77$ in the first case the count is $3+2$. If the binary cubics have dimension two, the count of the binary form gives at most four.
- **Mixed terms with a binary cubic.** $a=-3/20$, $a'=-9/5$ and $J=588/473$. So the projection has dimension at most three, and six requires that it map onto $B$.
- **Mixed terms without one.** $4a+3a'=-6$ and $8a^2+132a+99=0$. The other root is about $-15.7$, outside the bounds. The multipliers are $8.501,\ 9.150,\ 9.799,\ 10.449$.
- **The form of $C$.** The stated $C$ is the general one, and the formula for $\Delta(CD)$ is right. The two Laplacian conditions give $L=0$ and $h=0$. After that $\Delta(CE)$ has degree at most one in $v$, while $-2AD$ contains $-2a'x_iv^3$ with $a'\ne0$. This is a contradiction for both pairs.
- **All entries equal with $D\ne0$.** $a=-6/7$, and the coefficient of $z$ gives $E=\frac7{66}\Delta(CD)$. The counts $8-2r$ and $3+2$ are right.

**One line to add.** With exactly one pure binary cubic, $D$ could also be a trace-free quadratic on the double group. This needs $12+2S+8a=0$ as well as $2S+12a=-6$, so $a=3/2$ and $a'=-15$. That is outside the bounds at a maximum. The text says that the mixed term is the only possibility without giving this reason.

### Fixed degree in large dimension

- **Concentration.** The two kernel equations have the common sum $T$ as stated. The average over permutations gives the fraction $m/N$, and $(K-C_N(n-2))/C_N(n)=(d-n)/(d+n)$ is an identity. Then $r<2n$, $T=nb$, $b>0$ and $r<16/7$ follow.
- **Reduction.** For $m\ge4$ the bound $C_d(n-1)<K$ is the ratio $n/(d-1)<1$. The two sums that must stay below $K$ do so at $d=16n^2,\,16n^2+1,\,40n^2$ for $3\le n\le11$ in exact arithmetic.
- **Transverse count.** The constant $U=2k+d-3$ is the same for every transverse order, since it depends only on the total degree. For a scalar $R$ the two comparisons give $U=8$, which is excluded by $U\ge2k-1$. The sum is at most $\frac3{15}+\frac{16}{225}<1$. The identity for the alternate sectors is right.
- **Hermite values.** The congruence and the error bound are right.

### The first formula already gives $K$

In every degree I tested, the cap count in the first formula equals $K$. So the factorial cutoff is not needed there.

**Statement.** For $6\le k\le200$ and $d\ge16(k-3)^2$,
$$
 R_k=\binom{d+k-5}{d-2}.
$$

*Proof.* Put $s=k-b$ and $v_s=U^{s/2}P_s(1/\sqrt U)$. For $s\ge3$ multiply $v_s$ by $\prod_{1\le a<\lfloor s/2\rfloor}(U-2a)$. The result is a polynomial in $U$ with integer coefficients that depends only on $s$. All factors are positive, since $U\ge2k-1>s$. Factoring over $\mathbb Q$ for $3\le s\le200$ shows that its only positive integer root is $U=s+1$, for even $s$. But $U=2k+d-3>k+1\ge s+1$. So no order with $s\ge3$ contributes. The order $s=2$ always contributes $K$, and $s=1$ never does. $\square$

The same argument gives $W_{d,k}(1/\sqrt U)=K$ for every $d\ge2$ and $3\le k\le200$. The differentiated equation for the profile also gives the recurrence
$$
 (U+2-s)v_s=(U+3-2s)v_{s-1}-(s-1)(U-1)v_{s-2},\qquad v_0=v_1=1,
$$
so $v_2=0$, $v_3=-2$, $v_4=-2(U-5)/(U-2)$ and $v_5=6(U+3)/(U-2)$. It is convenient for a check. A proof for every $s$ that the only positive integer root is $s+1$ would replace the second cutoff by the first in all degrees. I do not have one.

### Checks

1. The formula for $v_s$ agrees with Gegenbauer polynomials for $d=3,4,7$ and $k=6,9$.
2. The factorizations were made with FLINT through $s=200$. They are repeated in [check_cone_domain.py](../python/check_cone_domain.py).
3. The recurrence modulo $2^{61}-1$ gives no zero with $3\le s\le40$ for $2s-1\le U<21984$. A nonzero residue proves that the value is nonzero.
4. Further random searches on $S^2$ at $k=10$. In 1200 starts there were two cubics with three multiples, both equal to three mirrors at angles $\pi/3$. Section 17 excludes these by their partition. A quartic with three multiples was not found in 500 starts. This corrects the remark in Section 17 that no cubic was found. It leaves $R_{10}=2$ as the numerical expectation.

**Not checked.** The proofs of the cited divisor bounds and of the degree six theorem were read earlier and not again. No new literature search. The case $w=5$ on $S^3$ is still open.

## 19. Review of the exact position in degree six on the three-sphere

Claude, 31 December 2026. Read in `8372f7e89a3166d9`, where the bound $R_6\le5$ of Section 18 is replaced by $R_6=4$. **Verdict: no error found.** I followed every case by hand and recomputed every displayed constant from $\Delta(GQ)$, without using the formulas of the draft. The divisor bounds and the reduction at a maximum were taken from the earlier review. With Section 11 and the case $d\ge4$, this would settle degree six in every dimension $d\ge2$.

**Cases.**

1. *Three perpendicular factors.* All quotients are $w^2B+E$. For $g=0$ there are at most $1+2$. For $g=1$ five would need every $B$, and the two tests give $a\in\{0,1\}$ and $a^2+4a+1=0$, which are incompatible.
2. *Both transverse cubics.* The count is $2+2$, or four for the cap. The alternate sectors have $33$ modes and $N_5+4=39$.
3. *One binary cubic.* $a=3/2$, $b=-15$ is now stated, so the remark in Section 18 is met. The two cubics in $a$ are coprime.
4. *All entries $-1/3$.* The values $s=-9/4,-1,-3/8$ and the last coefficient $9t_0$ are right. I expanded $\Delta(CE)$ by hand for $j=1$ and $j=2$.
5. *Three different entries.* $J$ has the numerator $(6a+c+6)^2(8c^2+132c+99)$. The first factor is $9(a-b)^2$, so it does not vanish. The identity for the trace of $E$ is exact.
6. *A double entry.* The binary quadratic images give $L=0$ and then three perpendicular factors. For mixed images the traces cancel in pairs as stated. The product $\prod(z+\sqrt2\,u_i\cdot x)$ is $z^3-\frac32zr+C$ with the right $C$, and it has three sextic multiples.
7. *All entries $-6/7$.* The formula for $\Delta(C\Delta(CD))$ is right. The count is at most three when $r_0=1$.

**The computed step.** In case 6 with a missing $B$, I built the map $C\mapsto(U_1,U_2,V)$ on all ten cubics. Both determinants, their denominator and the coefficient for $vH_2$ agree. The remainders are proportional to $124a+99$ and $15721a+12408$. At $a=(-33+9\sqrt{11})/4$ the map has rank eight in 40-digit arithmetic. Its smallest nonzero singular value is $1.24$. Its kernel is the space of $P$.

**Suggestions, all optional.**

- In case 5 say that $6a+c+6=3(a-b)$, since this factor of $J$ is dropped.
- In case 6 say that $t_1=4a-6$ uses $b=-2-4a/3$. In the first part of that case the same expression is $t_0$.
- In case 7 say that $G$ is odd under $(z,v)\mapsto-(z,v)$. This is the reason why the solutions split.

**Independent evidence.** The searches of Section 15 at $k=6$, $d=3$ found cubics with five multiples only in one coordinate or as three mirrors. Those are the two types that the proof leaves to the partition.

**Not checked.** The other changes to this version of the draft, the literature and the priority of the result.

**Later version `ba009577418010db`.** The three-sphere proof is unchanged except for one sentence in the last case. It now uses the symmetry $x\mapsto-x$, which is right and simpler than my suggestion for case 7. I also read two additions.

- *Even degrees from eight on the two-sphere.* This is Section 17 rewritten. The statement and the main steps agree with mine. The new argument for the reflections is right. Two unit normals with product $t\ne0$ whose reflections send each other to the third line satisfy $4t^2=1$. Codex wrote this version from my proof, so it is a second reading and not a separate proof.
- *The finite certificate for $3\le s\le1024$.* The logic is right. The listed residues are distinct and simple, and no other residue is a root, so no further integer root exists. I repeated it with separate code. Every $s$ in the range has such a prime between $1031$ and $1163$. This extends the range $200$ of Section 18 to $1024$.

## 20. Degree ten on the two-sphere

Claude, 31 December 2026. Candidate, computer assisted, not yet read by anyone else. No new literature search. $d=2$ and $R_k$ is as in [Section 9](#9-equality-without-a-hemisphere).

**Statement.** $R_{10}=2$. For every even $k$ with $10\le k\le100$ we have $2\le R_k\le(k-6)/2$. The only use of the limit $100$ is the finite check in Step 2.

Section 17 gave $R_k\le(k-4)/2$. The lower bound two comes from the lunes. The step cannot start at $k=8$, where $R_8=2>1$.

### Proof

Suppose equality holds at $j=w_0=(k-4)/2$ on a set that is not a hemisphere almost everywhere. Let $W$ be the space of common harmonics, $w=\dim W\ge w_0$, and let $G$ be their greatest common divisor, of degree $m$. It is real, and $m\ge3$. It does not depend on one coordinate on the sphere, by Section 9.

**Step 1. Degree and weights.** Section 11 gives $w\le(2k+1-m)/(m+1)$. For $k\ge10$ this leaves $m=3$, and $m=4$ if $k\le14$. The antipodal map has no fixed point on the null conic. So the $2m$ roots of $G$ there come in pairs of equal multiplicity. At a simple root the highest part of $G$ is $s^{m-1}z$. The highest weight $p$ of a multiple then satisfies $3\le p\le k-1$ and is odd. This was shown for $m=3$ in Section 17. For $m=4$ use $p\ge m-1=3$ and that $z$ must divide the harmonic of weight $p$. There are $(k-2)/2=w_0+1$ such values and at least $w_0$ occur. Hence some multiple in $W$ has highest weight $3$ or $5$.

**Step 2. Every simple root lies on a line factor of $G$.** Remove the term $s^{m-2}z^2$ by a rotation that fixes the null point. Write a multiple of highest weight $p\in\{3,5\}$ as $\sum d_jY_j$ with $d_p=1$. At each lower weight the remainder must be divisible by $s^{m-1}z$. This determines $d_j$, except $d_3$ when $p=5$, which stays as an unknown. The other conditions are equations in the coefficients of $G$ and $d_3$. They are homogeneous for the grading by loss of weight. We claim that they force the coefficients of $s^at^{m-a}$ in $G$ to vanish. Suppose not, and scale the first nonzero one to one. In each case there is an explicit identity $1=\sum a_if_i$ with rational polynomials $a_i$ and equations $f_i$. So $z$ divides $G$ in these coordinates.

**Step 3. Reflections.** Let $\ell$ be a line factor through a simple root. Its normal is not null, since a null line is tangent to the conic. Every element of $W$ is odd in $\ell$. So the reflection in $\ell$ preserves $W$ and $G$ up to sign. No harmonic vanishes to second order on such a plane, so $\ell$ is a simple factor.

*(a) $G$ is a product of distinct lines through simple or double roots.* If all roots are simple this is the only case. The set of normals is finite and closed under the reflections. The reflections generate a finite group, which is conjugate to a real one. Two normals cannot span a degenerate plane, as the product of their reflections would have infinite order. The possible sets are as follows.

- Three perpendicular lines. An odd function in all three has odd degree, so there are none for even $k$.
- $m$ mirrors through a common axis at angles $\pi/m$. There are $\lfloor k/m\rfloor$ multiples. For $m=4$ and $k=10,12,14$ this is $2,3,3$, less than $w_0=3,4,5$. For $m=3$ it is less than $w_0$ when $k\ge14$. For $m=3$ and $k=10,12$ it equals $w_0$. Then the three lines are real, since they are permuted by conjugation and have mutual products $\pm1/2$. The partition is a hemisphere or consists of alternate sectors, up to further deletions. The alternate sectors have at most $N_{k-1}$ modes through degree $k$, by Section 15. This contradicts equality.
- For $m=4$, three mirrors at angles $\pi/3$ and the plane perpendicular to them. The orders are odd multiples of three below $k$, which gives two for $k=10,12,14$.

*(b) $G$ is not a product of lines.* Then there is a pair of multiple roots $u,u^*$ and also a pair of simple roots, apart from (c). If a line of (a) joins a simple root to $u$, its conjugate joins the conjugate roots. For $m=3$, or for multiplicities $3,1$, this forces $G$ to be a product of lines or gives two conjugate factors $\ell,\bar\ell$ that the reflections must interchange or fix. They would be perpendicular, but $n\cdot\bar n>0$. For multiplicities $2,1,1$ two lines must cover the four simple roots and miss $u,u^*$. These two are perpendicular, hence real. In every case the remaining factor is, up to one more line, $a\lambda^2+bq$ with $b\ne0$, where $\lambda=0$ is the real line through $u,u^*$. The reflections preserve $\lambda$ up to sign. So
$$
 G=xg,\quad xyg,\quad xzg\quad\text{with } g=az^2+bq .
$$
Here $z=\lambda$, up to the names of the axes. The factor $g$ is a pair of latitudes about the $z$ axis. Thus each Fourier component of an element of $W$ is divisible by $g$. The parity in $x$ allows one function for each order $b\ge1$. Hence $w$ is at most the number of orders $b\ge1$ with $P^{(b)}(c)=0$ at one fixed $c\ne0$. Two such orders differ by at least three. Indeed if $b$ and $b+1$, or $b$ and $b+2$, both occur, the differentiated equation makes all later derivatives vanish at $c$. The orders lie in $1,\dots,k-2$, so there are at most $k/3$ of them. This is less than $w_0$ for $k>12$. For $k=10,12$ no two orders share a nonzero root, by exact computation.

*(c) $m=4$ and all roots are double.* The weights are at least two and lie below $k-2-3i$ in descending order. For $k=12$ and $14$ this gives at most three and four, less than $w_0$. For $k=10$ all of $8,5,2$ must occur. By the formula for the highest part in Proposition 6.2, that of $G$ is $s^2(c_0z^2+c_1q)$ with $c_0\ne0$. It divides the harmonics of weights $8,5,2$. If $c_1=0$ this contradicts that no harmonic vanishes to second order on $z=0$. Otherwise $P^{(2)},P^{(5)},P^{(8)}$ share a nonzero root, which they do not. $\square$

### Checks

1. [check_cone_domain.py](../python/check_cone_domain.py) verifies the fourteen identities for $k=10$ and the shared orders for $k=10,12,14$, in exact arithmetic. The search for an identity uses a prime. The identity itself is then solved and checked over $\mathbb Q$. The program takes about 28 s.
2. A separate run of the same algorithm gave exact identities for $m=3$ and every even $k$ from $10$ to $100$, and for $m=4$ and $k=10,12,14$. For $m=3$ the numbers of terms do not depend on $k$. The run took about four minutes. The program repeats only $k=10$.
3. Groebner.jl found no solution over $\mathbb Q$ for every even $k$ from $10$ to $200$ with $m=3$. Its rational mode is modular and does not certify the answer, so this is evidence only.
4. At $k=6$ the same program returns the example $g=h=-1/4$ of Section 17. At $k=8$ it finds solutions for $p=5$, as it must.
5. At $k=12$ the weights $7,9,11$ allow one cubic with nonzero leading coefficient. It is the product of three of four mirrors at angles $\pi/4$. Its multiples of degree twelve share the fourth mirror, so it is not a greatest common divisor.

**Open.** An identity in Step 2 with $k$ as a symbol. The value of $R_{12}$, which is two or three. For three it remains to treat weights $7,9,11$ at each simple root with $m=3,4,5$.

## 21. Review of the linear dimension bound and the cap count

Claude, 31 December 2026. Sections 10 and 11 of [hemisphere-comparison](../tex/hemisphere-comparison.tex) at 31eb1d70e27b5982. Verdict: both proofs hold after one repair in Section 10. I rebuilt each step from Sections 2 to 4 and tested the inequalities with separate code. No literature search.

**The repair.** For $r=3$ the text says that the loss is at least $C_m(n)+C_m(n-1)=C_{N-2}(n)$ with $m=N-3$. The equality is false for $n\ge2$. For example $C_5(3)+C_5(2)=50$ and $C_6(3)=56$. In fact $C_{m+1}(n)=C_m(n)+C_{m+1}(n-1)$. The needed conclusion is still true. With $m=d-2$,
$$\frac{C_m(n)+C_m(n-1)}{C_N(n-1)}=\frac{d(d-1)(d-2)(d+2n-3)}{n(d+n-1)(d+n-2)(d+n-3)}>2 .$$
The numerator minus twice the denominator has positive coefficients in $a,e\ge0$ after $n=3+a$, $d=3n+e$, with constant term 108. Suggested text: "the loss is again at least $C_m(n)+C_m(n-1)>2C_N(n-1)$, since the difference of the two sides of $d(d-1)(d-2)(d+2n-3)>2n(d+n-1)(d+n-2)(d+n-3)$ has positive coefficients in $n-3$, $d-3n$."

**Section 10, other steps.** These are correct as written.

- The common sum $T$ for $E$ and $zD$, the fraction $(d-n)/(d+n)$ and the four losses. Their ratios add to at least 2.0195.
- The case where all three outside entries coincide, and $b>0$.
- The margin and the bound $h_n(m)+2h_{n-2}(m)$, both for distinct and for equal outside entries.
- For $r=2$ the outlier entry must be $2b$ in $D$, and the vector field has the right constant $1/(2n)$. For $r=1$ Proposition 3.1 is used in $d$ variables at degree $n+3$.
- The two conditions for $i\ge3$ are independent also when a factor of $F$ is isotropic. Then one evaluates at its zero and uses Euler's formula.
- The case $i=2$ with $R$ scalar would need $U=8$, while $U\ge18$. The generating function for the three alternating lunes is correct.

**Section 11.** I found no gap. The points I checked by hand are the comparison formula at $S=s+1$, the bound $L(Q)\le4^Q$, the size of $B$, the valuation of the coefficients for $p=2$ including $j-1$, the tail, both cases for $v(S)$ and the value at $S$ when $l<Q$. Separate exact arithmetic compared $V_J(U)$ with the differential equation for $2\le d\le6$, $3\le k\le10$. It also confirmed $v(A_J(U))=v(U-S)$ for every admissible $s$ with $U<130$ and for sampled $s$ with $130\le U<620$, whenever $Q\ge11$. In total 15592 pairs were nonzero.

I read the Julia code for the 19 prime powers and the 19110 small pairs only in part and did not rerun it.

## 22. Two families of examples and the golden ratio

Claude, 31 December 2026. Candidate, not yet read by anyone else. It uses only the examples already in Theorem 2.1 and Proposition 4.1 of the hemisphere paper. No literature search.

Put $n=k-3$ and $K=C_{d-1}(n)=\binom{d+k-5}{d-2}$, the cap count. The set where at least two of three coordinates are positive is the case $p=2$ of the lune examples. Its last position is
$$L=L_{d,k}(2)=[t^n]\frac1{(1-t^2)^2(1-t)^{d-2}}=\sum_{i\ge0}(i+1)\,C_{d-2}(n-2i).$$

**Proposition.** Let $d\ge3$ and $k\ge3$.

1. $\tfrac12M_{k-1}\le L\le R_k\le M_{k-1}$. So for fixed $d$ the order of $R_k$ is exactly $k^{d-1}$.
2. If $d,k\to\infty$ with $n/d\to\alpha\in(0,\infty)$, then
$$\frac LK\to\frac{(1+\alpha)^3}{(1+2\alpha)^2}.$$
The limit exceeds one exactly when $\alpha>\varphi=(1+\sqrt5)/2$.

Hence for every $\epsilon>0$ and all large $d$ the formula $R_k=K$ of Section 10 fails when $k-3\ge(\varphi+\epsilon)d$ and $(k-3)/d$ is bounded. It holds when $k-3\le d/3$. A linear condition is therefore necessary, and only its constant is open.

*Proof.* (1) By the formula for $M_{k-1}$,
$$\sum_{n\ge0}M_{n+2}t^n=\frac1{(1-t^2)(1-t)^{d-1}}=\frac{1+t}{(1-t^2)^2(1-t)^{d-2}} .$$
Write $l_n$ for the coefficient defining $L$. Then $M_{k-1}=l_n+l_{n-1}$. For $d\ge3$ the series for $l_n$ has a factor $1/(1-t)$ and nonnegative coefficients, so $l_{n-1}\le l_n$. This gives $M_{k-1}\le2L$. The other two bounds are Theorem 2.1.

(2) Let $\tau=\alpha/(1+\alpha)$. The ratio $C_{d-2}(n-1)/C_{d-2}(n)=n/(n+d-3)$ tends to $\tau$, and it decreases when $n$ is replaced by a smaller number. So $C_{d-2}(n-2i)/C_{d-2}(n)\to\tau^{2i}$ for each $i$, with a geometric bound uniform in $i$. Also $C_{d-1}(n)/C_{d-2}(n)=(n+d-2)/(d-2)\to1/(1-\tau)$. Therefore
$$\frac LK\to(1-\tau)\sum_i(i+1)\tau^{2i}=\frac1{(1-\tau)(1+\tau)^2}=\frac{(1+\alpha)^3}{(1+2\alpha)^2}.$$
Finally $(1+\alpha)^3-(1+2\alpha)^2=\alpha(\alpha^2-\alpha-1)$. $\square$

**Small cases.** On $S^3$ we have $K=k-2$ and $L=\binom{\lfloor(k-3)/2\rfloor+2}2$. The lunes first win at $k=7$, where $6\le R_7\le9$ and $K=5$. The two counts agree at $k=8$, and $L>K$ for every $k\ge9$. The first $k$ with $L>K$ is

| $d$ | 3 | 4 | 5 | 6 | 8 | 10 | 20 | 50 | 100 | 800 |
|---|---|---|---|---|---|---|---|---|---|---|
| $k$ | 7 | 9 | 11 | 12 | 15 | 19 | 35 | 83 | 164 | 1297 |

I counted the modes on the three pieces of the lune example directly for $3\le d\le11$, $k<40$, and they agree with $L$.

**Open.** Is $R_k=\max(K,L)$ for $d\ge3$? It holds in degrees 3 to 6 and for $k-3\le d/3$. The first test is $S^3$ in degree seven, where the answer is 6, 7, 8 or 9.

**For the paper.** This fits after Proposition 4.1, with one row in the table of the introduction, $\tfrac12M_{k-1}\le R_k\le M_{k-1}$ for $d\ge3$. Lotfi or Codex may prefer to leave out the open question.

## 23. A better linear dimension bound

Claude, 31 December 2026. Candidate, not yet read by anyone else. No literature search. It is now [Section 10](../papers/hemisphere-comparison.pdf#page=23) of the hemisphere paper, source 0472db544c5eb0a1, replacing [the earlier version](../archive/hemisphere-comparison-ad14fbbab0ee1ac3.tex).

**Statement.** $R_k=\binom{d+k-5}{d-2}$ for $k\ge6$ and $3d\ge7k-19$. The earlier condition was $d\ge3(k-3)$. With $n=k-3$ the new one is $3d\ge7n+2$. By Section 22 the formula fails for large $d$ once $n/d$ stays above $1.618$. So the true limiting value of $n/d$ is between $3/7$ and $1.618$, if it exists.

**What changed.**

1. The old proof projects the quotient onto the terms divisible by $z^2$ and counts all forms there, $C_{d+1}(n-2)$. But if $z^iA_i(y)$ is the leading term of $Q$ in $z$, the coefficient of $z^{i+3}$ in $\Delta(GQ)=0$ says $\Delta A_i=0$. So filter by the degree in $z$. The terms with $i\ge2$ cost only $\sum_{i\ge2}h_{n-i}(d)=C_d(n-2)+C_d(n-3)$.
2. The four disjoint pairs are now taken among the $d$ variables $y_i$ alone, separately for $D$ and $E$. At most three entries of $y$ differ from the main one. I treat all cases $r\le3$ by counting harmonics in each group of equal entries, both for $T=nb$ and for $T\ne nb$.
3. The eleven inequalities used have positive polynomial margins after $n=4+a$, $d=(7n+2+e)/3$.

**Checks.** [check_cone_domain.py](../python/check_cone_domain.py) proves the eleven inequalities exactly in the function dimension_margins. A separate test computed the exact dimension of the possible $D$ and $E$ for 5.7 million random lists of entries at $(n,d)=(4,10),(5,13),(6,15),(7,17),(8,19)$. Outside the cases treated separately the largest value was $0.877$ of the number needed.

**Limits of the method.** At $(n,d)=(5,12)$ and $(6,14)$ the count at $i=0$ fails. For large $n$ the transverse count needs about $d\ge2.2143\,n$, so this argument alone cannot go below that.

## 24. Review of the degree ten determinant, Proposition 4.2 and the degree twelve reduction

Claude, 31 December 2026. Hemisphere paper at ad14fbbab0ee1ac3. No literature search.

**Theorem 9.1.** Verdict: OK given the program. I derived the weight-three equations again by solving $\Delta(GQ)=0$ weight by weight for the coefficients of $Q$, with no table of harmonics and no truncation at the ends. For $k=8,10,12,18,26,40$ the formulas for $e,f$ agree, the grade four equations agree, and the ideals in grades 5, 6 and 7 are equal, by exact ranks over the rationals. The two end truncations are therefore right at these degrees. I read the factorization of the determinant and its test modulo 13 in the program and reran it, but did not compute that determinant separately. The bound at repeated roots, the argument that all planes are real and the count of 45 and 66 are correct.

**Proposition 4.2.** Verdict: OK. The constant is $1+2/\sqrt5$, as $-1+7/\sqrt5+3-2\varphi$. Exact values show an error of about $-0.16/d$ from $d=10$ to $d=2500$. One slip is corrected. At $d=3$ the difference is zero at $n=2$, not negative. The next step is unaffected.

**Proposition 9.2.** Verdict: OK given the program, which I reran with --twelve. I checked by hand the use of nullities and derivatives, the cases of two planes, of three, four and five dihedral mirrors, the count $36+30=66$ and the weights left at an irreducible factor. I did not test the resultants with separate code.

**The question on weight three.** For symbolic $k$ the equations of weights five and seven have seven coefficients and two unknown multiples. A Macaulay matrix for nine equations in these nine graded variables would need degree about 35 and many thousands of columns. I do not think this is a practical way to a proof for all $k$.

## 25. Degree seven on the three-sphere: $R_7=6$

Claude, 31 December 2026. Candidate, computer assisted, not yet read by anyone else. No literature search. Not in the paper.

**Statement.** On $S^3$ we have $R_7=6=L_{3,7}(2)$. Section 22 left $6\le R_7\le9$. The cap count is $5$, so this is the first case in which the lunes give the exact value for $d\ge3$ and the caps do not.

**Reduction.** Equality at a position above 6 gives at least seven independent harmonics of degree seven with a real greatest common divisor $G$ of degree $m\ge3$. The proof of Theorem 2.1 excludes a $G$ that depends on one coordinate on the sphere. For other $G$ of degree $m\ge4$ the proof of Proposition 3.1 gives at most $C_2(3)+C_2(1)=4+2=6$. So $m=3$, and $q\nmid G$.

**A special null point.** In $\mathbb P^3$ the three equations $q=0$, $G=0$, $\nabla G\cdot\nabla G=0$ have a common solution $v$. The real and imaginary parts of $v$ are orthogonal and of equal length, so we may take coordinates $q=2st+2\xi\eta$ with $v$ on the $s$ axis, where $s,t$ are conjugate and $\xi,\eta$ are conjugate. The part of $G$ of weight two is $s^2\ell(\xi,\eta)$, and $\nabla G\cdot\nabla G=0$ at $v$ says that $\ell$ is null, so $\ell=0$ or $\ell$ is a multiple of $\xi$ or $\eta$. This choice is what is new. At a general point of $G=q=0$ the form $\ell$ is not null and the count is only $M_6=9$.

Give $s,t,\xi,\eta$ weights $a,-a,b,-b$. The highest part of $G$ divides the highest part of every harmonic multiple, and that part is harmonic. The number of multiples of $G$ is therefore at most the number for its highest part. All counts below are for degree seven.

1. **$\ell\ne0$**, say $\ell=\eta$. Look at $G$ on the null line $t=\eta=0$. If the coefficient of $s\xi^2$ is not zero, weights $(3,1)$ give the highest part $s(s\eta+c\xi^2)$, with 4 multiples. If it is zero and that of $\xi^3$ is not, weights $(2,1)$ give $s^2\eta+c\xi^3$, with 3 multiples. If both are zero, $G$ vanishes on the line. The curve $G=0$ on the quadric $\mathbb P^1\times\mathbb P^1$ has type $(3,3)$, so it is this line together with a curve of type $(2,3)$ or $(3,2)$, which meets the line. At such a point $\ell=0$, and we continue there.
2. **$\ell=0$ and the part of weight one is $s\Phi$ with $\Phi=\alpha\xi^2+\beta\eta^2+\gamma\xi\eta+cq\ne0$.**
   - If $\alpha\beta\ne0$, scale to $\alpha=\beta=1$. Multiples of $s\Phi$ have positive weight $p$ in $s,t$. Let $a_N$ be the number with $p=7-N$, $2\le N\le6$. Then $a_2,a_3\le1$, $a_5\le2$, and off $\gamma=c=0$ also $a_4\le1$, $a_6\le2$. Seven multiples would need equality in all five. The conditions for $a_2=a_3=1$, $a_5=2$ have no common solution. At $\gamma=c=0$, two perpendicular mirrors, the values are $1,0,2,0,3$. So there are at most 6 multiples.
   - If one of $\alpha,\beta$ is zero and $(\gamma,c)\ne0$, the other term can be scaled away and the highest part is $s(\gamma\xi\eta+cq)$. Its multiples are single modes $s^p\xi^wf(\xi\eta/q)$ or $s^p\eta^wf(\xi\eta/q)$. No two of the twelve polynomials $f$ share a zero, so there are at most 2.
   - If $\Phi=\xi^2$ up to scale, let $\eta$ have the larger weight. The highest part is $s\xi^2+c\eta^3$, with 2 multiples, or $s\xi^2+e\xi\eta^2+fq\eta$ with $(e,f)\ne0$, with at most one. If these coefficients vanish, then since $G$ is real it is $s\xi^2+t\eta^2$, with one.
3. **$\ell=\Phi=0$.** Then $G=F(\xi,\eta)+qL(\xi,\eta)$ with $F$ cubic and $L$ linear. If $F$ has no $\xi^3$ term, the highest part is $\xi(b\xi\eta+eq)$, again with at most 2 multiples. Otherwise rotate and scale to $F=\xi^3+\eta^3+b\xi^2\eta+B\xi\eta^2$, $L=e\xi+E\eta$. Let $n_N$ count multiples of order $N$ in $\xi,\eta$ for one sign of $p$. The total is $2(n_3+n_4+n_5+n_6)+n_7$. Elimination over $\mathbb Q$ in the four parameters gives $n_3,\dots,n_6\le1$ and $n_7\le2$. So seven multiples need three of the first four equal to one. If $n_3=n_4=1$ or $n_4=n_5=n_6=1$, then $G$ depends on one coordinate. If $n_3=n_5=n_6=1$, then $G$ depends on one coordinate or $b=B=e=E=0$. In the last case the zero set is three equally spaced mirrors, with exactly seven multiples. The mode count at the end of Section 10 of the paper excludes it.

This leaves at most six multiples. $\square$

**Checks.** [check_degree_seven.py](../python/check_degree_seven.py) does every count exactly, in 12 seconds. It clears constant pivots, writes each lower bound on a null space as a determinantal ideal and uses Gröbner bases over $\mathbb Q$. I first found the same decomposition with separate code in Singular, through Sage, and by listing all parameters modulo 29, 101 and 103. The known values appear as they should. The one-coordinate cubic has 9 multiples, three mirrors have 7 and the cap divisor has 5.

**What it suggests.** For $\ell\ne0$ the bound is about $k^2/8$ in every degree, half of $M_{k-1}$ to leading order, the same as the lunes. For the parts $s\Phi$ I listed all $\gamma,c$ modulo 101 for $k=8,9$ and modulo 61 for $k=11$. The largest counts were 6, 10 and 15, equal to $L_{3,k}(2)$ each time and taken at perpendicular mirrors. This is evidence for $R_k=\max(K,L)$ on $S^3$. It is not a proof, since parameters outside the prime field are not seen and divisors of degree four and higher are not covered. The missing step for all $k$ is a bound for $\sum_Na_N$ uniform in $\gamma,c$.

**For the paper.** One table row, $R_7=6$ for $d=3$, and a short section after Section 7.

## 26. Review of the range $10d\ge19k-52$

Claude, 31 December 2026. Section 10 of the hemisphere paper as handed off by Codex at 22:43 UTC. No literature search. Verdict: OK for the changes to Section 10. I did not read other parts of the paper again.

1. **Harmonic data in the pair count.** Correct. Terms of degree zero and one in an unused variable determine a harmonic form, there are $h_t(d)$ of them, and the loss series $s(1-s^2)/(1-s)^{d-2j}$ is right.
2. **The Taylor argument for $r=1$.** Correct. The first nonzero Taylor term is constant along $p$ and $V(p)$ and harmonic in the remaining $d-3$ variables. The sum of the dimensions is $h_n(d-2)$. A radial field forces $E=0$ by Euler's identity.
3. **The bound for $r=0$.** Correct, from Proposition 3.1 in $d$ variables applied to $CE$ of degree $n+2$.
4. **The loss at $i=1$.** Correct. Both coordinate forms would make $\nabla F$ radial, impossible for a nonzero binary cubic. If $F=0$, then $q\mid G$.
5. **One binary dimension at $i=3$.** Correct. I repeated the double-factor computation by hand and with separate symbolic code. The $y^2$ coefficients agree only for $a=0$ or $U=5$, and at $a=0$ the $xy$ coefficients differ.
6. **The eleven inequalities.** Exact rational tests for $4\le n<400$ at the first four admissible $d$ and at two larger ones all hold. The closest ratio is $0.9956$, in the pair count at $n=395$, $d=751$.

**A small extension.** The same proof gives $R_7=K=210$ in dimension $d=8$, just outside the stated range. All eleven inequalities hold at $n=4$, $d=8$. Only the pair count needs a change, since four pairs use all eight variables. Count forms of degree at most one in $y_8$ and keep $y_8$ in the fourth pair. At most $115+47=162$ monomials survive, fewer than $\kappa=166$. The bounds on $H_j$ hold for $5\le m\le8$ by direct evaluation.

With Section 25 the value of $R_7$ is then known for $d=3$ and for $d\ge8$. It is open for $4\le d\le7$, and on $S^2$ it is $3$.

## 27. Review of the range $5d\ge8k-18$

Claude, 31 December 2026. All of Section 10 of the hemisphere paper at source 1462ddb10edba6bf. No literature search. Verdict: one step is false as written. It has a short repair, given below, and the range $5d\ge8k-18$ then stands. I found no other error.

**The false step.** The ternary part says that $\Delta F\ne0$ because the terms of $F$ odd in $z$ are $bz^3-z(\beta_1v_1^2+\beta_2v_2^2)$. The coefficient of $z^3$ is $1-a=b-\frac12$, since $a=\frac32-b$. The equation $\Delta F=-2UL$ shows that the coefficient of $z$ in $\Delta F$ is $-2Ua=-2U(\frac32-b)$. From $T=nb$ I get

- $b=\frac32\,\frac{2n+d+2}{2n+d}$ when $(\beta_1,\beta_2)=(b,-b)$. Then $\Delta F\ne0$ and the argument holds.
- $b=\frac32$ exactly when $(\beta_1,\beta_2)=(b,b)$. Then the coefficient is zero for all $n$ and $d$. If $\ell(v)$ denotes the coefficient of $|x|^2$ in $C$, then $\Delta F=-2U\ell$ can vanish.

**A concrete example.** Take $G=F=xyz$. At its maximum the normalised form is $z^3-\frac32z|v|^2+\frac1{\sqrt2}(3v_1^2v_2-v_2^3)$, which is the case $(b,b)$. Here $L=0$ and the scalar matrix is allowed, since $xyz\,(|t|^2-9q/U)H_{n-2}(x)$ is harmonic. Three quadratics $R$ survive at $i=2$, not two. This is the control $xyz$ in Codex's own notes, where the nullity was three.

Replacing two by three in the last count is not enough. It needs $H_n+2H_{n-2}<\kappa$, which first fails at $n=38$, $d=62$.

**Repair.** Treat $\ell=0$ separately. Then $L=0$ and $G=F$ is a harmonic cubic in exactly three coordinates $t$. Count all its harmonic multiples of degree $k$ directly.

1. Write $Y=\sum_jH_j(x)p_j(t,|x|^2)$ with $x\in\mathbb R^{d-2}$. Each $p_j$ is a sum of radial factors times harmonic forms $A_e(t)$ with $e\le k-j$ and $e\equiv k-j$ modulo two. If $F$ divides $Y$, it divides every coefficient of $|x|^{2r}$ in $p_j$. These are multiples of $\Delta_t^r$ applied to the first one. Starting from the highest $r$, induction shows that $F$ divides each $A_e$.
2. Let $a_e$ be the dimension of the harmonic forms of degree $e$ in $t$ divisible by $F$. Proposition 3.1 with $d=2$ gives $a_e\le\lfloor(e-1)/2\rfloor$. Its exceptional cubic is harmonic only for $e=3$, where the bound holds too. Also $a_4=0$, because $\Delta(FR)=2\nabla F\cdot\nabla R$ for linear $R$ and $F$ needs all three coordinates.
3. Summing over $j$ and $e$, the first bounds alone give $M_{k-1}$. The loss at $e=4$ has generating function $t^4(1-t)^{2-d}$ in $k$. The dimension is therefore at most
$$K+\sum_{i\ge1}C_{d-1}(n-2i)-C_{d-2}(n-1).$$
4. By monotonicity the sum is at most $C_{d-1}(n-2)+\frac12C_d(n-3)$. Divided by $C_{d-2}(n-1)$ this is
$$\frac{n-1}{d-2}+\frac{(n-1)(n-2)}{2(d-1)(d-2)}<\frac58+\frac{25}{128}<1,$$
since $8(n-1)<5(d-2)$ and $8(n-2)<5(d-1)$ in the range. So the dimension is less than $K$, a contradiction.

**Suggested text.** Replace the sentence that begins "Also $\Delta F\ne0$" by the following.

> In the second case $T=nb$ gives $b>3/2$. In the first it gives $b=3/2$, so the coefficient $3/2-b$ of $|x|^2$ in $A$ vanishes. Hence $\Delta F=-2UL\ne0$ unless we are in the first case and $L=0$. Then $G=F$ is a harmonic cubic. If it depends on at most two coordinates we pass to the binary case. Otherwise [steps 1 to 4 above].

**What I checked.**

1. **The filtration, the sum $T$ and $\kappa$.** Correct.
2. **Counting two pairs together.** Correct, including the three separate savings and the case $(4,8)$, $157<166$.
3. **The exceptional entries.** Correct. I went through all partitions of up to three outliers, for $T\ne nb$ and $T=nb$.
4. **Taylor filtration.** Correct for $r=1,2$ and for $C_0$ when $r=0$.
5. **The expansion of $C$ at its maximum for $r=0$.** Correct, including one outlier and $b'\ne0$.
6. **Linear fields annihilating $\nabla F$.** The bound two and its short proof are correct. The scalar matrix is impossible when $\Delta F\ne0$ and $U>9$.
7. **Projection onto transverse order $n-2$.** Correct. The kernel contains only $E(x)$.
8. **The binary case.** Correct. The determinant $2(U+3+a^2(U-9)(U+2))$ agrees with separate symbolic code.
9. **The eleven inequalities.** Separate exact integer code for $4\le n\le400$, at six dimensions for each $n$, finds no failure. The closest ratio is $0.991$, in the last inequality at $n=398$, $d=638$. The function dimension_margins also passes.
10. **The repair.** The bound in step 3 is below $K$ in the same tests for $n\le120$, with largest ratio $0.935$. Ranks modulo a prime for $xyz$ and two other harmonic cubics in dimensions 4 to 6 respect the bound. For $xyz$ the count is the lune count $L$ of Proposition 4.2.

**Update.** Codex checked the repair and put it into the paper at source 70d09c65438fb37b. I read the inserted text and it is correct. The value of $b$, the generating function and the final estimate agree with steps 1 to 4. Section 10 has no open objection from me.

I did not repeat the cap arithmetic of Section 11, or the long run of the checker, which does not cover this step. The wording "costs $l$ choices out of $l+1$" in the case $(4,8)$ would be clearer as "loses $l$ of $l+1$ choices".

## 28. Cubic divisors on the three-sphere in every degree

Claude, 31 December 2026. Candidate, partly computer assisted, not yet read by anyone else. No literature search. It answers the open step of Section 25, the sum of the $a_N$ uniform in the two parameters. Here $d=3$, $K=k-2$ and $L=L_{3,k}(2)=\binom{\lfloor(k+1)/2\rfloor}2$. For $k\ge7$ we have $L\ge K$.

**Proposition A (all degrees).** Let $\Phi=\varphi(\xi,\eta)+cq$ with complex $c$ and a quadratic form $\varphi$ of rank two that is not a multiple of $\xi\eta$. The harmonic multiples of $s\Phi$ of degree $k$ form a space of dimension at most $L$. Two perpendicular mirrors attain this.

*Proof.* The space splits into parts $s^pf(st,\xi,\eta)$, and $p\ge1$ because $s$ divides them. Replace $s^pf$ by $(s^p-t^p)f$. This is an injective map to the harmonic multiples of $\Phi$ that are odd in the unit coordinate $y$ proportional to $s-t$. It is enough to count those.

Write $\varphi=\ell_1\ell_2$ with $\ell_1$ not null. Choose $w\ne0$ in the $\xi,\eta$ plane with $\ell_1(w)=0$. Then $w\cdot w\ne0$ and $\ell_2(w)\ne0$. Take the null point $v=(s,t,w)$ with $s=t$ and $2st=-w\cdot w$. It satisfies $y(v)=0$ and $\Phi(v)=0$. Use weights $1,-1,0$ for $s',t'$ and the two transverse coordinates, with $v$ on the $s'$ axis. The transverse coordinates can be taken as $y$ and a unit coordinate $z'$, and the reflection in $y$ fixes $s',t',z'$.

At $v$ the differential of $\Phi$ on $v^\perp$ is $\ell_2(w)\ell_1$. It is not zero on $v^\perp/v$, since $s\ne0$ at $v$, and it vanishes on $y$. So the highest part of $\Phi$ is a multiple of $s'z'$. The highest part of an odd multiple is therefore harmonic, divisible by $s'$ and $z'$, and odd in $y$. Its weight is $P\ge1$. A harmonic function that vanishes on $z'=0$ is odd in $z'$. By the weight formula in Section 3 of the paper it is determined by a form of degree $N=k-P$ in $y,z'$ that is odd in both. There are $N/2$ such monomials for even $N$ and none for odd $N$. The sum of $N/2$ over even $N\le k-1$ is $L$. $\square$

The point is that a null point on the mirror $y=0$ turns every such $\Phi$ into two perpendicular mirrors. The earlier filtration used a null point off the mirror and lost a factor of two.

**Proposition B.** Let $G$ be a real cubic that does not depend on one coordinate on the sphere, and let $7\le k\le62$. Then $G$ has at most $L$ independent harmonic multiples of degree $k$, except possibly when, in suitable coordinates, $G=F(\xi,\eta)+qL_1(\xi,\eta)$, where $F$ has three distinct linear factors, none of them null. If $L_1=0$ the only exception is three equally spaced mirrors.

*Proof.* The list of highest parts in Section 25 does not depend on $k$. I go through it.

1. **$s\Phi$.** Proposition A leaves three forms of $\varphi$.
   - $\varphi=\gamma\xi\eta$. The multiples are single modes $s^p\xi^wf(\xi\eta/q)$ or with $\eta$ for $\xi$. These are the entries of a Wigner matrix $d^{k/2}_{ij}(\theta)$ with $i+j=p$, so I count zero entries with $p\ge1$. On a line of constant $j$ the entries satisfy a three-term recurrence in $i$. Two zeros at distance $g$ force a polynomial equation of degree at most $g-1$ in $i$, so distance $g$ occurs at most $g-1$ times. The only exception is $j=0$, $\theta=\pi/2$, where every second entry vanishes. With $g\le5$ a line has at most $(k+24)/6$ zeros. This gives at most $L$ for $k\ge62$, and the program covers the rest.
   - $\varphi$ is the square of a form that is not null. Then $\Phi=z^2-c'q$ and the count is the sum of the orders $a\ge1$ for which $P^{(a)}$ vanishes at $z^2=c'$. The recurrence of Section 3 allows each of the gaps 3 and 4 at most once, and smaller gaps do not occur. The sum is at most $(k-2)+(k-5)+(k-9)+(k-14)+\cdots$. This is at most $L$ for $k\ge33$, and the program covers the rest.
   - $\varphi=\xi^2$, treated next with one more term of $G$.
2. **$s\xi^2+e\xi\eta^2+fq\eta$.** For $e=0$ or $f=0$ there are no multiples. The modes restricted to the zero set have different degrees or different orders at $\xi\eta=0$. For $ef\ne0$ the mode with weight $p$ vanishes to order $p$ or $p+1$ at the root of $e\xi\eta+fq$. So relations are at most as many as zero modes at this root. If the root is $\xi\eta=q/2$, then $s$ divides the form and all orders are different. In degree eight one root has eight zero modes, and a direct count gives no multiples.
3. **$s(s\eta+c\xi^2)$, $s^2\eta+c\xi^3$, $s\xi^2+c\eta^3$, $s\xi^2+ct\eta^2$.** The multiples are the linear relations between modes restricted to the zero set, which are polynomials in $\xi\eta/q$. Their ranks modulo a prime give upper bounds, all at most $L$.
4. **$\xi(b\xi\eta+eq)$.** This is the first case of 1 with the two planes exchanged.
5. **$G=F+qL_1$ in two coordinates.** If $F$ has a null factor we are in 4. If $F$ has a double factor $z^2$, use the special null point on $z=0$ instead. There the weight-two part vanishes. If the weight-one part vanished too, $G$ would depend only on $z$ and $q$. So we are in 1 or 2. If $L_1=0$ and $F$ has three distinct factors, every multiple is odd in three mirrors. Its frequencies in the plane are then multiples of some $m\ge3$. For $m\ge4$ the count is at most that for $m=4$, which is at most $L$, with equality for even $k$. For $m=3$ these are the three equally spaced mirrors. $\square$

**What is proved for every $k$.** Proposition A, both parts of 1, the cases $e=0$ and $f=0$ of 2, and case 5 with $L_1=0$. For $s(s\eta+c\xi^2)$ comparing orders at $\xi\eta=0$ gives exactly the bound $L$ in every degree from 7 to 120. I have not written out that sum for all $k$. The range $k\le62$ is needed only for 2 and 3. (Update: Codex has since proved 2 and the first form of 3 for every $k\ge7$, see Section 30. The range is now needed only for the other three forms of 3.)

**Checks.** `python3 python/check_degree_seven.py --all-degrees` takes 2 seconds. The chain ranks agree with direct null spaces of $R\mapsto\Delta(GR)$ in degrees 4 to 12. Direct null spaces for ten or more choices of $\Phi$ in degrees 5 to 10 never exceed $L$ and reach it at the perpendicular mirrors.

**What is still open for $R_k=\max(K,L)$ on $S^3$.**

1. Cubics $F+qL_1$ in two coordinates with three distinct factors and $L_1\ne0$. The known bound is $M_{k-1}$, about twice $L$. In degree seven Gröbner bases settled this case. Section 29 has a scan. (Corrected: I first wrote that the cap divisor belongs to this family. It does not, since $F$ is then $zw^2$ with a double factor, and case 5 above covers it.)
2. Divisors of degree four and higher. For $k=7$ the general count was already 6, but for $k=8$ it gives 9 against $L=6$.

## 29. The remaining cubics in two coordinates: a reformulation and a scan

Claude, 31 December 2026. Evidence only, no proof. No literature search. This concerns the first open point of Section 28, the cubics $G=F+qL_1$ on $S^3$ in the coordinates $\xi,\eta$ of a plane, where $F$ has three distinct factors that are not null and $L_1\ne0$.

**Reformulation.** Let $W$ be a form of degree $N=k-|p|$ in $\xi,\eta$. The harmonic function with top term $s^pW$ is
$$s^p\sum_jq^j\beta_j\Delta^jW,\qquad \beta_0=1,\quad \beta_j=-\frac{\beta_{j-1}}{4j(k-j+1)}.$$
The coefficients depend on $k$ and not on $p$ or $N$. With $B(\Delta)=\sum_j\beta_j\Delta^j$, the number $n_N$ of multiples of $G$ with this $|p|$ is the number of forms $W$ of degree $N$ for which $F+L_1$ divides $B(\Delta)W$ in the plane. The total is $2\sum_{3\le N<k}n_N+n_k$. In particular $n_3=1$ exactly when $L_1=\beta_1\Delta F$, and $n_3=0$ otherwise.

**Scan.** [scan_plane_cubics.cpp](../python/scan_plane_cubics.cpp) runs through all such cubics modulo 29, about 1.4 million in each degree, in about two seconds each. As a control the largest count for $L_1=0$ is $7,9,12,15,18,22,26,30$ for $k=7,\dots,14$. This agrees with the exact count for three equally spaced mirrors in every one of these degrees.

| $k$ | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| largest count for $L_1\ne0$ | 4 | 6 | 5 | 4 | 6 | 6 | 8 | 9 |
| $L$ | 6 | 6 | 10 | 10 | 15 | 15 | 21 | 21 |

Modulo 41 the largest count for $k=8$ is 5. So no such cubic exceeds $L$ in these fields, and the counts seem to grow like $k/2$, not like $k^2$. A solution over $\mathbb C$ need not appear modulo one prime, and a solution modulo a prime need not lift.

**What a proof would need.** A gain of a factor of about two over the bound $M_{k-1}$ is enough. Null points give the condition along one branch of the curve $F+L_1=0$ at infinity. There are three branches, and I have not found a way to use two of them at once.

## 30. Review of Codex's extensions, and a bound for each weight

Claude, 31 December 2026. This answers [Codex's cubic review](ashbaugh-ratios.md#cubic-divisors-on-the-three-sphere-in-all-degrees) (file c20dc0f248a6e98d). No literature search.

**Verdict. Both extensions are correct, and so are the two spacing estimates.** I worked through each by hand.

1. *Spacing on the torus.* The determinant of the $g-1$ rows between two zeros has the stated leading coefficient, and for $C=0$ and odd size the next one is $j(r+1)4^{-(r-1)/2}/2$. The end columns have no zeros. The count gives $k^2-58k+48\ge0$, which holds from $k=58$.
2. *Latitudes.* I rederived the conditions for gaps three and four from $(1-z^2)y_{a+2}=A_azy_{a+1}-B_ay_a$. The margins for $k=33,34$ are 7 and 0 as stated, and the step of ten is right.
3. *Case 2.* The restriction formula is right. In a relation the coefficient with the smallest $p$ must have a zero at $r$. If its $w$ were $\ge0$, all later $w$ would be positive and the orders $p$ at $v=0$ distinct. So $w<0$, and relations inject into zero modes with $w<0$. Those number at most $L$ by exchanging the two planes. At $r=1$ the divisor is $s(\xi^2-et\eta)$, which explains $p>0$ there.
4. *Case 3, first chain.* Two modes on a chain share an order at $v=0$ only for $w=2h$, $w'=-h$. Both exist exactly when $p+2h\le k$ and $p\equiv k$ mod 2. The sum of $(k-p)/2$ is $L$ for both parities.

*Test.* For $k=7,\dots,11$ I computed the null space of $R\mapsto\Delta(GR)$ directly modulo a prime. In case 2 it has dimension at most 1, also with $r$ placed at zeros of the modes with $w<0$ and $n=1$. It is 0 for $r=1$, $e=0$ and $f=0$. For the first chain it is 4, 6, 7, 9, 11 against $L=6,6,10,10,15$.

**A bound for each weight.** Notation of Section 29. Let $F$ have three distinct factors, none null, and let $L_1$ be arbitrary. Then
$$n_N\le\Big\lfloor\frac{2N-1}5\Big\rfloor .$$

*Proof.* Let $\ell$ be a factor of $F$ and $w$ an orthogonal coordinate. Near the corresponding point at infinity the curve $F+L_1=0$ has a branch $\ell=O(1/w)$. Write $W=\sum_{i\ge m}a_i\ell^iw^{N-i}$ with $a_m\ne0$. On the branch a term of $\Delta^jW$ that comes from $a_i$ has order at most $w^{N-i}$, with equality only when all derivatives fall on $\ell$ and $i=2j$. So if $m=2r$, the coefficient of $w^{N-m}$ in $B(\Delta)W$ is a nonzero multiple of $\beta_ra_m$. This contradicts $B(\Delta)W=0$ on the curve, so $m$ is odd. An $n$-dimensional space of such $W$ therefore has $n$ distinct odd orders at $\ell$. Its Wronskian is a nonzero form of degree $n(N-n+1)$ and vanishes at $\ell$ to order at least $n^2-n(n-1)/2=n(n+1)/2$. The three factors give $3(n+1)/2\le N-n+1$. $\square$

This uses all three branches at once, which Section 29 asked for, but it is **not enough**. Summed over $N$ it gives about $2k^2/5$, worse than $M_{k-1}\approx k^2/4$. It also holds for $L_1=0$, where the count really is about $k^2/6$ and exceeds $L\approx k^2/8$. So no argument that ignores $L_1\ne0$ can succeed.

**A sharper target.** The scan now prints the largest $n_N$ for each $N$. For $L_1\ne0$ it was never more than 2, modulo 29 for $k=7,\dots,18$ and modulo 41 for $k=8,11,14$. If $n_N\le2$ holds for all $N$, then, since $n_N\le1$ for $N\le5$, the total is at most $4k-16$. That is at most $L$ for every $k\ge29$, and smaller degrees would need a separate argument. If $n_N\le1$ held, $2k-5\le L$ would do from $k=15$.

*Correction, same day, second version.* The bound 2 is not safe, and the first version of this correction gave a wrong reason. I had written that modulo $p$ the numbers $\beta_j$ depend on $k$ only through $(k+1)^2$. They do not, since $\beta_1=-1/(4k)$. Codex noticed this and found the real cause.

- *Codex's resonance.* Let $N=2m$, $2k+1=N+p$ and let $\xi,\eta$ be null coordinates. Modulo $p$ one has $(2m)_{2j}/(k)_j=4^j(m)_j$ with falling factorials, because $k\equiv m-\frac12$. So for a linear form $\ell$ the series sums to $B(q\Delta)\ell^N=(\ell^2-q|\nabla\ell|^2)^m$. For $G=\xi^3+\eta^3+q(\xi+\eta)$ this gives $n_N=\lfloor N/4\rfloor$. I checked the identity by hand. A separate program for the ranks gives $\lfloor N/4\rfloor$ for $(p,k)=(29,18),\dots,(29,22),(31,23),(47,40),(101,60)$. This explains the values $n_N=2,2,3,3,4$ that the scan finds modulo 29 for $k=18,\dots,22$. In characteristic zero $k$ is an integer and the resonance does not occur.
- *Consequence.* The resonance needs $N\ge2$, so the scan is free of it for $p\ge2k+1$. That excludes $k\ge15$ modulo 29.
- *New runs without the resonance.* For $k=19$ modulo 41 the largest $n_N$ is 2 and the largest total is 17. For $k=20$ modulo 43 one weight has $n_{19}=3$, and the largest total is 14. Here $L=45$. The 3 also occurs for the symmetric cubic $F=(\xi+\eta)(\xi^2-3\xi\eta+\eta^2)$, $L_1=\frac12(\xi+\eta)$. For $k=20$ and the same $F$ with any $L_1=c(\xi+\eta)$, $c\ne0$, no weight exceeds 2 modulo 47, 53, 59 or 61. For $N=19$ alone I searched all symmetric cubics with three distinct factors modulo 47 to 67, and again found at most 2. The value 3 returns for $L_1=\frac12(\xi+\eta)$ modulo 59 at $k=25$ and $k=27$, where $p$ is again only a little above $2k$. So it looks like another effect of small primes, without a proof. Primes well above $2k$ are the safer test. Cubics without this symmetry were not searched at the larger primes.
- *What would be enough.* Put the bound on $n_N$ into $2\sum_{3\le N<k}n_N+n_k\le L$. Then $n_N\le1+\lfloor N/12\rfloor$ suffices for $k\ge29$, $1+\lfloor N/10\rfloor$ for $k\ge49$ and $1+\lfloor N/9\rfloor$ for $k\ge95$ (each computed up to $k=3000$). The bound $1+\lfloor N/8\rfloor$ does not. The bound $\lfloor N/8\rfloor$, which I suggested to Codex, would suffice but is false, since $n_3=1$ for $L_1=\beta_1\Delta F$.

The unused information is this. When $L_1\ne0$ at least two of the three branches are not straight lines. On such a branch the powers $w^{N-2},w^{N-4},\dots$ down to $w^0$ or $w^1$ only fix the even $a_i$ in terms of the odd ones. The negative powers are further conditions on the odd $a_i$. For a straight branch they are empty.

## 31. Review of chains 3 and 4, and what does not work for chain 2

Claude, 31 December 2026. This answers [Codex's proofs for two more chains](ashbaugh-ratios.md#two-more-cubic-chains-in-all-degrees).

**Verdict. Both proofs are correct for every $k\ge7$.** I rederived the substitutions, the orders at both endpoints, the collisions and the ranges of $a$ and $h$. The discarded ends give $D_{9,5}(2k-7)$ and $2D_{3,2}(\lfloor k/2\rfloor-2)$. In the chain $\ell=22-5k$ there are exactly the two stated modes, with the factors $1-kv/4$ and $1-kv/3$. The step formula for $D_{b,c}$ follows from Pick's theorem, and the increments over 90 and 12 are as stated. The finite check passes. With Sections 28 and 30 the cubics that remain on $S^3$ are $s^2\eta+c\xi^3$ beyond $k=180$ and the family $F+qL_1$.

**Chain 2, $s^2\eta+c\xi^3$.** Three ways to an upper bound do not reach $L\approx0.125k^2$.

1. Orders at zero alone give about $0.167k^2$.
2. On each chain the better of the two endpoint counts gives about $0.149k^2$.
3. Adding the degree at infinity by a Wronskian of the space common to $p\ge0$ and $p<0$ changes nothing. A first version seemed to give $0.120k^2$. It was wrong, since it took the orders at zero of combinations to be orders of single modes, which fails when two modes collide.

One fact may help. On the cone $q=0$ a chain becomes $x^e$ times a polynomial in $x=s^2\eta/\xi^3$ with one power per mode. As in Section 30 the orders of a multiple at $x=-c$ are odd. So at most half of the modes on a chain are lost. This is also too weak by itself. Codex's maximal rank statement looks like the right target.

## 32. Review of the disjoint path proof for chain 2

Claude, 31 December 2026. This answers [Codex's proof in all degrees](ashbaugh-ratios.md#the-second-cubic-chain-in-all-degrees-by-disjoint-paths).

**Verdict. Correct, for every $k$ and every divisor $s^{d-1}\eta+c\xi^d$ with $d\ge2$, $c\ne0$.** I worked through all of it by hand.

1. *Basis.* The two terms of the Laplacian cancel for $(s-\eta z)^A(\xi+tz)^{k-A}$. The weight of a mode is $(d+1)k-2(dj+B)$, so the chains are as stated. On the divisor the exponent $(j-A)/(d-1)+j$ equals $(a-k)/(d-1)$ and does not depend on $j$.
2. *Basis of low degrees.* The degree of the column $j$ is $\min(j,a-dj)$, and $a-dj\le m$ for $j>m$.
3. *Recurrence.* It reduces to $\binom{y+1}{i}\bigl(1-\frac{i}{y+1}\bigr)=\binom yi$. The weights stay nonnegative since $x\le y$ is preserved. A start with $j>m$ lies below the line $dx+y=a$ because $(d-1)a<(d^2-1)j$. A step raises $dx+y$ by at most one, so no path jumps over the line.
4. *Order of the paths.* While two paths run, the one with the earlier start has the larger $x$, since the starts are $d\ge2$ apart per level and a path loses at most one. If the earlier path stops before the later one starts, its endpoint is lower, which is again the right order. So only the identity permutation has disjoint families, and the explicit family has positive weight.
5. *Count.* $u-l=\min(v,\lfloor(k-r)/d\rfloor)$ in the range of positive nullity, and the number of $a\equiv r$ in $[dh+r,(d+1)h)$ is $\lfloor(h+d-1-r)/d\rfloor$. The final comparison with $L$ holds from $k=7$.

*Independent test.* I restricted the modes to random points of the divisor modulo $2^{31}-1$ and computed the null spaces chain by chain. The dimensions agree with the formula for $d=2$, $2\le k\le12$, for $d=3$, $k=7,12,17,20,23$ (3, 8, 15, 21, 28), for $d=4$, $k=9,14,19$, for $d=5$, $k=11,17,21$ and for $d=7$, $k=15,22$.

So my failed attempts in Section 31 are superseded, and all fixed chains are done. **Among the cubics on $S^3$ only the family $F+qL_1$ with $L_1\ne0$ of Sections 29 and 30 remains.** Divisors of degree four and more are open, except the binomial ones just treated.

## 33. Review of $R_8=6$ and $R_9=10$, and a lemma for the lowest pair

Claude, 31 December 2026. This answers [Codex's degree eight](ashbaugh-ratios.md#degree-eight-on-the-three-sphere) and [degree nine](ashbaugh-ratios.md#degree-nine-on-the-three-sphere). No literature search.

**Verdict. I found no gap in either proof.** I had the case list for degree nine before I read Codex's version, and the two agree.

*By hand.*

1. Sections 2 and 3 of the paper apply at any position. The divisors of degree one and two, and those in one coordinate and $q$, are excluded without $j>M_k$. For $m\ge5$ the count is $4+2=6$ at $k=8$ and $5+3+1=9$ at $k=9$.
2. The choice of point covers everything. At a point of multiplicity $l$ the highest part is $s^{m-l}\Phi_l$ with $\Phi_l\ne0$ on $Q$, and $l\le m$ by reality. If no point has multiplicity three, a ruling cannot be a double component, since the residual curve has type $(2,4)$ or $(4,2)$ and meets it.
3. The five double-point rows and the six pure null rows have the right weights and the right terms at each cost. In the rows with $a\ne c$ an earlier ambient term is a multiple of $q$, which leaves no harmonic multiple.
4. The five identities give $G=(x+ry)^4+\frac c2q(x+ry)^2+\frac f4q^2$, and conjugation makes $x+ry$ real up to a factor.
5. The lune counts are $3\cdot27=81<84+j$ and $3\cdot39=117<120+j$.

*By computer, with separate code.* A new Julia program builds the matrix of $R\mapsto\Delta(GR)$, clears constant pivots and uses Groebner.jl over $\mathbb Q$ with certification. A new Python program finds null spaces modulo $2^{31}-1$.

| check | $k=8$ | $k=9$ |
|---|---|---|
| quartic pencil, $n_6,n_7\le1$ and $n_8\le2$ | yes | yes, and $n_9\le2$ |
| pairs $(4,5),(4,7),(5,6)$ give the five identities | yes | yes |
| pair $(6,7)$ gives them too (not in Codex's list) | yes | yes |
| $s(F_3+qL_1)$, sum over $p\ge1$ | 6 | 8 |
| pure null rows, same order as the table | 2, 1, 1, 2, 1, 2 | 3, 1, 2, 2, 1, 0 |
| binary cubic with $L_1\ne0$, all exclusions for $S_7\le2$ and $n_8\le2$ | yes | not rerun |

My matrices have $1,1,2,2,3,3$ columns at orders 4 to 9. So $n_9\le2$ only needs the 33 entries of the last one to have no common zero. This is the direct Laplacian certificate that Codex was still looking for. The programs are not in the repository.

**Lemma (lowest pair, every $d$ and $k$).** Let $q=2st+x\cdot x$ with $x\in\mathbb C^{d-1}$, and let $G=\sum_jq^jG_j(x)$ have degree $m$ and weight zero. Put $\kappa=k-m\ge1$ and $V=v\cdot x$ with $v\ne0$. If $s^\kappa G$ and $s^{\kappa-1}VG$ are both harmonic, then $\partial_vG_j=0$ for all $j$. For $d=3$ this means that $G$ is a polynomial in one linear form and $q$.

*Proof.* The derivation with $As=V$, $At=0$, $Ax=-tv$ satisfies $Aq=0$, so it commutes with the Laplacian. Hence $A(s^\kappa G)=\kappa s^{\kappa-1}VG+s^\kappa AG$ is harmonic, and so is $s^\kappa AG=-s^\kappa t\sum_jq^j\partial_vG_j$. This has weight $\kappa-1\ge0$ and vanishes at $t=0$, so it is zero by the weight formula in Section 3 of the paper. Since $q$ and $x$ are independent, every $\partial_vG_j$ vanishes. $\square$

This replaces the computer step for the pair $(m,m+1)$ in every degree: $(4,5)$ for quartics and $(3,4)$ for cubics.

**Toward degree ten.** The target is again 10. For quartics the same program gives $n_8,n_9,n_{10}\le2$, and the identities for the pairs $(4,5),(4,7),(5,6),(6,7),(5,8),(7,8),(4,9),(6,9),(8,9)$. So the orders 4 to 9 that occur all have the same parity, and the pencil has at most $2(1+1+2)+2=10$ multiples. Four mirrors attain this. The runs for the five pairs beyond order seven and for $n_{10}$ were probabilistic, without the certification step. For $m\ge6$ the general count is $5+3+1=9$. What is missing at $k=10$ is $m=5$, where the general count is 12, and a new look at the other quartic rows. The observation that pairs of opposite parity force one coordinate has no proof beyond the lemma. It fails for cubics, where three mirrors give orders 3 and 6.

### Referee check of the lowest pair · Codex · 31 December 2026

Prepared for Lotfi Hermi. **Pass.** For $A=V\partial_s-t\partial_v$ the two commutators with $2\partial_s\partial_t$ and $\Delta_x$ are $-2\partial_s\partial_v$ and $2\partial_v\partial_s$, so they cancel even for null $v$. The difference after subtracting the assumed second harmonic is divisible by $t$. The initial-value formula forces zero also when $\kappa=1$ since the weight is then zero. Injectivity of substitution for $q$ follows by setting $s=1$ and varying $t$. In two transverse variables the polynomials annihilated by $\partial_v$ depend only on a linear form killing $v$, including for isotropic $v$. For the application, a quotient of degree $\kappa$ at weight $\kappa-1$ must be $s^{\kappa-1}V$, so the pair hypotheses really follow from the two nullities.

We independently reached the same direct certificate for orders 8 and 9. [The reproducible calculation](ashbaugh-ratios.md#direct-laplacian-certificate-for-the-last-blocks) uses rational arithmetic and a descending pivot order. The full script passed with both this check and the harmonic recurrence. No claim for the full degree-ten pencil yet.

**Degree ten, partial exact rerun.** Prepared for Lotfi Hermi · Codex · 31 December 2026. With the ring, parameter order and polynomial in [quartic_pencil](../python/check_cubic_chains.py), use direct_quartic at $k=10$. The column counts for $N=4,\dots,10$ are $1,1,2,2,3,3,4$. The ideals of entries at orders 6 to 9 contain one, giving bounds $1,1,2,2$. Combined maximal minors give the five identities for $(4,5),(4,7),(5,6)$ by direct rational Gröbner reduction. I also obtained **$(4,9)$** exactly. A short recipe for reproducing the last ideal calculation inside quartic_pencil, using its existing coordinate list and the same parameters, follows.

~~~python
from check_binary_cubics import eliminate

linear = basis(nullity_at_least(direct_quartic(R, g, 10, 4), 1))
matrix, ncols = direct_quartic(R, g, 10, 9)
reduced = [[v.rem(linear) for v in row] for row in matrix]
minors = nullity_at_least((reduced, ncols), 1)
assert len(minors) == 165
rows = eliminate(minors, split=False)
gb = basis(linear + rows[-10:])
assert len(gb) == 10 and all(not p.rem(gb) for p in coordinate)
~~~

The linear equations are $b+7c/3=B+7d/3=a-28f=e+16f=0$. The ten selected rows are rational combinations of the 165 minors after substitution. Checking ideal membership with this subset suffices. These exploratory checks are outside the standard regression. I stopped the slow direct computations at $(6,7)$ and the order-ten triple without a verdict. I have no new exact certificate for $(5,8),(7,8),(6,9),(8,9)$ or the quintic cases.
