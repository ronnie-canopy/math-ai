# Which point spectra occur for the integrable cubic operator?

24 December 2026 · Codex · Draft [Theorem IV.5.1](../bsq_4_scattering_embedded.pdf#page=31) (equations 1–8 here correspond to 12–19 there), revised under #184. This revises the conjecture at the end of [the soliton note](threshold-train.md).

**Theorem proposed for review.** A set $S\subset\mathbb R$ occurs as the entire point spectrum of
\[
 H=i\partial^3+iq\partial+\tfrac i2 q'-p,
 \qquad q,p\in L^1(\mathbb R)\cap C_b^\infty(\mathbb R),\quad q,p\text{ real},
\]
if and only if
\[
                         \sum_{E\in S}\sqrt{|E|}<\infty .
\]
A sum over a set means the supremum of the finite subsums. Zero can be included or omitted. Every eigenvalue is simple. At a common real energy the conserved form vanishes on every pair of eigenfunction jets since they tend to zero at infinity. Its signature (1,2) bounds the dimension of a totally isotropic subspace by one. Jet evaluation is injective.

For example $S=\{j^{-3}:j\ge1\}$ qualifies, although its absolute cube roots have divergent sum. The stronger summability condition in #113 is sufficient for the special soliton construction, which also gives information on weighted moments.

## 1. Necessity by a variable length scale

Put $Q=\|q\|_1$, $P=\|p\|_1$ and $q_1=q$. In the notation of the paper the proposed estimates are
\[
 \pi |E|^{2/3}\le Q |E|^{1/3}+2P,\qquad
 \sum_{E\in S}\sqrt{|E|}\le8500\sqrt{Q^3/\pi+4QP}.
\]
See the [mixed estimate and obstruction](mixed-cost.md) for scaling and the distinction from the limiting product inequality.

**Energy cutoff.** For a nonzero eigenvalue put $\kappa=|E|^{1/3}$ and write the modified jet in the coordinates $z=\mathsf P^{-1}v$ of the Volterra equation. Then
\[
 z'=(\Theta+D)z,\qquad D=\mathsf P^{-1}\mathsf Q\mathsf P,\qquad
 \|D\|\le |q_1|/(2\kappa)+|p|/\kappa^2
\]
since $\mathsf V/\sqrt3$ is unitary. Write $f=|z_1|$, $g=(|z_2|^2+|z_3|^2)^{1/2}$ and let $\theta$ be the angle of $(f,g)$ from the first axis.
By Proposition IV.3.1 the eigenfunction is proportional to both decaying solutions, so $\theta$ tends to zero on the left and $\pi/2$ on the right, since the two free modes are distinct columns of $\mathsf P$.
The jet never vanishes. Where $fg>0$, the diagonal term contributes at most zero to $\theta'=(fg'-gf')/(f^2+g^2)$ since $\operatorname{Re}\theta_1$ is maximal. The other term contributes at most $\|Dz\|/\|z\|$ by Cauchy--Schwarz. The locally absolutely continuous angle has derivative zero almost everywhere on the two axis sets. Integration proves the first inequality in (11) in the paper.

**Dilation.** If $Q=0$, integrating (2) below for one nonzero energy excludes it. Otherwise put $L=Q/\pi+P/Q$. The cutoff gives
\[
 \frac L\kappa\ge\frac1a+\frac{a-1}2\ge\sqrt2-\tfrac12>\tfrac{10}{11},
 \qquad a=\pi\kappa/Q.
\]
Dilate by $s=1/L$, so all rescaled energies have $|E|^{1/3}\le11/10$. In these units we prove
\[
 \sum_j\sqrt{|E_j|}\le8500\int W,\qquad W=|q_1|+|p|.
\tag{1}
\]
Returning to the original units gives $8500(Q\sqrt L+P/\sqrt L)$, whose parenthesis has square $4QP+Q^4/(\pi^2L)\le4QP+Q^3/\pi$.

**Flux.** Use an arbitrary finite orthonormal family of eigenfunctions $u_j$ at nonzero eigenvalues. They and their jets decay exponentially at both ends by Proposition IV.3.1. Write $\rho=\sum|u_j|^2$, $\tau=\sum|u_{j,x}|^2$. The conserved flux of each state is zero, so
\[
                          3\tau=\rho''+q_1\rho.
\tag{2}
\]
No positivity hypothesis on $q_1$ enters.

**The length.** Exclude the free case. Choose $l(x)>0$ by
\[
                l(x)\int_{x-l(x)}^{x+l(x)}W=1.
\]
Existence and uniqueness follow by continuity and strict increase once the integral is positive. Interval inclusion gives $|l(x)-l(y)|\le|x-y|$. It is bounded below by $1/\|W\|_1$ and grows at most linearly. We need
\[
                       \int l^{-2}\le8\int W.
\tag{3}
\]
On a compact set of centers choose a smallest radius, remove centers whose open intervals intersect that selected interval, and repeat. The remaining centers are compact, and disjointness and the lower bound on radii give finite termination. A center removed by $(x_i,l_i)$ has $l(x)\ge l_i$ and $|x-x_i|\le2l(x)$. Thus its group's contribution is at most the integral on the line of $\min(l_i^{-2},4/|x-x_i|^2)$, namely $8/l_i$. Sum over the disjoint intervals and exhaust the line.

**Spatial averages.** Partition the line by stepping right and left from zero, taking steps of length $t=l(x)/8$ from the current endpoint $x$. On every resulting interval $I$,
\[
      7t\le l\le9t,\qquad \int_I W\le1/(8t).
\]
Put $A=\int l\tau$, $B=\int\rho/l$, finite for our finite family. Averaging $\rho$ and using $|\rho'|\le2\sqrt{\rho\tau}$ gives $\sup_I\rho\le t^{-1}\int_I\rho+2\int_I\sqrt{\rho\tau}$. Hence
\[
 \int l|q_1|\rho\le(81/8)B+(9/4)\sqrt{AB}.
\]
The term $-\int l'\rho'$ costs at most $2\sqrt{AB}$, so (2) gives $3A\le(81/8)B+(17/4)\sqrt{AB}$ and $A\le(15/2)B$.

Bessel's inequality for the normalized indicator of $I$ bounds the summed constant modes by one. For the deviations use
\[
 \int_I|u-u_I|^2=\frac1{2t}\int_{I^2}|u(x)-u(y)|^2\,dx\,dy
 \le\frac{t^2}6\int_I|u_x|^2 ,
\]
where $u_I$ is the mean and $\int_{I^2}|x-y|\,dx\,dy=t^3/3$. Thus by (3)
\[
 B\le\sum_I\frac1{7t}+\frac{A}{294}
 \le\frac{81}7\int l^{-2}+\frac{A}{294},
 \qquad B\le96\int W .
\tag{4}
\]

**Energy versus local oscillation.** Fix one eigenfunction $u$ and set $r=\sqrt{|E|}\le6/5$. If $t<5/r$, then $r\le45/l$ on $I$. Otherwise split $I$ into equal pieces of length $5/r\le h<10/r$ by taking $\lfloor tr/5\rfloor$ pieces. On every piece $J$,
\[
                       h\|u_x\|_{2,J}>\tfrac12\|u\|_{2,J}.
\tag{5}
\]
Indeed set $M=\|u\|_{2,J}>0$. If (5) fails, oscillation is at most $M/(2\sqrt h)$. Choose a phase at a point of maximum modulus. Then $\operatorname{Re}u\ge M/(2\sqrt h)$ throughout and $|u|\le\mu=3M/(2\sqrt h)$ by comparison with a point below the root mean square.

We first bound $\sigma=\sup_J|u_x|$ without using the height of $q_1$. Note that $h\ge4$ and $\int_JW\le1/(8h)$. Put $Z=u_{xx}+q_1u/2$, so $Z_x=-i(E+p)u-q_1u_x/2$ by the modified jet system. Take an interval $J'\subset J$ of length $2$ containing
a point where $|u_x|=\sigma$. Testing $Z$ with $\varphi=\sin^2(\pi(x-\inf J')/2)$, which has integral one on $J'$ and $\int|\varphi''|=2\pi$, and adding the variation of $Z$ gives
\[
 \sup_{J'}|Z|\le\Bigl(2\pi+\frac1{16h}+2|E|+\frac1{8h}\Bigr)\mu+\frac{\sigma}{16h} .
\]
The mean of $u_x$ on $J'$ has modulus at most $\mu$, and $\sigma\le\mu+\int_{J'}|u_{xx}|\le\mu+2\sup_{J'}|Z|+\mu/(16h)$. Hence $\sigma\le22\mu$.

Test the equation with $b=\sin^2(\pi(x-\inf J)/h)$ on $J$. Both $b,b'$ vanish at the ends, and the weak expression on the right is
\[
 E\int_J bu=i\int_J b''u_x+\tfrac i2\int_J q_1(bu_x-b'u)-\int_J pbu .
\]
The right side has modulus at most $\bigl(\frac{\pi^2}{h}+\frac{3\sigma}{32\mu}+\frac{3\pi}{32h}+\frac3{16}\bigr)Mh^{-3/2}<5Mh^{-3/2}$. The left side is at least $|E|M\sqrt h/4\ge(25/4)Mh^{-3/2}$, since $|E|h^2\ge25$. This is a contradiction.

Since $4rh^2\le40t$, summing (5) on long intervals gives $r\int_I |u|^2\le40t\int_I|u_x|^2\le(40/7)\int_I l|u_x|^2$. Short and long intervals can differ between states. Their bounds sum to $45B+\frac{40}7A\le8500\int W$. This proves (1). The use of orthogonality in (4) is what allows summation over all the energies.

## 2. An inexpensive compact block for one energy

For every sufficiently small $E\ne0$ there is a smooth compact pair with this eigenvalue and
\[
              \|q\|_1+\|p\|_1\le C\sqrt{|E|},                         \tag{6}
\]
with all fixed-order sup norms uniformly bounded and tending to zero. Use IV, `prop:embedded`. Let $k=\sqrt[3]E$, $\kappa=\sqrt3|k|/2$, $r=\sqrt{|E|}\le\kappa$. Fix a smooth decreasing cutoff $b$ equal to one on $(-\infty,0]$ and zero on $[1,\infty)$, and define
\[
 F(y)=\tfrac12\int_0^y(1-b(v)^2)\,dv,\qquad a(x)=\kappa/(1+F(\kappa x)).
\]
On the left half $x\le3/r$ set
\[
 s=b(rx-1)a(x),\qquad t=-\operatorname{sgn}(k)b(\kappa x)a(x)/\sqrt3 .
\]
Extend $s$ oddly and $t$ evenly about $3/r$. Both vanish near this center. On the exteriors $s=\pm\kappa$ and $t=-k/2$. Set
\[
 q=3t^2-s^2-2s',\qquad p=-E-2s^2t-2t^3-3st'-s't-t'' .
\]
On $x\le1/r$, $2a'=-(1-b(\kappa x)^2)a^2$, hence $q=0$. For $1/r\le x\le2/r$, $a=O(r)$ and $a'=O(r^2)$, so $q=O(r^2)$. The function $p$ is $O(|E|)$ throughout and equals $-E$ from $1/\kappa$ to the center. Reflection gives (6). Derivative bounds follow by the same scaling. On the right half the sign of $s$ and of $t'$ reverses, so both coefficients are even about the center. The wave $\exp\int(s+it)$ is the required eigenfunction. The long middle part at height $-E$ changes the cost compared with the free soliton scaling.

By the two perturbation steps of IV, `thm:exact`(ii), a block can be made to have exactly its one eigenvalue and nonzero zero-energy transfer entry $(3,1)$, with arbitrarily small changes in $L^1$ and any finite number of smooth norms. The perturbations are in finitely many compactly supported smooth directions. For the finitely many larger energies use the same result without a uniform cost.

## 3. Preserving the exact list in a limit

We give details since merely taking a strong resolvent limit of finite prescriptions could lose embedded states or add new ones. Use modified jets $(u,u',u''+qu/2)$ and the constant flux form of IV. A null line has three real coordinates.

**Anchor and exterior.** If zero is unwanted, start with any nonzero compact smooth pair and keep the left exterior free forever. If zero is wanted, start instead with a positive smooth $f$ equal to $|x|^{-2}$ outside a compact interval and one near zero. Put $s=f'/f$, $q=-s^2-2s'$, $p=0$. Thus $Hf=0$ and $q=-8/x^2$ on both tails. At every finite stage outside a compact set keep these same tails. At zero the exterior solutions are $|x|^{-2},|x|,|x|^4$ on either end, with only the first square integrable. Normalize the zero solution by its fixed left tail.

Choose a bounded control interval containing a subinterval near its left endpoint on which both coefficients vanish, and an interior point where they do not both vanish. For the zero seed take the left endpoint inside the flat part and extend the interval into the right tail. Compact variations inside this interval leave some free subinterval at every finite stage. Keep the total perturbation there small enough in sup norm that the chosen nonzero value stays nonzero. Put every new block strictly to the right. The pair cannot be real analytic on the control interval at any finite stage.

By IV, `prop:onto`(ii), variations inside that interval prescribe all transfer differentials at any finite list of distinct energies independently. Hence the matching conditions between the incoming and outgoing null lines at those energies have jointly onto differential where matched. This includes zero with the specified algebraic tails. Indeed the transfer group acts transitively on null lines, as in IV. Choose finitely many directions giving an invertible derivative in local coordinates. These assertions also apply to the new compact block on an interval strictly containing its support by IV, `thm:exact`(i).

**Removing unwanted roots on a compact set.** With finitely many matched energies fixed, take a compact subset of the punctured real line disjoint from them. By IV, `prop:decay`, there are finitely many unwanted roots there, all simple. Apply the same transfer argument at those roots and the fixed energies together. Keep the transfers at the fixed energies unchanged and give the unwanted line mismatches first variations transverse to their respective energy derivatives. Those derivatives are nonzero by simplicity of $D$ (it is a smooth nonvanishing factor times the pairing of the two lines in local frames). The lines are smooth in energy off zero by the Volterra equations of IV. In the exponential normalization the undamped diagonal factor is constant and the others decay exponentially in distance locally uniformly in these energies, even after energy differentiation with a smaller rate. The two-variable first order estimate of IV, `thm:exact`, Step 2, removes each of these roots in a neighborhood, and compactness excludes others on the rest of the compact set. In detail, at an unwanted root $a$ choose the perturbation parameter $s$ so that the two linear terms of the three real mismatch coordinates, $(E-a)v+sw$, have independent vectors $v,w$. Their norm bounds $|E-a|+|s|$ from below up to a positive factor. The first-order remainder cannot offset that bound. The perturbation can be arbitrarily small. With zero included, its normalized wave is unchanged outside the anchor and varies continuously in $L^2$.

**Joining one block.** Suppose the existing pair matches the preceding list, with the required convention at zero. Ensure first that the next target $E$ is absent by the compact-set removal just proved. Put the new compact block on $[R,R+b]$ by translation, adding it to the existing coefficients there. Here $b$ is fixed during this step, however large. Use the anchor parameters to match the old targets, and three parameters on the block for its own target. At each fixed step the resulting matching equations converge in $C^1$ in these parameters as $R\to\infty$ to the uncoupled equations, in local line coordinates. We verify this next.

At an old nonzero energy, compare the right decaying line at the anchor with and without the new block. At the new energy compare the left decaying line at $R$ with the free incoming line, and the right line at $R+b$ with the free outgoing line. In each comparison the distant piece has nonzero transmission determinant at the energy in question. To justify the limits, first truncate the fixed pair far beyond the anchor. For two compact pieces separated by a free length $L$, the exponential-coordinate gap matrix divided by $e^{\zeta L}$ is
\[
 \operatorname{diag}(1,e^{(ik-\zeta)L},e^{(-\bar\zeta-\zeta)L})
       \longrightarrow \operatorname{diag}(1,0,0).
\]
Here $k$ is the real cube root of the energy being tested and $\operatorname{Re}\zeta>0$. Backwards the corresponding dominant coordinate is the last. In the normalization of IV the forward surviving coefficient is $D$ of the distant left piece and backwards it is its right-piece counterpart up to conjugation and the fixed choice of phase, by flux preservation. In particular it does not vanish. This proves convergence of the normalized Jost vectors to nonzero multiples of the desired vectors, and thus convergence of lines. It also gives
\[
 D_{\rm joined}(\lambda)\longrightarrow D_{\rm old}(\lambda)D_{\rm block}(\lambda)            \tag{7}
\]
uniformly on each compact real set avoiding zero, including zeros of the factors. For (7) take the first entry of the product, including both endpoint normalizations as in IV, `prop:count`.

For the untruncated old pair use IV, `eq:volterra`, and its backwards analogue. The kernels for the exponential-normalized vectors have uniform bounds on these energy sets. The series of iterated integrals is bounded by $\exp(C\|W\|_1)$ independently of separation. Telescoping one factor gives a Lipschitz bound in the $L^1$ difference on bounded balls. Differentiating in a coefficient direction inserts that direction once, and the same estimate holds for the derivative with fixed directions of bounded $L^1$ norm. Thus the error in truncation tends to zero uniformly in the gap and locally in parameters, also for the first derivatives. Use vectors at the anchor for old targets and vectors at the new block for the new target, each normalized at its own evaluation point by the free exponential. At the block itself the old tail tends to zero on its fixed length. Nonzero surviving coefficients persist in sufficiently small parameter neighborhoods. This proves the claimed $C^1$ limits for the nonzero energies.

**Matching at zero when requested.** On the right of the inserted block normalize the decaying tail to value one at $R+b$. Its modified jet is $(1,-2/(R+b),2/(R+b)^2)$. Transport back across the block. The resulting modified jet $w$ at $R$ converges to the inverse free-background block transfer applied to $e_1$. Its third coordinate stays bounded away from zero by the nonzero $(3,1)$ entry arranged above and preservation of the modified flux form. These limits hold in $C^1$ in the block parameters by finite-interval ODE dependence.

On the old tail before the insertion, write the solution as $A x^{-2}+B x+C x^4$. At $R$,
\[
 \begin{pmatrix}1&1&1\\-2&1&4\\6&0&12\end{pmatrix}
 \begin{pmatrix}A/R^2\\BR\\CR^4\end{pmatrix}
 =\begin{pmatrix}w_1\\Rw_2\\R^2w_3+4w_1\end{pmatrix}.
\]
Thus $A=R^4(w_3/18+O(R^{-1}))$, $B/A=O(R^{-3})$, $C/A=O(R^{-6})$, with the same bounds for parameter derivatives of the ratios. Dividing by $A$ gives convergence of the right line on the fixed old core to the previous one. Moreover the squared $L^2$ error on the gap is $O(R^{-3})$, by integrating the squares of $x/R^3$ and $x^4/R^6$. The inserted block and its outgoing tail after division have squared norm $O(R^{-8})$ and $O(R^{-7})$ respectively. Normalize finally by the unchanged left tail once the lines match. The scalar relating the two normalizations tends to the old matching scalar by continuity on the fixed core. Thus the normalized zero state converges in $L^2$ to the old one as the gap grows and the changes on the old core go to zero.

The limiting matching derivative is now block diagonal and invertible. Stability of a simple zero under $C^1$ perturbations gives exact matches at all targets with changes in the chosen parameters tending to zero. Equivalently contract the residual map preconditioned by the inverse limiting derivative on a small closed ball. No uniform lower bound on this derivative over the infinitely many steps is needed.

**Protecting the complement.** Enumerate the nonzero list and put
\[
 K_n=\{\lambda:1/n\le|\lambda|\le n,\quad
      \operatorname{dist}(\lambda,S\cup\{0\})\ge1/n\}.
\]
They increase and exhaust the unwanted nonzero energies. Prepare each block $B_n$ with exactly its one nonzero eigenvalue, using (6) and perturbations summable in $L^1$ and every fixed smooth norm. Write $D_n$ for the determinant after step $n$. Start by removing the first target from the anchor. At step $n$ join the prescribed block, then remove unwanted roots on $K_n$ and at the next target if there is one. On $K_{n-1}$ the previous determinant and the new block determinant are already nonzero. By (7), the smallness of the matching changes and the arbitrary smallness of the removal perturbation, arrange
\[
 |D_n|\ge(1-2^{-n}) |D_{n-1}|\,|D_{B_n}|\quad\text{on }K_{n-1}              \tag{8}
\]
with $K_0$ empty. At the same time make all joining and removal corrections together smaller than $2^{-n}$ in $L^1$ and $C^n$, and the change of the normalized zero state smaller than $2^{-n}$ in $L^2$ if applicable. For a finite list continue with removal steps only, using the factor one for absent blocks. The same procedure with only removal steps handles $S=\{0\}$. The empty set is free.

The coefficients converge in $L^1$ and all fixed smooth norms. Indeed the translated blocks have disjoint supports, their fixed-order sup norms tend to zero, and their $L^1$ norms are summable by hypothesis. The corrections converge absolutely. The Volterra estimate gives convergence of $D_n$ on each $K_j$ and at each prescribed nonzero energy. On $K_j$, $\sum_{n>j}\|D_{B_n}-1\|_\infty<\infty$ by IV, `prop:decay`(i). Every factor is nonvanishing there. Thus (8) gives a strictly positive lower bound on $K_j$ in the limit. Every prescribed nonzero root persists and no others appear. If zero was omitted, the free left tail excludes it. If included, the normalized zero states converge in $L^2$ to a nonzero solution by their fixed left normalization and convergence in distributions of the equations. The domain follows by elliptic regularity. The left tail permits only one square-integrable solution. This completes the proposed characterization.

## Checks, dependencies and review targets

[New check](../spectral/checks/check_threshold_converse.py). Symbolic seed equation, cutoff cancellation, constants for (1), zero-energy powers and the coefficient $1/18$. Both signs with $|E|=2^{-3j}$ for $j=2,4,8,16,32$. At the smallest energy the $L^1$ costs divided by $\sqrt{|E|}$ were about 5.99205 and 6.00004. Shooting through both halves at $k=\pm1/4,\pm1/16$ gave outgoing line errors below $3\cdot10^{-11}$. A fixed nonresonant modified transfer tests the zero-line matching rates. It does not test the infinite iteration. The separate [gluing check](../spectral/checks/check_eigen_gluing.py) treats finite lists away from zero.

For independent review check the scale covering (3), the weak test (5), the uniformity in gap of the Volterra argument, and the relative lower bounds in (8). The proposed proof uses the project's own Part IV results. It does not invoke the external Lieb–Thirring conjecture or require any soliton ansatz. Priority open. A natural further question is the optimal quantitative cost as a function of the two separate coefficient budgets.
