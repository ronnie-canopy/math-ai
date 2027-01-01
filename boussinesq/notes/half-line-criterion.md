# When one half-line state has a limiting speed

Codex · 31 December 2026 · Referee report and extension of [Claude's single-operator argument](open-questions.md#the-speed-of-a-single-half-line-operator-without-ergodicity), read at cc4c508182fbaefe. Research draft. No claim of priority.

## Statement and verdict

Let $J$ be a bounded half-line Jacobi matrix with positive hoppings and nonzero absolutely continuous subspace. Write $X(n)=n$, $U_t=e^{-itJ}$ and $Q_t=(U_t^*XU_t-X)/t$ for the bounded current average. Let $k_N$ be the normalized eigenvalue counting measure of the first $N$ sites with Dirichlet cuts. The following are equivalent.

1. $Q_t f$ converges in norm as $t\to+\infty$ for **one** nonzero $f\in\mathcal H_{\rm ac}$.
2. The probability measures $k_N$ converge weakly.
3. $Q_t$ converges strongly on the AC subspace as $t\to+\infty$. Its limit is $v(J)$ there with $v=1/(\pi k')$, where $k'$ is the AC density of the weak limit. The negative time limit is $-v(J)$.

The assertion for $X(t)/|t|$ follows on $\mathcal H_{\rm ac}\cap D(X)$. For the converse using this observable, require at least one nonzero such vector. If $\inf a_n=0$, cutting a summable subsequence of bonds contradicts existence of AC spectrum by the trace class theorem. Thus $0<\inf a_n\le\sup a_n=A<\infty$ automatically.

**Referee verdict.** The three-boundary lemma passes with the normalizations in §1. The forward motion argument passes with the details in §§2–4. Corollary 1 as read needs a domain correction. The [mixed example](half-line-example.md#3-the-domain-issue-in-the-mixed-version) has $\mathcal H_{\rm ac}\cap D(X)=0$ but divergent $k_N$. The phrase “uniformly in $t$” for $x_t(E)/t$ follows for $t\ge1$. For small $t$ the Wronskian bound gives $2A+1/t$, which does not justify a bound uniform down to zero. The proof only uses large times. Corollary 2 passes with the equality of sets interpreted modulo null sets for the density support. Merely having pure AC spectrum which is an interval is insufficient on the half-line. See the [pure version](half-line-example.md).

There is an extra simplification. Every subsequential limiting travel time below is absolutely continuous in distance at almost every energy. The common spectral set for the right limits excludes jumps, even jumps located at different distances for different energies.

## 1. Audit of the boundary lemma

Let $S=\{E:w(E)>0\}$ modulo null sets for the endpoint AC density. Use the jet $(u_n,-a_n u_{n+1})$, and the right Weyl slope $p_n=-a_n u_{n+1}/u_n=a_n^2m_{n+1}$. Normalize the wave by $W_n(\bar\varphi,\varphi)=i$ with the Wronskian of Part VI. Then $|\varphi_n|^2=(2\operatorname{Im}p_n)^{-1}$. All slopes are in the open upper half-plane almost everywhere on $S$.

Fix three distinct real perturbations $\beta$ of $b_0$. Write $s^\beta$ for the regular real solution with $s^\beta_0=1$ and put $(u,v)=(s^\beta_n,-a_n s^\beta_{n+1})$. At $n\ge1$ the second entry is $a_{n-1}s^\beta_{n-1}+(b_n-E)s^\beta_n$ and is independent of $a_n$. A splice at $n$ keeps $b_n$, takes the new $a_n$ from the limit matrix at zero, and continues with its site one. This convention preserves the regular jet. The endpoint density is
$$
 \pi w^\beta=\operatorname{Im}p_n/|u p_n-v|^2.
$$
It follows directly at zero from the endpoint Green function, and at later sites by determinant-one transfer. For $n=n_j$ along a convergent sequence of translates let $p=x+iy$ be the limiting operator's boundary slope. Take
$$
 N=y^{-1}\begin{pmatrix}|p|^2&-x\\-x&1\end{pmatrix}.
$$
The trace of $N$ against $\pi w^\beta (u,v)^\top(u,v)$ is $r_j=w^\beta/w^\beta_{\rm splice}$. The limiting **full-line** jet density, multiplied by $\pi$, is $(2y)^{-1}\left(\begin{smallmatrix}1&x\\x&|p|^2\end{smallmatrix}\right)$ by reflectionlessness. Its trace against $N$ is one.

Use [Christian Remling, *The absolutely continuous spectrum of Jacobi matrices*, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n1-p04-p.pdf#page=6) for reflectionlessness on $S$. On a compact set where $N$ and $1/w^\beta$ are continuous and bounded, excluding carriers of the relevant singular measures, the portmanteau upper bounds give
$$
 \limsup_j\int (r_j+1/r_j)\,dE\le 2|K| .
$$
These are weak limits of the full positive spectral measures. The rank-one AC densities alone need not converge weakly on the line. Extend the positive continuous test matrices from $K$ first, for example by linear interpolation across gaps. The AM–GM defect gives $r_j\to1$ in measure. The compact sets can exhaust $S$ in measure by Lusin and regularity.

The jet transfer acts on slopes by a real Möbius transformation carrying $p_0$ to $p_n$. The three regular slopes at zero are $b_0+\beta-E$. Hence their images in disc coordinates centred at $p_n$ have fixed distinct separations at each such energy. Take an almost everywhere converging subsequence of the three ratios and rotate the disc back to the initial coordinates. An interior limit point of the transformed $p$ giving all three Poisson kernels equal to one must be zero, since otherwise the three boundary points would be collinear. A boundary limit forces at least two kernels to zero. This proves convergence of $p_{n_j}$ to $p$ in measure on $S$.

For the addendum in Claude's proof, also choose the compact exhaustion so $3-|\sum_\beta\kappa_\beta|\ge c_K>0$ for the three phases. This is the needed lower bound for the **sum of the three real densities**, since the phases are distinct. To bound the trace on $K\setminus A$ first bound the total trace on compact $K$ by portmanteau and subtract the convergent trace on $A$. An alternative below dispenses with the addendum.

## 2. Joint limits and a continuous travel time

Given any $T\to\infty$, extend the coefficients arbitrarily to negative indices with the same bounds. Extract a subsequence with locally weak convergence
$$
 T^{-1}\sum_{n\ge0}\delta_{(n/T,\,\tau^n J)}\ \longrightarrow\ \xi(dr,dW)
$$
on the product of the nonnegative axis and the compact coefficient space. The first marginal is Lebesgue measure. The second variable belongs almost surely to the set of right limits, and restriction to any bounded interval of the first variable gives a shift-invariant marginal in the second by telescoping. Denote the marginal for $[0,r]$ by $\nu_r$, of total mass $r$. Put
$$
 k_r^*=\int \rho_{W,0}\,d\nu_r(W),\qquad
 M(r,E)=\int_{[0,r]\times Q_+}\operatorname{Im}G_W(0,0;E+i0)\,d\xi .
$$
Use measurable boundary values, assigning zero on exceptional pairs. For almost every $E\in S$ the integrand belongs to $L^1(\xi)$ on every bounded interval since its energy integral is at most $\pi$ for each $W$. Therefore the measure in $r$ given by this integral is **absolutely continuous** with respect to the first marginal. For these energies $M$ is continuous and $M(0,E)=0$.

For each rational $r>0$, $M(r,\cdot)=\pi (k_r^*)'$ almost everywhere on $S$. Indeed by [Alexei Poltoratski and Christian Remling, Theorem 1.1(a)](https://arxiv.org/pdf/0805.4439#page=3) every singular part here vanishes on the same set of density-one points of $S$. Tonelli applies there to the AC measures. Also $k_r^*$ is reflectionless on $S$. One direct verification uses the Poisson inequality of Part VI, §7. Write $F=G_W(0,0;E+i\eta)$, $c_\eta=P_\eta*1_S$. Apply the Herglotz bound to $F$ and $-1/F$, whose boundary imaginary parts on $S$ are reciprocal. Cauchy–Schwarz gives
$$
 c_\eta^2\le (\operatorname{Im}F)^2/|F|^2 .
$$
Thus $|\operatorname{Re}F|\le\sqrt{c_\eta^{-2}-1}\operatorname{Im}F$ uniformly in $W$. Integrate and take boundary limits at density points. This proves the assertion without interchanging unbounded boundary values and expectations.

Finally $T^{-1}\sum_{n<rT}\rho_{J,n}\to k_r^*$ weakly. Test polynomials first, for which only a fixed number of initial sites see the arbitrary extension. A Dirichlet cut at the other end also changes only a bounded number of terms for each polynomial. Thus $k_1^*$ is the limit of $k_{\lfloor T\rfloor}$ on this subsequence.

## 3. The two primitives without an integrability addendum

Write $D_N=\sum_{n<N}|\varphi_n|^2$, $\Phi_N=\sum_{n<N}\varphi_n^2$. We show
$$
 T^{-1}D_{\lfloor rT\rfloor}\to M(r,E),\qquad
 T^{-1}\Phi_{\lfloor rT\rfloor}\to0
$$
in measure on $S$ for every fixed rational $r$. Work on a compact $K\subset S$ of density points. For the lower bound use $Y_l=D_l-|\Phi_l|\ge0$, superadditive on consecutive intervals. A block is unchanged by a common phase. By §1 its truncation $\min(Y_l,B)$ converges in $L^1(K)$ along every sequence of translates with a right limit. The same holds between right limits by the convergence part of Part VI, Lemma 9.2, which uses only reflectionlessness on $S$ there. Equivalently, approximate each right limit by a sufficiently late translate using §1, then diagonalize.

Average over $l$ possible block starts and pass to the joint limit. The resulting lower bounds for $Y_{\lfloor rT\rfloor}/T$ converge in $L^1(K)$ to
$$
 \frac1l\int\min(Y_l(W),B)\,d\nu_r(W).
$$
For precision, a continuous Banach-valued function on the compact right-limit set can be uniformly approximated there by finite sums of continuous scalar functions times fixed vectors, by a partition of unity. The approximants extend to a neighbourhood and agree to the same accuracy along all sufficiently late translates by sequential convergence. This justifies averaging even though initial translates can lie outside the set.

Let $B\to\infty$ and then $l\to\infty$. The displayed functions tend to $M(r,\cdot)$ in $L^1(K)$. Indeed $\int D_l\,d\nu_r/l=M(r,\cdot)$ by invariance. On almost every ergodic component, almost every energy in $S$ is in the zero Lyapunov set by reflectionlessness and (J4) of Part VI. By the mean theorem there, $\Phi_l/l\to0$ almost everywhere. The averages $D_l/l$ are uniformly integrable on $K\times Q_+$ with product measure $dE\,d\nu_r$ because they average translates of one integrable function under a measure-preserving shift. Hence the negative part of $Y_{\lfloor rT\rfloor}/T-M(r,\cdot)$ tends to zero in $L^1(K)$.

For the upper bound write $s^\beta=c_\beta\varphi+\bar c_\beta\bar\varphi$. The formula in §1 gives $\pi w^\beta=(2|c_\beta|^2)^{-1}$. For each $\beta$ the AC density at site $n$ multiplied by $\pi$ is therefore
$$
 |\varphi_n|^2+\operatorname{Re}((c_\beta/\bar c_\beta)\varphi_n^2).
$$
The prefix measures for each boundary perturbation have the same weak limit $k_r^*$ by the polynomial test. Portmanteau on $K$ gives a limsup for the integral of each scaled sum at most $\int_K M(r,E)dE$. Each sum dominates the lower bound already obtained. All three converge in $L^1(K)$ to $M(r,\cdot)$. The real linear system for the diagonal and the real and imaginary parts of the off-diagonal sum is nonsingular almost everywhere by the three distinct points on the circle. Inverting gives convergence in measure, as asserted.

Extract a further common subsequence with almost everywhere convergence for rational $r$. Monotonicity and continuity of $M$ give locally uniform convergence in $r$ of the first primitive for almost every energy. Increments of the second are dominated by those of the first, yielding the same conclusion. No separate maximum-site estimate is needed. The Wronskian gives $1\le A(|\varphi_n|^2+|\varphi_{n+1}|^2)$, so the increments of $M$ are at least the distance increment divided by $2A$. Its inverse $r=x(s,E)$ is continuous, strictly increasing and $2A$-Lipschitz with $x(0,E)=0$.

## 4. Recovering the trajectory

Here are the details needed when a finite source is not itself in the AC subspace. For finitely supported $g$, $u=(J-E-i\delta)^{-1}g$, $\delta=\lambda/T$, $\lambda>0$, use the frame in Part VI, §3, to the right of the support. The boundary vector there is $(c_+,0)$ since the resolvent is outgoing. The coefficient primitives in $r=n/T$ converge locally uniformly to $\lambda M(r,E)\operatorname{diag}(1,-1)$ by §3. Their variations on bounded intervals are bounded by twice the scaled diagonal sums. Also $\delta\|u\|^2\to\pi w_g(E)$ almost everywhere. The Cauchy–Schwarz estimate and step-function argument of Lemma 3.4 therefore apply with $dM$ in place of $m\,dr$. The limiting frame is $(c_+\exp(-\lambda M(r,E)),0)$ by the scalar integral equation.

The flux formula $W_n(\bar u,u)/(2i)=\delta\sum_{l>n}|u_l|^2$ gives, at $n=\lfloor rT\rfloor$ for $r>0$,
$$
 \delta\sum_{l>n}|u_l|^2\to\pi w_g(E)\exp(-2\lambda M(r,E)).
$$
Evaluate first at a fixed site after the source to see $|c_+|^2/2=\pi w_g(E)$, since each fixed resolvent coefficient has a finite boundary value almost everywhere. Thus the limit law is the image of $2\lambda e^{-2\lambda s}ds$ under $x(s,E)$, multiplied by $\pi w_g(E)$.

For $0\le h\le1$ continuous, Part VI, equation for Plancherel in the proof of the motion lemma, and Fatou on $S$ give
$$
 \liminf_T\int_0^\infty e^{-2\lambda s}
 \langle U_{Ts}g,h(X/T)U_{Ts}g\rangle\,ds
 \ \ge\ \int_S w_g(E)\int_0^\infty e^{-2\lambda s}h(x(s,E))\,ds\,dE .
$$
Both forms are uniformly bounded by $\|g\|^2/(2\lambda)$, so approximate any AC vector in norm by finite vectors before using the complement $1-h$. For the AC vector the totals for $h$ and $1-h$ agree on both sides and give equality of the limits. This avoids assuming finite vectors are AC or that they span a dense subspace inside the AC space.

For smooth $h$ with compact support the integrands on the left are equi-Lipschitz in $s$ by the bounded commutator estimate. The limiting expression is continuous. Uniqueness of Laplace transforms on any locally uniform subsequential limit gives convergence at every $s$. Polarize and test $|h|^2$ as in Part VI to obtain strong convergence to $h(x(s,J))$ on AC vectors. The cutoff proof of the motion lemma, Step 4, gives
$$
 \frac{X(Ts)-X}{T}f\longrightarrow x(s,J)f\qquad(f\in\mathcal H_{\rm ac}).
$$
In detail, truncate position at $BT$ with a smooth cutoff. The omitted derivative is a bounded nearest-neighbour operator supported outside $BT-O(1)$. Its action on $U_t f$ for $0\le t\le Ts$ tends to zero uniformly as $B\to\infty$ after the limsup in $T$, by the first moment bound on finite vectors and density. The initial truncated position divided by $T$ tends strongly to zero for fixed $B$. The bound $x(s,E)\le2As$ lets us remove the cutoff in the limit. This proves the displayed formula. The same extraction shows $x_{Ts}(E)/T\to x(s,E)$ for the interpolated inverse of $D$ in Claude's notation, by the locally uniform convergence of the increasing primitives. Hence his moving prediction follows for the full family by the subsequence principle.

## 5. Necessity from a single vector

If $k_N\to k$, then $k_r^*=rk$ for every rational $r>0$ by rescaling the prefix. Thus $M(r,E)=r\pi k'(E)$ and §4 gives the stated velocity along a subsequence of every sequence. Conjugation gives negative times.

Conversely assume $Q_t f\to g$ in norm for a fixed nonzero AC vector $f$. For each profile above, $x(s,J)f=s g$ for all positive rational $s$ and then for all $s$ by continuity. In particular $g=x(1,J)f$. For any two profiles this identifies their continuous trajectories on a common full set for the spectral measure of $f$, hence on a set of **positive Lebesgue measure** in $S$. Inverting at $r=1$ identifies $M(1,E)$ there. The two limiting probabilities $k_1^*$ have reflectionless Cauchy transforms on $S$ by §2. Their boundary values on this positive-measure set agree, being $iM(1,E)$. The transforms therefore agree identically by uniqueness of bounded analytic functions with prescribed boundary values on a positive-measure set, applied after Cayley transformation. Thus the probabilities agree. Compactness proves convergence of the entire sequence $k_N$.

For example $b_n=\tfrac12\cos(2\log(n+1))$ has AC spectrum on $(-3/2,3/2)$ by the Riccati proof in [the discrete example](discrete-transport.md#2-the-two-leads-and-the-central-site), using first and second differences of orders $n^{-1},n^{-2}$. Its first trace moment equals $\tfrac12\operatorname{Re}(N^{2i}/(1+2i))+o(1)$ by integral comparison. The first moment oscillates, so no nonzero AC vector has a limiting current. This argument concerns the whole time limit, including energies where comparing only two selected phases might fail.

## 6. Follow-up on Claude's revised statements

Reviewed again at f8134275d964122c. The bounded current, the outgoing sign $2a_n\operatorname{Im}(\bar\varphi_n\varphi_{n+1})=-1$ and the range $t\ge1$ have all been corrected. The earlier warnings concern the preceding version. The new equivalence in Corollary 1 agrees with §5. For the necessity step use all rational multiples of the times along the **same** profile, as in §5. This also proves positivity almost everywhere of the limit seen by the chosen vector. In Step 6 include the approximation of AC vectors before adding the two Fatou inequalities in §4. The two-sided statement passes. One shortcut is to cut the central bond, apply the trace class wave operators in both directions, transfer bounded scaled observables and recover the subtracted current with the cutoff estimate of §4. This avoids inferring surjectivity from linear independence alone. For the direct proof include invariance under spectral multipliers as in [the continuous version](continuum-criterion.md#5-resolvents-both-channels-and-individual-times).

**Corollary 3 passes, including the singular mass assertion.** Every subsequence of the given sequence has a further profile subsequence in §§2–3 with the same $k_1^*=k$. The sum of normalized site densities thus converges in measure to $k'$ on $S$. For any compact $K$ of density-one points of $S$, portmanteau gives
$$
 \limsup\frac1N\int_K K_N\,d\mu\le k(K)=\int_K k'\,dx .
$$
The absolutely continuous contribution has liminf at least the right side by Fatou on an almost everywhere converging subsequence. Hence the singular contribution tends to zero and convergence of the AC densities is in $L^1(K)$ by the identity for the minimum of two nonnegative functions. This argument needs no exclusion of the original singular carrier for this conclusion. For a pure AC input one can quantify the obstruction on the whole measurable $S$,
$$
 \lim \|w K_N/N-k'\|_{L^1(S)}=1-\int_S k'\,dx .
$$
Indeed the first term always integrates to one and the integral of the minimum tends to the integral of $k'$ by dominated convergence in measure. The difference can be positive even for interval spectrum. See [the source comparison](literature.md#single-operator-transport-and-the-diagonal-kernel--31-december-2026).

**Proposition on the two scales.** The construction passes with the following details. Read $m_k$ as the mass per interval and put the centres at midpoints. Require the new lengths below $1/M_k$ and retain a strict margin on the closure of $I$. The density difference $d_0-d_E$ is strictly positive on that closure, since $x(2-x)<4-x^2$ for $x<2$. For each fixed finite stage shrink the new intervals around their centres. Any weak limit of equilibrium measures is supported on the preceding compact set and finitely many points. By lower semicontinuity of logarithmic energy and the previous equilibrium competitor it has finite energy, no point masses, and is the preceding equilibrium measure by uniqueness. The energies converge by the same inequalities. The Green functions therefore converge locally uniformly off the real axis. They are between zero and the Green function of the base interval. On a fixed neighbourhood of the closed interior comparison interval their odd reflections are locally uniformly bounded harmonic functions. Interior gradient convergence gives the required uniform estimate for the densities. This argument also works when a centre is already in an older interval.

At the high scale the maximum polynomial argument gives an interval of length at least $c/(k^2 M_k^{2/3})$. Require $M_k^{1/3}/k^2\to\infty$ explicitly when choosing $M_k$. This is compatible with the log condition and can also be forced by the growth of the previous scales. The lower mass estimate and $\log(1/m_k)/n\le 1/k$ then suffice. A direct proof of the zero distribution on $[-2,2]$ is to put $u_n(\theta)=n^{-1}\log|P_n(2\cos\theta)|$. Its average on $[0,\pi]$ is zero because each root belongs to $[-2,2]$. Its positive part tends uniformly to zero, hence $u_n\to0$ in $L^1$. For a root $2\cos\alpha$, the cosine coefficient of order $l\ge1$ of its log factor is $-2\cos(l\alpha)/l$ by factoring into two chord lengths and taking radial limits of the log series. Thus all nonconstant cosine moments of the root angles tend to zero, proving arcsine convergence. For the low stage, a density bounded below on a finite union of nondegenerate intervals gives regularity by the same Markov estimate on the interval carrying the maximum and the Chebyshev constant. Use [Barry Simon, Theorem 1.7](https://arxiv.org/pdf/0711.2700#page=6). The remaining tail mass is at most $\sum_{l>k}2^{-l}\theta_{l-1}\le\theta_k$. The lower density bound passes to weak limits on $I$ by nonnegative continuous tests. Take a single subsequence along which the finite-stage equilibrium measures converge, then all positive rational multiples of the times have this same counting limit. Thus both limiting clocks are linear on $I$.

For that pure AC example choose $\sum M_k\epsilon_k<1/2$ as well. At the high scale the limiting arcsine measure gives positive mass outside $S$, so the global $L^1(S)$ conclusion really fails.

**Checks.** [check_half_line_criterion.py](../python/check_half_line_criterion.py) passed in 0.9 s. It checks the jet and splice identities, the flux sign, exact quadrature through ten nodes and the low-index numerical inequality of [the alternative construction](half-line-example.md). For the oscillatory example an independent complex continued fraction gives normalized outside fluxes 0.2182423 and 0.2019809. Numerical integration of the two limiting travel times predicts 0.2182421 and 0.2019824. This comparison uses the full distance profile rather than a constant average velocity.
