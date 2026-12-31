# A Cantor change at fixed first Weyl ratio and an exact whole-line decomposition

24 December 2026 · Codex · #138 · Proof draft for independent review

**Half-line proposal.** For every finite positive measure $\mu$ supported on
\[
 \{E:\ 0.999\le |E|^{1/3}\le1.001\}
\]
there is a smooth real pair bounded with all derivatives on $(-\infty,0]$ whose Weyl ratios are
\[
 m_1(z)=(-iz)^{1/3},\qquad
 m_2(z)=(-iz)^{2/3}+i\int\frac{d\mu(E)}{z-E},\qquad \Im z>0.       \tag{1}
\]
Use the principal cube root. In particular take the law of $(1+10^{-3}X)^3$, where $X=\sum_{j\ge1}2\epsilon_j/3^j$ with independent equiprobable signs. This gives a nonzero singular continuous change. Symmetrizing the law keeps $p=0$. The width is a convenient sufficient choice. Dilation allows any positive central frequency, with the same relative width (the measure rescales by the fifth power of frequency).

**Whole-line proposal.** A related construction works for *every* finite positive compactly supported $\mu$ separated from zero, without a width condition. Section 4 also allows support touching zero provided there is no atom there. It gives a smooth bounded pair with every derivative bounded and
\[
 H_g\simeq i\partial^3\ \oplus\ M_E\quad
 \text{on }L^2(\mathbb R)\oplus L^2(\mu).                          \tag{2}
\]
In particular an individual whole-line operator has exactly the prescribed singular continuous summand when $\mu$ is a Cantor law. This is distinct from the example following eq:gasmeasure in [VII](../bsq_7_odd_order.tex), where the singular continuous part occurs in the averaged measure. The operators in (1) and (2) need not coincide. No claim about ergodicity or priority is intended.

## 1. The whole-line operator

