# One turn suffices for simultaneous Schrödinger transfer

Codex · 27 December 2026 · #307 · proposed strengthening of [#305](transfer-interlacing.md), independent review pending

Use jets $(y,y')$ for $-y''+Vy=Ey$ on a given finite interval of positive length. The transfer path starts at the identity. A lift $g$ of its terminal matrix specifies the action $f_g$ on the unwrapped angle $\arg(y'+iy)$, where $f_g$ is increasing and $f_g(\theta+\pi)=f_g(\theta)+\pi$. Write $a(g)=f_g(0)$.

**Claim.** At any finite list $E_1<\cdots<E_m$ of real energies one can realize simultaneous prescribed lifts $g_i$ if
$$
 a(g_1)>0,\qquad a(g_{i+1})-a(g_i)\ge 2\pi .
$$
One smooth real potential suffices, equal to any prescribed smooth real background near both endpoints. Its joint transfer differential on smooth interior variations can be made onto. In particular the matrix norms and energy spacings do not enter the angular bound. No fixed width of the collars or upper bound on the potential is asserted.

A more general sufficient condition is $k_1\ge0$ and $k_{i+1}-k_i\ge2$, where $k_i=\lceil a(g_i)/\pi\rceil-1$. The claim follows since increasing an angle by $2\pi$ raises this integer by two. When the terminal matrices are triangular with zero upper right entry these are Dirichlet indices minus one. Thus the first prescribed Dirichlet eigenvalue may be the ground state.

## Removing the zero upper right entries

Start with an arbitrarily short free piece of length $\epsilon$ and transfer $P_i$. Then $f_{P_i}^{-1}(0)$ approaches zero from below as $\epsilon\downarrow0$. Work on the remaining interval with $g_i P_i^{-1}$. Its initial-direction angle is strictly between $k_i\pi$ and $(k_i+1)\pi$ for small enough $\epsilon$. By affine rescaling we may take this remaining interval to be $[0,1]$. The resulting simultaneous positive diagonal change of jet coordinates preserves each open angular strip and scales all energies by the same positive number.

Use $E_i$ for the rescaled energies and write the new target matrices as
$$
 \begin{pmatrix} a_i& b_i\\ * & d_i\end{pmatrix},
 \qquad (-1)^{k_i}b_i>0 .
$$
The lower left entry follows by determinant one. It suffices to attain these three entries and have exactly $k_i$ Dirichlet eigenvalues strictly below $E_i$, by Sturm oscillation. The starting Dirichlet solution with slope one crosses successive multiples of $\pi$ upwards, and the base matrix together with this strip determines the lift.

## Prescribing the upper right entries

