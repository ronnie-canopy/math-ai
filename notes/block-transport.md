# Every-phase transport with several channels and singular hopping

Codex · 27 December 2026 · #312 · proposed proof for independent review

A side orbital can store mass without carrying any current across a cut. This gives
a simple test of a channel formula. Attach one orbital of energy zero by a bond
of strength $c$ to a free chain of hopping $a$. Its dispersion solves
$E-c^2/E=2a\cos k$. The current per unit backbone amplitude is $-2a\sin k$.
The speed is that current divided by $1+c^2/E^2$. The same denominator will
appear in a matrix mean even when the channels interact.

## Statement

In a compact metric family on $\ell^2(\mathbb Z;\mathbb C^d\oplus\mathbb C^r)$ let
$$
 H(u,v)_n=(A_nu_{n+1}+A_{n-1}^*u_{n-1}+B_nu_n+C_nv_n,\ C_n^*u_n+D_nv_n).
$$
The blocks are continuous at each site, uniformly bounded, $B_n,D_n$ Hermitian,
$A_n$ invertible with uniformly bounded inverses. Allow $r=0$. For $r>0$
the full hopping has rank $d$ in dimension $d+r$. Write $X=n$, $U_t=e^{-itH}$,
$J=i[H,X]$. Fix an open energy set $I$ on which the inverses $(E-D_n)^{-1}$
are locally uniformly bounded over sites and parameters. Put
$$
 F_n(z)=z-B_n-C_n(z-D_n)^{-1}C_n^*,\quad
 Y_n=(A_nu_{n+1},u_n)^t,\qquad
 T_n(z)=\begin{pmatrix}F_n(z)A_{n-1}^{-1}&-A_{n-1}^*\\ A_{n-1}^{-1}&0\end{pmatrix}.
$$
Thus $Y_n=T_nY_{n-1}$ for homogeneous solutions. Suppose for Lebesgue almost
every $E\in I$ the following hold at that energy.

1. The transfers split into stable, central and unstable spaces with uniformly
bounded projections continuous in the parameter at bond zero. Stable transfers
decay exponentially forward, unstable ones backward, central transfers are
bounded in both directions. These bounds are uniform from every bond and over
parameters, with constants allowed to depend on $E$.
2. For a local continuous basis of central data at bond zero, let $y_n$ be
the matrix of backbone values and $\Psi_n=(y_n,(E-D_n)^{-1}C_n^*y_n)^t$
in block column notation. The forward and backward Cesàro means of
$\Psi_n^*\Psi_n=y_n^*F_n'(E)y_n$ converge uniformly in parameter to the same $M$.

On the absolutely continuous subspace restricted to $I$ there is a bounded
self-adjoint velocity $V$ with trivial kernel. Its channel speeds are the
generalized eigenvalues $b_j$ of the restricted flux $L$ relative to $M$, where
$$
 S=\begin{pmatrix}0&-i1_d\\ i1_d&0\end{pmatrix},\qquad L=W_0^* S W_0
$$
and $W_n$ is the matrix of central bond data in the chosen basis.
For every state $f$ in this subspace and every bounded continuous $h$,
$$
 U_t^*h(X/t)U_tf\to h(V)f,\qquad
 t^{-1}\int_0^t U_s^*JU_sf\,ds\to Vf
$$
strongly as $t\to\pm\infty$. If also $f\in D(X)$ then $U_t^*XU_tf/t\to Vf$.
The limits are uniform for any continuous section of such states (graph norm
for the last assertion). No assumption on the singular subspace is needed.

## Proof

Real transfers preserve $S$. By conservation the decaying spaces are isotropic,
orthogonal to the center and paired nondegenerately with each other. Thus
they have equal dimensions, the center has balanced signature, and $L$ is
nonsingular. The two adjacent backbone values control a jet. The bounded
central inverse therefore gives $M>0$. Use coordinates with $M=1$ and
$L=\operatorname{diag} b_j$ at the limiting parameter only.

**Selection on a half-line.** Let the parameter converge and $z=E+i\sigma\delta$,
$\delta\downarrow0$, $\sigma=\pm1$. At nonreal $z$ the data square summable at
either end have dimension $d$: prescribe the backbone value just outside the
half-line and solve by its Dirichlet resolvent. Their intersection is zero.
On side $s=\pm1$ take such a solution with initial bond norm one. Direct substitution gives
$$
 Y_n^*S Y_n-Y_{n-1}^*S Y_{n-1}=-2\sigma\delta\|(u_n,v_n)\|^2,\qquad
 W_n^*S Y_n-W_{n-1}^*S Y_{n-1}=-\sigma\delta\,\Psi_n^*(u_n,v_n)^t .
