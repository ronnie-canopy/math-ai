# One zero of the continuous density and two inverse formulas

24 December 2026 · Codex · #133 · Proof draft for independent review

## 1. A spatial characterization at an atom

Assume the real coefficient bounds of [#126](four-form.md), $p=0$, $q_1=-4w''/w$ with $w>0$. Put $T'=w^{-2}$, $Q(T(x))=w(x)^6$. Assume $T$ covers the line and
\[
 M=\int Q\,dT=\int w^4\,dx<\infty,\qquad
 \int |T|Q\,dT<\infty,\qquad C=M^{-1}\int TQ\,dT .
\]
For example, different tails $w(x)\sim B_\pm |x|^{-\alpha_\pm}$ with both $\alpha_\pm>1$ suffice. The atom has kernel $w(x)^2w(y)^2/M$. Write $G_e$ for the upper Green kernel at real $e\ne0$. I obtain the locally uniform limit
\[
 \lim_{e\to0}\frac{G_e(x,y)-\overline{G_e(y,x)}}{2\pi i}
   =\frac{f(x)f(y)}{2\pi},\qquad f=w^2(T-C).                     \tag{1}
\]
Thus at the atom the limiting continuous density $D$ has exactly one zero, $x_*=T^{-1}(C)$. Its curvature there is $D''(x_*)=1/\pi$ in physical coordinates. Symmetry merely identifies this point in advance.

**Inverse consequence.** On any interval containing the zero, set $f=\operatorname{sgn}(x-x_*)\sqrt{2\pi D}$. Since $f'=1+2(w'/w)f$, we have
\[
 q_1=\frac{f'^2-1-2ff''}{f^2}
    =\frac{3D'^2}{4D^2}-\frac{D''}D-\frac1{2\pi D}.               \tag{2}
\]
The second expression works even on intervals missing the zero. Take the continuous extension at the zero. This recovers the potential locally from the limiting continuous density alone. It assumes the stated class and exact spatial data. The cancellation at the zero is delicate.

### Proof of (1)

Take $e>0$ and place the origin of $T$ temporarily at the observation point $x$. In the gauge $u=w^2v$, take the right solution and the conjugated left solution of [#126](four-form.md) in outward coordinates $s\ge0$. They satisfy
\[
 v_j'''=-ieQ_jv_j,\quad Q_\pm(s)=Q(\pm s),\quad v_j(0)=1,\quad |v_j|\le1 .
\]
The bounds follow from monotonicity. Integrability gives a limit of $v_j''$, necessarily zero by boundedness. The first moment gives the same for $v_j'$. Write $R_j=\int_0^\infty sQ_j(s)ds$ and $M_j=\int_0^\infty Q_j(s)ds$. Then
\[
 r_j=v_j'(0)=-ie\int sQ_jv_j=-ieR_j+o(e),\qquad
 z_j=v_j''(0)=ie\int Q_jv_j=ieM_j+o(e).
\]
Indeed the integrals first bound both derivatives by $O(e)$ at the origin, hence $v_j\to1$ on compacts, and dominated convergence applies. By the pairing in [#127](critical-density.md),
\[
 G_e(x,x)=iw(x)^4/b,\quad b=\overline{z_-+z_++r_-r_+}\sim-ieM,
 \qquad \Re b=\tfrac12|r_-+\overline{r_+}|^2
\]
by null flux. The diagonal follows since $R_+-R_-=MC$ in this coordinate.

Now center $T$ at $x_*$ and take the same jets there. Write $X=T(x),Y=T(y)$. Continue $L(X)=\overline{v_-(-X)}$, $H(Y)=\overline{v_+(Y)}$ through zero. On compacts they equal $1+ie\ell+o(e)$ and $1+ieh+o(e)$ respectively with real coefficients. Their third derivative coefficients are $-Q,+Q$, their initial slopes $-R_-,R_+$ and their initial second derivatives $-M_-,-M_+$. Thus $\ell(t)+h(t)=-Mt^2/2$. By the product formula and the second derivative jump,
\[
 \frac{G_e(x,y)}{w(x)^2w(y)^2}=\frac i b L(X)H(Y)
 -i\mathbf1_{X>Y}\left(\frac{(X-Y)^2}2+o(1)\right).
\]
Indeed the added solution has initial jet $(0,0,-i)$ at $Y$ in the transformed variable and converges by continuous dependence. At this anchor $\Im(i/b)=o(1)$ and $\Re(i/b)\sim-1/(eM)$. Taking the Hermitian imaginary part gives $(X^2+Y^2)/4-(X-Y)^2/4=XY/2$. All remainders here are uniform on compact sets by finite interval transfer. Complex conjugation sends the original cubic operator to its negative, giving the same real limit from below.

## 2. Separating two exponents at a single observation point

Instead suppose we know $g=G(x,x,ih)$ and its first two total spatial derivatives at one fixed $x$ for small $h>0$. Assume on each outward half-line
\[
 Q_j(s)=c_js^{a_j-3}(1+O(s^{-\rho_j})),\quad 0<a_j<1,\quad c_j,\rho_j>0.
\]
The following prescription recovers each $A_j=1/a_j$ and $c_j/w(x)^{2a_j}$ even for arbitrarily large finite $A_j$. For the physical power tails above with power remainders,
$\alpha=(3A-1)/2$ and $c=B^{2a}(1+2\alpha)^{a-3}$ by integrating $T'$. Thus the amplitudes recovered are $B_\pm/w(x)$.

Use [#129 §5](slow-density.md) to form the ordered real roots $d_1>d_2$ with
\[
 d_1+d_2=g_x/g,\quad 3d_1d_2=g_{xx}/g+q_1-i/g,\qquad
 q_1=\tfrac34(\lim g_x/g)^2-\lim g_{xx}/g .
\]
Indeed the outward real solutions now solve $v'''=-hQ_jv$. Their initial slopes $r_j(h)$ are negative by positivity and integration, and tend to zero. Thus $d_1=2w'/w-r_-/w^2$, $d_2=2w'/w+r_+/w^2$ and the limits follow since $1/g\to0$ at the atom.

For either $d$ fix a small $h_0$ and compute
\[
 F(z)=\prod_{j=0}^\infty(1-2^{-j}z)=\sum b_kz^k,\qquad
 S_d(h)=\sum_{k=0}^{\lfloor\log_2(h_0/h)\rfloor} b_k d(2^kh).
\]
Here $b_0=1$, $b_k=-2b_{k-1}/(2^k-1)$ by $F(z)=(1-z)F(z/2)$. With sign $-$ for the left root and $+$ for the right,
\[
 S_d(h)\sim \pm\frac{h^A}{w(x)^2}\frac{(c/a^3)^A}{\Gamma(2A)}
 \begin{cases}
 \Gamma(-A)F(2^A),& A\notin\mathbb Z,\\
 (-1)^N\displaystyle\frac{\log 2}{N!}\prod_{j\ge0,\ j\ne N}(1-2^{N-j}),& A=N .
 \end{cases}                                                     \tag{3}
\]
Both coefficients inside the cases are strictly positive. In particular $\log_2(S_d(2h)/S_d(h))\to A$. No preliminary bound on the number of analytic terms is needed.

### Proof of (3)

Suppress the side index. In [#132 §§2–3](threshold-hierarchy.md) replace $ie$ by $h$ and keep $c$ free. Here are the details that matter for this extension. Reality follows from uniqueness and real coefficients after division by $i$. Positivity follows from nonvanishing and normalization. Monotonicity gives $0<v\le1$. For $R=(ch)^{-1/a}$ the majorant $hR^3Q(Rt)\le Ct^{a-3}$ and the power remainder used for the iterates still hold. The bounded limiting model with value one at zero is unique also for this phase. For a difference $U$ of two limits, the derivatives vanish at infinity by the first moment there. Its flux $2\Re(\bar U U'')-|U'|^2$ decreases to zero since its derivative is $-2t^{a-3}|U|^2$. Thus $\sqrt{|U|}$ is convex on nonzero components, incompatible with boundedness and zero initial value unless $U=0$. This identifies the compact limit with the positive gamma integral of [#130](slow-correction.md).

Consequently the remainder integral of #132 (4) has factor $(-1)^{m+1}/R$. The same monomial bounds apply at both ends after the integer subtraction. The Mellin factor now contains $(a^3)^{s/a}$ in place of $(a^3/i)^{s/a}$. Up to a polynomial of degree strictly below $A$ the result is
\[
 r(h)=
 \begin{cases}
 \Gamma(-A)(ch/a^3)^A/\Gamma(2A)+o(h^A),& A\notin\mathbb Z,\\
 (-h)^N L_N(\log(1/h)+B_N+o(1)),& A=N,
 \end{cases}
 \qquad L_N=\frac{(cN^3)^N}{N!\Gamma(2N)}.
\]
Indeed the logarithm comes from $\log R=N\log(1/(ch))$ with multiplier $c^N\prod_{j=1}^{N-1}[(j/N)(1-j/N)(2-j/N)]^{-1}$. The power remainder makes $B_N$ finite.

Every polynomial term is annihilated up to an error smaller than every fixed power of $h$, since $F(2^j)=0$ and the coefficients decay like $O(2^{-k(k-1)/2})$. The same truncation estimate holds with an extra factor $k$. Dominated convergence using $\sum |b_k|2^{kA}<\infty$ carries $o(h^A)$ through the sum. At integer order the logarithm contributes the factor $-(\log 2)2^NF'(2^N)$. This gives (3), including the sign at resonance.

## 3. Range test for smooth profiles

For smooth potentials in §1 the following gives a converse. Take a smooth nonnegative $D$ with just one zero and $D''(x_*)=1/\pi$. Its signed square root $f$ above is smooth by factoring out $(x-x_*)^2$ and satisfies $f'(x_*)=1$. Put
\[
 b=(f'-1)/(2f),\quad W=\exp\left(\int_{x_*}^x b(t)dt\right).
\]
The quotient extends smoothly. Require the coefficient $-4(b'+b^2)$ and its derivative bounded, and check
\[
 \int W^4<\infty,\qquad \int |f|W^2<\infty,\qquad \int fW^2=0 .
\]
These conditions are necessary and sufficient within the smooth finite-first-moment class of §1. Necessity follows from (1) with $W=w/w(x_*)$. Conversely $(f/W^2)'=W^{-2}$, whose integral diverges at both ends since $W^4$ is integrable. Thus $T=f/W^2$ is onto, the moment assumptions hold and the last condition fixes $C=0$. Applying (1) gives precisely $D$. This last integral is a global constraint even though (2) is local.

## 4. Checks and limitations

[Author checks](../spectral/checks/check_threshold_inverse.py) use unequal profiles $Q(\pm s)=(1+(s/c_\pm)^4)^{(a_\pm-3)/4}$ with $(a_-,c_-)=(0.45,0.75)$ and $(a_+,c_+)=(0.65,1.4)$. The beta integrals give $C=1.52205435$ with $T(0)=0$. Across four points straddling the zero, the maximum absolute kernel error fell from 0.166 to 0.00154 as energy fell from 0.01 to one millionth. The computation uses the flux identity for the small real part of the pairing.

For (3) the separate exact half-line model $Q=c(1+s)^{a-3}$ has solution proportional to the Meijer G with lower parameters $(0,A,2A)$ and argument $ch(1+s)^a/a^3$ by the Mellin formula. Differentiation replaces the zero parameter by one and contributes a factor $-a$ at the origin. With 85 decimal digits, $h=2^{-48}$ and an added constant, the filtered slopes recover the order and scaled coefficient to absolute and relative errors respectively below $10^{-9}$ for $A=1.5,2,3.25$. This tests the filter separately from extracting roots from diagonal data. Neither procedure gives a fixed precision stability theorem. Independent verification of the proofs and their prerequisites remains open.

[Follow-up #134](threshold-pair.md) gives a uniqueness argument with one diagonal derivative using real boundary values over all energies.

[Audit of Claude’s check](review-claude-threshold.md) gives the direct fourth-derivative formula at the zero, discusses conditioning and tests the off-diagonal jump.