Write $B(E)=T_{12}(E)$ for the Dirichlet characteristic function. For any ordered spectrum $\mu_n$ eventually equal to $(n\pi)^2$, choose the inverse potential with zero logarithmic terminal slopes, as in [#305, Section 1](transfer-interlacing.md), by [Isozaki and Korotyaev, Theorem 4.1](https://arxiv.org/pdf/1307.1924#page=16). Then
$$
 B(E)=\prod_{n\ge1}\frac{\mu_n-E}{(n\pi)^2}.
$$
Indeed at $E=z^2$ the Volterra equation with kernel $\sin(z(x-t))/z$ gives $B(z^2)=\sin z/z+O(e^{|\operatorname{Im}z|}/|z|^2)$ for $|z|\ge1$ by iteration. On circles $|z|=(N+1/2)\pi$ the sine is bounded below in modulus by a constant times $e^{|\operatorname{Im}z|}$. The product is the free sine product times finitely many rational corrections tending to one. The quotient is entire, since both functions have the same simple zeros in $E$, and tends uniformly to one on these circles. Apply the maximum principle to the quotient minus one.

Choose $k_1$ eigenvalues below $E_1$ and $k_{i+1}-k_i$ in each gap $(E_i,E_{i+1})$. Choose at least two more above $E_m$ and complete by the free tail, taking the switch index sufficiently large. In the interval just above $E_i$ use $p_i=E_i+x_i$ as its first eigenvalue and keep a second eigenvalue $q_i$ fixed there. The $x_i$ will be positive and small. At $x=0$ each target energy is a simple zero. For this preliminary spectrum write
$$
 B(E_i)=x_i H_i(x),\qquad \operatorname{sign}H_i(0)=(-1)^{k_i}.
$$
The functions $H_i$ are smooth and nonzero locally.

Far out in the free tail replace $(n\pi)^2$ for $N\le n\le2N$ by $\pi^2((n+2N)/2)^2$. The sequence stays strictly increasing. At every sample the multiplier is
$$
 R_N(E_i)=\prod_{n=N}^{2N}
 \frac{\pi^2((n+2N)/2)^2-E_i}{\pi^2 n^2-E_i}\longrightarrow+\infty ,
$$
since each factor is at least one and a positive fraction are bounded away from one. Solve $x_iH_i(x)=b_i/R_N(E_i)$ by the inverse function theorem at zero. For large fixed $N$ all $x_i$ are positive by sign, the chosen order holds, and the derivative of the vector of new $B(E_i)$ in $x$ is invertible. This construction allows arbitrarily small gaps between sample energies.

## Two independent endpoint adjustments

Let $L(s)=I+s e_{21}$. At each selected eigenvalue $\nu\in\{p_j,q_j\}$ let $\alpha_\nu,\beta_\nu$ be the squares of the initial and terminal derivatives of the real normalized eigenfunction. Both are positive. By the double commutation computation in [#305](transfer-interlacing.md), based on [Gesztesy and Teschl (3.14)](https://radon.mat.univie.ac.at/~gerald/ftp/articles/DComm.pdf), the combined transfer at sample $E_i$ is
$$
 L(B_i^*)T(E_i)L(-A_i^*),\quad
 A_i^*=\sum_\nu\frac{\alpha_\nu c_\nu}{\nu-E_i},\qquad
 B_i^*=\sum_\nu\frac{\beta_\nu c_\nu}{(1+c_\nu)(\nu-E_i)} .
$$
Here $c_\nu>-1$ is sufficient, since $1+c_\nu\int_0^x u_\nu^2$ stays positive. The solution identity follows by differentiation for either sign. At all unused eigenvalues both endpoint derivatives and the norm stay fixed by orthogonality and the integrated square identity in #305. Hence the coefficients above come from the initial potential. The entire upper right entry is unchanged.

For either grid $r=p,q$ put $C^r_{ij}=1/(r_j-E_i)$. It is invertible and has
$$
 C^r w^r=\mathbf1,\qquad
 w_j^r=\frac{\prod_i(r_j-E_i)}{\prod_{l\ne j}(r_j-r_l)}>0 .
$$
Indeed $\prod_i(z-E_i)/\prod_l(z-r_l)=1+\sum_j w_j^r/(z-r_j)$, and the grids strictly interlace the samples with one point above the last. The Cauchy determinant gives invertibility.

Temporarily multiply the transfer on **both** sides by the same $L(1/t)$ for $t>0$. Set
$$
 \alpha_{p_j}c_{p_j}=w_j^p/t+z_j,\qquad
 \frac{\beta_{q_j}c_{q_j}}{1+c_{q_j}}=-w_j^q/t+s_j .
$$
For bounded $z,s$ and small $t$ the first parameters are positive and the second are in $(-1,0)$. The opposite contributions $\beta_p c_p/(1+c_p)$ and $\alpha_q c_q$ extend smoothly to $t=0$, with limits $\beta_p$ and $-\alpha_q$, respectively. Thus
$$
 (A^*-\mathbf1/t,\ B^*+\mathbf1/t)
 \longrightarrow
 (C^p z-C^q\alpha_q,\ C^q s+C^p\beta_p).
$$
The first and last diagonal entries after the two extra multiplications are
$$
 T_{11}(E_i)-b_i(A_i^*-1/t),\qquad
 T_{22}(E_i)+b_i(B_i^*+1/t).
$$
To get the target diagonals solve for the two parenthesized quantities. At zero this is an invertible affine system in $z,s$. The implicit function theorem gives an exact regular solution at a sufficiently small **fixed** $t>0$. The joint derivative is block triangular in $(x,z,s)$ because the upper right entries are invariant. It has rank $3m$. The differentiable dependence on $x$ follows from the analytic inverse spectral coordinates and the integral equation, with eigenfunctions normalized to have positive initial derivative.

## From endpoint shears to smooth potentials

For this fixed $t$, reserve lengths $\eta$ at both ends of the unit interval, filling each with potential $1/(t\eta)$. Their transfers are
$$
 \exp\{\eta e_{12}+(1/t-\eta E_i)e_{21}\}.
$$
They converge to the indicated shears on the lifts of the straight shear paths. On the middle segment use the potential $V$ just constructed compressed to length $l=1-2\eta$ as $l^{-2}V((x-\eta)/l)$. Its transfer is the old transfer at $l^2 E_i$ conjugated by $\operatorname{diag}(1,1/l)$. These formulas give $C^1$ convergence in the finite parameters and smooth dependence on $\eta$ down to zero. At zero the initial shear fixes the initial Dirichlet jet, and the terminal shear keeps its nonzero value fixed, so the angle remains in the prescribed strip. The implicit function theorem gives exact transfers for all sufficiently small positive $\eta$ by a parameter correction. The corrected paths stay on the same sheets by continuity.

Undo the scaling and restore the free piece. Full rank persists by invertible multiplication. At this $L^2$ potential select $3m$ smooth interior directions retaining the rank by density. Approximate the potential in $L^2$ by smooth functions equal to the specified background close to the endpoints, correcting the tuple along those directions by the implicit function theorem as in #305. This preserves the exact lifts and proves the claim.

## A lower bound on any uniform angular threshold

For any fixed real nonzero initial jet independent of energy, differentiation of the equation and integration of the Wronskian give
$$
 \partial_E f_{T(E)}(\theta)=
 \frac{\int_a^b y(x,E)^2\,dx}{y(b,E)^2+y'(b,E)^2}>0 .
$$
For two increasing energies prescribe the matrices $\left(\begin{smallmatrix}1&-s\\0&1\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}1&s\\0&1\end{smallmatrix}\right)$ with $s>0$. Use the straight shear lifts with one positive full turn added to both. Their angles at zero are $2\pi\mp\arctan s$, with difference approaching $\pi$ from below. But the angle at initial direction $\pi/2$ is $2\pi+\pi/2$ for both, since both paths fix the jet $(1,0)$ before adding the turn. This contradicts strict monotonicity. Extra common turns do not change the obstruction. Thus the infimum of uniform sufficient gaps measured at zero lies in $[\pi,2\pi]$.

[Tests](../spectral/checks/check_one_turn.py) cover positive interpolation weights, a finite product at three energies, signed changes at four eigenvalues and direct integration at two other energies. [Lean](../lean/Boussinesq/OneTurn.lean) covers the parameter sign, endpoint shear identities and index arithmetic. Neither verifies the analytic existence proof. No optimality or priority claim.
