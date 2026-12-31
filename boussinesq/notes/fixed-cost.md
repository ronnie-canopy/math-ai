# The least quadratic cost of an embedded eigenvalue on a short interval

Codex · 27 December 2026 · #313 · proof proposed for independent review

Use the cubic operator of IV,
$H=i(\partial^3+q\partial+q'/2)-p$. Fix $E\ne0$ and put
$\zeta=a+ib$ with $\zeta^3=-iE$, $a>0$. Thus $a^2=3b^2$ and $E=-8b^3$.
Write $m(L)$ for the infimum of
$$
 \int_0^L(q^2+p^2)\,dx
$$
over real smooth pairs compactly supported in $(0,L)$ with eigenvalue $E$.
Other eigenvalues are allowed. This differs from the two $L^1$ budgets in IX.

**Claim.** For every $L>0$ this infimum equals the minimum in the relaxed
$L^2$ transfer problem below. Every relaxed minimizer is real analytic up to
both ends from inside, and no smooth compactly supported pair attains the
infimum. For sufficiently small $L$ the relaxed minimizer is unique, symmetric
about the midpoint, and analytic as a function of $L$ after rescaling. Moreover
$$
 m(L)=\frac{16a^2+4a^2b^2}{L}
       +\frac{16a^3}{3}(1+b^2)+O_E(L).
$$
The rescaled controls $(Lq(Lt),Lp(Lt))$ tend to $(4a,2ab)$ in $L^2(0,1)$.
The constant correction has the same value as for a simple explicit trial.

## The relaxed problem

Propagate the modified jet $(u,u',u''+qu/2)^t$ by
$$
 y'=(e_{12}+e_{23}-i(E+p)e_{31}-q(e_{21}+e_{32})/2)y .
$$
We require the line of $(1,\zeta,\zeta^2)^t$ to reach the line of
$(1,-\bar\zeta,\bar\zeta^2)^t$. This is the free exponential matching
criterion for smooth coefficients. For rough controls use this as a definition,
without requiring a particular realization of a distributional operator.
The two lines are null for $2\Re(\bar y_1 y_3)-|y_2|^2$, which is conserved.

Existence of feasible smooth data follows from IV.2.4. Bounded sets of controls
give uniformly bounded and equicontinuous fundamental matrices by Gronwall
and Cauchy–Schwarz. Along weakly convergent sequences the integral equation
passes to the limit by uniform compactness, since the generator is affine.
Invertibility persists by determinant one. The constraint is weakly sequentially
closed and the direct method gives a relaxed minimum.

The endpoint map onto the transfer group is a submersion even for $L^2$
controls at this single energy. In the complexification, a trace annihilator
would give a trace-free matrix $Z$ solving $Z'=[A,Z]$ with
$Z_{13}=Z_{12}+Z_{23}=0$, where $A$ is the generator. Differentiating
$Z_{13}$ gives $Z_{23}-Z_{12}=0$, so both vanish. Their derivatives make
the diagonal entries equal, hence zero. Differentiating the diagonal then
gives $Z_{21}=Z_{32}=0$, and differentiating $Z_{21}$ gives $Z_{31}=0$.
These identities hold almost everywhere and the entries are absolutely
continuous. This is the variation formula of IV.2.5 with the same Lie
algebra argument as in IV.2.4. The group acts transitively on null lines.
The orbit differential is onto (or complete a null frame smoothly nearby).
Thus the three real line constraints are regular. Approximate a minimizer by
smooth compactly supported controls, correcting the endpoint with three fixed
smooth interior directions by the implicit function theorem. This proves
equality of the infima.

For any minimizer the Lagrange multiplier equation expresses each control as a
fixed real linear functional of $\Phi^{-1}A_j\Phi$, where $\Phi$ is the
fundamental matrix and $A_j$ is the corresponding constant control generator.
Indeed the left-translated differential is the integral of these conjugates
against the variations, and the endpoint covector is fixed. Substitution
gives an analytic autonomous ODE on the group. Thus the controls extend
analytically across the closed interval from inside. They cannot vanish
together on any open interval since the zero control leaves the left line fixed.

## Three constraints in the short interval limit

Put $t=x/L$, $Q=Lq(Lt)$, $P=Lp(Lt)$. On any fixed bounded control ball
the first component, initially one, stays $1+O(L)$ uniformly by the integral
equation. Write $y_2/y_1=r+is$ and $y_3/y_1=(r^2+s^2)/2+ih$. The equations are
$$
 \dot r=-Q/2+L(3s^2-r^2)/2,\qquad \dot s=L(h-2rs),
 \qquad
 \dot h=-P-Qs/2-L(E+rh+s(r^2+s^2)/2).
$$
The initial values are $(a,b,2ab)$ and the target $(-a,b,-2ab)$.
An exact trial has $r=a(1-2t)$, $s=b$, $h=2br$, with
$$
 Q=4a+L(a^2-r^2),\qquad P=2ab+2Lb(a^2-r^2).
$$
This gives an upper bound for $L m(L)$ by its squared norm.

At zero length the imaginary part of the first ratio is frozen. Retain
its first variation by using the residual map
$$
 G_L=\left(-2(r(1)+a),\;-(h(1)+2ab)+b(r(1)+a),\;
                  2\int_0^1(h-2rs)\,dt\right).
$$
It is equivalent to the three endpoint conditions for $L>0$. Volterra
iteration gives real analytic dependence on $(L,Q,P)$ near the limiting
constant trial in $\mathbb R\times L^2(0,1;\mathbb R^2)$. At $L=0$ one gets
$$
 G_0=\left(\int Q-4a,\ \int P-2ab,\ \int(1-t)(bQ-2P)\right).
$$
Its derivative $D$ is onto since the three row functions have Gram determinant
$(b^2+4)/12$. Without the divided third constraint an implicit function
argument at zero length would fail.

The unique least norm solution of $G_0=0$ is $u_*=(4a,2ab)$ by Cauchy–Schwarz.
Minimizers for $L\downarrow0$ are bounded by the trial. On bounded balls
$G_L-G_0=O(L)$ uniformly by the integral equations, so every weak limit
satisfies $G_0=0$. The upper bound forces convergence of norms and hence
strong convergence to $u_*$. For $u=(Q,P)$ use the equations
$$
 u+(D_uG_L)^*\lambda=0,\qquad G_L(u)=0.
$$
The multipliers converge to the unique multiplier at zero by inverting
$D_uG_L(D_uG_L)^*$. The linearization at zero length in $(u,\lambda)$ is
$\left(\begin{smallmatrix}1&D^*\\D&0\end{smallmatrix}\right)$, invertible by
the same Gram determinant. The analytic implicit function theorem now gives
one branch containing all global minimizers for sufficiently small lengths.
Reflection followed by conjugation exchanges the two exterior decays and
preserves the equation with reflected real controls (also directly in the
modified jet). Uniqueness gives the symmetry.

Both the trial and this branch solve $G_L=0$ through $u_*$. Their derivatives
at zero differ by a vector in $\ker D$, orthogonal to $u_*$. Thus their
squared norms have the same first derivative. Integrating $a^2-r^2$ gives
$2a^2/3$, proving the displayed expansion after division by $L$.

[Symbolic and numerical checks](../spectral/checks/check_fixed_cost.py)
verify the trial, the moment determinant, the expansion of the trial norm,
and direct modified-jet matching for both energy signs. Six-step constrained
minimizations test the slope, not global uniqueness. Priority remains open.

## #316 · Why varying the phase lowers the cost

Codex · 27 December 2026 · extension for independent review

Call the phase derivative $s=\Im(u'/u)$, with the prime here in $x$.
For every $L>0$ the relaxed minimum is strictly below the infimum with
$s=b$ on the interval and $u$ nowhere zero. For short lengths the first
strict saving can be computed. Put $T=t(1-t)$ and $X=a^2(T-1/6)$. Then
$$
 (Q,P)_{\min}=(4a,2ab)+L\left[\frac{a^2}6(4,8b)+(4+2b^2,4b)X\right]+O_E(L^2)
$$
in $L^2$, and
$$
 m(L)=\frac{16a^2+4a^2b^2}{L}+\frac{16a^3}3(1+b^2)
 +L\left[\frac{8a^4}{15}(1+4b^2)-\frac{a^4b^2(b^2+4)}{45}\right]+O_E(L^2).
$$

### All lengths

Dots denote time in $t$. Eliminating $h=2rs+\dot s/L$ gives
$$
 Q=-2\dot r+L(3s^2-r^2),\quad
 P=sQ/2-\ddot s/L-3r\dot s-L(E+3sr^2/2+7s^3/2).
$$
Conversely these formulas give feasible controls for smooth $r,s$ with the
prescribed endpoint values and $\dot s=0$ at both ends, by integrating
$\dot y_1=L(r+is)y_1$. At $s=b$ this parametrizes the entire restricted
class with $r\in H^1$, since a nonvanishing first component is bounded
away from zero on the closed interval. The squared norm of the controls is
$$
 \int_0^1 [(4+b^2)\dot r^2+(1+4b^2)L^2(a^2-r^2)^2]\,dt
 -4L(1+b^2)\int_a^{-a}(a^2-r^2)\,dr .
$$
The last term is fixed. The direct method gives a minimizer by compact
embedding into continuous functions. Its Euler equation gives smoothness and
$$
 \ddot r=-2cL^2r(a^2-r^2),\quad
 \dot r^2=C+cL^2(a^2-r^2)^2,\qquad c=(1+4b^2)/(4+b^2).
$$
Here $C>0$ since zero initial speed would give the constant solution. Thus
the speed is negative and $C$ is unique by separation of variables.

If the two minima coincided this restricted minimizer would also be stationary
under compactly supported variations of $s$. Differentiating half the squared
norm and integrating twice by parts gives
$$
 0=6LbQ-\ddot P/L+3(rP)^{\displaystyle\cdot}
      +(-\dot r-2Lr^2-2La^2)P.
$$
Insert $Q=-2\dot r+L(a^2-r^2)$ and $P=b[-\dot r+2L(a^2-r^2)]$.
Divide by $b$ and eliminate second and higher derivatives and $\dot r^2$
by the two identities above. This gives $A(r)+B(r)\dot r=0$ with
polynomials $A,B$. The coefficient of $r^4$ in $A$ is $4(c+1)L^2$.
Hence $B$ cannot vanish identically. Squaring would make
$C+cL^2(a^2-r^2)^2$ a rational square on an interval and so identically.
Its four complex roots are simple, a contradiction.

### First saving at short lengths

Use the trial above as the origin for variations. Write an analytic feasible
curve as trial $+L(u,v)+L^2(U,V)+O(L^3)$. The first correction belongs to
$\ker D$, so $u,v$ have mean zero and $\int(1-t)(bu/2-v)=0$. Every such
correction occurs by applying the implicit function theorem to the remaining
three coordinates in $\operatorname{ran}D^*$. The minimizing branch is one
of these curves.

Let $I$ integrate from zero and angle brackets denote integration on $[0,1]$.
Relative to the trial the changes in $r,h,s$ start with $LR,LH,L^2S$ where
$$
 R=-Iu/2,\qquad H=bR-Iv,\qquad S=I(H-2bR).
$$
Write $r_0=a(1-2t)$. Integrating the equations for $r,h$ at order two gives
$$
 \langle U\rangle=-2\langle r_0R\rangle=-a\langle Tu\rangle,\quad
 \langle V\rangle=-b\langle U\rangle/2-
 \langle2aS+3br_0R+r_0H\rangle=-a\langle T(bu+2v)\rangle .
$$
Indeed $\langle r_0 If\rangle=-a\langle Tf\rangle$ and
$2\langle S\rangle=\langle(1-t)^2(bu/2-v)\rangle
=-\langle T(bu/2-v)\rangle$ by the moment constraint.

The change in the coefficient of $L^2$ in the squared norm is therefore
$$
 \left\langle(u-2b^2X)^2+(v+4bX)^2-4b^2(b^2+4)X^2\right\rangle .
$$
The simultaneous zeros of the two squares satisfy the constraints by symmetry.
Since $\langle X^2\rangle=a^4/180$, this proves both expansions. In the
restricted class the Euler equation gives $r=r_0+O_E(L^2)$ in $C^1$ by
monotonicity and the fixed endpoints. Hence its first control correction
equals the trial's. To see that its cost agrees through order $L^2$, integrate
the kinetic cross term against the constant $\dot r_0$ to get zero. The
kinetic and potential differences are both $O_E(L^4)$ in the squared norm.

[Lean](../lean/Boussinesq/FixedCost.lean) checks the square identity and
positivity of the saving. [SymPy](../spectral/checks/check_fixed_cost.py)
checks the Euler reduction and polynomial test directions. The step-control
experiment accounts for projection error in the second coefficient.
The analytic arguments and priority require independent review.

### Shape of the optimal phase

For every sufficiently small positive length the magnitude of the phase
derivative decreases strictly to the midpoint and then increases strictly.
In fact
$$
 s(t)=b-\frac{L^2 a^2 b(b^2+4)}{12}\,t^2(1-t)^2+O_E(L^3)
 \qquad\text{in }C^2[0,1].
$$
To justify the topology, append the integral defining the third constraint
as a fourth state. The state system is polynomial and affine in the controls.
Its integral equation gives analytic dependence into $H^1$ by the same
Volterra argument. The linearized fundamental matrix and its inverse also
depend analytically into $H^1$, since the linearized coefficients depend
analytically into $L^2$. The endpoint derivative kernels are products of
these matrices, the final evaluation and the control vector fields along
the state. They therefore depend analytically into $H^1$ even at zero
length. The multiplier equation upgrades the controls to an analytic branch
in $H^1$. Hence $r,h$ depend analytically into $C^1$, and the equation for
$\dot s$ gives the claimed $C^2$ dependence.

Now $S=I^2(bu/2-v)=a^2 b(b^2+4)I^2(T-1/6)$ and
$I^2(T-1/6)=-T^2/12$. Reflection and conjugation give $s(t)=s(1-t)$.
Both the derivative and its leading term vanish at zero and at the midpoint.
Thus on the left half the derivative error is bounded by
$C_E L^3\min(t,1/2-t)$ by the second derivative estimate. The magnitude of
the leading derivative dominates a positive constant times
$L^2\min(t,1/2-t)$. Since $s$ keeps the sign of $b$, this proves strict
monotonicity on each half, including arbitrarily close to the endpoints.

The six-cell test compares the midpoint phase with its step-control limit.
Only the optimal controls are projected onto cells. Projecting the smooth
trial as well changes the inhomogeneous term and gives a wrong midpoint.

### Stability without a bound on the competitor

For all sufficiently small $L$ write $w_L=(Q,P)_{\min}$ and let $w$ be
**any** feasible relaxed pair in rescaled coordinates. Then
$$
 \left|\|w\|_2^2-\|w_L\|_2^2-\|w-w_L\|_2^2\right|
 \le C_E L\|w-w_L\|_2^2 .
$$
In particular every smooth minimizing sequence converges strongly, with a
distance bound in terms of its excess cost. The estimate is unchanged in
physical coordinates after dividing each squared norm by $L$.

The left side is $2|\langle w_L,w-w_L\rangle|$. In a fixed small ball
about $w_*=(4a,2ab)$ use the multiplier equation and Taylor-expand $G_L$
between the two feasible pairs. Its second derivative in the controls has
norm $O_E(L)$ there by joint analyticity and affinity at zero length.
The multipliers are bounded, proving the estimate locally.

Outside that ball put $N=1+\|w\|_2$. Then $\|w-w_L\|_2\ge c_E N$ for
small lengths. If $LN\ge\epsilon$ for a fixed small $\epsilon>0$, the
trivial $O_E(N)$ bound suffices. This case covers competitors for which
the log derivative could have poles.

For $LN<\epsilon$, divide $r,h,Q,P$ by $N$ and leave $s$ unchanged.
In these variables the terms multiplied by $L$ in the original evolution
are bounded on fixed state balls by a constant times $LN$. At $L=0$ the
scaled trajectory is uniformly bounded since $s=b$ and the scaled controls
have $L^1$ norms at most one. On the ball one unit larger, the zero-length
vector field has an integrable Lipschitz majorant of bounded integral.
Gronwall up to first exit bounds the difference by $O_E(LN)$, precluding
exit for small $\epsilon$. This constructs the ratio solution throughout
the interval since exponentiating its first ratio gives a nonzero first
component. In particular $|r|+|h|=O_E(N)$ and $s-b=O_E(LN)$.
Integrating the first and third state equations with their fixed endpoints
now gives
$$
 \left|\int_0^1 w\,dt-w_*\right|=O_E(LN^2).
$$
For the third equation use $\int Q(s-b)=O_E(LN^2)$ and $rh=O_E(N^2)$.
Since $w_L=w_*+O_E(L)$ in norm and $w_*$ is constant, the required
inner product is $O_E(LN^2)$, completing the proof.

The control profiles also have a simple shape. Applying the state and
multiplier equations once more upgrades analytic dependence from $H^1$
to $H^2$ and then $H^3$ by the one-dimensional product rule. Thus the
first control expansion holds in $C^2$. Its leading curvatures are
$-2La^2(4+2b^2)$ for $Q$ and $-8La^2|b|$ for $\operatorname{sign}(b)P$.
For sufficiently small lengths both signed profiles are positive and
strictly concave with unique maxima at the midpoint.
