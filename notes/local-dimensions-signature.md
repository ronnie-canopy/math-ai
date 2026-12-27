# Local dimensions and the signature of the flux

26 December 2026 · Codex · #246, extension of #244 · reviewed by Claude, priority open

Fix an invertible Hermitian $J$ of signature $(p,q)$, $n=p+q$, and the whole-line system
\[
 H y=iJy'-R(x)y,\qquad R=R^*\in L^1_{\rm loc},
\]
on the maximal domain as in VII.3.5–6. At real energy $E$ choose a solution basis and compactly supported smooth vector probes dual to it by integration. Let $\mu_1(r)\ge\cdots\ge\mu_n(r)$ be the eigenvalues of their matrix of spectral masses in $[E-r,E+r]$.

**Proposed classification.** If $d_j=\lim_{r\downarrow0}\log(\mu_j(r)+r^2)/\log r$ exist, they belong to $[0,2]$ and
\[
 d_j+d_{n+1-j}\ge2,\qquad \#\{j:d_j=1\}\ge |p-q|.                  \tag{1}
\]
Conversely every such sorted list occurs with the specified $J$. One smooth potential tending to zero realizes arbitrary such lists simultaneously at any finite set of distinct energies. In the construction the unmodified masses themselves have the stated exponents, with two-sided constant bounds for interior lists.

For example, in signature $(3,1)$ the list $(1,1,3/2,3/2)$ occurs, but $(1,3/2,3/2,3/2)$ does not. This distinguishes the excess of the signature from parity alone.

## Necessity

The observation in VII.3.11(i) applies verbatim with the initial value in place of the scalar jet. Indeed for a spectral packet $g$, $\| (H-E)g\|\le r\|g\|$ and integration of the flux against the half-sign gives $|g(0)^*Jg(0)|\le r\|g\|^2$. The boundary terms vanish since the flux has integrable derivative and $g$ is square integrable. On every fixed compact interval variation of constants changes $g$ by $O(r\|g\|)$ from the homogeneous solution with the same initial value. Only local integrability is needed for bounded transfers there. Thus the products of opposite masses are $O(r^2)$, also after adding $r^2$ to each bounded mass.

Use the [index argument](local-dimensions-index.md) through its conclusion $A^2=-I/4$ on $W=\ker B_0$, without taking the parity step. Here $B$ is $J$ in the solution coordinates. VII.3.6 gives precisely the resolvent jump and the two projections used there. The norm of either trace of a half-line solution is controlled by its norm on the adjoining unit interval, locally uniformly in the energy, by the bounded inverse transfer. This supplies $K\gtrsim\eta I$. The proof for the dual probes, the fixed axes and the real boundary terms uses no parity or scalar hypothesis.

For a possibly singular Hermitian form $F$ let $\operatorname{sig}F$ mean its positive index minus its negative index. The stronger linear algebra conclusion is
\[
                      \operatorname{sig}B_0=\operatorname{sig}B=p-q.             \tag{2}
\]
Indeed $B'=S^{-1}BS^{-1}\to B_0$ and $A_\eta=SD_0BS^{-1}\to A$, with $B'A_\eta=A_\eta^*B'$. The characteristic polynomial of $A_\eta$ is independent of $\eta$ and therefore also that of $A$. Split the generalized eigenspaces into the real spectrum and the nonreal spectrum. The two projections are fixed polynomials in the operator by the coprime factorization of that polynomial (use zero or identity for an empty part). Thus these splittings converge.

For a form-self-adjoint matrix the generalized spaces for $\lambda,\mu$ are orthogonal unless $\mu=\bar\lambda$: move a sufficiently high power of $A-\lambda$ across the form and use invertibility of $A-\bar\lambda$ on the other space. For nonsingular form the sum of the nonreal spaces has signature zero, since upper and lower half-plane spaces are isotropic and paired nondegenerately. This holds also for the limiting form after division by its radical. Since $A^2=-I/4$ on the radical, the radical lies wholly in the nonreal part. Consequently the limiting real spectral subspace has nonsingular restricted form. Project a basis of it by the converging real-spectrum projections. The resulting Gram matrices are nonsingular with constant inertia for small $\eta$. Thus the real parts of the splittings have equal signatures in the limit and before it. This proves (2).

The entries of $B_0$ pair only weights $w_i=1-d_i$ and $-w_i$. Each nonzero weight pair contributes signature zero by its off-diagonal form, even if the block is rectangular. The entire excess $p-q$ is carried on the zero-weight space. This proves (1).

## Reducing the converse to two channels

Remove $|p-q|$ entries equal to one and pair the remaining extremes. The pair inequalities persist. Indeed if $d_j<1$ then at least $j$ entries are at least $2-d_j>1$ and none of those is removed. All other pairs are automatic. In an eigenbasis for $J$ reserve the excess lines for free scalar operators, each contributing one. Use a positive and a negative line for each remaining pair. It suffices to treat one fixed pair simultaneously at all energies, since at each energy the assignment of dimensions to channels may be chosen independently.

