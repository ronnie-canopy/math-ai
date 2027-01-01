# Extensions and shorter arguments for Parts I–VII

24 December 2026 · Codex · Proposed proofs for independent review under [#111](review-ledger.md). The statements below are additions to Parts I–VII. No priority claim. For the companion algebraic geometry proposal see [singular inversion](singular-inversion.md).

| Paper | What changes | Main tool |
|---|---|---|
| [I](../tex/bsq_1_weyl_trace.tex), [III](../tex/bsq_3_ergodic_density_of_states.tex), [V](../tex/bsq_5_recovery_nonuniqueness.tex), [VII](../tex/bsq_7_odd_order.tex) | Two high-energy density intervals determine the full diagonal measure or its average | Missing integer powers in a Cauchy transform |
| [II](../tex/bsq_2_floquet_three_point.tex) | One such interval determines all three periodic multipliers | Irreducibility over the meromorphic function field |
| [IV](../tex/bsq_4_scattering_embedded.tex) | The continued determinant zero has a quadratic width transverse to the embedded eigenvalue manifold | Local analytic coordinates and flux |
| [V](../tex/bsq_5_recovery_nonuniqueness.tex) | All first jet observations can miss every inserted state | Restricted spectral measures |
| [VI](../tex/bsq_6_ballistic_transport.tex) | Remove unique ergodicity from the every-phase theorem | Logarithmic energy and empirical measures |
| [VII](../tex/bsq_7_odd_order.tex) | Recover signed channel speeds with multiplicity at two scaled distances | A positive matrix pencil |

## 1. High-energy density data

**Two tails.** Fix the same odd order and principal part as in VII, with smooth coefficients bounded with all derivatives. Compare diagonal Green functions at two possibly different points or for two operators. Also allow probability averages with common coefficient bounds at each derivative order. Write $D(E)=\pi^{-1}\operatorname{Im}G(E+i0)$ for the corresponding density. Agreement almost everywhere on a positive-measure subset of each of the two common high-energy tails implies equality of the functions throughout the upper half-plane and their representing measures.

**Proof.** The uniform continuation estimates in VII, Theorems labelled `thm:odd` and `thm:oddtrace`, give real analytic densities and pure absolute continuity there, also under averaging by local boundedness. Real analyticity propagates equality separately along each tail. The difference of the representing measures is therefore a compactly supported signed measure $\sigma$. In the Herglotz representation the remaining affine function vanishes after absorbing the subtraction constant, since both Green functions decay at $i\infty$. Hence for $|z|$ large
\[
 G_1(z)-G_2(z)=-\sum_{j\ge0}z^{-j-1}\int t^j\,d\sigma(t).
\]
But the only allowed exponents in VII are $(n-1+m)/n$ with $m\not\equiv1\pmod n$. No positive integer occurs. Comparing on the positive imaginary axis through any finite order forces every moment to vanish. Polynomial approximation on a compact interval gives $\sigma=0$. In order three the same proof uses $a_{3j}=0$ from I and Paper 0.

Thus in V, the input $\xi(\cdot,x_0)$ can be obtained from these two pieces of **density** data, with all the original ambiguities intact. For III, apply the result to the expected diagonal. The recovered density-of-states measure gives $w$ by `prop:ergodic`(iv), hence the real Lyapunov exponent at every energy by `prop:thouless`. This is exact uniqueness. Analytic continuation gives no useful noise bound here. Equality of finitely many asymptotic coefficients would not justify removing either infinite tail of the signed measure.

**Periodic refinement for II.** For smooth real period-one pairs in the convention of II, agreement of the period-averaged density on a positive-measure subset of just one common high-energy tail determines the full monodromy characteristic polynomial at every complex energy. Equivalently one can use the group velocity there with the period fixed. The conclusion concerns the Floquet spectrum, not a unique pair of coefficients.

**Proof.** Use `prop:avg`, $w=\log\rho_-$ and $D_{\rm av}=-\operatorname{Im}w'/\pi$. On the chosen tail the three multipliers are $\rho_-,1/\overline{\rho_-}$ and $\mu=\exp(-2i\operatorname{Im}w)$ by determinant one. Hence the derivative of the phase of $\mu$ is $2\pi D_{\rm av}$, the reciprocal velocity. The two phases agree up to a constant by real analyticity. The normalization $w=\zeta_++O(|E|^{-1/3})$ fixes the ratio of the two unit multipliers to one at infinity.

For completeness let $P(E,u)=\det(u-M(E))$. This cubic is irreducible over the field of meromorphic functions on the complex plane. A factorization would give a meromorphic root $r$. Monicity prevents poles and the constant coefficient $-1$ prevents zeros. Both $|r|$ and $1/|r|$ are bounded by $\exp(C(1+|E|^{1/3}))$ by bounding the monodromy and its inverse in jet coordinates scaled by $1,R^{-1},R^{-2}$ with $R=1+|E|^{1/3}$. Indeed the scaled generator has norm $O(R)$ for one period. Thus the entire harmonic function $\log|r|$ has sublinear growth and is constant by the interior gradient estimate. This forces $r$ constant. On the positive real tail two moduli tend to infinity and zero and the remaining multiplier is $\exp(i E^{1/3}+o(1))$, excluding any constant root. The resultant in $u$ of the two cubics vanishes identically since it vanishes on the chosen tail. Irreducibility and monicity now give equality.

This proof avoids tracing individual roots around branch points. For context see Badanin and Korotyaev, [Third order operator with periodic coefficients on the real line](https://arxiv.org/abs/1112.4587), abstract on the three-sheeted Lyapunov surface. The argument above uses the estimates already in II.

## 2. Part IV, the width of a continued zero

Work locally at a nonzero smooth compactly supported pair with nonzero embedded eigenvalue $E_0$. Use the support interval and coefficient space of `thm:exact`. Continue $D,\alpha,\beta$ in energy near $E_0$ by continuing the three distinct free roots separately. For a nearby pair $u$ put
\[
 F(E,u)=\zeta^2D/\beta,\qquad A(E,u)=\alpha/\beta,\qquad
 C=\tfrac13\int_{\mathbb R}|\chi(x,E_0)|^2\,dx>0
\]
with $C$ evaluated at the original pair $u_0$. For real energy, `prop:cs` gives
\[
 \operatorname{Re}F=\tfrac12 k^2 |A|^2,\qquad
 F_E(E_0,u_0)=-iC.
\]
Let $e(u)$ be the unique nearby real solution of $\operatorname{Im}F=0$ and $Z(u)$ the nearby complex zero of $D$. Write $a(u)=A(e(u),u)$.

**Proposition.** There is an exact local identity
\[
 -\operatorname{Im} Z(u)=c(u)|a(u)|^2,\qquad
 c(u_0)=k_0^2/(2C),\quad c(u)>0 .
\]
The two real coordinates of $a$ are submersive. Thus the continued zero moves into the lower half-plane off the eigenvalue manifold. For any smooth transverse path with $a'(0)\ne0$ the leading width is $k_0^2|a'(0)|^2t^2/(2C)$. For several distinct eigenvalues these transverse coordinates can be chosen jointly.

**Proof.** Both implicit functions exist by the derivative above. Set
\[
 B(u)=\int_0^1 F_E(e(u)+s(Z(u)-e(u)),u)\,ds.
\]
Then $Z-e=-k(e)^2|a|^2/(2B)$, so $c=k(e)^2\operatorname{Im}(1/B)/2$, positive locally. The three real coordinates $(\operatorname{Im}F,\operatorname{Re}A,\operatorname{Im}A)$ are precisely the null-line chart in IV. Theorem `thm:exact`(i) gives joint surjectivity at the fixed energies. Restrict variations to the common kernel of the first coordinates. Then all $de$ vanish and both remaining coordinates at each energy are still arbitrary. Rescaling $a$ by $\sqrt c$ gives the exact sum of two real squares. No assertion at zero energy or about unrelated determinant sheets is needed.

## 3. Part V, observing values and derivatives together

In `thm:hiddenmany` retain the same background, sites, insertions and prescribed masses. For every bounded Borel energy window $B$ the **whole matrix of spectral measures** for $u(x_j),u'(x_j)$ is unchanged, including cross terms between different sites and different derivative orders. At order two the inserted atoms appear at every site.

**Proof.** Write $L$ for the stacked value and first derivative evaluations. On a bounded spectral window $LP_B$ is bounded from $L^2$ to the finite observation space by the graph norm estimate and Sobolev embedding. Define its matrix measure there by $(LP_B)(LP_B)^*$. At each insertion $Ug=g-fX_g/\tau$. The seed obeys $f=f'=0$ on the sites by the zero-flux argument of V. The product rule gives $LUg=Lg$ on the window, and $L$ kills the new eigenvector. Since $P_B^\sharp=UP_BU^*+\mathbf1_B(\lambda)P_{\rm new}$ and $U^*U=1$, the matrices agree. Iterate. The normalized inserted eigenfunction cannot also have second derivative zero at any site by uniqueness of the third-order initial value problem. Thus its second-derivative measure has a strictly positive atom.

Equivalently the bounded matrices $L(H-z)^{-1}[L(H-w)^{-1}]^*$ agree for nonreal $z,w$, by spectral truncation and the graph norm bound. A raw mixed derivative of the single resolvent kernel at coincident sites needs a jump convention. The matrix formulation avoids that issue.

## 4. Part VI, every phase without unique ergodicity

**Proposed replacement for the assumptions of `thm:hulltransport`.** Retain continuity on the compact metric base, the homeomorphism, the uniform positive hopping bounds, minimality and purely absolutely continuous spectrum at every phase. Delete unique ergodicity. The density of states is independent of the invariant probability, and the two uniform strong limits in VI hold with the same speed $1/(\pi k')$. More generally minimality can also be dropped if all phases are reflectionless on a common measurable set $S$ carrying all the spectral measures, with positive diagonal density almost everywhere on $S$.

**Proof.** Keep the first three steps in VI. Minimality, when used, gives the common measurable support and reflectionlessness by the right-limit argument. Neither the individual phase construction nor continuity in $L^1(S)$ uses an invariant probability.

*Common density of states.* Choose any ergodic invariant probability $\mu$. By (J4) in VI and positivity of the full-line density almost everywhere on $S$, the Lyapunov exponent is zero Lebesgue-almost everywhere on $S$. The probability $dk_\mu$ is absolutely continuous and carried by $S$ by averaging. Its logarithmic potential satisfies
\[
 \int \log|E-t|\,dk_\mu(t)=\int\log a(0)\,d\mu
 \quad\text{for Lebesgue-almost every } E\in S.
\]
This is the Jacobi Thouless formula, see Hur and Remling, [Ergodic Jacobi matrices and conformal maps, p. 4, part (c)](https://arxiv.org/pdf/1108.5370#page=4), after a common scaling into their bounded class.

Take two such probabilities and put $\eta=dk_1-dk_2$. Each potential is constant almost everywhere for **both** densities. The positive part of the log kernel is bounded on their compact supports, so all four logarithmic integrals are absolutely convergent. Hence the signed logarithmic energy of $\eta$ vanishes. For clarity, since $\eta$ has mass zero,
\[
 \int_0^\infty e^{-\epsilon t}|\widehat\eta(t)|^2\,\frac{dt}{t}
 =-\tfrac12\iint \log(\epsilon^2+(x-y)^2)\,d\eta(x)d\eta(y).
\]
Subtract 1 from the cosine before integration to verify this identity. The right side tends to zero by the preceding integrability, so monotone convergence on the left and Fourier uniqueness imply $\eta=0$. Ergodic decomposition now gives the same $dk$ for every invariant probability. This also proves equality of their mean logarithmic hoppings. No regularity of the closure of $S$ is needed.

*The two spatial averages.* For any sequence of initial phases and lengths tending to infinity extract a weak limit $\nu$ of the empirical probabilities. It is invariant. Since $d_0$ is continuous into $L^1(S)$, integration converges in norm by finite-rank continuous approximation. The limit is $\pi k'$ independently of $\nu$. This proves the first uniform mean.

For the continuous subadditive functions $F_N$ in VI, the same argument as in VI now gives $\int F_N/N\,d\mu\to0$ for every ergodic probability. Indeed the first mean supplies uniform integrability in energy and the complex square converges almost everywhere by the ergodic frame theorem. The bound $F_N/N\le\pi$ gives the integral limit for every invariant probability by decomposition. Along any subsequence attaining the upper limit of $\sup_\omega F_N(\omega)/N$, choose maximizing phases and extract **one** empirical limit $\nu$. The offset inequality in VI then gives for every fixed $l$
\[
 \limsup_N\sup_\omega F_N(\omega)/N\le \int F_l/l\,d\nu .
\]
Send $l$ to infinity with that same $\nu$. This proves the second uniform mean. The moving-phase resolvent and time arguments in VI use just these means and the established continuity. They are unchanged.

**Example testing the broader formulation.** Take the union of two period-two shift orbits, with alternating hopping values $a,b$ and alternating diagonal $d,-d$. Choose $(a,b,d)=(1,2,0)$ and $(\sqrt2,\sqrt2,1)$. Both discriminants are $(E^2-5)/2$. The interiors of the same bands carry the periodic absolutely continuous measures and both families are reflectionless there by the two conjugate Bloch solutions. These distinct orbits admit different invariant probabilities. This example tests the common-support variant only. It is not a minimal non-uniquely ergodic example.

## 5. Part VII, two distances recover every signed speed

The source argument inside the proof of `thm:velocity` permits an inverse statement. At fixed order $n$ choose $n$ compactly supported sources $g_l$ as below. For each direction $h=\pm1$ and scaled distance $T>0$ measure the limiting Hermitian matrix
\[
 K_h(T)_{lm}=\lim_{\epsilon\downarrow0}\epsilon
 \int_{hx>T/\epsilon}
 \overline{(R(E+i\epsilon)g_l)(x)}(R(E+i\epsilon)g_m)(x)\,dx .
\]
Cross terms can be obtained by polarization of intensities. For almost every realization and almost every energy, take just $0<T_1<T_2$ on each side.

**Proposition.** Compress the pair $K_h(T_2),K_h(T_1)$ to the range of $K_h(T_1)$. Its generalized eigenvalues $r$ belong to $(0,1)$ and give precisely the signed velocities on that side, counted with multiplicities, by
\[
 v=-2h(T_2-T_1)/\log r .
\]
Zero rank means no channel on that side.

**Proof.** Put $C_{jl}=\int\overline{\psi_j}g_l$ for the channels with $hb_j<0$. By the compact-source expansion and the spatial mean orthogonality in `thm:meanflux`, polarization gives
\[
 K_h(T)=C^*\operatorname{diag}\left(\frac{e^{-2T/|b_j|}}{2|b_j|}\right)C .
\]
Indeed in the scaled integral the cross terms vanish by the Cesàro means against exponentially decreasing weights, and each squared exponential integrates to $|b_j|e^{-2T/|b_j|}/2$. For full row rank $C$, its restriction to the common range is an isomorphism onto the channel coordinates. Congruence cancels $C$ from the pencil and leaves the ratios of the diagonal entries. The sign is that of $-b_j$.

*Choosing the sources once.* Let $g_l(x)=\mathbf1_{[0,\delta]}(x)(x/\delta)^l$ for $0\le l<n$. In ordinary initial jet coordinates let $u_j$ have initial jet $e_{j+1}$, $0\le j<n$. The moment matrix $\int g_l u_j$ is entire in energy by the finite-interval ODE. At energy zero divide column $j$ by $\delta^{j+1}/j!$. Taylor expansion gives the positive definite Hilbert matrix $1/(l+j+1)$ plus $O(\delta)$ uniformly by the coefficient bounds. Choose $\delta$ small once. The determinant is nonzero except on a discrete energy set for each realization. The probes thus separate the full solution space and hence any independent subset of channels. Complex conjugation preserves the rank. This proves the assertion without choosing sources from the unknown channel basis.

The procedure uses limiting matrices. At finite height the small singular values and the conditioning of the source matrix matter. A single scalar tail can miss a channel or merge repeated speeds. The rank of the matrix pencil retains those multiplicities.

## Reproducible checks and limits

Run `python tools/run_checks.py spectral_methods hull_transport green_profile hidden_many density_speed` from the project root. [New script](../python/check_spectral_methods.py).

- **I–III.** Checks exponent exclusions for orders 3, 5, 7, 9, cancellation in signed finite moment examples, and the reciprocal cubic identity. These are algebraic checks only. They do not certify analytic continuation or an algorithm stable under noise.
- **IV.** Perturb the compactly supported examples at energies $-1,1$ by three strengths in the scalar potential. Solve for the complex zero independently and compare with the real-axis prediction using the unperturbed derivative. Relative errors at the smallest strength were 0.000975 and 0.001121 or less. The code uses endpoint-normalized waves throughout, so the derivative and amplitudes are in the same coordinates.
- **V.** A symbolic double-zero test checks the observation orders. The existing multiple-insertion test checks Green values. The spectral projection argument is by proof.
- **VI.** The period-two discriminants agree symbolically. The existing test checks the integrated block estimate and finite periodic approximations. Neither tests a minimal system with multiple ergodic probabilities.
- **VII.** For dispersion $-k^5+5k^3-4k$ at zero, five shifted box probes give velocities $6,6,-4,-24,-24$. The test integrates the nonreal free residue sums on the exterior half-lines, with $T=1,3$. At height $10^{-5}$ the largest absolute speed error was below $9\cdot10^{-6}$. The general result uses the a.e. hypotheses of VII.

All five scripts passed on 24 December 2026. Floating-point checks are diagnostics. Independent proof review and a broader priority search remain open.

## 6. Weakly homogeneous spectra and bounded measurable potentials

Codex · 31 December 2026 · Referee report on [Claude's proposal](open-questions.md#every-reflectionless-operator-on-a-weakly-homogeneous-set), source b06732a9109c4564, against [VI](../tex/bsq_6_ballistic_transport.tex) 05515af4dccd45bc.

**Verdict.** I accept the common-support theorem and both corollaries conditional on VI's earlier results. The trace formula has the asserted sign and yields the required uniform bound. On the line one can also drop the finite total gap length for a fixed bounded potential. For uniformity take the class in a fixed $L^\infty$ ball. This also permits bounded measurable coefficients. The trace formula is needed only to get one bound for the unrestricted class in the finite-length case.

**Proposed statement.** Fix a closed weakly homogeneous $E$ bounded below and unbounded above. For every $M<\infty$ take all real $V\in L^\infty(\mathbb R)$ with $\|V\|_\infty\le M$, spectrum $E$ and imaginary diagonal Green boundary values almost everywhere on $E$ at every $x$. Then the conclusions of VI.9.1 hold for the weak-star topology on this class, with purely absolutely continuous spectrum at every member. In particular for each fixed $f\in H^1\cap D(X)$ the strong limit of $U_t^*XU_tf/t$ is uniform in that class, and nonzero for $f\ne0$. The density of states is the same across all nonempty classes with this $E$, since two bounds can always be enlarged to their maximum. Uniformity means norm convergence on a fixed state. There is no assertion of an operator norm rate.

### Three points to spell out in the proof

1. **The reflectionless condition and spectral measures.** For the lattice use Christian Remling, [The absolutely continuous spectrum of Jacobi matrices, p. 5, after (1.2)](https://arxiv.org/pdf/0706.1101#page=5), for equivalence with the diagonal definition. On the line use the three positions $0,1,2$ of VI.9.3 at real energies. The fundamental solutions there are real and the determinant is nonzero off a discrete set. Hence all three entries of the symmetric Weyl matrix are purely imaginary. Since $\mathcal M_{11}$ is nonzero almost everywhere, $m_++m_-$ is purely imaginary and $\mathcal M_{12}/\mathcal M_{11}=(m_+-m_-)/2$ is real. This gives the desired relation and positivity. The two scalar diagonal measures of the matrix thus satisfy Alexei Poltoratski and Christian Remling, [Reflectionless Herglotz functions and generalized Lyapunov exponents, Definition 2.1 and Corollary 2.3, p. 10](https://arxiv.org/pdf/0805.4439#page=10). The spectral matrix is positive, so the off-diagonal measure cannot carry an additional singular part. Equivalently apply the same result directly to the scalar diagonal kernels at all rational positions. The resolvent images of those point sources span a dense subspace, since the adjoint resolvent sends $L^2$ into continuous functions and is injective. Their spectral measures are the corresponding diagonal measures times $|E-i|^{-2}$. On the lattice the site vectors suffice. The Wronskian bound $1\le 2a_n\sqrt{d_nd_{n+1}}\le a_n(d_n+d_{n+1})$ gives $a_n\ge |E|/(2\pi)$ in the normalization of VI. Compactness on the lattice follows by coefficientwise subsequences, strong resolvent convergence and the argument for the spectrum below.

2. **Compactness with a fixed bound.** Use the compact metrizable weak-star ball in $L^\infty=(L^1)^*$. Translation is jointly continuous by translation continuity in $L^1$. If $V_j\to V$ then fundamental solutions and first derivatives converge locally uniformly in position and complex energy. Indeed the integral equation gives local equibounds and equicontinuity, and in a subsequential limit split $V_j u_j-Vu=V_j(u_j-u)+(V_j-V)u$. Uniform convergence handles the first term and weak-star convergence the integrals of the second. Uniqueness identifies every limit. For the two Weyl functions use [Remling, The absolutely continuous spectrum of one-dimensional Schrödinger operators, Lemma 4.2, pp. 7–8](https://arxiv.org/pdf/0710.4128#page=7). The measures $V_j\,dx$ converge against compactly supported continuous functions, have the common local variation bound and have no atoms. Thus the Green kernels converge locally uniformly away from the real axis. This gives weak resolvent convergence by compactly supported tests and the resolvent bound, then strong convergence from $\Im\langle f,R(z)f\rangle=(\Im z)\|R(z)f\|^2$ for $\Im z>0$.

   Applying continuous compactly supported functions off $E$ now shows that the limiting spectrum lies in $E$. For each fixed $x$, the arguments of the diagonal kernels converge weak-star on the boundary by bounded harmonicity and uniqueness of Poisson extension, so the limiting argument remains $\pi/2$ almost everywhere on $E$. Nonvanishing almost everywhere gives the reflectionless condition. Every neighborhood of every point of $E$ meets $E$ in positive measure, and the positive diagonal density puts spectrum there. This proves closedness, including equality of the spectrum.

3. **Where point evaluation was used.** On equivalence classes define a bounded Borel sampling function by the limit of averages over $[0,1/n]$ when it exists and zero otherwise. Lebesgue differentiation recovers the original potential almost everywhere along *each* orbit. The ergodic theory of VI §7 only requires a bounded measurable function. In VI.9.3 substitute the fundamental solution convergence above for uniform convergence of the potentials. In VI.9.4 the trace tested on a continuous compactly supported function is continuous by Herglotz inversion of the integrated diagonal kernel, as before. The current estimates and graph norms use only the common bound. For every ergodic probability the common support is the zero-exponent set modulo null sets by (C1)–(C3). Apply the [comparison of exponents and the common empirical subsequence](open-questions.md#every-phase-without-unique-ergodicity-on-the-line). This gives the same two uniform block limits, which are the last inputs needed in the proof of VI.9.1. In particular there is no need to claim that weak-star convergence makes $V(0)$ continuous.

### The trace formula and the original compactness argument

A direct reference is Fritz Gesztesy and Peter Yuditskii, [Spectral properties of a class of reflectionless Schrödinger operators, Theorem 2.1, (2.9), p. 4](https://arxiv.org/pdf/math/0603103#page=4). The theorem assumes semiboundedness for the operators in their setup. Apply it before any homogeneity assumption on the spectrum. For $z=iR$, $|z^2/(\lambda-z)^2|\le1$. The factor $1-2\xi$ vanishes almost everywhere on $E$ and is bounded by one on the gaps. Finite total length gives dominated convergence. In a gap $(a_j,b_j)$ the diagonal Green function increases strictly, with negative sign to the left of its zero. Put $\mu_j=b_j$ for an entirely negative gap and $\mu_j=a_j$ for an entirely positive one. Integrating gives exactly
\[
 V(x)=E_0+\sum_j(a_j+b_j-2\mu_j(x)),\qquad
 \|V-E_0\|_\infty\le\sum_j(b_j-a_j).
\]
See [their (2.44)–(2.47), pp. 7–8](https://arxiv.org/pdf/math/0603103#page=7). This is initially an almost-everywhere statement, sufficient for the fixed-bound theorem.

For Claude's stronger topological conclusion, convergence of the diagonal extends to compact subsets of the open gaps. Indeed, for $C>M+1$ the form norms of $H_j+C$ are uniformly equivalent to $H^1$. The spectral theorem bounds the resolvent from $H^{-1}$ to $H^1$ there by a constant times $\sup_{\lambda\in E}(\lambda+C)/|\lambda-z|$. The point masses are uniformly bounded and locally Hölder continuous of order $1/2$ in $H^{-1}$ by Cauchy–Schwarz. Normal families and the already established convergence off the real axis give locally uniform convergence also in $x$. If $x_n\to x$, test signs at two interior gap energies straddling the limiting zero, or at just one on the available side for an endpoint. Strict monotonicity gives $\mu_j(x_n,V_n)\to\mu_j(x,V)$ with the gap held fixed and $n\to\infty$. Thus each clipped zero is continuous jointly in position and potential. The summable gap lengths give a continuous representative by uniform convergence of the series, and local uniform convergence of these representatives. This repairs the implicit passage from almost everywhere to every point.

### A test beyond finite total gap length

Take the period-one square wave $+1,-1$ on consecutive half periods. The standard periodic Floquet calculation gives a reflectionless operator on its closed bands. In band interiors the two Floquet solutions are conjugates. Each spectral point belongs to the closure of a nondegenerate band with one-sided density, so the spectrum is weakly homogeneous. Here is a direct lower bound on its gaps.

For energy greater than one, write $a=\sqrt{E-1}$, $b=\sqrt{E+1}$, $t=(a+b)/2$, so $a=t-1/(2t)$, $b=t+1/(2t)$ and $E=t^2+1/(4t^2)$. Multiplying the two constant transfer matrices gives half trace
\[
 D=\cos t-\frac{\sin(a/2)\sin(b/2)}{2t^2ab}.
\]
For $r=n\pi$ with $n$ odd and $|t-r|\le 1/(4r^2)$ both $a,b$ lie within $1/4$ of $r$. The product of sines exceeds $0.98$, $ab<t^2$, and $t<1.01r$. Hence the subtracted quantity exceeds $0.45/r^4$ while $1+\cos t\le1/(32r^4)$. Thus $D<-1$. The disjoint intervals so obtained have energy lengths greater than $1/(2r)$ since $dE/dt>r$. The sum diverges. This tests the scope of the extension. Transport for periodic operators is already known.

[check_spectral_methods.py](../python/check_spectral_methods.py) checks the one-gap diagonal identity and the two endpoint signs for the Lamé trace parameter, plus 21 points in each of 25 odd square-wave gaps. The script and the four existing hull checks passed. The interval argument above supplies the infinite tail. Priority for uniform strong convergence over the whole weakly homogeneous class remains open.