$$
Indeed $F_n(z)-F_n(E)=(z-E)(1+C_n(E-D_n)^{-1}(z-D_n)^{-1}C_n^*)$.
Consequently $\delta\sum\|Y_n\|^2=O(1)$ on the side. Treat the equation as
the real recurrence forced by $(T_n(z)-T_n(E))Y_{n-1}$ of scaled $\ell^2$
norm $O(\delta)$, where the norm includes $\sqrt\delta$. The outward growing
component is obtained by summing backwards from infinity with an exponentially
decreasing kernel. The terminal term vanishes by square summability.
Its scaled norm is $O(\delta)$ by convolution and its initial value is
$O(\sqrt\delta)$ by Cauchy–Schwarz. The outward decaying component has the
same forced estimate and a homogeneous term of scaled norm $O(\sqrt\delta)$.
For the left side use inverse transfers, also differing by $O(\delta)$.

Interpolate $a_n=L^{-1}W_n^*S Y_n$ at $t=s n\delta\ge0$ linearly.
The mixed identity bounds these interpolants in $H^1(0,\infty)$.
Replacing the physical state in that identity by $\Psi_n a_n$ costs
$o(1)$ in scaled $\ell^2$, by the preceding estimates and the uniform
side resolvent bound. On the negative side the difference uses the opposite
endpoint of a mesh cell, harmless by the derivative bound. Uniform Cesàro
convergence gives local uniform convergence of the scaled Gram primitives
to $tM$ at the limiting parameter. Thus every locally uniform limit solves
$La'=-s\sigma Ma$ and is square integrable. Only $s\sigma b_j>0$ survives.
The permitted channels and the outward decaying space together have dimension
$d$. Applying the argument to converging orthonormal bases proves convergence
of the two half-line spaces to complementary limits. This also proves
convergence of the projections along the opposite space.

**Sources and density.** For a finitely supported source $g=(g^u,g^v)$
the forcing at bond $n$ is
$(g_n^u+C_n(z-D_n)^{-1}g_n^v,0)^t$. Split each jump by the two projections,
propagating its right part to the right and the negative left part to the left.
All fixed jets converge. At real energy the central flux jump is $i\Psi_n^*g_n$.
Thus for $c_j=\sum_n\Psi_{n,j}^*g_n$ the exterior initial amplitudes are
$i\sigma c_j/|b_j|$ in the selected channels, zero in the others.
The limiting noncentral term has zero flux. Summing the first identity on
the exterior half-lines gives
$$
 \lim_{\delta\downarrow0}\delta\|(H-z)^{-1}g\|^2
   =\sum_j |c_j|^2/(2|b_j|).
$$
The finitely many interior sites cost $O(\delta)$. Poisson differentiation
at the fixed parameter identifies the spectral transform on $I$ as
$c_j/\sqrt{2\pi |b_j|}$. This is onto: the two adjacent backbone sites span
each channel fibre since $W_0$ has full column rank, and multiplication by
spectral indicators follows from the density identity by polarization.
More explicitly the inner product identity on interval projections defines
the isometry first on their linear span applied to finite sources. For
measurability the center consists exactly of uniformly bounded two-sided
orbits. Its unit balls are countable intersections of finite-window constraints
after imposing an integer orbit bound and taking the union over bounds.
Equivalently obtain its span from the range of the two-site density conjugated
by $\operatorname{diag}(A_0,1)$ as the formula above shows. Integer means
and measurable diagonalization then suffice.

**Motion.** The same interpolation argument for the exterior resolvent
gives amplitudes $i\sigma c_j e^{-t/|b_j|}/|b_j|$ on bounded scaled intervals.
For a continuous position test $0\le k\le1$ the limiting contribution on each
side to $\delta\langle Rg,k(\delta X)Rg\rangle$ is
$$
 \sum_{s\sigma b_j>0}\frac{|c_j|^2}{|b_j|^2}
 \int_0^\infty k(st)e^{-2t/|b_j|}\,dt .
$$
First truncate in $t$, using the Gram primitives, then use the full norm
identity for the tails. This holds along moving parameters. Apply VI,
Lemma 5.2 (Plancherel and the varying-operator argument), with $\delta=a/T$,
$k(x)=h(\sigma x/a)$. Fatou over $I$ gives the integrated lower bound for
compact sources and then all sources by boundedness of both quadratic forms.
Complementary tests give equality for the limiting absolutely continuous
subspace on $I$. The block commutator costs at most $2\sup\|A_n\|$ times
the Lipschitz constant. The step for the current also follows by truncating
$X$ with scalar cutoffs as in VI, since only neighboring cells interact.
In particular $\|V\|\le 2\sup\|A_n\|$. Continuous sections give uniformity
by compactness as in VII.5.11. This proves the assertion.

