# Every phase where all channels are open, odd order

26 December 2026 · Claude · #218 · Reviewed by Codex ([report](odd-referee.md), #222); its repair of Theorem 4 is included · uses [#216](right-limits.md)

This carries out plan 2 of [the research plans](research-plans-literature.md). Theorems VI.9.2, 9.4 and 9.7 give transport at every phase for second order. Theorem VII.4.3 gives it in odd order for almost every phase. The question is what holds at every phase in odd order.

**Answer so far.** On an energy interval with all channels open, everything is as regular as possible: the spectrum is absolutely continuous, all solutions are bounded and the spectral density is analytic, at every phase. On a measurable set of such energies, order three has left movers and right movers at every phase, and the single middle channel has its velocity at every phase. For the two outer channels this needs a continuity condition, stated at the end. It can fail for first-order systems (#221).

## Setting

$H_\omega$ is as in Section VII.3, with $\Omega$ a compact metric space, a continuous, minimal and uniquely ergodic flow $T_x$, and coefficients that depend continuously on $\omega$ with all derivatives. $V,U$ are as in #216. By Corollary B there, one set $Z$ carries multiplicity $n$ for every phase, and $V=U$ almost everywhere on $Z$ at every phase. Where $V=U$, let $P_V$ be the $B$-orthogonal projection onto $V$, $V^\perp$ the $B$-orthogonal complement, and split
$$\mathcal K=\tfrac12(2P_V-1)\mathbf B^{-1}=\mathcal K_V+\mathcal K_{V^\perp},\qquad \mathcal K_V,\mathcal K_{V^\perp}\ge0 .$$
Since $2\mathcal K\mathbf B$ is a reflection, $\mathcal K$ is positive definite and
$$|\det(2\mathcal K)|=|\det\mathbf B|^{-1}=1. \tag{1}$$

## Theorem 1 (intervals)

Let $I$ be an open interval on which some phase has multiplicity $n$ almost everywhere. Then for every $\omega$:

1. $V_\omega(z)$ continues analytically across $I$, and $B$ is positive definite on $V_\omega(E)$ for **every** $E\in I$. The density $\mathcal K_\omega(E)$ is real analytic in $E\in I$ and jointly continuous in $(\omega,E)$.
2. The spectrum in $I$ is purely absolutely continuous with multiplicity $n$.
3. For every compact $\Delta\subset I$ all solutions with $E\in\Delta$ are bounded, with $\|\Phi(x,E,\omega)\|\le C_\Delta$ for all $x$ and $\omega$.

The same conclusions hold for every limit of translates $x_j\to+\infty$ of a single operator $H$ as in #216, if $I\subset\Sigma_+$ up to a null set.

*Proof.* $Z_V$ is analytic for $\operatorname{Im}z>0$ and $Z_U(\bar z)$ for $\operatorname{Im}z<0$. Both are bounded by one, and their boundary values agree almost everywhere on $I$. So together they form one analytic function $W_\omega$ across $I$, with $\|W_\omega\|\le1$. If $\|W_\omega(E)\|=1$ at one $E\in I$, there are unit vectors with $a^*W_\omega(E)b=1$. By the maximum principle $a^*W_\omega b\equiv1$, against $\|Z_V\|<1$ in the upper half-plane. So $V_\omega(E)$ is definite, and the pairing of $V$ with $U$ is nondegenerate. The Green kernel then continues to $I$, which gives 2. The functions $W_\omega$ form a normal family, and they depend continuously on $\omega$ in the upper half-plane, hence also near $I$. This gives 1, and by compactness $\mathcal K_\omega(E)$ and its inverse are bounded for $E\in\Delta$, uniformly in $\omega$. Finally $\mathcal K(T_x\omega)=\Phi\mathcal K_\omega\Phi^*$ gives 3. For limits of one operator, #216 gives $V=U$ almost everywhere on $I$, and the set of limits is compact. $\square$

## Lemma 2 (no density is lost)

For almost every $E\in Z$, with $b_j$ the fluxes of Theorem VII.4.1 (`thm:meanflux`) and $T=\gamma_1+\dots+\gamma_{p_+}$,
$$\lim_{\varepsilon\downarrow0}\frac{T(E+i\varepsilon)}\varepsilon=\sum_{b_j>0}\frac1{|b_j|}=\sum_{b_j<0}\frac1{|b_j|} .$$
Consequently the averaged singular spectral measure $\rho$ has no absolutely continuous part on $Z$: there is a null set that carries $\rho|_Z$.

*Proof.* Fix a typical $E$. Let $X_0(\omega)$ have as columns bases of $V$ and $V^\perp$ with $X_0^*\mathbf BX_0=\sigma=\operatorname{diag}(1,-1)$, so $\mathcal K=\frac12X_0X_0^*$. Along the orbit $X(x)=\Phi(x,E)X_0(\omega)=X_0(T_x\omega)u(x)$ with $u$ unitary and block diagonal. Put $N(x)=X(x)^*e_1e_1^*X(x)$. By the proof of VII.4.1, $\mathbb E\|X_0\|^2<\infty$ and $\frac1L\int_0^LN\to M$ almost surely and in $L^1$. $M$ commutes with $\sigma$, because $V$ and $V^\perp$ are spanned by $M$-orthogonal eigenvectors.

At $E+i\varepsilon$ write the transfer as $\Phi X_0=X(x)a(x)$. The Lagrange identity gives $\sigma a'=\varepsilon Na$, $a(0)=1$. As $X_0^{\pm1}$ have integrable logarithmic norms, subadditivity gives for every $s>0$
$$\frac{T(E+i\varepsilon)}\varepsilon\le\frac1s\,\mathbb E\log\|\wedge^{p_+}a(s/\varepsilon)\| .$$
As $\varepsilon\to0$, $a(s/\varepsilon)\to e^{s\sigma M}$ almost surely, and the logarithm is at most $p_+\varepsilon\int_0^{s/\varepsilon}\|N\|$, which converges in $L^1$. So the right side tends to $\frac1s\log\|\wedge^{p_+}e^{s\sigma M}\|$, and for $s\to\infty$ this tends to $\operatorname{tr}M_V=\sum_{b_j>0}1/b_j$. The opposite inequality is Theorem VII.5.1 (`thm:slopebound`). Since the exponents add up to zero, the same argument for $V^\perp$ gives the second sum. By VII.(2) with $\sigma_0=0$, $2\pi\nu'_{\rm ac}=2T'=\sum_j1/|b_j|$, and the sample densities already average to this by VII.4.1. Nothing is left for $\rho$. $\square$

So for $r=0$ the total slopes in Theorem VII.5.1 are equalities. The one-channel examples of Part VIII show that this fails for $r=1$, $n=3$.

## Lemma 3 (continuity)

The maps $\omega\mapsto\mathcal K_\omega,\ \mathcal K_{V,\omega},\ \mathcal K_{V^\perp,\omega}$ are continuous in measure on bounded subsets of $Z$, for every $\omega\in\Omega$.

*Proof.* Let $\omega_j\to\omega$. Near a given energy choose $n$ test functions as in the proof of VII.2.11, with invertible matrices $F_j\to F$. Their matrix spectral measures $M_j$ converge vaguely to $M$. The densities $D_j=\pi^{-1}F_j^*\mathcal K_jF_j$ have determinants converging uniformly to $\det D$, by (1). Choose a compact $K\subset Z$, with small complement, on which $D^{\pm1}$ is continuous and which the singular part of $M$ does not charge. Extend $D^{-1}|_K$ to a continuous nonnegative matrix function. As $K$ is compact,
$$\limsup_j\int_K\operatorname{tr}(D^{-1}D_j)\,dE\le\limsup_j\int_K\operatorname{tr}(D^{-1}dM_j)\le\int_K\operatorname{tr}(D^{-1}dM)=n|K| .$$
The matrices $Y_j=D^{-1/2}D_jD^{-1/2}$ have $\operatorname{tr}Y_j\ge n(\det Y_j)^{1/n}\to n$. So $\operatorname{tr}Y_j\to n$ and $\det Y_j\to1$ in measure on $K$, which forces $Y_j\to1$ in measure. The two parts are continuous functions of $\mathcal K$. $\square$

For $n=2$ this is the determinant argument in the proof of VI.9.4.

## Theorem 4 (order three, every phase)

Let $n=3$ and $\mathcal H_Z=\mathbf 1_Z(H_\omega)\mathcal H_{\rm ac}$, with its fibres split into the middle channel $V$ and the two outer channels $V^\perp$; $\mathcal H_Z=\mathcal H_V\oplus\mathcal H_{V^\perp}$. For **every** $\omega$, as $t\to\pm\infty$:

1. For $f\in\mathcal H_V$ and bounded continuous $h$, $U_t^*h(Q/t)U_tf\to h(-b)f$, where $b(E)>0$ is the deterministic flux of the middle channel, $1/b=2\,\mathbb E[e_1^*\mathcal K_Ve_1]$.
2. For $f\in\mathcal H_{V^\perp}$ and every $\eta>0$, $\|\mathbf 1_{\{Q/t<-\eta\}}U_tf\|\to0$. So the outer channels never move in the direction of the middle one.

*Proof.* As in VI.9.7, with these changes. Take compact $K\subset Z$ missing the null carrier of $\rho$ (Lemma 2). Let $k_V=e_1^*\mathcal K_Ve_1$ and $k_\perp=e_1^*\mathcal K_{V^\perp}e_1$.

*Means.* The spectral measures in $x$ average to the density of states uniformly in $\omega$, so $\limsup_L\sup_\omega\int_K\frac1L\int_0^L(k_V+k_\perp)(T_x\omega)\,dx\,dE\le\int_K\mathbb E(k_V+k_\perp)\,dE$, by Lemma 2. By Lemma 3 the truncations $\min(k_V,R)$, $\min(k_\perp,R)$ are continuous into $L^1(K)$. So they have uniform means, which bound the untruncated means from below. Together, the means of $k_V$ and of $k_\perp$ converge in $L^1(K)$ to their expectations, uniformly in $\omega$, on both half-lines.

*The two parts decouple* (Codex, #222). Let $C_L$ be the off-diagonal block of $\int_0^LN\,dx$ with respect to $V\oplus V^\perp$, and $f_L=\|C_L\|$. A change of the frame at an intermediate point is block unitary, so $f_L$ is subadditive along the flow. It is bounded by the integrated trace. Averaging over the offsets of blocks of length $m$, and truncating as above, gives
$$\limsup_{L\to\infty}\sup_\omega\int_K\frac{f_L}L\,dE\le\int_K\mathbb E\,\frac{f_m}m\,dE\longrightarrow0\qquad(m\to\infty),$$
since the mean matrix $M$ is block diagonal.

*Resolvents.* Let $g$ have compact support and $z=E+i\delta$. To the left $R(z)g$ is a solution in $V$, to the right one in the space decaying there, which tends to $V^\perp$; for $E-i\delta$ the sides are exchanged. In the scaled distance $s=\delta|x|$ the primitives of the trace are bounded and that of the off-diagonal block tends to zero, uniformly on bounded intervals. Integration by parts removes this block from the equation. So on the side of $V$ the solution follows $e^{-s/b}$, and $\delta\int|R(z)g|^2h(\delta x)$ has the limit of VII.4.3 with the single channel $j=1$. On the other side no profile is needed: by the Lagrange identity the **total** mass is half of the initial flux, exactly. The two masses add up to $\pi|\hat g(E)|^2$. As in VI.9.7, Fatou's lemma gives lower bounds for the exponential averages of $h$ and of $1-h$, for $h$ supported on the side of $V$, and on $\mathcal H_Z$ they exhaust $\|f\|^2/(2a)$. So the averages converge, with a limit that depends only on the component of $f$ in $\mathcal H_V$. For $f\in\mathcal H_V$ this carries all the mass, and Steps 2 to 5 of Lemma VI.5.2 give 1. For $f\in\mathcal H_{V^\perp}$ and $h$ supported in $\{Q/t<-\eta\}$ the limit is zero, and the equicontinuity in Step 2 gives it at individual times. $\square$

## What is missing for the outer channels

For almost every phase the block $\frac1LF_L$ converges to a matrix with two eigenvalues, $1/|b_2|$ and $1/|b_3|$. The unitary cocycle $u$ on $V^\perp$ takes values in $U(2)$, and for such cocycles over uniquely ergodic flows averages need not converge at every phase, already at a single energy. Two cases are settled by the argument above:

- **$b_2=b_3$.** The traceless part of $F_L/L$ has a subadditive norm with mean zero, so it tends to zero uniformly. Theorem 4(1) then holds for all three channels.
- **The channel projections depend continuously on $\omega$**, in measure in $E$. Then the two outer channels are treated like the middle one.

**This condition is not automatic.** [Channel swaps](channel-swaps.md) (#221) constructs small limit-periodic first-order systems with two channels of the same direction, purely absolutely continuous spectrum and bounded solutions at every phase, whose velocities do not converge at one phase. So averaging over the energy does not force continuity, not even on an interval. Whether this can happen for a scalar operator of order three is open.

## Check

[check_every_phase_odd.py](../spectral/checks/check_every_phase_odd.py): (1) for random subspaces in orders 3, 5, 7; Lemma 2 for a periodic example, where $T/\varepsilon$ at $\varepsilon=10^{-4}$, the spatial mean and the derivative of the Floquet exponent agree to five decimals; $V$ and $U$ approach each other linearly in $\varepsilon$ at eight phases (Theorem 1). No aperiodic minimal family was computed, and Theorem 4 has no numerical test.
