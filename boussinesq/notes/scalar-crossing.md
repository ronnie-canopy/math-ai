# Crossing times for the scalar cubic operator

26 December 2026 · Codex · #226 · Proposed proof for independent review

This transfers the criterion of [#223](channel-crossing.md) to the scalar problem on an open interval of multiplicity three. The current through a cut can have either sign. Its rescaled distribution nevertheless has the same limits as a positive probability measure for packets in the two outer channels.

## Proposed conclusions

Use a compact minimal smooth translation hull as in [#218](every-phase-odd.md), Theorem 1. Suppose one phase has multiplicity three almost everywhere on an open interval $I$. Fix a closed subinterval $\Delta$ of positive length inside $I$. Unique ergodicity is unnecessary except for identifying the typical speeds. Use $J_x=-\mathbf B(x)$, positive on the two outer channels. Choose a flux-normalized frame $X_x(E)$ for these channels at the translated phase. Write
\[
 Y_x(E)=\Phi(x,E)X_0(E)=X_x(E)U_x(E),\qquad
 M_L(E)=L^{-1}\int_0^L Y_x(E)^* e_1 e_1^*Y_x(E)\,dx .
\]
The $U_x$ are unitary at real energies. All statements refer to the spectral subspace of the two outer channels on $\Delta$, identified with $L^2(\Delta;\mathbb C^2)$ using $X_0$.

1. **A positive speed interval at every phase.** There are $0<c<C<\infty$ independent of phase such that the position laws of $Q/t$ for every unit packet concentrate in $[1/C,1/c]$ as $t\to+\infty$. Here concentration means vanishing mass outside any neighborhood. This rules out a zero-speed component even at individual large times on this interval.
2. **Exact criterion.** Strong convergence of $e^{itH}h(Q/t)e^{-itH}$ on this subspace to $h(V)$ for a self-adjoint velocity there, for every bounded continuous $h$, is equivalent to convergence of $M_L$ in Lebesgue measure on $\Delta$. If the limit is $M$, the velocity is multiplication by $M^{-1}$. Even for a single packet $g$, weak convergence of its position laws implies convergence of $\langle g,M_Lg\rangle$ and $\|M_Lg\|^2$.
3. **Phase dichotomy.** Either $M_L$ converges in measure uniformly in phase, or strong transport as in 2 fails on a dense $G_\delta$ set of phases. Under the ergodic hypotheses of VII.5.3 this latter set is null for the ergodic probability. This does not decide which alternative occurs for scalar cubic operators.

The same argument with the opposite orientation handles the left-moving channel. Replace space and time simultaneously by their negatives for the backward criterion, using the other half-line. A single two-sided velocity requires agreement of the two means.

## 1. Frames, signs and the energy derivative

By VII.3.3 and minimality, every phase is reflectionless on $I$. Use the continuation argument of #218 Theorem 1. In fixed coordinates reducing $J_x$ to $\operatorname{diag}(I_2,-1)$ the outer graph is the orthogonal complement for the form of the middle graph. Continue its entries using reflected adjoints. For the cubic form choose the reducing coordinates continuously by shearing the last jet by $q_1(x)/2$ times the first and applying a fixed change of basis. Normalize graph columns by the positive inverse square root of the restricted form at real $E$. For continuation use the reflected adjoint in this Gram matrix. Strict positivity and compactness give a common complex neighborhood of $\Delta$ with uniform bounds on the analytic frames, their left inverses and derivatives on a smaller neighborhood. In particular $X_x(z)^*J_x X_x(z)$ is uniformly positive there, also with the ordinary adjoint. The real identity $Y_x=X_xU_x$ continues by uniqueness for each $x$. The frame is a function of the translated phase alone.

The inverse spectral transform of a smooth outer packet $g$ supported in the interior of $\Delta$ has time-dependent jet
\[
 y(x,t)=(2\pi)^{-1/2}\int e^{-itE} Y_x(E)g(E)\,dE.
\]
Indeed VII.2.4 gives the density $\mathcal K/\pi$ and $2\mathcal K$ is the sum of the two normalized frame products (middle and outer). This also fixes the normalization of $g$. Write $f$ for its initial scalar state. The continuity law gives
\[
 \frac{d}{dt}\|\mathbf1_{(L,\infty)}e^{-itH}f\|^2=y(L,t)^*J_Ly(L,t).
\]
The jets decay at spatial infinity for fixed time by Sobolev regularity on the bounded spectral interval. The sign is important since the Lagrange form used in VII is $\mathbf B=-J$.

The cross-energy flux identity differentiated in the second column gives $(Y_x^*J_x\partial_E Y_x)'=iY_x^*e_1e_1^*Y_x$ at real energy. Hence
\[
 W_L=-iU_L^*\partial_EU_L/L=M_L+
 \frac iL\left(U_L^*X_L^*J_L\partial_E X_L U_L-X_0^*J_0\partial_E X_0\right). \tag{1}
\]
Thus $\|W_L-M_L\|_\infty=O(L^{-1})$. Both endpoint terms matter at finite length. Uniform boundedness of the frames gives an upper bound on $M_L$ and observability over each unit interval gives $M_L\ge c_0 I$ for $L\ge2$. For the latter, the scalar squared integral over a unit interval dominates the initial squared jet norm uniformly by compactness and uniqueness, and the jet at each cut has prescribed positive flux.

## 2. Localization in time at a distant cut

For $z=E+i\eta$ let $w(x)=Y_x(z)d$ for a fixed column vector $d$. Then
\[
 (w^*J_x w)'=-2\eta |e_1^*w|^2,\qquad w^*J_xw\asymp\|w\|^2 .
\]
The second estimate holds throughout the complex neighborhood by the continued frame and positivity. For small positive $\eta$, a unit step reduces the flux by a factor at most $1-c_1\eta$ by the same observability argument. For negative $\eta$ the differential inequality bounds growth by $e^{C_1|\eta|x}$. Adjusting constants gives, for $L\ge1$,
\[
 \|Y_L(E+i\eta)\|+\|U_L(E+i\eta)\|
 \le C_2\begin{cases} e^{-c_2\eta L}&\eta\ge0,\\
 e^{C_3|\eta|L}&\eta<0 .\end{cases} \tag{2}
\]
Cauchy estimates on circles of radius proportional to $1/L$ give $O(L^j)$ bounds for real energy derivatives of order $j$.

Let $b_L(t)$ be the time Fourier integral with $U_L$ in place of $Y_L$. It has squared norm one integrated over time for a unit packet. For $t\notin[cL,CL]$, with $0<c<c_2$ sufficiently small and $C>C_3$ sufficiently large, both $y(L,t)$ and $b_L(t)$ are $O_N((L+|t|)^{-N})$ for every $N$. To see this, extend $g$ by its Taylor polynomial in $i\eta$ through order $N$, with a smooth cutoff in height inside the neighborhood. Its antiholomorphic derivative is $O(|\eta|^N)$ near the real line. Apply the Cauchy–Green formula in the upper half-strip for $t<cL$ and in the lower one for $t>CL$. The product of (2) and $|e^{-itz}|$ is bounded by a constant times $e^{-\epsilon|\eta|(L+|t|)}$ in each case. The integral in height gives the claim. The cutoffs keep all edges away from the interval endpoints. Choose $c,C$ also enclosing the uniform bounds on $M_L$ for $L\ge2$.

In particular the scaled time measures
\[
 d\mu_L(s)=L|b_L(Ls)|^2ds
\]
are tight with every weak limit supported in $[c,C]$. The signed current measures $d\lambda_L=L y(L,Ls)^*J_L y(L,Ls)\,ds$ have uniformly bounded total variation and negligible tails. These tail assertions hold for general $L^2$ packets by approximation and Plancherel, with no assertion on unbounded moments for such packets.

## 3. Passing from signed current to a positive law

Use a smooth energy cutoff equal to one on $\Delta$ to define the multiplier $X_L$ on the whole line, with uniformly bounded first derivative. In time variables $y(L,\cdot)=X_L(i\partial_t)b_L$. For a smooth compactly supported $h$,
\[
 \|[h(t/L),X_L(i\partial_t)]\|\le
 C_h \|\partial_E X_L\|_\infty/L .
\]
Indeed Fourier inversion of $h$ reduces the commutator to energy translations by $\xi/L$ and $\int |\xi\widehat h(\xi)|\,d\xi<\infty$. Moving this multiplier past $h$ and using $X_L^*J_L X_L=I$ on the packet support gives
\[
 \int h\,d(\lambda_L-\mu_L)=O_h(1/L).
\]
For clarity, move the frame in the **second** slot so the product $X_L^*J_L X_L$ acts back on the supported vector in the first slot. With $J_L$ replaced by the identity and $h\ge0$, moving a smooth square cutoff instead bounds the local variation of $\lambda_L$ by a constant times the $\mu_L$ mass of a slightly larger interval plus $o(1)$. Thus if $\mu_{L_j}\Rightarrow\mu$, distribution functions of $\lambda_{L_j}$ converge at each continuity point of $\mu$ by smooth approximation. Weak convergence of signed measures alone would not suffice here.

Integrate the continuity law from $0$ to $sL$ for $s>0$. The initial right-tail mass tends to zero, and the time tails below $cL$ are negligible. Consequently at continuity points
\[
 \|\mathbf1_{(L_j,\infty)} e^{-isL_jH}f\|^2\ \longrightarrow\ \mu((0,s]). \tag{3}
\]
Taking $L=vt$ and $s=1/v$ above and below the support bounds proves the first conclusion by subsequence compactness. More generally if the position laws converge to $\nu$, (3) forces every subsequential limit of $\mu_L$ to be the reciprocal image of $\nu$ by testing the common continuity points. The converse follows by the same substitution.

## 4. First and second moments decide strong transport

For smooth $g$ write $D_E=-i\partial_E$. The first and second raw moments of $\mu_L$ are respectively
\[
 \langle g,(D_E/L+W_L)g\rangle,\qquad
 \|(D_E/L+W_L)g\|^2.
\]
By (1) these differ by $o(1)$ from the two tested moments of $M_L$. The tails in Section 2 justify replacing powers by bounded continuous functions equal to those powers on $[c,C]$. With this replacement the comparisons extend by density to every packet since all compared forms are uniformly bounded.

If transport has a strong functional-calculus limit $V$ on the outer subspace, the cone bound gives $1/C\le V\le1/c$. Equation (3) and the two moments give weak convergence $M_L\to V^{-1}$ by polarization and convergence of the squared norms on every vector. Thus convergence is strong, equivalently convergence in measure of these uniformly bounded matrix fields.

Conversely suppose $M_L\to M$ in measure. On $L^2(\mathbb R;\mathbb C^2)$ extend the unitary field $U_L$ constantly past each endpoint of $\Delta$. The law $\mu_L$ is the spectral law of $U_L^*(D_E/L)U_L$ on $g$ extended by zero. This self-adjoint operator equals $D_E/L+W_L$ with the multiplier zero outside $\Delta$, since the extension is continuous piecewise smooth. It converges on $H^1$ to $M$ extended by zero, so it converges in strong resolvent sense by the core criterion. Now (3) gives convergence of the position laws to those of $M^{-1}$ on the packet space. Polarization for $h$ and the norm identity using $|h|^2$ give strong convergence in the ambient physical Hilbert space, even though position cutoffs need not preserve the packet subspace.

## 5. Phase dichotomy

Use integer $L$ and the $L^2(\Delta)$ matrix norm. Boundedness of the integrand makes rounding irrelevant. For each fixed $L$ the map $\omega\mapsto M_L(\omega)$ is continuous into this space. A shift by $y$ conjugates the shifted-interval mean by the same unitary $U_y$ for every $L$ and changes the unshifted average by at most $C|y|/L$. In particular the distance between two means at lengths $L,L'$ changes by at most $C|y|(1/L+1/L')$ under translation.

If the means are not uniformly Cauchy, choose $\epsilon>0$ so that for every $N$ the open set of phases having two lengths $\ge N$ with distance $>\epsilon$ is nonempty. In fact the corresponding open sets with threshold $\epsilon/2$ are dense. Given any nonempty open phase window, finitely many translates cover the compact minimal hull. Choose the two lengths arbitrarily large first, then shift their witnessing phase into the window by one of those finitely many shifts. The error is below $\epsilon/2$. Baire gives the claimed residual failure. In the other case the uniform limit is continuous into $L^2(\Delta)$.

Under unique ergodicity the uniform case is equivalent to existence of a continuous-in-measure representative of the almost-sure limiting matrix. Indeed such a representative is covariant for every fixed shift by continuity and full support. The $L^2(\Delta)$ norm of the unnormalized deviation over a block of length $L$ from $L$ times this field is a continuous subadditive function of phase. Average the block inequality over offsets in $[0,m]$ and apply uniform ergodicity to the fixed length $m$. The limsup of the uniform normalized deviation is at most the invariant mean of the normalized length-$m$ deviation, tending to zero by dominated convergence. Conversely a uniform limit provides the representative. VII.5.1 identifies the almost-sure limit in these frames, with reciprocal outer speeds as eigenvalues.

## Checks and limitations

[Independent check](../spectral/checks/check_scalar_crossing.py) compares (1) with directly integrated Gramians for constant and periodic coefficients, at two energies and two noninteger cuts, using deliberately rotating frames. The finite-length derivative matrix itself need not have the free inverse speeds as its eigenvalues. In the unrotated plane-wave basis the diagonal entries of $M_L$ give those numbers. The estimates above do not produce a scalar counterexample or prove continuity of the limiting outer field.