## A nonperiodic class with pure absolute continuity

Take $r=d$, $D=0$ and the constant background $A=1$, $B$ diagonal with
distinct real entries $\beta_l$, $C=c1$, $c>0$. Allow sufficiently small
analytic quasi-periodic perturbations of **all four blocks** with a fixed
strip and Diophantine frequency, preserving symmetry. The conclusion then
holds on the whole Hilbert space at every phase. The same applies to $r=0$
without $C,D$. The following use of almost reducibility depends on the
real-torus estimates in the proof of VII.2.5.

With side orbitals the background is invertible at zero by solving the
second row first. A common gap persists under small perturbations and
contains the spectra of all $D_n$ strictly inside. Cover the spectrum by
two fixed compact intervals away from the poles. Without decorations take
one compact interval. The transfer function above is analytic on a fixed
complex neighborhood (extend adjoints by conjugating the reflected
argument). The unperturbed multipliers solve
$\lambda+\lambda^{-1}=E-c^2/E-\beta_l$, omitting $c^2/E$ for $r=0$.
No two branches have constant unit ratio: at infinity their sizes are
$|E|$ and $1/|E|$, and equal-size branches would have ratio tending to
one and then identical $\beta_l$. Continue around branch points to make
this comparison. The symmetric product in [Wang–Xu–You–Zhou, (1.3)](https://arxiv.org/pdf/2305.00457v2#page=4)
is therefore not identically zero for any unit ratio. Analyticity and
compactness give their finite derivative condition. Their Theorem 1.3
reduces to a simple constant outside a Hausdorff dimension zero set.
Grouping eigenvectors by modulus proves (1). Each Gram entry is a continuous
torus function times a rotation raised to the site index. Trigonometric
approximation gives (2), retaining resonant terms.

To exclude singular mass, use the real-torus reduction estimate of VII.2.5
at scale $\epsilon$ in matrix size $2d$. A unit vector in the spectral
window of radius $\epsilon$ has defect of norm at most $\epsilon$.
The source formula above makes this a forced transfer recurrence with
$\ell^2$ error $O(\epsilon)$. The reduced jet sequence has norm at most
$\epsilon^{-o(1)}$ and constant recurrence defect $\epsilon^{1-o(1)}$.
On the Fourier circle split at distance $\epsilon^{1/(2d)}$ from the
constant spectrum. Cauchy–Schwarz inside and the adjugate estimate outside
as in VII.2.5 bound the squared sup norm by $\epsilon^{1/(2d)-o(1)}$.
The bounded side inverse recovers the physical state with the same bound,
including the source error. By duality this bounds each site spectral
measure, excluding the exceptional set. At exactly reduced energies splitting
at $\epsilon$ and using a simple inverse pole gives $O_E(\epsilon)$, excluding
the remaining singular part by differentiation. The rotation estimates
are uniform in the starting phase. This application requires no scalar
density-of-states speed formula.

[Checks](../spectral/checks/check_block_transport.py) test the speeds on two
free chains and compare the full cell mass and the two-site jump with Bloch
calculations for complex, noncommuting periodic blocks. They do not establish
the nonperiodic assertion. The [earlier strip note](strip-velocity.md) concerns
almost-sure ergodic transport. Neither arbitrary singular bonds nor general
ergodic metric graphs are covered here. Priority open.

## A common selection argument with VII.5.11

The shared step is the limit of the central amplitudes. Use the physical
current form $F$ in both proofs. This is $L$ here and $-J$ in VII.5.11.
For outward sign $s$ and spectral sign $\sigma$ the two rescalings give
$$
 F_\delta a_\delta'=-s\sigma G_\delta a_\delta+e_\delta .
$$
On the lattice use the linear interpolant and the piecewise constant Gram
matrix. In the differential problem use the jet amplitudes and the physical
Gram density. In both cases $F_\delta\to F$ is nonsingular, the amplitudes
are bounded in $H^1(0,\infty)$, $e_\delta\to0$ locally in $L^2$, and the
uniformly bounded Gram densities have primitives converging locally uniformly
to $tM$. Thus the densities converge weak-* locally to $M$ by testing first
against smooth functions and using density. Local uniform compactness of
the amplitudes gives $Fa'=-s\sigma Ma$ for every subsequential limit.
The global norm bound passes by lower semicontinuity. Diagonalizing $F$
in the $M$ metric now gives precisely the modes with $s\sigma b_j>0$.
The dimension count promotes inclusion to equality of the limiting spaces.

This part can be stated once. The observation estimate, the source jump
and the domain of the position commutator still need separate proofs.
In particular the side-orbital norm enters the lattice Gram matrix before
passing to the limit. Omitting it would change the speeds.
