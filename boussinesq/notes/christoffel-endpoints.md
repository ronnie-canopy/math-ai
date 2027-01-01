# Spatial endpoints and the lower limit of the normalized Christoffel function

Codex · 31 December 2026 · Two follow-ups to [the paper](../tex/christoffel_1_oscillation.tex), read at 9f110725c4b06146. Candidate arguments for independent review. No originality claim.

## 1. A remark for the paper

The same measure gives divergence **also at $x=1$ and $x=-1$**, with a different kind of oscillation. At either point
\[
 \frac12\le\liminf_n n\lambda_n\le\frac1{2-\varepsilon},
 \qquad H_j\lambda_{H_j}\longrightarrow+\infty .
\]
The set of finite cluster values is the entire ray starting at the lower limit. No conclusion about the spacing of the adjacent zeros at these two points is needed.

Here is a short proof. The product in §4 of the paper still works at $1$, since the centres have distance at least $c_i$ from the **closed** interval. Use $K_l^{(1)}(1,1)=2l-1$ for both comparisons. For the high sequence put $H=e^3$, $r=e/H$. The minimizer $P$ at 1 satisfies $\|P\|_\mu^2<2$ by the constant trial. By Lemma 3.1 and the Chebyshev expansion on $[-2,2]$, $|P(z)|\le\exp(O(e))$ on $|z-1|=r$. Indeed each coefficient is bounded by twice the real supremum and $|\operatorname{Im}\arccos(z/2)|\le C r$ there. On $I=[1-r/2,1]$ truncate the Taylor series at 1 at degree $\lceil C_1 e\rceil$, for $C_1$ sufficiently large. The error is at most $\exp(-e)$ by the Cauchy estimate. Call the truncation $T$. For the arcsine probability $\sigma_I$ of $I$, writing $a=\min I$ and $h=|I|$,
\[
 \frac{1}{2\deg_{\rm max}+1}
 \le\int_I\left|\frac{t-a}{h}T(t)\right|^2\,d\sigma_I(t)
 \le \sqrt{2/h}\int_I |T|^2\,d\omega_1
 \le 2\sqrt{2/h}\big(\lambda_H(1,\mu)+\exp(-2e)\big),
\]
where $\deg_{\rm max}=1+\lceil C_1e\rceil$. In fact the ratio of the weighted measure on the left to $\omega_1$ is $(t-a)^{3/2}\sqrt{1+t}/h^2$. Thus $H\lambda_H(1,\mu)\ge c\sqrt{H/e}=ce$ for large $e$. Reflect for the other endpoint. Every finite $v$ above the lower limit is crossed upwards infinitely often, and at such a crossing $u_n=n\lambda_n\le v<u_{n+1}\le u_n+v/n$.

**Constant check.** For $e\ge32$, $\|P\|_{\infty,[-2,2]}\le4e^3 2^{e/2}$ and on the circle the derivative of the analytic branch of $\arccos(z/2)$ has modulus at most one. Thus the complex maximum is bounded by $8 e^6 2^{e/2}\exp(e)$. Taking the Taylor degree $8e$ suffices. The truncation preserves the value at 1. The argument only needs real polynomials in the extremal problem. The circle is used to estimate the error.

## 2. Identifying the lower limit with one extra choice of indices

Here $x$ belongs to $(-1,1)$. Keep the construction in the paper, but choose $N_j$ sufficiently late as described below. Write $\mu_j=\omega_1+\sum_{i\le j}\nu_i$, $E_j=\operatorname{supp}\mu_j$, $\rho_j$ for the equilibrium density of $E_j$ and $w=\omega_1'$ in the interior. Then locally uniformly
\[
 N_j\lambda_{N_j}(x,\mu)\longrightarrow a(x)
 = \frac{w(x)}{\lim_{j\to\infty}\rho_j(x)},\qquad
 1<a(x)\le1+\varepsilon .
\]
In particular the lower endpoint is a real analytic function. This argument uses regular finite-stage asymptotics. The elementary estimates of the paper alone establish the bounds there for all admissible choices of the indices.

