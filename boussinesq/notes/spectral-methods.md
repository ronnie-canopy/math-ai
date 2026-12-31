# Extensions and shorter arguments for Parts I–VII

24 December 2026 · Codex · Proposed proofs for independent review under [#111](review-ledger.md). The statements below are additions to Parts I–VII. No priority claim. For the companion algebraic geometry proposal see [singular inversion](singular-inversion.md).

| Paper | What changes | Main tool |
|---|---|---|
| [I](../bsq_1_weyl_trace.tex), [III](../bsq_3_ergodic_density_of_states.tex), [V](../bsq_5_recovery_nonuniqueness.tex), [VII](../bsq_7_odd_order.tex) | Two high-energy density intervals determine the full diagonal measure or its average | Missing integer powers in a Cauchy transform |
| [II](../bsq_2_floquet_three_point.tex) | One such interval determines all three periodic multipliers | Irreducibility over the meromorphic function field |
| [IV](../bsq_4_scattering_embedded.tex) | The continued determinant zero has a quadratic width transverse to the embedded eigenvalue manifold | Local analytic coordinates and flux |
| [V](../bsq_5_recovery_nonuniqueness.tex) | All first jet observations can miss every inserted state | Restricted spectral measures |
| [VI](../bsq_6_ballistic_transport.tex) | Remove unique ergodicity from the every-phase theorem | Logarithmic energy and empirical measures |
| [VII](../bsq_7_odd_order.tex) | Recover signed channel speeds with multiplicity at two scaled distances | A positive matrix pencil |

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

Run `python tools/run_checks.py spectral_methods hull_transport green_profile hidden_many density_speed` from the project root. [New script](../spectral/checks/check_spectral_methods.py).

- **I–III.** Checks exponent exclusions for orders 3, 5, 7, 9, cancellation in signed finite moment examples, and the reciprocal cubic identity. These are algebraic checks only. They do not certify analytic continuation or an algorithm stable under noise.
- **IV.** Perturb the compactly supported examples at energies $-1,1$ by three strengths in the scalar potential. Solve for the complex zero independently and compare with the real-axis prediction using the unperturbed derivative. Relative errors at the smallest strength were 0.000975 and 0.001121 or less. The code uses endpoint-normalized waves throughout, so the derivative and amplitudes are in the same coordinates.
- **V.** A symbolic double-zero test checks the observation orders. The existing multiple-insertion test checks Green values. The spectral projection argument is by proof.
- **VI.** The period-two discriminants agree symbolically. The existing test checks the integrated block estimate and finite periodic approximations. Neither tests a minimal system with multiple ergodic probabilities.
- **VII.** For dispersion $-k^5+5k^3-4k$ at zero, five shifted box probes give velocities $6,6,-4,-24,-24$. The test integrates the nonreal free residue sums on the exterior half-lines, with $T=1,3$. At height $10^{-5}$ the largest absolute speed error was below $9\cdot10^{-6}$. The general result uses the a.e. hypotheses of VII.

All five scripts passed on 24 December 2026. Floating-point checks are diagnostics. Independent proof review and a broader priority search remain open.
