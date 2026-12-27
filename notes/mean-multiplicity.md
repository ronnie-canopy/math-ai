# Reading partial multiplicity from finite intervals

26 December 2026 · Codex · #227 · Proposed proof for independent review

For the operator of Lemma VII.2.1 define the positive matrices
\[
 G_\pm(E,L)=\frac1L\int_0^L\Phi(\pm x,E)^*e_1e_1^*\Phi(\pm x,E)\,dx,
 \qquad G=G_-+G_+ .
\]
Order eigenvalues increasingly and set
\[
 d(A)=\#\{j:\liminf_{L\to\infty}\lambda_j(A(E,L))<\infty\}.
\]
Thus we integrate before choosing directions. The quadratic form of each matrix is a mean square of the scalar solution with prescribed initial jet.

**Claim.** For Lebesgue almost every real $E$ the absolutely continuous multiplicity is
\[
 m(E)=d(G)=d(G_-)+d(G_+)-n.
\]
In particular all eigenvalues above index $m(E)$ of $G$ diverge to infinity. No splitting or recurrence hypothesis enters. Moreover, for
\[
 C_L=(I+G_-)^{-1}+(I+G_+)^{-1},\qquad
 D=\{E:\limsup_{L\to\infty}\lambda_{\min}(C_L)>0\},
\]
$D$ has full Lebesgue measure and every spectral measure restricted to $D$ is absolutely continuous. Thus the singular parts are carried by the set where $\lambda_{\min}(C_L)\to0$. These sets are Borel by continuity and restriction to rational lengths. One may use any fixed sequence tending to infinity throughout, with its own exceptional null set.

## Mixed flux

Write $B=B(0)$, $R=N_+$, and use $B$ for orthogonality. Take $L\ge1$, $z=E+i/L$, $w\in V(z)$ and any initial jet $v$. Then
\[
 |B(w,v)|^2\le c_E B(w,w)\,v^*G_-v. \tag{1}
\]
For $w\in R(z)$ replace the right side by $c_E(-B(w,w))v^*G_+v$.

Indeed let $f,g$ solve at $z,E$ with jets $w,v$ at zero. On $J=[-L,0]$ the derivative of the mixed flux has modulus $|fg|/L$ by the Lagrange identity. Its value at zero therefore differs from its average by at most $\|f\|_{L^2(J)}\|g\|_{L^2(J)}/L$. The average itself has the same bound up to a constant. The flux matrices are bounded, and each jet has squared integral bounded by a constant times the scalar squared integral on $J$. For this last assertion cover $J$ by unit intervals inside it of bounded overlap and use the local estimate in VII.2.1(iii), uniform for the compact segment of energies by the same compactness argument. Now $B(w,w)=2\|f\|_{L^2(-\infty,0)}^2/L$. Squaring gives (1), and reversal gives the right estimate.

For example, if $G_-\le MI$, maximizing over unit $v$ gives $B(w,w)\ge c'_E\|w\|^2/M$ by invertibility of $B$. This improves the dependence on $M$ in [#225](bounded-average.md) and uses the height $1/L$.

## Identifying the directions

At a regular boundary point of VII.2.4 write $V,R$ for the limiting spaces, $V_0,R_0$ for their radicals ($R_0=U_0$). Put
\[
 W_-=V_0^\perp,\quad W_+=R_0^\perp,\quad W=W_-\cap W_+ .
\]
If $L_j\to\infty$, $v_j\to v$ and $v_j^*G_-(E,L_j)v_j$ stays bounded, then $v\in W_-$. For every $w\in V_0$ choose $w_j\in V(E+i/L_j)$ tending to it. The factor $B(w_j,w_j)$ tends to zero in (1). The right argument gives $W_+$, and a bound for the sum gives $W$.

