# Paper 0 · Extensions, simplifications and analytic proofs · #339

28 December 2026 · [Manuscript](../papers/bsq_0_green_jacobi_inversion.pdf) · [Source](../tex/bsq_0_green_jacobi_inversion.tex)

The highest priority is to replace the verification on four semigroups after Theorem 10.8 with the argument below. It proves the entire Laurent identity. Next, the singular-curve measurement question has a sharp worst-case answer. Finally one can simplify the proof of 10.5 and see why its rectangular array of derivatives has exactly the right size.

These are proposed results for independent checking. The paper itself has not been edited. The earlier Section 11 question on realizing theta along the orbit of a torsion-free sheaf is already addressed by Theorem 11.2. I do not count that question as new work.

## 1. A proof instead of four semigroup examples

[Lines 1769–1795](../tex/bsq_0_green_jacobi_inversion.tex#L1769). Use the bilinear formal transpose $t$. Let $D=\partial_x$ and let $V$ be a finite-dimensional space of polynomials invariant under $D^p$. Apply the flows $\exp(\sum_{j\ge2}u_jD^j)$ to a fixed basis. Write $\sigma$ for its Wronskian in $x=u_1$, and $W$ for the monic annihilator of the moved space. Work off $\sigma=0$. Suppose $D^h V\subset V$ for every $h$ in a numerical semigroup $H$ containing $p$. Then the normalized diagonal product on the sheet $z=\zeta^p$ satisfies
\[
 p\zeta^{p-1}\psi\psi^*
 =1+\sum_{k\ge1}\zeta^{-k-1}\partial_x\partial_{u_k}\log\sigma
 =1-\sum_{k\notin H}\wp_{1k}\zeta^{-k-1}.
\]
The gaps in the last sum are positive. A time absent from the chosen list is inserted at zero to define its derivative. No symmetry of $H$, plane equation or local freeness is needed.

### Proof

Let $m=\dim V$. The case $m=0$ is immediate. By monic right division, $WD^p=LW$ for a differential operator $L$ of order $p$, since the remainder has order less than $m$ and kills the moved basis. Similarly choose a nonzero constant coefficient polynomial $\chi$ annihilating $V$ and write $\chi(D)=BW$. One can take $\chi(t)=t^{1+\max\deg V}$.

Put $u=W e^{x\zeta}$ and $v=B^t e^{-x\zeta}/\chi(\zeta)$. Then $W^tv=e^{-x\zeta}$ and $BL=D^pB$ by right cancellation. Consequently $Lu=\zeta^p u$ and $L^tv=\zeta^p v$. For the concomitant defined by $\partial_x C_A(f,g)=(Af)g-f(A^tg)$ one has
\[
 C_{AB}(f,g)=C_A(Bf,g)+C_B(f,A^tg).
\]
Indeed the two expressions have identical derivatives for arbitrary test functions and the integration constant vanishes on compactly supported tests with arbitrary jets. Apply this identity to $LW=WD^p$ on $(e^{x\zeta},v)$. The two terms containing $C_W$ cancel at the common eigenvalue. The result is
\[
 C_L(u,v)=C_{D^p}(e^{x\zeta},e^{-x\zeta})=p\zeta^{p-1}.
\]
Thus the left side of the proposed formula is exactly $uv$. The different free exponentials remain independent when $\chi(\zeta_j)\ne0$ for all sheets, by applying $B$. The same cancellation between distinct roots of the same energy gives zero pairing since the free geometric sum vanishes. Hence the normalized product is the individual projector entry in the paper, with no undetermined normalization factor.

For $k\ge0$ take the coefficient of $\zeta^{-1}$ in $\zeta^k uv$. It equals
\[
 \operatorname{res}_D WD^k\chi(D)^{-1} B
 =\operatorname{res}_D WD^k W^{-1}.
\]
For clarity, the coefficient rule used here is
$[\zeta^{-1}](A e^{x\zeta})(C e^{-x\zeta})=\operatorname{res}_D AC^t$.
For $A=aD^i$, $C=cD^j$ it follows by expanding $(-1)^j aD^{i+j}c$. Only $i+j=-1$ contributes, with value $(-1)^jac$. The rule applies termwise to formal series of bounded order. Use $A=WD^k$ and $C=(W^{-1})^t$. The coefficient for $k=0$ vanishes. Monicity gives leading constant one.

For $k\ge1$ the operator $W_{u_k}+WD^k$ annihilates the moved basis by differentiation. It is right divisible by $W$, whence the last residue equals $-\operatorname{res}_D W_{u_k}W^{-1}$. Since the next coefficient of $W$ is $-\partial_x\log\sigma$ by the Wronskian formula, this is $\partial_x\partial_{u_k}\log\sigma$. For $k=1$ differentiation refers to coefficients of $W$ and the same computation uses $D$ on the basis. For $k\in H$ the flow changes the basis within its span, so $W_{u_k}=0$. This proves the formula. Both sides are rational in $\zeta$ and agreement at infinity gives the identity wherever defined.

### A further extension and an editorial repair

The first equality still holds for any finite-dimensional $D^p$-invariant space of smooth functions. Cayley–Hamilton on $D^p|_V$ supplies $\chi$ and embeds $V$ in a finite-dimensional $D$-invariant space of exponential polynomials. The product is rational with denominator dividing $\chi(\zeta)$. For $\chi(t)=\sum_{j=0}^d c_jt^j$, the coefficients $a_k=\partial_x\partial_{u_k}\log\sigma$ satisfy $\sum_{j=0}^d c_j a_{k+j}=0$ for $k\ge1$. This follows by multiplying the expansion by $\chi$. For instance $V=\langle\cosh x\rangle$, $p$ even, gives $uv=1+\operatorname{sech}^2x/(\zeta^2-1)$. A finite gap sum needs the additional semigroup hypothesis.

In the monomial specialization keep the Frobenius calculation, now unconditionally linked to the projector. In the claim $\omega_\lambda(h)=0$ qualify **$2\le h\le|\lambda|$**. There is no class of $h$-cycles in $S_{|\lambda|}$ above this range unless a zero convention is made. Nilpotence alone is insufficient. The reason is that $D^h$ **preserves** the gap span for $h\in H$ and is nilpotent on it. A general derivative is nilpotent on ambient polynomials of bounded degree but need not preserve the span.

## 2. How many rows determine the full projector lattice at singular points?

[Theorems 10.9 and 11.1](../tex/bsq_0_green_jacobi_inversion.tex#L1806). Here a row means one constant complex linear combination of the rows, including all its entries. We recover the $R=\mathbb C[z]$ span $M$ in the given generic spectral algebra. We are not inferring the curve from unlabelled scalar values.

**Claim.** For $p\ge3$, almost every choice of $p-1$ rows generates $M$ simultaneously on any given regular real interval, including for singular affine curves. This number is best possible in the class of 11.1. More precisely, for the saturation $S$ let $d$ be the maximum dimension of a simultaneous eigenspace of its matrices at a finite exceptional fibre, taking $d=1$ if there are none. Then $\max(2,d)$ rows suffice generically. For arbitrary $p\ge2$ the bound is capped by $p$. In particular two rows still suffice in order three.

**Reduction to linear algebra.** For a constant matrix $C$ of observed rows write $M_C$ for the entry span of $C\Pi$. As in 10.9,
\[
 M_C^\vee=\{b\in F:CJ_b\text{ is polynomial in }z\}.
\]
It suffices that $\ker C$ contain no common eigenvector of the $J_s(z_0)$, $s\in S$, at any finite $z_0$. Indeed if $J_b$ had a pole there, the leading polar coefficient would have nonzero image inside $\ker C$. It commutes with every $J_s(z_0)$ by comparing leading Laurent terms. Its image is invariant, hence contains a common eigenvector over $\mathbb C$. This contradiction proves $M_C^\vee=S$. The span has full rank since otherwise its dual would contain a nonzero $\mathbb C(z)$-line. Duality gives $M_C=M$.

The saturation matters. For each fixed ordinary $x$, the map $S/(z-z_0)S\to\operatorname{Mat}_p(\mathbb C)$ is injective. If $J_s(z_0)=0$ then $J_{s/(z-z_0)}$ is polynomial, and 10.9(i) puts the quotient in $S$. The source has dimension $p$ since $S$ is a full finite free lattice. The image cannot consist entirely of scalars. Thus every common eigenspace has dimension at most $p-1$.

**Uniformity in $x$.** Away from finitely many energies a single element with generically simple spectrum separates the lines. One exists by choosing a generic constant combination of a basis at one regular fibre. The common lines vary holomorphically locally in $z$ and smoothly in $x$ by transfer. The family of lines has at most three real parameters. For each line the constraint that $C$ with $l$ rows kill it imposes $2l$ real conditions. For $l\ge2$ the incidence images have measure zero by countably many smooth charts. At any exceptional energy there are finitely many simultaneous eigenspaces. Each moves by invertible transfer in $x$, so the projective family for an eigenspace of dimension $d'$ has real dimension $1+2(d'-1)<2l$ for $l\ge d'$. This proves the claim. One needs no choice of a joint frame on the singular curve itself.

**Sharp example.** Take $x>0$, $W=D-(p-1)/x$, and $A_hW=WD^h$ for $h\ge p$, with $L=A_p$. This is a commuting ring with eigenvalue algebra $\mathbb C[t^p,\ldots,t^{2p-1}]$ since each $D^h$ kills $x^{p-1}$ and right cancellation gives the product law. The coefficient of $D^{p-1}$ in $L$ is zero by comparison. On $\ker L$ take the basis $W x^j/j!$ for $j=0,\ldots,p-2,2p-1$. These are distinct nonzero powers times constants, and $WD^p$ kills their inputs. For $1\le i\le p-1$ the action of $A_{p+i}$ kills the first $p-1$ basis vectors and sends the last to the vector indexed by $p-1-i$. The images therefore have a common covector and span all directions in a hyperplane.

For any $l<p-1$ rows at a fixed point, some nonzero combination $A$ of these $A_{p+i}$ has $CJ_A(0)=0$ while $J_A(0)\ne0$. Hence $A/z\in M_C^\vee\setminus S$. Fewer than $p-1$ rows cannot work even at that point. This is a failure of lattice recovery, stronger than just finding a common eigenvector in the kernel of the proposed observations.

**Simplification for 10.9.** Keep its ideal identity and prescribed first row. When the first row must be included on a smooth curve the moving zero graph in the manuscript still gives the sharper prescribed-row result. The incidence proof above concerns generic stacks without a prescribed first row. In particular one cannot silently fix a row which vanishes on an exceptional eigenspace.

## 3. A shorter proof of the cubic converse

[Theorem 5.1, lines 372–410](../tex/bsq_0_green_jacobi_inversion.tex#L372). Keep the displayed equations and the condition on zero intervals if retaining the theorem as stated. Replace the fourth-order initial-value argument and the separate square-root construction by the following.

On a component of $\{f\ne0\}$ solve $\psi'/\psi=(f'/2+h)/f$ with nonzero initial value and set $\psi^*=f/\psi$. The product and skew derivative are the prescribed ones. If $C$ is their cubic concomitant then
\[
 f(C-1)=3\left(h^2+\tfrac13q_1f^2+\tfrac13ff''-\tfrac14(f')^2-f/3\right)=0.
\]
So $C=1$. Define $\widehat q_0=z-\psi'''/\psi-q_1\psi'/\psi-q_1'/2$. The first equation of the normalized pair holds by construction for this coefficient. Differentiating $C=1$ gives the adjoint equation for the same coefficient because $\psi$ is nowhere zero. The forward implication therefore gives $S[f,h;\widehat q_0]=-1/3$. Subtraction from the assumed equation yields
\[
 3(q_0-\widehat q_0)fh=0 .
\]
On an interval with $h=0$ the two solutions are proportional. Their equations force $\widehat q_0=z=q_0$ there. Continuity gives equality on the entire component. As in the manuscript, $f$ cannot vanish on an interval by the two scalar equations. Continue the projector identities from the dense open set and factor once at one point. This completes the proof without choosing square-root branches or checking a highest-derivative coefficient.

## 4. A smaller polynomial system, including zeros

[Theorem 10.1](../tex/bsq_0_green_jacobi_inversion.tex#L1143) proves sharpness for pointwise tests on arbitrary pairs of rows. Its final sentence leaves the differential case separate. Here is a reduction using one global nontriviality condition.

**Claim.** For the trace-normalized row of 10.1 and smooth data on a connected interval, the normalized-pair condition is equivalent to
\[
 f=b_p\not\equiv0,\qquad b_j(Db)_p-b_p(Db)_j=0\quad(1\le j<p).
\]
Thus $p-1$ quadratic identities suffice, with no auxiliary condition on the interior of any zero set. Nontriviality means there is at least one point where $f\ne0$. It does not require that the observer choose a regular point in advance.

**Proof.** Necessity follows from the normalized pair. Neither scalar factor can vanish identically on an interval, by uniqueness and the triangular primal and dual equations. Where $f\ne0$, all minors vanish by the pivot and 10.1 gives the full normalized pair locally. On the closure of this open set the matrix $M(b)$ is a trace-one projector and all derivatives of $M'-[U,M]$ vanish by smoothness. At such a point factor $M$ and evolve both factors by the linear systems. All derivatives of their product there agree with those of $M$, by the differentiated commutator equation. Each scalar factor has vanishing order at most $p-1$ by the jet and reverse dual equations. Hence some derivative of $f$ through order $2p-2$ is nonzero there. Every boundary point of the interior of $\{f=0\}$ is in this closure and has all derivatives zero. This is impossible. Connectedness and nontriviality exclude an open zero interval. The factorization now extends by the original proof.

For $p\ge3$ the nontriviality clause is real content. The row $(1/p,0,\ldots,0)$ has $\tau=1$ and satisfies all the pivot equations while its last entry is identically zero. The pointwise Wronskian theorem remains useful when no global hypothesis is wanted. This result is an upper bound for the differential problem. It does not establish a lower bound in the unrestricted class of differential identities.

**Cubic version.** Write
\[
 a=\tfrac13+\tfrac16 f''+\tfrac23q_1 f-h',\qquad b=(a,h-f'/2,f).
\]
The two pivot equations are precisely
\[
 \alpha=f/3,\qquad
 a(h+f'/2)-f\big(a'+(z-q_0-q_1'/2)f\big)=0.
\]
With $f\not\equiv0$ these replace the fourth-order invariant equation and the interval condition by a single third-order quadratic equation alongside $\alpha=f/3$. The old counterexample $q_1=3,q_0=0,z=1,f=1/3,h=0$ gives $-1/9$ in the new equation. Keep $S$ and $T$ as first integrals elsewhere in the paper.

## 5. Sharp derivative and row tradeoff in 10.5

[Lines 1444–1505](../tex/bsq_0_green_jacobi_inversion.tex#L1444). Suppose simply $N'=[U,N]$ and $\operatorname{rank}N\le h$, $1\le h\le p$. Then $N=0$ iff the last $h$ entries of its first row vanish through derivative order $L=2p-1-h$ at one point. Taking $N=M^2-M$ and $h=p-2$ gives the paper's test.

Use the same two-variable kernel. Its first nonzero homogeneous term $\sum c_js^{d-j}t^j$ has $d\le2p-2$. Each later row or column of the Taylor matrix is a combination of the first $p$, so the support lies in
$\max(0,d-p+1)\le j\le\min(p-1,d)$. A reversed triangular minor bounds its size by $h$. The diagonal conditions give $\sum_j\binom jk c_j=0$ for $\max(0,d-L)\le k\le\min(d,h-1)$. The number of equations is exactly the smaller of $h$ and the size of the allowed interval of $j$. Its lowest index $k_0$ is at most every allowed $j$. Divide each column by $\binom j{k_0}$ to obtain a polynomial evaluation matrix in consecutive degrees starting at zero. This has full column rank on the actual support, a contradiction. Smoothness suffices because some entry among the first $p$ rows and columns is nonzero when $N$ is nonzero.

**Optimality.** The rank-one defect $N(0)=e_pe_1^T$ in the free shift example detects first at order $L$. For $1\le h\le p-2$ even the number of terminal entries is necessary for defects of actual $M$. Set $a=p-1-h$ and take $D_{i,i+a}=i-1$ for $2\le i\le h+1$, all other entries zero. Then $[U,D]=U^{a+1}$ for the upper shift, and the first row of $D+xU^{a+1}$ is $x e_{p-h+1}^T$. This misses every shorter terminal segment. Realize $D$ as the defect using the same nilpotent polynomial as in 10.5.

For **arbitrary** rank-at-most-$h$ matrices even the number $h(L+1)=h(2p-h)$ of scalar linear observations is minimal. The projectivized rank variety has dimension $h(2p-h)-1$ by the invertible-minor charts, so one fewer hyperplanes still meet it by the projective dimension theorem already cited in 10.1. This last dimension argument does not assert optimality over nonlinear tests or over the smaller class of characteristic-polynomial defects.

## 6. Section 11 and prior work

The paper already gives a determinant proof of 11.2. At lines 2095–2153 distinguish the evaluation matrix $C^T$ on column coordinates from the kernel array $C$. Their determinants agree. The correction with $C^{-1}$ is in the correct order. The ratios on overlaps are units across theta because the local determinants give the same zero scheme. Taking logarithms only on the complement would not by itself justify gluing. The repeated-direction derivative is obtained by approaching the point off the diagonal after cancellation of the singular term in the difference of kernels.

I compared [Agostini, Çelik and Little, Theorem 3.5](../references/web/singtheta/AgostiniCelikLittle2024.pdf#page=9) and [Theorem 4.11](../references/web/singtheta/AgostiniCelikLittle2024.pdf#page=16) with 11.2. Their Theorem 3.5 expresses the line-bundle tau series via the theta equation and an exponential factor. Theorem 4.11 makes this factor explicit for the rational Gorenstein case with unibranch singularities in their Section 4.3. Compare also the [authors' preprint](https://arxiv.org/abs/2112.03147). The overlap is substantial for line bundles. Our comparison should isolate the determinant section along an orbit through a possibly non-locally-free acyclic rank-one sheaf, the prescribed Hessian normalization, and the row shift. The example $\mathbb C[t^3,t^4,t^5]$ has gaps 1 and 2 and is not Gorenstein. The second example sheaf also needs two generators. These cases are outside the hypotheses of their 4.11. This is a scope comparison only. It cannot establish priority.

## 7. Verification and limits

The new [exact checks](../python/check_paper_zero_extensions.py) compare the normalized diagonal to inverse jet matrices in three polynomial families, verify both cubic normalizations, and test the rank, dimension and singular example calculations through order nine. The existing row closure, defect, kernel, fifth-order, Weierstrass, projector lattice, singular row and sheaf theta checks passed. These are controls for the proofs. None of the proposed arguments invokes a numerical result. I found no theorem in the examined sections whose validity requires accepting a computer search. The four-semigroup passage was a finite verification of a broader assertion, and the first proof removes that limitation.

Highest priority for cross-checking is the simultaneous row bound on the saturated ring, then the $p-1$ pivot equations at a boundary zero. Value high (medium confidence), originality uncertain (low confidence). The extensions are proposals, not additions to the manuscript.