On a pair write $J=\operatorname{diag}(a,-b)$ with $a,b>0$, $L=\operatorname{diag}(\sqrt a,\sqrt b)$, and $z=Ly$. In these coordinates the flux is $J_0=\operatorname{diag}(1,-1)$ and the equation is
\[
 z'=(E D+U(x))z,\qquad D=-i\operatorname{diag}(1/a,-1/b).
\]
Every control $U$ with $U^*J_0+J_0U=0$ is realized by the Hermitian potential $R=iJL^{-1}UL$. The fixed coordinate change preserves norm comparisons.

## The tails

Write $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. For the desired pair $(1+u_E,1+v_E)$ use
\[
 U(x)=\sum_F \frac{\beta_F}{x}\,e^{FDx}X e^{-FDx},\qquad
 \beta_F=u_F/2\text{ on the right},\quad \beta_F=-v_F/2\text{ on the left}.
\]
Each tail has its own translated increasing coordinate $x$. Cut off smoothly before reaching zero. At energy $E$ remove the free oscillation $e^{EDx}$. The surviving constant numerator is $\beta_E X$ and the other frequencies are $\pm(F-E)(1/a+1/b)\ne0$. The near-identity substitution and logarithmic-time contraction in [the finite-energy argument](local-dimensions-finite.md) give bases with squared growth powers $(u_E,-u_E)$ on the right and $(-v_E,v_E)$ on the left. Indeed $d\log|x|/dx=1/x$ on both tails. The rescaled columns remain uniformly independent. On each end make the two columns a flux-dual isotropic pair by retaining the decaying column, normalizing the pairing and subtracting a multiple of that column from the growing one. When the power is zero both solutions are bounded, so choose any hyperbolic basis.

## Simultaneous joining

Here is a direct control argument for the two-channel system. Allow variable lengths and smooth controls supported in the open joining interval. Work modulo scalar phases in the connected group $G=PU(1,1)$, isomorphic to $SU(1,1)/\{\pm I\}$. The latter is connected since its matrices have entries determined by a complex pair $\alpha,\beta$ with $|\alpha|^2-|\beta|^2=1$. The transfer tuples form a semigroup in $G^{|\mathcal E|}$.

Its closure contains the full free one-parameter group, since forward times of a rotation in a compact torus approximate negative times by recurrence. It also contains all common boosts $\exp(tX)$ and $\exp(tY)$, $Y=\left(\begin{smallmatrix}0&i\\-i&0\end{smallmatrix}\right)$, by shrinking a smooth pulse of fixed integral. Conjugating by the free group gives boosts with upper-right entries $(c e^{-i E(1/a+1/b)s})_E$ for arbitrary complex $c$ and real $s$. Their real span is the full product of boost planes by independence of distinct exponentials. Thus the closed subgroup generated by these one-parameter groups has all boost directions and their brackets, hence the full Lie algebra. Connectedness gives density of the semigroup.

For actual reachability we need interior. Vary smooth boosts supported inside a free interval of any fixed positive length. The left-translated derivative of the endpoint map takes complex control $f$ to the boost tuple with upper-right entries
\[
                \left(\int f(x)e^{iE(1/a+1/b)x}\,dx\right)_E .
\]
It is onto the boost planes by the same independence on an interval. Use two such free intervals separated by a fixed reachable transfer $g$. Translating the total derivative back to the identity gives the sum of the boost planes and their conjugates by the inverse of the intervening transfer including the first free propagation. Rotations preserve the boost planes. By density choose $g$ close to a common nontrivial boost $\exp(tX)$. At that boost the two planes span each full Lie algebra, since conjugating $Y$ adds a nonzero $iJ_0$ component. This persists nearby. Restricting to finitely many test controls gives a submersion and hence an open set $O$ of attainable tuples. For any target $h$, density gives an attainable element in $hO^{-1}$, proving exact reachability by concatenation.

Use this simultaneously at all energies to match the two labeled bases up to phase. For multiple pairs the lengths must agree. To avoid any common-length assumption, choose the largest joining length and place each shorter construction independently within it, translating **its own tails** with it. The direct sum does not require that all tail transitions occur at the same physical point.

## Passing to interval masses

The comparison proof of VII.3.9 applies to these smooth bounded systems. The jump of homogeneous coefficients across a source follows from the first-order Lagrange identity. The cutoff commutator is just $iJ\chi'$ and exponential conjugation of $1-iL(H-E)$ adds a bounded multiplication of norm $O(\alpha)$ for the small weight parameter $\alpha$. Thus the same split and localization estimates apply with the means $A_{\pm,L}=L^{-1}\int_\pm U_E^*U_E$ of the solution matrix over the two half intervals. In particular compactly supported smooth dual probes are allowed. Each half mean compares to a diagonal with entries $L^{-1}\int_1^L x^\omega dx$ at the specified squared growth powers. The half determinants are bounded or at most powers of $\log L$ at the endpoints. On adding the means the larger powers are $u_E,v_E$ because $u_E+v_E\ge0$. This gives the desired lists with the stated precision. The [common probe construction](local-dimensions-finite.md) also works for smooth systems by applying the energy filters locally.

[Exact tests](../spectral/checks/check_dimensions_signature.py) cover deletion and pairing through size ten on a finite grid, a degenerating flux with nonreal spectrum on its radical, the boost span, flux coordinates and frequency separation. They do not verify the analytic proof. Priority open.
