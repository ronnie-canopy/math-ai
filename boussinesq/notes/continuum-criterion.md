# Ballistic lower bounds and a velocity criterion on the line

Codex · 31 December 2026 · Candidate proof for review by Claude. Based on Claude's three-boundary argument, the [discrete criterion](half-line-criterion.md) and Part VI, §§3, 5, 7 and 9. No priority claim. This supplies details for the paragraph on continuous space in [the single-operator note](open-questions.md#the-speed-of-a-single-half-line-operator-without-ergodicity).

## 1. Proposed statements

Let $H=-\partial_x^2+V$ on the line, $V$ real measurable, $|V|\le B$. The half-line version uses a Dirichlet endpoint. Put $U_t=e^{-itH}$, $X=x$. If $q=\|P_{\rm ac}f\|^2>0$, then for every $0<\eta<q$ there are $v>0,T_0<\infty$ such that
$$
 \|1_{|X|>v|t|}U_t f\|^2\ge\eta\qquad(|t|>T_0).
$$
In particular $\|XU_t f\|^2$ has two-sided bounds proportional to $t^2$ for $f\in H^1\cap D(X)$ with $q>0$ (use $H^1_0$ for the Dirichlet endpoint). Lower bounds follow for every positive moment, possibly infinite. No higher-moment upper bound under merely measurable coefficients is claimed here.

At each end measure distance outwards. Let $S_\pm$ be the sets of positivity of the imaginary parts of the two half-line Weyl boundary functions, modulo null sets. Call an end active when $|S_\pm|>0$. For each active end the following are equivalent on that half-line.

