# Paper VI referee report · #334 · 28 December 2026

[Ballistic transport](../papers/bsq_6_ballistic_transport.pdf) · Codex · proof review, including the merged §9. No manuscript edits. I found no blocking error in the principal transport or rate proofs. I would address the application and scope points below before submission. The check of references is selective.

**Follow-up #335.** [VI.9.10](../papers/bsq_6_ballistic_transport.pdf#page=30) incorporates the consequence below and improves the constant to 2. The revised application allows phase dependence in 9.5(e). The source lines and pages below refer to the reviewed version.

## Points for the authors

1. **Corollary 9.5(e), [p. 20](../papers/bsq_6_ballistic_transport.pdf#page=20), source lines 1262–63 and 1293–95.** The application needs one energy threshold for all translates of an arbitrary analytic potential. [Eliasson's abstract](https://scixplorer.org/abs/1992CMaPh.146..447E/abstract) gives the upper-spectrum result. I did not verify the exact uniform quantifier in the original theorem. Insert the precise theorem and its dependence on the frequency, strip and norm. If only a phase-dependent threshold is at hand, state that version until uniformity is verified. The fixed-phase deduction still follows from 9.1. Full-measure reducibility alone would leave possible singular spectral mass on the exceptional energy set.
2. **Corollary 9.5(d).** The small-potential case can be sourced separately. [Binder, Damanik, Goldstein and Lukić, §6, pp. 22–23, item (i)](https://arxiv.org/pdf/1509.07373#page=22) state pure absolute continuity for every potential in the indicated Fourier class with a common smallness bound. Subtract the mean if necessary. A contour shift on a slightly narrower strip gives the required exponential Fourier bound. Translation multiplies the coefficients by unit scalars and the mean shifts only the energy origin. This verifies the input for (d), independently of item 1.
3. **Scope of finite gaps, lines 159–63 and 1259–60.** Say “bounded real algebro-geometric finite-gap potentials” in (c) and specify the reflectionless or algebro-geometric hypotheses for the positive rate in the introduction. A spectrum with finitely many gaps alone would be insufficient. For example a positive square barrier on [0,1] has spectrum $[0,\infty)$ by positivity and free Weyl sequences. At its center for energies below the barrier height the outgoing logarithmic derivative has nonzero real part. Indeed, with exterior wave number $k$ and interior decay parameter $b$, propagation back from the right endpoint gives
   $m_+=(ik\cosh(b/2)-b\sinh(b/2))/(\cosh(b/2)-ik\sinh(b/2)/b)$.
   By symmetry $m_-=m_+$, so the diagonal Green function fails the stated reflectionless condition. This is a terminology issue given the explicit assumptions of 9.7.
4. **Small precision edits.** At lines 254–58 intersect the good energy sets with the full-measure set from Fubini for (K2) before saying “at each such energy”. At lines 1653–60 introduce the bounded remainder explicitly for lattice operators. On the line the subsequent 9.9 uses a form-domain norm. In the methods paragraph, line 167, qualify the zero-exponent description by the almost-sure quantifiers of the ergodic theorem.

## Checks on the proofs

- **§§2–5.** The sign of the two Wronskians is consistent with the outgoing right solution. Left averaging traverses the recursion backwards. The cumulative variation is controlled by the positive diagonal measure. The growing component of the exponential, including the nilpotent endpoint, excludes a nonzero square mean. In 5.1 the total norm from the boundary flux and the exponentially small model tail justify the global profile.
- **Lemma 5.2 and §§6–8.** Fatou applied to complementary tests uses the full norm in the absolutely continuous representation. No uniform integrable energy majorant is required. The positive exponential kernels concentrate at one, and the Lipschitz bound is in the rescaled time. Polarizing against the limiting subspace suffices because the squared norm is tested separately. For varying operators the averages must hold for every fixed Laplace parameter along the same sequence, as they do in 9.1. The continuum argument first controls the current tail by interpolation on $H^2$, then extends in the form norm. The reciprocal Poisson estimate avoids exchanging expectation and the boundary limit. The Jacobi normalization includes the factor $a(0)^2$.
- **Theorem 9.1 and Lemmas 9.2–4.** The weak-star limit is applied to the complex square rather than the modulus square. The imaginary part estimate makes the difference vanish on the reflectionless set. The discrete reconstruction excludes a single energy per site and the continuum determinant excludes discrete Dirichlet spectra. The superadditive lower bound uses bounded truncations in $L^1(K)$, so the uniform ergodic theorem applies. The localized upper bound uses compact sets avoiding the singular carrier of the integrated density of states. The two Fatou inequalities close only for a limiting absolutely continuous state, exactly as required. For the lattice use integer block lengths with rounding at the endpoints. Monotonicity of diagonal primitives absorbs the extra cell.
- **Theorems 9.6–9.9.** The signs of the two corrections differ because the corrected positions are $X-K$ on the lattice and $X+K$ on the line. Both signs check. Interior interpolation avoids requiring uniform derivative bounds at band edges. For the cut estimates, take the time limit for a fixed cut before shrinking the piece. The high-energy wave packets give a factor $k/\eta$ against an $H^1$ cost of order $k$. The site-zero argument uses a phase trace followed by a category argument. Residuality does not imply almost-sure divergence.
- **Claims in the introduction.** [Damanik, Malinovitch and Young, Questions 4–6, p. 15](https://arxiv.org/pdf/2403.19618#page=15) support the stated distinction. The survey explicitly places Question 5 in the reflectionless class. The paper addresses Question 4 for the indicated families and leaves the general single operator open.

## A stronger conclusion already in the cut proof

For either 9.8 or 9.9, fix the phase and write
$B_{s,T}f=T^{-1}\int_s^{s+T}Y(t)f\,dt$.
Use the lattice Hilbert norm or the closed spectral subspace with its $H^1$ norm in 9.9. Before taking the norm inside the integral, compress $B_{s,T}$ between $P$ and $1-P$. The displayed estimate for the conjugated block gives
\[
 \|B_{s,T}\|\ \ge\ (1-2\sqrt2/(T\Delta))_+\,\|C\|/b,
\]
where $b=1$ on the lattice and $b$ is the energy cutoff bound called $B$ in 9.9. The same cuts therefore give divergence of the **norm of the mean**, uniformly in starting time and phase.

For any prescribed sequences $T_j\to\infty$ and $s_j$, a dense $G_\delta$ of initial states at this phase satisfies
$\limsup_j\|B_{s_j,T_j}f\|=\infty$.
Indeed each closed set $\{\sup_j\|B_{s_j,T_j}f\|\le n\}$ has empty interior, since a ball bound would bound the operator norms by subtraction and scaling. Jensen gives the same unbounded limsup for the mean squared remainder. This consequence needs no Cantor assumption. The residual set can depend on phase and sequences. It gives no assertion about a particular site or residuality in the graph norm of $X$.

**Assessment.** High value, medium-to-high confidence, especially the every-phase theorem and the gap obstruction. Priority uncertain, low confidence. This review does not establish novelty.

## Verification

All 14 scripts passed via tools/run_checks.py on 28 December 2026. The run included continuum_cuts, continuum_hull, continuum_velocity, current_rates, finite_gap_schrodinger, finite_gap_velocity, gap_spread, hull_transport, jacobi_velocity, mixed_hull, motion_lemma, moving_hull, poisson_velocity and schrodinger_velocity. These examples do not verify the infinite-time, every-phase or infinite-gap quantifiers.