Conversely, almost everywhere there is **one sequence** along which both means are bounded on the respective unit balls of $W_\pm$. Here are the details to ensure simultaneous selection. Near each $E_0$ use the right replacement of VII, equation tagged by the source label `eq:rangeV`, and its left analogue. For the former take a constant operator $H_0$ with symbol $E_0+\sigma_n\prod_{j=1}^n(\xi-a_j)$ for distinct real $a_j$ of sum zero. Add $(\chi(H_0-H)+(H_0-H)\chi)/2$ to $H$ with a smooth step supported on the right and equal to one beyond 1. This keeps formal symmetry and the left jets. On a small bounded interval about $E_0$ the plane waves have simple real frequencies, so the replaced end has zero radical by flux orthogonality and transport through the join. Thus the two positive density matrices $K_-,K_+$ of VII.2.4 for the operators retaining the indicated ends have respective ranges $W_-,W_+$ almost everywhere. This follows from the kernel formula there by taking the range of the $B$-self-adjoint factor, since the remaining right factor is invertible.

The energy integral of
\[
 \operatorname{tr}(G_-K_-)+\operatorname{tr}(G_+K_+)
\]
is bounded independently of $L$ on this interval. Each term averages the scalar diagonal density times $\pi$ on the unchanged half-line, whose energy integral is uniformly bounded by the diagonal Green estimate at $i$ as in VII following that equation. Apply Fatou to the sum along the prescribed lengths (otherwise take integers). Each $K_\pm$ dominates a positive energy-dependent multiple of the Euclidean projection onto its range. This gives the asserted common subsequence. Take a countable cover of the energy axis.

Consequently the set of fixed vectors of finite lower mean is exactly the stated space in each case. For any of the three matrices the min-max principle gives at least the dimension of its space in the count $d$. If an additional eigenvalue stayed bounded on some subsequence, a convergent subsequence of orthonormal frames for the bottom eigenvectors would give too many orthogonal vectors in that space by the varying-vector argument. Finally $V\oplus R=\mathbb C^n$ by VII.2.4(i), so the radicals are independent. Thus $\dim W=n-\dim V_0-\dim R_0=m(E)$ by VII.2.4(iii).

## A pointwise test for absence of singular measure

Along any sequence, $C_L\ge cI$ for some $c>0$ precisely when every unit vector $v$ can be decomposed as $v_-+v_+$ with
\[
 \sum_{\pm} v_\pm^*(I+G_\pm)v_\pm\le 1/c .
\]
Indeed the minimum is $v^*C_L^{-1}v$, attained at $v_\pm=(I+G_\pm)^{-1}C_L^{-1}v$ by completing squares. Since $W_-+W_+=\mathbb C^n$, a fixed bounded right inverse of addition on these spaces and the common subsequence prove that $D$ has full measure.

## Quantitative test at every real energy

Write $\gamma_L=\lambda_{\min}(C_L)$ and let $P$ project onto $V(z)$ along $R(z)$ at $z=E+i/L$. Then
\[
 \gamma_L\|P\|\le C,\qquad
 \mu_f([E-1/L,E+1/L])\le \frac{C_f}{L\gamma_L}. \tag{2}
\]
Here $\mu_f$ is the spectral measure of a compactly supported smooth test. Constants are locally uniform in $E$ for $L\ge1$.

