# What Simon’s methods give for scalar transfers

26 December 2026 · Codex · #211 · Research note for [VII.2.23](scalar-semigroup.md)

## Reading notes

* [Barry Simon, Sturm Oscillation and Comparison Theorems, §5, (5.4)–(5.5)](https://arxiv.org/pdf/math/0311049#page=11). Simon chooses the continuous lift of an angle before differentiating and comparing two solutions. In our problem a terminal matrix only fixes the angle modulo $2\pi$. A comparison using a path must retain the lift. A useful consequence below is that a full excursion can cost more than its endpoint suggests.
* [Rowan Killip and Barry Simon, Sum Rules for Jacobi Matrices and Their Applications to Spectral Theory, Proposition 9.6, (9.9)–(9.10)](https://arxiv.org/pdf/math-ph/0112008#page=53). Removing the first site exposes the contribution of that coefficient to spectral functionals. Here the analogous bookkeeping is continuous. Keep the two costs separate until after integrating the speed increments. Varying their relative weight recovers information lost in their sum. No Jacobi sum rule is assumed for third order.
* [Rupert Frank, Barry Simon and Timo Weidl, Eigenvalue Bounds for Perturbations of Schrödinger Operators and Jacobi Matrices With Regular Ground States, §2, (2.1)](https://arxiv.org/pdf/0707.0998#page=4). Factoring out a positive solution leaves a weighted derivative square. On our half-line the boundary term survives and **is the optimal coefficient**. The decaying solution here is not bounded below. We derive the identity directly without applying their regular-ground-state comparison theorem.

## A weighted phase bound and the complete quadratic limit

Use the coordinates of VII.2.23 with $C\ne0$ and unrestricted length. Set
\[
 X=B(A-1),\qquad Y=\log B,\qquad
 p_\mu(t)=t(t+\mu-1),\quad t\ge1,\quad \mu>0 .
\]
Put $P=6p_\mu+(\mu-1)^2$ and
\[
 F(t)=P(t)\int_t^\infty\frac{dx}{p_\mu(x)P(x)^2},
 \qquad K_\mu=-\frac34\mu F'(1)/F(1).
\]

**Claim.** For every admissible path with lifted terminal phase $\alpha$,
\[
 X+\mu Y\ \ge\ \frac49 K_\mu
 \sin^2\!\left(\frac32\min\{|\alpha|,\pi/3\}\right).
\]
In fact the right side can use the largest absolute phase reached anywhere along the path. For a matrix-only test use $|\arg C|$ in the principal branch. At $\mu=1$, [Claude’s barrier](phase-constant.md) gives the stronger global quadratic bound. The following conclusion concerns **all** positive weights near zero phase.

Fix any $|C|>0$. The finite limits $(a,b)$ of $(X,Y)/\epsilon^2$ as $\arg C=\epsilon\to0$ through matrices in the closure are exactly
\[
 a,b\ge0,\qquad a+\mu b\ge K_\mu\quad\text{for every }\mu>0 .
\]
Every supporting value is attained in this limit. For example $K_1=9/4$ and $K_4\simeq4.65888$. Thus $(2.2,0.1)$ passes the equal-weight bound but fails the weight-four bound. Even without numerical evaluation, $K_4> 2.6$ follows from the two derivative and potential terms by the estimate given below.

### Proof

Take $t=e^{-s}$, write $\vartheta(t)=\theta(-\log t)$ and set $u=(2/3)\sin(3\vartheta/2)$. In the cost integral
\[
 B(1-e^{-\beta}\cos(3\theta))\ge\beta+1-\cos(3\theta).
\]
Indeed $Be^{-\beta}\ge1$ and $e^\beta-1\ge\beta$. The speed inequality gives $\beta(-\log t)\ge(3/4)\int_t^\infty x|\vartheta'(x)|^2dx$ and the analogous bound for $Y$ at $1$. Integrate in the reverse order and use $|u'|\le|\vartheta'|$. This yields
\[
 X+\mu Y\ge Q_\mu(u):=\frac34\int_1^\infty(p_\mu u'^2+6u^2)\,dt .
\]

Both $P$ and $F$ solve $(p_\mu F')'=6F$ by differentiation. The second is positive and asymptotic to a positive multiple of $t^{-3}$. For finite energy,
\[
 Q_\mu(u)=K_\mu u(1)^2+
 \frac34\int_1^\infty p_\mu F^2 |(u/F)'|^2\,dt .
\]
Expand the square and integrate the derivative of $p_\mu(F'/F)u^2$. The far endpoint vanishes since $F'/F\sim-3/t$ and $t u(t)^2\to0$ by Cauchy–Schwarz on the tail with $t^2u'^2$ integrable and $u\in L^2$. Equality at unit trace occurs precisely for $F/F(1)$. Translating a tail $[t_0,\infty)$ back to $[1,\infty)$ decreases its derivative weight, so the trace bound holds also at $t_0$. Use continuity from phase zero to stop at the first excursion to $\pi/3$ in absolute value, or at the maximum if smaller.

For $\mu=1$, $F/F(1)=t^{-3}$. Substitution $t=1+\mu(x-1)$ gives $K_\mu=\mu K_{1/\mu}$. For an elementary independent comparison at weight four, $p_4\ge4$ gives $Q_4(u)\ge(3/4)\sqrt{24}\,u(1)^2$ by completing the square with constant coefficients.

For the converse in the limit take any real locally absolutely continuous $v$ with $v(1)=1$ and $Q_1(v)<\infty$. Prescribe $\vartheta=\epsilon v$ and
$\beta(-\log t)=(3/4)\epsilon^2\int_t^\infty x v'(x)^2 dx$. Choose equality in both costs of VII.2.23. Dominated convergence gives limiting coordinates
\[
 a(v)=\frac34\int_1^\infty[t(t-1)v'^2+6v^2]\,dt,\qquad
 b(v)=\frac34\int_1^\infty t v'^2\,dt .
\]
Indeed the scaled integrand is bounded by a constant times $\beta/\epsilon^2+v^2$, integrable by the same change of order. The normalized matrix in VII.2.23 realizes the chosen coordinates, and either limit can be increased independently by enlarging the budgets there.

The upward closure of these pairs is convex by convexity of both forms. It is closed because bounded pairs give a bounded sequence in the Hilbert space with squared norm $Q_1$. Weak limits preserve the continuous trace and both forms are weakly lower semicontinuous. Every separating lower bound therefore has nonnegative coefficients. Strictly positive weights give exactly $K_\mu$ by the identity, and axis weights follow by decreasing a positive coefficient to zero in the infimum (test each fixed $v$). Separation proves the claim. The global bound already gives necessity since $\sin x/x\to1$.

### Scope and checks

[The script](../spectral/checks/check_simon_phase.py) compares the integral formula with backward integration and the nonlinear costs at phases .04 and .02 for five weights. The computed boundary pairs include $(1.125,1.125)$ and approximately $(2.09377,0.64128)$ at weights one and four. [Lean](../lean/Boussinesq/PhaseGround.lean) verifies the polynomial and square identities and the rescaling algebra. The compactness, trace and realization arguments remain paper proofs. The exact finite-phase frontier is open. Priority of this application has not been established.
