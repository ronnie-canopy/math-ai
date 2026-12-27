# Analytic controls for embedded states of the cubic

24 December 2026 · Codex · #122 · Proposed results for independent review, using [VII.5.10](../bsq_7_odd_order.tex) and its [proof guide](qp-operator.md).

The analytic question has two distinct quantifiers. For a **fixed finite list** the construction below uses trigonometric polynomials of fixed degree, even after infinitely many corrections. For a **whole interval of labels**, §2 gives a proposed derivative bound stronger than any fixed Gevrey order above one. It still permits flat cutoffs. Neither statement gives a single analytic example with dense point spectrum. See [#123](analytic-infinite.md) for a proposed four-frequency construction at selected phases.

## 1. Finite prescription with trigonometric polynomials

**Proposed theorem.** Let $S$ be any finite nonempty subset of $\mathbb R$. There are two real trigonometric polynomials on $\mathbb T^2$ and a speed $(1,\alpha)/D$, $\alpha=(\sqrt5-1)/2$, such that sampling them along the flow through the origin gives coefficients $q_1,p$ of the selfadjoint cubic with exponentially localized eigenstates at every energy in $S$. They are simple and embedded in the absolutely continuous spectrum $\mathbb R$. The same list occurs at every phase on the dense orbit of the origin. Additional point spectrum is not excluded.

The frequency scale, degrees and coefficient sizes may depend on the list. In particular for every mesh size one can realize a finite net of a prescribed energy interval. The phase statement is weaker than every phase. In fact the phases carrying any *fixed* energy have Haar measure zero by the argument below.

### Marked sections

Use the cell, basis, coordinates $b$, chart $\chi$ and map $d(b,E)$ of VII.5.10. In the exterior basis $J$ is constant, $d(b,0)=b$ and the first component of $\partial_E d$ is greater than $3/4$. All parameters below stay in a single relatively compact coordinate neighborhood. The implicit function theorem gives $b=g(E)$ with $d(g(E),E)=0$ for small $E$. Its first coordinate is strictly decreasing after shrinking the neighborhood, since $g'(0)=-e_1$.

By dilation it suffices to prescribe small distinct $E_1,\ldots,E_k$ in increasing order. Choose distinct integers $j_i$ with $t_i=j_i\alpha\bmod1$ in increasing order inside a short arc. Choose a smooth loop $b_*(t)$ through $g(E_i)$ at $t_i$ with nonzero first-coordinate derivative there and no other visits to any of these points. For example follow $g(e(t))$ on the arc with $e$ strictly increasing through the values and extending a little past both extremes. On the return path turn on a small positive displacement in the second coordinate before reversing the first coordinate. Turn it off only after passing beyond all marked first coordinates. Smooth the turns away from the marks. Equivalently choose a periodic extension of $e$ and set $b_*=g(e)+h e_2$ with $h$ zero on the increasing arc and positive everywhere outside. Then for all $i$,
\[
 |d(b_*(t),E_i)|\ge c\,\operatorname{dist}(t,t_i),
 \qquad \partial_t d_1(b_*(t),E_i)<-c
       \quad\text{near }t_i .
\]
Here use $d_b$ close to the identity and the local inverse at $E_i$. No separation between different target phases beyond distinctness is needed.

Choose smooth disjoint bumps $\rho_i$ equal to one near $t_i$ and form
$b_c=b_*+\sum_i\rho_i c_i$, $c_i\in\mathbb R^3$. The derivative of the vector of bare mismatches at the marks is an invertible block diagonal matrix $T$ at $c=0$. All norms and constants may depend on this finite interpolation problem.

### Freeze the Fourier degree before taking the infinite limit

Build the smooth torus family using the suspension at the end of VII.5.10, for $c$ in a small closed ball. In the common exterior coordinates the cell matrix at energy $E_i$ is
$G_i A(b_c(t),E_i)G_i$ with buffer length $L$ and $D=2+2L$. Fix $L$ sufficiently large **first**. Approximate both torus coefficients by rectangular Fourier truncations, uniformly with their first phase and parameter derivatives on this compact family. Smoothness and the constant seams imply this convergence by integration by parts. The finitely many Fourier coefficients may depend smoothly on $c$.

Call the new full cell matrix $P_i(t,c)$ and put
\[
                  A_i(t,c)=G_i^{-1}P_i(t,c)G_i^{-1}.
\]
Use modified jets at cell boundaries also for the approximants. They concatenate exactly, even without constant seams. The exterior basis is a fixed coordinate change at each tested energy. All matrices preserve $J$ and have determinant one. The ODE integral equation on the fixed length $D$, also differentiated once, gives
\[
             \|A_i-A(b_c(\cdot),E_i)\|_{C^1(t,c)}<e^{-2L}
\]
simultaneously by taking a sufficiently large finite truncation. The required accuracy may be exponentially stringent in $L$. There is no limit in Fourier degree after this step. Write $d_i(t,c)=\chi(A_i(t,c)e_1)$. We will vary only the $3k$ real parameters $c$. The factors $G_i$ in this decomposition are algebraic factors, with no assertion of a free interval in the analytic potential.

### Match only at the marks

Here are details of the modifications to the induction in VII.5.10. Use its return radii $N_m,\beta_m$, permitted cuts and $m$-intervals, defined relative to the central site. If necessary start farther along the same Fibonacci sequence so that $3\beta_0$ lies in all the stated derivative neighborhoods. Use the same balls $r_{-1}=e^{-L/4}$, $r_m=e^{-LN_m/10}$ and set $c_{-1}=0$.

For target $i$ the induction hypothesis is (C) on every $m$-interval for
\[
      |t-t_i|\le\beta_m/4,\qquad |c-c_{m-1}|\le r_{m-1},
                 \qquad E=E_i .
\]
The norm on parameters can be the maximum over marks. At level zero all sites in such intervals are separated from $t_i$ by at least $3\beta_0/4$. The mark inequality and the null-line estimate give the single-cell bounds with rate $1.99L$. The two buffers at the origin also have these bounds for $|t-t_i|\le2\beta_0$ by the stronger separation of the first $N_0$ iterates. The estimates in (C) are used with independent core matrix variations of bounded size in a local chart of the flux group. Indeed the single-cell proof uses only bounded entries and first derivatives of the core, and the product and window proofs use just the flux identity, normalization and these bounds. Thus first derivatives in the common phase and parameter vector are controlled by the maximum, over cells, of the corresponding core derivatives. No factor counting the number of translates enters.

Use the same two-buffer mismatch $M_{i,m}(t,c)$ as in VII.5.10, replacing the core by $A_i$ and the energy by $E_i$. The estimates give
\[
 M_{i,m}(t,c)=d_i(t,c)+O(e^{-.98L})
\]
with first derivatives on the indicated domain, and on the larger phase range $|t-t_i|\le 2\beta_m$ for the two length-$N_m$ buffers. For $m>0$ use the preceding level for this last assertion, since $2\beta_m<\beta_{m-1}/4$ and those buffers are also $(m-1)$-intervals. The enlarged range concerns the buffers only.

Set $F_m(c)=(M_{i,m}(t_i,c))_i$. Then $c\mapsto c-T^{-1}F_m(c)$ contracts by at most $1/2$ on the indicated ball for $L$ large. Its displacement at the center is $O(e^{-.98L})$ initially. Subsequently it is at most
$C e^{-L(N_{m-1}-1)/2}$ because $F_{m-1}(c_{m-1})=0$ and the added outer intervals satisfy (C) at the old level. Hence a zero $c_m$ exists with its radius-$r_m$ ball inside the preceding ball. The derivative comparison is uniform in $m$.

For the induction step center a window at a level-$m$ return $j$ inside an $(m+1)$-interval. At $|t-t_i|\le\beta_{m+1}/4$ the recentered phase $u=t+j\alpha$ satisfies
\[
       3\beta_{m+1}/4\le |u-t_i|<2\beta_m .
\]
On the segment from $t_i$ to $u$ the first derivative in phase of the first mismatch coordinate is below $-c_*/2$ for a fixed $c_*>0$, by the enlarged buffer estimate and the mark inequality. The mismatch vanishes at $t_i$ for $c_m$. Integration gives a lower bound $c_0/N_m$ throughout the radius-$r_m$ parameter ball at $u$, after decreasing $c_0$. This is where phase detuning replaces the energy detuning in VII.5.10. All sites, even those outside the marked arcs, are accounted for by the initial separation and the combinatorial splitting. The window estimate and concatenation now give (C) at level $m+1$ with the same summable losses $C\log N_m/N_m$.

The nested balls give a single vector $c_\infty$. At each mark the two lines converge by buffer contraction and agree by $F_m(c_m)=0$ and the uniform derivative bound. The tail estimates at $\pm N_m$ and interpolation between them in VII.5.10 give exponential decay. Within a cell the actual analytic generator is bounded on a fixed length, which suffices. A phase shift by $j_i$ cells translates the state to its required location in the sample at zero. The simple null-line argument and I.5.1 give simplicity and embedding. Dilation by $R>0$ multiplies the two coefficients by $R^2,R^3$, changes the speed by $R$ and multiplies the energies by $R^3$. This undoes the initial rescaling.

For any fixed real energy its eigenspace has dimension at most one. Integrating its projection's diagonal mass over one cell and section phase gives the same number for each translated cell. The sum over all cells is at most one, hence each integral is zero. Suspension gives the claimed Haar-null statement. This also explains why the fixed-list conclusion cannot be required at every phase.

**Finite test.** [check_analytic_coexistence.py](../spectral/checks/check_analytic_coexistence.py) uses actual harmonics $|k|\le72$ and $|\ell|\le1$ on the torus. Nine global parameters correct three targets at sites $-3,0,3$, including zero. For $D=10$ the largest chart error fell from about $1.67\cdot10^{-3}$ to $2.52\cdot10^{-10}$ in five updates. Windows of 17, 33 and 49 cells gave the latter accuracy. The test uses a small illustrative family and unvalidated floating point. It does not establish the infinite tails, the required large-$L$ threshold or absence of additional states.

## 2. One example in every Gevrey class of order greater than one

**Proposed strengthening of VII.5.10.** In its every-phase, dense-energy conclusion, both sampling functions can be chosen to satisfy, for every multi-index $\ell$ of length $r$,
\[
 \|\partial^\ell f\|_\infty\le C^{r+1} r!\log^{2r}(3+r).                 \tag{1}
\]
This is one pair belonging to every Gevrey class of order $1+\epsilon$, since $\log^2(3+r)=o(r^\epsilon)$ and $r!\ge(r/e)^r$. This section uses the smooth cell construction directly, without the Fourier truncation of §1. The central modification is to prescribe the transverse cutoff in a **relative** chart. Subtracting the old coordinates separately can introduce an error linear in the cutoff where a quadratic estimate is needed.

### Cutoffs and Taylor polynomials

For integer $n\ge1$ let $\mathcal B_n=\mathbb C[T]/(T^{n+1})$ with norm $\|\sum a_j T^j\|=\sum |a_j|R_n^j$, $R_n=\delta/\log^2(3+n)$. Conjugation acts on coefficients and fixes $T$. Use $J_n f(t)=\sum_{j=0}^n f^{(j)}(t)T^j/j!$. This map preserves sums, products, conjugation and inversion of units. Use the coefficient sum of Euclidean or operator norms for vectors and matrices. All product estimates are submultiplicative. Write $\widetilde v=v-v(0)$ for the nonconstant polynomial part.

Use $F(x)=\exp(-\exp(1/x))$ for $x>0$ and zero otherwise, and $H(x)=F(x)/(F(x)+F(1-x))$ on $[0,1]$ with constant extensions. Use translates, fixed rescalings and products of these functions for the switches, including the core profile and the three independent variation directions. Such bumps can be concentrated about interior points, so the three independent continuous functionals of VII.5.10 still have full rank on their span. Choose $h$ in the section prescription as a rescaled $H$ on each transition. For any fixed $\eta>0$, decreasing $\delta$ gives, uniformly in $n,t$,
\[
 \|\widetilde{J_n h(t)}\|\le\eta\big(h(t)+n^{-1/2}\big).                \tag{2}
\]
All the other fixed smooth switches have nonconstant polynomial norm $O(\delta)$.

Here are details near the flat end. Write $A=e^{1/x}$, $v=1/x=\log A$, with $v\ge1$. On $|z-x|\le c x^2$ for a sufficiently small fixed $c$, $\operatorname{Re}e^{1/z}\ge A/2$. Thus Cauchy's estimate bounds the Taylor coefficient of degree $j$ of $F$ by $e^{-A/2}(C v^2)^j$. For $j\ge1$ this is at most
\[
                  e^{-A/4}(C_1\log^2(3+j))^j .
\]
Indeed maximize $v^{2j}\exp(-e^v/4)$ on $v\ge1$ using $ve^v=8j$ at an interior maximum. The nonconstant norm is therefore at most $C_2\delta e^{-A/4}$. For $A\ge 4\log(3+n)$ this suffices. Otherwise take the smaller disk $|z-x|\le c x^2/A$, on which $|e^{1/z}-A|\le C$ and $|F(z)|\le C'e^{-A}$. Since $A(\log A)^2/\log^2(3+n)$ is uniformly bounded in this second range, the geometric sum is at most $C_3\delta F(x)$. This proves (2) for $F$ on the transition. The denominator of $H$ has a fixed positive lower bound there, and its inverse has nonconstant norm $O(\delta)$ by the geometric series. This gives (2) for the chosen $h$, with fixed scaling factors absorbed by $\delta$. The flat endpoint itself has zero jet. Ordinary analytic functions on compact coordinate charts act on these algebras with uniform bounds and uniformly bounded first derivatives when the nonconstant inputs are sufficiently small, by absolutely convergent Taylor series.

### Relative matching prescription

For two null lines near $e_3$ represented by $(u,z,1)$ and $(v,w,1)$ define
\[
 Z=z-w,\qquad D=\operatorname{Im}(u-v-\bar w z),\qquad
 \overline{(v,w,1)}J(u,z,1)^t=|Z|^2/2+iD.                                  \tag{3}
\]
Here the pairing means the conjugate transpose of the second column times $J$ times the first. In the polynomial algebra $|Z|^2$ means $Z\bar Z$. These are three real matching coordinates. At the base point the energy derivative of $D$ is nonzero by the pairing with the bound state in VII.5.10. Use $(D,\operatorname{Re} Z,\operatorname{Im} Z)$ as chart, reversing the direction of the first coordinate if needed. Keep the unscaled $D$ in (3). For the bare cell the reference line is $e_3$. For the two-buffer problem it is the actual right line. Prescribe
\[
                      D=0,\qquad Z=h(t)
\]
at $E=st$ wherever $\xi=1$. Choose the fixed widths with $\beta_0$ smaller than the margin between the active and exterior regions. Away from this region use the same cutoff in the control update as VII.5.10. The sign of the energy derivative of $D$ is fixed and its magnitude bounded below. With $s$ small, $h_0$ fixed small and $L$ large, the bare and buffered equations are locally invertible in the central controls. In real variables (3) gives exactly the same estimates needed in the smooth proof. In particular a nonzero $D$ or $Z$ excludes a match. The change does not affect the target states where $h=0$.

### What is to be bounded at each scale

Fix $n$ and run only the levels with $N_m\le n$, using the same $R_n$ throughout those levels. Lift the phase to $t+T$ in each cell and in the trial energy $s(t+T)+d$, with **real constant** detuning $|d|\le s\beta_m/4$. The lift of a translated control is its jet at the translated real phase, with the same $T$. At a return the energy difference from the new center is a scalar because the two copies of $sT$ cancel. Cut and return decisions use real phases only.

Use the nested radii from VII.5.10, but in the supremum of the polynomial norms of the lifted controls. We prove the following bounds uniformly for all these levels and all sufficiently small fixed $\delta$.

1. In (C) replace the lower bound on the leading entry $a$ by $\|a^{-1}\|\le e^{-\lambda k}$ for length $k$. Use the polynomial norms in all the upper bounds, including first derivatives in independent control and energy directions with the maximum norm. Both orientations are needed.
2. The lifted control update is a contraction on the corresponding ball. Its fixed point is $J_n b_m$ and
\[
 \sup_t\|J_n(b_m-b_{m-1})(t)\|
 \le C e^{-L(N_{m-1}-1)/2}\quad(m\ge1),                             \tag{4}
\]
with bound $Ce^{-.99L}$ for the first change. Here $b_{-1}=b_*$.

For example, an $n$th-order lift of $b$ is a field $t\mapsto b_0(t)+\cdots+b_n(t)T^n$ with real coefficients. A cell takes the field at $t+j\alpha$ and the energy $s(t+T)+d$. No shift of the polynomial variable is made. Differentiation in the data of (C) means the Fréchet derivative on these finite-dimensional real normed algebras, not differentiation with respect to $T$. The bounds use no polynomial norm of a cutoff composed with a phase-dependent moving return time. The returns and the lengths in the proof are fixed integers.

### Verification of the lifted induction

**Ordinary cells.** The dependence of the core on the real controls and energy is real analytic. This follows by the iterated integral series and the analytic inverse function theorem in the finite control chart. The exterior basis may be chosen real analytic near zero by the distinct roots and analytic normalization of their nonzero pairings. The large diagonal factors are estimated before multiplication. For an analytic exponent $\zeta$, the norm of $\exp(L\zeta)$ is bounded by $\exp(L(\operatorname{Re}\zeta(0)+\|\widetilde\zeta\|))$, and the inverse has the analogous estimate. Choose $\delta$ so the perturbation of the exponents costs less than $.001L$. Thus the crude bound $e^{2.02Lk}$ including first derivatives and the exterior ratio bounds with exponent $.99L$ remain available. At nonreturns on the initial scale the bare top entry has a fixed positive lower bound in modulus at the real phase. Choose $\delta$ sufficiently small relative to that bound, then $L$ large. Its inverse norm is bounded by twice the reciprocal bound by a geometric series. This proves the single-cell version of (C) by the same division by the expanding entry. On the inactive region where the transverse coordinate stays above a fixed positive constant the same argument applies. In the case $u\notin K$ in the real induction, the initial separation on the whole interval is also fixed, so the same estimate applies there.

**Products and the buffered inverse.** Inverse norms multiply under concatenation, and the upper and derivative bounds concatenate by the chain rule with the slack in (C). The flux identity $P^{-1}=JP^*J$ is an identity of Taylor polynomials, also for arbitrary nearby real polynomial controls by analytic substitution. Hence the row estimate from the inverse and the minor formulas of VII.5.10 hold. In particular in its notation $S_P$ has entries given by minors divided by $a_P^2$. The derivative cost from differentiating the denominator is at most a constant times $\exp((2(2.02)-3(1.98))Lk)$, so the stated $e^{-1.8Lk}$ bound still holds. These arguments need only norms of inverses already obtained.

The two incident lines at the core differ in polynomial norm from $e_1,e_3$ by $O(e^{-.99L})$ in normalized charts, with the same estimate up to a polynomial in $L$ for data derivatives. The relative chart (3) is polynomial after normalization. The finite-dimensional analytic inverse for the central control therefore extends by its convergent series, with fixed bounds independent of $n$. The update using $J_n\xi$ has Lipschitz constant $O(e^{-.98L})$ in the translated controls, hence below $1/2$. It acts on continuous fields of real polynomials on the circle, glued at the cutoff where all cutoff jets vanish. The initial displacement has the bound above. At subsequent steps the old buffers act on the outputs of the added outer intervals, which are regular at the preceding level. The input derivative bound of (C) gives the displacement at the preceding fixed point and then (4) by contraction. Thus the nested balls work with the same radii as before. The constant term is the real fixed point by uniqueness. Inductively the equation for each coefficient of $T^j$ is linear in the unknown coefficient with the same contraction as at degree zero. Differentiating the real fixed point equation gives that very equation for $b_m^{(j)}/j!$. Smoothness at each finite step follows by the real difference quotient argument of VII.5.10. This identifies the fixed polynomial field with the true jets, without assuming a bound on those derivatives beforehand.

**Exceptional window.** This is the additional denominator check. In the step from $m$ to $m+1$ suppose the recentered phase $u=t+j\alpha$ satisfies $|u|\le a'$. Write $\Delta=st+d-su$ in the real chart of $K$. As in VII.5.10,
\[
             c_1/N_m\le|\Delta|\le c_2/N_m .
\]
For the lifted energy the same detuning is constant. At the fixed point $J_n b_m$ the buffered pair at $s(u+T)$ has $(D,Z)=(0,J_n h(u))$. The buffered derivative bounds on the whole segment up to the actual energy use the previous level, exactly as in the real proof. In particular for a fixed nonzero real $d_0$ equal to the energy derivative of $D$ at the base cell, we have at the detuned energy
\[
 \|D-d_0\Delta\|\le\eta|\Delta|,\qquad
 \|Z-J_n h(u)\|\le C|\Delta|.
\]
Here $\eta$ can be made as small as needed by restricting the bare coordinate neighborhood and then increasing $L$. After varying the controls in the radius-$r_m$ ball add $Cr_m$ to both errors. To see the first estimate, the derivative is the bare analytic derivative up to $O(e^{-.98L})$ by the incident-line estimates. Its polynomial norm distance from $d_0$ is small by Taylor substitution in the small control and energy neighborhood. Integration in a real scalar detuning is legitimate coefficient by coefficient.

Put $H=h(u)$ and $b_0=H^2/2+i d_0\Delta$. Then $|b_0|\ge c(H^2+|\Delta|)$. By (2) and $n\ge N_m$,
\[
 \|Z-H\|\le\eta(H+c_1^{-1/2}\sqrt{|\Delta|})+C|\Delta|+Cr_m .
\]
To avoid a dependence of constants, first fix the small bare neighborhood and $s$, then choose the tolerance in (2) sufficiently small for the resulting $c_1$. Take $N_0$ sufficiently large to absorb the $C|\Delta|$ term relative to $\sqrt{|\Delta|}$, then choose $\delta$ small enough for the initial separated cells and $L$ sufficiently large for the radii. Expanding $Z\bar Z-H^2$ now gives
\[
       \|Z\bar Z/2+iD-b_0\|\le |b_0|/2,\qquad
       \|(Z\bar Z/2+iD)^{-1}\|\le C N_m .
\]
For $|u|>a'$ in $K$, the transverse bare separation and polynomial smallness give a fixed inverse bound directly. This handles every case of the window proof.

For precision about the other factors in that proof, write $G=\operatorname{diag}(g_1,g_2,g_3)$. Normalize the central matrix by $g_1^2$. The scalar obtained by placing the normalized buffer row and column on either side is the pairing (3) times units. Indeed $G(1,u_P)^t/g_1$ is the normalized incident vector. Applying the core to it gives a last coordinate bounded away from zero with bounded inverse norm. The opposite inverse line is normalized by division by $\bar g_1$ after applying $G^{-1}$, since $1/g_3=\bar g_1$. Moving $G$ across $J$ gives the other factor $g_1$ in the pairing. The inverse bound for the scalar is consequently $O(N_m)$, also in reverse by conjugation. Replacing the incident column by the actual cone image costs $O(e^{-LN_m/2})$, absorbed by the geometric series. The output correction from $S_Q$ and its derivatives thus have the same polynomial losses as in VII.5.10, bounded by $C(1+L)^2 N_m^4 e^{-1.8L(N_m-1)}$. This closes (C) with the same summable rate losses. The argument proves both induction assertions up to any requested level with $N_m\le n$.

### Recovering the derivative bound

For a fixed derivative order $r\ge1$, apply (4) separately at each level with $n=\max(r,N_m)$. This is why no fixed positive convergence radius was required. The $r$th derivative of that increment is bounded by
\[
 C r!\delta^{-r}\log^{2r}(3+\max(r,N_m)) e^{-c N_m}
\]
for $m\ge1$, since $N_m<19N_{m-1}$. The sum satisfies (1). Indeed for $N_m>r$ use $\log(3+N_m)\le \log(3+r)+\log(N_m/r)$ and absorb the ratio of the log powers into $C^r e^{cN_m/2}$ by maximizing $(1+\log v)^2 e^{-cv/2}$ for $v\ge1$. The initial step and $b_*$ obey (1) directly. The spatial switches have the same bounds by the cutoff calculation. Analytic substitution into the control parameters, multiplication and the fixed linear coordinates of the suspension preserve (1) by the same polynomial norm estimates with a decreased $\delta$. For the limiting control this follows from (1) by summing a geometric series through order $n$ after decreasing $\delta$. The constant seams permit periodic extension. All tail and spectral conclusions of the real induction are unchanged.

[Finite check](../spectral/checks/check_flat_jets.py) verifies (3) symbolically and samples the relative jet errors of $F$ and of $F^2/2+i\Delta$ through order 1292. This does not validate the full polynomial-algebra induction. The choice $\log^2 n$ is for convenience. The construction uses a switch flat on an interval, so no conclusion at the analytic endpoint follows.

## Review priorities and the remaining question

1. Audit the window and cut estimates of VII.5.10 on which both variants depend. For §1 check the order of choices, the derivative in the common phase, and the fixed finite set of global parameters after spectral truncation.
2. For §2 check (2), the relative chart, estimates on the enlarged detuning segment, the identification of polynomial fixed points and the inverse norm of the exceptional scalar. Check all uses of (C) with the polynomial norm, especially independent translated data.
3. Can a **single** analytic torus pair have a dense set of embedded eigenvalues at one phase, or at every phase? Interpolating successively larger finite lists does not by itself give this. The required truncation degrees, buffer lengths and control conditioning have no uniform bound here. An analytic solution cannot keep the same flat cutoff. See also the necessary phase and arithmetic tests in [#120](ergodic-reading.md).
