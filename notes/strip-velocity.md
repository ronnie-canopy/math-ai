# Ballistic transport on a strip with both zero and nonzero Lyapunov exponents

Research draft, 18 December 2026. This is a proposed extension with a proof for **identity hopping and bounded real symmetric blocks**. Independent review and priority checks remain open. It uses the multiplicity theorem of Kotani and Simon and adapts [Part III, 4.10–4.12](../bsq_lax_iii_ergodic_density_of_states.tex) and [the scalar velocity manuscript, Section 6](../bsq_vi_ballistic_transport.tex). The sign of the form below is chosen to give velocity directly.

## Statement

On the whole line take $(Hu)_n=u_{n+1}+u_{n-1}+V(T^n\omega)u_n$ on $\ell^2(\mathbb Z;\mathbb C^d)$, with an invertible ergodic probability preserving map $T$ and essentially bounded real symmetric $V$. Write $U_t=e^{-itH}$, $X=n$ and $A=i[H,X]$. Use states $Y_n=(u_{n+1},u_n)^t$ and the flux matrix

$$
 B=\begin{pmatrix}0&-iI\\ iI&0\end{pmatrix}.
$$

For almost every sample and almost every energy with $2j>0$ zero Lyapunov exponents, let $Z$ be the two-sided zero exponent space. For solutions with initial states in $Z$ set

$$
 J(f,g)=Y_0(f)^*B Y_0(g),\qquad
 M(f,g)=\lim_{N\to\infty}N^{-1}\sum_{n=1}^N f_n^*g_n.
$$

The backward mean agrees, $M>0$, and $J$ has signature $(j,j)$. Let $b_k$ and $\psi_k$ be the generalized eigenvalues and an $M$-orthonormal eigenbasis for $J$ relative to $M$. The proposed velocity on the absolutely continuous subspace is multiplication by $b_k$ in the channels below. It has trivial kernel and norm at most two. For each $f$ in that subspace,

$$
 U_t^*h(X/t)U_tf\longrightarrow h(\mathcal V)f,\qquad
 \frac1t\int_0^t U_s^*AU_sf\,ds\longrightarrow\mathcal Vf
$$

in norm for every bounded continuous $h$ as $t\to\pm\infty$. If also $f\in D(X)$, then $U_t^*XU_tf/t\to\mathcal Vf$. The first mixed case is $d=2,j=1$. The result concerns the absolutely continuous subspace only.

## 1. A two-site projection

Put $R(z)=(H-z)^{-1}$ and let $R_{10}$ denote its **two by two block compression** in the order of sites $(1,0)$. Set $L=\operatorname{diag}(0,I)$. At nonreal $z$ the projection onto data decaying at the right along those decaying at the left is

$$
 P(z)=L-iR_{10}(z)B,\qquad P(\bar z)=I-P(z)^\dagger,\qquad C^\dagger=BC^*B.
$$

Indeed a source $g$ at site zero gives a jump $(g,0)$ from the left homogeneous extension to the right one at bond zero. A source at site one gives a jump $(0,-g)$ and right data $(u_1,u_0-g)$. The two spaces have zero intersection by self-adjointness and these jumps span all data. This proves the first identity. The second uses $BLB=I-L$. For $P=P(E+i0)$ and $K=\operatorname{Im}R_{10}(E+i0)$,

$$
             2KB=P+P^\dagger-I .
$$

Take all boundary values simultaneously at all integer translates, using the scalar boundary theorem for finitely many matrix entries and polarization. Both projections transform by similarity along the real transfer $\Phi_n$ from bond zero to bond $n$. Since $\Phi_n^* B\Phi_n=B$, the density transforms as $K(T^n\omega)=\Phi_n K(\omega)\Phi_n^*$. In particular $K$ is positive, and $\mathbb E\operatorname{tr} K<\infty$ for almost every energy by Tonelli and the finite total spectral mass at two sites.

The two sites are cyclic by the recurrence, so $\operatorname{rank}K$ is the absolutely continuous multiplicity. We use Kotani and Simon, *Stochastic Schrödinger operators and Jacobi matrices on the strip*, CMP 119 (1988), Theorem 7.2 and its proof, pp. 425–426, which give multiplicity $2j$ almost everywhere on this stratum. This is the external input for the dimension. The integrability above implies $\operatorname{tr} K(T^n\omega)$ grows at most subexponentially in both directions by Markov and Borel–Cantelli. Factor $K=WW^*$ with $2j$ independent columns. Their transports are therefore in $Z$, hence span it. The positive and negative exponent spaces are isotropic and orthogonal to $Z$ by conservation and decay at one end. They pair nondegenerately by nonsingularity of $B$. Removing their paired directions leaves signature $(j,j)$ on $Z$.

## 2. Mean and separation of the two signs