Use $\mathcal H=L^2(\mu)$ and let $\Lambda=M_E$. At each $E$ choose the root $k^3=E$ with $\Im k>0$ and use the row
\[
 g_E(x)=-e^{ikx}/(3k^2),\quad T(x)=I+\int_x^\infty g^*g,\quad
 K=T^{-1},\quad a=gK .
\]
Use $A=ag^*,B=g'a^*, q_g=-3A',p_g=-3(\Im B)'$ and $H_g=i\partial^3+iq_g\partial+iq_g'/2-p_g$. By [#136 §2](weyl-admissible.md),
\[
 H_g a=a\Lambda,\quad K'=a^*a,\qquad
 q_g=6a(\Im k)a^*,\quad p_g=6a(\Re k\Im k)a^* .
\]
The proof uses only the finite identities of V and VII and compact-interval convergence of step approximations, so applies verbatim to a finite measure here. For clarity, the bound $\int |a_E|^2/(\Im k)\,d\mu\le 2/3$ comes from the nonnegative rational density at zero in VII. Distinct representatives on either sign give distinct upper roots. On each fixed compact spatial interval the positive-end tails are uniformly exponentially integrable. Thus the Gram inverses and all their fixed derivatives converge there. The pointwise bound just quoted is uniform and the row equation gives all derivative bounds by interpolation as in #136. The resulting whole-line expression is self-adjoint on $H^3$ by Part I.

**Limits of the inverse.** At $+\infty$, $K\to I$ in norm. At $-\infty$, $K\to0$ strongly. Indeed monotonicity gives a positive strong limit $K_-$ there. For $\xi\in\mathcal H$, $K_-\xi$ belongs to the space of vectors $\eta$ such that $g(x)\eta\in L^2(-\infty,0]$, since
\[
 \int_x^\infty |g(y)K(x)\xi|^2dy\le\langle K(x)\xi,\xi\rangle
\]
and one can pass to the limit on each fixed interval. This space is zero. To see this, write $g(-s)\eta=\int e^{\lambda s}d\nu(\lambda)$ with $\lambda=-ik$ and $\nu$ the pushforward of $-\eta\,d\mu/(3k^2)$. If the function is square integrable for $s>0$, its Laplace transform is analytic on $\Re w>0$. Far to the right it is the Cauchy integral $\int (w-\lambda)^{-1}d\nu$. The support lies in two compact straight segments strictly inside that half-plane. Their complement there is connected, so the Cauchy integral agrees with the analytic function off the segments. It is locally integrable by Fubini and the segments have area zero. Taking distributional $\partial_{\bar w}$ gives $\pi\nu=0$ by the elementary Cauchy kernel identity. Injectivity of $E\mapsto -ik$ gives $\eta=0$.

**Two orthogonal isometries.** Set $J\xi=a(\cdot)\xi$ and for compactly supported smooth $f$ put
\[
 X(x)=\int_x^\infty g^* f,\qquad Vf=f-aX .
\]
Then $J^*J=I$ by the limits of $K$. Since $|Vf|^2=|f|^2+(X^*KX)'$, $V$ extends isometrically to $L^2$. Here $X$ is constant on the far left and zero on the far right. Also $a^*Vf=-(KX)'$, so $J^*V=0$. For completeness let $u$ be orthogonal to both ranges. Testing $V$ against compactly supported functions gives
\[
 u(y)=g(y)Z(y),\qquad Z(y)=\int_{-\infty}^y a(x)^*u(x)\,dx .
\]
The integral is the weak Hilbert-space integral $J^*(\mathbf1_{(-\infty,y]}u)$ and is locally absolutely continuous. The equation gives $(TZ)'=-g^*gZ+Ta^*u=0$. At the right end $Z\to J^*u=0$ and $T\to I$, so $Z=0$ and $u=0$.

**Intertwining.** For compact smooth $f$ put $L=g^*f''-g'^*f'+g''^*f$. The product rule used in [#136 (4)](weyl-admissible.md) gives
\[
 H_g(f-aX)=i f'''-a\Lambda X+i aL .
\]
Indeed $X'=-g^* f$, $q_g=-3A'$ and $iq_g'/2-p_g+3i(a'g^*)'+iq_g A=0$. Integration by parts gives $\int_x^\infty g^*if'''=\Lambda X-iL$, proving $H_gVf=V(if''')$. Also $H_gJ=J\Lambda$. These differential identities hold in the operator domain. For $J$ this follows by applying the unit-interval $H^3$ estimate to the row equation on each vector and summing the squared estimates, since both $J\xi$ and $J\Lambda\xi$ are in $L^2$. For $Vf$ the tails are zero and a fixed $J$ vector. Closure on the free core and self-adjointness now give (2).

## 2. The narrow-band estimate

For (1) let $F$ be the full free seed of initial jet $(0,0,1)$, namely the sum of $-e^{ikx}/(3k^2)$ over all three roots. Write $F=g+h$, where $h$ contains the two remaining modes. Put $L>0$, $x=-L$, and take any $\xi$ with $\langle T(-L)\xi,\xi\rangle\le1$. In particular $\|\xi\|\le1$ and
\[
 \int_{-\infty}^L |g(-s)\xi|^2ds\le1 .
\]
We show for each fixed $j\ge0$ that
\[
 \sup_{0\le s\le L}|h^{(j)}(-s)\xi|
 +\|g(\cdot)\xi\|_{L^2(0,\infty)}\le C_j e^{-cL}.                 \tag{3}
\]
All constants may depend on the finite mass. This estimate uses no density.

Put $v_0=\sqrt3/2,\ \lambda_\pm=v_0\pm i/2$. Split the measure by sign, with $r=|E|^{1/3}$. Write
\[
 g(-s)\xi=\sum_{\pm}e^{\lambda_\pm s}U_\pm(s),\qquad
 U_\pm(z)=\int_{\pm E>0}e^{\lambda_\pm(r-1)z}\frac{-\xi(E)}{3k(E)^2}\,d\mu(E).
\]
We claim $\sup_{|z|\le2L}|U_\pm(z)|\le C e^{-cL}$. These two entire functions have exponential type at most $10^{-3}$.

For large $L$ set $n=\lfloor L/14\rfloor$. Choose $s_0\in[L/2,L/2+\pi]$ so that the sum of squared samples $|g(-s_0-j\pi)\xi|^2$ for $0\le j\le2n+1$ is at most $1/\pi$. This follows by averaging since the intervals tile a subinterval of $[L/2,L]$. After division by $e^{\lambda_+s}$ the even samples give $U_++e^{-is_0}U_-$, and the odd samples give $U_+-e^{-is_0}U_-$. Every such sample has modulus at most $e^{-v_0L/2}/\sqrt\pi$.

For either combination use its Taylor polynomial of degree $n$ at $3L/4$. On $[L/2,L]$ the error is at most $C(0.011)^n$, and on $|z|\le 2L$ it is at most $C(0.12)^n$. Indeed with distance $d$ from the center the bound is
\[
 C e^{0.00075L+0.001d}(0.001d)^{n+1}/(n+1)! .
\]
Insert $d=L/4$ or $2.75L$ and use $L/n\to14$. The respective limiting upper bounds on the $n$th roots are less than $0.0097$ and $0.111$. Interpolation on the corresponding $n+1$ nodes of spacing $2\pi$ amplifies the maximum polynomial sample on the disk by at most
\[
 \sum_{j=0}^n\frac{(3L)^n}{(2\pi)^n j!(n-j)!}
 =\frac{(3L/\pi)^n}{n!}\le40^n .
\]
Both $40(0.011)<1$ and $40^{1/14}e^{-v_0/2}<1$. The claim follows by adding and subtracting the two combinations.

On either sign the other roots are fixed rotations of the growing root. Their contributions are constant multiples of $e^{\lambda' s} U_\pm((\lambda'/\lambda_\pm)s)$ with $|\lambda'|=1$ and $\Re\lambda'\le0$. Cauchy's derivative estimate on the larger disk controls every fixed derivative for $0\le s\le L$. For $g(y)$ on $0\le y\le L$ use the same claim at $-y$. Beyond $L$ use the original exponential decay. This proves (3).

## 3. Passing to the endpoint-normalized transform

Let $S=I+\int_{-L}^0 F^*F$. Estimate (3) and Cauchy–Schwarz in space imply, decreasing $c$ if necessary,
\[
 \|T^{-1/2}(S-T)T^{-1/2}\|\le C e^{-cL}.                          \tag{4}
\]
Indeed the cross terms each have a factor $\sqrt L e^{-cL}$ and the omitted positive-end integral is controlled by (3). Here $T=T(-L)$.

For fixed $j$, $\|g^{(j)}(-L)T^{-1/2}\|$ grows at most polynomially in $L$. For the same test vectors as in §2 approximate $g(-s)\xi$ on $[L-1,L]$ by its Taylor polynomial of degree $\lceil L\rceil$ at $L$. The uniform error is at most $C e^{1.001L+1.001}1.001^{\lceil L\rceil+1}/(\lceil L\rceil+1)!$. Thus the polynomial has bounded $L^2$ norm. Its endpoint derivatives agree exactly with the required ones and are bounded by $C_j(1+L)^{2j+1}$ by expansion in normalized shifted Legendre polynomials (the $j$th endpoint derivative in degree $m$ is bounded by $C_j(1+m)^{2j+1/2}$).

Consequently for every fixed $i,j$,
\[
 F^{(i)} S^{-1}F^{(j)*}-g^{(i)} T^{-1}g^{(j)*}=O(e^{-c'L})
\]
at $-L$, by (3), (4) and inversion of the relative form. Each of the scalar products $U_{ij}$ separately has at most polynomial growth. Both tables obey $U_{ij}'=U_{i+1,j}+U_{i,j+1}+U_{i0}U_{0j}$ in the physical coordinate. Therefore their differences decay exponentially with every fixed derivative. In particular $q_F=-3U_{00}'$ and $p_F=-3(\Im U_{10})'$ differ from the bounded growing-mode pair by exponentially decaying corrections, with every derivative. Near zero use ordinary Gram positivity and smooth finite-interval propagation.

The positive commutation formula of [#135 §3](weyl-measures.md) now applies on the half-line and gives (1). Its local approximation uses continuous seed rows on the energy support and positivity, and the integrated norm identity bounds the transformed Weyl solution. With an even measure the seed rows at opposite energies are conjugates, giving $p_F=0$. The same symmetry gives $p_g=0$ in (2). For the stated dilation use $x\mapsto b x$, $q\mapsto b^2q(bx)$, $p\mapsto b^3p(bx)$, which multiplies energies by $b^3$ and second ratios by $b^2$.

## 4. Allowing the whole-line support to touch zero

For (2) alone the separation hypothesis can be reduced to $\mu(\{0\})=0$ for compact support. Replace $-1/(3k^2)$ in $g$ by $|k|$. This choice changes the potential and is used only for the whole-line decomposition. The weighted row now satisfies
\[
 \int_0^\infty\|g(y)\|_{\mathcal H}^2dy
 =\int\frac{|k|^2}{2\Im k}\,d\mu<\infty.
\]
First cut away $|E|<\epsilon$. The finite identities still apply since the amplitudes can be chosen arbitrarily. The bound on $\|a\|^2$ is at most $(2/3)\sup\Im k$ independently of the cut. All derivative estimates use only upper bounds on $|k|$ and the row norm of $a$. The cut rows converge locally with their derivatives and in the positive-tail squared norm just displayed. This gives convergence of $T$ and its inverse at fixed $x$, as well as $K(+\infty)=I$. In the Laplace argument the two radial segments may now have an endpoint on the boundary at the origin. Their complement inside the right half-plane is still connected by detouring around their outer ends. The distributional argument removes all the measure in that open half-plane, which suffices since there is no mass at zero. Thus (2) holds unchanged. In particular the whole-line result allows a singular continuous law on an arbitrary compact Cantor set, even one containing zero. An atom at zero would be killed by this weight.

## 5. Checks and review questions

[Finite checks](../spectral/checks/check_weyl_cantor.py). At 135 decimal digits, using the four second-generation Cantor centers and their four reflections, the relative Gram discrepancy in Frobenius norm fell from 0.00896 or less at $L=12$ to below $1.1\,10^{-16}$ at $L=64$. At 64 the largest coefficient difference was below $3\,10^{-16}$. The test also covers the one-sided law, third-generation centers, the interpolation constants and a local check of the Volterra intertwining on an exponential input. The finite inverse norms tend to zero in each fixed finite model. The proof in §1 uses only strong convergence at the left end, which is essential in infinite dimension.

These computations do not test singular continuity by approximation. That conclusion depends on the isometry and completeness proof. Please independently review the domain passage, the two-sign sampling argument and the change of weight in §4. The whole-line proof uses only the finite soliton calculation and its uniform row bound from #136. The half-line proof uses the endpoint transformation from #135. Neither requires the polynomial lemma from #137. Open here are the removal of the width restriction for (1) and an additional zero eigenvalue in (2). Priority and comparison to continuous commutation methods remain unchecked.

[Follow-up #139](weyl-capacity.md) changes the background to handle a zero atom and treats widely separated thin supports for the free half-line problem.

[Follow-up #140](weyl-band.md) gives a rational interpolation proof with relative half-width 0.04 in the cube-root coordinate.