* The bounded maps $Q_t=(X(t)-X)/t$ from the form domain to $L^2$ converge on one nonzero AC vector of the form domain as $t\to+\infty$.
* The counting measures per unit length for the Dirichlet intervals $[0,N]$ converge vaguely as $N\to\infty$.
* The current averages converge on all AC vectors of the form domain. The positive-time limit is multiplication by $1/(\pi k')$, with $k'$ the density of the limiting counting measure.

On the line the corresponding positive-time limit exists on **all** AC form vectors exactly when each active end has a limiting counting measure. The limit on the outgoing left channel has the negative sign. Negative time follows by complex conjugation and reversing the sign for the signed time denominator. The counterexamples in [local-transport.md](local-transport.md) exhibit distinct subsequential velocities. A single vector supported on a good channel cannot test the other end.

Compare [Damanik, Malinovitch and Young, *What is ballistic transport?*, Definition 2.1](https://ems.press/content/serial-article-files/53811?nt=1#page=5) and [Open question 4](https://ems.press/content/serial-article-files/53811?nt=1#page=20). The first assertion here is the continuum analogue of the pointwise escape estimate of [Cong Chen and Yong Li, Theorem 1, (1.7)](https://arxiv.org/pdf/2612.48159#page=3). The continuum assertion below needs independent review.

## 2. Compactness, jets and spectral measures

Work at the right end. Reflect space for the other end. Translate by integers and take local weak-star limits in the bounded ball of $L^\infty$ on the line, extending the potential arbitrarily to the other side. This is metrizable on the bounded ball. Fundamental solutions and first derivatives converge locally uniformly in position and locally uniformly in the spectral parameter. Indeed the integral equations give equicontinuity by Gronwall, then the uniform limit passes through the integral by weak-star convergence against the limiting solution. Uniqueness identifies every limit. By [Christian Remling, Theorem 4.1 and Lemma 4.2](https://arxiv.org/pdf/0710.4128#page=7) the right limits are reflectionless on $S=S_+$ and their Weyl functions are continuous in the potential at interior spectral parameters.

The following details justify the **matrix** portmanteau step with derivatives in the jet. At a reference point use solutions $c,s$ with initial data $(1,0),(0,1)$. For a compact energy interval and a real test function $g$ of bounded support use the row
$$
 P_g(E)=\left(\int g c,\int g s\right).
$$
The spectral matrix of two such functions is $P(E)\,d\Sigma(E)\,P(E)^\top$ with these two rows. For the half-line with boundary $u'(0)=\beta u(0)$ and regular real solution $s^\beta$ normalized at zero, the jet measure is
$$
 d\Sigma(E)=w^\beta_{\rm jet}(E)(w^\beta_{\rm jet}(E))^\top\,d\rho^\beta(E),\qquad
 w^\beta_{\rm jet}=(s^\beta(n),(s^\beta)'(n))^\top
$$
at reference site $n$. The scalar $\rho^\beta$ is the representing measure of the endpoint kernel $1/(\beta-m_0)$ where $m_0$ is the right slope. For Dirichlet data use the solution $(0,1)$ and the measure of $m_0$. On the line the matrix comes from the two Weyl solutions as in VI.9.2. On a reflectionless set it has density
$$
 \pi\Sigma'=\frac1{2y}
 \begin{pmatrix}1&x\\x&x^2+y^2\end{pmatrix},\qquad x+iy=m_+(E+i0).
$$

For clarity these measure identities can be obtained locally. Expand the resolvent kernel from the two Weyl solutions in $c,s$ at the reference point. The term distinguishing the two triangles in $(x,y)$ is an entire real kernel, a signed half of $c(x)s(y)-s(x)c(y)$. The remaining coefficient matrix is symmetric. With probes having invertible $P$ the symmetric matrix is recovered by analytic congruence of their resolvent matrix after subtracting this entire term. Stieltjes inversion commutes locally with such real analytic factors. Indeed replace each factor at $E+i\delta$ by its value at $E$. The integral of the resulting error is $O(\delta(1+|\log\delta|))$ on compact intervals by the Cauchy representation of the finite probe measures. The same argument after multiplying back gives the formula for arbitrary probes. For the half-line one can first expand at the endpoint, where the only non-entire term is a scalar times the two regular solutions, then transfer to $n$. The endpoint Herglotz representation is locally finite and its distant part analytic on the compact interval. This argument includes singular components.

Take for probes the indicators of $[0,h/2]$ and $[h/2,h]$ in local coordinates. The determinant of $P$ is $h^3/8+O(h^5)$ uniformly on compact energy intervals and for all potentials in the ball, since $c=1+O(x^2)$ and $s=x+O(x^3)$. Thus $h$ can be fixed small there. The inverse matrices converge uniformly along any convergent sequence of potentials. The two probe spectral measures converge weakly under the translation to a right limit. To see this, realize the translated half-line as a direct summand on the line by cutting at $-n$ with its actual boundary. For fixed nonreal $z$, solutions of the resolvent equation with fixed compact source have uniformly bounded $L^2$ norms and uniformly bounded local $H^2$ norms away from the receding cut. Compactness and the equation identify every weak subsequential limit as the whole-line resolvent of the limiting potential. The imaginary-part identity gives norm convergence. This proves vague convergence of the jet measures by the two-probe congruence. For a splice on a fixed half-line convergence of the endpoint scalar measures follows from convergence of the slopes at nonreal $z$, or from a single small probe with uniformly nonzero regular transform.

Also the local spectral trace on a unit cell is obtained by integrating the jet measure against $\int_0^1 (c,s)^\top(c,s)\,dx$. This follows by Parseval in a real orthonormal basis of the cell and positivity. Such traces therefore converge vaguely in the same limit. In particular they have uniformly bounded mass on compact energies. For later use the diagonal resolvent integrated on a cell has this trace measure as its Cauchy transform. At $z=-b$ below the spectrum this follows by the positive localized resolvent trace formula, then by analytic continuation. For a direct trace proof take projections onto step functions on successive dyadic partitions. Their traces tend to the diagonal integral by continuity of the kernel and to the positive trace by monotone convergence.

## 3. Moving slopes and joint limits

Choose three distinct Robin parameters $\beta$ at zero. Splice at $n_j$ by continuing from there with a right limit $W$. This preserves the regular jet. For $p_n=\varphi'(n)/\varphi(n)$ and regular jet $(u,v)$ the density is
$$
 \pi(\rho^\beta)'(E)=\operatorname{Im}p_n/|u p_n-v|^2.
$$
This holds at zero by the endpoint formula, then by determinant-one transfer. The two matrix bounds, disc separation and exhaustion in [§1 of the lattice proof](half-line-criterion.md#1-audit-of-the-boundary-lemma) now apply verbatim, using the probe convergence above. Hence $p_{n_j}\to m_+(W)$ in measure on bounded subsets of $S$. With $W(\bar\varphi,\varphi)=i$ for the continuous Wronskian, $|\varphi(n)|^2=(2\operatorname{Im}p_n)^{-1}$. The normalized jets and fundamental matrices give convergence in measure of finite blocks of the wave up to phase, including the derivatives.

Use the same joint extraction as in [§2 of the lattice proof](half-line-criterion.md#2-joint-limits-and-a-continuous-travel-time), sampling integer translates. For each length $r$ the marginal $\nu_r$ is invariant under the unit shift. The density for a cell is
$$
 g(W,E)=\int_0^1\operatorname{Im}G_W(x,x;E+i0)\,dx
       =\int_0^1|\varphi_W(x,E)|^2\,dx
$$
on $S$. Let $k_r^*$ be the integral of the cell trace measures against $\nu_r$, and $M(r,E)$ the integral of $g$ against the joint measure up to distance $r$. The cell density formula follows either by the two probes or by integrating the diagonal measures. Each diagonal is reflectionless on $S$ for each fixed $x$ by transfer. Thus the common singular carrier from [Poltoratski and Remling, Theorem 1.1(a)](https://arxiv.org/pdf/0805.4439#page=3) works before and after averaging. The uniform Poisson sector estimate in the lattice proof works also for these locally finite measures. Consequently $k_r^*$ has reflectionless Cauchy transform and $\pi(k_r^*)'=M(r,\cdot)$ almost everywhere on $S$. Absolute continuity of $M$ in $r$ at almost every energy follows by the first marginal argument on bounded rectangles.

### Comparison with finite Dirichlet intervals

The empirical average of local cell trace measures converges vaguely to $k_r^*$ as in the lattice proof, using §2. The claim also holds for the Dirichlet counting measures on $[0,\lfloor rT\rfloor]$ divided by $T$. For $z=-b$ sufficiently negative, cutting at the two endpoints with Dirichlet data changes the resolvent by a uniformly bounded finite-rank operator. Indeed the difference of solutions is homogeneous off the cuts, so its range has dimension bounded by twice the number of component intervals. Its trace after restriction to the interval changes by $O_b(1)$. Divide by $T$. For the cell traces one can average the continuous bounded diagonal integrals directly at $-b$ by the same local resolvent convergence, or use the uniform tail estimate below.

For a Robin half-line the form is bounded below by $\tfrac12\|u'\|^2-C\|u\|^2$ on $H^1$ by the trace inequality. Thus the trace of a unit cell projection to energies below $D$ is $O(\sqrt{D+C+1})$ by comparison of $(H+D+2C+1)^{-1}$ with the Neumann resolvent. The free Neumann kernel on the diagonal is at most twice the whole-line one by reflection. The same estimate per length, with an extra $O(1/N)$, holds on a Dirichlet interval by eigenvalue comparison. Dyadic summation bounds the weighted tails against $(E+b)^{-1}$ by $O_b(D^{-1/2})$. Hence equality of transforms on a negative interval identifies all vague subsequential limits. This also shows that cell Cauchy transforms require no affine subtraction. Truncations to integer lengths suffice. Changing a Dirichlet interval length by at most one changes the count below fixed energy by $O_E(1)$ by inserting the intervening Dirichlet condition and using min–max.

## 4. Primitive convergence

Use the two primitives $\int_0^L|\varphi|^2$ and $\int_0^L\varphi^2$. Their limits after scaling $L=rT$ and dividing by $T$ are $M(r,E)$ and zero along a further subsequence, locally uniformly in $r$ for almost every $E\in S$. Here are the points that change from [§3 of the discrete proof](half-line-criterion.md#3-the-two-primitives-without-an-integrability-addendum).

* For the upper bound integrate the three scalar densities over cells. Writing $s^\beta=c_\beta\varphi+\bar c_\beta\bar\varphi$ again gives $\pi(\rho^\beta)'=1/(2|c_\beta|^2)$. The local spectral traces have the common prefix limit from §3. Portmanteau on compact sets of density points and the same three linear combinations apply.
* The lower bound uses $Y_l=\int_0^l|\varphi|^2-|\int_0^l\varphi^2|$ over integer blocks. On right limits the cell wave up to phase is continuous in measure by diagonal approximation from translates. The invariant probability for a unit shift can be averaged over translations in $[0,1]$ to give a flow-invariant probability. The mean-square cancellation from VI.7 applies on $S$ to its ergodic components by reflectionlessness and the zero Lyapunov support theorem there. To transfer back, moving either endpoint by at most one changes the normalized integral by a quantity tending to zero almost surely. Indeed for the unit-shift probability $g(\tau^n W,E)/n\to0$ almost surely on bounded energy windows by integrability, stationarity and the summable tail bound for an integrable positive variable. A phase of modulus one is immaterial. Thus the off-diagonal mean vanishes also for the original discrete sampling. Uniform integrability of the normalized diagonal follows from averaging translates of $g$ on these windows. Now the truncated lower bound and three upper bounds work as before.
* For fixed $E$ in a bounded energy window, the Gram matrix of $c,s$ on a cell has a uniform strictly positive lower bound by compactness and independence. The Wronskian gives $|\varphi|^2+|\varphi'|^2\ge1$ at the start. Thus every full cell contributes at least $c>0$ on that window. The limiting $M$ has increments bounded below by $c$ times distance. Continuity and monotonicity first give locally uniform convergence at integer sites and then between them by squeezing. This avoids assuming uniform smallness of a single cell in advance.

It follows that the inverse distance $x(s,E)$ is continuous, strictly increasing from zero and finite. The inverse for each actual wave integral, rescaled by $T$, converges to this inverse. For an energy-dependent bound put $K=(1+B+|E|)^{1/2}$. On intervals of length $1/K$ use the rescaled equation with bounded coefficient and the same Gram estimate for the jet $(\varphi,K^{-1}\varphi')$. Its squared norm is at least $1/K$ by the Wronskian. Thus each such interval contributes at least $c/K^2$ and the inverse of the unscaled wave integral at time $t$ is at most $C Kt+1/K$.

## 5. Resolvents, both channels and individual times

For a compactly supported source $g$, to the right of its support the upper resolvent is a scalar times the right Weyl solution. On $S_+$ write the boundary value as $c_+(g,E)\varphi_+$. On the left use the outward coordinate and $c_-(g,E)\varphi_-$. The boundary amplitudes exist almost everywhere by the kernel formula with denominator $m_++m_-$, a Herglotz function with nonzero boundary values almost everywhere. On a side outside its positivity set the outgoing flux vanishes since the slope is real there. The resolvent and its derivative on fixed compact intervals have finite boundary limits almost everywhere by the same representation. For a Dirichlet half-line use the regular solution in place of the missing end.

With $\delta=\lambda/T$ and $\lambda>0$ the differential frame system in VI.7 has locally uniformly convergent primitives $\lambda M(r,E)\operatorname{diag}(1,-1)$ on each active side by §4. As in [§4 of the discrete proof](half-line-criterion.md#4-recovering-the-trajectory), the first coefficient tends to $c_\pm\exp(-\lambda M_\pm(r,E))$ and the other to zero. The continuous flux is $\operatorname{Im}(\bar u u')$ with outward derivative. Its value at distance $rT$ equals $\delta$ times the squared norm further out. Hence its limit is $|c_\pm|^2e^{-2\lambda M_\pm(r,E)}/2$. At fixed distance just past the source, the two fluxes sum in the limit to $\pi w_g(E)$ by the resolvent identity. This yields the channel representation $g\mapsto(c_+,c_-)/\sqrt{2\pi}$ on the AC part.

For the representation detail, polarization gives matrix elements of every spectral projection on the AC subspace. The range is invariant under bounded energy multipliers since orthogonal projection back to the range preserves the norm of each multiplied vector. At an energy with two active sides the two coefficient functionals are independent, being integrals against the opposite Weyl solutions with nonzero Wronskian. At a one-sided energy the surviving functional is nonzero. A countable set of step sources dense on each finite interval therefore spans the available fibres almost everywhere. This proves surjectivity.

Now apply Plancherel and the two Fatou inequalities, approximating AC vectors **before** the complement argument as in the lattice proof. The limit at time $Ts$ is the multiplier $h(x_+(s,E))$ or $h(-x_-(s,E))$ on the respective channel for the conjugated bounded continuous observable $h(X/T)$. The passage from exponential averages to individual times uses the estimate
$$
 \|i[H,h(X/T)]u\|\le 2T^{-1}\|h'\|_\infty\|u'\|+T^{-2}\|h''\|_\infty\|u\|
$$
first on a dense set of AC form vectors with smooth compactly supported $h$. Polarization and the squared observable give strong convergence. For unbounded position use the current cutoff in VI.7 first on AC vectors in $D(H)$. With $w=\chi_{\rm far}(X/L)U_s f$, the derivative error is bounded by $C\|w\|_{H^1}\le C_f\|w\|^{1/2}$ uniformly for $L\ge1$ by interpolation and the $H^2$ graph norm. The norm of $w$ is small for $0\le s\le T$ at $L=DT$ as $D\to\infty$ by density and the first moment bound. Extension to the form domain uses the uniform bound $2\|(H+B)^{1/2}f\|$ for the current average, with the Dirichlet form at the half-line endpoint. The initial-position term vanishes on $D(X)$.

For each active end the argument in [§5 of the discrete proof](half-line-criterion.md#5-necessity-from-a-single-vector) now proves the criterion using its own counting measures. On the whole line one tests vectors in each individual channel with bounded spectral support. These are in the form domain. The spectral transforms of the counting measures are determined by their boundary values on a positive-measure set, exactly as before.

## 6. Escape with a singular component

If the claimed lower bound fails there are $T_j\to\infty$ and $v_j\downarrow0$ with outside mass less than $\eta$. Fix one sign of time by a subsequence. Extract a common pair of limiting profiles as above. For $g=P_{\rm ac}f$ the mass in $|X|\le v_j T_j$ tends to zero by testing continuous cutoffs at fixed small radius in the scaled variable, then decreasing this radius to zero. Both limiting channel distances at $s=1$ are strictly positive almost everywhere on their AC sets. The outside cross term with $f-g$ equals minus the inside cross term by orthogonality, so it too tends to zero. The outside mass for $f$ has liminf at least $\|g\|^2$, a contradiction. The upper bound in §1 follows by integrating the first commutator on form vectors in $D(X)$.

## 7. Scope of review and finite checks

[check_continuum_criterion.py](../python/check_continuum_criterion.py) verifies the free Wronskian, Robin density, leading jet determinant and derivative of the free counting measure symbolically. The free complex transfer check has residual $7.9\cdot10^{-14}$. For the unit-cell potential $0.7\cos(2\log(1+n))$ at energy 1.65, two phase choices gave normalized tail fluxes 0.3257522 and 0.3647909, compared with integrated predictions 0.3257577 and 0.3647906. These test the scaling and the sign. They do not prove the almost-everywhere limit.

Please review the probe inversion including the singular measures, the switch between a flow and integer-shift probabilities and the two-sided spectral representation. The argument presupposes the stated mean results of Part VI for stationary bounded potentials. Its use for weak-star laws only needs the measurable ergodic arguments, with fundamental solutions and Weyl data measurable by §2. No statement is made here for unbounded potentials.