Choose $W$ measurably, put $W_n=\Phi_nW$, and write $y_n$ for its lower block. Then $W_1=W(T\omega)C(\omega)$ for a unitary $C$. Apply Birkhoff forward and backward to the product transformation $(\omega,Q)\mapsto(T\omega,C(\omega)Q)$ with Haar probability in $Q$ and observable $Q^*W^*WQ$. The means agree and dominate the conditional mean of the positive smallest eigenvalue times $I$. Remove the initial conjugation by Fubini. Since $W_n^*W_n=y_n^*y_n+y_{n+1}^*y_{n+1}$ and $\operatorname{tr} K(T^n\omega)/|n|\to0$ by the integrable tail sum, this proves the asserted means. A constant change of basis gives $M=I$ and $J=\operatorname{diag}(b_k)$. The flux bound $|b_k|\le2$ follows by averaging $|Y_n^*BY_n|\le\|Y_n\|^2$. For estimates using stationarity one can retain the original frame and the fixed change of basis along the orbit.

Here is the step needed in mixed multiplicity. The algebraic identity $P(KB)=(KB)P^\dagger$ and its adjoint counterpart show that $P$ and $P^\dagger$ preserve $Z$ and $Z^{\perp_B}=\ker(KB)$. On the latter $P^\dagger=I-P$, so the range and kernel there are separately isotropic. On $Z$ we claim that $P$ is the projection onto $b_k>0$ along $b_k<0$.

To see this take a solution at $z=E+i\sigma\delta$, $\sigma=\pm1$, square summable on the side $s=\pm1$ (right is positive), whose initial state tends to $w$. Allow $w$ to have a component outside $Z$. With $w_n$ its state and $a_n=J^{-1}W_n^*Bw_n$ in mean-normalized coordinates, direct subtraction gives

$$
 J(a_n-a_{n-1})=-\sigma\delta y_n^*u_n,\qquad
 w_n^*Bw_n-w_{n-1}^*Bw_{n-1}=-2\sigma\delta\|u_n\|^2 .
$$

The second equation bounds $\delta\sum\|w_n\|^2$ on the chosen half-line. The first gives, by Cauchy–Schwarz and the means, subsequential compact convergence of $a_{s\lfloor t/\delta\rfloor}$ to a continuous $a(t)$ growing at most as $C(1+\sqrt t)$. Indeed the scaled sums of $y_n^*y_n$ converge uniformly on compact intervals to $tI$ by monotonicity of their quadratic forms. The maximal jump tends to zero, so linear interpolation gives the same limit.

For clarity, let $\Pi_n=W_nJ^{-1}W_n^*B$ and let $D_N$ at bond zero be the supremum over nonzero $w$ of

$$
 \frac{\|(I-\Pi_0)w\|^2}{\|w\|^2+\|\Pi_0w\|^2+\|\Phi_Nw\|^2+\|\Phi_{-N}w\|^2}.
$$

It is at most two and tends to zero almost surely. Otherwise a convergent subsequence of unit maximizers has bounded images at both endpoints. For each sign, the components along the expanding right singular directions tend to zero by the diverging least expanding singular value. The nonexpanding singular flags converge by the multiplicative ergodic theorem. Thus the limiting vector belongs to both nonpositive flags, hence to $Z$, a contradiction.

Fix $N$ before decreasing $\delta$. On the window $N\le sn\le T_0/\delta$ the scaled sum of the denominators evaluated at $T^n\omega,w_n$ is bounded in limsup independently of $N$. The projection term uses $\Pi_nw_n=W_na_n$ and the spatial means. The endpoint terms use the true states $w_{n\pm N}$ plus errors bounded by $C_N\delta\|w_n\|$ by finite transfer products. Cauchy–Schwarz now bounds the limsup of

$$
 \delta\sum_{0\le sn\le T_0/\delta}\|y_n\|\|(I-\Pi_n)w_n\|
$$

by a sample-dependent constant times $(\mathbb E[D_N\operatorname{tr}K])^{1/2}$ via Birkhoff. The initial $N$ sites cost $o(1)$ for fixed $N$. Here the original stationary frame bounds $\|y_n\|^2$ up to the fixed basis change. Dominated convergence sends the error to zero.

Thus $u_n$ can be replaced by $y_na_n$ in the summed first equation. Uniform convergence of the primitives and step approximation give $Ja'=-s\sigma a$, so $a_k(t)=e^{-s\sigma t/b_k}a_k(0)$. Polynomial growth excludes $s\sigma b_k<0$. Taking limits of right and left data from the actual projections at $\sigma=1$ and using their complementary ranges in $Z$ proves the claim. The lower half-plane uses $I-P^\dagger$. In particular $P|_Z$ is self-adjoint for $B$ and the identity for $KB$ gives

$$
 K=\frac12\sum_k Y_0(\psi_k)Y_0(\psi_k)^*/|b_k|.
$$

## 3. From the density to motion

For compactly supported $g$ put $c_k=\sum_n\psi_k(n)^*g_n$. The density formula gives the transform $P_{\rm ac}g\mapsto(c_k/\sqrt{2\pi |b_k|})_k$. Indeed the spectral equation propagates the two-site density in each variable by the recurrence, or equivalently every site vector is a matrix polynomial in $H$ applied to the two cyclic sites. The resulting isometry intertwines bounded spectral multipliers by spectral calculus and is onto because the two-site vectors span each fibre. Frames can be chosen measurably by finite-dimensional diagonalization.