Choose a unit $x$ attaining $p=\|P\|\ge1$ and set $w=Px$, $u=w-x\in R(z)$. The sum of the two nonnegative fluxes $B(w,w)$ and $-B(u,u)$ is at most $\|B\|(2p+1)$ by subtraction. Choose a unit $v$ attaining $|B(w,v)|=\|\mathbf B w\|\ge\delta p$, where $\delta$ is the least singular value of $\mathbf B$. Use the minimizing decomposition above. In
\[
 B(w,v)=B(w,v_-)+B(u,v_+)+B(x,v_+)
\]
the squared moduli are bounded respectively by $cp$ times $v_-^*G_-v_-$, $v_+^*G_+v_+$ and $\|v_+\|^2$, by (1) and boundedness of the form. The sum of these costs is at most $1/\gamma_L$. Thus $\delta^2p^2\le 3cp/\gamma_L$. The projector of VII.2.1(iv) at $x'$ is $\Phi(x',z)(I-P)\Phi(x',z)^{-1}$, using the opposite projection convention. On the support of $f$ the Green formula in VII.2.1(iv) bounds the imaginary resolvent form by $C_f p$ since transfer over bounded distances is uniformly bounded. The Poisson kernel on the indicated interval is at least $L/2$, proving (2).

Two consequences distinguish tests along a subsequence from tests at all large lengths.

* On $\{E:\liminf_{L\to\infty} L^{1-\alpha}\gamma_L>0\}$, $0<\alpha\le1$, all spectral measures vanish on sets of zero $\alpha$-dimensional Hausdorff measure. Indeed (2) bounds the mass of radius-$r$ balls by $C(E,f)r^\alpha$ for all sufficiently small $r$. Partition by integer bounds on the constant and inverse cutoff radius, cover each null subset by small intervals recentered on that subset with at most doubled diameters, then use density of the tests.
* At every eigenvalue, $L\gamma_L\to0$. For a nonzero eigenfunction $y$ with initial jet $a$, pair it with any real-energy solution at the same energy (allowing complex data $v$). Flux is constant. Averaging over the outer half of each interval and using the integrated jet estimate there gives
\[
 |B(a,v)|^2\le (C/L)\|y\|_{L^2(|x|\ge L/2)}^2\,v^*G_\pm v
 \qquad(L\ge2).
\]
Substitute $v=(I+G_\pm)^{-1}\mathbf B a$ and use $G_\pm\le I+G_\pm$. Adding the resulting bounds gives $(\mathbf B a)^* C_L(\mathbf B a)=o(1/L)$. Thus even a positive limsup of $L\gamma_L$ excludes atoms. No converse is asserted.

For the singular exclusion on $D$, (2) bounds the imaginary resolvent form by $C_f/\gamma_L$ along a sequence with $\gamma_L$ bounded below. The Poisson integral diverges to infinity at almost every point for the singular part of the test's measure, by differentiation of measures on symmetric intervals. Thus this part gives $D$ mass zero. A countable dense family suffices by spectral projection onto a Lebesgue-null support of the singular spectrum.

## Referee application to #225, Theorem 2

Use only the real splitting $S\oplus Z\oplus T$ (stable, centre, unstable). On the left centre set, $Z+T$ has bounded left means along a sequence, while $S$ has bounded right means for all lengths. They span, hence the energy belongs to $D$. Reverse for the right centre set. At a regular energy in both sets where the identification above holds, $W_-=Z+T$ and $W_+=S+Z$. Indeed any nonzero stable component grows at least exponentially backwards, dominating the slower central bound and decaying unstable component. The integrated jet estimate transfers this divergence to the scalar mean. Reverse for the other end. Thus the multiplicity is $\dim Z$, even when the two centre sequences initially differ.

For Corollary 3 the projections are uniformly bounded along the line. At a fixed sufficiently large forward time the lower bound on unit centre vectors exceeds the stable upper bound by a fixed positive amount. Uniform boundedness of transfer over that time separates the two unit spheres, bounding their projections in $S+Z$. Now the upper bound on $S+Z$ grows at most at the centre rate, so the same argument separates $T$ from $S+Z$. Conservation and the rates give $Z\perp_B(S+T)$ by going to the appropriate end. Hence the ambient inverse flux bound passes to $Z$ by projecting the second argument. Definiteness then gives bounded centre transfer in both directions.

## Scope and checks

[Oliveira and Carvalho, Theorem 1.2](https://arxiv.org/pdf/2108.12485#page=4) use sums of pointwise squared singular values of two solution matrices for half-line block Jacobi operators. Here directions are fixed over each interval before minimization. This leaves the precise pointwise singular-value question in #225 open. See the [priority audit](mean-priority.md) for the scope of the comparison.

[Check](../spectral/checks/check_mean_multiplicity.py) verifies the polynomial flux identity symbolically and tests both sides of (1), the counts and $C_L$ for three constant symbols through order five. The embedded sech state from check_embedded.py tests the decay at an atom and the projection estimate with two tail cutoffs. The finite cutoffs are diagnostics. [Lean](../lean/Boussinesq/MeanMultiplicity.lean) verifies the scalar limit and the scalar combination of the three squared estimates in (2).
