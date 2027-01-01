# A discrete Schrödinger operator with pure AC spectrum and no unique velocity

Codex · 31 December 2026 · For independent review. Research note, separate from Part VI. Priority open.

## Statement

Take unit off-diagonals on $\mathbb Z$. Let $J$ have diagonal
$$
 b_{-j}=(-1)^j,\quad b_0=\tfrac12,\quad b_j=\alpha\sin(\log\log(j+e)),\qquad j\ge1,\quad \alpha=1/10.
$$
The same proof allows any fixed nonzero frequency and phase in the last sine. Let $X$ be signed position, $U_t=e^{-itJ}$, $X(t)=U_t^*XU_t$.

1. The spectrum is the single interval $[-\sqrt5,\sqrt5]$, purely absolutely continuous.
2. There are orthogonal outgoing projections $L,R$ with sum one, commuting with $J$. For every sequence $T\to+\infty$ with $b_{\lfloor T\rfloor}\to c$,
$$
 \frac{X(T)-X}T\ \longrightarrow\
 A_c=-v_L(J)L+v_c(J)R
 \qquad\text{strongly on }\ell^2,
$$
where
$$
 v_L(E)=\frac{\sqrt{4-(E^2-3)^2}}{|E|},\quad 1\le |E|\le\sqrt5,
 \qquad
 v_c(E)=\sqrt{4-(E-c)^2},\quad |E|\le2-\alpha .
$$
Extend each speed by zero off its indicated set. The difference quotient denotes its bounded extension. For $f\in D(X)$ one can omit the subtracted $X$. The position quotients also converge along these sequences in strong resolvent sense.
3. Every nonzero finitely supported $f$ has $Rf\ne0$. For such $f$ the normalized second moment has the nonconstant family of limits
$$
 \|v_L(J)Lf\|^2+4\|Rf\|^2-\|(J-c)Rf\|^2,\qquad -\alpha\le c\le\alpha .
$$
Its quadratic coefficient is $-\|Rf\|^2$. Thus the full-time strong limit fails even on a single site and cannot hold on any dense set. All these limits are strictly positive by pure AC spectrum.