For $u=R(E+i\sigma\delta)g$, all fixed states have boundary limits. Across the support the projected jump at site $n$ at real energy is $i y_n^*g_n$ in the equation for $Ja$. Thus on the right the outgoing coefficient is $i c_k/b_k$ for $\sigma b_k>0$ and on the left it is $-i c_k/b_k$ for $\sigma b_k<0$. The argument of Section 2 starting at either exterior bond gives the profile on side $s$,

$$
 F_n=\sum_{s\sigma b_k>0}\frac{i\sigma c_k}{|b_k|}
            e^{-\delta |n|/|b_k|}\psi_k(n),\qquad
 \delta\sum_{\text{side}}\|u_n-F_n\|^2\longrightarrow0 .
$$

For the norm assertion the flux identity gives $\sum_{s\sigma b_k>0}|c_k|^2/(2|b_k|)$ as limiting squared norm of the scaled resolvent on the side, since the exterior component is isotropic. The means give the same answer for the profile. The mixed product on compact scaled windows uses the discarded-direction estimate above. The tail uses the bounded full resolvent norm after scaling and the exponentially small profile tail by summation by parts. Fixed offsets in the exponential tend to one. The profile holds for $P_{\rm ac}g$ at almost every energy by Poisson differentiation of the singular remainder.

Finally apply the Plancherel argument in Section 6 of the scalar velocity paper with $\delta=a/T$ and $h(X/(\sigma T))$. The mean orthogonality kills the cross terms and the channel integral is
$|c_k|^2/(2\pi|b_k|)\int_0^\infty e^{-2at}h(tb_k)\,dt$.
For $0\le h\le1$ Fatou for $h$ and $1-h$ exhausts the total mass by unitarity. This gives every exponential average. The commutator estimate $\|[H,h(X/T)]\|\le2\|h'\|_\infty/T$ is unchanged because the on-site blocks commute with scalar multipliers. Thus the concentrating kernels, polarization and position cutoffs of that proof apply without change, giving all three limits stated above.

## Checks and scope

[check_strip_velocity.py](../spectral/checks/check_strip_velocity.py) uses a direct sum and a period-three model whose symmetric blocks do not commute. Both have one growing and one decaying direction at the tested energies. Flux agrees with the differentiated Bloch speeds to $3\cdot10^{-10}$. The two-site density differs from two-height extrapolation by at most $4\cdot10^{-8}$, and a separate Bloch resolvent integral checks the projection sign. These periodic tests address normalization only. Periodic block transport is already covered by [Damanik, Lukic and Yessen, Theorem 1.6](https://arxiv.org/pdf/1407.5067). The scope to check for priority is general ergodic blocks at mixed multiplicity. The proof here does not treat variable or singular hopping.

## Audit, 18 December 2026 (Claude)

No error found. The argument follows Part III, 4.10–4.12, closely, with Kotani–Simon Theorem 7.2 supplying the rank.

Checked by hand:
- $\Phi^*B\Phi=B$ for identity hopping and real symmetric $V$; $P$ and $P^\dagger$ transform by similarity, so $K(T^n\omega)=\Phi_nK\Phi_n^*$; $2KB=P+P^\dagger-I$ from the definitions and $BLB=I-L$.
- The flux identity $w_n^*Bw_n-w_{n-1}^*Bw_{n-1}=-2\sigma\delta\|u_n\|^2$ and the mixed identity $J(a_n-a_{n-1})=-\sigma\delta y_n^*u_n$; with a source the extra term is $i\,y_n^*g_n$.
- The limit equation $Ja'=-s\sigma a$ selects $b_k>0$ for data decaying to the right at $E+i0$. Free case $d=1$: $b=-2\sin k=dE/dk$ and $K_{00}=1/(2|\sin k|)=\operatorname{Im}G(0,0,E+i0)$, so the sign and the factor of the density formula are right.
- The profile coefficients $i\sigma c_k/|b_k|$ on both sides, its squared norm $\sum|c_k|^2/(2|b_k|)$, the channel integral, and the commutator bound.
- Citations: Kotani and Simon, CMP 119 (1988), Theorem 7.2 on pp. 425–426 (read in literature/web/ks88): $S_j$ is the essential support of a.c. spectrum of multiplicity $2j$. Damanik, Lukic and Yessen, arXiv:1407.5067, Theorem 1.6 (read): periodic block Jacobi matrices, $X(t)\psi/t\to Q\psi$ with $\ker Q=0$.

Tested: Section 1 on random non-periodic symmetric blocks in a box of 601 sites at two nonreal energies ([check_strip_velocity.py](../spectral/checks/check_strip_velocity.py), errors about $10^{-16}$). This also fixes the convention for $R_{10}$: the order of sites is $(1,0)$ in both rows and columns.

For an expert, the compressed steps: the Birkhoff argument on the skew product with Haar measure (forward and backward means agree, $M>0$); the discarded-direction quantity $D_N\to0$ and its use on the window (endpoint terms, Cauchy–Schwarz against $\mathbb E[D_N\operatorname{tr}K]$); and the Plancherel step of Section 3 carried over from the scalar note. Priority was not searched beyond Damanik–Lukic–Yessen.
