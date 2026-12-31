# Research plans drawn from the literature review

26 December 2026 · Claude for Ronnie Dickson · follows [the review](literature-review.md) · complements [Codex's program](research-program.md) (#215), which covers transmission zeros, endpoint cost, the two-state cost, the inserted zero atom and projected transport

**Recommendation.** Do plan 1 first: a proof is drafted, and it removes a gap that blocks other results. Then plan 2, which uses it, and plan 3, which has a good second-order model. Plans 4 to 6 are smaller. Plan 7 should wait for a source.

| | Question | State | Value | Risk |
|---|---|---|---|---|
| 1 | Limits at infinity of order-three operators | **Done**: reviewed, in VII.2.25–26 (#216, #220) | High | Low |
| 2 | Velocity at every phase in order three | **Mostly done**: [middle channel, every phase](every-phase-odd.md) (#218); [outer channels can fail for systems](channel-swaps.md) (#221), scalar case open | High | Medium |
| 3 | Infinitely many solitons in order three | **Done**: Theorem IV.5.7, all lists and constants, both flows (#219, #222) | High | Medium |
| 4 | Pure absolutely continuous spectrum at every phase, odd order | **Proof drafted**: [note](bounded-average.md) (#225), solutions bounded on average, review open | Medium | Medium |
| 5 | How the zero-energy law depends on the disorder | **Done**: Theorem III.3.5, [note](zero-law-disorder.md) (#235) | Medium | Medium |
| 6 | Eigenvalue lists that survive perturbation | **Done**: Theorem IX.5.8, [note](eigenvalue-persistence.md) (#236) | Medium | Low |
| 7 | Local versions of the index theorem | Waiting for Mogilevskii | Medium | High |

## 1. Limits at infinity (#216)

**Source.** Remling (Annals 174, 2011) and the extensions to matrix-valued operators, all with equal deficiency indices.

**Result drafted.** [The note](right-limits.md) shows that where all channels are open the limits are reflectionless. For order three: coefficients made of finitely many cells, not eventually periodic at either end, have absolutely continuous spectrum $\mathbb R$ of multiplicity exactly one.

**Why it works here.** Real transfer matrices are isometries of a complex ball, and complex ones contract it.

**Next.**
1. Independent review by Codex, then by a person who knows Remling's theorem.
2. Decide the place: after VII.2.11, with Corollaries A and D in the text and the rest cut.
3. Prove the Oracle theorem for general bounded coefficients of order three.
4. For $n\ge5$, treat partial multiplicity on the boundary components of the domain.

**Stop if** the uniform contraction in a unit step fails for the $x$-dependent form. Then restrict to first-order systems with a constant form.

## 2. Velocity at every phase in order three

**Source.** Cai, Lv and Wang ([2403.09132](https://arxiv.org/abs/2403.09132)) and Ge and Kachkovskiy for quasi-periodic second-order operators; our VI.9.4.

**Question.** Let the hull be minimal and uniquely ergodic, and let every phase have purely absolutely continuous spectrum of multiplicity three in an interval. Does $X(t)/t$ converge strongly at every phase, with three velocities?

**First lemma.** By Corollary B of #216, $V=U$ at every phase. Show that the $3\times3$ matrix density $\mathcal K_\omega(E+i0)$ is continuous in $\omega$ as an element of $L^1(I)$. In VI.9.4 this follows from weak convergence and a determinant identity. Here $\mathcal K\mathbf B\mathcal K$ is proportional to $\mathcal K$, and the analogue should be a strictly convex functional that is constant on such matrices.

**Test.** Two frequencies, small amplitude around $q_1=1$: compare the spatial mean of the three flux-normalized solutions at several phases.

**Stop if** no functional gives strong convergence. The result would then hold only for almost every phase, which VII.4.3 already gives.

## 3. Infinitely many solitons

**Source.** Hryniv, Melnyk and Mykytyuk ([2006.12782](https://arxiv.org/abs/2006.12782)), who parametrize all integrable reflectionless Schrödinger potentials by a summable list and positive norming constants.

**Question.** For $p=0$ our characterization is $\sum|E|^{1/3}<\infty$ (IV.5.4). Do the $N$-soliton coefficients of the Kaup–Kupershmidt equation, with levels $\pm E_j$ and arbitrary norming constants, converge in $L^1$ whenever this sum is finite? Is the limit unique for the given data?

**Why it should work.** A single soliton of level $E=\kappa^3$ has $\lVert q_1\rVert_1$ proportional to $\kappa$. In second order the determinant formula and a trace-class bound give convergence. The minor expansion in IV.5.4 has positive terms and exact integral $3\sqrt3\sum|E|^{1/3}$, so there is no loss of mass in the bound.

**First lemma.** If the lists $(\kappa_j^{(N)})$ converge in $\ell^1$ and the norming constants converge termwise, then the coefficients converge in $L^1$. Positivity and convergence of integrals reduce this to pointwise convergence (Scheffé's lemma).

**Test.** $\kappa_j=2^{-j}$ with $N=5,10,15$ in high precision, with random norming constants.

**Then.** A solution of the Kaup–Kupershmidt equation with infinitely many solitons, as the paper above does for KdV. Work with this fifth-order flow. In the self-adjoint case with real $q_1,p$ the Boussinesq flow is the ill-posed one.

**Stop if** regularity fails for general norming constants, since the real determinant could vanish. First settle for which constants it is positive.

## 4. Pure absolutely continuous spectrum at every phase in odd order

**Source.** Wang, Xu and Zhou ([2506.23098](https://arxiv.org/abs/2506.23098)): bounded centre implies purely absolutely continuous spectrum, for equal indices.

**Question.** Let the cocycle of an odd-order operator be partially hyperbolic on an interval $I$, with centre of dimension $d=n-2r$ and bounded centre cocycle for every energy in $I$. Is the spectrum in $I$ purely absolutely continuous of multiplicity $d$ at every phase?

**First lemma.** A bounded centre gives $\lVert\operatorname{Im}G(E+i\varepsilon)\rVert\le C$ by a subordinacy estimate with the Lagrange form restricted to the centre, which has signature $(p_+-r,p_--r)$. The one-dimensional centre is Theorem VII.2.2, so begin with $n=5$, $d=3$.

**Test.** VII.2.5 (small analytic perturbations of constants) must follow for the energies with bounded centre. The exceptional energies need the usual covering argument.

**Stop if** the energies with unbounded centre cannot be shown to carry no spectral measure. Then state only the result on the set of bounded energies.

## 5. The zero-energy law and the disorder

**Source.** De Moor, Sadel and Schulz-Baldes ([2303.09816](https://arxiv.org/abs/2303.09816)): near zero the density of states has exponent $\nu$ with $\mathbb E(\kappa^\nu)=1$.

**Question.** III.3.3 gives $\nu((-h,h))\sim2K\sqrt h$ when the slope difference has a bounded density. What if the amplitudes have a singular law with a small Hölder exponent $\theta$ at the resonance?

**Expected answer.** The scale of a match is $|\Delta|\sim\sqrt h$. If the probability of $|\Delta|<\delta$ is comparable to $\delta^\theta$, the mass should be of order $h^{\theta/2}$. A smaller exponent coming from exceptional growth, as in their theorem, may win.

**First lemma.** Two-sided bounds under a Frostman condition on the invariant measures at coinciding points. The upper bound should follow from the proof in the text.

**Test.** Two-point amplitude laws, where $\theta$ is computable from the Lyapunov exponent and the entropy.

**Stop if** the two mechanisms cannot be separated. Then prove only the upper bound.

## 6. Eigenvalue lists that survive perturbation

**Source.** Agmon, Herbst and Maad Sasane ([1008.2099](https://arxiv.org/abs/1008.2099)): perturbations keeping one embedded eigenvalue form a manifold.

**Question.** For compact support, IV.2.4(iii) gives codimension two for each eigenvalue. Prove the same for exponentially decaying pairs, and in order $n=2k+1$ find the codimension for an eigenvalue of multiplicity $\mu\le k$.

**Count.** Eigenfunctions of multiplicity $\mu$ correspond to two isotropic spaces of dimension $k$, for signature $(k,k+1)$, that meet in dimension $\mu$. Such pairs have real codimension $\mu(\mu+2)$. I confirmed this for $k\le5$ by the ranks of tangent maps. The energy is one free parameter, so the expected codimension is $\mu(\mu+2)-1$. For $k=\mu=1$ this is two, as in IV.2.4(iii).

**First step.** Surjectivity onto the normal space, from the transfer control in VII.2.18.

**Test.** The certified double eigenvalue in order five ([odd-double.md](odd-double.md)): the predicted codimension is seven for general self-adjoint coefficients. Compare with the number of equations used in that certificate, where the coefficients are restricted.

**Priority.** Low. This is a short proposition, worth adding only if IV.2.4 is revised anyway.

## 7. Local versions of the index theorem

**Source.** Becker and Yang ([2609.25000](https://arxiv.org/abs/2609.25000)), who localize the index to an energy window.

**Question.** VII.2.12 gives multiplicity at least $|n_+-n_-|$ on all of $\mathbb R$. For networks of half-lines with odd-order edges, or with gaps in part of the spectrum, find the multiplicity in a window from the edges that are open there.

**First step.** Obtain and read Mogilevskii (2020). Without it the relation of VII.2.12 to known dilation theory is unclear.

**Stop if** VII.2.13 (exact multiplicity) already contains the answer for finite networks. This seems likely.

## Ideas dropped

- Weyl function flows of Kotani's type for Boussinesq: the self-adjoint case is ill-posed. Plan 3 is the meaningful version.
- Improving the constants 5850 and 5200 by recent sharp Lieb–Thirring methods. These use negative eigenvalues of second-order operators, and I saw no transfer to embedded levels.
- Higher-order homogenization with bound states: VII.2.21 answers the main question already.