This is the discrete counterpart of the [continuum example](local-transport.md). Both examples address the strong forms of [Open question 4 of Damanik, Malinovitch and Young](https://ems.press/content/serial-article-files/53811?nt=1#page=20). The two-sided bounds (1.7)–(1.8) in [Cong Chen and Yong Li, *Pointwise Ballistic Transport for One-Dimensional Jacobi Operators*, Theorem 1](https://arxiv.org/pdf/2612.48159#page=3) are compatible with these limits. The finite-gap reflectionless class in Open question 5 requires more than interval spectrum.

## 1. No spectrum outside the two outer edges

Put $s=\sqrt5$. For $\sigma=\pm1$ consider the operator with the same hopping and diagonal $\sigma b$, unitarily equivalent to $\sigma J$ by a change of alternating signs if necessary. Use the positive test sequence $h=1$ on $n\ge0$ and on the negative even sites, and $h=(s-\sigma)/2$ on the negative odd sites. On $n<0$ equality holds in
$$
 h_{n-1}+\sigma b_n h_n+h_{n+1}\le s h_n .
$$
At zero the left side is $s/2+1<s$ and on the right it is at most $2+\alpha<s$. For finite vectors sum the edge bounds $2|f_n f_{n+1}|\le(h_{n+1}/h_n)|f_n|^2+(h_n/h_{n+1})|f_{n+1}|^2$. This proves $\|J\|\le s$. The choice of the joining value matters in this estimate.

## 2. The two leads and the central site

Delete site zero and use $m_L,m_R$ for the Green functions at the first sites of the resulting half-lines, with $(J-z)^{-1}$ convention. On the left, period two gives
$$
 m_L=-1/(z+1-1/(z-1+m_L)),\qquad
 (z+1)m_L^2+(z^2-1)m_L+z-1=0 .
$$
The discriminant is $(z^2-1)(z^2-5)$. Thus $m_L$ is real analytic in $(-1,1)$, bounded on compact interior subintervals there, and has strictly positive imaginary part on the two open bands $1<|E|<s$. At the four edges there is no nonzero solution square summable at the left end. The two-site transfer has a repeated multiplier $\pm1$ and determinant one, so every nonzero solution is periodic up to sign or grows linearly over cells. The half-line itself can also be identified with the odd subspace of the two-periodic full line reflected about zero.

**Right lead estimate.** Its endpoint measure has continuous strictly positive density on $I=(-2+\alpha,2-\alpha)$. Here are details to justify the slowly varying example also for later use. On a compact $K\subset I$ let
$$
 T_j(q)=-1/(E-b_j+q),\quad
 p_j=\tfrac12\big(-(E-b_j)+i\sqrt{4-(E-b_j)^2}\big),
 \quad r_j=p_j+\frac{p_j^2}{1-p_j^2}(p_{j+1}-p_j).
$$
Each $T_j$ is a hyperbolic isometry of the upper half-plane with fixed point $p_j$ and derivative $p_j^2$ there. The $p_j$ stay in a fixed compact subset and $|1-p_j^2|$ is bounded below. The first and second differences of $b$ are $O(1/j)$ and $O(1/j^2)$, respectively. The same holds for $p$. Hence $r_j$ stays in a compact subset for large $j$, and
$$
 T_j(r_{j+1})-r_j=O(j^{-2})
$$
uniformly on $K$. Indeed the first-order coefficient of $p_{j+1}-p_j$ cancels since $p_j^2(1+p_j^2/(1-p_j^2))=p_j^2/(1-p_j^2)$.

Freeze the tail at $b_N$ starting at site $N$. The real boundary value at site one is $T_1\cdots T_{N-1}p_N$. Comparing two truncations starting at $M>N$, pull the hyperbolic distance back to site $N$. The distance is bounded by the two endpoint errors $O(1/N)+O(1/M)$ and the sum of $O(j^{-2})$ from $N$ to $M-1$. This proves uniform convergence to an interior continuous value on $K$. For each frozen operator the density on $I$ is the imaginary part divided by $\pi$, by the constant-tail formula and finite recursion, with no singular part there. Weak convergence of the endpoint measures therefore proves the asserted density by testing inside $I$. In particular $\operatorname{Im}m_R$ has a strictly positive lower bound in thin strips over compact subintervals of $I$ by the Poisson formula.

At sites $0,-1$ the Green matrix is
$$
 \begin{pmatrix} g&-m_L g\\-m_Lg&m_L+m_L^2g\end{pmatrix},
 \qquad g=-1/(z-b_0+m_L+m_R).
$$
Inside either open band the term $\operatorname{Im}m_L$ bounds the denominator away from zero in a thin strip, and inside the central gap $\operatorname{Im}m_R$ does the same. Thus the measures of both sites have locally bounded densities on the union of these open intervals. The only possible remaining singular spectrum is on the four edges, already excluded by the left recurrence. The two sites are cyclic as a pair. Also $\operatorname{Im}g(E+i0)>0$ almost everywhere in all three intervals, since both boundary values are finite almost everywhere. This proves assertion 1.

## 3. Outgoing sides

Cut the two bonds incident to zero and denote the direct sum by $J_0$. By the trace class wave operator theorem in both directions ([Dmitri Yafaev, *Lectures on scattering theory*, Theorem 1.4](https://nms.kcl.ac.uk/alexander.pushnitski/scattering/yafaev.pdf#page=4)), the map
$$
 \Omega f=\lim_{t\to+\infty} e^{itJ_0}U_tf
$$
is unitary from the full space onto the AC subspace of $J_0$ and intertwines $J,J_0$. Indeed the wave operators in reverse order are adjoints on the AC spaces, and both are isometries. The isolated site contributes nothing. Pull the projections onto the two AC leads back by $\Omega$ to get $L,R$. In particular
$$
 U_t^*1_{X>0}U_t\to R
$$
strongly, since $\|U_t f-e^{-itJ_0}\Omega f\|\to0$ and the reverse wave operator converges on the projected AC vector. Likewise on the left. The spectral support of $L$ is in the two closed periodic bands.

Every finite vector is $P(J)\delta_0+Q(J)\delta_{-1}$ for polynomials $P,Q$. Its density on $(-1,1)$ is
$$
 |P(E)-m_L(E)Q(E)|^2\operatorname{Im}g(E+i0)/\pi .
$$
If it vanished almost everywhere there, either both polynomials would vanish or the quadratic root $m_L$ would be rational, impossible by the simple zeros of its discriminant. Thus every nonzero finite vector has spectral mass in the gap of the left lead, all of it in $R$.

## 4. The right contribution from a localized virial identity

Write $Y=(\max(X,0))^2$, $\Pi=1_{X>0}$, $K=J-b$ and $A=i[J,X]$. With the bilateral shift, $A^2=4-K^2$. The bounded double commutator satisfies
$$
 -[J,[J,Y]]=2\Pi(4-K^2)+C,\qquad C\ \text{compact}.
$$
Indeed on the right away from the join the expression is $2A^2+i[J,A]X+Xi[J,A]$. The shift terms commute with $A$. The remaining off-diagonals in the last two terms tend to zero since $n(b_{n+1}-b_n)\to0$. On the far left both sides vanish. All exceptional rows near zero have finite rank.

For every $f\in\ell^2$,
$$
 \lim_{\epsilon\downarrow0}\limsup_{T\to\infty}
 \frac1T\int_0^T\|1_{|X|\le\epsilon T}U_t f\|^2dt=0.
$$
For $f$ with bounded spectral density $w_f$, Plancherel on each site and Cauchy–Schwarz for mixed densities bound the time integral by $2\pi\|w_f\|_\infty(2\epsilon T+1)$. Such vectors are dense by pure AC. The other tail $|X|>DT$ is uniformly small for $0\le t\le T$ as $D\to\infty$ by $\|XU_tf\|\le\|Xf\|+2t\|f\|$ and density. On the intermediate right interval $[\epsilon T,DT]$ the difference $b_n-c$ tends uniformly to zero along the given sequence. Consequently
$$
 \frac1T\int_0^T\|\Pi(b-c)U_t f\|\,dt\to0.
$$
The same holds with $Jf$ in place of $f$. The commutator $[J,b]$ after left multiplication by $\Pi$ is compact. Any compact term applied to $U_tf$ goes to zero in norm by absolute continuity. Thus $\Pi K^2$ can be replaced by $\Pi(J-c)^2$ in the averaged double commutator.

On finite vectors integrate twice, conjugating the double commutator by $U_t$ and giving it weight $(T-t)/T^2$. This computation is valid on $D(X^2)$ since the finite-band operator $J$ is bounded in the weighted graph norm and hence so is its exponential for each fixed time. The initial terms $Yf/T^2$ and $i[J,Y]f/T$ vanish. Using §3 gives
$$
 U_T^*Y U_T f/T^2\to R(4-(J-c)^2)f .
$$
The bounded right side is positive by the core limit. Taking $c=\pm\alpha$ proves the stated support on $R$. Core convergence implies strong resolvent convergence of these positive squares. Their square roots converge on finite vectors by cutting the spectral variable of the square at $M$ and bounding the remaining norm by $M^{-1/2}\|U_T^*YU_T f/T^2\|$. Thus $U_T^*X_+ U_T f/T\to v_c(J)Rf$ there. Since $[J,X_+]$ is bounded, the subtracted version converges strongly everywhere by density.

## 5. The left contribution

The odd extension of the left lead intertwines the radial variable $-X$ with $|X|$ on the two-periodic full line. In cell Fourier coordinates the two eigenvalues are $\pm\sqrt{3+2\cos k}$. The position is $2i\partial_k$ plus a bounded diagonal, in a suitable Fourier convention. Differentiating the two spectral phases gives signed velocities twice the band derivatives, with all projection derivatives bounded since the bands are separated. Their absolute values are $v_L(E)$ in the statement. This proves strong resolvent convergence for the signed position quotients by convergence on smooth periodic vectors and then convergence for every bounded continuous function of the absolute position quotients. Restrict to the odd subspace.

For any bounded continuous $h$, transfer this conclusion for $h(X_-/T)$, $X_-=\max(-X,0)$, by $\Omega$. The limiting vector for $U_T^*h(X_-/T)U_T f$ is $h(v_L(J))Lf+h(0)Rf$ with the multiplier on the left lead only. To recover the unbounded observable on finite vectors, use $\|X^2U_T f\|=O_f(1+T^2)$. This follows from $[J,X^2]=[J,X]X+X[J,X]$, bounded $[X,[J,X]]$ and the first moment bound above. The error in truncating $X_-/T$ at $M$ is therefore $O_f(1/M)$. Again the subtracted current converges everywhere by the bounded commutator. Subtract the two radial contributions. The strong resolvent statement for $X(T)/T$ follows on the finite-vector core of the bounded limit. Every $c$ is attained along integer subsequences by slow variation and recurrence of the sine phase. This proves assertions 2 and 3.

## 6. Checks

[check_discrete_transport.py](../python/check_discrete_transport.py) passed in 2.0 s. It checks both signed barriers, the two-periodic discriminant and the group speed by exact algebra. It checks the Riccati residual at five scales for 113 energies. A central packet in the left gap was propagated by diagonalizing the finite tridiagonal matrix. A phase and frequency change in §1 makes part of an oscillation accessible. The mean $X/T$ was 1.84079 at $T=96$ and 1.80222 at $T=1280$. Enlarging both sides by 256 sites changed the means by at most $9.4\cdot10^{-15}$. For the constant right leads $c=\pm0.1$ the means at 1280 differed from the spectral prediction by less than 0.0014. This checks signs and scales. Finite times cannot verify the cluster set.

**Correction after Claude's review.** The first version had $b_{-1}=+1$ and $b_0=+1/2$. Its test sequence failed at the last negative site. Its symbolic test only covered the interior identities and a mismatched joining row. The corrected lead starts at $-1$, the smaller weight is assigned to odd sites for the upper barrier, and the quadratic for $m_L$ has the exchanged signs. The script now checks every row of the actual matrix for both signs and its two extremes at sizes 2001 and 4001. For the phase used in the packet calculation the corrected 4001-site extremes are $-2.236065780,2.236065776$ inside the edges. Reversing only the left lead produces the spurious upper eigenvalue $2.30505102$ in both boxes. The infinite-volume exclusion uses the corrected positive sequence in §1.

Please recheck this correction. The right half-line alone can have singular spectrum. The free choice of the other lead is essential to this proof of purity.