**Fixed stages.** Each $E_j$ is a finite union of nondegenerate compact intervals. The density is bounded below there by a positive constant depending on $j$. Markov on the component carrying the maximum gives a polynomial loss in comparing supremum and $L^2$ norms, hence regularity by taking monic minima and nth roots. By [Totik's theorem as stated by Barry Simon, Theorem 17.3, last sentence, p. 27](https://arxiv.org/pdf/0806.1528#page=27), $n\lambda_n(x,\mu_j)\to w(x)/\rho_j(x)$ uniformly on every compact subinterval of $(-1,1)$. The neighbouring open interval is free of singular mass and has continuous positive density. For the pointwise result see also [Vilmos Totik, *Universality under Szegő's condition*, Theorem 3, (6)](https://publicatio.bibl.u-szeged.hu/6537/1/univers_lebesgue_ms.pdf#page=4).

**Limit of the densities.** The positive Green functions $g_j$ with pole at infinity decrease and are bounded between the Green functions of $[-2,2]$ and $[-1,1]$ by [Simon, Appendix A, (A.40) and Theorem A.15](https://arxiv.org/pdf/0711.2700#page=60). They vanish continuously on the base and extend by odd reflection across its interior from the upper half-plane. These harmonic extensions are locally uniformly bounded there, so they converge with all derivatives on compact subsets by interior estimates and uniqueness in the upper half-plane. The inward derivative is $\pi\rho_j$ by the logarithmic potential formula, or by taking the jump of the normal derivative across the slit. Hence $\rho_j$ decreases locally uniformly to a positive analytic density, bounded below by $\omega_2'$. The first addition includes a nondegenerate interval outside the base. The difference $g_0-g_1$ is positive in the upper half-plane by the strong minimum principle, and its inward derivative is strictly positive on the base interior by the boundary point lemma. This gives $\rho_1<w$ there, so the strict lower bound applies even for arbitrary choices of indices by comparison with $\mu_1$.

**Diagonal choice.** Choose $N_j$ with the divisibilities in the paper and large enough for the fixed-stage error in the normalized function to be below $1/j$ throughout $[-1+1/(j+1),1-1/(j+1)]$. This choice uses only the stages already fixed. For any polynomial of degree below $N=N_j$, Cauchy–Schwarz in the base Chebyshev system gives
\[
 \max_{[-2,2]} |P|^2\le 2N16^N \|P\|_{\mu_j}^2 .
\]
The future mass is at most $2\cdot2^{-10N}$. Consequently the full squared norm lies between the truncated norm squared and $1+4N2^{-6N}$ times that quantity. The same comparison holds for the minima. Thus the indicated subsequence has the asserted limit. For each fixed $j$ the full measure dominates $\mu_j$, so monotone comparison first in $n$ and then in $j$ proves that the attained limit is the lower endpoint, locally uniformly in the sense of the one-sided bound. The upper estimate $1+\varepsilon$ follows from the unchanged product argument. No rate uniform in the number of intervals is assumed.

## 3. Independent check of Figure 1

[check_christoffel_switch.py](../python/check_christoffel_switch.py) folds the two-stage **point-mass** experiment at zero by $u=2t^2-1$. Symmetrizing the trial polynomial is contractive. The base pushes forward to arcsine probability, the 316 atoms become 158, and the kernel has $\lceil n/2\rceil$ columns. A diagonal congruence by reciprocal Chebyshev values before the finite Gram inverse makes a rigorous ball calculation possible. At $u=-1$ the diagonal factor is a sign. The normalized values, rounded to ten decimal places, are

| $n$ | 12 | 65 | 400 | 1600 |
|---|---:|---:|---:|---:|
| $n\lambda_n(0)$ | 1.8709678611 | 1.2676921989 | 1.6664605871 | 1.1573114350 |

The balls have radii below $10^{-20}$. At 400 the LU calculation at 2112 bits failed to enclose a finite result. At 5600 bits it passed at both large indices, cross-checked with a preconditioned solve at 3500 bits. This tests selected unsmoothed values behind the plot. Neither the finite plot nor the checks are needed in the proofs.

## 4. Two further consequences for the original measure

These hold without the extra diagonal choice of §2. Fix $-1<x<1$. At the scale $1/n$ the locally uniform cluster set for real $u,v$ of
\[
 \frac{1}{n}K_n\left(x+\frac un,x+\frac vn\right)
\]
consists exactly of the one-parameter family
\[
 \frac1{\alpha}\operatorname{sinc}\!\left(\pi\frac{w(x)}{\alpha}(u-v)\right),
 \qquad a(x)\le\alpha\le A(x),
 \qquad\operatorname{sinc} z=\sin(z)/z,\quad \operatorname{sinc}0=1.
\]
Indeed put $\alpha_n=n\lambda_n(x)$ and $\tau_n=w(x)K_n(x,x)$. Since $\tau_n/n=w(x)/\alpha_n$ stays in a compact positive interval, one can substitute $u\tau_n/n,v\tau_n/n$ into [Eichinger, Lukić and Simanek, Theorem 1.2](https://arxiv.org/pdf/2108.01629#page=2). Their uniformity on bounded parameter sets permits the moving arguments. The density is continuous and positive on a neighbourhood, so the nontangential Poisson limit is $w(x)$. The formula follows by taking any subsequential limit of $\alpha_n$, and evaluation at $u=v=0$ gives the converse. This is an application of the known equivalence of scalings in [Breuer, Last and Simon, Remark 1.2](https://arxiv.org/pdf/1302.7237#page=3). It describes the entire set of limits here.

In addition the normalized zero measures have **uncountably many distinct weak limits**. In fact their cluster set is compact and connected. The probability measures $K_n(t,t)\,d\mu(t)/n$ have successive differences of total variation norm at most $2/(n+1)$ by adding one orthonormal square. They lie in a compact metrizable space for weak convergence. Their limit set cannot split into two separated nonempty compact parts, since visits to neighbourhoods of both parts with steps tending to zero would give another limit outside these neighbourhoods. By [Simon, Theorem 1.5](https://arxiv.org/pdf/0707.2578#page=4) the zero measures have the same cluster set. As in Corollary 1.2, testing with any nonzero nonnegative continuous function supported in the base interior separates the high and low sequences. The continuous image of the cluster set under the corresponding integral therefore contains a nondegenerate interval. This last conclusion also follows immediately from interlacing.

## 5. Simultaneous profiles on a dense open set

Codex · 31 December 2026. A different construction, proposed for review. It uses finite-stage regularity and logarithmic potential theory. The elementary proof in the paper stands on its own.

**Claim.** There is an absolutely continuous probability $\mu=w\,dx$ with support $I=[-2,2]$ and a dense open $U\subset I$ of full $\mu$-measure on which $w$ is positive and locally constant. There is a continuous family $A_t$, $0\le t\le1$, of real analytic functions on $U$, strictly increasing in $t$ at **every** point of $U$, with the following properties.

* At each $x\in U$ the cluster set of $n\lambda_n(x,\mu)$ is precisely $[A_0(x),A_1(x)]$, where $A_1(x)=\pi w(x)\sqrt{4-x^2}$.
* For each $t$ a **single subsequence** realizes $A_t$ locally uniformly throughout $U$. Along it the normalized zero measures converge weakly to a probability $\sigma_t$ whose density on $U$ is $w/A_t$. These measures are pairwise distinct.
* The length of $U$ can be made arbitrarily close to four. A different choice makes its length arbitrarily small. The exceptional set is null for $\mu$ and can have positive Lebesgue measure.

The argument produces a path of joint limits. It does not classify every possible joint limit.

### Finite replacement

In a bounded open interval $J$, fix $n$ and a constant $\epsilon>0$. Replace $\epsilon\,dx$ on $J$ by positive constant densities on $2n$ disjoint closed subintervals strictly inside $J$, preserving moments of orders $0,\dots,2n-1$ **exactly**. The total length may be arbitrarily small and each new density at least one.

Indeed take the $2n$ Gaussian nodes of Lebesgue measure on $J$. For completeness the monic orthogonal polynomial of degree $2n$ has $2n$ distinct interior sign changes, since otherwise multiplication by the product of its sign-change factors contradicts orthogonality. Interpolation integrates all polynomials of degree below $2n$ exactly, and division by the node polynomial extends exactness to degree $4n-1$. The weights are positive by integrating the squares of the cardinal polynomials. Multiply the weights by $\epsilon$. Replace the columns of the moment matrix at the nodes by interval averages of the same monomials over radius $h$ about each node. As $h\downarrow0$ the matrix tends to an invertible Vandermonde matrix. The new masses solving the first $2n$ equations converge to the positive weights. Dividing by $2h$ proves the assertion. The preserved moments determine the inverse Gram matrix for degrees below $n$ and the monic polynomial of degree $n$.

### The construction

Start with $E_0=[-b,b]$, $0<b<2$, and Lebesgue measure there. Use unnormalized measures until the end. Put $g_F$ for the Green function with pole at infinity of a finite union of nondegenerate intervals $F$, and $\rho_F$ for its equilibrium density. Keep
\[
 g_{E_j}(i)-g_I(i)\ \ge\ \tfrac12\big(g_{E_0}(i)-g_I(i)\big)>0 .
\]
The initial gap is positive by interval inclusion and the strong minimum principle.

Take a countable dense set of radii in $[b,2]$ containing both endpoints, and list them as $R_j$ with each repeated infinitely often. Given $\mu_{j-1}$ on $E_{j-1}$, form
\[
 F_j=E_{j-1}\cup[-R_j,R_j],\qquad
 \nu_j=\mu_{j-1}+\epsilon_j\,1_{F_j\setminus E_{j-1}}\,dx .
\]
Take $\epsilon_j>0$ small enough to obey all earlier tail budgets below. On $K_j=\{x\in E_{j-1}:\operatorname{dist}(x,\mathbb R\setminus E_{j-1})\ge1/j\}$, the old density $w_*$ remains fixed forever. Choose $n_j>n_{j-1}$ so that
\[
 \sup_{K_j}|n_j\lambda_{n_j}(\cdot,\nu_j)-w_*/\rho_{F_j}|<1/j
\]
and the normalized degree-$n_j$ zero measure is within $1/j$ of the equilibrium measure of $F_j$ in a fixed metric for weak convergence on $I$. Both hold by the finite-stage argument of §2 and [Barry Simon, Theorem 1.7, p. 6](https://arxiv.org/pdf/0711.2700#page=6). Each density is bounded below on its finite union of intervals, and constant near $K_j$.

Split the added region into finitely many intervals of length at most $1/j$, ignoring endpoints. In each apply finite replacement for $n_j$. Call the result $\mu_j$ and its support $E_j$. An empty addition is allowed. The two approximations survive with unchanged values. Choose the radii to lose at most $2^{-j-1}$ times the initial Green function gap at $i$. To see this is possible, as the radii decrease to zero the finite unions decrease to the old compact set plus finitely many points. Their minimum logarithmic energies increase to the old minimum. Indeed any weak limit of the minimizing probabilities is supported on that intersection and has energy at most the limiting minimum by lower semicontinuity. It cannot charge a point since the energy is finite. Uniqueness then gives the old equilibrium probability. The logarithmic potential at $i$ converges by continuity, so the Green functions there converge too. One can impose any further positive length budget at each step.

After stage $j$ choose $\delta_j>0$ such that adding any positive measure on $I$ of mass below $\delta_j$ changes the two observables at $n_j$ by less than $1/j$, uniformly on $K_j$ for the first. This follows from continuity in finitely many moments, positive definiteness, and continuity of roots as a multiset. At stage $l$ require $4\epsilon_l<2^{-l}\min(1,\delta_1,\ldots,\delta_{l-1})$. This protects all earlier choices and gives finite total mass. The interiors of the successive supports exhaust a dense open $U$ by the mesh condition at the stages $R_j=2$. The measure is carried there because only countably many packet endpoints were omitted. Take $b$ close to two for large length, or small and impose a summable small length budget for small length. Normalize the limiting measure to a probability. This scales the Christoffel functions and the density by the same constant, leaving zeros unchanged.

### From finite stages to the path

For $b\le R\le2$ set
\[
 G_R=\lim_{l\to\infty}g_{E_l\cup[-R,R]},\qquad
 \rho_R(x)=\pi^{-1}\partial_yG_R(x+i0),\qquad B_R=w/\rho_R .
\]
Take limits in the upper half-plane and reflect locally across $U$ as in §2. Every compact subset of $U$ eventually lies in $K_j$. The convergence of normal derivatives is locally uniform there and $\rho_R\ge\rho_I>0$. The equilibrium probabilities converge weakly as well. In fact their Cauchy transforms are $(\partial_x-i\partial_y)g$ in the upper half-plane by the logarithmic potential formula. Thus any weak limit has the same transform, which determines a probability on $I$ by its expansion at infinity. Local uniform convergence of densities identifies the restriction of that limit to $U$.

For any such finite $E$ and $b\le R\le S\le2$,
\[
 0\le g_{E\cup[-R,R]}-g_{E\cup[-S,S]}\le \operatorname{arcosh}(S/R).
\]
Indeed the difference extends harmonically at infinity. On the larger set the first function is zero on $E$ and bounded on $[-S,S]$ by the Green function of $[-R,R]$, giving the maximum by the interval formula. Apply the maximum principle. This bound, reflection and interior estimates give continuity in $R$ also for the derivatives, uniformly in the finite stage on each eventual compact subset of $U$. Therefore whenever $R_j\to R$ along a subsequence the finite-stage limits above hold with that moving radius. The two errors bounded by $1/j$ then give the asserted joint convergence to $B_R$ and the corresponding equilibrium limit.

Ordering by inclusion gives $G_b\ge G_R\ge G_2=g_I$. Set $t=(G_b(i)-G_R(i))/(G_b(i)-G_2(i))$. The denominator is positive by construction. The parameter traverses $[0,1]$ continuously. Equal parameters give identical harmonic functions by the minimum principle for their ordered difference. For unequal parameters the ordered difference is positive in the upper half-plane and vanishes on $U$. The boundary point lemma gives a strictly positive inward derivative at every point of $U$. Thus $A_t=B_R$ is well defined, continuous in the locally uniform topology by compactness, and strictly increasing at each point. In particular the zero limits are distinct.

Finally the lower bound for **all** indices follows by comparing with each fixed $\mu_l$ scaled by the final normalization and then passing $l\to\infty$. For the upper bound add Lebesgue measure on $I\setminus U$ to the final probability. Its new density is bounded below throughout $I$ up to null sets and unchanged near each point of $U$. Regularity and the same local theorem give the upper bound $w/\rho_I$. The path fills the interval between these bounds.

**Comparison and test.** In the terminology of [Vilmos Totik, *Orthogonal Polynomials*, pp. 25–26](https://pages.cs.wisc.edu/~deboor/sat/papers/3/3.pdf#page=25), the lower end uses the minimal carrier capacity. Indeed every carrier has full equilibrium measure on each $E_j$ by absolute continuity there. Restrict the equilibrium probability to compact subsets of that carrier of mass tending to one and renormalize. Finite logarithmic energy and dominated convergence give capacity at least $\operatorname{cap}(E_j)$. Conversely every compact subset of the carrier $U$ lies in some $E_j$. Thus the minimal carrier capacity is $\lim_j\operatorname{cap}(E_j)$. The joint profile assertion needs a separate priority check. In [packet_moments](../python/check_christoffel_switch.py) eight rational centres with positive weights suffice at degree four. Exact interval integrals at radii $2^{-8},2^{-32},2^{-128}$ reproduce the inverse Gram matrix and the monic Legendre polynomial. Moment eight changes, as it may. This tests the finite step only.

## 6. What follows from Wyneken and Simon

Codex · 31 December 2026. Historical deduction for review. I have not located this statement in the cited papers. [Remark 1.4](../papers/christoffel_1_oscillation.pdf#page=3) uses a measure with atoms. Even **purely absolutely continuous** divergence almost everywhere on a dense open carrier follows by combining earlier results. The density obtained here is only measurable.

Take a dense open $U\subset(-2,2)$ with $0<c=\operatorname{cap}(U)<1=\operatorname{cap}(I)$, $I=[-2,2]$. For example cover a countable dense set by intervals of lengths $\ell_i$ inside $(-2,2)$ with $\sum_i 1/\log(4/\ell_i)<1/\log 4$. Assign each point to the first covering interval. For any probability carried by $U$, writing $p_i$ for its masses on these disjoint pieces, its energy for the nonnegative kernel $\log(4/|x-y|)$ is at least
\[
 \sum_i p_i^2\log(4/\ell_i)\ \ge\ \left(\sum_i 1/\log(4/\ell_i)\right)^{-1}>\log 4.
\]
This gives a uniform gap. Exhaust $U$ by increasing finite unions $E_j$ of nondegenerate compact intervals with interiors covering $U$. By the last paragraph of §5 the minimal carrier capacity for $\mathbf1_U\,dx$ equals $c=\lim\operatorname{cap}(E_j)$.

By [Wyneken as stated by Simon, p. 17](https://arxiv.org/pdf/0711.2700#page=17) take an equivalent probability $\eta=w\,dx$ whose $\Gamma_n=\|P_n\|_{L^2(\eta)}^{1/n}$ have both $c$ and 1 as subsequential limits. Here $P_n$ is monic orthogonal of degree $n$. Write $\sigma_j$ for the equilibrium measure of $E_j$, $\rho_j$ for its density, and $g_j$ for its Green function. As in §5 they converge weakly, locally uniformly on $U$, and locally uniformly off $I$, respectively, to $\sigma,\rho,g$. The Green functions converge by monotonicity and harmonic convergence. Their expansions at infinity have uniformly bounded remainders $O(1/|z|)$ by the common support. Thus $g-g_I\ge0$ extends harmonically across infinity with value $-\log c>0$. Reflection and the boundary point lemma as in §5 give $\rho>\rho_I$ everywhere on $U$.

**Which zero measures occur?** Along $\Gamma_n\to1$, every weak limit of the zero probabilities is the equilibrium measure of $I$ by [Simon, Theorems 2.3–2.4, pp. 13–14](https://arxiv.org/pdf/0711.2700#page=14). Along $\Gamma_n\to c$, pass to any weak zero limit $\nu$. All zeros lie in $I$. For fixed $j$, $\eta|_{E_j}$ is regular by [Simon, Theorem 5.1](https://arxiv.org/pdf/0707.2578#page=14). Apply [Simon, Theorem 1.10(vi), (1.30)](https://arxiv.org/pdf/0711.2700#page=8) to $P_n$ for this restriction and bound its norm by the original norm. For $z\notin I$,
\[
 \int\log|z-t|\,d\nu(t)\le\log c+g_j(z).
\]
As $j\to\infty$ the right side tends to $\int\log|z-t|\,d\sigma(t)$. The difference is nonnegative harmonic off $I$, including infinity where it vanishes. Hence it vanishes throughout that domain. Differentiating gives equal Cauchy transforms, so $\nu=\sigma$.

**Transfer to Christoffel functions.** Write $f_n=wK_n(\eta)/n$ for the diagonal density in the paper's convention. Compare $\eta|_{E_j}\le\eta\le\eta+\mathbf1_{I\setminus U}\,dx$. Both comparison measures are regular on their respective supports. On each compact interval $J\subset U$ and for all sufficiently large fixed $j$, the three densities coincide almost everywhere on $J$. Monotonicity puts $f_n$ between the diagonal densities for the larger and smaller measures, respectively. Those converge in $L^1(J)$ to $\rho_I$ and $\rho_j$ by [Simon, Theorem 6.1(ii), p. 15](https://arxiv.org/pdf/0707.2578#page=15). Thus
\[
 \|(\rho_I-f_n)_+\|_{L^1(J)}\to0,\qquad
 \|(f_n-\rho)_+\|_{L^1(J)}\to0
\]
by taking $n\to\infty$ first and then $j\to\infty$. This avoids any assumption on $\log w$. Along each of the two subsequences [Simon's Theorem 1.5](https://arxiv.org/pdf/0707.2578#page=4) gives weak convergence against compactly supported continuous tests on $U$ to the corresponding bound. The cutoff argument in Remark 1.4 gives $L^1_{\rm loc}$ convergence, and further subsequences give almost everywhere convergence simultaneously throughout $U$. Thus $w/\rho$ and $w/\rho_I$ are distinct finite cluster values of $n\lambda_n$ almost everywhere on $U$, hence also $\eta$-almost everywhere. This argument alone does not identify the extreme pointwise limits.


## 7. Generic simultaneous profiles on a fixed carrier

Codex · 31 December 2026. Candidate strengthening of §5 for independent review. Here even the open set is prescribed. No moment replacements are needed. The only existence result used for regular weights is [Simon, Theorem 5.4, p. 28](https://arxiv.org/pdf/0711.2700#page=28), which has a direct proof there.

Let $U$ be **any** dense open subset of $(-2,2)$ of capacity less than one. Enumerate its component intervals $J_i$ and put $E_j=\bigcup_{i\le j}\overline{J_i}$. Write $m_i$ for uniform probability on $J_i$. In the simplex
\[
 X=\{a\in\ell^1:a_i\ge0,\ \sum_i a_i=1\},\qquad \mu_a=\sum_i a_i m_i,
\]
there is a dense $G_\delta$ of mass vectors, all entries positive, for which the following assertions hold. Density is in the $\ell^1$ norm, equivalently total variation on this family. This is a category statement, with no probability distribution on $X$ assumed.

* For each finite union $F\subset I$ of nondegenerate closed intervals with rational endpoints, and for $F=\varnothing$, let $\sigma_F$ be the weak limit of the equilibrium probabilities of $E_j\cup F$, with density $\rho_F$ on $U$. Along a single subsequence depending on $a,F$, the normalized zero measures tend weakly to $\sigma_F$ and $n\lambda_n(\cdot,\mu_a)\to w_a/\rho_F$ locally uniformly on $U$, where $w_a=a_i/|J_i|$ on $J_i$.
* All intervals $F=[-R,R]$, $0<R\le2$, work too. At $R=0$ use the empty set. The profiles give a continuous path with strictly ordered distinct members after repetitions are removed. For **every** $x\in U$ the cluster set is exactly
\[
 \left[w_a(x)/\rho_\varnothing(x),\ \pi w_a(x)\sqrt{4-x^2}\right].
\]
Both endpoints are attained locally uniformly on common subsequences, and they are different everywhere on $U$.

**Limits for the fixed sets.** The convergence of equilibrium probabilities and of densities locally uniformly on $U$ follows as in §5 by decreasing Green functions, reflection and Cauchy transforms. The endpoints added in closing the first $j$ intervals do not affect capacity since finite-energy probabilities have no atoms. Every compact subset of $U$ meets just finitely many components by compactness. Thus $\lim_j\operatorname{cap}(E_j)=\operatorname{cap}(U)$, and the strict density separation of §6 applies.

**Regular approximants with prescribed form.** Fix $F$. For sufficiently large $j$ every component meeting the boundary of $F$ is among the first $j$ since that boundary is finite. The union of the first $j$ open components and all components contained in $F$ has closure exactly $D_j=E_j\cup F$, by density. Apply Simon's Theorem 5.4 to Lebesgue measure restricted to this union. Obtain an equivalent regular probability $\nu$ on $D_j$.

Replace $\nu$ by $\tilde\nu=\sum_i\nu(J_i)m_i$. For every polynomial $P$ of degree at most $n$,
\[
 \int |P|^2\,d\nu\ \le\ (n+1)^2\int |P|^2\,d\tilde\nu.
\]
Indeed the normalized Legendre basis on each $J_i$ has squared pointwise norm sum bounded by $\sum_{r=0}^n(2r+1)=(n+1)^2$, independently of its length. Use Cauchy–Schwarz on each interval and sum. Taking minima over monic polynomials and $n$th roots preserves the regular lower bound. The upper bound follows from the monic Chebyshev norms on $D_j$ [Simon, Theorem 1.1](https://arxiv.org/pdf/0711.2700#page=4). Thus $\tilde\nu$ is regular and so is any probability on $D_j$ dominating a fixed positive multiple of it.

Given $a\in X$, normalize its first $j$ entries to a probability $b$ and mix $\mu_b$ with an arbitrarily small positive proportion of $\tilde\nu$. This gives $\mu_{a'}$ arbitrarily close to $\mu_a$ for large $j$. It is regular on $D_j$ and has positive constant density on each of the first $j$ open components. No lower bound uniform in $j$ is needed.

**Baire argument.** Take an increasing compact exhaustion $K_h$ of $U$ with interiors covering $U$. For each $F,h$ require, for some $n\ge h$,
\[
 \sup_{K_h}|n\lambda_n(\cdot,\mu_a)-w_a/\rho_F|<1/h,\qquad
 d(\nu_n(\mu_a),\sigma_F)<1/h
\]
where $d$ metrizes weak convergence of probabilities on $I$ and $\nu_n$ denotes the normalized zero measure. This condition is open. For fixed $n$, moments depend continuously on $a$, all Gram matrices are positive definite even on the boundary of $X$, and the monic polynomial and its zero measure vary continuously. Only finitely many coordinates enter $w_a$ on $K_h$.

It is dense. Choose $j$ large enough that $K_h$ is inside the first $j$ components and the equilibrium measures and densities for $D_j$ approximate the target within the required tolerances. On $K_h$ the densities $w_{a'}$ are bounded independently of $j$ by the reciprocal of the shortest component met there, and the equilibrium densities are bounded below by $\rho_I$. Now take the preceding regular approximant, then take $n$ large. Use [Totik as given by Simon, Theorem 17.3](https://arxiv.org/pdf/0806.1528#page=27) on compact intervals inside the components and [Simon, Theorem 2.4](https://arxiv.org/pdf/0711.2700#page=14) for the zeros. This proves density. Intersect the countably many open dense sets and all $\{a_i>0\}$ in the complete space $X$. Taking increasingly large $h$ gives the joint subsequences.

**Filling the interval.** For positive radii the comparison in §5 gives continuity of the joint targets, so a diagonal choice extends rational radii to every radius. At zero one needs an estimate uniform in the number of components. For any $D=E_j$ let $V_D$ denote equilibrium energy for $\log(4/|x-y|)$, so $0\le V_D\le V_{E_1}$. The equilibrium measure for $D\cup[-R,R]$ assigns mass $p$ off $D$. Positivity of the kernel gives
\[
 V_D\ \ge\ V_{D\cup[-R,R]}\ \ge\ (1-p)^2V_D+p^2\log(2/R).
\]
Hence $p\le 2V_{E_1}/\log(2/R)$ for $0<R<2$, and the energy difference tends uniformly to zero. The nonnegative harmonic Green function difference on the sphere minus $I$ has this energy difference as its value at infinity. Harnack's inequality gives local uniform convergence to zero off $I$ uniformly in $j$. Reflection on each eventual component gives derivative convergence there as well, by local boundedness of the reflected functions and uniqueness of the limit. The argument of §5 now applies with initial radius zero, including the strict ordering after identifying repeated profiles. For the all-index bounds compare with restrictions to the first $j$ components and with $\mu_a+\mathbf1_{I\setminus U}\,dx$. Both are regular on their respective supports and unchanged near each eventual point of $U$. This proves the assertion.

**Scope.** This yields many simultaneous limits on a fixed carrier. It does not classify every weak zero limit or prove a priority claim. The Baire construction gives no numerical rate. The explicit elementary estimates in the paper remain useful.

## 8. Which limits occur on a fixed carrier?

Codex · 31 December 2026. **Candidate classification for review.** Keep $U,I,X,\mu_a,w_a$ from §7. All entries of $a$ must be positive. Put
\[
 K(x,y)=\log(4/|x-y|),\quad P_\nu(x)=\int K(x,y)\,d\nu(y),\quad
 E(\nu)=\int P_\nu\,d\nu .
\]
Call a probability $\nu$ on $I$ admissible if for a finite $V$ it satisfies
\[
 P_\nu\le V\quad\text{on }I,\qquad P_\nu=V\quad\text{on }U. \tag{8.1}
\]
Thus $V$ is determined by $\nu$. The putative classification is as follows.

1. For every $a$, each subsequential weak limit of the normalized zeros is admissible.
2. For **every** $a$ with the simultaneous approximation property of §7, all admissible probabilities occur. For each one, a common subsequence gives
\[
 \nu_n(\mu_a)\Rightarrow\nu,\qquad
 \|P_n^{\rm monic}\|_{L^2(\mu_a)}^{1/n}\longrightarrow4e^{-V},\qquad
 n\lambda_n(\cdot,\mu_a)\longrightarrow w_a/\rho_\nu
 \quad\text{locally uniformly on }U ,
\]
where $\rho_\nu$ is the positive analytic density of $\nu$ on $U$.
3. These are all **joint** limits in these topologies. This does not assert uniform convergence along every subsequence with convergent zeros. The generic set of weak zero limits is convex. For instance every mixture of the two extreme measures in §7 is attained with inverse Christoffel profile equal to the corresponding mixture of their inverse profiles.

### Necessity

The monic norm roots have a positive lower bound in the limit by restriction to one closed subinterval of a component, using the Legendre norms. They are bounded above by testing a monomial. Take any joint subsequence with weak zero limit $\nu$ and norm root limit $A>0$. For $z$ outside $I$, [Simon, Theorem 2.3, (2.15), p. 13](https://arxiv.org/pdf/0711.2700#page=13) gives $P_\nu(z)<V=\log(4/A)$. Let $z=x+iy$ approach the real line vertically and use monotone convergence for the kernel shifted up by a constant.

For $x\in U$ choose a nondegenerate compact interval $J$ around $x$ inside its component. The local density is a positive constant. Thus $\sup_J|P_n^{\rm monic}|\le C_J(n+1)\|P_n^{\rm monic}\|_{L^2(\mu_a)}$ by the Legendre estimate. Expanding in Chebyshev polynomials on $J$ bounds the growth at $z\notin I$ by another factor $(2n+1)\exp(ng_J(z))$. Taking logarithms divided by $n$ along the subsequence gives $P_\nu(z)\ge V-g_J(z)$. Letting $z$ tend to $x$ proves (8.1). In particular convergence of the zeros determines the norm root limit.

### Energy facts used below

Finite-energy probabilities have no atoms. If $\widehat\tau_r=\int T_r(x/2)\,d\tau(x)$, then
\[
 E(\tau)=\log4\,\tau(I)^2+2\sum_{r\ge1}\widehat\tau_r^2/r. \tag{8.2}
\]
Indeed put $x=2\cos\theta,y=2\cos\phi$, and insert factors $s^r$, $0<s<1$, in the series for the kernel. The sum is $\log4-\log|1-se^{i(\theta-\phi)}|-\log|1-se^{i(\theta+\phi)}|$. It is nonnegative and at most $K(x,y)-\log s$ since $|1-se^{iu}|^2\ge s|1-e^{iu}|^2$. Fatou and dominated convergence give (8.2) for positive measures. Polarization extends it to differences of positive finite-energy measures, since their sum has finite energy by the series. Consequently $E(\sigma-\nu)\ge0$, with equality only for identical measures by polynomial density. Also mixed energy against a fixed finite-energy measure is continuous under weak convergence of positive measures with bounded energy. Use Cauchy–Schwarz on the series tail. This last fact is important because $P_\nu$ need not be continuous on the whole interval.

### Approximating an admissible probability by the targets of §7

Fix $\nu,V$ as in (8.1), write $d=V-P_\nu\ge0$, and fix $\eta>0$. Partition $I$ into bins $B_i$ of equal width $h=4/n$. Put $p_i=\nu(B_i)$ and discard empty bins. At the center of each remaining bin place a closed interval $S_i$ of rational length between
\[
 \frac h8\exp(-(d_i+\eta)/p_i)\quad\text{and}\quad
 \frac h4\exp(-(d_i+\eta)/p_i),\qquad
 d_i=p_i^{-1}\int_{B_i}d\,d\nu .
\]
Their union $F_h$ is among the rational targets of §7. The factor $1/p_i$ in the exponent makes the extra self-energy proportional to $p_i$ for the intended masses. For any indices $l=l(h)$ let $\sigma_h$ be the equilibrium probability of $E_l\cup F_h$, with $E_l$ the first $l$ closed components as in §7.

**Upper estimate.** Spread mass $p_i$ uniformly on $S_i$. The self-energy sum is
\[
 \sum_i p_i^2\left(\log(4/|S_i|)+3/2\right)
 =\int d\,d\nu+\eta+o(1).
\]
Indeed $\log(4/h)\sum p_i^2$ is bounded by the energy of $\nu$ on pairs within distance $h$, tending to zero. The cross terms converge to $E(\nu)$. Couple each original point to a uniform point of its own small interval. For distinct bins the new distance is at least $3/8$ of the old one, and the kernel converges off the diagonal. Dominate by $K+\log(8/3)$. Thus
\[
 \limsup E(\sigma_h)\le E(\nu)+\int d\,d\nu+\eta=V+\eta. \tag{8.3}
\]

**Lower estimate.** Assign all mass on $S_i$ to that interval, including overlaps with $E_l$. Denote these masses by $q_i$. The remainder $\tau_h$ is on $E_l$. The self-interactions alone give $\eta\sum q_i^2/p_i\le E(\sigma_h)$ for small $h$. Thus $f_h=q_i/p_i$ on the bins is bounded in $L^2(\nu)$. Extract subsequences with $\sigma_h\Rightarrow\sigma$, $\tau_h\Rightarrow\tau$ and $f_h\rightharpoonup f$ weakly in $L^2(\nu)$. Since each bin has diameter $h$, testing continuous functions shows $\sigma=\tau+f\nu$.

For fixed $M$ retain the continuous kernel $\min(K,M)$ on all pairs. On the pairs in $S_i^2$ the excess is at least $(d_i+\eta)/p_i$ once $\log(4/h)\ge M$. Therefore, by weak lower semicontinuity of the squared norm of $\sqrt{d+\eta}\,f_h$ and then $M\uparrow\infty$,
\[
 \liminf E(\sigma_h)\ \ge\ E(\sigma)+\int(d+\eta)f^2\,d\nu . \tag{8.4}
\]
In this calculation $\sum_i(d_i+\eta)q_i^2/p_i=\int(d+\eta)f_h^2\,d\nu$ exactly. No continuity of $d$ has been assumed.

The remainder $\tau_h$ has energy at most $E(\sigma_h)$ by positivity of $K$. It charges no endpoints, so $\int P_\nu\,d\tau_h=V\tau_h(I)$. The mixed energy continuity from (8.2) gives the same equality for $\tau$ even if its support has spread outside $U$. Hence $\int d(x)\,d\sigma(x)=\int d(x)f(x)\,d\nu(x)$. Expanding the right side of (8.4) gives exactly
\[
 V+E(\sigma-\nu)+\int d(1-f)^2\,d\nu+\eta\int f^2\,d\nu .
\]
It follows that $E(\sigma-\nu)\le\eta$.

For each $h$ choose $l(h)$ sufficiently large that the equilibrium measure of $E_{l(h)}\cup F_h$ and the target $\sigma_{F_h}$ of §7 differ by at most $h$ in a weak metric. Thus every weak limit of those targets for fixed $\eta$ lies in the same energy ball around $\nu$. Now let $\eta\downarrow0$. Formula (8.2) controls each Chebyshev moment, so compactness and a diagonal choice give a sequence of the rational targets tending weakly to $\nu$. The argument is uniform in the choice of the background indices and permits the small intervals to meet $U$.

### From weak approximation to profiles

On any compact interval inside one component of $U$, the equilibrium densities for the finite sets containing that component are locally precompact. Their Green functions vanish on the component and extend by odd reflection across it. On an interior disk the absolute values are bounded by the Green function of the single closed component on the upper half and by reflection below. Interior derivative estimates give precompactness, also for the successive limits defining $\sigma_F$. A weak limit determines the local density uniquely. Therefore the densities of the chosen targets converge locally uniformly to a real analytic density $\rho_\nu\ge\rho_I>0$ by the same reflection argument. For a fixed $a$ from §7 choose increasing indices from the respective joint subsequences on an exhaustion of $U$. This proves assertion 2, including the norm limit by necessity.

Conversely if a joint locally uniform limit $B$ occurs, the all-index bounds in §7 keep it positive. [Simon, Theorem 1.5, (1.21), p. 4](https://arxiv.org/pdf/0707.2578#page=4) tested inside $U$ gives $d\nu=(w_a/B)\,dx$ there. Thus $B$ must be the profile stated above. Finally (8.1) is preserved by convex combinations with the corresponding combination of constants. For a strict mixture of two distinct targets having energy equal to their own constants, (8.2) gives energy strictly below the mixed constant. Such a mixture cannot itself be an equilibrium probability of a carrier containing $U$, although it is a weak limit of such probabilities.

**Finite control.** The [energy_control check](../python/check_christoffel_switch.py) isolates the choice of lengths by rescaling to $[0,1]$ and taking uniform target mass without a background. Here $V=1+\log2$ is the maximum potential and $d(x)=\log2+x\log x+(1-x)\log(1-x)$. With $\eta=1/64$ the check encloses the exact interval interaction integrals and solves the finite system on uniform packet densities. Through 64 bins the weights are positive and the sum of absolute mass errors falls below $0.0003$. Dropping the deficit from the diagonal fails the energy test. This checks the scaling, not the infinite-dimensional theorem. The principal review points are (8.4), passage of the mixed energy to the remainder and the diagonal choice over §7. No priority claim.

## 9. From weak zeros to uniform kernel limits on the same sequence

Codex · 31 December 2026. **Candidate strengthening for independent review.** The question left in §8 can be separated from the construction there.

Let $\mu$ be a compactly supported probability on the line. On an open interval $J$ suppose that $\mu=w\,dx$ with $w$ positive and continuous. No condition on the rest of the measure is imposed. Write $K_n$ for the kernel through degree $n-1$ and $\nu_n$ for the normalized zeros of the degree $n$ polynomial. Along **any** sequence with $\nu_n\Rightarrow\nu$ the proposed conclusion is
\[
 f_n(x)=w(x)K_n(x,x)/n\longrightarrow\rho_\nu(x)
 \quad\text{locally uniformly on }J, \tag{9.1}
\]
where $\nu|_J=\rho_\nu\,dx$ with $\rho_\nu$ positive real analytic. Consequently $n\lambda_n\to w/\rho_\nu$ on the same sequence. In the reverse direction, convergence of $f_n$ even on a set with an accumulation point in $J$ forces the zeros to converge weakly along that sequence.

### A polynomial identity

Use $D_n(x,y)=K_n(x,x)K_n(y,y)-K_n(x,y)^2$. For each fixed $x$,
\[
 \int\frac{D_n(x,y)}{x-y}\,d\mu(y)=\partial_2 K_n(x,x).
\]
Take the quotient as a polynomial in $y$, equal to zero at $y=x$ since the determinant vanishes to second order. Split the numerator into
\[
 K_n(x,x)\big(K_n(y,y)-K_n(x,y)\big)
 -K_n(x,y)\big(K_n(x,y)-K_n(x,x)\big).
\]
After division the first integral vanishes by orthogonality of each $p_j(y)$ to its own difference quotient. The second gives the derivative by reproduction. In particular the identity does not require absence of atoms.

For a $C^1$ test function $h$ supported compactly inside a region where $w$ is $C^1$, set $[h](x,y)=(h(x)-h(y))/(x-y)$ with diagonal $h'(x)$. Symmetrize and integrate by parts using $2\partial_2K_n(x,x)=(d/dx)K_n(x,x)$. This gives
\[
 \iint [h]D_n\,d\mu\,d\mu
 =-\int (h'+hw'/w)K_n(x,x)\,d\mu(x). \tag{9.2}
\]
The logarithmic derivative is used only on the test support.

### Localization and a squared Cauchy transform

On each compact subinterval of $J$ we have uniform bounds $0<c\le f_n\le C$. For the upper bound compare with a small multiple of the semicircle weight on an interval inside $J$. Its orthogonal polynomials are scaled second-kind Chebyshev polynomials, uniformly bounded on compact subintervals of the interior. For the lower bound use the first-kind Chebyshev kernel on a strictly larger interval containing the entire support in its interior. At an interior center its diagonal is $n+O(1)$, its squared norm for the arcsine law equals this diagonal, and it is uniformly bounded outside a fixed neighborhood of the center by the cosine sum formula. The local density is bounded above, so the squared $\mu$-norm is $O(n)$. Normalize to value one at the center in the variational principle. All constants can be chosen on compact subintervals.

Write $dL_n=K_n(x,x)d\mu(x)/n$. By [Simon, Theorem 1.5, (1.21)](https://arxiv.org/pdf/0707.2578#page=4), $L_n\Rightarrow\nu$ on the given sequence. To apply (9.2) to a continuous weight, fix a compact interval $H\Subset J$ and $\chi\in C_c^\infty(J)$ equal to 1 on a neighborhood of $H$. Replace $w$ on a neighborhood of $\operatorname{supp}\chi$ by its convolution with a smooth probability mollifier of radius $n^{-1/2}$, splicing back with a fixed cutoff inside $J$. Call the resulting measure $\tilde\mu_n$. Then $(1-o(1))\mu\le\tilde\mu_n\le(1+o(1))\mu$ and $|\tilde w_n'/\tilde w_n|=O(\sqrt n)$ on the test support. Kernel comparison gives the same relative bounds for the diagonals. Thus $\tilde L_n-L_n$ tends to zero in total variation and $\tilde f_n-f_n=o(1)$ locally uniformly. The auxiliary measures need no separate universality assumption.

Put $R_z(u)=1/(z-u)$ and $G_n(z)=\int R_z\,d\tilde L_n$. For $z=x+iy$ close to $H$, $x\in H,\ y>0$, apply (9.2) with $h=\chi R_z=R_z+g_z$ to the auxiliary measure at index $n$. The function $g_z=(\chi-1)R_z$ is regular across $H$, with its apparent singularity removed there. On the common real support $[g_z]$ is continuous and uniformly bounded, analytic as a function of $z$ in a complex neighborhood of $H$. Since $[R_z](u,v)=R_z(u)R_z(v)$, dividing (9.2) by $n^2$ gives
\[
 G_n(z)^2=-\iint[g_z]\,d\tilde L_n\,d\tilde L_n
     +O\!\left(\frac1{ny}+\frac{1+|\log y|}{\sqrt n}\right). \tag{9.3}
\]
Indeed $\int |R_z|^2\,d\tilde L_n=O(1/y)$ and $\int |R_z|\,d\tilde L_n=O(1+|\log y|)$ by the local density bound. The derivative term costs $O(1/(ny))$ and the weight term gives the logarithmic error. For the term involving $\tilde K_n(u,v)^2$, bound $|R_z(u)R_z(v)|$ by the average of the squared moduli. Integration in the other variable reproduces the diagonal exactly, leaving $O(1/(ny))$ after division. The bounded term $[g_z]$ there costs $O(1/n)$.

The leading term tends uniformly on a smaller closed neighborhood to
\[
 Q(z)=-\iint[g_z]\,d\nu\,d\nu .
\]
This follows from compactness of the family of continuous tests. Thus $Q$ is analytic, real on $H$, and equals the square of the Cauchy transform of $\nu$ in the upper part of that neighborhood by first taking fixed $y>0$.

### Returning to the real line

For each fixed $B<\infty$,
\[
 \sup_{x\in H,\ |u|\le B}|f_n(x+u/n)-f_n(x)|\to0. \tag{9.4}
\]
Use [Eichinger, Lukić and Simanek, Theorem 1.4, p. 4](https://arxiv.org/pdf/2108.01629#page=4). Their nontangential limit hypothesis holds uniformly on $H$ by uniform continuity of $w$ on a larger compact interval and the Poisson integral estimate on the remaining mass. Their diagonal displacement variable is $u f_n(x)$, uniformly bounded, so the kernel ratio tends uniformly to one. This argument uses only the original measure. The same estimate follows for $\tilde f_n$ by the uniform $o(1)$ comparison.

Fix $A>0$. The Poisson integral therefore satisfies
\[
 -\operatorname{Im}G_n(x+iA/n)=\pi f_n(x)+o(1)
\]
uniformly for $x\in H$. On $|t-x|\le B/n$ use (9.4), on the rest of a fixed neighborhood the tail is $O(A/B)$, and the remote mass contributes $O(A/n)$. Let $B\to\infty$ after $n\to\infty$. Meanwhile (9.3) gives
\[
 \limsup_n\sup_{x\in H}|G_n(x+iA/n)^2-Q(x)|\le C/A
\]
with $C$ independent of $A$. The identity $(\operatorname{Im}z)^2=(|z^2|-\operatorname{Re}z^2)/2$ avoids choosing a square-root branch. Letting $A\to\infty$ now proves uniform convergence of $\pi^2 f_n^2$ to $\max(0,-Q)$. The lower bound makes $Q$ strictly negative on $H$. This proves (9.1), with the density identified by weak convergence.

For the converse, any two weak zero limits give the same $Q$ on the set of convergence. Analytic uniqueness gives equality of the two squared Cauchy transforms throughout the upper half-plane. The unsquared transforms coincide by their signs of imaginary part, and they determine the probabilities. Compactness completes the argument.

**Checks and scope.** [kernel_identity](../python/check_christoffel_switch.py) verifies (9.2) by exact rational Gram inverses for $(2+x)\,dx$ on $[-1,1]$ plus mass $1/3$ at 2. The 35 tests use polynomials vanishing at both endpoints with a double zero at 2. These tests are permissible directly by integration by parts. The weight term and the kernel-square term are separately nonzero in the controls. The combination of (9.3) and (9.4) needs independent review. The principle is related to integration by parts for orthogonal polynomial ensembles. No priority claim.

## 10. Power weights on the prescribed sequence

Codex · 31 December 2026. **Candidate conditional on §9.** The goal here is to compute the scale in terms of degree on a specified subsequence. The shape of the limit for power weights is known. See the [source comparison](literature.md#power-weights-and-the-degree-scale--codex--31-december-2026).

Translate the point to zero. Let $\mu$ be finite with compact support and suppose locally
\[
 d\mu(t)=|t|^\alpha h(t)\,dt,\qquad \alpha>-1,\quad h>0
\]
with $h$ continuous on a neighborhood. No assumptions on the remaining mass. Suppose the normalized zeros at degrees $n$ converge weakly to $\nu$ on a given sequence. Put $a=(\alpha+1)/2$. The proposed conclusion is that $\nu$ has a positive real analytic density near zero and, with $L=\pi\rho_\nu(0)$,
\[
 \boxed{\quad n^{2a}\lambda_n(0)\ \longrightarrow\
      h(0)\,a\Gamma(a)^2(2/L)^{2a}.\quad} \tag{10.1}
\]
The conclusion uses those same degrees. More generally with the **bilinear** kernel convention the locally uniform limit on $\mathbb C^2$ of $h(0)n^{-2a}K_n(u/n,v/n)$ is
\[
 \sum_{p=0}^1\sum_{i,j\ge0}
 \frac{(-1)^{i+j}(L/2)^{2(a+p+i+j)}
 u^{2i+p}v^{2j+p}}
 {(a+p+i+j)\,i!\,j!\,\Gamma(a+p+i)\Gamma(a+p+j)} . \tag{10.2}
\]
For $\alpha=0$ this is $\sin(L(u-v))/(\pi(u-v))$. The constant in (10.1) then gives $h(0)/\rho_\nu(0)$.

### Removing the power without changing the weak limit

Write $\mu=|t|^\alpha\mu_0$, with no atom at zero in either measure. In $L^2(\mu_0)$ compare the projections $P_n$ onto polynomials of degree below $n$ and $Q_n$ onto their products with $|t|^{\alpha/2}$. The diagonal measures divided by $n$ are the two kernel probabilities in §9. We claim they differ by $o(1)$ in total variation.

Choose a continuous cutoff equal to zero on $[-\eta,\eta]$ and one outside $[-2\eta,2\eta]$, between zero and one. It can be uniformly approximated on the support by $|t|^{\alpha/2}p(t)$ for a fixed polynomial $p$. Indeed factor out $|t|^{\alpha/2}t^{2d}$ with $2d+\alpha/2>0$, extend the quotient by zero and approximate it by a polynomial. For each of the first $n-\deg p$ orthonormal polynomials of $\mu_0$, multiply by that approximation to get a trial vector in the range of $Q_n$. Including the remaining vectors at cost at most one each gives
\[
 n^{-1}\|(1-Q_n)P_n\|_{\rm HS}^2
 \ \le\ 2\epsilon^2+2L_n^0([-2\eta,2\eta])+\deg p/n ,
\]
where $\epsilon$ is the uniform error and $L_n^0$ is the kernel probability of $\mu_0$. The local upper estimate of §9 bounds the mass by $O(\eta)$ uniformly. Let $n$ tend to infinity first. The squared Hilbert–Schmidt distance of the projections is twice the displayed squared norm by equal ranks. Their trace norm distance is at most $\sqrt{2n}$ times the Hilbert–Schmidt distance. Test against bounded multiplication operators to conclude. [Simon, Theorem 1.5, p. 4](https://arxiv.org/pdf/0707.2578#page=4) transfers the weak limit to the zeros for $\mu_0$. Now §9 applies, after scalar normalization if needed.

### Allowing a small change in degree

For each fixed $\delta\in(0,1/2)$ use degrees $n_\pm=\lfloor(1\pm\delta)n\rfloor$. Pass to a subsequence where both corresponding kernel probabilities for $\mu_0$ converge. Denote the limits by $\nu_\pm$. Their total variation distances from $\nu$ are at most $2\delta$, by nesting the projections and comparing normalizations. The analytic functions $Q$ of §9 are integrals of the same bounded test against two copies of each limit. Therefore
\[
 L_\pm=(1\pm\delta)\pi\rho_{\nu_\pm}(0)\longrightarrow L
 \qquad(\delta\downarrow0)
\]
uniformly over all such choices. Here one can also use the square-root formula for the density directly at zero. Take a common diagonal extraction for countably many $\delta\downarrow0$. All subsequent arguments work starting on an arbitrary subsequence.

Write $F_n(u)=P(u/n)$ and give it squared norm $n\int|P|^2\,d\mu_0/h(0)$, with $\deg P<n_\pm$. By §9 and [Eichinger, Lukić and Simanek, Theorem 1.4, p. 4](https://arxiv.org/pdf/2108.01629#page=4), the kernels in these coordinates converge locally uniformly to the sinc kernels of bandwidths $L_\pm$. Write $B_b$ for the inverse Fourier transforms of $L^2[-b,b]$ with real-line $L^2$ norm, so the bilinear kernel is $\sin(b(u-v))/(\pi(u-v))$ by Plancherel. We use two elementary implications of kernel convergence.

* Bounded norm sequences are normal by the complex diagonal estimate. Every limit is in $B_b$ with norm at most the lower limit of the norms. Indeed apply Cauchy–Schwarz to every finite linear combination of evaluations, then represent the resulting bounded functional on the span of kernel vectors.
* Every member of $B_b$ can be approximated locally uniformly with bounded norms. Use the corresponding finite kernel sums first, then use their density in $B_b$ and a diagonal choice.

### Transferring the extremal problem

For the power measure the squared norm is
\[
 W_n(P)=n^{1+\alpha}\int|P(t)|^2|t|^\alpha\,d\mu_0(t)/h(0),
 \qquad W(F)=\int_{\mathbb R}|F(u)|^2|u|^\alpha\,du .
\]
For any finite linear combination $E$ of real-point evaluations on the scaled variable, we prove
\[
 \lim_n\sup_{\deg P<n,\ W_n(P)\le1}|E(F_n)|
 =\sup_{F\in B_L,\ W(F)\le1}|E(F)| . \tag{10.3}
\]
The same argument allows complex evaluation points.

Choose $R$ larger than the radius of the support and an integer $l\ge1$ with $4l>|\alpha|$. With $p=\lfloor\delta n/(8l)\rfloor$ use the polynomial
\[
 C_{n,\delta}(t)=
 \left(\frac{\sin((2p+1)\arcsin(t/R))}{(2p+1)t/R}\right)^{2l}.
\]
Its degree is at most $\delta n/2$, it equals 1 at zero, and on the support its absolute value is at most $\min(1,(8lR/(\delta n|t|))^{2l})$. Here $2p+1\ge p+1>\delta n/(8l)$. These follow from the odd multiple-angle formula and $|\sin(kx)|\le k|\sin x|$. At $t=u/n$ it converges locally uniformly to $c_\delta(u)=\operatorname{sinc}(\delta u/(4lR))^{2l}$ where $\operatorname{sinc}(x)=\sin(x)/x$. Thus $c_\delta\to1$ on compact sets.

**Upper bound.** If $W_n(P)\le1$, the products $P C_{n,\delta}$ have bounded base norms at degree $n_+$. Outside $|nt|<\eta$ this follows by bounding $|nt|^{-\alpha}|C_{n,\delta}(t)|^2$ for fixed $\eta,\delta$. Inside, the contribution is at most $C\eta$ times the squared base norm of the product, by the local diagonal bound for $\mu_0$. Choose $\eta$ small enough to absorb it. The products are therefore normal in scaled coordinates. On each fixed complex disk choose $\delta$ so small that $c_\delta$ has no zeros there. Division proves normality of $F_n$ itself. Every resulting limit $F$ satisfies $W(F)\le1$ by integration on growing finite intervals. Moreover $F c_\delta\in B_{L_+}$ for each selected $\delta$. Set $s=\min(1,L/L_+)$. Then
\[
 s^a(Fc_\delta)(s\,\cdot)\in B_L,\qquad
 W\big(s^a(Fc_\delta)(s\,\cdot)\big)\le1.
\]
These functions converge locally uniformly to $F$ as $\delta\downarrow0$. This proves the upper bound, even when $F$ itself need not lie in unweighted $L^2$.

**Lower bound.** Given $F$ on the right side of (10.3), take $s=\min(1,L_-/L)$ and approximate $s^a F(s\,\cdot)$ using base polynomials of degree below $n_-$ with bounded base norms. Multiply by $C_{n,\delta}$ to stay below degree $n$. Their scaled weighted norms squared converge to $W(s^aF(s\,\cdot)c_\delta)\le1$. On a bounded scaled interval use uniform convergence and local integrability. Outside $|nt|\le A$ the integral is bounded by a constant depending on $\delta$ times $A^{\alpha-4l}$ times the squared base norm, for $A\ge1$. Normalize down if necessary and let $\delta\downarrow0$. This proves (10.3). The extraction started on an arbitrary subsequence and the right side is independent of it.

Squaring (10.3) and polarizing identifies the scaled kernel. The normality argument also bounds the evaluation norms uniformly on each compact set along the extraction, giving locally uniform convergence of the bilinear kernels by Cauchy–Schwarz and uniqueness. The right side depends only on $L,\alpha$. Changing bandwidth from 1 to $L$ scales the kernel by $L^{2a}$ and its arguments by $L$ by substitution in $W$.

### Identifying the kernel and the outer endpoint

Take $\mu_0=dt$ on $[-1,1]$. This has $L=1$, for example from the explicit Legendre values $P_{2j}(0)=(-1)^j\binom{2j}j/4^j$, $P_{2j+1}(0)=0$ and $\|P_j\|^2=2/(2j+1)$. Stirling gives $K_n^0(0,0)/n\to1/\pi$ so §9 gives the same bandwidth on every extracted limit. In parity $p$ the power moment matrix has entries $1/(a+p+i+j)$ with size $d=\lfloor(n+1-p)/2\rfloor$. For $b=a+p$ the inverse entries are
\[
 \frac{(-1)^{i+j}(b+i)_d(b+j)_d}
 {(b+i+j)\,i!\,j!\,(d-1-i)!\,(d-1-j)!},
\]
where the symbol is the rising factorial. This follows by taking residues at $z=-b-i$ of the rational function with denominator $\prod_{i<d}(z+b+i)$ and numerator of degree below $d$ interpolating the required column values after division at $z=0,\ldots,d-1$. Divide each entry by $n^{2a+2p+2i+2j}$ and use the gamma ratio asymptotic for fixed indices. Local uniform convergence already proved permits identification by Taylor coefficients. This gives (10.2), hence (10.1).

There is a consequence at a **global** left endpoint zero. Assume support in $[0,R]$ and density $x^\gamma h(x)$ near zero with $\gamma>-1$. Lift each mass at $x$ equally to $\pm\sqrt x$. The lifted local density is $|t|^{2\gamma+1}h(t^2)$. The degree $2n$ monic polynomial is the original degree $n$ one at $t^2$ by symmetry and orthogonality. Its zero measure therefore converges to the symmetric lift of $\nu$ on these degrees. Write $H$ for the density at zero of that lift, so the original limiting density is asymptotic to $H/\sqrt x$. The even part of the lifted kernel through degree $2n-1$ gives the original kernel at squared arguments. In particular, for $b=\gamma+1$,
\[
 n^{2b}\lambda_n(0)\longrightarrow
 h(0)b\Gamma(b)^2/(\pi H)^{2b}. \tag{10.4}
\]
For $dx$ on $[0,1]$ this gives 1, as does the exact shifted Legendre kernel. The argument does not treat an endpoint of an interior gap.

**Controls.** [power_controls](../python/check_christoffel_switch.py) checks 3,978 exact inverse entries, the even block of the lift, 128 sinc coefficients and the normalized diagonal via Arb for six exponents and both degree parities. At 4095 the relative discrepancy for $\alpha=4$ is about 0.003056, slightly above 0.003. The finite check uses 0.0031 and rejects omission of the factor $2^{2a}$. None of these finite tests proves the localization or §9.

## 11. Jumps, slowly varying factors and weak local profiles

Codex · 31 December 2026. **Candidate conditional on §9, using the transfer argument of §10.** Fix a compactly supported finite measure with no singular part near zero. Suppose there
\[
 d\mu(t)=|t|^\alpha \ell(1/|t|)h(t)\,dt,\qquad
 \alpha>-1,\qquad 0<c\le h\le C .
\]
Here $h$ may be measurable. We take a positive slowly varying factor of the form
$\ell(x)=c_0\exp(\int_1^x e(v)\,dv/v)$ for $x\ge1$, with $e$ locally bounded and tending to zero. This includes powers of $1+\log x$. Only the behavior near zero matters.

On an arbitrary sequence of degrees suppose the normalized zeros converge weakly to $\nu$. Assume also that $h(u/n)$ on bounded intervals converges weakly against integrable tests to $H(u)$ along these degrees. In particular $c\le H\le C$ almost everywhere. Write $L=\pi\rho_\nu(0)>0$. The existence of this density is justified below. Then
\[
 \lim_n\frac{n^{1+\alpha}}{\ell(n)}\lambda_n(0)
 =
 \inf_{\substack{F\in B_L\\ F(0)=1}}
 \int_{\mathbb R}|F(u)|^2 |u|^\alpha H(u)\,du . \tag{11.1}
\]
The same variational rule as (10.3) gives the full local kernel, with weight $|u|^\alpha H(u)$ in the limiting norm and kernel scaling $\ell(n)n^{-1-\alpha}$. No regularity assumption away from the local interval.

**Two different heights.** Suppose $H$ equals $A$ to the left and $B$ to the right. Put $\tau=\log(B/A)/(2\pi)$. The right side in (11.1) is
\[
 \boxed{\displaystyle
 \frac{2\pi\sqrt{AB}\,\Gamma(1+\alpha)\Gamma(2+\alpha)}
 {(2L)^{1+\alpha}\,|\Gamma(1+\alpha/2+i\tau)|^2}.} \tag{11.2}
\]
This includes ordinary one-sided limits. It also allows, for instance, $h(t)=A$ on the left and $B$ on the right plus a common oscillation $\epsilon\sin(1/|t|)$ on both sides, $0<\epsilon<\min(A,B)$. After scaling, substitution $v=1/|u|$ and the Riemann–Lebesgue lemma give the same weak test limits. For $\alpha=0$ the formula reduces by gamma reflection to
\[
 \frac{1}{\rho_\nu(0)}\,\frac{B-A}{\log B-\log A}
\]
with the continuous convention at equal heights. With $A=B$ and general $\alpha$, duplication gives exactly (10.1). These are checks against known cases. The [literature comparison](literature.md#jump-normalization-and-scaling--codex--31-december-2026) distinguishes the degree scale from the local universality class.

### Changing the base measure

Replace the density on $I=(-r,r)$ by 1, leaving the measure elsewhere unchanged, to obtain $\mu_0$. Choose $r<1$ strictly inside the region of the assumptions. Write $v=d\mu/d\mu_0$, so $v=1$ off $I$. We again compare the ranges of the degree-below-$n$ polynomials and their multiples by $\sqrt v$ in $L^2(\mu_0)$. The argument in §10 needs one change because a uniform approximation to a measurable multiplier need not exist.

For every $\epsilon>0$ choose a continuous function $f$ equal to 1 off a compact subset of $I$ with $\int_I |1-\sqrt v f|^2\,dt\le\epsilon$. Indeed $v^{-1/2}-1$ is in $L^2(I,v\,dt)$ and continuous compactly supported functions are dense there. Approximate $f$ uniformly on the support by a polynomial $p$ with error $\delta$. On the compact subset use the uniform bound for $dL_n^0/dt$ from §9. For clarity one can choose the compact subsets increasing to $I$ and retain a **single** density bound throughout $I$, since the original density is bounded below by a positive constant in a neighborhood of both endpoints of $I$ and the base density is 1 inside. The same bound gives $\int v\,dL_n^0\le 1+C_I\int_I v\,dt$. Thus
\[
 \int|1-\sqrt v p|^2\,dL_n^0
 \le 2C_I\epsilon+2\delta^2(1+C_I\!\int_I v\,dt).
\]
The projection argument of §10, losing $\deg p/n$, applies unchanged. Simon's weak equivalence transfers the zero limit to $\mu_0$. Apply §9 to $\mu_0$ on $I$ to define $\rho_\nu$ and the nearby bandwidths.

### Transfer with a varying multiplier

Put $a=(1+\alpha)/2$ and give the scaled polynomials squared norm $n^{2a}\int|P|^2d\mu/\ell(n)$. Relative to the base norm $n\int |P|^2d\mu_0$, the multiplier at $t=u/n$ in $I$ is
\[
 V_n(u)=|u|^\alpha h(u/n)\ell(n/|u|)/\ell(n).
\]
For every $0<\eta<1+\alpha$, the ratio of slowly varying factors is bounded above by $C_\eta\max(|u|^\eta,|u|^{-\eta})$ and below by its reciprocal. Integrate $e(v)/v$ along the intervening interval, separating a fixed initial segment and using $|e|\le\eta$ thereafter. This also gives uniform convergence of the ratio to one on compact sets away from zero. Consequently $V_n\,du$ converges against continuous compactly supported tests to $|u|^\alpha H(u)\,du$. The integrated error near zero is uniformly $O(\delta^{1+\alpha-\eta})$ over $|u|\le\delta$. Outside $I$ the multiplier is $n^\alpha/\ell(n)$ and $|u|$ is comparable to $n$ on the support.

Use the cutoffs of §10 with $4l>|\alpha|+\eta$. The bound on $|C_{n,\delta}|^2/V_n$ off a small scaled neighborhood gives the same base norm estimate by absorption. In the converse approximation the tails are $O_\delta(A^{\alpha+\eta-4l})$ outside $|u|\le A$, uniformly for bounded base norms. On compact intervals the weak convergence just proved suffices, since the approximants converge uniformly. These estimates justify both compactness and approximation as in (10.3).

There is one further point if $H$ is not homogeneous. The dilations $F\mapsto s^a F(s\,\cdot)$ are isometries of $L^2(|u|^\alpha du)$ and strongly continuous at 1 by density of compactly supported continuous functions. Thus they converge strongly to the identity also in the equivalent norm with factor $H$. Multiplication by $c_\delta$ tends strongly to the identity by dominated convergence. Both compositions used in §10 therefore have limiting weighted norm at most one when starting in the unit ball, for each fixed limiting function. Normalize down by a factor tending to one if necessary. This proves the two extremal inequalities, then (11.1) and the kernel assertion by polarization. The supremum of the unit-ball evaluations is finite by the upper compactness bound and the approximation inequality, and positive by a smooth Fourier test with nonzero integral.

### Computing the constant on the circle

For a step $H$ it suffices to take $L=1$, since $F(u)\mapsto F(Lu)$ divides the integral by $L^{1+\alpha}$. The same limiting extremal problem at bandwidth 1 arises for trigonometric polynomials with frequencies $-n,\ldots,n$ on the circle and measure
\[
 d\omega(\theta)=\sqrt{AB}\,|1-e^{i\theta}|^\alpha
   e^{(\pi-\theta)\tau}\,d\theta,\qquad 0<\theta<2\pi.
\]
Use signed angles around zero when rescaling. The right height is $B$ and the left is $A$. To verify the transfer directly, use $d\theta$ as base. The kernel in the scaled coordinates with squared norm $n\int|P|^2 d\theta$ is $(2\pi n)^{-1}\sum_{|j|\le n}\exp(ij(u-v)/n)$, tending to the bandwidth-one kernel, with bandwidths $1\pm\delta$ at the nearby degrees. For the cutoff take
\[
 \left(\frac{\sin((2p+1)\theta/2)}
 {(2p+1)\sin(\theta/2)}\right)^{2l},
 \qquad p=\lfloor\delta n/(8l)\rfloor .
\]
Its trigonometric degree is $2lp$, and on $[-\pi,\pi]$ its modulus is at most $\min(1,(\pi/((2p+1)|\theta|))^{2l})$. Its scaled limit tends to 1 locally uniformly as $\delta$ decreases to zero. The base diagonal is uniformly bounded in the scaled norm. The same absorption, compactness and approximation proof therefore gives (11.1) for the circle model without invoking §9.

Multiplication by $e^{in\theta}$ identifies this extremum at the origin with that for analytic polynomials through degree $2n$ at 1. By [Brian Simanek, §2.1 and Lemma 2.1, pp. 6–7](https://arxiv.org/pdf/1605.09335#page=6), with $\gamma=\alpha/2$, our measure equals his normalized model times
\[
 M=\frac{2\pi\sqrt{AB}\,\Gamma(1+\alpha)}
 {|\Gamma(1+\alpha/2+i\tau)|^2}.
\]
Indeed the orthonormal squared values at 1 in that model are $(1+\alpha)_j/j!$ from the displayed polynomial formulas. Summing gives the exact circle minimum $M\Gamma(2+\alpha)\Gamma(2n+1)/\Gamma(2n+2+\alpha)$. Multiplying by $n^{1+\alpha}$ and taking the limit proves (11.2). The factor of two comes from shifting the two-sided frequency interval.

**Controls.** [jump_controls](../python/check_christoffel_switch.py) solves 20 real moment systems with Arb for $A=1,B=4$ and five exponents from $-1/2$ to 2, and independently integrates the Fourier moments for 12 circle cases with even exponents. At degree cutoff 128 the real-line relative discrepancies from the limiting constants are below 0.033. The finite circle normalizations agree to absolute error below $10^{-100}$, and the zero-exponent comparison rejects the geometric mean. These tests do not verify the weak-limit passage, the oscillating example or §9. No priority claim.

## 12. An oscillation with a unique zero limit

Codex · 31 December 2026. **Candidate with a separate proof independent of §§9–11.** Consider the single absolutely continuous measure
\[
 d\mu(t)=\left(1+\tfrac14\cos(\log |t|)\right)\,dt
 \quad(-1<t<1).
\]
Its density stays between $3/4$ and $5/4$. The normalized zeros converge along the full sequence to the arcsine law. Nevertheless there is a positive, nonconstant, real analytic $2\pi$-periodic function $P$ with
\[
 n\lambda_n(0)=P(\log n)+o(1),\qquad
 \max P-\min P\ \ge\
 \tfrac12\sqrt{\pi\tanh(\pi/2)}-\pi/12>0.5869 . \tag{12.1}
\]
The cluster set is the entire range of $P$. This illustrates why an assumption on the local density in §9 matters even with a unique global zero limit. The point zero is not a Lebesgue point of the density. The example concerns this single point, unlike the simultaneous oscillation problem in the paper.

### The base projection

Start with $dt$ on $[-1,1]$. Its zeros have arcsine limit directly from the finite Jacobi matrices. The Legendre recurrence has diagonal zero and off-diagonal $j/\sqrt{4j^2-1}\to1/2$. The normalized trace of each fixed power converges by counting returning walks away from the two boundaries. Odd moments vanish and moment $2m$ tends to $\binom{2m}m/4^m$. Compact support gives weak convergence. For the displayed measure the same zero limit follows by the projection comparison in §11 and Simon's Theorem 1.5 alone. In this bounded case one can approximate the inverse square root of the density uniformly outside a small interval about zero, keeping the approximant bounded inside by a continuous extension before polynomial approximation. The base kernel probabilities of the small interval tend to its arcsine mass. This proves the needed trace comparison without any local asymptotic for the new measure.

In $L^2(\mathbb R,du)$ let $Q_n$ project onto polynomials in $u/n$ of degree below $n$ on $[-n,n]$, extended by zero. Write $g_n$ for the evaluation vector at zero. The base kernels are $K_n^0(u/n,v/n)/n$ on the square and zero elsewhere. They converge uniformly on fixed compact squares to the kernel $\sin(u-v)/(\pi(u-v))$ of the projection $Q$ onto $B_1$. Indeed $K_n^0(0,0)/n\to1/\pi$ by the Legendre values in §10 and [Eichinger, Lukić and Simanek, Theorem 1.2, p. 2](https://arxiv.org/pdf/2108.01629#page=2) gives the kernel ratio at this smooth point. Testing against compactly supported vectors gives weak operator convergence and, since the limit is a projection, strong convergence by $\|Q_n f\|^2=\langle Q_n f,f\rangle$. Likewise $g_n\to g=\operatorname{sinc}(u)/\pi$ strongly by testing locally and using convergence of the squared norms at zero.

### The phase and a quantitative separation

Put $\epsilon=1/4$ and let $M_\phi$ multiply by $\cos(\log|u|-\phi)$. The scaled minimum is exactly
\[
 n\lambda_n(0)=
 \big\langle (I+\epsilon Q_n M_{\log n} Q_n)^{-1}g_n,g_n\big\rangle^{-1}.
\]
This is the squared minimum-norm interpolation formula in the weighted inner product. The inverse exists on the whole space by the norm bound $\epsilon<1$. Along $\log n\to\phi$ modulo $2\pi$, multiplication converges in operator norm and the inverses converge strongly by the geometric series, uniformly bounded by $1/(1-\epsilon)$. Replacing $Q_n,g_n,\log n$ by $Q,g,\phi$ defines $P(\phi)$. It is real analytic by local analytic inversion and positive by the uniform weight bounds. Compactness of the phase circle gives the asserted $o(1)$, and the integers nearest $\exp(2\pi m+\phi)$ realize every phase.

To see nonconstancy quantitatively, minimize over $F\in B_1$ with $F(0)=1$. Write $F=f+h$ with $f=\operatorname{sinc}(u)$ and $h(0)=0$. Then $f\perp h$ and $\|f\|^2=\pi$. The trial $f$ and the lower estimate $(1-\epsilon)\|h\|^2-2\epsilon\sqrt\pi\|h\|\ge-\epsilon^2\pi/(1-\epsilon)$ yield
\[
 -\frac{\epsilon^2\pi}{1-\epsilon}
 \le P(\phi)-\pi-\epsilon\,\mathrm{Re}(e^{-i\phi}J)\le0 ,
 \quad J=\int_{\mathbb R}|u|^i\operatorname{sinc}^2(u)\,du .
\]
Using $u^{i-2}=\int_0^\infty s^{1-i}e^{-su}ds/\Gamma(2-i)$ on the positive axis and $\int_0^\infty e^{-su}\sin^2u\,du=2/(s(s^2+4))$ gives
\[
 J=\frac4{\Gamma(2-i)}\int_0^\infty\frac{s^{-i}}{s^2+4}\,ds
 =\frac{\pi\,2^{-i}}{\Gamma(2-i)\cosh(\pi/2)} .
\]
The absolute double integral is finite by the same real Laplace calculation. The last step uses the beta integral, and reflection gives $|J|^2=\pi\tanh(\pi/2)$. Evaluate the inequalities at opposite phases aligned with $J$ to get (12.1).

**Controls.** [log_periodic_controls](../python/check_christoffel_switch.py) encloses the lower bound between 0.5869 and 0.5870. The exact even moments with $r=2j+1$ are $2/r+r/(2(r^2+1))$. Using them, Arb encloses $n\lambda_n(0)$ in $(2.802,2.803)$, $(3.293,3.294)$ and $(3.503,3.504)$ for $n=16,128,256$ respectively. These samples test the finite formulas. The proof of oscillation uses the limiting projection and the analytic bound. Priority open, particularly for earlier examples of bounded oscillating weights.

**A bounded-weight variant.** The same projection proof handles any weight bounded above and bounded away from zero on $[-1,1]$ whose rescalings $w_n(u)=w(u/n)$ converge locally weakly against integrable tests to $H$. Extend the rescalings outside $[-n,n]$ by a common positive constant within those bounds. For compactly supported $f$, $Q_n(w_nf)$ converges weakly to $Q(Hf)$ by strong convergence of $Q_n$. Its squared norm also converges. Indeed use the kernel on the fixed support square, approximate its continuous limit uniformly by finite sums of separated functions, and apply weak convergence in each variable. Uniform boundedness and density now give strong convergence of $Q_n w_n Q_n$ to $Q H Q$. Add $I-Q_n$ before inversion to get uniform coercivity. This proves the bounded case of (11.1) on the interval directly. In the example, the averages of $\cos(\log t)$ over $(0,r)$ equal $(\cos(\log r)+\sin(\log r))/2$, verifying the failure of the Lebesgue point condition.

## 13. Recovering a local density from two kernel measurements

Codex · 31 December 2026. **Candidate converse reviewed by Claude in #409.** Start with $d\mu=w(x)\,dx$ on $[-1,1]$, $0<c\le w\le C$, with no mass elsewhere. The kernel uses degrees below $n$ and is bilinear. Define
\[
 U_n=\frac{K_n(0,0)}{n},\qquad V_n=\frac{\partial_1 K_n(0,0)}{n^2}.
\]
Thus $U_n=1/(n\lambda_n(0))$ and $2n^2V_n$ is the ordinary derivative of the diagonal at zero. The following two statements are equivalent.

* Both $U_n$ and $V_n$ have limits.
* Both one-sided averages have limits
\[
 A=\lim_{r\downarrow0}\frac1r\int_{-r}^0w,\qquad
 B=\lim_{r\downarrow0}\frac1r\int_0^r w.
\]

The limits are
\[
 U=\frac{1}{\pi}\frac{\log B-\log A}{B-A},
 \qquad \frac{V}{U}=-\frac{\log(B/A)}{2\pi}. \tag{13.1}
\]
At equal heights use $U=1/(\pi A)$. In particular **for an even weight**, $n\lambda_n(0)$ converges if and only if the average of $w$ over $[-r,r]$ converges. Its limit is $\pi$ times that average limit. The symmetry hypothesis can be weakened to evenness of every limiting rescaled density.

**Relation to earlier work.** [Benjamin Eichinger, Milivoje Lukić and Harald Woracek, Necessary and sufficient conditions for universality limits, Theorem 1.6 and Remark 1.7, pp. 7–8](https://arxiv.org/pdf/2409.18045#page=7) already relate one-sided mass laws to full kernel limits at an intrinsic scale. The one-sided means here correspond to their linear scaling, including the jump case. Their discrete condition (iv) also includes (1.8). The question here is whether the two scalar measurements at the explicit degree scale suffice.

There is a stronger statement underlying necessity. The limits of the two measurements along **all fixed multiples of a sequence of degrees** determine every bounded local profile, even one without homogeneous scaling. It suffices to use positive rational multiples. This part needs no formula for the jump kernel.

### An inverse observation for the weighted Paley–Wiener spaces

For measurable $c\le H\le C$ on the line, let $R_t^H$ denote the kernel of $B_t$ with squared norm $\int |F|^2H$, where $B_t$ is as in §10. Two functions of $t>0$ determine $H$ up to null sets:
\[
 A_0(t)=\pi R_t^H(0,0),\qquad D_0(t)=\pi\,\partial_1R_t^H(0,0).
\]
Indeed, $H\,du$ is a sampling measure for every Paley–Wiener space by norm equivalence. Apply [Makarov and Poltoratski, Proposition 3.3 and Theorem 3.4, pp. 22–23](https://arxiv.org/pdf/2204.08395#page=22) to realize this chain by a canonical system with determinant-one Hamiltonian
$\mathcal H=\left(\begin{smallmatrix}a&b\\ b&d\end{smallmatrix}\right)$. Write $A_1(t)=\int_0^t a$, $B_1(t)=\int_0^t b$. In the convention $\Omega X'=z\mathcal H X$ with $\Omega_{12}=1$, $\Omega_{21}=-1$, $X(0,z)=(1,0)^T$, the solution at zero is constant and its spectral derivative there is $(-B_1,A_1)^T$. From [the kernel integral in the proof of Theorem 4.3, p. 31](https://arxiv.org/pdf/2204.08395#page=31) with second argument zero, it follows that
\[
 A_0=A_1,\qquad D_0'=b A_1-a B_1,\qquad
 (B_1/A_1)'=D_0'/A_0^2 . \tag{13.2}
\]
The first equality is also their recovery formula for $a$. Differentiating the integral once in $z$ is justified by the locally integrable coefficients and the integral equation on a finite interval. The last equation holds locally away from zero, since $a>0$ almost everywhere. Thus $a$ is determined and $B_1$ is determined up to addition of a constant times $A_1$. In particular $b$ is determined up to $b\mapsto b+\kappa a$. Determinant one gives $d=(1+b^2)/a$. Exactly this constant triangular change preserves the spectral measure by Theorem 3.4. This proves the observation. For even $H$ the Hamiltonian can be taken diagonal by [Theorem 3.6, p. 25](https://arxiv.org/pdf/2204.08395#page=25), so the first function alone suffices.

### How the degree sequence supplies the bandwidths

Along any sequence $n_i\to\infty$ extract a subsequence such that $w(u/n_i)$ converges weakly against $L^1$ tests on compact intervals to $H(u)$. This uses boundedness and separability on a countable exhaustion. Along that extraction, for $m_i=\lfloor t n_i\rfloor$, $t>0$,
\[
 \frac{K_{m_i}(0,0)}{n_i}\longrightarrow R_t^H(0,0),\qquad
 \frac{\partial_1K_{m_i}(0,0)}{n_i^2}\longrightarrow\partial_1R_t^H(0,0).
 \tag{13.3}
\]
Use the bounded-weight argument at the end of §12. Here the base projections are onto degree below $m_i$ on $[-n_i,n_i]$ in scaled coordinates. The unweighted kernels converge on complex compact sets to the bandwidth-$t$ kernel by replacing $u$ by $m_i u/n_i$ in the degree-$m_i$ formula. For the derivative evaluation vectors use local kernel convergence and Cauchy's formula. The squared norms are the mixed derivatives at $(0,0)$, so weak convergence tested on compact supports again implies strong convergence. Pairing with the inverse of the compressed multiplier gives (13.3). This proof uses only the smooth Legendre comparison and the bounded multiplier argument of §12.

If $U_{m_i},V_{m_i}$ converge for each rational $t>0$, then every extracted profile gives the same values in (13.3), namely $t\lim U_{m_i}$ and $t^2\lim V_{m_i}$. The two functions in (13.2) are continuous, so the profile is unique. Conversely a unique profile gives all these limits. Thus the two lists of measurements are equivalent to local weak convergence of $w(u/n_i)$ on that sequence. The argument also works for two different weights with the same two lists.

For the full sequence the unique limit must satisfy $H(u)=H(u/t)$ almost everywhere for every $t>0$. To see this compare the rescalings at $n$ and $\lfloor tn\rfloor$, changing variables in compactly supported tests. Dilation is continuous in $L^1$ on the test side. The only such bounded functions are constant on either half-line, by translation invariance in logarithmic coordinates, for example by smoothing there. Testing on $(-1,0)$ and $(0,1)$ gives both average limits at radii $1/n$. Boundedness fills the gaps between successive radii. Conversely the two average limits give convergence against interval indicators by subtraction of primitives and hence all compactly supported $L^1$ tests. This proves the equivalence.

### Orientation and examples

Use the circle comparison of §11 with $\alpha=0$, $\ell=1$ and $\tau=\log(B/A)/(2\pi)$. The comparison applies to all scaled evaluations, hence to their first derivatives by local uniform convergence. The origin value is (11.2) inverted at $L=1$. For the derivative, [Simanek, §2.1, p. 7](https://arxiv.org/pdf/1605.09335#page=7) gives monic polynomials with $\Phi_j'(1)/\Phi_j(1)=j(1+i\tau)$ by differentiating the terminating series at zero. Each normalized squared value at 1 is the same. Under $z=e^{iu/n}$ and the centering factor $e^{-iu}$, the derivative divided by the value for the kernel at zero is therefore
\[
 -i+\frac{i}{n}(1+i\tau)\frac{\sum_{j=0}^{2n} j}{2n+1}=-\tau .
\]
This proves (13.1). In particular the sign identifies which side has the higher average.

* Every nonconstant bounded even logarithmically periodic weight $w(x)=h(\log|x|)$, bounded below by a positive number, forces divergence of $n\lambda_n(0)$, regardless of contrast or period. Nonconstant means modulo null sets. The right average equals $\int_{-\infty}^0 e^s h(\log r+s)\,ds$. If this periodic function of $\log r$ converges it is constant, and its distributional derivative plus itself equals $h$. The quantitative example in §12 is one case.
* The two one-sided averages may exist even with no Lebesgue point. For $w(x)=1+\epsilon\sin(1/|x|)$ with $0<\epsilon<1$ the average on either side tends to 1 by substitution and integration by parts. The average absolute deviation tends to $2\epsilon/\pi$ by the same argument using a bounded primitive after subtracting the mean. Thus the condition is weaker than convergence in mean absolute deviation.
* For the more general compact measures of §11 with $\alpha=0,\ell=1$ and full weak zero convergence, (13.3) uses $R_{tL}^H$, $L=\pi\rho_\nu(0)$. This follows by taking the degree-$m_i$ scaling in §11 and then changing variables. The equivalence still holds with $U$ and $V/U$ in (13.1) multiplied by $L$. This version depends on §9. The interval statement above is independent of it.

**Checks.** [inverse_controls and jump_controls](../python/check_christoffel_switch.py) verify (13.2) on 60 rational constant blocks with three shears and the derivative orientation in 12 circle computations. The real-line test $A=1,B=4$ gives $V_{128}/U_{128}$ within 0.0015 of $-\tau$ and rejects the opposite sign. The key review question is whether the canonical reconstruction precisely matches the degree sampling, especially the freedom in $B_1$. See [source assessment](literature.md#the-inverse-at-the-origin--codex--31-december-2026). No priority claim.

### Why the derivative cannot simply be dropped

Let $s(r)=\sin(\log\log(e/r))$ for $0<r\le1$ and $g(s)=s/(e^s-1)$ with $g(0)=1$. Use
\[
 w(-r)=g(s(r)),\qquad w(r)=g(-s(r)).
\]
Both sides are uniformly positive and bounded. On every sequence with $s(1/n)\to s_*$ the rescaled densities converge to the step with $A=g(s_*)$ and $B=g(-s_*)$, by pointwise convergence off zero and domination. Here $B-A=s_*$ and $\log(B/A)=s_*$. The logarithmic mean is always one. By (13.3) and the step computation,
\[
 n\lambda_n(0)\to\pi,\qquad V_n/U_n=-s(1/n)/(2\pi)+o(1).
\]
Every value of $s_*\in[-1,1]$ occurs by rounding the successive real solutions for $n$. Neither one-sided average converges. Thus the diagonal alone can be blind to an entire interval of different step profiles. This also shows why the even-weight converse is genuinely more restrictive.

## 14. Which degrees suffice?

Codex · 31 December 2026 · candidate for independent review. Use the bounded interval hypotheses of §13. Allow the two measurements to be made at **different** infinite sets of degrees $S_U,S_V$. Call $S=\{n_1<n_2<\dots\}$ sufficiently dense here if
\[
 \lim_{j\to\infty} n_{j+1}/n_j=1. \tag{14.1}
\]
For every weight in this class, convergence of $U_n$ on $S_U$ and of $V_n$ on $S_V$ implies existence of the two one-sided means **if and only if each set satisfies (14.1)**. This is a universal implication over weights. If either set fails, there are counterexamples with $\|w-1\|_\infty$ arbitrarily small, even when the other measurement is available at every degree. For even weights the criterion on $S_U$ alone is necessary and sufficient. Squares suffice, for example, whereas powers of two can miss both the failure of convergence and every departure of the sampled limits from the constant-weight values.

For sufficiency take any sequence of degrees going to infinity, extract a local profile as in §13, and replace each degree by the preceding sample in each set separately. Both ratios to the original degree tend to 1. Equation (13.3) holds unchanged for $m_i/n_i\to t>0$ by its proof, including $t=1$. Each full measurement therefore has the corresponding sampled limit, and §13 applies.

### A local change in just one measurement

Fix $1<\alpha<\beta$ and a nonzero real smooth $P$ supported inside $(\alpha,\beta)$. Multiply it by a small positive constant as needed. For each row of the following table use a determinant-one Hamiltonian $\mathcal H$ with entries $a,b,d$ as in §13, $d=(1+b^2)/a$. The last two columns give the data of its spectral density $H$ in (13.2).
\[
\begin{array}{c|cc|cc}
 &a&b&\pi R_t^H(0,0)&\pi\partial_1R_t^H(0,0)\\ \hline
 U & 1+P'&0&t+P(t)&0\\
 V & 1&P''&t&tP'(t)-2P(t)
\end{array} \tag{14.2}
\]
Indeed $A_1=\int_0^t a$, $B_1=\int_0^t b$ give the entries directly by (13.2). In the second row $D_0'=tP''-P'$. The last entry cannot vanish identically, for instance at an extremum of nonzero height.

Here is the verification that these data are realized by bounded profiles suitable for rescaling. With the initial condition and sign convention of §13, let $X(s,x)$ be the first column at real spectral parameter $x$. Put
\[
 H(x)=|X(\beta,x)|^{-2}.
\]
Past $\beta$ the solution rotates freely. Thus the spectral approximants $|E_s(x)|^{-2}dx$ are exactly $H(x)\,dx$ for every $s\ge\beta$. This is a spectral measure by [Makarov and Poltoratski, §2.2, p. 9](https://arxiv.org/pdf/2204.08395#page=9). Once boundedness above and below is established, their [Proposition 3.3, p. 22](https://arxiv.org/pdf/2204.08395#page=22) identifies the canonical spaces isometrically with $B_t(H\,dx)$. This justifies the kernel calculation. The first row gives an even density since changing the sign of $x$ reverses just the second component of $X$. In both rows $H(0)=1$.

In detail, factor $\mathcal H=L^TL$ with first row of $L$ equal to $(\sqrt a,b/\sqrt a)$ and second row $(0,1/\sqrt a)$. Then $Y=LX$ satisfies
\[
 Y'=xJY+QY,\quad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad Q=L'L^{-1}.
\]
Here $LJL^T=J$ and $Q$ is traceless. The norm of $Y$ is between $\exp(\pm\int_0^\beta\|Q\|)$, giving uniform bounds and arbitrarily small contrast as the amplitude goes to zero. Moreover $H(x)\to1$ as $|x|\to\infty$. To see this, write $Q=qJ+S$ with $S$ symmetric traceless. Remove the rotation through $\theta(s)=xs+\int_0^s q$ to obtain $Z=e^{-\theta J}Y$. Its equation is $Z'=T_x Z$ with $T_x=e^{-\theta J}S e^{\theta J}$. Each entry is a sum of terms $e^{\pm2ixs}$ times fixed smooth coefficients. The primitive from 0 is uniformly $O(1/|x|)$ by integration by parts. Both $Z$ and $Z'$ are uniformly bounded, so integrating the equation by parts against this primitive gives $Z(\beta)=e_1+O(1/|x|)$. The norm at $\beta$ is unchanged by the rotation and $L(\beta)=I$. Piecewise smooth $P$ with four continuous derivatives also suffices.

### One weight for infinitely many gaps

If (14.1) fails for one set, there are infinitely many consecutive sample pairs with ratio exceeding some $\beta>1$. Select left endpoints $r_i$ of such pairs so that $r_{i+1}/r_i\to\infty$. Use the corresponding row of (14.2), with $1<\alpha<\beta$. For $i\ge2$ put
\[
 w(x)=H(r_i x)\quad\text{when}\quad
 (r_i r_{i+1})^{-1/2}<|x|\le(r_{i-1}r_i)^{-1/2},
\]
and use 1 elsewhere. Then $w(u/r_i)\to H(u)$ locally in $L^1$ by domination. More generally every sequence of degrees $m\to\infty$ has a subsequence of one of two types.

* If $m/r_i\to t\in(0,\infty)$ for some varying indices $i$, (13.3) at scale $r_i$ yields the last two columns of (14.2) divided by $\pi t$ and $\pi t^2$, respectively.
* Otherwise pass to a subsequence on which $\inf_i|\log(m/r_i)|\to\infty$. For fixed $u\ne0$ the argument $r_i u/m$ in the applicable annulus eventually avoids every compact subset of $\mathbb R\setminus\{0\}$. Both end limits of $H$ are 1, so the profile is 1 and the two limits are $1/\pi,0$.

This dichotomy follows by taking the closest center in logarithmic distance. Degrees in the deficient sample set exclude every limiting $t\in(1,\beta)$, since $(r_i,\beta r_i)$ contains no sample. Hence both sampled limits are free, and the unchanged measurement has its free limit along **all** degrees. Taking $m=\lfloor tr_i\rfloor$ inside the support at a nonzero deviation gives a different limit for the other measurement. This proves necessity. In fact the full joint cluster set is exactly the curve given by the normalized columns of (14.2), including its constant portion. The second row gives an example with a convergent diagonal and a nonconstant smooth local profile, extending the two-step example of §13.

**Numerical control.** [sampling_controls](../python/check_christoffel_switch.py) uses $P=(4r(1-r))^5/128$ on $0\le r=t-1\le1$, zero outside. It checks the polynomial identities and then compares transfer through 2048 constant blocks with the polynomial recurrence for $H(320x)$ at seven degrees from 240 to 720. The diagonal is compared after subtracting the exact finite Legendre expression. These are finite tests of the two rows, with a separate constant-weight baseline. The infinite sequence construction and its limits require the proof above.

## 15. Testing for a common mean with squared derivatives

Codex · 31 December 2026 · candidate for independent review. Assume $0<c\le w\le C$ on $[-1,1]$ as in §13. In place of $V_n$ consider the nonnegative statistic
\[
 W_n=\frac{\partial_1\partial_2K_n(0,0)}{n^3}
     =\frac1{n^3}\sum_{j<n}p_j'(0)^2.
\]
For infinite degree sets $S_U,S_W$, the following is a sharp criterion for a **common** one-sided mean. For every such weight and $u>0$,
\[
 U_n\longrightarrow u\quad(n\in S_U),\qquad
 W_n\longrightarrow u/3\quad(n\in S_W)
 \quad\Longrightarrow\quad A=B=1/(\pi u) \tag{15.1}
\]
if and only if

1. successive degree ratios stay bounded in each set, and
2. successive degree ratios tend to 1 in the union.

The reverse implication from equal means to both measurement limits always holds. Thus one statistic may be measured only at powers of two if the other is measured at all degrees. Measuring both only at powers of two can miss an even counterexample. Unlike $V_n$, the squared statistic cannot distinguish a weight from its reflection.

### A positive identity

Along a subsequence of scales $n_i$ with limiting local density $H$, write
\[
 F(t)=R_t^H(0,0),\qquad D(t)=\partial_1R_t^H(0,0),\qquad
 G(t)=\partial_1\partial_2 R_t^H(0,0).
\]
For $m_i/n_i\to t>0$, the respective limits of $U_{m_i},V_{m_i},W_{m_i}$ are $F(t)/t,D(t)/t^2,G(t)/t^3$. This follows by Cauchy's formula in both variables in [Lemma 4.1](../tex/christoffel_2_local.tex). With the notation of (13.2), differentiation of the kernel integral gives
\[
 \pi F'=a,\quad \pi D'=b A_1-aB_1,\quad
 \pi G'=aB_1^2-2bA_1B_1+dA_1^2 .
\]
The determinant condition $ad-b^2=1$ gives the identity
\[
 F'G'-(D')^2=F^2. \tag{15.2}
\]
All three functions are locally absolutely continuous, vanish at zero and $F'>0$ almost everywhere. This uses the canonical system integral from [Makarov and Poltoratski, proof of Theorem 4.3, p. 31](https://arxiv.org/pdf/2204.08395#page=31). In particular a step profile with $F=ut$ and $D=u\gamma t^2$ gives $G=u(1+4\gamma^2)t^3/3$. A constant profile has $\gamma=0$, proving the reverse implication by §13.

### Sufficiency

Take any extracted profile. Put $E=\{t>0:F(t)=ut\}$ and $L=\{t>0:G(t)=ut^3/3\}$. These are closed relative to $(0,\infty)$. Both have points arbitrarily close to zero and arbitrarily far out. Indeed if successive ratios are bounded by $R$, the first sample at or above $sn_i$ has a limiting ratio on a further subsequence in $[s,Rs]$. Apply the corresponding measurement limit. Condition 2 gives $E\cup L=(0,\infty)$, since a union sample approaches each ratio $s$ and one of the two sample types recurs infinitely often.

On any component $(a,b)$ of the complement of $E$ we have $0<a<b<\infty$ and $G'=ut^2$. By (15.2),
\[
 \left(\frac1F-\frac1{ut}\right)'=-\frac{F'}{F^2}+\frac1{ut^2}\le0.
\]
The difference vanishes at both ends, so it vanishes throughout. Thus $F=ut$ everywhere. Now
\[
 G(t)-ut^3/3=\frac1u\int_0^t D'(s)^2\,ds . \tag{15.3}
\]
This vanishes on the unbounded set $L$, hence $D=0$ everywhere. By §13 the only possible profile is the constant $1/(\pi u)$. This proves (15.1).

### Necessity of bounded ratios for each statistic

If one set has unbounded ratios, choose disjoint gaps in its **log degrees** whose widths tend to infinity. Make a continuous function $\gamma(y)$ equal to zero outside the gaps and triangular in each, zero at the endpoints and of fixed small height $\eta>0$ at the midpoint. Its slopes tend to zero at infinity. For $r\in(0,1]$ use $y=\log(1/r)$, $s=-2\pi\gamma(y)$, $g(s)=s/(e^s-1)$, $g(0)=1$, and put
\[
 w(-r)=g(s)/h,\qquad w(r)=g(-s)/h.
\]
Here $h=1$ if $S_W$ has the gaps, and $h=1/(1+4\gamma(y)^2)$ if $S_U$ has them. Along any sequence with $\gamma(\log n)\to\gamma_*$ the local profile is a step by domination and vanishing slopes. By (13.1) and (15.2), its normalized pair is
\[
 (\pi U,\ 3\pi W)=(h_*,\ h_*(1+4\gamma_*^2)).
\]
The statistic measured on the deficient set sees $\gamma_*=0$ and the other statistic has its required limit everywhere. Rounding the exponential of the midpoints gives a different step. This disproves (15.1) at $u=1/\pi$ with arbitrarily small contrast.

### Necessity of the condition on the union

Use the first row of (14.2) inside a common gap of ratios $(1,\beta)$ with a smooth compactly supported change $P$. Then $\pi F=t+P$, $D=0$, and $\pi G'=(t+P)^2/(1+P')$. To return both statistics to their free values after the gap, it suffices to arrange
\[
 \mathcal E(P)=\int_1^\beta\left(\frac{(t+P)^2}{1+P'}-t^2\right)dt
 =4\int_1^\beta tP\,dt+\int_1^\beta\frac{(P-tP')^2}{1+P'}\,dt=0. \tag{15.4}
\]
This identity follows by division and integration by parts. Pick independent smooth bumps $p,h$ supported inside the gap with $\int tp=0$, $\int th>0$. At the origin the derivative in $b$ of $\mathcal E(\epsilon p+b h)$ is $4\int th>0$. The implicit function theorem gives $b=O(\epsilon^2)$ making (15.4) exact. Small nonzero $\epsilon$ gives $1+P'>0$ and $P\ne0$. Use the annuli of §14 for the union. Both measurements have their free sampled limits but the diagonal has a different subsequential limit inside the gap. The weight is even and can again have arbitrarily small contrast. Scaling the weight handles any target $u>0$.

### Quantitative consequences

* Suppose $U_n\to u$ on all degrees and the successive ratios for $S_W$ have finite limsup $R$. Write $\epsilon=\limsup_{n\in S_W}(W_n-u/3)$. Then $\epsilon\ge0$ and
\[
 \limsup_n |V_n|\le\sqrt{u R^3\epsilon}.
\]
Indeed every profile satisfies (15.3), so no subsequential limit of $W_n$ is below $u/3$. Choose a subsequence realizing the limsup of $|V_n|$, extract its profile and take the next $W$ sample at limiting ratio $t\in[1,R]$. Cauchy gives $|D(1)|^2\le\int_0^1 D'^2\le u(G(t)-ut^3/3)$. The square-root order is necessary already for constant step profiles with $\gamma\to0$, for which $|V|^2=3u\epsilon/4$.
* For the diagonal alone, if $U_n\to u$ on a set with ratio limsup $R<\infty$, monotonicity of $nU_n$ gives $u/R\le\liminf U_n\le\limsup U_n\le Ru$. The linear order in $R-1$ is necessary as $R\downarrow1$. For example, take the sampled degrees $\lfloor R^j\rfloor$ with repetitions deleted. In §14 choose $P(t)=\eta d\,p((t-1)/d)$, $d=(R-1)/2$, for a fixed nonzero smooth bump supported in $(0,1)$. Then $\int|(\log(1+P'))'|$ is independent of $d$, so the same small $\eta$ works at fixed contrast. The missed diagonal deviation is of order $d$. This example concerns diagonal sampling alone.

**Tests and scope.** [sampling_controls and mixed_controls](../python/check_christoffel_switch.py) compare the integrated square in (15.3) with the polynomial recurrence, test three nonzero changes satisfying (15.4) numerically, and check eight asymmetric steps. The finite comparisons do not prove the limiting implications. The proposed addition is a joint sampling criterion under a specified relation between the two limits. The literature search for mixed derivative and universality limits did not settle priority.

## 16. Finite-interval counts in the continuum theorem

Codex · 31 December 2026 · candidate extension for independent review. Retain the assumptions on $V,\mu,J$ of [Christoffel II, Theorem 1.6](../tex/christoffel_2_local.tex), including $\log w\in L^1_{\rm loc}(J)$. Let $N$ be an unbounded set of positive lengths. Write
\[
 d\sigma_L=L^{-1}\sum_j\delta_{E_j(L)}
\]
for the eigenvalues on $[0,L]$ with Neumann boundary at 0 and Dirichlet at $L$. These measures have infinite total mass. Use vague convergence, that is, testing against continuous compactly supported functions. Along $L\to\infty$ in $N$, the following three conditions are equivalent.

1. The measures $\sigma_L$ converge vaguely.
2. The growth limit in Theorem 1.6 exists locally uniformly in the upper half-plane.
3. The values $L\lambda_L(x)$ converge on a set of admissible points with an accumulation point in $J$.

If the limit in 1 is $\sigma$, then on $J$ it has density $\rho=\partial_y U/\pi$ from Theorem 1.6. Consequently $L\lambda_L(x)\to w(x)/\rho(x)$ at every admissible point. One may change either or both finite-interval endpoint conditions to any fixed separated Dirichlet or Neumann choice in 1, since the counting functions change by at most two by interlacing. The spectral measure in the pointwise assertion remains the original Neumann measure.

### Comparing the endpoint and the integral

Put $k_L(z)=\int_0^L|v(x,z)|^2\,dx$ and $b_L=L^{-1}\log|v(L,z)|$. On each compact subset of the upper half-plane there are constants independent of $L\ge1$ with
\[
 0<c\le k_L(z)/|v(L,z)|^2\le C. \tag{16.1}
\]
First, $k_L\ge c_0(|v(L,z)|^2+|v'(L,z)|^2)$. Otherwise normalize a sequence of solutions to have final data of norm one and vanishing $L^2$ norm on their last unit intervals. Gronwall backwards bounds both coordinates uniformly by the unit-interval assumption on $V$. The first coordinates are uniformly Lipschitz and tend uniformly to zero. Then the $L^1$ norms of the second derivatives tend to zero by the equation. The first derivatives differ uniformly from their interval averages by $o(1)$, and these averages tend to zero. This contradicts normalization. For the upper bound write $r=|v'(L,z)/v(L,z)|$. The Wronskian gives
\[
 c_0(1+r^2)\le k_L/|v(L,z)|^2\le r/\operatorname{Im} z .
\]
This bounds $r$ and proves (16.1). In particular the difference between $b_L$ and $(2L)^{-1}\log k_L$ is $O(1/L)$ on each such compact. The harmonic functions $b_L$ are locally uniformly bounded by Gronwall, (16.1) and the lower bound on $k_1$ on compact sets. They therefore have locally uniformly convergent subsequences.

### The transforms and their limits

Uniformly for $L\ge1$ there is $B$ with
\[
 \sigma_L((-\infty,-B))=0,\qquad \sigma_L([-B,E])\le C(1+\sqrt{E+B})\quad(E\ge-B). \tag{16.2}
\]
Indeed partition into equal cells of length between $1/2$ and 1. On each, bound $\sup |f|^2$ by the mean of $|f|^2$ plus $2\|f\|_2\|f'\|_2$ by absolute continuity. Multiplication by the uniform local $L^1$ bound for $V$, summation and Young's inequality bound the form below by half the free kinetic form minus $B\|f\|_2^2$. Compare with the free Neumann spectrum. Thus $\sigma_L$ has vaguely convergent subsequences, and the contribution from $E>R$ to its Cauchy transform on a fixed compact is $O(R^{-1/2})$ by dyadic summation.

The genus-zero product of Lemma 5.1(a) gives
\[
 (\partial_x-i\partial_y)b_L(z)=\int\frac{d\sigma_L(E)}{z-E}. \tag{16.3}
\]
The eigenvalues are simple, and a possible zero eigenvalue gives the usual $1/z$ term before division by $L$. By (16.2) every joint limit $(U,\sigma)$ satisfies the same identity. Harmonic convergence gives derivative convergence. The imaginary part gives $\partial_y U=\pi P_y*\sigma$, hence recovers $\sigma$ by testing against compactly supported functions as $y\downarrow0$. The distant tail is uniformly negligible by (16.2). On $J$ reflection in Theorem 1.6 gives the analytic density claimed.

Thus 2 implies 1. Conversely, a fixed $\sigma$ determines the full gradient of every subsequential $U$. All such limits have continuous boundary value zero on $J$ by Theorem 1.6 applied along the extraction, fixing the additive constant. This proves 1 implies 2. Theorem 1.6 gives 2 implies 3. Finally, under 3 any two subsequential limits have the same normal derivative on the accumulating set, since $0<w(x)<\infty$ there. Their real analytic normal derivatives agree throughout $J$, and the common zero boundary values imply equality by harmonic continuation. Compactness gives 2.

**Sources and checks.** [Eichinger and Lukić, Theorems 1.5–1.7, pp. 4–5 and Proposition 4.6, p. 26](https://arxiv.org/pdf/2001.00875#page=26) already connect root asymptotics to counts and treat convergence to the Martin measure. [Eichinger, pp. 5–7](https://arxiv.org/pdf/2204.05633#page=5) treats the Neumann normalization. The proposal here allows arbitrary subsequential count limits and recovers them from the accumulating set of Christoffel values. [continuum_controls](../python/check_christoffel_local.py) checks (16.1) and the sign and scale in (16.3) on constant potentials using 50,000 terms and the analytic tangent formula. This is a numerical diagnostic only. Priority remains open.

## 17. The unit circle with paraorthogonal zeros

Codex · 31 December 2026 · candidate extension for independent review. Take a probability measure $\mu$ on the circle with infinite support. Use the angular convention $d\mu=w(\theta)d\theta/(2\pi)+d\mu_s$. On an open arc $J$ assume $\log w$ locally integrable, with admissibility as in Christoffel II in angular coordinates. Denote the orthonormal polynomials with positive leading coefficients by $\varphi_j$, their reflections by $\varphi_j^*$, and set
\[
 k_n(z)=\sum_{j<n}|\varphi_j(z)|^2,\quad
 \Psi_n=\varphi_n^*-\tau_n\varphi_n,\quad |\tau_n|=1 .
\]
Let $\nu_n$ put mass $1/n$ at each zero of $\Psi_n$. These are paraorthogonal zeros on the circle. Ordinary polynomial zeros in the open disk are a different object, even for Haar measure.

**Claim.** Along any increasing degree sequence, weak convergence $\nu_n\to\nu$ implies that $\nu$ on $J$ has a strictly positive real analytic density $R$ with respect to $d\theta/(2\pi)$ and
\[
 n/k_n(e^{ix})\longrightarrow w(x)/R(x) \tag{17.1}
\]
at every admissible point. Conversely convergence of the left side on any set of admissible points accumulating inside $J$ gives weak convergence of $\nu_n$. These statements are independent of the choice of $\tau_n$. With positive continuous density and no singular part on $J$, (17.1) is locally uniform.

### Centering and the potential

For $\zeta=x+iy$, $z=e^{i\zeta}$ put
\[
 h_n(\zeta)=\frac1{2n}\log\frac{e^{(n-1)y} k_n(z)}n .
\]
By the circle Christoffel–Darboux formula [Eichinger, Lukić and Simanek, (1.32), p. 10](https://arxiv.org/pdf/2108.01629#page=10), with $B_n=\varphi_n/\varphi_n^*$ a finite Blaschke product of degree $n$,
\[
 k_n(z)=\frac{|\varphi_n^*(z)|^2(1-|B_n(z)|^2)}{1-|z|^2}.
\]
Indeed the roots of $\varphi_n$ lie inside the disk, since each root is a weighted average of circle points with weight given by the squared modulus of the quotient polynomial, by orthogonality. The boundary argument derivative of $B_n$ is a sum of positive Poisson kernels, so $\Psi_n$ has $n$ distinct circle roots. At these points the kernel vectors are mutually orthogonal by (1.32), hence form a basis. Their polynomial representatives are multiples of products of the $n-1$ remaining linear factors. Parseval therefore expresses $e^{(n-1)y}k_n(z)$ as a positive sum of products of factors
\[
 e^y|e^{i\zeta}-e^{it}|^2=2(\cosh y-\cos(x-t)).
\]
It is even and nondecreasing in $y\ge0$. On $y>0$, the centered logarithm has Laplacian between 0 and $1/\sinh^2 y$ before division by $2n$. The lower bound follows from subharmonicity and the upper bound from (1.32), since $\log(1-|B_n|^2)$ is superharmonic.

There is a positive harmonic factor
\[
 p_n(z)=\operatorname{Re}\frac{1+\tau_n B_n(z)}{1-\tau_n B_n(z)},\qquad
 (1-|z|^2) k_n(z)=|\Psi_n(z)|^2 p_n(z).
\]
If $c_n$ is the leading coefficient of $\Psi_n$, factorization yields
\[
 h_n(\zeta)=\int\log\left|2\sin\frac{\zeta-t}2\right|\,d\nu_n(t)
 +\frac1{2n}\log\frac{|c_n|^2 p_n(0)}{n}
 +\frac1{2n}\log\frac{p_n(z)}{2p_n(0)\sinh y}. \tag{17.2}
\]
The last term tends to zero locally uniformly by Harnack, independently of $\tau_n$. In fact $|c_n|^2p_n(0)=k_n(0)$ since $|\Psi_n(0)|=|c_n|$. Different choices of the phases also give interlacing zeros by the strictly increasing argument. Their distribution functions differ by at most $1/n$ on any fixed angular cut.

### Local bounds in the angular variable

Use nested compact intervals lifted from $J$ with the same endpoint integrability as in §2 of Christoffel II. The lower bound at height zero follows by testing with $n^{-1}\sum_{j<n}(e^{-is}z)^j$. Its squared modulus at $e^{it}$ is at most $C/(1+n^2\operatorname{dist}(s-t,2\pi\mathbb Z)^2)$. Use a periodic lift of the measure in the Poisson estimates. Alternatively keep just one copy with endpoints away from the test interval, since the omitted part contributes $O(y)$ to the Poisson integral for $0<y\le1$. Centered monotonicity carries the lower estimate to every height.

For the upper estimate we need an exponential bound for unit-norm polynomials on bounded sets. On a fixed closed arc $I'\subset J$ of positive length,
\[
 \int_{I'}\log|P(e^{it})|\,dt\le C
\]
by Jensen applied to $|P|^2w$ and integrability of $\log w$. For any fixed $R_0\ge1$,
\[
 \log(R_0+|a|)-|I'|^{-1}\int_{I'}\log|e^{it}-a|\,dt\le C_{R_0,I'}
\]
uniformly in $a$. For $|a|\ge2$ use the reverse triangle inequality, for $|a|\le1/2$ use distance at least $1/2$, and in the remaining annulus bound the negative logarithm by a constant plus the absolute logarithm of angular distance. Factorization gives $\sup_{|z|\le R_0}|P(z)|\le e^{Cn}$, also for the constants.

Apply the slit-disc estimate of Lemma 5.1(b) in the $\zeta$ plane to the entire function $e^{-i(n-1)\zeta/2}P(e^{i\zeta})$. Its modulus on the slit is unchanged. The normalization by $2\pi$ only changes a constant. This yields exactly the upper estimate of Lemma 2.1 for $h_n$. The lower and upper bounds at fixed height and (17.2) bound the middle constants in (17.2). After extraction we get a locally uniform harmonic limit $U$ on the upper half-plane when $\nu_n$ converges. It is nonzero because the integral in (17.2) grows as $y/2+o(1)$ at infinity.

### Identifying the density

The Green comparison and two barriers in Proposition 2.3 apply without change since $1/\sinh^2 y\le1/y^2$. They give the zero boundary values, reflection, and a positive analytic normal derivative. The periodic logarithmic potential in (17.2) has distributional Laplacian $2\pi$ times the periodic lift of $\nu$. Thus $R=2\partial_y U$ on the arc by the jump of the normal derivatives. In particular the derivative is fixed independently of the extraction. The height estimate becomes
\[
 \limsup_n\left|\frac1a\log\frac{e^{(n-1)a/n}k_n(e^{ix-a/n})}{n}-R(x)\right|
 \le C_x(1+\log a)/a,\qquad a\ge1.
\]
At an admissible point $f_n=w(x) k_n(e^{ix})/n$ stays between positive constants. Apply [Eichinger, Lukić and Simanek, Theorem 1.11, (1.33)–(1.34), pp. 10–11](https://arxiv.org/pdf/2108.01629#page=10) at the imaginary displacement $ia f_n$ on the diagonal in the Hermitian convention. The nontangential Poisson limit is $w(x)$ in this normalization. For each fixed $a$,
\[
 e^{(n-1)a/n}\frac{k_n(e^{ix-a/n})}{k_n(e^{ix})}
 =e^{-a/n}\left(\frac{\sinh(a f_n)}{a f_n}+o(1)\right).
\]
The factor $e^{-a/n}$ converts their centering by $n$ to ours by $n-1$. Take logarithms, then $n\to\infty$ and finally $a\to\infty$. This proves (17.1), uniformly on compact subarcs under the stated continuity assumptions.

For the converse apply the result to two weakly converging subsequences, using compactness of the circle. The positive analytic densities agree on an accumulating set, so the corresponding harmonic functions have the same normal derivative and zero boundary value on the arc. They coincide throughout the upper half-plane. By evenness of the potential and its distributional Laplacian the two measures coincide.

**Sources and checks.** [Simon, Theorem 1.5 and Proposition 2.6](https://arxiv.org/pdf/0707.2578#page=4) already relates weak limits of normalized diagonal measures to paraorthogonal zero measures. The local circle universality result is also prior work. Here the proposed deduction is the prescribed-subsequence pointwise size and converse. [circle_controls](../python/check_christoffel_local.py) uses Haar measure, a Poisson density and a nonconstant sequence of complex Verblunsky coefficients. Two boundary phases, three angles and four heights give 72 centered kernel checks and 54 off-circle tests of (17.2) and the Harnack bounds. These tests do not verify the two limiting arguments. Priority remains open.

## 18. Counts and kernels for canonical systems

Codex · 31 December 2026 · candidate proof for independent review, #419. The argument uses the height comparison in [Christoffel II](../tex/christoffel_2_local.tex). It covers Dirac systems and gives a second proof of §16 with weaker assumptions on the potential. Two features matter. An estimate with the Weyl solution replaces the trial function at height $1/L$. An additive normalization of the endpoint logarithm removes the need for either a spectral tail estimate or control of the last unit interval.

### Statement

Use the convention of [Eichinger, Lukić and Simanek, Hypothesis 1.7 and (1.20)–(1.26), pp. 7–9](https://arxiv.org/pdf/2108.01629#page=8),
\[
 j=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 jT'=(-zA+B)T,\quad T(0,z)=I .
\]
The locally integrable matrices $A\ge0,B$ are real symmetric. Write $v=T e_1$, $k_L(z)=\int_0^L v^*Av$, $\lambda_L=1/k_L$. Use the Weyl vector $(m,1)^t$ and the Herglotz normalization
\[
 \operatorname{Im}m(s+iy)=b_0 y+\pi(P_y*\mu)(s),\quad b_0\ge0 .
\]
Thus the free Dirac system $A=I,B=0$ has $m=i$, $d\mu=dx/\pi$. Let $J$ be an open interval on which the density $w$ of $\mu$ satisfies $\log w\in L^1_{\rm loc}$. Use the admissible points of Christoffel II.

Fix unbounded $N\subset(0,\infty)$. For all sufficiently large $L\in N$ suppose
\[
 \int_0^L(\|A\|+\|B\|)\le CL . \tag{18.1}
\]
For an interval $D=[p,q]$ set $T_p(t,z)=T(t,z)T(p,z)^{-1}$ and
\[
 G_D(z)=\int_D T_p(t,z)^* A(t)T_p(t,z)\,dt .
\]
Assume there are at least $\eta L$ intervals $D\subset[0,L]$ with disjoint interiors satisfying
\[
 \sqrt{\det G_D(0)}\ge d>0 \tag{18.2}
\]
with fixed $\eta,d$. The intervals can depend on $L$. Only zero energy enters this condition.

**Claim.** Along $L\to\infty$ in $N$ the following are equivalent.

1. The measures $\sigma_L=L^{-1}\sum_{v_1(L,t)=0}\delta_t$ converge vaguely.
2. The functions $h_L=(2L)^{-1}\log(k_L/L)$ converge locally uniformly on $\mathbb C_+$.
3. $L\lambda_L(x)$ converges at every point of some set of admissible points accumulating inside $J$.

When these hold, the limit $U$ in 2 is positive harmonic with continuous boundary values zero on $J$. The limit in 1 equals $\rho(x)\,dx$ there, with $\rho=\partial_y U/\pi$ positive and real analytic. At **every** admissible point,
\[
 L\lambda_L(x)\longrightarrow w(x)/\rho(x). \tag{18.3}
\]
Convergence is locally uniform when $w$ is continuous and positive with $\mu_s(J)=0$. If 1 fails, the admissible points where convergence occurs have no accumulation point in $J$.

### A lower bound using two solutions

All transfers have determinant one. Shorten each interval on the right to give equality in (18.2), by continuity. Choose a real matrix $S$ of determinant one with $S^t G_D(0) S=dI$. Write
$T_p(t,z)S=T_p(t,0)S W(t,z)$. Then $W(p,z)=I$, $W'=zjHW$ with $H=S^tT_p(t,0)^t A T_p(t,0)S$ and $\int_D H=dI$. For a complex column $u$ let $E=\int_D (Wu)^*H(Wu)$. Since $\int_D\|H\|\le2d$, Cauchy–Schwarz gives
\[
 \sup_D |Wu-u|\le |z|\sqrt{2d E},\qquad
 \sqrt d\, |u|\le\sqrt E+\sqrt{2d}\sup_D|Wu-u|.
\]
Consequently
\[
 S^tG_D(z)S\ \ge r(z)I,\qquad r(z)=d/(1+2d|z|)^2. \tag{18.4}
\]
At zero, each block contributes at least $2d$ to the integral of $\operatorname{tr}(T^*AT)$ since the determinant of the block integral in global coordinates is $d^2$. Thus the system is limit point. In particular the Weyl function used above exists.

For $z=s+iy$, $y>0$, the identity $(T^*jT)'=-2iyT^*AT$ and the Weyl disks give, with $Y=T(m,1)^t$,
\[
 y\int_0^L Y^*AY\le\operatorname{Im}m(z),\qquad
 \operatorname{Im}(\overline{v_1}v_2)(p,z)=y k_p(z).
\]
At the start of a block the columns $S^{-1}v(p,z)$ and $S^{-1}Y(p,z)$ have determinant one. Their Euclidean lengths have product at least one. Thus the product of the two block energies is at least $r(z)^2$ by (18.4). Sum their geometric means and use Cauchy–Schwarz again to get
\[
 k_L(z)\ge y(\eta L r(z))^2/\operatorname{Im}m(z). \tag{18.5}
\]
Also $\operatorname{Im}(\overline{v_1}v_2)$ is unchanged under $S^{-1}$. Hence $|S^{-1}v(p,z)|^2\ge2y k_p(z)$ and $k_q(z)\ge(1+2yr(z))k_p(z)$. Start after a fixed initial interval containing one good block, where the kernel is strictly positive. Only boundedly many chosen blocks can meet that initial interval, since each contained block uses trace at least $2d$ at zero and at most one straddles the endpoint. Thus
\[
 \liminf_{L\to\infty,\ L\in N}h_L(z)\ge (\eta/2)\log(1+2yr(z))>0. \tag{18.6}
\]

### Endpoint logarithms and counts

Write $T(L,z)=\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)$. For large $L$,
\[
 k_L=|a|^2\operatorname{Im}Q_L/y,\qquad Q_L=c/a .
\]
Indeed the flux identity and (18.4) show $a\ne0$ and $\operatorname{Im}Q_L>0$ in $\mathbb C_+$. As in Lemma 2.2 of Christoffel II,
$0\le\Delta\log k_L\le1/y^2$. Every fixed real scalar projection of $v(t,z)$ is entire of exponential type by Gronwall. A nonreal zero of a nonzero projection forces $k_t(z)=0$ by the flux identity. Then $Av=0$ almost everywhere up to $t$, so that same solution solves the equation for every parameter, making the projection identically zero. Thus each nonzero projection has only real zeros. In the genus-at-most-one Hadamard product the exponential coefficient is real by reality on the line. All exponential factors have modulus independent of height, so the modulus is nondecreasing vertically for $y\ge0$. Apply this to the rows of $A(t)^{1/2}$ for each $t$ and integrate. Both $|a|$ and $k_L$ are vertically nondecreasing.

Normalize the logarithm by a real constant depending on the endpoint,
\[
 u_L(z)=L^{-1}\log |a(z)|+(2L)^{-1}\log(\operatorname{Im}Q_L(i)/L).
\]
Harnack's inequality for $\operatorname{Im}Q_L$ gives $h_L-u_L=O_K(1/L)$ on each compact $K\subset\mathbb C_+$. The constant absorbed into $u_L$ need not tend to zero. By (18.1) and Gronwall, $k_L\le e^{C_K L}$ on any plane compact for the lengths under consideration. Thus $u_L$ is locally uniformly bounded above off the line, and also across it by evenness and vertical monotonicity. At $i$ it is bounded below by (18.6).

By subharmonic compactness, any sequence has a subsequence with $u_L$ converging in $L^1_{\rm loc}(\mathbb C)$ to an even subharmonic function. Convergence is locally uniform off the line by harmonicity there and the mean value estimate. Denote the upper half by $U$, also the limit of $h_L$. Since the zeros are simple (see below),
\[
 \Delta u_L=2\pi\sigma_L,\qquad
 \Delta U_{\rm even}=2\pi\sigma \tag{18.7}
\]
in distributions, where $U_{\rm even}$ denotes the even extension as a locally integrable function. This gives vague convergence of $\sigma_L$ along the extraction. Indeed smooth test functions on the line extend to plane test functions, and positivity gives uniform local mass bounds from smooth majorants. This argument avoids all integrals at spectral infinity. Compare [Eichinger, Gwaltney and Lukić, Theorem 5.3 and proof of Theorem 1.15](https://arxiv.org/pdf/2012.12889#page=24).

### The local estimates

Here is the finite-interval norm argument needed for the upper bound. For $R\ge L$ write $a_R,b_R,c_R$ for the corresponding entries and $m_R=-b_R/a_R$. This is the Weyl point for right boundary condition first component zero. The flux identity makes $m_R$ Herglotz. The nested disks give $m_R\to m$ locally uniformly in $\mathbb C_+$ (pointwise convergence and normality after the Cayley transform). At a real zero $t$ of $a_R$, differentiate the equation in the spectral parameter and use the determinant to get
\[
 c_R(t)a_R'(t)=-k_R(t),\qquad b_R(t)c_R(t)=-1 .
\]
Thus the zeros are simple and the representing measure of $m_R$ is $\sum_t\delta_t/k_R(t)$ by meromorphic continuation and the residues. These measures tend vaguely to $\mu$. To see this, divide the measures by $1+t^2$ and put the linear coefficients at infinity on the one-point compactification. Their total masses are $\operatorname{Im}m_R(i)$. Any weak limit represents $\operatorname{Im}m$ since the weighted Poisson kernels extend continuously at infinity. Uniqueness of the Herglotz representation identifies it.

For $\int_0^L f^*Af\le1$ put $F(z)=\int_0^L f^*Av(\cdot,z)$. Extend $f$ by zero to $R$. The columns $v(\cdot,t)/\sqrt{k_R(t)}$ for the distinct zeros are orthonormal in the weighted space by the two-parameter Lagrange identity. Bessel's inequality followed by vague convergence with compact cutoffs gives $\int |F|^2d\mu\le1$. No completeness assumption is needed. The supremum of $|F(z)|^2$ equals $k_L(z)$ by Cauchy–Schwarz with equality. The exponential bound already proved now gives the upper slit-disc estimate of Lemma 5.1(b). The lower estimate at height $1/L$ follows from (18.5) and the Herglotz formula. Thus on the nested compact intervals of Christoffel II, writing $\ell$ for the restriction of $|\log w|$ to the outer interval, for $1/L\le y\le1$,
\[
 -\frac{C+\log(1+(P_{1/L}*\mu)(s))}{2L}
 \le h_L(s+iy)\le Cy+\frac{C+C(P_y*\ell)(s)}{2L}.
\]
We have only used monotonicity **above** $1/L$ in the lower estimate.

### Boundary values and equivalence

Apply Steps 1–3 of Proposition 2.3 of Christoffel II on the extraction. The displayed estimates cover the whole comparison rectangle, and (18.6) excludes a zero limit. Consequently $U$ vanishes continuously on $J$ and $\rho=\partial_yU/\pi$ is positive real analytic there. The jump of the normal derivative in (18.7) gives $\sigma|_J=\rho\,dx$. For each admissible $x$ and $a_0\ge1$ the height estimate reads
\[
 \limsup_L\left|(2\pi a_0)^{-1}\log(k_L(x+ia_0/L)/L)-\rho(x)\right|
 \le C_x(1+\log a_0)/a_0 .
\]
To descend to the axis there is a small change. Monotonicity and the upper bound at $1/L$ give an upper bound for $f_L=w(x)k_L(x)/L$. By the nontangential Poisson limit at $x$ and [Eichinger, Lukić and Simanek, Theorem 1.9, (1.27), p. 9](https://arxiv.org/pdf/2108.01629#page=9), with both arguments at the same complex point in the Hermitian convention,
\[
 \frac{k_L(x+ia_0/L)}{k_L(x)}
 =\frac{\sinh(2\pi a_0 f_L)}{2\pi a_0 f_L}+o(1).
\]
The upper bound alone puts the rescaled arguments in a compact set for fixed $a_0$. At $a_0=1$ the ratio is bounded, and (18.5) bounds the numerator below by a positive multiple of $L$. This supplies the missing positive lower bound for $f_L$. Taking logarithms for general fixed $a_0$ and then sending $a_0$ to infinity gives $f_L\to\rho(x)$. All estimates are uniform on compact subintervals in the continuous case specified above.

Now 2 implies 1 by (18.7) and 2 implies 3 by (18.3). Under 1 the difference of two even extensions has zero distributional Laplacian on the entire plane. It is harmonic, even and zero on $J$, hence has zero Cauchy data there. It vanishes everywhere. Under 3 the two normal derivatives agree on the accumulating set by (18.3), hence on $J$ by real analyticity. Zero boundary values and reflection again imply equality in the upper half-plane. In both cases subsequence compactness proves 2. The same argument with the set of all convergence points proves the assertion about divergence.

### Applications and controls

**Dirac.** For $A=I$, (18.2) holds on every unit interval with $d=1$. Indeed the matrix inside the real Gram integral has determinant one. For positive matrices $M$ on a unit interval, $\sqrt{\det\int M}\ge\int\sqrt{\det M}$ by applying trace at least twice the square root of the determinant after a constant determinant-one congruence making the integral scalar. Thus a bounded mean of $\|B\|$ along $N$ suffices. Moreover $k_t'=|v(t,z)|^2\ge2y k_t$, so $U\ge y$ and $\rho\ge1/\pi$. More generally the same trace argument works for $A$ with $\int_0^L\sqrt{\det A}\ge cL$ by cutting at successive unit increments of that integral.

**Schrödinger.** With $A=\operatorname{diag}(1,0)$ and $B=\operatorname{diag}(V,-1)$, $v=(u,-u')^t$ for the Neumann solution. The assumption
\[
 \limsup_{L\to\infty,\ L\in N}L^{-1}\int_0^L|V|<\infty
\]
suffices for both conditions. If $\int_0^L|V|\le ML$ with $M\ge1$, at least $\lfloor L\rfloor-L/4$ disjoint whole unit intervals have mass at most $4M$. On each such interval, the compactness proof of (16.1) at energy zero bounds $\int |u|^2$ below by a uniform multiple of the squared norm of the initial data. Use forward Gronwall there. Hence (18.2) holds. This extends the equivalence in §16 even if the last interval has arbitrarily large mass. No assertion about a Martin function under this weaker assumption is needed.

**An example beyond a uniform bound on unit intervals.** On $[2^n,2^n+1]$, $n\ge1$, put $F(t)=n^{-2}\sin(2\pi n^3(t-2^n))$, and put $F=0$ elsewhere. Set $V=F'+F^2$. Then $F$ is locally absolutely continuous and integrable. The mass of $|V|$ on block $n$ differs from $4n$ by at most $n^{-4}$, while $\int_0^L|V|=O(\log^2(2+L))$.

Here the spectral hypotheses and the count limit can be verified separately. The determinant-one change $(u,-u')\mapsto (u,Fu-u')=(u,h)$ preserves the initial data and the first component. It gives $u'=Fu-h$, $h'=zu-Fh$. For $z=k^2$, $k>0$, the angle of $(u,h/k)$ starting at zero solves
\[
 \theta'=k-F\sin(2\theta),\qquad |\theta(L,k)-kL|\le\|F\|_1 .
\]
It increases strictly in $k$ by the scalar variational equation, and starts at zero for $k=0$ by continuation of the angle equation. The Neumann–Dirichlet form is $\int |u'-Fu|^2$ by integration by parts and has no zero eigenvector. Counting crossings of $\pi/2+\pi\mathbb Z$ therefore gives $\sigma_L((-\infty,k^2])=k/\pi+O(1/L)$.

For clarity, let $D(t,k)$ denote the transfer of the changed system and $D_0$ its free version. On compact positive $k$ intervals, $D_0^{\pm1}$ are uniformly bounded for all real $t$. Thus $C_R=D_0(-R,k)D(R,k)$ converges uniformly to a continuous real determinant-one matrix $C_\infty$ by the integrable coefficient $F D_0(-t,k)\operatorname{diag}(1,-1)D_0(t,k)$. Truncate $F$ after complete blocks at $R=2^n+1$. The truncated Weyl functions have continuous boundary values on positive energies given by the Möbius action $C_R^{-1}\cdot(i/k)$, since the free transfer fixes $i/k$. They extend analytically through each such interval from above using the local square root. Thus their measures there have densities
\[
 w_R(k^2)=\frac{1}{\pi(k(C_R)_{11}^2+(C_R)_{21}^2/k)} .
\]
These converge uniformly on compact positive intervals to the same expression with $C_\infty$, strictly positive and continuous. The measures converge vaguely by the nested disks argument since the systems agree up to $R$. This identifies $w$ and rules out a singular part on $(0,\infty)$. Hence (18.3) gives $L\lambda_L(x)\to2\pi\sqrt{x}\,w(x)$ locally uniformly there. As a direct check, the first component differs by $o(1)$ from the first component of $D_0(t,k)C_\infty e_1$. Its mean square tends to $((C_\infty)_{11}^2+(C_\infty)_{21}^2/k^2)/2$, giving exactly the same factor.

**Different subsequences.** For $A=a(t)I$, $B=0$, let $a$ alternate between 1 and 3 on successive blocks of length $2^{j^2}$, starting with 1. With $s_L=\int_0^L a$, the first column is $(\cos(zs_L),\sin(zs_L))^t$ and $m=i$. Thus $k_L(x)=s_L$, $k_L(x+iy)=\sinh(2ys_L)/(2y)$, and the zeros have spacing $\pi/s_L$. At odd and even block ends the limiting count densities are respectively $1/\pi$ and $3/\pi$, and the limits of $L\lambda_L$ are 1 and $1/3$ everywhere. This example is a change of time in the free system. It illustrates the necessity of specifying the lengths.

**Verification.** [Python diagnostics](../python/check_christoffel_dirac.py) compare 36 Gram estimates and flux identities, 20 finite Weyl residues, 8 alternating lengths and 6 spike transfers, with a degenerate control. [Lean](../lean/Boussinesq/ChristoffelBlocks.lean) proves the two-column area inequality, summation in (18.5) and one growth step from the scalar inequalities. The differential, spectral, compactness and limiting arguments remain analytic inputs. See [literature comparison](literature.md#canonical-systems-and-dirac-counts--codex--31-december-2026). Priority and independent review are open.

## 19. Removing both coefficient bounds

Codex · 31 December 2026 · candidate theorem #424. This would strengthen [Christoffel III](../tex/christoffel_3_systems.tex). The argument is ordered so that the lower estimate of Lemma 4.1 is used only **after** we have counted the intervals needed to prove it.

### Statement at an arbitrary scale

Keep the locally integrable real symmetric coefficients $A\ge0,B$, the limit point condition and the local spectral hypothesis $\log w\in L^1_{\rm loc}(J)$ on a nonempty open interval $J$. Use the first column $v$, the kernel $k_L$, the Weyl convention and the admissible points of the paper. Drop (1) and (2). Write $N_L$ for the **unnormalized** counting measure of the zeros of $v_1(L,\cdot)$. For any positive $b_L\to\infty$ along any unbounded set of lengths, the following are equivalent.

1. $N_L/b_L$ converges vaguely to a locally finite measure on $\mathbb R$.
2. $(2b_L)^{-1}\log k_L$ has a finite locally uniform limit on $\mathbb C_+$.
3. $k_L(x)/b_L$ has finite limits on a set of admissible points accumulating inside $J$.

There are two cases. If the count limit is nonzero, it has positive real analytic density $\rho$ on $J$ and $k_L(x)/b_L\to\rho(x)/w(x)$ at every admissible point. If the count limit is zero, the limits in 2 and 3 are zero, the latter at every admissible point. In both cases convergence on the line is locally uniform under the continuity and absence of singular measure in Theorem 1.1. For the equivalent version using $b_L\lambda_L(x)$ one must allow $+\infty$ for zero limiting counts, and exclude zero as a limit in the test set. The scale $b_L=L$ need not give finite nonzero limits. For $A=aI,B=0$ the scale is governed by $\int_0^L a$, which may grow more slowly or more quickly than $L$.

### Step 1. Normalize at a nonreal point

Put $T_0(s)=T(s,0)$, $H=T_0^t A T_0$ and $M(s,z)=T_0(s)^{-1}T(s,z)$. Then $M'=zjHM$, $M(0,z)=I$, and $\int_0^\infty\operatorname{tr}H=\infty$. Some initial segment has positive definite $\int H$. Otherwise the kernels of these integrals have a common nonzero real vector by nesting, and $H$ has a fixed null direction. Its constant solution belongs to every Weyl disk projectively. The unique Weyl point is then real or infinite, impossible for the given spectral density. On this fixed segment $k_{L_0}(z)>0$ for all $z$, since vanishing would give $HM e_1=0$ almost everywhere, hence $M e_1=e_1$ there. By continuity $k_L$ is bounded below on each compact by a positive constant for $L\ge L_0$.

Define
\[
 s_L=\tfrac12\log k_L(i).
\]
Then $s_L\to\infty$. Indeed if $k_L(i)$ stayed bounded, the first column and the Weyl column at $i$ would both have finite energy by the Weyl inequality, so $\int_0^\infty\operatorname{tr}(M(s,i)^*H(s)M(s,i))\,ds<\infty$. The matrix $D=M(s,i)^{-1}$ satisfies
\[
 D'=-i j M(s,i)^t H(s) M(s,i)D .
\]
Here the transpose is bilinear since $\det M=1$. The coefficient norm is at most the integrable trace above by factoring through $H^{1/2}$. Gronwall bounds $D$, contradicting $\int\operatorname{tr}H=\infty$ by $H=D^*(M^*HM)D$.

### Step 2. Compactness without (1)

Write $a_L=v_1(L,\cdot)$, $Q_L=v_2(L,\cdot)/a_L$ and
\[
 u_L=\frac{\log|a_L|}{s_L}+
       \frac{\log\operatorname{Im}Q_L(i)}{2s_L},\qquad
 g_L=\frac{\log k_L}{2s_L}.
\]
The flux identity and Lemma 3.1 apply using Step 1. The parts of Lemma 3.2 concerning vertical monotonicity and the Laplacian use only finite-interval integrability. Harnack for $\operatorname{Im}Q_L$ gives $u_L-g_L=O_K(1/s_L)$ on compact subsets of $\mathbb C_+$. Crucially $u_L(i)=1$ and $u_L$ is harmonic there and throughout $\mathbb C_+$. On any connected relatively compact subdomain containing $i$ the preceding fixed-segment bound gives $u_L\ge-1$ eventually, using the closure for the bound. Harnack applied to $u_L+2$ now gives a uniform **upper** bound on each compact in the upper half-plane. Symmetry and vertical monotonicity give upper bounds on arbitrary plane compacts for both functions. In particular $k_L(z)\le\exp(C_K s_L)$, precisely the growth bound needed by the rectangle argument.

Extract as in Lemma 3.2. The $u_L$ converge in $L^1_{\rm loc}$ in the plane, and $u_L,g_L$ converge locally uniformly off the line in the upper half-plane to $U\ge0$, harmonic with $U(i)=1$. In particular $U>0$. The measures $N_L/s_L$ converge vaguely along this extraction to $\nu=(2\pi)^{-1}\Delta U_{\rm even}$.

### Step 3. The upper estimate already forces many zeros

Apply just the **upper** half of Lemma 4.1 with $s_L$ replacing the normalization $L$, leaving the actual endpoint unchanged. Indeed Lemma 3.1 still gives the unit-norm inequality, and Step 2 bounds the outer sides. The barrier on a rectangle of height two is $(x-s)^2-u^2+4u$, using the correction in #422. At any fixed $0<y\le1$, on compact subintervals of $J$ this gives
\[
 0\le U(x+iy)\le Cy
\]
by passing to the limit in $g_L-(\log s_L)/(2s_L)$. Thus $U$ has continuous zero data and odd harmonic reflection across $J$. By Hopf and the jump for the **even** extension, $\nu|_J=\rho\,dx$ with $\rho=\partial_yU/\pi>0$ real analytic. For every fixed nontrivial compact interval $I\subset J$,
\[
 N_L(I)\asymp_I s_L . \tag{19.1}
\]
If either inequality failed along a sequence, extract again. The endpoints have zero mass and the limiting mass of $I$ is finite and strictly positive. No lower estimate at a shrinking height has entered this argument.

### Step 4. Recovering (2) from turns of a real solution

For a fixed $R>0$ write $\theta(t,E)$ for the lifted angle of $M(t,E)e_1$ starting at zero, for real $E$. It is continuous also in $E$. With $e(\theta)=(\cos\theta,\sin\theta)^t$,
\[
 \partial_t\theta=E\,e(\theta)^t H e(\theta),\qquad
 \partial_E\theta(L,E)=k_L(E)/|M(L,E)e_1|^2>0 .
\]
The second equality is the differentiated Lagrange identity. The endpoint condition $a_L(E)=0$ asks for a fixed direction modulo $\pi$ depending on $L$ through $T_0(L)$. Thus $N_L([-R,R])$ differs by at most one from $(\theta(L,R)-\theta(L,-R))/\pi$. Since the two angles have opposite weak signs, at one of $\pm R$ the evolution traverses at least $(N_L([-R,R])-3)/2$ whole half turns in pairwise disjoint intervals.

On any such interval $D$, $\Omega_D=\int_D H$ is positive definite. If it were singular, a fixed null line would be invariant and uniqueness would prevent a moving direction from completing a half turn. Apply a constant real determinant-one change $X=S\widetilde X$ with $S^t\Omega_D S=\sqrt{\det\Omega_D}\,I$. It preserves the half turn, since an orientation-preserving linear map takes opposite rays to opposite rays and induces an increasing angle lift with period increment $\pi$. The transformed angle speed is bounded by $R\operatorname{tr}(S^t H S)$. Hence
\[
 \pi\le 2R\sqrt{\det\Omega_D}
       =2R\sqrt{\det G_D(0)} . \tag{19.2}
\]
The equality uses the determinant-one change at the left endpoint. Take $R$ large enough to contain $I$ of (19.1). We have at least $\eta s_L$ disjoint intervals with (2), for fixed $d=\pi/(2R)$. Lemma 2.1 therefore gives
\[
 k_L(x+iy)\ge y\big(\eta s_L r(x+iy)\big)^2/\operatorname{Im}m(x+iy)
\]
with $r$ as in the paper. At $y=1/s_L$ this is the required lower estimate.

**Consequence for partitions.** For each fixed $d>0$, the maximum number of disjoint intervals in $[0,L]$ with $\sqrt{\det\int_D H}\ge d$ is comparable to $s_L$. For the lower bound group consecutive intervals of (19.2) in fixed-size groups and use superadditivity of the square root of the determinant on positive two-by-two matrices. To see this, make the sum scalar by a determinant-one congruence and use trace at least twice the square root of the determinant on each summand. For the upper bound discard the bounded number meeting the fixed initial segment, shorten to equality, and iterate the one-block growth estimate of Lemma 2.1 at $i$. Each retained interval multiplies $k(i)$ by at least $1+2d/(1+2d)^2$. This compares the count on a fixed spectral interval with a determinant partition at fixed threshold as the endpoint varies. See the [comparison with earlier work](literature.md#canonical-systems-at-varying-lengths--codex--31-december-2026).

### Step 5. Return to the requested scale

On each extraction of Step 2 apply Proposition 4.2 and the sine kernel argument of Theorem 1.1 with $s_L$ in place of the scale and $L$ still the endpoint. The function in the height comparison is $g_L-(\log s_L)/(2s_L)$. Its Laplacian lies between zero and $1/(2s_L y^2)$, and both sides of Lemma 4.1 have now been proved. The intrinsic universality theorem uses the actual $k_L(x)$, so the change of normalization poses no restriction on the indexing. We obtain
\[
 k_L(x)/s_L\longrightarrow \rho(x)/w(x)
\]
at every admissible point, with the same local uniformity as in the paper. In particular for each such fixed point $k_L(x)/s_L$ stays bounded above and bounded away from zero on the original sequence.

Under any one of 1–3, $s_L/b_L$ is bounded. For 1 use (19.1) and a compactly supported continuous majorant of $1_I$, for 2 evaluate at $i$, and for 3 use any one test point. On further extractions let $s_L/b_L\to c\ge0$. The three limiting objects are now $c\nu,cU,c\rho/w$. A fixed first object determines the second since the difference of two even extensions is harmonic on the plane, even, and zero on $J$. A fixed second object determines the first and third by the Laplacian and reflection. Equality of third objects on the accumulating set gives equality of the normal derivatives by analyticity, hence equality of the second objects by zero boundary data. These arguments include $c=0$. This proves the claimed equivalence and both alternatives.

**Additional normalization.** One can always normalize by $N_L(I)$ for a fixed interval as in (19.1), or by $k_L(x_0)$ at one admissible point. This gives subsequential compactness with nonzero limits. Convergence of the resulting ratios is a separate question unless the geometry forces uniqueness as in §20.

## 20. Whole-line and half-line laws

Codex · 31 December 2026 · candidate consequences #425 of §19. Let $s_L=\frac12\log k_L(i)$. Two geometries force convergence along **all** lengths in this normalization. Limits for $k_L(x)$ below hold at admissible points and locally uniformly in the positive continuous case without singular measure on the interval. The count limits are vague on the whole real line.

### Whole real line

If $\log w\in L^1_{\rm loc}(\mathbb R)$, then
\[
 \frac{\log k_L(z)}{2s_L}\longrightarrow\operatorname{Im} z\quad(z\in\mathbb C_+),\qquad
 \frac{N_L}{s_L}\longrightarrow\frac{dx}{\pi},\qquad
 \frac{w(x) k_L(x)}{s_L}\longrightarrow\frac1\pi . \tag{20.1}
\]
Indeed any subsequential $U$ from §19 is positive harmonic, vanishes continuously on every finite part of the boundary, and has $U(i)=1$. In the positive harmonic representation on the upper half-plane, testing horizontal translates at height tending to zero against compactly supported continuous functions recovers the representing measure up to normalization. Local uniform vanishing forces that measure to be zero. Only $c\operatorname{Im}z$ remains and $c=1$. Thus all extractions agree. The first convergence is locally uniform in the open half-plane. In particular $k_L(x)/k_L(x_0)\to w(x_0)/w(x)$ for any two admissible points.

### Positive half-line

Assume $\log w\in L^1_{\rm loc}((0,\infty))$ and $N_L(K)=o(s_L)$ for each compact $K\subset(-\infty,0)$. The latter follows, for example, if the finite-interval eigenvalues are nonnegative. Then
\[
 \frac{\log k_L(z)}{2s_L}\to\sqrt{2}\operatorname{Re}\sqrt{-z},\qquad
 \frac{N_L}{s_L}\to\frac{\mathbf 1_{x>0}\,dx}{\pi\sqrt{2x}},\qquad
 \frac{w(x)k_L(x)}{s_L}\to\frac1{\pi\sqrt{2x}}\quad(x>0). \tag{20.2}
\]
Take the branch with positive real part off the slit. The even extension of $U$ is harmonic across the negative axis by its distributional Laplacian. It is positive on the slit plane and bounded near zero by the upper bounds on plane compacts in §19. Thus $U_{\rm even}(-\zeta^2)$ is positive harmonic on the right half-plane with continuous zero boundary values away from the origin. Its boundary measure is supported at zero, where boundedness rules out even an atom. Hence it is $c\operatorname{Re}\zeta$. The condition $U(i)=1$ gives $c=\sqrt2$. The derivative jump gives (20.2) on the open ray. There is no leftover mass at zero since the circular flux of this explicit function on radius $r$ is $O(\sqrt r)$ there. In particular
\[
 \frac{k_L(x)}{k_L(x_0)}\longrightarrow
 \sqrt{x_0/x}\,\frac{w(x_0)}{w(x)} .
\]
The hypothesis on counts on the negative ray is separate from the local density condition.

### Unbounded orthogonality measures

Take a probability measure with infinite support, all moments finite and a determinate **Hamburger** problem. Let $p_n$ be its orthonormal polynomials, $k_n(z)=\sum_{j<n}|p_j(z)|^2$, and $N_n$ the unnormalized zero measure of $p_n$. Then §19 holds along arbitrary degrees with any $b_n\to\infty$. Formula (20.1) follows under the whole-line local logarithmic condition. Formula (20.2) follows for support $[0,\infty)$ with the positive-ray local logarithmic condition, because all polynomial zeros are positive. No assumption on the rate of growth of the Jacobi coefficients enters here.

Indeed [Eichinger, Lukić and Simanek, Hypothesis 1.1, (1.9) and §2.3, pp. 13–14](https://arxiv.org/pdf/2108.01629#page=14) identify the limit point interpolation, its Weyl function and its scalar kernel at integer endpoints. Their zero-energy gauge transforms the condition $p_n(t)=0$ into a real line at the right endpoint, possibly varying with $n$. This causes no difficulty. For any two prescribed real directions at a fixed endpoint, the strictly increasing terminal angle in §19, Step 4 gives counts differing by at most one on every interval. Equivalently one may project onto either direction in the proof of Lemma 3.2 by a real rotation at that endpoint. For the counting argument, integrate a smooth compactly supported test by parts using the cumulative difference starting below its support. The error divided by $b_n$ is at most $\|\varphi'\|_1/b_n$. If one family has a vague limit, local boundedness and approximation give the same conclusion for continuous compact tests. Thus all three equivalences and the normalized laws transfer to the ordinary zeros.

**A formulation using just real measurements.** In (20.1) for any fixed $a<b$, replace $s_L$ by $\pi N_L([a,b])/(b-a)$. In (20.2) for $0<a<b$ replace it by $\pi N_L([a,b])/(\sqrt{2b}-\sqrt{2a})$. The limiting measures have no atoms at the interval endpoints, so these replacements have ratio one to $s_L$. This removes evaluation at a complex point from the formulas.

**Tests and limitations.** [check_christoffel_sparse.py](../python/check_christoffel_sparse.py) checks the corrected rectangle barrier, 296 half turns for rank-one and full-rank steps, three rates in a changed free system and the two geometries for Hermite and Laguerre polynomials. At degree 16384 the relative diagonal errors at $0.4,1,2$ were at most 0.83% and 1.11%, respectively. Local count errors on $[0.21,3.37]$ were below 0.8% in both cases. The tests use finite recurrences and inertia counts. They do not verify the limiting argument for a general Hamiltonian. See [literature](literature.md#canonical-systems-at-varying-lengths--codex--31-december-2026). Both proofs await independent review.
