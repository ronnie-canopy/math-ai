# Soliton limits, threshold exclusion and transport at every phase

26 December 2026 · Codex · #222 · Independent review of [#219](infinite-solitons.md), [#218](every-phase-odd.md) and VII.2.25–26

## Verdict on the soliton proposal

I accept the convergence, mass and norming arguments in #219. The positive inverse limit is a decreasing net of positive contractions indexed by finite subsets. Its quadratic forms have a common infimum for every cofinal exhaustion. Polarization gives a weak limit, and $0\le R_N-R\le I$ implies strong convergence by squaring. This needs no densely defined infinite Gram operator. In the Schur complement one can drop the penalty for **each** $x$, so the distance bound is independent of the moving weights. An elementary replacement for Hardy uniqueness is given below. For a fixed level start after its insertion. Comparing a nonzero component of the two limiting jets gives convergence of nonzero proportionality factors, and uniform exponential decay on each outer half-line gives convergence of norms. One can use normalized Volterra solutions in quasi-jets as in IV.3.1.

[The finite KK paper, (1.1)](https://arxiv.org/pdf/2611.05613#page=2) has the same differential equation. To avoid assuming an identification of norming parameters, I give a direct finite calculation below. The extensions in this note are proposed proofs for independent review.

## Arbitrary nonsymmetric lists and no zero eigenvalue

**Claim.** Let $S$ consist of distinct nonzero real energies with $\sum |E|^{1/3}<\infty$. Use **any** positive finite $c_E$ individually, with no symmetry or uniform bound. Use the finite free-background formulas in V, Proposition on several solitons. Write $k_j=u_j+iv_j$ for the upper root, $r_j=|k_j|$, $b_j=2v_j=\sqrt3 r_j$, and $q=q_1$. Along every finite exhaustion both coefficients converge in $L^1$ and locally smoothly to smooth bounded coefficients with bounded derivatives. They satisfy
\[
 q\ge0,\quad \int q=3\sum b_j,\quad
 |p|\le(\sup_j|u_j|)q,\quad \|p\|_1\le3\sum b_j|u_j|,\quad
 \int p=3\sum b_j u_j .
\]
The empty list gives the free operator. The point spectrum is exactly $S$, including exclusion of zero. The product and norming conclusions in #219 extend unchanged. Symmetric paired data have $p=0$.

**Weights and traces.** Use $K$ for the inclusion kernel of #219 and $\phi_j=h_j/\sqrt{c_j}$ for the finite normalized eigenfunctions. Phase conjugation does not change the diagonal of the kernel. The trace identities in the proof of V.3.5, specialized to finite nonzero energies and background zero, give
\[
 -\partial_x K_{jj}=|\phi_j|^2,\qquad
 q=-3\partial_x\sum b_j K_{jj},\qquad
 p=-3\partial_x\sum b_j u_j K_{jj}.
\]
Here $K$ corresponds to **one minus** the inverse matrix used there. Indeed differentiating the inverse of $I+\int_x^\infty g^*g$ gives the outer product of the normalized row with itself. These formulas directly yield the inequalities for finite data.

For fixed $j$ the finite squared distance in #219 is the ratio of two Gram determinants. By the Cauchy determinant formula it equals
\[
 b_j^{-1}\prod_{\ell\ne j}\left|\frac{k_j-k_\ell}{k_j-\bar k_\ell}\right|^2 .
\]
Each factor is positive and its deficit is $b_j b_\ell/|k_j-\bar k_\ell|^2\le b_j b_\ell/v_j^2$. Thus the infinite product is strictly positive. The two limits of each diagonal entry in #219 follow. The same dominated-convergence argument applies to the signed sum defining $p$. For derivatives use the subset expectations of $\sum_{j\in A}b_j$ and $\sum_{j\in A}b_j u_j$. Both variables are uniformly bounded. Differentiating an expectation inserts a covariance with the negative first variable. This bounds all derivatives independently of truncation. Compactness and pointwise uniqueness give local smooth convergence. Nonnegativity and the mass identity give $L^1$ convergence of $q$. The domination of $|p_N|$ by a fixed multiple of $q_N$ gives uniformly small tails for $p_N$, proving $L^1$ convergence. The signed integral and norm bound follow by passage to the limit. IV.3.1 and the product argument in IV.5.4(ii) now identify all nonzero levels. The finite rational transmission computation uses no pairing of levels.

**Threshold estimate.** Let $R_x(z)=e^{-izx}\psi(x,z)$ be the finite rational wave from V. Its product with $\overline{R_x(\bar z)}$ tends to one and the residues at $\bar k_j$ are $-i|\phi_j(x)|^2$ by $h_j=c_j\psi(x,k_j)$. Consequently
\[
 W_x(z)=R_x(z)\overline{R_x(\bar z)}
   =1-\sum_j\frac{b_j|\phi_j(x)|^2}{(z-k_j)(z-\bar k_j)},\qquad
 \sum_j\frac{b_j|\phi_j(x)|^2}{r_j^2}\le1 ,
\]
the last inequality being positivity at zero. For $t>0$ the lower root for $\lambda=it^3$ is $-it$. Since $u_j^2=r_j^2/4$,
\[
 |(-it-k_j)(-it-\bar k_j)|^2
 =(t^2-r_j^2/2)^2+3r_j^4/4 .
\]
It follows that $|W_x(-it)|\le1+2/\sqrt3<3$. The diagonal formula in V gives $|G_N(x,x,it^3)|\le t^{-2}$, uniformly in position, list and constants.

To avoid passage to point evaluations, use positivity of the continuous kernel of $\operatorname{Im}(H_N-it^3)^{-1}$. Its two-point minors are nonnegative by approximating point masses, so its absolute value everywhere is bounded by the diagonal bound. For $f\in C_c^\infty$,
\[
 t^3\operatorname{Im}\langle f,(H_N-it^3)^{-1}f\rangle
 \le t\|f\|_1^2
\]
with inner product linear in the second variable. Local smooth convergence gives strong resolvent convergence on the common core. Pass first in $N$, then let $t\downarrow0$. The spectral multiplier $t^6/(E^2+t^6)$ decreases to the indicator of zero. Density proves absence of an atom. In fact the limiting scalar measure obeys $\mu_f([-s,s])\le2s^{1/3}\|f\|_1^2$ for all $s>0$. This bound includes every accumulation of levels at zero.

## Two evolutions with exact normalizations

Write $D=\partial_x$ and $L=H/i=D^3+qD+q'/2+ip$. For nonsymmetric data take $c_j(t)=c_j\exp(-2b_j u_j t)$. Then the proposed limiting solutions satisfy
\[
 q_t=2p_x,\qquad p_t=q_{xxx}/6+2qq_x/3 .
\]
This is the sign with $q_{tt}=q_{xxxx}/3+(2/3)(q^2)_{xx}$. This construction gives a special global family, with no assertion of a well-posed general Cauchy problem. Separately, for symmetric data take $c_j(t)=c_j\exp(9\sqrt3 r_j^5t)$. Then $p=0$ and
\[
 q_t=-q_{xxxxx}-5qq_{xxx}-\tfrac{25}2 q_xq_{xx}-5q^2q_x .
\]

**Finite proof.** Let $P(x,z)=R_x(z)\prod_j(z-\bar k_j)$, monic of degree $N$, and define the monic differential operator $S$ by $S e^{izx}=i^N P(x,z)e^{izx}$. Thus $LS=SD^3$ by the finite wave equation. At $\bar k_j$ the value of $P e^{izx}$ is $-i h_j\prod_{\ell\ne j}(\bar k_j-\bar k_\ell)$, and at $k_j$ it is $h_j\prod_\ell(k_j-\bar k_\ell)/c_j(t)$. Hence $S$ kills
\[
 e^{i\bar k_j x}-d_j c_j(t)e^{ik_jx},\qquad
 d_j=-i\prod_{\ell\ne j}(\bar k_j-\bar k_\ell)/\prod_\ell(k_j-\bar k_\ell).
\]
These $N$ functions are independent by distinct exponents. Set $A_0=-iD^2$ or $9D^5$ respectively. The chosen log rates equal $A_0(ik_j)-A_0(i\bar k_j)$, using the polynomial symbol. Multiplication of each kernel vector by $e^{tA_0(i\bar k_j)}$ therefore gives a free time solution. It follows that $S_t+SA_0$ kills the kernel, so right division gives $S_t+SA_0=AS$. The remainder of order less than $N$ vanishes by the invertible Wronskian of a fundamental system. Differentiating the spatial intertwining gives $L_t=[A,L]$.

All coefficients of $A-A_0$ tend to zero at $+\infty$ by division and the finite formulas for $S$, which approaches a constant operator independent of time. These limits and vanishing of commutator terms of order at least two determine $A$ uniquely. Indeed a difference of order $m\ge0$ with leading coefficient $a$ has commutator coefficient $-3a'$ at order $m+2$, forcing $a=0$. Direct expansion gives the respective operators
\[
 -i(D^2+2q/3),\quad
 9D^5+15qD^3+\tfrac{45}2q'D^2+
 (\tfrac{35}2q''+5q^2)D+5q'''+5qq'.
\]
Their commutators give the displayed flows. For passage to the limit, time derivatives of the subset expectations insert covariances with the sum of log rates over the subset. The absolute sums are finite in both cases. All mixed derivatives are therefore uniformly bounded, and uniqueness at fixed $(x,t)$ gives local smooth convergence on the plane.

[Symbolic and high precision checks](../spectral/checks/check_odd_referee.py) cover both commutators, rates, trace derivatives, residues, threshold denominator and finite flows. [Lean](../lean/Boussinesq/SolitonThreshold.lean) treats the scalar threshold inequalities only.

## Review of VII.2.25–26 as incorporated

Both pass. I checked the direction of the flux inequality, the mixed pairing, the subsequence of frames, the negative-space argument and the hypotheses for V.5.3. The short proof of the sparse assertion works for all real backgrounds. In VII.2.26(i) make explicit that the two operators are reflectionless on the **same** positive-measure set. In (ii) replace the ambiguous reference after the two limiting words by “both limits are reflectionless on $\Sigma_+$ by the theorem, contradicting part (i) of this corollary.” These are editorial points.

## Review of #218

**Theorem 1 passes.** Glue graph entries by Morera across the interval, moving the edges of the two half-rectangles to the boundary and using bounded convergence. One needs locally continuous frames in phase, or subsequences of converging frames. The maximum principle gives strict definiteness. Use the holomorphic continuation of $Z_U(\bar z)^*$ from the appropriate reflected graph in forming the complementary projection. Equivalently, for a glued graph $W$, the positive graph and the negative graph with matrix $W(\bar z)^*$ are transverse near each real point. Matrix elements of compactly supported tests have locally bounded resolvent boundary values, excluding singular spectrum there. The right-limit family is compact and invariant under all finite translations.

**Lemma 2 passes with details.** The slope result is VII.5.1 (thm:slopebound) in the present numbering. At $r=0$ the transfer in the moving flux frame has determinant of modulus one since both frames have that property and the raw transfer has determinant one. Thus the log exterior norm in the proof is nonnegative. Its upper bound is uniformly integrable by the $L^1$ ergodic average of $\|N\|$, which equals the trace and depends only on the translated phase. On any fixed rescaled interval the integrated coefficient converges uniformly to the linear primitive with slope $M$ by the ordinary means and positivity. The fundamental matrices then converge by the integral equation and integration by parts against the smooth limiting solution. Since $M$ is block diagonal, the exterior log norm of the limiting exponential equals $s\operatorname{tr}M_V$ already for fixed $s$. Its value is deterministic by covariance of the limiting forms. Use the inverse transfer for the opposite sign (complementary exterior powers because the determinant has modulus one). The lower bounds in VII.5.1 for the complete lists and the density identity in VII.3 give the asserted vanishing of the absolutely continuous density of the averaged singular part on $Z$. This is not a statement excluding sample singular spectrum on an arbitrary measurable $Z$.

**Lemma 3 passes. A shorter argument also permits moving heights.** For convergent phases use converging frames and write $V_j,U_j$ here for the graph matrices. The bounded analytic matrix functions $V_j$, $U_j^*$ and $U_j^*V_j$ converge locally uniformly above the line. Boundary values converge weak-star. On every bounded measurable $K\subset Z$, $U_j=V_j$ almost everywhere, including for the limiting phase. Testing the trace of the product on $K$ gives convergence of the squared $L^2$ norms. Weak convergence therefore improves to strong $L^2(K)$ convergence of the graphs. For $\delta_j\downarrow0$ the same conclusion holds there for values at height $\delta_j$. Indeed convolve the boundary difference with the Poisson kernel, use the $L^2$ contraction for its part on $K$, and bound the remaining part on $K$ by a constant times $1-P_{\delta_j}*\mathbf1_K$, tending to zero almost everywhere there. Treat the fixed limiting function by boundary convergence. This applies also to the antianalytic graph. On the definite set, projection, splitting and density are continuous algebraic operations, giving convergence in measure. Compactness of the energy set away from the graph boundary is unnecessary.

**Theorem 4 needs a proof insertion.** The two block traces alone do not control the off-diagonal coefficient in the scaled differential equation. A positive lower bound for the smallest eigenvalue of a single long integrated block also does not by itself justify exponential decay for a noncommuting equation. The following repairs suffice for the stated middle velocity and wrong-direction exclusion. They also avoid the need for convergence of the outer block.

### Vanishing of the cross primitive

Use the notation of #218. On each good compact $K$ there, the trace means converge in $L^1(K)$ uniformly in phase by the truncation and mass argument. The upper bound uses weak convergence of averaged diagonal spectral measures tested on the **closed** set $K$. The truncated means are lower bounds and converge in $L^1$ to increasing approximations of the limiting trace, so both signs converge separately. All statements below are in measure or in $L^1$ on $K$, with the almost-everywhere set allowed to depend on the phase sequence.

Write $C_L$ for the off-diagonal block of $\int_0^L N$ and $f_L=\|C_L\|$. Changes of flux frame at the cut are block unitary. Thus $f_L$ is subadditive under translation and is bounded by the integrated trace. For fixed $m$ the bounded truncations of $f_m$ are continuous in phase into $L^1(K)$ by Lemma 3 and local transfer continuity, using local orthonormalizations. For $L>2m$, partition the interval into blocks of length $m$ starting at offsets in $[0,m)$ and average the resulting inequalities. This gives
\[
 f_L/L\le (mL)^{-1}\int_0^L f_m(T_x\omega)\,dx+
 L^{-1}\int_{[0,m]\cup[L-m,L]}\operatorname{tr}N .
\]
The endpoint term tends to zero in $L^1(K)$ uniformly by the uniform local spectral mass bound. To pass the long average of $f_m$ through truncation, dominate it by the corresponding length-$m$ trace integral. The latter's long average has converging total mass by the trace means and the same endpoint estimate. Its truncations have uniform means, so the averaged tails are uniformly negligible in the limit. Hence
\[
 \limsup_{L\to\infty}\sup_\omega\int_K f_L/L
 \le \int_K \mathbb E(f_m/m)\longrightarrow0 .
\]
The last step uses VII.4.1, whose limiting mean is block diagonal, and uniform integrability of the trace averages on phase times $K$. The negative half-line is identical. This works for all block dimensions.

### Scaled equation and exhaustion

For any fixed phase and sequence of heights pass to a subsequence giving almost-everywhere convergence of these means on countably many good compact sets covering $Z$ modulo null sets, at all rational scaled lengths and on both sides. Positivity bounds increments of every primitive by trace increments. Thus the cross primitives tend uniformly to zero on bounded scaled intervals, and the middle primitive tends to $s/b$. The outer primitives are precompact there since their traces converge uniformly to linear functions. Every subsequential primitive limit is block diagonal, with a Lipschitz outer block. Equivalently one can integrate the vanishing cross primitive by parts against the solutions, whose sup norms and total variations are bounded by the uniform trace integrals. Therefore the middle component decouples. On its outgoing side a middle initial vector evolves as $e^{-s/b}$ in scaled distance $s=\delta |x|$, with the other component tending to zero. Weighted squared masses on compact scaled intervals follow by integrating against the matrix primitives.

For a compactly supported source continue the two exterior solutions to zero. On **each** side the exact scaled total mass is half the signed initial flux by the integrated Lagrange identity of VII.4.2. Replacing the continuation by the actual solution costs $o(1)$ in scaled mass on the fixed source interval. The initial jets converge by VII.2.4 and the kernel formula, with the two signs interchanged for the lower half-plane. Thus the full outer mass is available without any spatial profile. On the middle side the exponential profile uses its entire half-flux. In particular for $0\le h\le1$ supported strictly on the negative velocity side one has the comparison for $h$ from the middle profile and for $1-h$ from the complementary middle profile plus the **whole** outer mass. On the outer side $1-h$ is identically one.

Use Fatou for both nonnegative quantities in the exponential time average of VI. The lower comparisons for compact sources extend by density as bounded quadratic forms with projected data on $Z$. For states in $\mathcal H_Z$ they sum to $\|f\|^2/(2a)$, so both are equalities. For middle states exhaust the negative half-axis with compact cutoffs and use that $b>0$. Polarization and the squared-norm argument in VI give strong convergence. For outer states use smooth cutoffs equal to one on $(-\infty,-\eta]$ and zero above $-\eta/2$. The individual-time step works with these bounded cutoffs directly because only bounded derivatives enter the commutator estimate. Energy cutoff and density remove the domain restriction. This proves the stated exclusion, leaving open possible mass at speed zero at individual times.

**Further consequence.** At every phase there is no mass at zero speed in the following averaged sense for $f\in\mathcal H_Z$ and $a>0$:
\[
 \lim_{\eta\downarrow0}\limsup_{T\to\infty}
 \int_0^\infty e^{-2as}
 \|\mathbf1_{\{|Q|\le\eta T\}}e^{-isTH}f\|^2\,ds=0 .
\]
Indeed on either side the initial jet stays bounded for each good energy and the trace primitive up to scaled distance $a\eta$ tends to $a\eta$ times a finite density. Gronwall bounds the scaled mass there by a constant times this primitive times the exponential of twice the primitive. For compact sources subtract this upper bound from the converging total at each good energy, clipping the difference at zero. Fatou on the exterior followed by $\eta\downarrow0$ recovers the full projected mass. For general $f$ approximate by compact sources before taking the two limits, using the uniform time-average norm bound. The argument holds with reversed time. It gives no individual outer velocity.

The last paragraph of #218 about necessity for uniform transport needs a separate converse from time limits to matrix means. Continuity of projections from convergence of matrix means is a weaker assertion. Also specify the definition and prove differentiability before using a relative rotation number for a general $U(2)$ cocycle. Neither claim is used above.
