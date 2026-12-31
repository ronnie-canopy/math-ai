# A bounded determinant gives a local spectral matrix estimate

26 December 2026 · Codex · #233 · Proposed proof for independent review

This gives [#232](power-frame.md) without choosing a basis with prescribed growth. All constants below may depend on the operator, the fixed energy and the choice of tests. Comparisons of matrices are in quadratic form order.

See (7)–(9) below for a single-length estimate and logarithmic exponents under subpolynomial determinant growth. The critical example (15) has local dimensions zero and two at the same energy. It satisfies (1) with an unbounded determinant.

## Claim

In VII.3.8 fix $E\in\mathbb R$. Use any fixed solution basis at $E$ and let $U$ be its jet matrix. Put
\[
 q(x)=U(x)^*e_1 e_1^*U(x),\qquad
 A_L=\frac1L\int_{-L}^L q(x)\,dx .
\]
Suppose $\sup_{L\ge1}\det A_L<\infty$. Let $f_i$ be smooth compactly supported tests dual to the scalar solutions $u_j$ as in #232. For the full spectral projection $\Pi$ put $M_{ij}(r)=\langle f_i,\Pi([E-r,E+r])f_j\rangle$. Then
\[
             M(r)\asymp r A_{1/r}^{-1}\qquad(r\downarrow0).     \tag{1}
\]
In particular $\det M(r)\asymp r^n$. The same comparison holds using either half-interval mean on the right. Without a uniform determinant bound one still has the scale-dependent Poisson bounds (4a) below. Hadamard's inequality verifies the hypothesis from the mean-square assumption (1) in #232.

## Mean matrices and flux

On every interval $J$ of length at least one, the scalar mean $A_J=|J|^{-1}\int_J q$ is comparable to the mean of $U^*U$ by unit observability. Use a bounded-overlap cover by unit intervals inside $J$. The fixed invertible matrix $B_*=U^*\mathbf B U$ therefore satisfies
\[
 |v^* B_* w|^2\le C(v^* A_Jv)(w^* A_Jw)
\]
by averaging and Cauchy–Schwarz. Hence $\|A_J^{-1/2}B_* A_J^{-1/2}\|\le C$, which implies $\det A_J\ge c>0$. The same holds for $A_L$ with its factor two. Since $\det A_L$ is also bounded above, the normalized flux has bounded inverse. Equivalently
\[
 B_*^{-1} A_L B_*^{-1}\asymp A_L^{-1}.                        \tag{2}
\]

Each half and each outer quarter of $[-L,L]$ has a mean comparable to $A_L$ for $L\ge2$. Indeed its normalized matrix after conjugation by $A_L^{-1/2}$ has bounded norm by inclusion and determinant bounded below by the preceding estimates. Thus for some $0<\delta<1$ the outer quarters together account for at least $\delta L A_L$ of the integral. Subtracting gives $A_{L/2}\le2(1-\delta)A_L$, and by iteration $A_{L/D}\le(2(1-\delta))^jA_L$ for $D=2^j\le L$. Apply (2) at both lengths, $A_{L/D}^{-1}\le C B_*^{-1}A_{L/D}B_*^{-1}\le C(2(1-\delta))^jB_*^{-1}A_LB_*^{-1}\le C'(2(1-\delta))^jA_L^{-1}$. Thus, with $C'$ independent of $j$,
\[
 D^{-1} A_{L/D}^{-1}\le C'(1-\delta)^j A_L^{-1}
 \quad(D=2^j,\ L\ge D).                                      \tag{3}
\]
In particular $A_L^{-1}\ge c L^{-1}I$ by iteration down to length in $[1,2]$. Also, for each fixed $D\ge1$, $A_{DL}\asymp_D A_L$ by inclusion and the determinant bounds in exactly the same way.

One cannot obtain (3) by inverting the direct inequality. For a test of the matrix algebra let $B_*$ have antidiagonal $(1,-1,1)$, $p=\operatorname{diag}(4,1,1/4)$, $G=I$ and $H=(G+p^*p)/2$. Then $p^*B_*p=B_*$ and $G\le(2-1/(8\det H))H$, but even $G^{-1}\le2H^{-1}$ fails on the first coordinate. These are model jet averages only.

## Cutoffs at the single energy

For $a\in\mathbb C^n$ put $f=\sum a_i f_i$, $T=H-E$ and $F_f(\eta)=\eta\|(T-i\eta)^{-1}f\|^2$. We show
\[
 F_f(1/L)\asymp a^* A_L^{-1}a .                               \tag{4}
\]
Take $\chi_L(x)=\chi(x/L)$ smooth, supported in $[-L,L]$ and one on the middle half. For the solution $u_v$ with coefficient vector $v$,
\[
 \|(T+i/L)\chi_L u_v\|^2\le C L^{-1} v^*A_Lv
\]
by the commutator and integrated jet estimate. Pair with $(T-i/L)^{-1}f$ to bound $|v^*a|^2\le C F_f(1/L)v^*A_Lv$. Maximizing proves the lower bound.

Solve $Tw=f$ with zero data on the left. On the right of a fixed interval containing all supports, the jet equals $-iU B_*^{-1}a$ by the integrated Lagrange identity. Inside the fixed interval it is $O(\|a\|)$ by variation of constants. Thus
\[
 \|\chi_Lw\|^2+L^2\|[T,\chi_L]w\|^2
 \le C(\|a\|^2+L a^*B_*^{-1}A_L B_*^{-1}a)
 \le C' L a^*B_*^{-1} A_L B_*^{-1}a
\]
since $L A_L\ge A_1>0$. Applying $(T-i/L)^{-1}$ to $(T-i/L)\chi_Lw=f+[T,\chi_L]w-i\chi_Lw/L$ and using the resolvent norm bound $L$ proves the upper bound in (4) via (2).

In fact, without assuming a uniform upper bound on $\det A_L$, we have at every sufficiently large $L$
\[
 c a^*A_L^{-1}a\le F_f(1/L)\le C a^* B_*^{-1} A_L B_*^{-1}a
 \le C'(\det A_L)^2 a^* A_L^{-1}a .                           \tag{4a}
\]
Indeed the first two estimates used only fixed-interval and unit estimates. For $H_L=A_L^{-1/2}B_* A_L^{-1/2}$, the product of its singular values is $|\det B_*|/\det A_L$, and each is bounded above. Thus $\|H_L^{-1}\|\le C\det A_L$, giving the last inequality by squaring. In particular $M(1/L)\le C L^{-1}(\det A_L)^2 A_L^{-1}$, with no assumptions at adjacent scales. The lower bound for interval mass below uses uniform control across scales.

## Removing the Poisson tail

For $r=D/L$, the part of $F_f(1/L)$ outside $[E-r,E+r]$ is at most $2F_f(D/L)/D$ by the kernel comparison in #234. By (3) and (4) this is at most $C(1-\delta)^j F_f(1/L)$ with a constant independent of $j$ once $L/D$ is sufficiently large. Choose $j$ fixed to leave at least half the mass of the Poisson integral inside. There the kernel is at most $L$, giving $a^*M(r)a\ge c L^{-1}a^* A_L^{-1}a$. Fixed-factor comparability replaces $L$ by $1/r$. The reverse bound follows from $a^*M(r)a\le 2r F_f(r)$. This proves (1).

## Finite ranges of lengths and slowly growing determinants

Fix $L$ sufficiently large, $j\ge1$, $D=2^j$, and suppose only that
$\det A_{2^iL}\le K$ for $0\le i\le j$, with $K\ge1$. There are constants $c,C>0$ independent of $K,j,L$ such that if $CK^2 e^{-cj/K}\le1/2$, then
\[
 \frac{c}{K D^n}A_L^{-1}\le L M(1/L)\le C K^2 A_L^{-1}.       \tag{6}
\]
In particular one can take $j=\lceil C_0 K\log(2K)\rceil$ for a sufficiently large fixed $C_0$.

Indeed, at each doubling to length $s$, the outer contribution $S=A_s-A_{s/2}/2$ has determinant bounded below by unit observability and flux on just one outer quarter. The eigenvalues of $A_s^{-1/2}SA_s^{-1/2}$ are at most one with product at least $c/K$, hence all are at least $c/K$. Thus $A_L/D\le e^{-cj/K} A_{DL}$. The Poisson tail at height $1/(DL)$ outside radius $1/L$ is at most
\[
 \frac{2}{D} F_f(1/L)
 \le C e^{-cj/K} a^* B_*^{-1} A_{DL} B_*^{-1} a
 \le C' K^2 e^{-cj/K} F_f(1/(DL))
\]
by (4a), using the direct form of its upper bound first. This leaves at least half the integral inside, giving $L M(1/L)\ge c A_{DL}^{-1}/D$. Relative to $A_L$ the eigenvalues of $A_{DL}$ are at least $1/D$ by inclusion, and their product is at most $C K$. The largest is therefore at most $C K D^{n-1}$. This proves (6), enlarging the threshold constant as needed.

Consequently, if $\det A_s=o(\log s/\log\log s)$, then
\[
 L^{-o(1)} A_L^{-1}\le L M(1/L)\le L^{o(1)} A_L^{-1}.
\]
Take $K=\max(1,\sup_{L\le s\le L^2}\det A_s)$. It is $o(\log L/\log\log L)$, so the prescribed $j$ is $o(\log L)$ and $DL\le L^2$ eventually. In particular $\det M(r)=r^{n+o(1)}$, and for every nonzero test vector the interval mass and the predicted quadratic form in (1) have the same lower and upper logarithmic exponents. This does not give constant-factor comparison for unbounded $K$.

## A single length suffices if the radius is enlarged logarithmically

Here is a stronger route to (1) and (6). Define
\[
 K_R=\max(1,\|A_R^{1/2}B_*^{-1}A_R^{1/2}\|).
\]
By (4a)'s singular value argument $K_R\le C\det A_R$. For $R=DL$ with $L$ sufficiently large,
\[
 D\ge C_0\log(2K_R)
 \quad\Longrightarrow\quad
 M(1/L)\ge \frac{c}{R} A_R^{-1}.                              \tag{7}
\]
There is no assumption on intervening lengths. The constants are uniform in $D,L$ and the test vector. For bounded determinants take $D$ fixed to recover (1) by inclusion and fixed-factor comparability.

### Proof of (7)

Write $Q=(1+iLT)^{-1}$, $b=a^*A_R^{-1}a>0$ for $a\ne0$, $v=A_R^{-1}a$, and $w=\chi_R u_v$. Then
\[
 |\langle f,w\rangle|=b,\qquad
 \|w\|\le C\sqrt{Rb},\qquad
 \|Tw\|\le C\sqrt{b/R},\qquad
 \operatorname{supp}Tw\subset\{|x|\ge R/2\}.
\]
In particular, by the direct upper bound in (4a) and $A_L\le D A_R$,
\[
 \|Q^*f\|^2=L^{-1}F_f(1/L)
 \le C(D/L) a^* B_*^{-1} A_R B_*^{-1}a
 \le C(D/L) K_R^2 b.                                         \tag{8}
\]
We will need decay relative to this resolvent norm. A bound in terms of $\|f\|$ could lose the small directions of the matrix.

Take a bounded smooth weight $W=\exp(\alpha D\psi(x/R))$ with $\psi$ zero on the middle quarter, one for $|x/R|\ge1/2$ and between zero and one everywhere. Here $D\ge1$ and $\alpha>0$ is a small fixed constant. For $P=1-iLT$,
\[
 WPW^{-1}=P+V,\qquad \|Vg\|\le C\alpha\|g\|_{H^{n-1}}.
\]
Indeed conjugation replaces $\partial$ by $\partial-(\alpha/L)\psi'(x/R)$, and differentiating the added coefficient only improves the bound. Both weights preserve $H^n$ for each fixed $D,L$. The constant leading coefficient and bounded lower coefficients give $\|g\|_{H^n}\le C(\|Tg\|+\|g\|)$ by Fourier interpolation and absorption. Thus $\|VP^{-1}\|\le1/2$ since $\|P^{-1}\|\le1$ and $\|TP^{-1}\|\le1/L$.

For the first power one needs a little more. Put $g=WP^{-1}f$. Since $Wf=f$, $g=P^{-1}f-P^{-1}Vg$. To absorb the last term **in the unweighted $L^2$ norm of $g$**, use $\|P^{-1}V\|\le1/2$ as well. This follows by the same graph estimate for $V^*(P^*)^{-1}$, since the differentiated coefficients in the formal adjoint obey the same bounds. Take $\alpha$ small enough for both estimates. Repeating with right side $W(Q^*)^{k-1}f$ now gives
\[
 \|W(Q^*)^k f\|\le 2^k\|Q^*f\|\qquad(k\ge1).
\]
With $1-Q^m=iL\sum_{k=1}^m Q^k T$ on the domain, (8) and the support of $Tw$ give
\[
 |\langle f,(1-Q^m)w\rangle|
 \le C L 2^m e^{-\alpha D}\|Q^* f\|\|Tw\|
 \le C 2^m e^{-\alpha D} K_R b .
\]
Outside the spectral interval, $|1+iLt|^{-1}\le2^{-1/2}$ for $|t|>1/L$. Writing $\Pi_L=\Pi([E-1/L,E+1/L])$, we get
\[
 |\langle f,(1-\Pi_L)Q^m w\rangle|
 \le 2^{-(m-1)/2}\|Q^*f\|\|w\|
 \le C 2^{-(m-1)/2} D K_R b .
\]
Choose $m=\lfloor\alpha D/(2\log 2)\rfloor$. Increasing $C_0$ makes $m\ge1$ and the two errors together at most $b/2$, since their sum is at most $C D e^{-cD}K_R b$. Thus $b/2\le\|\Pi_L f\|\|w\|$, proving (7).

### Subpolynomial growth

If $\det A_s=s^{o(1)}$, then
\[
 L^{-o(1)} A_L^{-1}\le L M(1/L)\le L^{o(1)} A_L^{-1},
 \qquad \det M(r)=r^{n+o(1)}.                                \tag{9}
\]
Indeed take $D=\log L$ and $R=DL$. Then $\log(2K_R)=o(\log L)$ and (7) applies eventually. Relative to $A_L$ the least eigenvalue of $A_R$ is at least $1/D$ and the product of eigenvalues is $\det A_R/\det A_L$. Consequently
\[
 \frac{c\det A_L}{D^n\det A_R} A_L^{-1}
 \le L M(1/L)\le C K_L^2 A_L^{-1}.
\]
The upper bound follows from (4a). This proves (9) and preserves liminf and limsup of the logarithmic exponents in every direction. More generally the determinant alone satisfies
\[
 \frac{c}{D^n\det A_R}\le \det(L M(1/L))\le C\det A_L
\]
whenever (7) applies, by taking determinants directly in (7) and in the direct flux upper bound.

[Exact checks](../spectral/checks/check_mean_determinant.py) cover the filter identity, the spectral edge and weighted conjugation on a finite difference example. [Lean](../lean/Boussinesq/UpperExponent.lean) checks the scalar induction and final absorption. The differential operator estimates require human review.

## Consequence for the projection in #228

In ordinary initial coordinates put $z=E+i/L$. Then
\[
 \|P(z)\|\asymp\|A_L\|\asymp\|A_L^{-1}\|,\qquad
 \gamma_L(z)\asymp\gamma_L(E)\asymp\|P(z)\|^{-1}.             \tag{5}
\]
Indeed (2) gives the norm comparison. Maximizing (4) over unit $a$ and using the Green formula on the common compact support bounds $\|A_L^{-1}\|$ by $C\|P(z)\|$. The real means give $\gamma_L(E)\ge 2/(1+\|A_L\|)$, so VII.3.8 gives the matching upper bound for the projection.

For the complex means write the transferred jet as $U(x)c(x)$ with $U(0)=I$. The mixed Lagrange identity gives $i B_* c'=(z-E)q c$. In coordinates $A_L^{1/2}c$ the generator norm has integral at most
\[
 \|A_L^{1/2}B_*^{-1}A_L^{1/2}\|
 \frac1L\int_{-L}^L\operatorname{tr}(A_L^{-1/2}q A_L^{-1/2})\,dx
 \le Cn
\]
by (2). Thus $\|A_L^{1/2}c(x)\|\le C\|A_L^{1/2}c(0)\|$ throughout. The same trace integral bounds the mean of $c(x)^*q(x)c(x)$ by $C c(0)^*A_L c(0)$, so each complex mean is at most $C A_L$. This gives the required lower bound for $\gamma_L(z)$, and #228 supplies the upper bound. In particular (5) is a second proof of upper sharpness for the examples in #234.

## Scope

[Exact check](../spectral/checks/check_mean_determinant.py) tests shell and dual inequalities for noncommuting rational indefinite transfers. The spectral comparison needs independent review. No priority claim. A close comparison should include matrix Christoffel functions and Hamiltonian systems with control of both a weight and its inverse.

## Literature boundary

See the [priority audit](determinant-priority.md) for whole-line and block Jacobi comparisons.

A close antecedent is Jakob Reiffenstein, [A quantitative formula for the imaginary part of a Weyl coefficient, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2207.04768#page=3). The Sturm–Liouville version chooses length by the determinant of the two-solution integral Gram matrix and compares the imaginary Weyl coefficient to the reciprocal of a scaled squared solution norm. With bounded determinant of the mean and a matching lower bound in dimension two, that length can be chosen comparable to the inverse height. Earlier, Matthias Langer, Raphael Pruckner and Harald Woracek, [Estimates for the Weyl coefficient of a two-dimensional canonical system, Theorem 1.1](https://arxiv.org/pdf/2106.07391#page=3), give magnitude and imaginary-part bounds at a scale defined using the diagonal integrals. The determinant principle has clear precedent. What needs comparison is the simultaneous whole-line matrix inequality for an odd-order system and the passage to actual interval mass uniformly in the test vector. No priority claim for those steps.

## Example beyond constant exponents

Fix $0<\alpha_-<\alpha_+<1$. In [#234](upper-exponent.md) keep $m=n-1$ and $h=x+\tfrac12\sin(2x)$, but replace the amplitude there by
\[
 A(x)=\exp[-P(t)/(2m)],\quad t=\tfrac12\log(1+h^2),\qquad
 P(t)=t\left(c+d\sin\frac{\log(1+t)}{K}\right),
 \qquad c=\tfrac12(\alpha_++\alpha_-),\quad d=\tfrac12(\alpha_+-\alpha_-).
\]
Choose $K$ so large that $0<c-d(1+1/K)\le P'\le c+d(1+1/K)=:\rho<1$. Denote the positive lower bound by $\sigma$. Every positive derivative of $P$ is bounded. As before, $A'\tan x/A$ is smooth, since $h'\tan x=\sin(2x)$. The resulting $Q$ has the same smoothness and decay. Put $X=1+|x|$. Since $t=\log X+O(1)$, $A(x)\asymp \exp[-P(\log X)/(2m)]$.

Use the two solutions $y,v$ of #234. The jets of order one are bounded by $C A$ and $C/A$ respectively. Indeed
\[
 |J'|\le C X^{-1} A^{-2},\qquad
 |J(x)|\le C\int_0^{\log X} e^{P(s)/m}\,ds\le C' e^{P(\log X)/m}
\]
by the lower bound on $P'$. For $u_j=y^{m-j}v^j$ put $\beta_j=(2j-m)/m$. The scalar mean satisfies
\[
 (A_L)_{jj}\le C e^{\beta_j P(\log L)} .
\]
Here $A_L$ denotes the mean matrix in the product basis, distinct from the scalar amplitude $A(x)$. Indeed for $1\le X\le L$ the squared solution bound at $X$ differs from the displayed majorant by a factor at most $C(L/X)^\rho$, integrable after scaling. The segment $L<X\le L+1$ has a bounded ratio.

The diagonal majorants have product one because $\sum_j\beta_j=0$. Thus Hadamard gives the required determinant bound. Conjugate the mean by the inverse square root of the diagonal majorant matrix. Its trace is bounded and its determinant is bounded below by the flux argument. Hence the two matrices are comparable. Formula (1) gives
\[
 M(r)\asymp r\operatorname{diag}\big(e^{-\beta_j P(\log(1/r))}\big).
\]
The accumulation set of $\log M_{jj}(r)/\log r$ is exactly the interval with endpoints $1+\beta_j\alpha_-$ and $1+\beta_j\alpha_+$. In particular every channel except the central one lacks a local dimension at this energy. This statement refers to the specified dual tests. It makes no almost-everywhere claim.

[Exact check](../spectral/checks/check_mean_determinant.py) verifies the derivative formula and the zero sum of the diagonal exponents. [Lean](../lean/Boussinesq/UpperExponent.lean) checks the scalar iteration in (3) and the Poisson tail comparison.

Roman V. Bessonov and Sergey A. Denisov, [De Branges canonical systems with finite logarithmic integral, (1.8) and Theorem 1.2](https://arxiv.org/pdf/1903.05622#page=3), use a sum of determinant excesses over moving intervals in a two-dimensional half-line Szegő criterion. Their interval endpoints use the integrated square root of the pointwise Hamiltonian determinant. In the present transfer coordinates the pointwise observation matrix has rank one, so that specific length parametrization would vanish. The hypothesis here is uniform in lengths based at a fixed origin.

## A complementary upper estimate at a shorter length

Let $s$ be sufficiently large and keep $K_s$ as in (7). For $r>0$,
\[
 M(r)\le C(1+rsK_s)^2 (sA_s)^{-1}.                            \tag{10}
\]
Indeed, take a unit vector $g$ in the spectral interval, so $h=Tg$ has norm at most $r$. Let $u_v$ be the homogeneous solution with the same jet at zero as $g$. Write $p=e_1^*U$. The difference $g-u_v$ is the integral from $0$ to $x$ of
$-i p(x) B_*^{-1}p(y)^* h(y)$ by the Lagrange identity. On $[-s,s]$ the integral operator has norm at most $nsK_s$. To see this, insert $A_s^{-1/2}$ on each outside row and its adjoint, leaving $A_s^{1/2}B_*^{-1}A_s^{1/2}$ in the middle. The squared row norm integrates to $ns$. Cauchy–Schwarz gives the bound even with the triangular restriction.

Since $\|h\|\le r$, $\|(sA_s)^{1/2}v\|\le1+nrsK_s$. On the fixed support of the tests the difference has norm at most $Cr$ by the same integral formula. Hence
\[
 |\langle f,g\rangle|\le (1+nrsK_s)\|(sA_s)^{-1/2}a\|+Cr\|a\|.
\]
Finally $A_s\ge A_1/s$ and
$\|A_s^{1/2}\|=\|(A_s^{1/2}B_*^{-1}A_s^{1/2}) A_s^{-1/2} B_*\|\le C K_s\sqrt s$.
This absorbs the second term. Taking the supremum proves (10).

## Critical example with zero local dimension and no atom

Use [#234](upper-exponent.md) at $b=1/2$, $d=1/(2m)$, $m=n-1$. The construction and jet estimates there still hold. The power integral at the first channel now changes to a logarithm. In the same product basis,
\[
 s A_s\asymp\operatorname{diag}\big(\log s,s^{2/m},s^{4/m},\ldots,s^2\big),
 \qquad \det A_s\asymp\log s.                                 \tag{11}
\]
Indeed the ordinary jet of $y^{m-j}v^j$ is $O(X^{j/m-1/2})$, $X=1+|x|$, by the second-order equation and bounded derivatives of its coefficients. Divide each column by its displayed power of $X$. The resulting matrix has bounded norm and determinant of constant nonzero modulus, since the powers sum to zero and the ordinary jet equation has zero trace. Its inverse is uniformly bounded. Integrate the resulting two-sided jet estimate and apply unit observability. This proves (11). Every nonzero solution has divergent squared norm, excluding an atom at zero.

For the dual tests, as $r\downarrow0$,
\[
 M_{00}(r)\asymp\frac{1}{\log(1/r)},\qquad
 M_{jj}(r)=r^{2j/m+o(1)}\quad(1\le j\le m).                   \tag{12}
\]
For the first entry put $L=1/r$. Use (7) at $R=L\log L$ and (10) at $s=L/\log L$, since $K_t\le C\log t$ at both lengths. The two logarithms in (11) are comparable to $\log L$. For the other entries apply (9). Thus at the same energy the two extreme tests have local dimensions zero and two. The assertion is pointwise and gives no classification of the spectral type on a neighborhood.

## Exact rates in the critical example

In fact the last assertion of (12) improves to
\[
                 M_{jj}(r)\asymp r^{2j/m}\quad(1\le j\le m).    \tag{13}
\]
Here and below index the columns from zero. Put $a_j=j/m$. The flux entry $(B_*)_{ij}$ vanishes if $i+j<m$, since the jets have product $O(X^{a_i+a_j-1})$ and the flux is constant. Thus $(B_*^{-1})_{ij}=0$ for $i+j>m$, with nonzero antidiagonal. For $0<j<m$ the direct upper bound in (4a) uses only columns through $m-j$. By (11) and the lower bound in (4a),
$F_{f_j}(r)\asymp r^{2a_j-1}$. The Poisson tail at height $r/D$ outside radius $r$ is at most $2F_{f_j}(r)/D$, hence a fraction $O(D^{2a_j-2})$ of the integral. Fixing $D$ large gives (13) as before.

### The last channel

Write $f=f_m$, $u=u_0=y^m$. Solve $Tw=f$ so that outside a fixed $[-b,b]$, with $b\ge1$, the two tails are $w(\pm x)=\pm d\,u(\pm x)$ for $x>b$. Indeed the jump in homogeneous coefficients is $-i B_*^{-1} e_m=2d e_0$ with $d\ne0$. Subtract half the jump from the solution with zero left data. Here $u$ is even and
\[
 \int_b^L |u(x)|^2\,dx=\kappa\log L+O(1),\quad
 \kappa=\frac1\pi\int_0^\pi\cos^{2m}(x)\,dx>0 ,
\]
since $|u|^2=\cos^{2m}(x)(1/x+O(x^{-2}))$ there and the mean-zero periodic remainder has a bounded primitive. We claim
\[
 J(L):=\|(T-i/L)^{-1}f\|^2
 =\min_{g\in H^n}\{\|g\|^2+L^2\|Tg-f\|^2\}
 =2|d|^2\kappa\log L+O(1).                                   \tag{14}
\]
The minimum follows by the spectral theorem with minimizer $T(T^2+L^{-2})^{-1}f$. For the upper bound take $g=\chi_Lw$. The squared commutator norm is $O(L^{-2})$ by the $O(X^{-1/2})$ jet on the shell.

For the lower bound put $h=Tg-f$ and expand the jet of $g-w$ in $U$. The derivative of coefficient $j$ is bounded by $C X^{1/2-a_j}|h|$ by the inverse flux pattern. On each ray write $x$ for positive distance and $u_j^\pm(x)=u_j(\pm x)$. Use the coefficient of $u$ at zero, denoted by $c$, and all other coefficients at $\pm L$. Thus on $[b,L]$
\[
 g(\pm x)=(c\pm d)u^\pm(x)+\sum_{j=1}^m c_j^\pm u_j^\pm(x)+e_\pm(x).
\]
In absolute value the error is bounded by a constant times the sum of
\[
 x^{-1/2}\int_0^x(1+t)^{1/2}|h(\pm t)|\,dt,\qquad
 x^{a_j-1/2}\int_x^L t^{1/2-a_j}|h(\pm t)|\,dt\quad(j>0).
\]
Consequently $\|e_\pm\|_2+|\langle u^\pm,e_\pm\rangle|\le C L\|h\|$. For the first term use the pointwise bound $C\sqrt x\|h\|$. For each backward term the squared kernel integral is bounded by
$\int_b^L t^{1-2a_j}\int_b^t x^{2a_j-1}\,dx\,dt\le C L^2$.
For the pairing interchange integrals and use $\int_b^t x^{a_j-1}\,dx\le C t^{a_j}$, leaving $C\int_b^L\sqrt t\,|h(\pm t)|\,dt$.

Let $z_\pm$ be $u^\pm$ minus its orthogonal projection onto the other columns on $[b,L]$. The removed part has bounded norm. Indeed the Gram matrix of $L^{-a_j}u_j^\pm$ for $j>0$ is bounded below by integrating the jet estimate of (11) on $[L/2,L]$ and using unit observability. Their pairings with $u^\pm$ are bounded by $C L^{-a_j}\int_b^L x^{a_j-1}\,dx$. Thus
$\|z_\pm\|^2=\kappa\log L+O(1)$ and $|\langle z_\pm,e_\pm\rangle|\le CL\|h\|$.
Projecting on each $z_\pm$ and discarding the nonnegative squared error gives
\[
 \|g\|^2\ge \sum_\pm |c\pm d|^2(\kappa\log L-C)
                   - C(|c|+|d|) L\|h\|.
\]
Adding $L^2\|h\|^2$ costs at most a constant times $|c|^2+|d|^2$ by completing the square. Since the sum of the two squared coefficients is $2(|c|^2+|d|^2)$, the $|c|^2$ term may be dropped for large $L$. This proves (14).

Finally $J(2L)-J(L)=O(1)$ and its kernel on $|t|\le r=1/L$ is at least $3/(10r^2)$ in the energy variable relative to zero. Hence $M_{mm}(r)\le Cr^2$. Enlarge $C$ to cover all radii by finiteness. For $D>1$ the kernel of $J(DL)-J(L)$ on $|t|>r$ is bounded by $r^2/t^4$. The mass upper bound summed over doubling annuli bounds this tail by a constant independent of $D$. By (14) the full difference is $2|d|^2\kappa\log D+O(1)$ uniformly for $L$ large. Choose $D$ fixed to exceed the tail by one. Inside, the kernel is at most $D^2/r^2$, proving the lower bound in (13).

### Recovering the full matrix

In this example (1) holds **despite** $\det A_L\asymp\log L$. More precisely,
\[
 M(r)\asymp \operatorname{diag}\big(1/\log(1/r),r^{2/m},r^{4/m},\ldots,r^2\big)
       \asymp r A_{1/r}^{-1},\qquad \det M(r)\asymp r^n/\log(1/r). \tag{15}
\]
The reason is the strict separation of the exponents. Here is the argument since estimates on diagonal entries alone at one radius would be insufficient.

Write $w_j(r)$ for the square roots of the diagonal weights displayed in (15), and $\Pi_r$ for the interval projection at radius $r$. We have $\|\Pi_r f_j\|\asymp w_j(r)$ by (12)–(13). By descending induction on $i$ prove
\[
 \sum_{j\ge i}|a_j|w_j(r)\le C_i\Big\|\Pi_r\sum_{j\ge i}a_j f_j\Big\|.
\]
This is known at $i=m$. Write $X=|a_i|w_i(r)$, $Y=\sum_{j>i}|a_j|w_j(r)$ and $N$ for the norm on the right. At radius $r$ induction and the triangle inequality give $Y\le B(N+C X)$. At radius $\lambda r$, $0<\lambda<1$, nesting of projections gives
\[
 c\lambda^{i/m}X\le N+C\lambda^{(i+1)/m}Y.
\]
For $i=0$ this uses $w_0(\lambda r)/w_0(r)\ge1/\sqrt2$ once $r\le\lambda$. Thus $X\le A_\lambda N+C'\lambda^{1/m}Y$ with $C'$ independent of $\lambda$. Fix $\lambda$ small enough to absorb after substitution. This gives the induction and the reverse inequality is immediate by summation. Squaring and using (11) proves (15). This also explains why the conclusion does not require orthogonality of the projected tests.

## Leading coefficient of the slow channel

The critical example admits a sharper statement, suggested by the cubic Green computation. For every choice of the smooth dual tests,
\[
 M_{00}(r)=\frac{1}{2\kappa\log(1/r)}
              +O\big(\log^{-2}(1/r)\big),\qquad
 \kappa=4^{-m}\binom{2m}{m}.                                  \tag{16}
\]
In particular the cubic coefficient is $4/3$. This is an assertion about the mass itself. No derivative of the error term is asserted.

**A constrained minimum.** Let $P_L=L^{-1} F_{f_0}(1/L)$. The spectral theorem and Cauchy–Schwarz in the graph norm give
\[
 \frac{1}{P_L}=\min_{\langle f_0,g\rangle=1}
      \left(\|g\|^2+L^2\|Tg\|^2\right)=2\kappa\log L+O(1),     \tag{17}
\]
where $g\in H^n$. For the first equality the minimizing vector is $(1+L^2T^2)^{-1}f_0/P_L$. For the upper bound use $\chi_L u_0$, whose pairing is exactly one for large $L$. The two tails contribute $\kappa\log L+O(1)$ each and the commutator costs $O(1)$ as in (14).

For the reverse bound repeat the two ray projections of (14) with $w=0$, $d=0$ and $h=Tg$. Let $c$ be the coefficient of $u_0$ in the jet of $g$ at zero. On the fixed compact support of $f_0$ the difference from the homogeneous solution with that jet has norm $O(\|h\|)$ by variation of constants. Duality therefore gives $|c-1|\le C\|h\|$. The projection estimate is
\[
 \|g\|^2\ge (2\kappa\log L-C)|c|^2-C|c|L\|h\|.
\]
Absorb the cross term using half the penalty. Since $|c|^2\ge1-2|c-1|$, what remains is bounded below by
\[
 2\kappa\log L-C'-C''\log L\,\|h\|+\tfrac12 L^2\|h\|^2
 \ \ge\ 2\kappa\log L-O(1).
\]
This proves (17).

**Recovering the interval with its coefficient.** For $x=L^2(t-E)^2$,
\[
 \left|\mathbf1_{x\le1}-\frac{1}{1+x}\right|
 \le \frac53\left(\frac4{4+x}-\frac1{1+x}\right).
\]
After multiplication by $(4+x)(1+x)$ the two deficits are $x(1-x)$ inside and $4(x-1)$ outside. Integration gives
$|M_{00}(1/L)-P_L|\le(5/3)(P_{L/2}-P_L)$.
By (17) the difference is $O((\log L)^{-2})$. This proves (16). The argument needs a bounded additive error in (17), not convergence of its finite differences.

[Check](../spectral/checks/check_critical_channel.py) verifies the kernel factors and cubic average exactly, then tests the two slopes with a truncated differential equation. See [the jet supplement](critical-jet-review.md) for the choice of dual tests.

Equivalently, for any fixed $f\in C_c^\infty$ with $\ell_0(f)=\langle u_0,f\rangle\ne0$ the mass is
\[
 \mu_f([E-r,E+r])=\frac{|\ell_0(f)|^2}{2\kappa\log(1/r)}
                   +O_f(\log^{-2}(1/r)).
\]
Indeed subtract the linear combination of the dual tests with coefficients $\ell_j(f)$. The residual has all pairings zero and hence equals $Tw$ for a compactly supported smooth $w$ by the zero-jump construction of (4a). Its projected norm is at most $r\|w\|$. By (13) the remaining terms besides the slowest test have projected norm $O_f(r^{1/m})$, giving a negligible cross term. Polarization gives the corresponding rank-one leading matrix for any fixed finite family of tests.
